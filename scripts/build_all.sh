#!/usr/bin/env bash
# Build every site in sites/ into one folder, one subfolder per project, with an index page.
# Used by the GitHub Pages workflow; run locally to preview: scripts/build_all.sh _site
set -euo pipefail
out="${1:-_site}"
root="$(cd "$(dirname "$0")/.." && pwd)"
rm -rf "$out" && mkdir -p "$out"
out="$(cd "$out" && pwd)"
items=""
for dir in "$root"/sites/*/; do
  name="$(basename "$dir")"
  title="$(sed -n 's/^title = "\(.*\)"/\1/p' "$dir/hugo.toml" | head -1)"
  tagline="$(sed -n 's/^ *tagline = "\(.*\)"/\1/p' "$dir/hugo.toml" | head -1)"
  (cd "$dir" && hugo --minify --quiet --destination "$out/$name")
  items="$items<li><a href=\"$name/\">$title</a><span>$tagline</span></li>"
done
cat > "$out/index.html" <<HTML
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>LF Energy project sites (review)</title>
<style>body{font:17px/1.6 system-ui,sans-serif;max-width:40em;margin:64px auto;padding:0 24px;color:#1e2530}
h1{font-size:1.6rem}ul{list-style:none;padding:0}li{padding:14px 0;border-bottom:1px solid #e6e3ea}
a{font-weight:600;color:#003764}span{display:block;color:#5b6270}</style></head><body>
<h1>LF Energy project sites</h1><p>Drafts for internal review. Not for distribution.</p><ul>$items</ul></body></html>
HTML
echo "built $(ls -d "$out"/*/ | wc -l | tr -d ' ') sites into $out"
