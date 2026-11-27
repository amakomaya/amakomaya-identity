# आमाको माया — official documents

Official logo files and stationery for **आमाको माया एप्स प्रा. लि. / Aamako Maya Apps Pvt. Ltd.**

## Source of truth

| File | What it is |
|---|---|
| `original/amakomaya-official-logo-final.png` | The approved final artwork. Never edit. |
| `logo/source/amakomaya-official-master.svg` | Editable vector master, traced from the final artwork with no visible difference. |
| `company.json` | Company name, address, phone, email, website, registration and PAN/VAT numbers. |

## Logo (`logo/`)

Each version comes as an editable **SVG**, a vector **PDF** for print and transparent **PNG**s in two sizes, in three colours: `navy` (#002B5C), `black` (monochrome) and `white` (for dark backgrounds).

| Version | Use |
|---|---|
| `primary` | The approved design, used by default everywhere. |
| `vertical` | Mark above the name, for square or portrait spaces. |
| `primary-en`, `vertical-en` | English versions: "Aamako Maya / Apps Pvt. Ltd." in place of the Nepali lettering. |
| `symbol` | The mark alone, for app icons, favicons and small spaces. |

## Documents

| Folder | Contents |
|---|---|
| `seal/` | Round company seal: Nepali name above, English name below. |
| `stamp/` | Rubber-stamp versions (transparent PNG, worn ink) of the logo and seal in navy, rose and ink. |
| `stationery/` | A4 letterhead, business card front and back, and DL envelope, each in Nepali and English (`-en`), plus an HTML email signature. |
| `guidelines/` | One-page logo sheet. |

## Rules

- Use only these files. Never redraw, retype, recolour, stretch, rotate or add effects to the logo.
- **Clear space:** keep one mother's-head diameter (the large dot) free on every side.
- **Minimum size:** primary logo 35 mm or 140 px wide; symbol 10 mm or 40 px wide.
- Use the white version on navy or on dark photos. Use black only for single-colour printing.

## Updating

1. Edit `company.json` and keep it valid JSON.
2. Run `.venv/bin/python scripts/build_official.py && .venv/bin/python scripts/build_stamp.py` (or `./scripts/build_all.sh`).
3. If the approved artwork itself changes, replace `original/amakomaya-official-logo-final.png` and run `scripts/trace_official.py` first.
