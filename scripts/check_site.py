from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.selectors = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "select":
            self.selectors += 1
        key = {"a": "href", "option": "value"}.get(tag)
        if key and key in attrs:
            self.links.append(attrs[key])
root = Path("_site")
pages = list(root.rglob("*.html"))
assert pages and (root / "index.html").is_file()
for page in pages:
    parser = Links()
    parser.feed(page.read_text(encoding="utf-8"))
    assert parser.selectors == 1, page
    for link in parser.links:
        url = urlsplit(link)
        if url.scheme or url.netloc or not url.path:
            continue
        target = root / url.path.removeprefix("/MIPL/") if url.path.startswith("/MIPL/") else page.parent / url.path
        if target.is_dir():
            target /= "index.html"
        assert target.is_file(), (page, link)
print(f"Validated {len(pages)} pages")
