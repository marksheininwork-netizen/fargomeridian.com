# Fargo Meridian website

Static copy of https://fargomeridian.com (Fargo Meridian Pte. Ltd.), moved off Base44. The deployable site is in `site/`.
See [MIGRATION.md](MIGRATION.md) for how it is built, the page-by-page check against the live site and open points.

- Rebuild: `python3 -I scripts/build.py`, then check: `python3 -I scripts/parity.py`
- Images: run the **Fetch images** workflow once (Actions tab) to copy the site's own pictures into `site/images`.
- Preview: GitHub Pages workflow (`.github/workflows/pages.yml`), once Pages is turned on for this repo.
- Nothing here changes the live domain or DNS.
