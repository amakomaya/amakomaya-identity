# Contributing

This repository is the source of truth for the Amakomaya brand. Changes to brand rules need approval from Amakomaya's communications lead; fixes to code, docs and templates are welcome via pull request.

## Principles

1. **Generate, don't hand-edit.** Everything in `logos/`, `graphics/`, `templates/` and `tokens/` is produced by `scripts/`. Change the script, run `./scripts/build_all.sh`, commit both.
2. **One change, one reason.** Describe the brand problem a change solves.
3. **Accessibility is not optional.** New color pairings must pass WCAG AA (`scripts/validate.py` checks the documented ones). New chart colors must pass the categorical palette checks described in `guidelines/08-data-visualization.md`.
4. **Nepali first.** Any new template with copy includes a Nepali line, reviewed by a native speaker.
5. **No third-party assets** without a compatible license recorded in `LICENSE.md`.

## Where things live

| Change | Edit |
| --- | --- |
| Colors, type scale, spacing, UI tokens | `scripts/build_tokens.py` |
| Symbol geometry, lockup layout, color variants | `scripts/lib/brand.py` |
| Favicon / app / social icon sets | `scripts/build_logos.py` |
| Patterns, shapes, maps, chart examples | `scripts/build_graphics.py` |
| Icons | `ICONS` in `scripts/build_icons.py` |
| Illustrations | `scripts/build_illustrations.py` |
| Templates | `scripts/build_templates.py` |
| Written guidelines | `guidelines/*.md` |
| Website pages | `web/src/pages/*.tsx`; navigation and search index in `web/src/site.ts` |

## Checks before a pull request

```bash
./scripts/build_all.sh              # regenerates assets and runs scripts/validate.py
cd web && npm run build && npm run check-links
```

`validate.py` checks SVG validity, PNG exports for every lockup, the "Amakomaya" spelling in assets, contrast of documented pairs, Markdown links and font licenses. `check-links` verifies every asset path used by the website exists in the build.

For a runtime check, serve `web/dist` (`npx vite preview`) and open every page at 390 px and 1440 px widths, in light and dark mode.

## Versioning

Semantic versioning in `CHANGELOG.md` and `VERSION` in `scripts/build_tokens.py`:

- **Major** — logo or primary color changes.
- **Minor** — new templates, icons, tokens or guidance.
- **Patch** — fixes that don't change the visual identity.
