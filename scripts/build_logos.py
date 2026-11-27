#!/usr/bin/env python3
"""Build every Amakomaya logo file from the shared geometry in lib/brand.py.

Outputs (SVG masters + transparent PNG exports):
  logos/<layout>/amakomaya-<layout>-<variant>.svg
  logos/<layout>/png/amakomaya-<layout>-<variant>-<width>.png
  logos/favicon/*        favicon.svg, favicon.ico, PNG sizes, site.webmanifest
  logos/app-icon/*       iOS / Android / PWA app icons
  logos/social/*         social media profile images
  logos/guides/*         construction, clear-space and minimum-size diagrams

Requires rsvg-convert (librsvg) and ImageMagick (`magick`) for raster exports.
Run: python3 scripts/build_logos.py
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from lib.brand import (BLUSH, CREAM, INK, NAVY, ROSE, SYM_H, SYM_W, VARIANTS, WHITE,
                       fmt, lockup, place_symbol, svg_doc, symbol_group)

ROOT = Path(__file__).resolve().parents[1]
LOGOS = ROOT / "logos"

LAYOUTS = {
    # layout: (file stem, title, png widths)
    "primary": ("amakomaya-logo-primary", "Amakomaya primary logo", (400, 1200, 2400)),
    "secondary": ("amakomaya-logo-secondary", "Amakomaya secondary bilingual logo", (400, 1200, 2400)),
    "vertical": ("amakomaya-logo-vertical", "Amakomaya vertical logo", (300, 900, 1800)),
    "vertical-bilingual": ("amakomaya-logo-vertical-bilingual", "Amakomaya vertical bilingual logo", (300, 900, 1800)),
    "symbol": ("amakomaya-symbol", "Amakomaya symbol", (256, 512, 1024)),
}
DESC = ("Two Peaks: the larger peak is the mother, the Himalaya and the A of Amakomaya; "
        "the smaller peak is the child she shelters.")


def png(svg: Path, out: Path, width: int | None = None, bg: str | None = None):
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["rsvg-convert"]
    if width:
        cmd += ["-w", str(width)]
    if bg:
        cmd += ["-b", bg]
    cmd += [str(svg), "-o", str(out)]
    subprocess.run(cmd, check=True)


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def build_lockups():
    count = 0
    for layout, (stem, title, widths) in LAYOUTS.items():
        for variant, v in VARIANTS.items():
            w, h, body = lockup(layout, v)
            svg = LOGOS / layout / f"{stem}-{variant}.svg"
            write(svg, svg_doc(w, h, body, f"{title} — {v['label'].lower()}", DESC))
            for pw in widths:
                png(svg, LOGOS / layout / "png" / f"{stem}-{variant}-{pw}.png", width=pw)
            count += 1
    return count


def tile(size: float, bg: str, outer: str, inner: str, scale: float = 0.56, radius: float | None = None,
         dy: float = 0.0) -> str:
    """Symbol centered on a square tile. ``scale`` = symbol height / tile size."""
    h = size * scale
    w = h * SYM_W / SYM_H
    x = (size - w) / 2
    y = (size - h) / 2 + dy * size
    rect = ""
    if bg:
        rx = f' rx="{fmt(radius)}"' if radius else ""
        rect = f'<rect width="{fmt(size)}" height="{fmt(size)}"{rx} fill="{bg}"/>'
    return rect + place_symbol(x, y, h, outer, inner)


def build_favicons():
    d = LOGOS / "favicon"
    write(d / "favicon.svg", svg_doc(64, 64, tile(64, NAVY, WHITE, BLUSH, 0.62, radius=14),
                                     "Amakomaya", "Amakomaya favicon"))
    sizes = {"favicon-16.png": 16, "favicon-32.png": 32, "favicon-48.png": 48,
             "apple-touch-icon.png": 180, "icon-192.png": 192, "icon-512.png": 512}
    # Apple and PWA icons get a full-bleed square (the platform applies its own mask).
    square = d / "_square.svg"
    write(square, svg_doc(512, 512, tile(512, NAVY, WHITE, BLUSH, 0.56), "Amakomaya"))
    for name, s in sizes.items():
        png(d / "favicon.svg" if s <= 48 else square, d / name, width=s)
    square.unlink()
    write(d / "icon-maskable.svg", svg_doc(512, 512, tile(512, NAVY, WHITE, BLUSH, 0.42), "Amakomaya",
                                           "Maskable icon: symbol inside the 80% safe zone"))
    png(d / "icon-maskable.svg", d / "icon-maskable-512.png", width=512)
    subprocess.run(["magick", str(d / "favicon-16.png"), str(d / "favicon-32.png"), str(d / "favicon-48.png"),
                    str(d / "favicon.ico")], check=True)
    manifest = {
        "name": "Amakomaya", "short_name": "Amakomaya",
        "icons": [
            {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
        "theme_color": NAVY, "background_color": WHITE, "display": "standalone",
    }
    write(d / "site.webmanifest", json.dumps(manifest, indent=2) + "\n")
    write(d / "README.md", """# Favicon package

Paste into the `<head>` of any Amakomaya website:

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#002B5C">
```

| File | Size | Use |
| --- | --- | --- |
| `favicon.svg` | vector | Modern browsers |
| `favicon.ico` | 16, 32, 48 | Legacy browsers, Windows |
| `favicon-16.png`, `favicon-32.png`, `favicon-48.png` | px | Explicit PNG favicons |
| `apple-touch-icon.png` | 180 | iOS home screen |
| `icon-192.png`, `icon-512.png` | px | Android / PWA |
| `icon-maskable.svg`, `icon-maskable-512.png` | 512 | Android adaptive (maskable) |
""")


def build_app_icons():
    d = LOGOS / "app-icon"
    variants = {
        "app-icon-navy": (NAVY, WHITE, BLUSH),
        "app-icon-light": (WHITE, NAVY, ROSE),
        "app-icon-rose": (ROSE, WHITE, "#FFD3E0"),
    }
    for name, (bg, o, i) in variants.items():
        write(d / f"{name}.svg", svg_doc(1024, 1024, tile(1024, bg, o, i, 0.54), "Amakomaya app icon"))
        png(d / f"{name}.svg", d / f"{name}-1024.png", width=1024)
        png(d / f"{name}.svg", d / f"{name}-512.png", width=512)
    # Rounded preview (how it looks on a home screen; never submit this to a store)
    write(d / "app-icon-preview-rounded.svg",
          svg_doc(1024, 1024, tile(1024, NAVY, WHITE, BLUSH, 0.54, radius=230), "Amakomaya app icon preview"))
    png(d / "app-icon-preview-rounded.svg", d / "app-icon-preview-rounded-512.png", width=512)
    # Android adaptive icon layers (108dp canvas, 66dp safe zone)
    write(d / "android/ic_launcher_background.svg",
          svg_doc(108, 108, f'<rect width="108" height="108" fill="{NAVY}"/>', "Amakomaya adaptive icon background"))
    write(d / "android/ic_launcher_foreground.svg",
          svg_doc(108, 108, tile(108, "", WHITE, BLUSH, 0.40), "Amakomaya adaptive icon foreground"))
    write(d / "android/ic_launcher_monochrome.svg",
          svg_doc(108, 108, tile(108, "", WHITE, WHITE, 0.40), "Amakomaya themed icon"))
    for n in ("ic_launcher_background", "ic_launcher_foreground", "ic_launcher_monochrome"):
        png(d / f"android/{n}.svg", d / f"android/{n}-432.png", width=432)


def build_social():
    d = LOGOS / "social"
    variants = {
        "social-profile-navy": (NAVY, WHITE, BLUSH),
        "social-profile-cream": (CREAM, NAVY, ROSE),
        "social-profile-rose": (ROSE, WHITE, "#FFD3E0"),
    }
    for name, (bg, o, i) in variants.items():
        # Circle-crop safe: symbol is half the square's height.
        write(d / f"{name}.svg", svg_doc(800, 800, tile(800, bg, o, i, 0.50, dy=-0.01), "Amakomaya profile image"))
        png(d / f"{name}.svg", d / f"{name}-800.png", width=800)


def build_guides():
    d = LOGOS / "guides"
    # Construction: the 64-unit grid, parallel legs, stroke width.
    grid = "".join(f'<line x1="{i}" y1="0" x2="{i}" y2="64"/>' for i in range(0, 65, 4))
    grid += "".join(f'<line x1="0" y1="{i}" x2="64" y2="{i}"/>' for i in range(0, 65, 4))
    con = (f'<rect width="64" height="64" fill="{WHITE}"/>'
           f'<g stroke="#C8DDF8" stroke-width="0.12">{grid}</g>'
           f'<g fill="none" stroke="#7EA7DD" stroke-width="0.25" stroke-dasharray="1 0.8">'
           f'<line x1="5.67" y1="65" x2="32" y2="4.25"/><line x1="19.07" y1="65" x2="32" y2="35.16"/>'
           f'<line x1="58.33" y1="65" x2="32" y2="4.25"/><line x1="44.93" y1="65" x2="32" y2="35.16"/>'
           f'<line x1="0" y1="55" x2="64" y2="55"/></g>'
           f'<g opacity="0.9">{symbol_group(NAVY, ROSE, ident=False)}</g>'
           f'<g fill="none" stroke="{WHITE}" stroke-width="0.3"><path d="M10 55L27.6 14.4Q32 4.25 36.4 14.4L54 55"/>'
           f'<path d="M23.4 55L28.4 43.47Q32 35.16 35.6 43.47L40.6 55"/></g>'
           f'<g fill="{INK}"><circle cx="10" cy="55" r="0.7"/><circle cx="54" cy="55" r="0.7"/>'
           f'<circle cx="23.4" cy="55" r="0.7"/><circle cx="40.6" cy="55" r="0.7"/>'
           f'<circle cx="32" cy="4.25" r="0.7"/><circle cx="32" cy="35.16" r="0.7"/></g>')
    write(d / "symbol-construction.svg", svg_doc(64, 64, con, "Symbol construction",
                                                 "64-unit grid, 7-unit stroke, round caps, parallel legs", "640", "640"))

    # Clear space around the primary logo: x = 25% of symbol height.
    w, h, body = lockup("primary", VARIANTS["color"], symbol_ids=False)
    x = SYM_H * 0.25
    W, H = w + 2 * x, h + 2 * x
    cs = (f'<rect width="{fmt(W)}" height="{fmt(H)}" fill="{CREAM}"/>'
          f'<g fill="{BLUSH}" fill-opacity="0.22">'
          f'<rect width="{fmt(W)}" height="{fmt(x)}"/><rect y="{fmt(H - x)}" width="{fmt(W)}" height="{fmt(x)}"/>'
          f'<rect y="{fmt(x)}" width="{fmt(x)}" height="{fmt(h)}"/>'
          f'<rect x="{fmt(W - x)}" y="{fmt(x)}" width="{fmt(x)}" height="{fmt(h)}"/></g>'
          f'<rect x="{fmt(x)}" y="{fmt(x)}" width="{fmt(w)}" height="{fmt(h)}" fill="{WHITE}"/>'
          f'<g transform="translate({fmt(x)} {fmt(x)})">{body}</g>'
          f'<rect x="{fmt(x)}" y="{fmt(x)}" width="{fmt(w)}" height="{fmt(h)}" fill="none" stroke="{ROSE}" '
          f'stroke-width="0.4" stroke-dasharray="1.2 1"/>')

    def mark(cx, cy):
        return (f'<g transform="translate({fmt(cx)} {fmt(cy)})"><circle r="4.2" fill="{ROSE}"/>'
                f'<text y="1.7" text-anchor="middle" font-family="Inter, Mukta, sans-serif" font-size="5" '
                f'font-weight="700" fill="{WHITE}">x</text></g>')
    cs += mark(x / 2, H / 2) + mark(W - x / 2, H / 2) + mark(W / 2, x / 2) + mark(W / 2, H - x / 2)
    write(d / "clear-space.svg", svg_doc(W, H, cs, "Logo clear space",
                                         "Keep a margin of x on every side; x is one quarter of the symbol height."))

    # Minimum sizes shown at 1:1 pixel scale
    items = [("symbol", 16), ("vertical", 64), ("primary", 96), ("secondary", 140)]
    gx, body_all = 16, ""
    for layout, minw in items:
        lw, lh, b = lockup(layout, VARIANTS["color"], symbol_ids=False)
        s = minw / lw
        body_all += f'<g transform="translate({gx} {fmt(44 - lh * s)}) scale({s:.4f})">{b}</g>'
        body_all += (f'<text x="{gx}" y="62" font-family="Inter, Mukta, sans-serif" font-size="9" '
                     f'fill="{INK}">{minw}px</text>')
        gx += minw + 32
    write(d / "minimum-size.svg", svg_doc(gx, 72, f'<rect width="{gx}" height="72" fill="{WHITE}"/>' + body_all,
                                          "Minimum logo sizes at 1:1"))


def main():
    if not shutil.which("rsvg-convert"):
        raise SystemExit("rsvg-convert is required (brew install librsvg)")
    n = build_lockups()
    build_favicons()
    build_app_icons()
    build_social()
    build_guides()
    print(f"built {n} lockups + favicon, app icons, social, guides")


if __name__ == "__main__":
    main()
