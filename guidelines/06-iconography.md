# 06 · Iconography

![Icon set](../graphics/icons/png/icon-sheet.png)

30 custom icons drawn for Amakomaya's work — care, people, places, communication, climate, data and digital.

## Specification

| Property | Value |
| --- | --- |
| Grid | 24 × 24 px, 2 px padding (live area 20 px) |
| Stroke | 1.75 px, round caps, round joins |
| Fill | None (small dots may be filled) |
| Color | `currentColor` — inherits text color |
| Corners | 1.5–2 px radius on rectangles |
| Brand detail | The peak motif appears in roofs, pins, speech and app icons |

## Files

- Individual SVGs: [`graphics/icons/svg/`](../graphics/icons/svg)
- Sprite: [`graphics/icons/amakomaya-icons.svg`](../graphics/icons/amakomaya-icons.svg) — `<svg><use href="amakomaya-icons.svg#am-counselling"/></svg>`
- Manifest with labels, categories and search keywords: [`graphics/icons/icons.json`](../graphics/icons/icons.json)

## Usage

- Sizes: 16, 20, 24 (default), 32, 48 px. Don't go below 16 px.
- Color: Navy or Ink by default; Rose for the active state; functional colors only for status icons (e.g. Danger sign in Error).
- Always pair icons with a text label in community material — icons support words, they don't replace them.
- In apps, give icon-only buttons an accessible name (`aria-label`) and a 44 px touch target.

## Adding icons

1. Draw on the 24 px grid with the same stroke, caps and padding.
2. Avoid crosses, hearts and syringes; prefer people, places and actions.
3. Add the icon to `ICONS` in [`scripts/build_icons.py`](../scripts/build_icons.py) and run the script — SVG, sprite, manifest and sheet are regenerated.
