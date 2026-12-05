require "yaml"
require "fileutils"
require "tmpdir"
require "open3"

def git(*args)
  out, status = Open3.capture2("git", *args)
  abort "git failed: #{args.join(' ')}" unless status.success?
  out
end

preview = ARGV.include?("--preview")
root = File.expand_path("_site")
base = ENV.fetch("SITE_BASEURL", "/MIPL")
tags = git("tag", "--merged", "origin/main").lines.map(&:strip).grep(/\Av\d+\.\d+(?:\.\d+)?\z/).sort_by { |t| t[1..].split(".").map(&:to_i) }.reverse
tags.unshift("preview") if preview
tags << "preview-test" if preview && tags.length == 1
abort "No release tags" if tags.empty?
refs = tags.to_h { |t| [t, t.start_with?("preview") ? "HEAD" : t] }
versions = tags.map do |t|
  paths = git("ls-tree", "-r", "--name-only", refs[t], "docs").lines.map(&:strip)
  {"name" => t, "pages" => paths.grep(/\Adocs\/[^\/]+\.md\z/).map { |p| "/" + File.basename(p, ".md") + ".html" }}
end
FileUtils.rm_rf(root)
tags.each do |tag|
  Dir.mktmpdir do |dir|
    system("git archive #{refs[tag]} docs | tar -x -C #{dir}", exception: true)
    source = File.join(dir, "docs")
    FileUtils.mkdir_p(File.join(source, "_data"))
    File.write(File.join(source, "_data", "versions.yml"), versions.to_yaml)
    [tag, *(tag == tags.first ? [""] : [])].each do |prefix|
      config = {"baseurl" => [base, prefix].reject(&:empty?).join("/"), "version_root" => base, "release_version" => tag}
      extra = File.join(dir, "release.yml")
      File.write(extra, config.to_yaml)
      system("bundle", "exec", "jekyll", "build", "--source", source, "--destination", File.join(root, prefix), "--config", "#{source}/_config.yml,#{extra}", exception: true)
    end
  end
end
