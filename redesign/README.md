# fargomeridian.com — redesign

A new design for fargomeridian.com. All 118 original pages are kept at the same addresses (`/`, `/Home`, `/About`,
`/VisionMission`, `/ExecutiveDirectorMessage`, `/Management`, `/GlobalNetworks`, `/AssociatedOperation`, `/Products`,
`/ImageGalleryPage`, `/Contact` and every `/Products...` page), with the same words and specification tables, and the
same two Product Categories trees (taken from `source-snapshot/data.json`). Layout and photos are new.

Kept from the original, unchanged (files in `redesign/static/images/`, copied from `site/images/`):
- the Fargo Meridian logo and favicon;
- Evgeni Lerner's photo on the Executive Director's Message page;
- the Management portraits;
- the world map on Global Networks;
- the Image Gallery page, which shows the site's original 36 pictures with the same search and categories.

How to build: `python3 -I redesign/build.py` writes `redesign/dist/` (what gets hosted). For a preview under a
sub-path: `python3 -I redesign/build.py --base /fargomeridian.com`. `redesign/kit/` is the shared page kit used by
all the redesigned sites. New photos are free-licence Unsplash photos, listed in `photo-credits.tsv`.

Differences from the original, on purpose:
- Product pages show new photos by product family instead of the photos linked from pmisg.com (another company's
  site; those links now answer "forbidden").
- The home page's picture slider and the Global Networks port slider are replaced by a still photo and a list of the
  15 key ports.
- "Learn More" on Associated Operation pointed to /ProcessingFacility, a page that does not exist on the live site;
  that card is shown without the broken link.
- The contact form opens the visitor's email program addressed to info@fargomeridian.com.
- Management and Associated Operation are still not linked from the menus, as on the original.

The live site and DNS are unchanged. The exact copy stays on `main`.
