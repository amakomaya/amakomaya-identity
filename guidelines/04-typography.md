# 04 · Typography

All typefaces are free and open source under the **SIL Open Font License 1.1** and are bundled in [`/fonts`](../fonts) with their license files.

| Role | Typeface | Scripts | Weights used | Source |
| --- | --- | --- | --- | --- |
| **Primary brand** | **Mukta** (Ek Type) | Latin + Devanagari | 300, 400, 500, 600, 700, 800 | [`fonts/mukta`](../fonts/mukta) · Google Fonts |
| **Secondary / editorial** | **Noto Serif** + **Noto Serif Devanagari** | Latin + Devanagari | 400–700 (variable) | [`fonts/noto-serif`](../fonts/noto-serif), [`fonts/noto-serif-devanagari`](../fonts/noto-serif-devanagari) |
| **UI & data** | **Inter** (Latin) → Mukta (Devanagari fallback) | Latin | 400–700 (variable) | [`fonts/inter`](../fonts/inter) |

Why: Mukta was designed as one family for Devanagari and Latin, so Nepali and English share x-height, weight and rhythm — essential for bilingual material. Inter is already used across Amakomaya's websites and has excellent tabular figures for dashboards. Noto Serif continues the editorial voice of the current project site.

The wordmark is outlined from Mukta Bold — never retype it.

## Hierarchy

| Style | Typeface | Size / line height | Weight | Tracking |
| --- | --- | --- | --- | --- |
| Display XL | Mukta | 72 / 1.04 | 800 | −2% |
| Display | Mukta | 56 / 1.08 | 800 | −2% |
| H1 | Mukta | 44 / 1.12 | 700 | −1.5% |
| H2 | Mukta | 34 / 1.18 | 700 | −1% |
| H3 | Mukta | 27 / 1.25 | 600 | 0 |
| H4 | Mukta | 22 / 1.3 | 600 | 0 |
| H5 | Mukta | 18 / 1.4 | 600 | 0 |
| Lead | Mukta | 21 / 1.55 | 400 | 0 |
| Body | Mukta | 17 / 1.6 | 400 | 0 |
| Body small | Mukta | 15 / 1.55 | 400 | 0 |
| Caption | Mukta | 13 / 1.45 | 500 | +1% |
| Overline | Mukta, UPPERCASE | 12 / 1.3 | 700 | +12% |
| Quote | Noto Serif | 26 / 1.4 | 400 | 0 |
| UI body / label | Inter | 14 / 1.5 · 13 / 1.4 | 400 · 500 | 0 |
| Data XL / L / M | Inter, tabular | 64 · 40 · 24 | 700 · 700 · 600 | −3% to −1% |

Sizes are in px for screens; for print use the same ratios (Body 10.5 pt, H1 28 pt, Display 40 pt on A4).

## Nepali (Devanagari)

- Use Mukta for Nepali headings and body; Noto Serif Devanagari for editorial quotes.
- Increase line height by **12%** for Nepali paragraphs (`--am-devanagari-line-multiplier`) so matras and conjuncts don't collide.
- **Never letter-space Devanagari** — it breaks the headline (शिरोरेखा). Overlines in Nepali stay untracked.
- Don't fake bold or italic; use real weights. Devanagari has no italic — use weight or color for emphasis.
- Set `lang="ne"` on Nepali content so browsers and screen readers shape and pronounce it correctly.
- Use Devanagari numerals (१२३) in Nepali-only community material; use Latin numerals in data, dashboards and bilingual reports.
- Keep Nepali at least the same visual size as English when shown together; never shrink Nepali to a footnote.

## English

- Sentence case for headings ("Know the danger signs").
- Avoid all-caps except overlines.
- Left-aligned, ragged right. Centered text only for short headings on posters and certificates.
- Ideal line length: 55–75 characters.

## Numbers and data

- Inter with `font-variant-numeric: tabular-nums lining-nums` in tables, dashboards and KPIs.
- Hero numbers: Inter Bold, tight tracking, with the unit or label in Mukta beneath.
- Thousands separator: comma in English (12,480), Nepali grouping in Nepali text (१२,४८०).
- Always state source and year next to a statistic.

## Web use

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&family=Noto+Serif:ital,wght@0,400;0,600;1,400&family=Noto+Serif+Devanagari:wght@400;600&display=swap" rel="stylesheet">
```

Or self-host the files from [`/fonts`](../fonts) (recommended for apps used offline). CSS variables: [`tokens/css/typography.css`](../tokens/css/typography.css).

## Office software

Install all files in `/fonts` before editing templates. If fonts cannot be installed (shared computers), fall back to **Nirmala UI** (Windows) or **Kohinoor Devanagari** (macOS) for Nepali and **Arial** for English — never Preeti or other legacy non-Unicode Nepali fonts.
