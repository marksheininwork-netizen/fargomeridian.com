"""Rewrite root addresses in a built copy of the site so it works under a sub-path, e.g. a
GitHub Pages project preview at /fargomeridian.com/. The real build keeps root addresses.
Usage: python3 -I scripts/rebase.py <site_dir> </prefix>"""
import re, sys
from pathlib import Path
site, prefix = Path(sys.argv[1]), sys.argv[2].rstrip("/")
if not prefix:
    sys.exit(0)
attr = re.compile(r'((?:href|src|action|data-href)=")/(?!/)')
data = re.compile(r'("(?:src|image)": ")/(?!/)')
for p in site.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    s = attr.sub(lambda m: m.group(1) + prefix + "/", s)
    s = data.sub(lambda m: m.group(1) + prefix + "/", s)
    if p.name == "404.html":
        s = s.replace('var p=location.pathname;', f'var B="{prefix}";var p=location.pathname.replace(B,"");')
        s = s.replace('location.replace("/"+m', 'location.replace(B+"/"+m')
        s = s.replace("window.location.href='/'", f"window.location.href='{prefix}/'")
        s = s.replace("location.pathname.substring(1)", f'location.pathname.replace("{prefix}","").substring(1)')
    p.write_text(s, encoding="utf-8")
