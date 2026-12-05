"""Build official tagged Markdown documentation with version navigation."""
import argparse
import html
import pathlib
import re
import subprocess
import tempfile
import markdown

def git(*args):
    return subprocess.check_output(["git", *args], text=True)

def build(output, preview=False):
    tags = [t for t in git("tag", "--merged", "HEAD").splitlines()
            if re.fullmatch(r"v\d+\.\d+(?:\.\d+)?", t)]
    tags.sort(key=lambda t: tuple(map(int, t[1:].split("."))), reverse=True)
    if preview:
        tags = ["preview"] + tags
    if not tags:
        raise RuntimeError("No official version tags")
    pages = {}
    for tag in tags:
        ref = "HEAD" if tag == "preview" else tag
        paths = git("ls-tree", "-r", "--name-only", ref, "docs").splitlines()
        pages[tag] = {pathlib.Path(p).stem: git("show", f"{ref}:{p}")
                      for p in paths if p.endswith(".md")}
    output.mkdir(parents=True, exist_ok=True)
    for version in tags:
        for root in ([output / version, output] if version == tags[0] else [output / version]):
            root.mkdir(parents=True, exist_ok=True)
            for name, source in pages[version].items():
                source = re.sub(r"\A---\n.*?\n---\n", "", source, flags=re.S)
                source = re.sub(r"\]\(([\w-]+)\.md\)", r"](\1.html)", source)
                body = markdown.markdown(source, extensions=["tables", "fenced_code"])
                options = []
                for target in tags:
                    page = name if name in pages[target] else "index"
                    prefix = "../" if root != output else ""
                    selected = " selected" if target == version else ""
                    options.append(f'<option value="{prefix}{target}/{page}.html"{selected}>{target}</option>')
                nav = " ".join(f'<a href="{p}.html">{html.escape(p.replace("-", " ").title())}</a>' for p in pages[version])
                document = f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>MIPL — {html.escape(name)}</title><style>body{{font:17px/1.6 system-ui;max-width:900px;margin:2rem auto;padding:0 1rem}}nav a{{margin-right:1rem}}table{{border-collapse:collapse}}td,th{{border:1px solid #aaa;padding:.4rem}}header{{display:flex;justify-content:space-between;align-items:center}}</style><header><a href="index.html">MIPL</a><label>Version <select onchange="location.href=this.value">{"".join(options)}</select></label></header><nav>{nav}</nav><main>{body}</main></html>'
                (root / f"{name}.html").write_text(document, encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=pathlib.Path, default=pathlib.Path("_site"))
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    build(args.output, args.preview)
