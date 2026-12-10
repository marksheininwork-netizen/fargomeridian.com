"""Build the static copy of fargomeridian.com from rendered page snapshots.

Input:  source-snapshot/pages/<Page>.html  (each page as the live Base44 site rendered it)
        source-snapshot/data.json          (menus, sidebar trees, sliders and gallery data
                                            taken from the live site's own code)
        source-snapshot/site.css           (the live site's compiled stylesheet, unchanged)
Output: site/  (one folder per page at the same address, e.g. site/About/index.html)

Usage: python3 -I scripts/build.py
"""
import copy, html, json, re, shutil
from pathlib import Path
from urllib.parse import urlparse, parse_qsl
from bs4 import BeautifulSoup, Comment

ROOT = Path(__file__).resolve().parent.parent
SNAP, SITE = ROOT / "source-snapshot", ROOT / "site"
DATA = json.loads((SNAP / "data.json").read_text(encoding="utf-8"))
PAGES = [p.strip() for p in (SNAP / "pages.txt").read_text().split() if p.strip()]
ORIGIN = "https://fargomeridian.com"
SUPABASE = "qtrypzzcjebvfcihiynt.supabase.co"
manifest = {}  # local path -> original URL (images self-hosted by the Fetch images workflow)

# lucide icons, as the live site draws them
def icon(name, cls, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'class="lucide lucide-{name} {cls}">{body}</svg>')
CHEV_DOWN = '<path d="m6 9 6 6 6-6"></path>'
CHEV_RIGHT = '<path d="m9 18 6-6-6-6"></path>'


def local_image(url):
    """Map an original image URL to its self-hosted path; None = keep the original URL."""
    u = urlparse(url)
    if u.hostname == SUPABASE:
        path = "/images/" + u.path.rsplit("/", 1)[1]
    elif u.hostname == "images.unsplash.com":
        q = "".join(f"-{k}{v}" for k, v in parse_qsl(u.query))
        path = f"/images/unsplash/{u.path.strip('/')}{q}.jpg"
    else:
        return None  # e.g. pmisg.com photos stay where the live site loads them from
    manifest[path] = url
    return path


def fix_url(url):
    if not url:
        return url
    if url.startswith(ORIGIN):
        return url[len(ORIGIN):] or "/"
    return local_image(url) or url


def frag(markup):
    return BeautifulSoup(markup, "html.parser")


def nav_link(page):
    return "/" + page.replace(" ", "-")


def km_visible(nodes, expanded, out):
    for n in nodes:
        out.append(n)
        if n["page"] in expanded and n.get("children"):
            km_visible(n["children"], expanded, out)
    return out


def km_path(nodes, page, trail=()):
    for n in nodes:
        t = trail + (n["page"],)
        if n["page"] == page:
            return t
        if n.get("children"):
            r = km_path(n["children"], page, t)
            if r:
                return r
    return None


def ut_row(node, level, current):
    """One row of the short Products sidebar (Aluminium / Brass / Steel / Copper)."""
    c = node["page"] == current
    has = bool(node.get("children"))
    cls = "text-[#E8712B] font-bold" if c else "text-[#E8712B] hover:text-[#d66325]"
    toggle = (f'<button class="focus:outline-none shrink-0" data-ut-toggle>{icon("chevron-right", "w-4 h-4", CHEV_RIGHT)}</button>'
              if has else '<span class="w-4 text-sm shrink-0">►</span>')
    kids = ""
    if has:
        kids = ('<div hidden data-added>' + "".join(ut_row(k, level + 1, current) for k in node["children"]) + "</div>")
    return (f'<div><div class="flex items-center gap-1 py-1.5 cursor-pointer rounded transition-colors {cls}" '
            f'style="padding-left: {level * 14}px;">{toggle}<a class="text-sm font-medium flex-1 hover:underline {"underline" if c else ""}" '
            f'href="{nav_link(node["page"])}">{html.escape(node["name"])}</a></div>{kids}</div>')


def build_page(name, raw):
    soup = BeautifulSoup(raw, "lxml")
    title = re.sub(r"\s+", " ", soup.title.get_text()).strip() if soup.title else "Fargo Trading"
    root = soup.find(id="root")
    for t in root.find_all(["script", "noscript"]):
        t.decompose()
    for c in root.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    # Elements the snapshot tool flattened (the Google Maps embed) go back to their own tag, empty.
    for el in root.find_all(attrs={"data-original-tag": True}):
        el.name = el["data-original-tag"]
        del el["data-original-tag"]
        el.clear()
    for a in root.find_all(href=True):
        a["href"] = fix_url(a["href"])
    for im in root.find_all("img"):
        im["src"] = fix_url(im.get("src", ""))

    # --- Header: dropdown menus and the mobile menu (closed until clicked, as on the live site)
    header = root.find("header")
    desktop = header.find("nav")
    for btn in desktop.find_all("button"):
        label = btn.get_text().strip()
        item = next(i for i in DATA["Rm"] if i["label"] == label)
        btn["data-dd-toggle"] = ""
        links = [f'<a class="block px-4 py-2.5 text-sm font-medium text-[#3a3a3a] hover:bg-orange-50 hover:text-[#E8712B] transition-colors border-b border-gray-100" href="{nav_link(item["page"])}">{html.escape(item["label"])}</a>']
        links += [f'<a class="block px-4 py-2.5 text-sm text-gray-700 hover:bg-orange-50 hover:text-[#E8712B] transition-colors" href="{nav_link(c["page"])}">{html.escape(c["label"])}</a>' for c in item["children"]]
        btn.insert_after(frag(f'<div class="absolute top-full left-0 bg-white shadow-lg rounded-b-lg border border-gray-100 min-w-[240px] z-50" hidden data-added>{"".join(links)}</div>'))
    mobile = []
    for item in DATA["Rm"]:
        if not item.get("children"):
            mobile.append(f'<a class="block px-4 py-2 text-gray-700 hover:bg-orange-50" href="{nav_link(item["page"])}">{html.escape(item["label"])}</a>')
            continue
        subs = [f'<a class="block px-4 py-2.5 text-sm font-medium text-[#3a3a3a] hover:bg-orange-50 hover:text-[#E8712B] transition-colors border-b border-gray-100" href="{nav_link(item["page"])}">{html.escape(item["label"])}</a>']
        subs += [f'<a class="block px-4 py-2.5 text-sm text-gray-700 hover:bg-orange-50 hover:text-[#E8712B] transition-colors" href="{nav_link(c["page"])}">{html.escape(c["label"])}</a>' for c in item["children"]]
        mobile.append(f'<div class=""><button class="flex items-center justify-between w-full px-4 py-2 text-gray-700 hover:bg-orange-50" data-dd-toggle>{html.escape(item["label"])}{icon("chevron-down", "w-4 h-4 transition-transform", CHEV_DOWN)}</button><div class="pl-4 bg-gray-50" hidden data-added>{"".join(subs)}</div></div>')
    burger = header.find("button", class_="lg:hidden")
    burger["data-menu-toggle"] = ""
    header.append(frag(f'<nav class="lg:hidden bg-white border-t shadow-lg" hidden data-added data-mobile-nav>{"".join(mobile)}</nav>'))

    # --- Product Categories sidebars
    for h3 in root.find_all("h3", string="Product Categories"):
        box = h3.parent
        rows = box.find_all("div", class_="py-1")
        if "uppercase" in h3.get("class", []):
            # short sidebar: arrows open and close a branch in place; closed branches are added hidden
            for row in box.find_all("div", class_="py-1.5"):
                b = row.find("button")
                if b:
                    b["data-ut-toggle"] = ""
                    if row.find_next_sibling() is None:  # closed branch: add its children, hidden
                        a = row.find("a")
                        node = find_node(DATA["$N"], a["href"].lstrip("/"))
                        kids = "".join(ut_row(k, 1 + int(re.search(r"(\d+)px", row["style"]).group(1)) // 14, name) for k in node["children"])
                        row.insert_after(frag(f'<div hidden data-added>{kids}</div>'))
        else:
            # full sidebar: every arrow and name opens that category's page (it then shows the branch open)
            expanded = set(km_path(DATA["km"], name) or ())
            visible = km_visible(DATA["km"], expanded, [])
            assert len(visible) == len(rows), (name, len(visible), len(rows))
            for node, row in zip(visible, rows):
                span = row.find_all("span")[-1]
                assert span.get_text() == node["name"], (name, span.get_text(), node["name"])
                span["data-href"] = nav_link(node["page"])
                b = row.find("button")
                if b:
                    b["data-href"] = nav_link(node["page"])

    # --- Product page photo viewer (the live site opens a full-screen viewer on click)
    h1 = root.find("h1")
    main_img = root.select_one("main div.flex-1 > div.mb-8 > img.cursor-pointer")
    if main_img is not None or root.select_one("main div.flex-1 > div:not([class]) img"):
        t = h1.get_text()
        slug = re.sub(r"\s+", "-", t).lower()
        items, r = [], 1
        if main_img is not None:
            items.append({"id": f"{slug}-{r}", "src": main_img["src"], "alt": f"{t} - Main Image"}); r += 1
            main_img["data-lb"] = "0"
        wrap = [d for d in root.select("main div.flex-1 > div:not([class])") if d.find("img")]
        for d in wrap:
            d["data-lb-wrap"] = ""
            for im in d.find_all("img"):
                im["data-lb"] = str(len(items))
                items.append({"id": f"{slug}-{r}", "src": im["src"], "alt": im.get("alt") or f"{t} - Image {r}"}); r += 1
        root.append(frag(f'<script type="application/json" id="lb-data">{json.dumps(items, ensure_ascii=False)}</script>'))

    # --- Home: picture slider; Global Networks: ports slider; Image Gallery
    extra = ""
    if name == "Home":
        slider = root.select_one("div.relative.overflow-hidden")
        for i, s in enumerate(slider.find_all("div", class_="transition-opacity", recursive=False)):
            s["data-slide"] = str(i)
        for i, d in enumerate(slider.select("div.absolute.bottom-6 > button")):
            d["data-dot"] = str(i)
        slider["data-slider"] = ""
    if name == "GlobalNetworks":
        ports = [dict(p, image=fix_url(p["image"])) for p in DATA["Br"]]
        extra = json.dumps(ports, ensure_ascii=False)
        root.append(frag(f'<script type="application/json" id="ports-data">{extra}</script>'))
    if name == "ImageGalleryPage":
        gal = [dict(g, src=fix_url(g["src"])) for g in DATA["BN"]]
        root.append(frag(f'<script type="application/json" id="gallery-data">{json.dumps(gal, ensure_ascii=False)}</script>'))
    if name == "Contact":
        root.find("form")["data-contact"] = ""

    body = root.decode_contents()
    return PAGE.format(title=html.escape(title), body=body, favicon=fix_url(FAVICON))


def find_node(nodes, page):
    for n in nodes:
        if n["page"] == page:
            return n
        if n.get("children"):
            r = find_node(n["children"], page)
            if r:
                return r


FAVICON = f"https://{SUPABASE}/storage/v1/object/public/base44-prod/public/698faaa29b49ff2d5aa20eb8/7afd2d74c_fargologofinal.png"
PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>:root {{ --cream: #ffffff; --orange: #E8712B; --charcoal: #3A3A3A; }} body {{ background-color: rgb(255, 255, 255); }} [hidden] {{ display: none !important; }}</style>
<link href="{favicon}" rel="icon" type="image/svg+xml">
<meta content="width=device-width, initial-scale=1.0" name="viewport">
<title>{title}</title>
<link href="/assets/site.css" rel="stylesheet">
<script src="/assets/site.js" defer></script>
</head>
<body>
<div id="root">{body}</div>
</body>
</html>
"""


def main():
    if SITE.exists():
        for p in SITE.iterdir():
            if p.name != "images":  # keep images already fetched by the workflow
                shutil.rmtree(p) if p.is_dir() else p.unlink()
    (SITE / "assets").mkdir(parents=True, exist_ok=True)
    shutil.copy(SNAP / "site.css", SITE / "assets" / "site.css")
    shutil.copy(ROOT / "scripts" / "site.js", SITE / "assets" / "site.js")
    for name in PAGES:
        out = build_page(name, (SNAP / "pages" / f"{name}.html").read_text(encoding="utf-8"))
        (SITE / name).mkdir(parents=True, exist_ok=True)
        (SITE / name / "index.html").write_text(out, encoding="utf-8")
        if name == "Home":
            (SITE / "index.html").write_text(out, encoding="utf-8")
    # 404: the live site opens a page whatever the letter case (/about = /About); anything else
    # shows its "Page Not Found" screen.
    lower = {p.lower(): p for p in PAGES}
    (SITE / "404.html").write_text(NOT_FOUND.replace("__PAGES__", json.dumps(lower)), encoding="utf-8")
    (SITE / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://fargomeridian.com/sitemap.xml\n")
    urls = "".join(f"<url><loc>{ORIGIN}/{'' if p == 'Home' else p}</loc></url>\n" for p in PAGES)
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (SITE / "CNAME").unlink(missing_ok=True)
    (SITE / "assets-manifest.json").write_text(json.dumps(dict(sorted(manifest.items())), indent=1))
    (SITE / ".nojekyll").write_text("")
    print(len(PAGES), "pages,", len(manifest), "images to self-host")


NOT_FOUND = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta content="width=device-width, initial-scale=1.0" name="viewport">
<title>Fargo Trading</title>
<link href="/assets/site.css" rel="stylesheet">
<script>
(function(){var P=__PAGES__;var p=location.pathname;var s=p.replace(/^\\//,"").replace(/\\/$/,"");
var m=P[s.toLowerCase()];if(m&&s.indexOf("/")<0){location.replace("/"+m+location.search+location.hash);}})();
</script>
</head>
<body>
<div class="min-h-screen flex items-center justify-center p-6 bg-slate-50"><div class="max-w-md w-full"><div class="text-center space-y-6"><div class="space-y-2"><h1 class="text-7xl font-light text-slate-300">404</h1><div class="h-0.5 w-16 bg-slate-200 mx-auto"></div></div><div class="space-y-3"><h2 class="text-2xl font-medium text-slate-800">Page Not Found</h2><p class="text-slate-600 leading-relaxed">The page <span class="font-medium text-slate-700" id="nf-path"></span> could not be found in this application.</p></div><div class="pt-6"><button onclick="window.location.href='/'" class="inline-flex items-center px-4 py-2 text-sm font-medium text-slate-700 bg-white border border-slate-200 rounded-lg hover:bg-slate-50 hover:border-slate-300 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-slate-500"><svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path></svg>Go Home</button></div></div></div></div>
<script>document.getElementById("nf-path").textContent='"'+decodeURIComponent(location.pathname.substring(1))+'"';</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
