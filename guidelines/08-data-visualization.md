# 08 · Data visualization

Amakomaya's credibility with ministries and partners depends on honest, legible data. Chart colors are **separate from brand colors** because the brand anchors fail chart checks (navy too dark, marigold too light, teal and rose indistinguishable for people with deuteranopia).

## Categorical palette — fixed order

![Categorical palette](../graphics/dataviz/png/palette-categorical.png)

| Slot | Name | Light mode | Dark mode |
| --- | --- | --- | --- |
| 1 | Blue | `#3461AC` | `#5D8BE0` |
| 2 | Marigold | `#C98516` | `#C2841A` |
| 3 | Rose | `#B02A5D` | `#E2618F` |
| 4 | Plum | `#7B5BB5` | `#9B7FE0` |
| 5 | Teal | `#00897B` | `#25A897` |
| 6 | Clay | `#D9734A` | `#E0703F` |

Validated for lightness band, chroma floor, colorblind (CVD) separation of adjacent pairs, normal-vision distinctness and contrast. Two adjacent pairs sit in the 6–8 ΔE warning band, so **direct labels are mandatory** whenever more than one series is shown.

Rules:

1. Assign slots in order; never cycle or reorder. A series keeps its color when filters change.
2. More than 6 series → group into "Other", or use small multiples.
3. One series? Use Blue (or Navy), and highlight the story point in Rose.
4. Never use functional colors (success/warning/error) as series colors.

## Sequential and diverging

- **Sequential** (magnitude, maps): Teal 100 → 900. One hue, light to dark.
- **Diverging** (above/below target): Rose 700 · Rose 400 · Neutral 200 (midpoint) · Teal 400 · Teal 700.

## Marks and anatomy

![Bar chart](../graphics/dataviz/png/chart-bar.png)

- Thin marks; bars with 4 px rounded data ends anchored to the baseline; gaps between adjacent bars.
- Lines 2–2.5 px, end markers ≥ 8 px with a 2 px white ring.
- Gridlines Neutral 100, axes and labels Neutral 500–600 in Inter 11–13 px.
- Values and labels in text colors (Ink / Neutral 600), never in the series color.
- One y-axis only. Never dual axes.
- Start bar charts at zero.
- Title states the finding ("Karnali lags behind on antenatal visits"); subtitle states the measure, unit, period and **source**.

![Line chart](../graphics/dataviz/png/chart-line.png)

## Hero numbers and KPI tiles

![KPI tiles](../graphics/dataviz/png/kpi-tiles.png)

Inter Bold with tabular figures; label above, context (period, comparison, source) below. A 6 px brand-color bar may identify the theme of the tile — the number itself stays Ink.

## Interactive charts (dashboards, web)

- Tooltip on hover/focus for every mark; crosshair on line charts.
- Provide a table view or downloadable data for every chart.
- Dark mode uses the dark column of the palette — never an automatic inversion.

## Honesty

- Mark sample or modelled data clearly (all examples in this repository are labelled **SAMPLE DATA**).
- Cite source and year (e.g. NDHS 2022, HMIS FY 2081/82).
- Show uncertainty where it exists.
- Never truncate axes to exaggerate change.
