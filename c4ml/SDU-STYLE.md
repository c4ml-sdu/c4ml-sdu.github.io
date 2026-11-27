# SDU brand style for the C4ML website

The site ships with two visual identities:

| Style | File | How to enable |
| --- | --- | --- |
| **SDU identity** (default) | `assets/css/sdu.css` | `brand_style: sdu` in `_config.yml` |
| **Classic C4ML** (backup) | `assets/css/main.css` | `brand_style: classic` |

`main.css` is unchanged and a byte-identical copy is kept as
`assets/css/main-classic.css`. The SDU layer is loaded *after* `main.css`, so
removing the flag restores the original site exactly: the SDU logo lockup,
the C4ML hero mark, fonts and Open Graph card are only emitted when
`brand_style: sdu`.

The reference is the official guide at
<https://designguide.sdu.dk/brandguide_en/> (2026 edition). Section numbers
below refer to that guide.

## What the SDU layer does

| Guide | Implementation |
| --- | --- |
| **01 Logo** | Official 2026 English logo (with full name) in the header, black on white and white on black. Official white lockup in the footer. The unit name (C4ML) sits in the opposite corner in the footer. Proportions are locked by height-only sizing; the header padding and the divider gap enforce the free zone (1× D vertically, 2× D horizontally). |
| **02 Typography** | LL Brown Pro regular + bold for display, UI and short copy; Lyon Text regular/italic/bold for long-form article copy, bios, abstracts and project descriptions. Both families are self-hosted as WOFF2 and used with SDU's permission. Arial and Georgia remain the fallbacks, and all Google Fonts were removed. |
| **03 Colour** | Black and white carry the structure, with large colour fields on every page: sand `#DDCBA4` for page heroes and the funding band, rose `#E1BBB4` for the Campus Odense band, orange `#E07E3C` for primary buttons and eyebrow markers. The four research fronts are full-width colour blocks in sand, rose, light green and yellow, with white icon tiles; orange carries only actions and eyebrow markers. The C4ML hero mark keeps its own palette, and its three points use C4ML green, blue and violet. No coloured type anywhere: text is black on colour or white on black. |
| **04 Grid** | One 1240px measure and one left edge shared by header, page hero and every band. Asymmetric 1.12/0.88 hero, 4-column research rule, 2-column split bands, 12-column rhythm at desktop. The perspective grid is used as an invisible alignment guide only. |
| **05 Icons** | Thin 1.6–1.8px line icons in square 1px frames. No filled or duotone icons. |
| **06 Photos** | Full-bleed, hard-edged photography with a white text plate overlapping the image (the SDU block system). One official SDU brand-pool photograph is in use: the human–machine learning band on the home page. The Campus Odense aerial anchors the campus band and is credited under CC BY-SA 4.0. The research page uses no photograph; its thesis is carried by a black type block and a colour-coded index to the four fronts. Every image that remains carries an on-page credit. |
| **07 Layout** | Square corners, no shadows, no gradients, no hover lifts. One idea per band. |
| **08 Social** | `assets/images/sdu/og-image.png` — white logo centred on black, 1200×630. |
| **09 Units** | The centre's own C4ML mark sits beside the name in the header and in the footer, opposite the SDU logo, following the unit rule that both marks appear together and ideally in opposite corners (09.4). On the home page the mark appears again at hero scale, transparent and in its own colours, inside a dashed ring that switches between black and white with the theme. The three research themes orbit slowly along the ring as C4ML-coloured points, and the labels below repeat the same colours. |
| **10 Campaign** | Black bands with white type for the "bite" moments: the founding-groups band, the research thesis band, the CTA and the footer. |

Dark mode is a black ground with white type; the sand, rose, yellow and
light-green blocks stay coloured and keep black type, and the primary action
stays orange. It stays inside the
identity: black and white remain the primary colours, but colour fields carry
a large share of both modes, and colour is still used on surfaces, never on
type.

## Assets

- `assets/images/sdu/sdu-logo-en.svg` — official primary logo, tight viewBox,
  black. Cropped from the 2026 package (`sdu_logo-2026-logopakke/primært logo/`).
- `assets/images/sdu/sdu-logo-en-white.svg` — negative version for black.
- `assets/images/sdu/sdu-symbol.svg`, `sdu-symbol-white.svg` — official
  wordmark without the full name (kept for future use).
- `assets/images/sdu/og-image.svg/.png` — social card.
- `assets/fonts/brown-regular.woff2`, `brown-bold.woff2` — LL Brown Pro,
  self-hosted, used with permission. Preloaded in `_includes/head.html`.
- `assets/fonts/lyon-regular.woff2`, `lyon-regular-italic.woff2`,
  `lyon-bold.woff2`, `lyon-bold-italic.woff2` — Lyon Text, taken from SDU's
  own web-font files (`sdu.dk/resources/fonts/sdu/`) and converted from WOFF
  to WOFF2. Loaded on demand by `--font-serif`.
- `assets/images/c4ml-logo.svg` — the C4ML mark used at hero scale and in
  the header/footer lockups. `c4ml-logo-1200.png/.webp` and the smaller WebP
  sizes are raster derivatives for social previews and legacy use.
- `assets/images/sdu/photo-human-machine.webp` — human hand and robotic hand
  in the robotics lab. Photo: Lasse Bech Martinussen / SDU.
- `assets/images/sdu/campus-odense.webp` — aerial of SDU Odense, used in the
  Campus Odense band. Photo: Mantabi / Wikimedia Commons, CC BY-SA 4.0
  (cropped).
- `assets/css/sdu.css` — the brand layer, with the guideline mapping in its
  header comment.

## Licensed material and attribution

1. **LL Brown Pro.** The WOFF2 files are self-hosted with permission for this
   site. The SDU licence is not transferable: do not copy these files into
   other projects or redistribute them, and keep Arial as the fallback.
2. **Lyon Text.** The WOFF2 files are self-hosted with permission for this
   site, sourced from SDU's own web fonts. Permission also covers the
   deployment of this site at `c4ml.sdu.dk`. The licence is not transferable:
   do not copy the files into other projects or redistribute them. If the
   licence ever lapses, delete the four `lyon-*.woff2` files and the
   `@font-face` blocks; `--font-serif` falls back to Georgia automatically.
3. **SDU photography.** The human–machine band is an SDU brand-platform
   photograph (copyright SDU, photographer Lasse Bech Martinussen). Keep the
   credit line when replacing or re-cropping, and do not reuse it outside SDU
   material.
4. **Campus Odense aerial.** `campus-odense.webp` is by Mantabi, licensed
   CC BY-SA 4.0 via Wikimedia Commons. The on-page credit links to the source
   and the licence; keep both if the image is reused or re-cropped.
5. **Perspective Display.** The display face is licensed and only available
   through the Communication Department. It is deliberately not imitated.
6. **SDU icon set** (section 05) and **Templafy templates** — optional; the
   current line icons are consistent in weight and framing.

When adding new photography, prefer the official faculty pools linked from
section 06 of the guide and keep to the same rules: real situations, natural
light, a clear subject, no heavy filters. Add the photographer credit under
the image.

## Checks performed

- Header/footer logo clearance measured at 1440, 1080, 900 and 500px; the
  mobile gutter is 20px and the footer logo is inset so the horizontal free
  zone holds.
- Computed-style audit on every page in light and dark mode: no non-brand text
  colour, background colour, gradient, shadow, radius or font survives.
- The four colour-block research fronts were checked at 1440, 900 and 500px;
  the 1px rules and inner padding hold in all three layouts.
- Contrast: black on sand ≈ 13.2:1, black on rose ≈ 12:1, black on orange
  ≈ 7:1, black on light green ≈ 9:1, white on black 21:1, secondary black-ink
  labels ≥ 4.5:1.
- Fonts: `document.fonts.check()` confirms LL Brown Pro regular/bold and Lyon
  Text regular/italic/bold/italic load from the self-hosted WOFF2 files; the
  fallback stack was checked with the files blocked.
- Focus rings are `currentColor`, so they invert correctly on black bands.
- Keyboard and screen-reader paths unchanged: skip link, nav state,
  `aria-current`, `aria-expanded`, theme state, labelled sections.
- Classic mode rebuilt and screenshotted to confirm the original look is
  untouched.
