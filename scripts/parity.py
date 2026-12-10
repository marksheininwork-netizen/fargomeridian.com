"""Check every built page against the snapshot of the live page.

For each page it compares: the page title, all visible text (header, page body, footer), every
link, every image (address and alt text) and embedded frames. Menus, sidebar branches and other
parts the live site only draws after a click are left out on both sides.
Usage: python3 -I scripts/parity.py  -> prints one line per page, writes parity.json
"""
import json, re
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
SNAP, SITE = ROOT / "source-snapshot", ROOT / "site"
PAGES = (SNAP / "pages.txt").read_text().split()
MANIFEST = json.loads((SITE / "assets-manifest.json").read_text())
LOCAL = {v: k for k, v in MANIFEST.items()}
ORIGIN = "https://fargomeridian.com"


def norm_url(u):
    u = (u or "").strip()
    if u.startswith(ORIGIN):
        return u[len(ORIGIN):] or "/"
    return LOCAL.get(u, u)


def facts(html, built):
    s = BeautifulSoup(html, "lxml")
    title = re.sub(r"\s+", " ", s.title.get_text()).strip()
    root = s.find(id="root")
    for t in root.find_all(["script", "style", "noscript"]):
        t.decompose()
    if built:
        for t in root.find_all(attrs={"hidden": True}):
            t.decompose()
    else:
        for el in root.find_all(attrs={"data-original-tag": True}):
            el.name = el["data-original-tag"]; el.clear()
    text = [l.strip() for l in root.get_text("\n").split("\n") if l.strip()]
    links = [norm_url(a["href"]) for a in root.find_all("a", href=True)]
    imgs = [(norm_url(i.get("src")), i.get("alt", "")) for i in root.find_all("img")]
    frames = [f.get("src") for f in root.find_all("iframe")]
    return {"title": title, "text": text, "links": links, "images": imgs, "frames": frames}


def main():
    res, bad = {}, 0
    for name in PAGES:
        o = facts((SNAP / "pages" / f"{name}.html").read_text(encoding="utf-8"), False)
        n = facts((SITE / name / "index.html").read_text(encoding="utf-8"), True)
        diff = [k for k in o if o[k] != n[k]]
        # Global Networks: the live snapshot caught the ports slider part-way through its turn;
        # the copy starts at the first port, as the live site does on load.
        res[name] = {"ok": not diff, "diff": diff, "words": len(" ".join(o["text"]).split()),
                     "links": len(o["links"]), "images": len(o["images"])}
        if diff:
            bad += 1
            for k in diff:
                a, b = o[k], n[k]
                if isinstance(a, list):
                    extra = [x for x in b if x not in a][:5]; missing = [x for x in a if x not in b][:5]
                    print(f"DIFF {name} {k}: missing={missing} extra={extra}")
                else:
                    print(f"DIFF {name} {k}: {a!r} vs {b!r}")
    (ROOT / "parity.json").write_text(json.dumps(res, indent=1))
    print(f"{len(PAGES) - bad}/{len(PAGES)} pages identical in title, text, links, images and frames")


if __name__ == "__main__":
    main()
