# C4ML website

Website for the **SDU Centre for Machine Learning (C4ML)** at the University of
Southern Denmark — the merger of [ADIN Lab](https://adinlab.github.io) and
[OdenseNLP](https://odensenlp.github.io).

## Run locally

```bash
cd c4ml
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000>.

The site is plain Jekyll with no plugins beyond Jekyll itself.

## Deployment

The production site at <https://c4ml.sdu.dk> is built by the server, which
periodically pulls this repository and runs `bundle exec jekyll build`. Merge
to the default branch to publish; there is no manual upload step.

## Structure

- `index.md` — home page, rendered through `_layouts/home.html`
- `research.md`, `people.md`, `projects.md`, `news.md`
- `_posts/` — news items
- `_data/people.yml` — merged people database
- `_data/funding.yml` — current and historic funding
- `_data/projects.yml` — ongoing and completed projects
- `_data/labs.yml` — founding groups, logos, and publication counts
- `assets/css/main.css` — classic C4ML design system (unchanged)
- `assets/css/main-classic.css` — byte-identical backup of the classic system
- `assets/css/sdu.css` — SDU brand layer (loaded when `brand_style: sdu`)
- `assets/fonts/` — self-hosted LL Brown Pro (used with SDU permission)
- `assets/images/sdu/` — SDU logo, social card and brand photography
- `assets/js/site.js` — theme switch and mobile navigation

## Regenerating merged data

The two source sites are separate repositories; check them out as siblings of
this repository. From the repository root:

```bash
python3 tools/build_people.py         # requires PyYAML + Pillow; also optimises portraits
```

The script is idempotent and writes into `c4ml/_data/` and
`c4ml/assets/images/people/`.

## Design

The site currently uses the **SDU visual identity** from the official design
guide (`assets/css/sdu.css`): official 2026 logo, self-hosted LL Brown Pro
for display/UI and Lyon Text for long-form copy (Arial/Georgia fallbacks),
official SDU brand photography, an animated C4ML hero mark, black/white with
sand, rose, yellow and light green colour blocks, with orange as the action accent, hard edges and the SDU block
system. See
[SDU-STYLE.md](SDU-STYLE.md) for the guideline mapping, attribution and
licensing notes.

The original C4ML identity — Fraunces/Inter, navy/green/blue/violet, the orbit
hero — is preserved in `assets/css/main.css` and `assets/css/main-classic.css`.
Switch back by setting `brand_style: classic` in `_config.yml`.

