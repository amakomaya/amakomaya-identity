# Amakomaya Identity

The source of truth for the **Amakomaya** brand — logo, color, typography, graphics, templates, design tokens and an interactive brand book.

<img src="logos/primary/png/amakomaya-logo-primary-color-1200.png" width="420" alt="Amakomaya primary logo">

Amakomaya (**आमाको माया**, "mother's love") is a Nepal-based digital health initiative for reproductive, maternal, newborn and child health. This repository gives staff, partners, designers and developers everything needed to represent it consistently.

> **Status: proposed identity v1.0.** It evolves Amakomaya's existing navy-and-rose mark and is pending formal adoption.

## Two identities

This repository holds two separate identities. Never mix them.

| | **Aamako Maya Apps Pvt. Ltd.** (the company) | **Amakomaya Project** |
| --- | --- | --- |
| Use for | Official company purposes: letters, seal, stamp, stationery, the company's social accounts | The project, its products, programmes and publications |
| Logo | The official mark: mother, child and heart, lettered आमाको माया / एप्स प्रा. लि. | "Two Peaks" with the `amakomaya` wordmark |
| Files | [`official/`](official) | [`logos/`](logos), [`guidelines/`](guidelines), [`templates/`](templates), [`web/`](web) |
| Social media | [`official/social/`](official/social) | [`logos/social/`](logos/social) |

Everything below this section describes the **Amakomaya Project** identity. The company's files and rules are in [`official/README.md`](official/README.md).

## Quick links

| I need… | Go to |
| --- | --- |
| The logo | [`logos/primary`](logos/primary) · all versions in [`logos/`](logos) |
| Colors (HEX / RGB / CMYK) | [guidelines/03-color.md](guidelines/03-color.md) |
| Fonts | [`fonts/`](fonts) (SIL OFL) · [guidelines/04-typography.md](guidelines/04-typography.md) |
| A template (report, poster, social post, certificate…) | [`templates/`](templates) · [guidelines/09-applications.md](guidelines/09-applications.md) |
| CSS variables or JSON tokens | [`tokens/`](tokens) · [guidelines/10-design-tokens.md](guidelines/10-design-tokens.md) |
| Old / retired logos | [`heritage/`](heritage) (record only, do not use) |
| The full brand book | [`guidelines/`](guidelines) or the website in [`web/`](web) |

## Logo

| Primary | Secondary (bilingual) | Symbol | App icon |
| --- | --- | --- | --- |
| <img src="logos/primary/png/amakomaya-logo-primary-color-400.png" width="200" alt="Primary logo"> | <img src="logos/secondary/png/amakomaya-logo-secondary-color-400.png" width="200" alt="Secondary bilingual logo"> | <img src="logos/symbol/png/amakomaya-symbol-color-256.png" width="56" alt="Symbol"> | <img src="logos/app-icon/app-icon-preview-rounded-512.png" width="64" alt="App icon"> |

**Two Peaks:** a larger peak shelters a smaller one — the mother and her child, the A of Amakomaya and _Ama_, and the Himalaya. Every lockup comes in five versions (`color`, `reversed`, `navy`, `black`, `white`) as SVG plus transparent PNG at three sizes. Spelling is always **Amakomaya** — never "Aamakomaya".

## Colors

| Ama Navy | Maya Rose | Himal Teal | Marigold | Monsoon Sky | Terai Clay |
| --- | --- | --- | --- | --- | --- |
| `#002B5C` | `#B02A5D` | `#0E7C7B` | `#F2A33A` | `#4F8FCC` | `#C4643C` |

## Repository structure

```text
amakomaya-identity/
├── LICENSE.md               brand assets (all rights reserved) · code (MIT) · fonts (OFL) · map data (CC BY)
├── CHANGELOG.md
├── CONTRIBUTING.md
├── guidelines/              the written brand book (10 chapters)
├── official/                the company (Aamako Maya Apps Pvt. Ltd.): official logo, seal, stamp, stationery, social
├── heritage/                retired logos with their timeline, kept as a record (never for new work)
├── logos/                   generated — do not edit by hand
│   ├── primary/ secondary/ vertical/ vertical-bilingual/ symbol/   SVG + png/
│   ├── favicon/             favicon.svg/.ico, touch & PWA icons, site.webmanifest
│   ├── app-icon/            iOS / Android / PWA icons + Android adaptive layers
│   ├── social/              profile pictures and cover images per platform
│   └── guides/              construction, clear-space, minimum-size diagrams
├── graphics/
│   ├── patterns/            Himal weave, Dhaka grid, community network (+ tiles)
│   ├── shapes/              nested peaks, ridges, seed shapes, peak frame
│   ├── icons/               30 icons: svg/, sprite, icons.json
│   ├── illustrations/       5 spot illustrations
│   ├── maps/                Nepal dotted, provinces, outline, choropleth + GeoJSON
│   └── dataviz/             chart, KPI and palette references
├── templates/
│   ├── digital/             website, app, dashboard, login, report cover, email signature
│   ├── social/              Facebook, LinkedIn, impact / announcement / campaign posts
│   ├── print/               letterhead, business card, document, report, slides, certificate, banner
│   └── programs/            RMNCH, maternal campaign, community, climate, partnership slides
├── tokens/
│   ├── tokens.json          brand identity tokens (DTCG format)
│   ├── css/                 colors.css · typography.css · spacing.css · brand.css
│   ├── ui/                  application UI tokens (light/dark) — separate from brand tokens
│   └── contrast-report.json
├── fonts/                   Mukta, Inter, Noto Serif, Noto Serif Devanagari + OFL licenses
├── scripts/                 Python generators for every asset + validation
└── web/                     React + TypeScript + Vite brand book website
```

## Brand book website

```bash
cd web
npm install
npm run dev          # http://localhost:5173
npm run build        # static site in web/dist — host anywhere (relative paths, hash routing)
npm run check-links  # verify every asset link in the built site
```

`npm run dev` and `npm run build` first copy the current assets from the repository into `web/public/brand` and create the downloadable zip packages.

## Regenerating assets

All logos, graphics, templates and tokens are generated from code, so the system cannot drift. Requirements: Python 3.10+, `librsvg` (`rsvg-convert`) and ImageMagick (`magick`).

```bash
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt
./scripts/build_all.sh       # tokens → logos → graphics → icons → illustrations → templates → validate
```

Edit the source script (colors in `scripts/build_tokens.py`, symbol geometry in `scripts/lib/brand.py`, …), rebuild, and commit both the script and the regenerated files.

## Usage rules in one minute

1. Download official files — never redraw, retype, recolor or stretch the logo.
2. Full color on light backgrounds; reversed on navy; white on photos.
3. Keep clear space of one quarter of the symbol's height; the primary logo is at least 96 px / 25 mm wide.
4. Mukta for Nepali and English, Inter for data, Noto Serif for editorial.
5. No crosses, hearts, syringes or stock clip-art; use the brand graphics.
6. Mark sample data as sample; cite a source for every statistic.

Questions or requests: open an issue, or contact Amakomaya's communications team.
