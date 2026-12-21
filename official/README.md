# आमाको माया — official documents

Official logo files and stationery for **आमाको माया एप्स प्रा. लि. / Aamako Maya Apps Pvt. Ltd.**, the company. The Amakomaya Project is a separate identity with its own design (the Two Peaks logo in [`../logos`](../logos)); never use one in place of the other.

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
| `seal/` | Round company seal: Nepali name above, English name below; English-only version (`-en`) with the name above and Kathmandu, Nepal below. |
| `stamp/` | Stamp versions (transparent PNG, solid ink, high resolution) of the logo and seal in navy, rose and ink, each in Nepali and English (`-en`). |
| `stationery/` | A4 letterhead, business card front and back, and DL envelope, each in Nepali and English (`-en`), plus an HTML email signature. |
| `guidelines/` | One-page logo sheet. |
| `social/` | Profile pictures and cover images for each platform; see below. |

## Social media (`social/<platform>/`)

Files are named `amakomaya-official-<platform>-profile-<theme>.png` and `amakomaya-official-<platform>-cover-<theme>[-en].png`. Upload the PNGs; the SVGs are the editable sources. Every image comes in `light` (navy on white) and `dark` (white on navy). Covers also come in English (`-en`).

| Platform | Profile picture | Cover image |
|---|---|---|
| Facebook | 1080 × 1080 | 1640 × 624 (logo kept inside the mobile 16:9 crop) |
| Instagram, Threads, TikTok | 1080 × 1080 | none |
| LinkedIn | 800 × 800 | 1128 × 191 (clear of the page logo, lower left) |
| X | 800 × 800 | 1500 × 500 (clear of the top and bottom crop) |
| YouTube | 800 × 800 | 2560 × 1440 (logo inside the 1546 × 423 area every device shows) |
| Google Business Profile | 720 × 720 | 1080 × 608 |
| Pinterest | 800 × 800 | 800 × 450 |
| WhatsApp Business, Telegram | 640 × 640 | none |

Profile pictures show the symbol alone, centred in the circular crop and as large as it can be while keeping one head diameter of clear space to the circle's edge.

## Rules

- Use only these files. Never redraw, retype, recolour, stretch, rotate or add effects to the logo.
- **Clear space:** keep one mother's-head diameter (the large dot) free on every side.
- **Minimum size:** primary logo 35 mm or 140 px wide; symbol 10 mm or 40 px wide.
- Use the white version on navy or on dark photos. Use black only for single-colour printing.
- Older logos are retired and kept in [`../heritage/`](../heritage). Never use them on official documents.

## Updating

1. Edit `company.json` and keep it valid JSON.
2. Run `.venv/bin/python scripts/build_official.py && .venv/bin/python scripts/build_stamp.py && .venv/bin/python scripts/build_social.py` (or `./scripts/build_all.sh`).
3. If the approved artwork itself changes, replace `original/amakomaya-official-logo-final.png` and run `scripts/trace_official.py` first.
