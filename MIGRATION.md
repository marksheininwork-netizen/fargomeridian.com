# Migration notes: fargomeridian.com

Source: the live Base44 site, captured page by page on 2026-12-09 (rendered HTML of all 118 pages in
the site's own page list, all answered 200). Snapshots are in `source-snapshot/pages/`; the menus, sidebar
trees, sliders and gallery list were taken from the site's own code into `source-snapshot/data.json`.
The stylesheet is the live site's compiled CSS, unchanged (`site/assets/site.css`).

## How the copy is built
- `scripts/build.py` turns each snapshot into `site/<Page>/index.html` at the same address (`/About`, `/ProductsBrass`, ...);
  `/` and `/Home` both show the home page, as on the live site.
- Base44's runtime, analytics, visitor tracking and consent scripts are removed. No tracking is added.
- `scripts/site.js` (no outside calls) redoes what the app did on click: About Us and Products menus, mobile menu,
  both Product Categories sidebars, home picture slider (5 s), Global Networks ports slider (3 s), product photo
  viewer, Image Gallery (categories, search, viewer) and the contact form's thank-you note.
- `site/404.html`: addresses in any letter case open the right page (`/about` -> `/About`), as on the live site;
  anything else shows the same "Page Not Found" screen.
- The Google Maps embed on Contact Us uses the same map address as the live site.

## Page-by-page check (118 of 118 match)
`scripts/parity.py` compares each built page with its live snapshot: title, all visible text, every link,
every image (address and alt text) and the map frame. `scripts/site.js` was also exercised in a simulated
browser (jsdom): menus, sidebars, sliders, viewers, gallery filter and search, contact form all passed.
Layout uses the live CSS and markup unchanged, but has not been checked side by side in a real browser.

| Page | Result | Words | Links | Images |
|---|---|---|---|---|
| /About | match | 304 | 15 | 3 |
| /AssociatedOperation | match | 263 | 13 | 3 |
| /Contact | match | 90 | 11 | 2 |
| /ExecutiveDirectorMessage | match | 201 | 17 | 2 |
| /GlobalNetworks | match | 129 | 15 | 3 |
| / | match | 146 | 14 | 13 |
| /ImageGalleryPage | match | 50 | 11 | 37 |
| /Management | match | 408 | 15 | 6 |
| /Products | match | 78 | 19 | 5 |
| /ProductsAluminium | match | 146 | 21 | 5 |
| /ProductsAluminiumAlloys | match | 123 | 18 | 2 |
| /ProductsAluminiumIngots | match | 125 | 18 | 2 |
| /ProductsAluminiumWheels | match | 107 | 11 | 2 |
| /ProductsAluminiumWireRod | match | 137 | 18 | 2 |
| /ProductsBrass | match | 132 | 19 | 2 |
| /ProductsBrassAlloys | match | 135 | 17 | 2 |
| /ProductsBrassCopperMix | match | 106 | 11 | 4 |
| /ProductsBrassIngots | match | 127 | 17 | 2 |
| /ProductsCR | match | 82 | 13 | 3 |
| /ProductsCRBundle | match | 99 | 11 | 2 |
| /ProductsCRCoils | match | 152 | 11 | 2 |
| /ProductsCRCornerCutting | match | 116 | 11 | 4 |
| /ProductsCRPunching | match | 92 | 11 | 4 |
| /ProductsCRSheets | match | 152 | 11 | 2 |
| /ProductsCastIronBorings | match | 89 | 11 | 2 |
| /ProductsCleanAluminiumExtrusion | match | 108 | 11 | 4 |
| /ProductsCoal | match | 88 | 11 | 4 |
| /ProductsCopper | match | 123 | 17 | 2 |
| /ProductsCopperCathodes | match | 160 | 16 | 2 |
| /ProductsCopperWireScrap | match | 116 | 11 | 4 |
| /ProductsCoverSheets | match | 101 | 11 | 2 |
| /ProductsDeformedBars | match | 125 | 11 | 4 |
| /ProductsEGCutSheets | match | 99 | 11 | 2 |
| /ProductsEGSheets | match | 99 | 11 | 2 |
| /ProductsElectroGalvanizedCoils | match | 88 | 11 | 3 |
| /ProductsEndPlates | match | 119 | 11 | 2 |
| /ProductsFerrous | match | 57 | 14 | 4 |
| /ProductsFlat | match | 85 | 18 | 8 |
| /ProductsFoundry | match | 84 | 16 | 6 |
| /ProductsFoundryPigIron | match | 92 | 11 | 2 |
| /ProductsGICoils | match | 106 | 11 | 2 |
| /ProductsGalvalumeCoils | match | 85 | 11 | 3 |
| /ProductsGalvanizedCoils | match | 85 | 11 | 3 |
| /ProductsGalvannealCoils | match | 87 | 11 | 3 |
| /ProductsGranules | match | 74 | 11 | 11 |
| /ProductsHBeams | match | 112 | 11 | 2 |
| /ProductsHDPE | match | 66 | 11 | 2 |
| /ProductsHMS | match | 93 | 11 | 2 |
| /ProductsHR | match | 82 | 13 | 3 |
| /ProductsHRCoils | match | 157 | 11 | 2 |
| /ProductsHRPO | match | 105 | 11 | 2 |
| /ProductsHRSheets | match | 157 | 11 | 2 |
| /ProductsHalfMoonPipes | match | 105 | 11 | 2 |
| /ProductsIronOre | match | 64 | 13 | 3 |
| /ProductsIronOreFines | match | 96 | 11 | 4 |
| /ProductsIronOreLumps | match | 105 | 11 | 4 |
| /ProductsLDPE | match | 66 | 11 | 2 |
| /ProductsLeadIngots | match | 123 | 11 | 2 |
| /ProductsLeadScrap | match | 108 | 11 | 2 |
| /ProductsLong | match | 69 | 14 | 4 |
| /ProductsMSBillets | match | 165 | 11 | 2 |
| /ProductsMSGalvanizedPipes | match | 117 | 11 | 2 |
| /ProductsMSPipes | match | 137 | 11 | 2 |
| /ProductsMSTurnings | match | 94 | 11 | 2 |
| /ProductsMetals | match | 51 | 14 | 4 |
| /ProductsMillScale | match | 55 | 12 | 2 |
| /ProductsMillScaleProduct | match | 115 | 11 | 2 |
| /ProductsMinerals | match | 53 | 13 | 3 |
| /ProductsMixCopperScrap | match | 107 | 11 | 2 |
| /ProductsMixSSScrap | match | 120 | 11 | 2 |
| /ProductsNickelCathodes | match | 157 | 11 | 2 |
| /ProductsNonFerrous | match | 87 | 18 | 8 |
| /ProductsOthers | match | 61 | 15 | 5 |
| /ProductsPNS | match | 84 | 11 | 2 |
| /ProductsPP | match | 65 | 11 | 2 |
| /ProductsPigIron | match | 54 | 12 | 2 |
| /ProductsPipes | match | 71 | 14 | 4 |
| /ProductsPlastics | match | 57 | 15 | 5 |
| /ProductsPrime | match | 54 | 13 | 3 |
| /ProductsProcessedSkull | match | 87 | 11 | 4 |
| /ProductsRerollableScrap | match | 94 | 15 | 5 |
| /ProductsRice | match | 81 | 11 | 2 |
| /ProductsSS201 | match | 121 | 11 | 2 |
| /ProductsSS304316 | match | 129 | 11 | 2 |
| /ProductsSS430410 | match | 155 | 11 | 4 |
| /ProductsSSCoils | match | 150 | 11 | 2 |
| /ProductsSSPipes | match | 128 | 11 | 2 |
| /ProductsSSScrap | match | 88 | 13 | 3 |
| /ProductsSSSheets | match | 150 | 11 | 2 |
| /ProductsSSSolid | match | 113 | 14 | 4 |
| /ProductsSSTurnings | match | 114 | 11 | 2 |
| /ProductsScrap | match | 52 | 13 | 3 |
| /ProductsScrapFerrous | match | 87 | 18 | 8 |
| /ProductsScrapNonFerrous | match | 109 | 20 | 10 |
| /ProductsSeamlessPipes | match | 124 | 11 | 2 |
| /ProductsSecondary | match | 52 | 13 | 3 |
| /ProductsSecondaryAluminiumIngots | match | 115 | 11 | 2 |
| /ProductsSecondaryFerrous | match | 92 | 18 | 8 |
| /ProductsSecondaryLeadIngots | match | 83 | 11 | 2 |
| /ProductsSecondaryNonFerrous | match | 70 | 14 | 4 |
| /ProductsSecondaryPigIron | match | 91 | 11 | 2 |
| /ProductsSecondarySSCoils | match | 82 | 11 | 2 |
| /ProductsShreddedScrap | match | 82 | 11 | 5 |
| /ProductsSidePlateCuttings | match | 121 | 11 | 2 |
| /ProductsSiliconCoils | match | 97 | 11 | 2 |
| /ProductsSkull | match | 51 | 12 | 2 |
| /ProductsSoftCommodities | match | 73 | 11 | 6 |
| /ProductsSteel | match | 132 | 19 | 2 |
| /ProductsSteelBillets | match | 123 | 17 | 2 |
| /ProductsUBCScrap | match | 102 | 11 | 4 |
| /ProductsSteelSlabs | match | 127 | 17 | 2 |
| /ProductsTinplateBundles | match | 85 | 11 | 2 |
| /ProductsTinplateCoils | match | 85 | 11 | 3 |
| /ProductsTinplateSheets | match | 113 | 11 | 4 |
| /ProductsTyreWireBundles | match | 122 | 11 | 4 |
| /ProductsUsedTyres | match | 87 | 11 | 7 |
| /ProductsWireRods | match | 126 | 11 | 2 |
| /VisionMission | match | 162 | 15 | 4 |

## Open points
1. **Images.** 45 pictures (18 on Base44's storage, 27 from Unsplash) are listed in `site/assets-manifest.json` and are
   copied in by the **Fetch images** workflow; until it runs, those pictures will not show on a preview.
2. **193 product photos load from pmisg.com**, another company's website, exactly as on the live site. They are left
   pointing there; if that site changes, they will break. Copying them in would mean hosting another company's photos.
3. **Contact form sends nothing**, on the live site or here: it shows "Thank you for your message!..." and clears the fields.
4. **Image Gallery "Manage Images"**: the live site checks a password that is written into its public code, and its
   delete only hides pictures until the page is reloaded. This copy keeps the button and box but does not carry that
   password, so it always answers "Incorrect password".
5. **Broken link kept as is**: Associated Operation links to `/ProcessingFacility`, which does not exist on the live site
   either (it shows "Page Not Found").
6. The live site's `manifest.json` (Base44 app manifest) is not copied. The favicon is kept.
7. DNS and the live domain are untouched.
