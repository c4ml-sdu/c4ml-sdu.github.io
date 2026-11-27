# C4ML — SDU Centre for Machine Learning

This repository contains the merged website for the **SDU Centre for Machine
Learning (C4ML)** at the University of Southern Denmark. The two founding sites
live in their own repositories and are used as content sources; they are not
vendored here.

## The new site

The merged site lives in [`c4ml/`](c4ml/). It is a plain Jekyll site that
combines:

- **ADIN Lab** — adaptive intelligence, reinforcement learning, uncertainty,
  efficient learning, and open research software.
- **OdenseNLP** — Danish and multilingual NLP, foundation models, safety,
  interpretability, open data, and the OdenseNLP news archive.

The site now uses the **SDU visual identity** from the official design guide:
the 2026 SDU logo, self-hosted LL Brown Pro and Lyon Text (used with
permission, Arial/Georgia fallbacks), official SDU brand photography, an
animated C4ML hero mark, black and white with sand, rose, yellow and light
green colour blocks, with orange as the action accent, and the SDU block
system. See [`c4ml/SDU-STYLE.md`](c4ml/SDU-STYLE.md) for attribution and
licensing notes.

The original C4ML identity (navy, green, blue, violet, Fraunces/Inter) is
preserved byte-for-byte in `c4ml/assets/css/main.css` and
`c4ml/assets/css/main-classic.css`; set `brand_style: classic` in
`c4ml/_config.yml` to switch back.

### Preview the built site

Build the site and serve the output locally:

```bash
cd c4ml
bundle exec jekyll build
cd _site
python3 -m http.server 4100
```

Then open <http://localhost:4100>.

### Develop

```bash
cd c4ml
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000>.

### Regenerate merged data

The scripts in `tools/` merge content from the two source repositories (see
[Sources and local material](#sources-and-local-material)). Check them out as
siblings of this repository, then run from the repository root:

```bash
python3 tools/build_people.py         # needs PyYAML and Pillow
```

## Deployment

The production site at <https://c4ml.sdu.dk> is built and served by the
`c4ml.sdu.dk` server, which periodically pulls this repository and runs the
Jekyll build itself. Publishing a change therefore means merging it into the
repository's default branch; there is no manual copy or upload step.

The server builds from `c4ml/` with the same setup used locally
(`bundle exec jekyll build`). The `url` and `baseurl` values in
`c4ml/_config.yml` must match how the site is served and are currently left
empty because the site is served at the domain root.

`_site/` is a local build artifact and stays out of version control; the
server produces its own. To preview a build locally, see
[Preview the built site](#preview-the-built-site).

## Sources and local material

The two founding sites are published from their own repositories and are not
vendored here:

- <https://github.com/adinlab/adinlab.github.io> — original ADIN Lab site
  (al-folio).
- <https://github.com/OdenseNLP/odensenlp.github.io> — original OdenseNLP site.

Check them out as siblings of this repository if you need to regenerate the
merged data. Source material that is not part of the build — brand photography,
the SDU logo pack, the raster logo originals, and the project notes — stays
local and is ignored by Git. The logo used by the site is
`c4ml/assets/images/c4ml-logo.svg`.
