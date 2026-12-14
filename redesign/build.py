#!/usr/bin/env python3
"""Build the redesigned fargomeridian.com into redesign/dist.

All 118 pages at the same addresses with the same words and specification tables (text from
redesign/content, menus and product trees from source-snapshot/data.json); new layout and photos.
Kept from the original: the Fargo Meridian logo and favicon, the Executive Director's photo, the
Management portraits, the world map, and the Image Gallery page with its original pictures.

    python3 -I redesign/build.py [--base /prefix]
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "kit"))
import kit
from kit import e, icon, img, u, page, page_hero, cta_band, slugify, map_embed

with open(os.path.join(REPO, "source-snapshot", "data.json"), encoding="utf-8") as f:
    DATA = json.load(f)
SNAP = os.path.join(REPO, "source-snapshot", "pages")
C = os.path.join(HERE, "content")
EMAILS = ["info@fargomeridian.com", "e.lerner@fargomeridian.com"]
ADDRESS = "463 Crawford Lane, #02-11, Singapore 190463"

kit.CONFIG.update({
    "name": "Fargo Trading", "legal": "Fargo Meridian Pte. Ltd.", "domain": "https://fargomeridian.com",
    "out": os.path.join(HERE, "dist"), "static": os.path.join(HERE, "static"),
    "brand_text": False, "favicon": "/images/7afd2d74c_fargologofinal.png", "email": EMAILS[0],
    "phones": [("+6582803971", "+65 8280 3971", "")], "address": ADDRESS, "map_q": "463 Crawford Ln, Singapore 190463",
    "cta": ("Contact Us", "/Contact"), "topbar_tag": "SINGAPORE", "home_title": "Fargo Trading",
    "footer_about": "A Singapore-based trading company dealing in Metals, Minerals, Plastics, and Soft Commodities.",
    "footer_note": "Your Trusted Partner", "foot_big": "Fargo Meridian", "og_image": "images/18f21fe0a_IMG_0164.png",
    "theme_css": """:root{--ink:#0f1630;--ink-2:#161f40;--ink-3:#202b54;--paper:#f4f6fa;--paper-2:#e7ebf3;--line:#d6dce8;
--accent:#3b4fd8;--accent-ink:#2c3db8;--accent-soft:#e3e7fb;--accent-light:#7cf0c4;--glow:rgba(124,240,196,.25)}
.site-header .brand img.logo.wide{height:2.7rem;width:auto}
.site-footer .brand img.logo.wide{background:#fff;padding:.5rem .8rem;border-radius:12px;height:3.6rem;width:auto}
.prod{display:grid;grid-template-columns:17rem minmax(0,1fr);gap:3rem;align-items:start}
.tree{position:sticky;top:6rem;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:1.2rem;font-size:.92rem}
.tree b{display:block;font-family:var(--mono);font-size:.7rem;letter-spacing:.14em;color:var(--muted);margin-bottom:.6rem}
.tree ul{list-style:none;margin:0;padding:0}.tree ul ul{padding-left:.9rem;border-left:1px solid var(--line);margin:.2rem 0 .3rem .35rem}
.tree a{display:block;padding:.3rem .5rem;border-radius:8px;text-decoration:none;color:inherit}
.tree a:hover{background:var(--paper)}.tree a[aria-current]{background:var(--accent);color:#fff;font-weight:600}
.tree a.open{font-weight:700}
.spec{overflow-x:auto;border:1px solid var(--line);border-radius:var(--radius);background:var(--card);margin:1.2rem 0 1.8rem}
.spec table{width:100%;border-collapse:collapse;font-size:.95rem}
.spec td{padding:.75rem 1rem;border-top:1px solid var(--line);vertical-align:top}.spec tr:first-child td{border-top:0}
.spec td:first-child{font-weight:600;background:var(--paper);width:38%}
.chips-row{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 2rem}
.chips-row a{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:.5rem 1rem;text-decoration:none;font-weight:600;color:inherit;font-size:.92rem}
.chips-row a[aria-current]{background:var(--ink);color:#fff;border-color:var(--ink)}
.people{display:grid;gap:1.5rem}.person-card{display:grid;grid-template-columns:11rem minmax(0,1fr);gap:1.8rem;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:1.5rem}
.person-card img{width:100%;aspect-ratio:25/32;object-fit:cover;border-radius:12px}
.person-card .role{color:var(--accent);font-weight:700;margin:.2rem 0}.person-card .quals{font-family:var(--mono);font-size:.78rem;color:var(--muted);margin:0 0 .8rem}
.letter{display:grid;grid-template-columns:20rem minmax(0,1fr);gap:3rem;align-items:start}
.letter img{width:100%;border-radius:var(--radius);box-shadow:var(--shadow)}
.ports{display:grid;grid-template-columns:repeat(auto-fill,minmax(12rem,1fr));gap:.8rem}
.ports div{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:1rem 1.1rem}
.ports b{display:block;font-size:1.05rem}.ports span{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;opacity:.7}
.gal-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(13rem,1fr));gap:1rem}
.gal-grid figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.gal-grid img{width:100%;aspect-ratio:4/3;object-fit:contain;background:var(--paper-2);display:block}
.gal-grid figcaption{padding:.7rem .9rem;font-size:.88rem}.gal-grid figcaption span{display:block;font-family:var(--mono);font-size:.68rem;color:var(--muted);letter-spacing:.1em}
.gal-search{width:100%;max-width:28rem;padding:.8rem 1rem;border:1px solid var(--line);border-radius:12px;font:inherit;margin-bottom:1rem;background:var(--card)}
@media(max-width:860px){.prod,.letter{grid-template-columns:minmax(0,1fr)}.prod>*{min-width:0}.prod .prose table{display:block;overflow-x:auto;max-width:100%}.tree{position:static}.person-card{grid-template-columns:1fr}.person-card img{max-width:14rem}}""",
})
kit.setup(sys.argv)
kit.CONFIG["logo_html"] = f'<img class="logo wide" src="{u("/images/18f21fe0a_IMG_0164.png")}" alt="Fargo Meridian">'
ABOUT_SUB = [("Corporate Profile", "/About"), ("Vision / Mission / Core Values", "/VisionMission"),
             ("Executive Director's Message", "/ExecutiveDirectorMessage"), ("Global Networks", "/GlobalNetworks")]
kit.CONFIG["nav"] = [
    ("Home", "/"),
    ("About Us", [(t, h, "") for t, h in ABOUT_SUB]),
    ("Products", [(i["label"], "/" + i["page"], "") for i in next(x for x in DATA["Rm"] if x["label"] == "Products")["children"]]),
    ("Contact Us", "/Contact"),
]
kit.CONFIG["footer_cols"] = [
    ("Quick Links", [("Home", "/"), ("About Us", "/About"), ("Global Networks", "/GlobalNetworks"), ("Contact Us", "/Contact")]),
    ("Our Products", [(n["name"], "/" + n["page"]) for n in DATA["$N"]]),
]
kit.CONFIG["footer_extra"] = f'<p style="margin-top:1rem"><a href="mailto:{EMAILS[1]}" style="color:inherit">{EMAILS[1]}</a></p>'


def read(name):
    with open(os.path.join(C, name + ".md"), encoding="utf-8") as f:
        return [l.strip() for l in f.read().split("\n") if l.strip()]


def title_of(name):
    with open(os.path.join(SNAP, name + ".meta.json"), encoding="utf-8") as f:
        t = " ".join(json.load(f)["title"].split())
    return t.replace(" | Fargo Trading", "")


LINK = re.compile(r"^\[https?://[^\]]+\]$")
IMGL = re.compile(r"^\[img: ")

# ---------------------------------------------------------------- photos for product pages (new, by product family)
# Every product page gets a photo of that actual product. "ai-*" images were generated in Gemini where no
# accurate stock photo existed. TODO entries still use the closest real photo until their AI image is made.
PHOTO = {
    "Metals": "coils", "Prime": "coils2", "Ferrous": "coils", "Flat": "coils", "HR": "coils", "HRCoils": "coils",
    "HRSheets": "hrsheet", "CR": "coils2", "CRCoils": "coils2", "CRSheets": "sheets", "ElectroGalvanizedCoils": "coils2",
    "GalvanizedCoils": "coils", "GalvalumeCoils": "coils2", "GalvannealCoils": "coils", "TinplateCoils": "coils2",
    "Long": "rebar", "DeformedBars": "rebar", "MSBillets": "billets", "WireRods": "ai-wirerod",
    "Pipes": "pipes", "MSPipes": "pipes", "MSGalvanizedPipes": "pipes2", "SeamlessPipes": "tubes",
    "NonFerrous": "cathodes", "AluminiumIngots": "ai-alingots", "CopperCathodes": "cathodes", "LeadIngots": "ai-leadingots",
    "NickelCathodes": "ai-nickel", "SSCoils": "coils2", "SSSheets": "sheets", "SSPipes": "sspipes",
    "Secondary": "sheets", "SecondaryFerrous": "sheets", "HRPO": "coils", "GICoils": "coils2", "CoverSheets": "sheets",
    "EGCutSheets": "sheets", "SiliconCoils": "coils", "TinplateSheets": "sheets",  # TODO ai tinplate
    "EGSheets": "sheets", "SecondaryNonFerrous": "ai-alingots", "SecondaryAluminiumIngots": "ai-alingots",
    "SecondaryLeadIngots": "ai-leadingots", "SecondarySSCoils": "coils2",
    "Scrap": "scrap", "ScrapFerrous": "scrap", "RerollableScrap": "sections", "EndPlates": "hrsheet",
    "HalfMoonPipes": "pipes2", "HBeams": "ai-hbeams", "SidePlateCuttings": "scrap",  # TODO ai offcuts
    "HMS": "scrap", "PNS": "scrap", "ShreddedScrap": "cars",  # TODO ai shredded
    "MSTurnings": "turnings", "TyreWireBundles": "tyres",  # TODO ai tyre wire
    "TinplateBundles": "scrap", "ScrapNonFerrous": "mixscrap", "SSScrap": "mixscrap", "SSSolid": "mixscrap",
    "SS430410": "mixscrap", "SS201": "mixscrap", "SS304316": "mixscrap",  # TODO ai stainless scrap
    "SSTurnings": "turnings", "CleanAluminiumExtrusion": "alu",  # TODO ai extrusion
    "AluminiumWheels": "wheel", "MixSSScrap": "mixscrap", "BrassCopperMix": "brass", "UBCScrap": "ai-ubc",
    "LeadScrap": "scrap", "CopperWireScrap": "cuwire", "MixCopperScrap": "cuwire",  # TODO ai copper scrap
    "Foundry": "foundry", "CRCornerCutting": "scrap", "CRBundle": "scrap", "CRPunching": "scrap",
    "CastIronBorings": "turnings", "FoundryPigIron": "ai-pigiron",
    "Skull": "pour", "ProcessedSkull": "pour", "PigIron": "ai-pigiron", "SecondaryPigIron": "ai-pigiron",
    "Plastics": "ai-granules", "Granules": "ai-granules", "HDPE": "ai-granules", "LDPE": "ai-granules", "PP": "ai-granules",
    "Minerals": "mine", "IronOre": "mine", "IronOreLumps": "haul", "IronOreFines": "quarry",
    "MillScale": "ai-millscale", "MillScaleProduct": "ai-millscale",
    "Others": "port", "Coal": "coal", "Rice": "rice", "SoftCommodities": "rice", "UsedTyres": "tyres",
    "Aluminium": "ai-alingots", "AluminiumAlloys": "ai-alloyingots", "AluminiumWireRod": "ai-alwirerod",
    "Brass": "brass", "BrassIngots": "ai-brassingots", "BrassAlloys": "brass",
    "Steel": "ai-slabs", "SteelSlabs": "ai-slabs", "SteelBillets": "billets2", "Copper": "cathodes",
}
# a second shot of the same product, used when sibling cards would otherwise repeat one photo
ALT = {"coils": "coils2", "coils2": "coils", "billets": "billets2", "billets2": "billets", "sheets": "hrsheet",
       "pipes": "pipes2", "pipes2": "pipes", "mixscrap": "scrap", "scrap": "mixscrap"}


def photo_for(name):
    return PHOTO[name[len("Products"):] if name.startswith("Products") else name]


# ---------------------------------------------------------------- product trees
def index(nodes, parent=None, tree=None, out=None):
    out = {} if out is None else out
    for n in nodes:
        out[n["page"]] = {"node": n, "parent": parent, "tree": tree}
        index(n.get("children", []), n, tree, out)
    return out


IDX = {}
IDX.update(index(DATA["km"], tree="km"))
IDX.update(index(DATA["$N"], tree="$N"))
for v in IDX.values():
    v["tree"] = v["tree"]
for p, v in list(IDX.items()):
    v["tree"] = "km" if any(p == x["page"] for x in []) else v["tree"]


def path_to(name):
    out, cur = [], IDX.get(name)
    while cur:
        out.append(cur["node"]["page"])
        cur = IDX.get(cur["parent"]["page"]) if cur["parent"] else None
    return out[::-1]


def tree_html(name):
    roots = DATA[IDX[name]["tree"]]
    open_ = set(path_to(name))

    def walk(nodes):
        h = "<ul>"
        for n in nodes:
            cur = ' aria-current="page"' if n["page"] == name else (' class="open"' if n["page"] in open_ else "")
            h += f'<li><a href="{u("/" + n["page"])}"{cur}>{e(n["name"])}</a>'
            if n.get("children") and n["page"] in open_:
                h += walk(n["children"])
            h += "</li>"
        return h + "</ul>"
    return f'<nav class="tree" aria-label="Product Categories"><b>PRODUCT CATEGORIES</b>{walk(roots)}</nav>'


def content(name):
    """The page's own text after the category sidebar: [(kind, value)]."""
    L = read(name)
    if "### Product Categories" in L:
        i = L.index("### Product Categories") + 1
        while i < len(L) and not (IMGL.match(L[i]) or L[i].startswith("### ") or LINK.match(L[i])):
            i += 1
        L = L[i:]
    else:
        L = L[1:]
    out, rows = [], []
    for x in L:
        if x.startswith("| "):
            rows.append([c.strip() for c in x[2:].split("|")]); continue
        if rows:
            out.append(("table", rows)); rows = []
        if IMGL.match(x) or LINK.match(x):
            continue
        out.append(("h", x[4:]) if x.startswith("### ") else ("p", x))
    if rows:
        out.append(("table", rows))
    return out


def table_html(rows):
    return '<div class="spec"><table>' + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>"


def product_page(name):
    meta = IDX[name]
    node = meta["node"]
    kids = node.get("children", [])
    kid_names = {k["name"] for k in kids}
    photo = photo_for(name)
    crumbs = [("Home", "/"), ("Products", "/Products")]
    for p in path_to(name)[:-1]:
        crumbs.append((IDX[p]["node"]["name"], "/" + p))
    crumbs.append((node["name"], None))
    title = title_of(name)
    h1 = read(name)[0][2:].strip()
    blocks, desc_of, cur = content(name), {}, None
    body_html = ""
    for kind, v in blocks:
        if kind == "h" and v in kid_names:
            cur = v; desc_of[v] = []; continue
        if kind == "p" and cur and not desc_of[cur]:
            desc_of[cur].append(v); continue
        cur = None
        if kind == "h":
            body_html += f"<h3>{e(v)}</h3>"
        elif kind == "p":
            body_html += f'<p{" class=lead" if not body_html else ""}>{e(v)}</p>'
        else:
            body_html += table_html(v)
    cards, used = "", []
    for k in kids:
        ph = photo_for(k["page"])
        if ph in used and ALT.get(ph) and ALT[ph] not in used:
            ph = ALT[ph]
        used.append(ph); k["_photo"] = ph
    if kids:
        cards = '<div class="grid g3" style="margin-bottom:2.5rem">' + "".join(
            f'''<a class="svc rv" href="{u("/" + k["page"])}"><figure>{img(k["_photo"], k["name"], "(max-width: 600px) 100vw, 25vw")}</figure><div class="body"><h3>{e(k["name"])}</h3>{f"<p>{e(desc_of[k['name']][0])}</p>" if desc_of.get(k["name"]) else ""}<span class="arrow-link">View {icon("arrow")}</span></div></a>'''
            for k in kids) + "</div>"
    body = page_hero(h1, "", photo, node["name"], crumbs, label="Products")
    body += f'<section class="section"><div class="wrap prod">{tree_html(name)}<div>{cards}<article class="prose rv">{body_html}</article></div></div></section>'
    body += cta_band("Need a quotation?", "Contact us for any enquiry or quotations request and we will get back to you as soon as possible.", [("/Contact", "Contact Us"), ("mailto:" + EMAILS[0], EMAILS[0])])
    first = next((v for k, v in blocks if k == "p"), "")
    page(name, title, first[:155] or f"{node['name']} — Fargo Meridian Pte. Ltd.", body, active="Products",
         keywords=" ".join(k["name"] for k in kids), og_image=photo + ".jpg")


for name in IDX:
    product_page(name)

# ---------------------------------------------------------------- Products overview
P = read("Products")
cards = ""
for n in DATA["$N"]:
    i = P.index("### " + n["name"], P.index("### " + n["name"]) + 1) if P.count("### " + n["name"]) > 1 else P.index("### " + n["name"])
    cards += f'''<a class="svc rv" href="{u("/" + n["page"])}"><figure>{img(photo_for(n["page"]), n["name"], "(max-width: 600px) 100vw, 25vw")}</figure><div class="body"><h3>{e(n["name"])}</h3><p>{e(P[i + 1])}</p><span class="arrow-link">View {icon("arrow")}</span></div></a>'''
body = page_hero("Products", "", "port", "Containers at a port", [("Home", "/"), ("Products", None)], label="Product Categories")
body += f'<section class="section"><div class="wrap"><div class="grid g4">{cards}</div><p style="margin-top:2rem"><a class="arrow-link" href="{u("/ImageGalleryPage")}">Image Gallery {icon("arrow")}</a></p></div></section>'
page("Products", "Products", "Aluminium, Brass, Steel and Copper from Fargo Meridian Pte. Ltd.", body, featured=True)


# ---------------------------------------------------------------- About section
def about_chips(cur):
    return '<div class="chips-row">' + "".join(f'<a href="{u(h)}"{" aria-current=page" if h == cur else ""}>{e(t)}</a>' for t, h in ABOUT_SUB) + "</div>"


def strip_sub(L):
    return [x for x in L[1:] if not x.startswith("[https://fargomeridian.com/About]") and not IMGL.match(x)]


A = strip_sub(read("About"))
paras = A[A.index("## Corporate Profile") + 1:]
body = page_hero("About Us", "", "sg", "Singapore skyline", [("Home", "/"), ("About Us", None)], label="Corporate Profile")
body += f'''<section class="section"><div class="wrap">{about_chips("/About")}<div class="split" style="align-items:start">
  <div class="rv"><h2>Corporate Profile</h2><p class="lead">{e(paras[0])}</p>{"".join(f"<p>{e(p)}</p>" for p in paras[1:3])}</div>
  <div class="rv"><div class="photo">{img("handshake", "Business partners shaking hands", "(max-width: 860px) 100vw, 50vw")}</div>{"".join(f"<p style='margin-top:1.2rem'>{e(p)}</p>" for p in paras[3:])}</div>
</div></div></section>'''
page("About", "About", paras[0][:155], body, active="About Us", featured=True)

V = strip_sub(read("VisionMission"))
blocks = []
for i, x in enumerate(V):
    if x.startswith("## "):
        blocks.append((x[3:], V[i + 1]))
vphotos = ["port", "scrap", "handshake"]
vc = "".join(f'<article class="svc rv"><figure>{img(vphotos[k], h, "(max-width: 860px) 100vw, 33vw")}</figure><div class="body"><span class="idx">{k + 1:02d}</span><h3>{e(h)}</h3><p>{e(p)}</p></div></article>' for k, (h, p) in enumerate(blocks))
body = page_hero("Vision / Mission / Core Values & Corporate Culture", "", "portair", "Container yard from above", [("Home", "/"), ("About Us", "/About"), ("Vision / Mission", None)], label="About Us")
body += f'<section class="section"><div class="wrap">{about_chips("/VisionMission")}<div class="grid g3">{vc}</div></div></section>'
page("VisionMission", title_of("VisionMission"), blocks[0][1][:155], body, active="About Us")

M = strip_sub(read("ExecutiveDirectorMessage"))
def mail_links(x):
    return re.sub(r"\[mailto:([^\]]+)\] \1", lambda m: f'<a href="mailto:{m.group(1)}">{m.group(1)}</a>', e(x))


letter = "".join(f"<p>{mail_links(x)}</p>" for x in M[:-1])
body = page_hero("Executive Director's Message", "", None, "", [("Home", "/"), ("About Us", "/About"), ("Executive Director's Message", None)], label="About Us")
body += f'''<section class="section"><div class="wrap">{about_chips("/ExecutiveDirectorMessage")}<div class="letter">
  <figure class="rv" style="margin:0"><img src="{u("/images/bf0e8f5eb_Lerner.png")}" alt="Evgeni Lerner - Executive Director" width="1024" height="1024"><figcaption style="margin-top:.8rem"><b>Evgeni Lerner</b><br><span style="color:var(--muted)">Executive Director</span></figcaption></figure>
  <article class="prose rv" style="font-size:1.08rem">{letter}<p>Sincerely yours,<br><b>Evgeni Lerner</b><br>Executive Director</p></article>
</div></div></section>'''
page("ExecutiveDirectorMessage", title_of("ExecutiveDirectorMessage"), "A message from Evgeni Lerner, Executive Director of Fargo Meridian Pte. Ltd.", body, active="About Us", og_image="images/bf0e8f5eb_Lerner.png")

MG = strip_sub(read("Management"))
people, i = [], 0
PORTRAIT = {"Mr. Rajiv Nair": "photo-1560250097-0b93528c311a", "Ms. Linda Tan": "photo-1573496359142-b8d87734a5a2",
            "Mr. Arjun Mehta": "photo-1507003211169-0a1dd7228f2d", "Mr. Kevin Lim": "photo-1472099645785-5658abf4ff4e",
            "Ms. Priya Chandran": "photo-1580489944761-15a19d654956"}
while i < len(MG):
    if MG[i].startswith("### "):
        people.append((MG[i][4:], MG[i + 1], MG[i + 2], MG[i + 3])); i += 4
    else:
        i += 1
pc = "".join(f'''<article class="person-card rv"><img src="{u("/images/unsplash/" + PORTRAIT[n] + "-w250-h320-fitcrop.jpg")}" alt="{e(n)}" loading="lazy" width="250" height="320">
<div><h3>{e(n)}</h3><p class="role">{e(r)}</p><p class="quals">{e(q)}</p><p>{e(b)}</p></div></article>''' for n, r, q, b in people)
body = page_hero("Management", "", None, "", [("Home", "/"), ("About Us", "/About"), ("Management", None)], label="About Us")
body += f'<section class="section"><div class="wrap">{about_chips("")}<div class="people">{pc}</div></div></section>'
page("Management", title_of("Management"), "The management team of Fargo Meridian Pte. Ltd.", body, active="About Us")

GN = strip_sub(read("GlobalNetworks"))
gtext = GN[-1]
ports = "".join(f'<div><b>{e(p["name"])}</b><span>{e(p["country"].upper())}</span></div>' for p in DATA["Br"])
body = page_hero("Global Networks", "", "portair", "Shipping containers from above", [("Home", "/"), ("About Us", "/About"), ("Global Networks", None)], label="Worldwide Presence")
body += f'''<section class="section"><div class="wrap">{about_chips("/GlobalNetworks")}<div class="split">
  <div class="rv"><h2>Our Global Presence</h2><p class="lead">{e(gtext)}</p></div>
  <figure class="rv" style="margin:0"><img src="{u("/images/976d4c986_image.png")}" alt="World Map" style="width:100%;border-radius:var(--radius);box-shadow:var(--shadow)" width="1024" height="683"></figure>
</div></div></section>
<section class="section dark"><div class="wrap"><div class="section-head"><div><span class="label">Key Ports</span><h2>Key Ports</h2></div><p></p></div><div class="ports">{ports}</div></div></section>'''
page("GlobalNetworks", title_of("GlobalNetworks"), gtext[:155], body, active="About Us", featured=True)

AO = read("AssociatedOperation")
lead = AO[1]
feats, i = [], 2
while AO[i].startswith("### "):
    feats.append((AO[i][4:], AO[i + 1])); i += 2
big = []
for j, x in enumerate(AO):
    if x.startswith("### ") and j + 1 < len(AO) and len(AO[j + 1]) > 120:
        big.append((x[4:], AO[j + 1], AO[j + 2]))
integ = AO[AO.index("## Integrated Operations") + 1:]
fc = "".join(f'<div class="card rv"><span class="idx">{k + 1:02d}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>' for k, (h, p) in enumerate(feats))
bc = ""
for k, (h, p, more) in enumerate(big):
    link = "/GlobalNetworks" if h == "Global Networks" else None
    tail = f'<span class="arrow-link">{e(more.rstrip(" →"))} {icon("arrow")}</span>' if link else ""
    tag = ("a", f' href="{u(link)}"') if link else ("article", "")
    bc += f'<{tag[0]} class="svc rv"{tag[1]}><figure>{img(["factory", "port"][k], h, "(max-width: 860px) 100vw, 50vw")}</figure><div class="body"><h3>{e(h)}</h3><p>{e(p)}</p>{tail}</div></{tag[0]}>'
body = page_hero(AO[0][2:], lead, "factory", "Industrial processing plant", [("Home", "/"), ("Associated Operation", None)], label="Operations")
body += f'''<section class="section"><div class="wrap"><div class="grid g4">{fc}</div></div></section>
<section class="section alt"><div class="wrap"><div class="grid g2">{bc}</div></div></section>
<section class="section"><div class="wrap split"><div class="rv"><h2>Integrated Operations</h2></div><div class="rv">{"".join(f"<p class='lead'>{e(p)}</p>" if k == 0 else f"<p>{e(p)}</p>" for k, p in enumerate(integ))}</div></div></section>'''
page("AssociatedOperation", title_of("AssociatedOperation"), lead[:155], body)

# ---------------------------------------------------------------- Image Gallery (original pictures, kept)
def local(src):
    m = re.search(r"/([0-9a-f]{9}_[^/?]+)$", src)
    if m:
        return u("/images/" + m.group(1))
    m = re.search(r"(photo-[0-9a-f-]+)\?w=(\d+)&h=(\d+)&fit=crop(?:&sig=(\w+))?", src)
    return u(f"/images/unsplash/{m.group(1)}-w{m.group(2)}-h{m.group(3)}-fitcrop{('-sig' + m.group(4)) if m.group(4) else ''}.jpg")


gcats = []
for g in DATA["BN"]:
    if g["category"] not in gcats:
        gcats.append(g["category"])
btns = '<button type="button" data-filter="all" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-filter="{slugify(c)}" aria-pressed="false">{e(c)}</button>' for c in gcats)
figs = "".join(f'<figure class="g-item" data-service="{slugify(g["category"])}" data-name="{e((g["alt"] + " " + g["id"]).lower())}"><a href="{local(g["src"])}"><img src="{local(g["src"])}" alt="{e(g["alt"])}" loading="lazy"></a><figcaption>{e(g["alt"])}<span>{e(g["id"].upper())} · {e(g["category"].upper())}</span></figcaption></figure>' for g in DATA["BN"])
body = page_hero("Image Gallery", f"{len(DATA['BN'])} images across the site", None, "", [("Home", "/"), ("Products", "/Products"), ("Image Gallery", None)], label="Gallery")
body += f'''<section class="section"><div class="wrap"><label class="sr-only" for="g-q">Search images</label><input id="g-q" class="gal-search" type="search" placeholder="Search images by name or ID...">
<div class="filters" role="group" aria-label="Filter by category">{btns}</div><div class="gal-grid">{figs}</div></div></section>
<script>(function(){{var q=document.getElementById("g-q");q.addEventListener("input",function(){{var v=q.value.trim().toLowerCase();document.querySelectorAll(".g-item").forEach(function(f){{f.style.display=!v||f.getAttribute("data-name").indexOf(v)>-1?"":"none";}});}});}})();</script>'''
page("ImageGalleryPage", title_of("ImageGalleryPage"), "Image gallery of Fargo Meridian Pte. Ltd.", body, active="Products")

# ---------------------------------------------------------------- Contact
body = page_hero("Contact Us", "Contact us for any enquiry or quotations request and we will get back to you as soon as possible.", "sg", "Singapore skyline", [("Home", "/"), ("Contact Us", None)], label="Get in Touch")
body += f'''<section class="section"><div class="wrap split" style="align-items:start">
  <div><ul class="contact-list">
    <li class="contact-item rv"><span>{icon("pin")}</span><div><b>Address</b><p>463 Crawford Lane<br>#02-11, Singapore 190463</p></div></li>
    <li class="contact-item rv"><span>{icon("phone")}</span><div><b>Phone</b><p><a href="tel:+6582803971">+65 8280 3971</a></p></div></li>
    <li class="contact-item rv"><span>{icon("phone")}</span><div><b>Fax</b><p>+65 8280 3971</p></div></li>
    <li class="contact-item rv"><span>{icon("mail")}</span><div><b>Mail</b><p><a href="mailto:{EMAILS[0]}">{EMAILS[0]}</a><br><a href="mailto:{EMAILS[1]}">{EMAILS[1]}</a></p></div></li>
  </ul>{map_embed()}</div>
  <div class="form-card"><div class="form-body"><h3 style="font-size:1.6rem">Get in touch</h3><p style="color:var(--muted)">Please fill out the form below for any enquiry you have or for quotation request.</p><form id="contact-form" novalidate>
    <div class="field"><label for="c-name">Name <i>*</i></label><input id="c-name" name="name" placeholder="Your name" required autocomplete="name"></div>
    <div class="field"><label for="c-email">E-mail <i>*</i></label><input id="c-email" name="email" type="email" placeholder="Your e-mail" required autocomplete="email"></div>
    <div class="field"><label for="c-subject">Subject</label><input id="c-subject" name="subject" placeholder="Subject"></div>
    <div class="field"><label for="c-msg">Message <i>*</i></label><textarea id="c-msg" name="message" placeholder="Message" required></textarea></div>
    <button class="btn" type="submit">Send {icon("arrow")}</button>
    <p class="form-note">Sending opens your email program with your message addressed to {EMAILS[0]}.</p></form></div>
    <div class="form-done" role="status">{icon("check")}<h3>Thank you</h3><p>Thank you for your message. We will get back to you as soon as possible.</p></div></div>
</div></section>'''
page("Contact", "Contact", "463 Crawford Lane, #02-11, Singapore 190463 · +65 8280 3971 · info@fargomeridian.com", body, keywords="contact address phone fax email singapore", featured=True)

# ---------------------------------------------------------------- Home
H = read("Home")
overview = H[H.index("### Fargo Meridian Pte. Ltd.") + 1]
network = H[H.index("### Global Networks") + 1]
pc = "".join(f'''<a class="svc rv" href="{u("/" + n["page"])}"><figure>{img(photo_for(n["page"]), n["name"], "(max-width: 600px) 100vw, 25vw")}</figure><div class="body"><span class="idx">{k + 1:02d}</span><h3>{e(n["name"])}</h3><p>{e(P[P.index("### " + n["name"]) + 1])}</p><span class="arrow-link">View {icon("arrow")}</span></div></a>''' for k, n in enumerate(DATA["$N"]))
body = f'''<section class="hero">{img("sg", "Singapore skyline", eager=True)}<div class="wrap">
  <span class="label">Fargo Meridian Pte. Ltd.</span>
  <h1>Your Trusted <em>Partner</em></h1>
  <p class="lead">Metals, Minerals, Plastics, and Soft Commodities — traded internationally from Singapore.</p>
  <div class="btn-row"><a class="btn" href="{u("/Products")}">Our Products {icon("arrow")}</a><a class="btn ghost" href="{u("/Contact")}">Contact us</a></div>
</div></section>
<section class="section"><div class="wrap split">
  <div class="rv"><span class="label">Company Overview</span><h2>Fargo Meridian Pte. Ltd.</h2><p class="lead">{e(overview)}</p><a class="arrow-link" href="{u("/About")}">Learn more {icon("arrow")}</a></div>
  <div class="photo tall rv">{img("coils", "Steel coils in a warehouse", "(max-width: 860px) 100vw, 50vw")}</div>
</div></section>
<section class="section alt"><div class="wrap"><div class="section-head"><div><span class="label">Products</span><h2>Product Categories</h2></div><p><a class="arrow-link" href="{u("/Products")}">All products {icon("arrow")}</a></p></div><div class="grid g4">{pc}</div></div></section>
<section class="section dark"><div class="wrap split">
  <div class="rv"><span class="label">Worldwide Presence</span><h2>Global Networks</h2><p class="lead">{e(network)}</p><a class="btn" href="{u("/GlobalNetworks")}">View network {icon("arrow")}</a></div>
  <div class="ports rv">{"".join(f'<div><b>{e(p["name"])}</b><span>{e(p["country"].upper())}</span></div>' for p in DATA["Br"][:8])}</div>
</div></section>
<section class="section tight"><div class="wrap"><div class="cta rv"><div><span class="label">Get in Touch</span><h2>Contact Us</h2><p>{e(ADDRESS)}<br>Tel: +65 8280 3971<br>{EMAILS[0]} · {EMAILS[1]}</p></div><div class="btn-row"><a class="btn" href="{u("/Contact")}">Contact us {icon("arrow")}</a></div></div></div></section>'''
page("", "Fargo Trading", overview[:155], body, active="/", aliases=("Home",), featured=True)

kit.finish()
