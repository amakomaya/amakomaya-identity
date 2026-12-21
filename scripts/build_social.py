#!/usr/bin/env python3
"""Build social-media profile pictures and cover images for both identities.

  official  Aamako Maya Apps Pvt. Ltd., the company — its official logo
  project   the Amakomaya Project — the Two Peaks logo

The two are separate and never share a design. Profile pictures carry the symbol
alone, sized to survive the circular crop every platform applies. Covers carry the
logo and the website inside each platform's safe area (the part no device crops
and no profile picture covers).

Outputs, each as SVG plus the upload-ready PNG, theme light or dark:
  official/social/<platform>/amakomaya-official-<platform>-profile-<theme>.png
  official/social/<platform>/amakomaya-official-<platform>-cover-<theme>[-en].png         -en: English logo
  logos/social/<platform>/amakomaya-<platform>-profile-<theme>.png
  logos/social/<platform>/amakomaya-<platform>-cover-<theme>[-bilingual].png              -bilingual: with आमाको माया

Run after build_official.py: python3 scripts/build_social.py
"""
from __future__ import annotations

import math
import re

from build_logos import tile
from build_official import COMPANY, GREY, OUT, ROOT, f, logo_at, render, write
from lib.brand import BLUSH, CREAM, NAVY, ROSE, SYM_H, VARIANTS, WHITE, lockup, svg_doc
from lib.official import HEAD_DIAMETER, SYMBOL_BOX, SYMBOL_D, symbol
from lib.textpath import outline

CAPTION_FONT = "mukta/Mukta-SemiBold.ttf"
SITE = COMPANY["website"]
PALE = "#C9D3E3"      # caption on navy

# platform: profile size in px (square; shown cropped to a circle)
PROFILES = {
    "facebook": 1080,
    "instagram": 1080,
    "threads": 1080,
    "linkedin": 800,
    "x": 800,
    "youtube": 800,
    "tiktok": 1080,
    "whatsapp": 640,
    "telegram": 640,
    "pinterest": 800,
    "google-business": 720,
}

# platform: (width, height, safe area x, y, w, h)
COVERS = {
    "facebook": (1640, 624, 265, 0, 1110, 624),          # mobile crops the sides to 16:9
    "linkedin": (1128, 191, 200, 0, 728, 191),           # page logo overlaps the lower left
    "x": (1500, 500, 250, 60, 1000, 380),                # top and bottom crop on some devices
    "youtube": (2560, 1440, 507, 508, 1546, 423),        # the area visible on every device
    "google-business": (1080, 608, 90, 60, 900, 488),
    "pinterest": (800, 450, 80, 60, 640, 330),
}


# ── company: official logo ────────────────────────────────────────────────────

OFFICIAL_THEMES = {  # theme: (background, logo colour, caption colour)
    "light": (WHITE, NAVY, GREY),
    "dark": (NAVY, WHITE, PALE),
}
def enclosing_circle(d: str) -> tuple[float, float, float]:
    """Smallest circle around a path's points (Badoiu–Clarkson); returns (cx, cy, r)."""
    n = [float(v) for v in re.findall(r"-?\d+\.?\d*", d)]
    pts = list(zip(n[::2], n[1::2]))
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    for i in range(1, 4000):
        fx, fy = max(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        cx += (fx - cx) / (i + 1)
        cy += (fy - cy) / (i + 1)
    return cx, cy, max(math.hypot(x - cx, y - cy) for x, y in pts)


MARK_CIRCLE = enclosing_circle(SYMBOL_D)


def official_profile(px: int, theme: str) -> str:
    """The symbol as large as the circular crop allows with its clear space kept:
    one head diameter between the mark and the edge of the circle."""
    bg, mark, _ = OFFICIAL_THEMES[theme]
    cx, cy, r = MARK_CIRCLE
    k = px / 2 / (r + HEAD_DIAMETER)
    x = px / 2 - (cx - SYMBOL_BOX[0]) * k
    y = px / 2 - (cy - SYMBOL_BOX[1]) * k
    return f'<rect width="{px}" height="{px}" fill="{bg}"/>' + symbol(mark, x, y, k)


def official_logo(theme: str, alt: bool):
    """(background, caption colour, place) where place(x, y, height) -> (svg, w, h)."""
    bg, mark, ink = OFFICIAL_THEMES[theme]
    layout = "primary-en" if alt else "primary"
    return bg, ink, lambda x, y, height: logo_at(layout, mark, x, y, height=height)


# ── Amakomaya Project: Two Peaks logo ─────────────────────────────────────────

PROJECT_THEMES = {  # theme: (background, logo variant, caption colour, symbol outer, inner)
    "light": (CREAM, "color", GREY, NAVY, ROSE),
    "dark": (NAVY, "reversed", PALE, WHITE, BLUSH),
}


def project_profile(px: int, theme: str) -> str:
    bg, _, _, outer, inner = PROJECT_THEMES[theme]
    return tile(px, bg, outer, inner, 0.50, dy=-0.01)   # as logos/social: circle-crop safe


def project_logo(theme: str, alt: bool):
    bg, variant, ink, _, _ = PROJECT_THEMES[theme]
    w, h, body = lockup("secondary" if alt else "primary", VARIANTS[variant], symbol_ids=False)
    pad = SYM_H * 0.25                                   # the brand's clear space
    body = f'<g transform="translate({f(pad)} {f(pad)})">{body}</g>'
    w, h = w + 2 * pad, h + 2 * pad

    def place(x: float, y: float, height: float):
        k = height / h
        return f'<g transform="translate({f(x)} {f(y)}) scale({f(k)})">{body}</g>', w * k, h * k
    return bg, ink, place


IDENTITIES = {
    # identity: (output folder, file prefix, title, profile, logo, alternate-logo suffix)
    "official": (OUT / "social", "amakomaya-official", "आमाको माया (Aamako Maya Apps Pvt. Ltd.)",
                 official_profile, official_logo, "-en"),
    "project": (ROOT / "logos" / "social", "amakomaya", "Amakomaya Project",
                project_profile, project_logo, "-bilingual"),
}


# ── layout ────────────────────────────────────────────────────────────────────

def cap_height(size_: float) -> float:
    return -outline("H", CAPTION_FONT, size_).y_min


def caption(s: str, size_: float, color: str, x: float, y: float, anchor: str):
    """Outlined caption with its cap-top at y; returns (svg, width)."""
    o = outline(s, CAPTION_FONT, size_)
    w = o.x_max - o.x_min
    x0 = x - w / 2 if anchor == "middle" else x
    p = outline(s, CAPTION_FONT, size_, x=x0 - o.x_min, y=y + cap_height(size_))
    return f'<path fill="{color}" d="{p.d}"/>', w


def cover(w: int, h: int, safe: tuple[int, int, int, int], logo) -> str:
    bg, ink, place = logo
    sx, sy, sw, sh = safe
    _, lw, lh = place(0, 0, 100)
    ratio = lw / lh
    cx, cy = sx + sw / 2, sy + sh / 2
    if sw / sh > 3:
        # Thin banner: website beside the logo, divided by a rule.
        height = min(sh * 0.74, sw * 0.62 / ratio)
        cap_size = height * 0.20
        _, tw = caption(SITE, cap_size, ink, 0, 0, "start")
        gap = height * 0.22
        x0 = cx - (height * ratio + 2 * gap + tw) / 2
        svg, lw, _ = place(x0, cy - height / 2, height)
        rx = x0 + lw + gap
        rule = (f'<rect x="{f(rx)}" y="{f(cy - height * 0.22)}" width="{f(max(1, height * 0.012))}" '
                f'height="{f(height * 0.44)}" fill="{ink}" opacity="0.5"/>')
        text, _ = caption(SITE, cap_size, ink, rx + gap, cy - cap_height(cap_size) / 2, "start")
        body = svg + rule + text
    else:
        # Logo centred with the website beneath it.
        height = min(sh * 0.78 / 1.2, sw * 0.8 / ratio)
        cap_size = height * 0.13
        gap = height * 0.10
        top = cy - (height + gap + cap_height(cap_size)) / 2
        svg, _, _ = place(cx - height * ratio / 2, top, height)
        text, _ = caption(SITE, cap_size, ink, cx, top + height + gap, "middle")
        body = svg + text
    return f'<rect width="{w}" height="{h}" fill="{bg}"/>' + body


def main():
    for identity, (out, prefix, title, profile, logo, alt_sfx) in IDENTITIES.items():
        n = 0
        for platform, px in PROFILES.items():
            for theme in ("light", "dark"):
                svg = out / platform / f"{prefix}-{platform}-profile-{theme}.svg"
                write(svg, svg_doc(px, px, profile(px, theme), f"{title} profile picture — {theme}"))
                render(svg, svg.with_suffix(".png"), width=px)
                n += 1
        for platform, (w, h, *safe) in COVERS.items():
            for theme in ("light", "dark"):
                for alt in (False, True):
                    sfx = alt_sfx if alt else ""
                    svg = out / platform / f"{prefix}-{platform}-cover-{theme}{sfx}.svg"
                    body = cover(w, h, tuple(safe), logo(theme, alt))
                    write(svg, svg_doc(w, h, body, f"{title} cover image — {theme}{sfx}"))
                    render(svg, svg.with_suffix(".png"), width=w)
                    n += 1
        print(f"social ({identity}): {n} images -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
