#!/usr/bin/env python3
"""Generate the Amakomaya design tokens.

Source of truth for brand color anchors, typography, spacing and logo rules.
Outputs:
  tokens/tokens.json            brand identity tokens (DTCG-style)
  tokens/contrast-report.json   WCAG contrast for every scale step
  tokens/css/colors.css         color custom properties
  tokens/css/typography.css     font families, type scale
  tokens/css/spacing.css        spacing, radii, layout, breakpoints
  tokens/css/brand.css          imports + semantic brand roles
  tokens/ui/ui-tokens.json      application UI tokens (light + dark)
  tokens/ui/ui.css              application UI custom properties

Run: python3 scripts/build_tokens.py
"""
from __future__ import annotations

import json
from pathlib import Path

from lib.color import cmyk, contrast, hex_to_oklch, hex_to_rgb, oklch_to_hex, wcag_rating

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tokens"
VERSION = "1.0.0"

STEPS = ["50", "100", "200", "300", "400", "500", "600", "700", "800", "900", "950"]
LIGHTNESS = [0.975, 0.945, 0.89, 0.81, 0.72, 0.63, 0.545, 0.465, 0.385, 0.305, 0.235]
CHROMA = [0.10, 0.22, 0.45, 0.72, 0.92, 1.0, 1.0, 0.95, 0.88, 0.80, 0.70]

# name, hex, display name, role group, description
BRAND = [
    ("navy", "#002B5C", "Ama Navy", "primary",
     "Trust, credibility and continuity. Carried over from the current amakomaya.com mark."),
    ("rose", "#B02A5D", "Maya Rose", "primary",
     "Mother's love and warmth. Evolves the cradle accent of the current mark and the legacy red."),
    ("teal", "#0E7C7B", "Himal Teal", "secondary",
     "Health, growth and climate resilience — rivers and terraced fields."),
    ("marigold", "#F2A33A", "Marigold", "secondary",
     "Hope, celebration and community — the sayapatri garland of Tihar."),
    ("sky", "#4F8FCC", "Monsoon Sky", "accent",
     "Openness and data. Used mainly in charts, maps and information graphics."),
    ("clay", "#C4643C", "Terai Clay", "accent",
     "Earth, home and the hands of community health workers."),
]

FUNCTIONAL = [
    ("success", "#1E7F4F", "Success", "Completed actions, healthy ranges, positive change."),
    ("warning", "#B45F06", "Warning", "Attention needed, upcoming due dates, moderate risk."),
    ("error", "#C0352B", "Error", "Danger signs, failed actions, high risk. Never the only signal."),
    ("info", "#1F6FB2", "Information", "Neutral notices, tips and guidance."),
]

# Warm paper to navy-tinted ink. Hand-tuned rather than generated.
NEUTRAL = {
    "0": "#FFFFFF", "25": "#FBF9F6", "50": "#F6F4F0", "100": "#EDEAE5", "200": "#DCD8D1",
    "300": "#C1BCB4", "400": "#9B978F", "500": "#77746E", "600": "#5C5A57",
    "700": "#45454C", "800": "#2E3040", "900": "#1A1F33", "950": "#10142A",
}

EXTRA = {
    "blush": ("#F06292", "Blush", "Maya Rose for dark backgrounds. Used in the reversed logo."),
    "cream": ("#FBF9F6", "Paper Cream", "Warm default page background for print and editorial."),
    "ink": ("#1A1F33", "Ink", "Default text color. Navy-tinted near-black."),
    "deep": ("#001A3A", "Deep Navy", "Darkest brand background for immersive surfaces."),
}


def scale(base_hex: str):
    L0, C0, H = hex_to_oklch(base_hex)
    out = {}
    for step, L, f in zip(STEPS, LIGHTNESS, CHROMA):
        out[step] = oklch_to_hex(L, max(C0, 0.02) * f, H)
    # anchor: the exact brand value replaces the closest step
    nearest = min(range(len(STEPS)), key=lambda i: abs(LIGHTNESS[i] - L0))
    out[STEPS[nearest]] = base_hex.upper()
    return out, STEPS[nearest]


def color_token(hex_: str, description: str | None = None, name: str | None = None):
    r, g, b = hex_to_rgb(hex_)
    c, m, y, k = cmyk(hex_)
    L, C, H = hex_to_oklch(hex_)
    ext = {
        "rgb": f"rgb({r}, {g}, {b})",
        "cmyk": f"{c} {m} {y} {k}",
        "oklch": f"oklch({L * 100:.1f}% {C:.3f} {H:.1f})",
        "contrastOnWhite": round(contrast(hex_, "#FFFFFF"), 2),
        "contrastOnInk": round(contrast(hex_, NEUTRAL["900"]), 2),
    }
    if name:
        ext["name"] = name
    t = {"$type": "color", "$value": hex_.upper(), "$extensions": {"org.amakomaya": ext}}
    if description:
        t["$description"] = description
    return t


def build():
    tokens: dict = {
        "$description": "Amakomaya brand identity tokens. Brand-level only; see tokens/ui for application UI tokens.",
        "meta": {"name": "Amakomaya Brand Tokens", "version": VERSION, "prefix": "am"},
        "color": {"brand": {}, "extended": {}, "functional": {}},
    }
    scales = {}

    for key, hex_, name, group, desc in BRAND:
        tokens["color"]["brand"][key] = {**color_token(hex_, desc, name), "group": group}
        sc, anchor = scale(hex_)
        scales[key] = sc
        tokens["color"][key] = {s: color_token(v) for s, v in sc.items()}
        tokens["color"]["brand"][key]["$extensions"]["org.amakomaya"]["scaleStep"] = anchor
    for key, (hex_, name, desc) in EXTRA.items():
        tokens["color"]["extended"][key] = color_token(hex_, desc, name)
    for key, hex_, name, desc in FUNCTIONAL:
        tokens["color"]["functional"][key] = color_token(hex_, desc, name)
        sc, anchor = scale(hex_)
        scales[key] = sc
        tokens["color"][key] = {s: color_token(v) for s, v in sc.items()}
    tokens["color"]["neutral"] = {s: color_token(v) for s, v in NEUTRAL.items()}
    scales["neutral"] = NEUTRAL

    # Semantic brand roles (identity level, not UI component level)
    roles = {
        "primary": "{color.brand.navy}",
        "accent": "{color.brand.rose}",
        "accent-on-dark": "{color.extended.blush}",
        "text": "{color.extended.ink}",
        "text-secondary": "{color.neutral.600}",
        "text-on-dark": "{color.neutral.0}",
        "background": "{color.neutral.0}",
        "background-warm": "{color.extended.cream}",
        "background-tint": "{color.navy.50}",
        "background-dark": "{color.brand.navy}",
        "background-deep": "{color.extended.deep}",
        "line": "{color.neutral.200}",
    }
    tokens["color"]["role"] = {k: {"$type": "color", "$value": v} for k, v in roles.items()}

    # Validated with the dataviz palette checker (lightness band, chroma floor, CVD separation).
    # Fixed order — never cycle or reorder. Brand anchors are too dark/light for chart marks,
    # so these are chart-tuned steps of the same hues (plus a plum for a sixth series).
    dataviz = [("blue", "#3461AC", "#5D8BE0"), ("marigold", "#C98516", "#C2841A"),
               ("rose", "#B02A5D", "#E2618F"), ("plum", "#7B5BB5", "#9B7FE0"),
               ("teal", "#00897B", "#25A897"), ("clay", "#D9734A", "#E0703F")]
    tokens["color"]["dataviz"] = {
        "categorical": {str(i + 1): {"$type": "color", "$value": lt, "$description": n,
                                     "$extensions": {"org.amakomaya": {"dark": dk}}}
                        for i, (n, lt, dk) in enumerate(dataviz)},
        "sequential": {s: {"$type": "color", "$value": f"{{color.teal.{s}}}"}
                       for s in ["100", "200", "300", "400", "500", "600", "700", "800", "900"]},
        "diverging": {
            "negative-strong": {"$type": "color", "$value": "{color.rose.700}"},
            "negative": {"$type": "color", "$value": "{color.rose.400}"},
            "neutral": {"$type": "color", "$value": "{color.neutral.200}"},
            "positive": {"$type": "color", "$value": "{color.teal.400}"},
            "positive-strong": {"$type": "color", "$value": "{color.teal.700}"},
        },
    }

    # ---------------- typography ----------------
    fam = {
        "brand": {"$type": "fontFamily", "$value": ["Mukta", "Noto Sans Devanagari", "system-ui", "sans-serif"],
                  "$description": "Primary typeface. Latin + Devanagari. Headings, body, signage."},
        "serif": {"$type": "fontFamily", "$value": ["Noto Serif", "Noto Serif Devanagari", "Georgia", "serif"],
                  "$description": "Secondary editorial typeface for stories, quotes, report titles."},
        "ui": {"$type": "fontFamily", "$value": ["Inter", "Mukta", "system-ui", "-apple-system", "Segoe UI", "sans-serif"],
               "$description": "Interfaces and data. Latin from Inter, Devanagari falls back to Mukta."},
        "mono": {"$type": "fontFamily", "$value": ["ui-monospace", "SFMono-Regular", "Menlo", "Consolas", "monospace"]},
    }
    weights = {"light": 300, "regular": 400, "medium": 500, "semibold": 600, "bold": 700, "extrabold": 800}
    # name: size(px), line-height, weight, family, tracking(em)
    type_scale = {
        "display-xl": (72, 1.04, 800, "brand", -0.02),
        "display": (56, 1.08, 800, "brand", -0.02),
        "h1": (44, 1.12, 700, "brand", -0.015),
        "h2": (34, 1.18, 700, "brand", -0.01),
        "h3": (27, 1.25, 600, "brand", -0.005),
        "h4": (22, 1.3, 600, "brand", 0),
        "h5": (18, 1.4, 600, "brand", 0),
        "lead": (21, 1.55, 400, "brand", 0),
        "body": (17, 1.6, 400, "brand", 0),
        "body-sm": (15, 1.55, 400, "brand", 0),
        "caption": (13, 1.45, 500, "brand", 0.01),
        "overline": (12, 1.3, 700, "brand", 0.12),
        "quote": (26, 1.4, 400, "serif", 0),
        "ui-body": (14, 1.5, 400, "ui", 0),
        "ui-label": (13, 1.4, 500, "ui", 0),
        "data-xl": (64, 1.0, 700, "ui", -0.03),
        "data-lg": (40, 1.05, 700, "ui", -0.02),
        "data-md": (24, 1.15, 600, "ui", -0.01),
    }
    tokens["font"] = {
        "family": fam,
        "weight": {k: {"$type": "fontWeight", "$value": v} for k, v in weights.items()},
        "style": {
            k: {"$type": "typography", "$value": {
                "fontFamily": f"{{font.family.{f}}}", "fontSize": f"{s}px", "lineHeight": lh,
                "fontWeight": w, "letterSpacing": f"{t}em"}}
            for k, (s, lh, w, f, t) in type_scale.items()
        },
        "devanagari": {
            "lineHeightMultiplier": {"$type": "number", "$value": 1.12,
                                      "$description": "Multiply line-height for Nepali text to clear shirorekha, matras and conjuncts."},
            "letterSpacing": {"$type": "dimension", "$value": "0em",
                              "$description": "Never track Devanagari; it breaks the headline (shirorekha)."},
        },
        "numeric": {"$type": "string", "$value": "tabular-nums lining-nums",
                    "$description": "font-variant-numeric for tables, dashboards and statistics."},
    }

    # ---------------- spacing / layout ----------------
    space = {"0": 0, "1": 2, "2": 4, "3": 8, "4": 12, "5": 16, "6": 20, "7": 24, "8": 32,
             "9": 40, "10": 48, "11": 64, "12": 80, "13": 96, "14": 128}
    radius = {"none": 0, "sm": 4, "md": 8, "lg": 12, "xl": 20, "2xl": 28, "pill": 999}
    tokens["space"] = {k: {"$type": "dimension", "$value": f"{v}px"} for k, v in space.items()}
    tokens["radius"] = {k: {"$type": "dimension", "$value": f"{v}px"} for k, v in radius.items()}
    tokens["layout"] = {
        "maxWidth": {"$type": "dimension", "$value": "1200px"},
        "gutter": {"$type": "dimension", "$value": "24px"},
        "columns": {"$type": "number", "$value": 12},
        "breakpoint": {k: {"$type": "dimension", "$value": f"{v}px"}
                       for k, v in {"sm": 640, "md": 768, "lg": 1024, "xl": 1280}.items()},
    }
    tokens["stroke"] = {
        "symbol": {"$type": "number", "$value": 7, "$description": "Symbol stroke on its 64-unit grid (≈11% of height)."},
        "icon": {"$type": "dimension", "$value": "1.75px", "$description": "Icon stroke on the 24px grid."},
        "illustration": {"$type": "dimension", "$value": "3px"},
    }
    tokens["logo"] = {
        "clearSpace": {"$type": "string", "$value": "1x",
                       "$description": "x = one quarter of the symbol height. Keep at least 1x clear on every side."},
        "minSize": {
            "symbolDigital": {"$type": "dimension", "$value": "16px"},
            "symbolPrint": {"$type": "dimension", "$value": "6mm"},
            "horizontalDigital": {"$type": "dimension", "$value": "96px", "$description": "Width"},
            "horizontalPrint": {"$type": "dimension", "$value": "25mm", "$description": "Width"},
            "verticalDigital": {"$type": "dimension", "$value": "64px", "$description": "Width"},
            "verticalPrint": {"$type": "dimension", "$value": "18mm", "$description": "Width"},
            "bilingualDigital": {"$type": "dimension", "$value": "140px", "$description": "Width; Devanagari line must stay ≥ 9px tall"},
            "bilingualPrint": {"$type": "dimension", "$value": "35mm", "$description": "Width"},
        },
    }
    tokens["motion"] = {
        "duration": {k: {"$type": "duration", "$value": f"{v}ms"} for k, v in {"fast": 120, "base": 200, "slow": 320}.items()},
        "easing": {"standard": {"$type": "cubicBezier", "$value": [0.2, 0, 0, 1]}},
    }

    # ---------------- contrast report ----------------
    report = []
    for key, sc in scales.items():
        for s, v in sc.items():
            report.append({"token": f"{key}.{s}", "hex": v,
                           "onWhite": round(contrast(v, "#FFFFFF"), 2), "onWhiteRating": wcag_rating(contrast(v, "#FFFFFF")),
                           "onNavy": round(contrast(v, "#002B5C"), 2), "onNavyRating": wcag_rating(contrast(v, "#002B5C"))})
    pairs = [
        ("Ink on White", "#1A1F33", "#FFFFFF"), ("Ink on Cream", "#1A1F33", "#FBF9F6"),
        ("Navy on White", "#002B5C", "#FFFFFF"), ("Rose on White", "#B02A5D", "#FFFFFF"),
        ("White on Navy", "#FFFFFF", "#002B5C"), ("Blush on Navy", "#F06292", "#002B5C"),
        ("White on Rose", "#FFFFFF", "#B02A5D"), ("White on Teal", "#FFFFFF", "#0E7C7B"),
        ("Navy on Marigold", "#002B5C", "#F2A33A"), ("Ink on Marigold", "#1A1F33", "#F2A33A"),
        ("White on Marigold", "#FFFFFF", "#F2A33A"), ("Marigold on Navy", "#F2A33A", "#002B5C"),
        ("White on Sky", "#FFFFFF", "#4F8FCC"), ("Navy on Sky", "#002B5C", "#4F8FCC"),
        ("White on Clay", "#FFFFFF", "#C4643C"), ("Neutral 600 on White", "#5C5A57", "#FFFFFF"),
        ("Neutral 500 on White", "#77746E", "#FFFFFF"), ("Navy on Navy 50", "#002B5C", scales["navy"]["50"]),
    ]
    key_pairs = [{"label": l, "fg": f, "bg": b, "ratio": round(contrast(f, b), 2), "rating": wcag_rating(contrast(f, b))}
                 for l, f, b in pairs]
    tokens["$extensions"] = {"org.amakomaya": {"contrastPairs": key_pairs}}

    OUT.joinpath("css").mkdir(parents=True, exist_ok=True)
    OUT.joinpath("ui").mkdir(parents=True, exist_ok=True)
    OUT.joinpath("tokens.json").write_text(json.dumps(tokens, indent=2, ensure_ascii=False) + "\n")
    OUT.joinpath("contrast-report.json").write_text(json.dumps({"pairs": key_pairs, "scales": report}, indent=2) + "\n")

    # ---------------- CSS ----------------
    header = f"/* Amakomaya brand tokens v{VERSION} — generated by scripts/build_tokens.py. Do not edit by hand. */\n"
    lines = [header, ":root {", "  /* Brand colors */"]
    for key, hex_, name, group, _ in BRAND:
        lines.append(f"  --am-{key}: {hex_};  /* {name} — {group} */")
    for key, (hex_, name, _) in EXTRA.items():
        lines.append(f"  --am-{key}: {hex_};  /* {name} */")
    for key, hex_, name, _ in FUNCTIONAL:
        lines.append(f"  --am-{key}: {hex_};")
    for key, sc in scales.items():
        lines.append(f"\n  /* {key} scale */")
        for s, v in sc.items():
            lines.append(f"  --am-{key}-{s}: {v};")
    lines.append("\n  /* Data visualization — categorical, fixed order */")
    for i, (n, lt, _) in enumerate(dataviz):
        lines.append(f"  --am-dataviz-{i + 1}: {lt};  /* {n} */")
    lines.append("}\n")
    lines.append('[data-theme="dark"] {')
    for i, (n, _, dk) in enumerate(dataviz):
        lines.append(f"  --am-dataviz-{i + 1}: {dk};")
    lines.append("}\n")
    (OUT / "css/colors.css").write_text("\n".join(lines))

    t = [header, ":root {"]
    for k, v in fam.items():
        stack = ", ".join(f'"{x}"' if " " in x else x for x in v["$value"])
        t.append(f"  --am-font-{k}: {stack};")
    for k, v in weights.items():
        t.append(f"  --am-weight-{k}: {v};")
    for k, (s, lh, w, f, tr) in type_scale.items():
        t.append(f"  --am-text-{k}-size: {s / 16:.4g}rem;")
        t.append(f"  --am-text-{k}-line: {lh};")
        t.append(f"  --am-text-{k}-weight: {w};")
        t.append(f"  --am-text-{k}-tracking: {tr}em;")
    t.append("  --am-devanagari-line-multiplier: 1.12;")
    t.append("}\n")
    t.append("""/* Utility classes. Mark Nepali content with lang="ne". */
.am-text-display-xl, .am-text-display, .am-text-h1, .am-text-h2, .am-text-h3,
.am-text-h4, .am-text-h5, .am-text-lead, .am-text-body, .am-text-body-sm,
.am-text-caption, .am-text-overline { font-family: var(--am-font-brand); }
.am-text-quote { font-family: var(--am-font-serif); }
.am-text-ui-body, .am-text-ui-label, .am-text-data-xl, .am-text-data-lg, .am-text-data-md {
  font-family: var(--am-font-ui); font-variant-numeric: tabular-nums lining-nums; }
""")
    for k in type_scale:
        t.append(f".am-text-{k} {{ font-size: var(--am-text-{k}-size); line-height: var(--am-text-{k}-line); "
                 f"font-weight: var(--am-text-{k}-weight); letter-spacing: var(--am-text-{k}-tracking); }}")
    t.append(".am-text-overline { text-transform: uppercase; }")
    t.append(":lang(ne) { letter-spacing: 0; }")
    t.append("""
/* Self-hosting: copy /fonts next to this file's project and adjust the paths.
@font-face { font-family: "Mukta"; font-weight: 400; font-display: swap; src: url("../../fonts/mukta/Mukta-Regular.ttf") format("truetype"); }
@font-face { font-family: "Mukta"; font-weight: 600; font-display: swap; src: url("../../fonts/mukta/Mukta-SemiBold.ttf") format("truetype"); }
@font-face { font-family: "Mukta"; font-weight: 700; font-display: swap; src: url("../../fonts/mukta/Mukta-Bold.ttf") format("truetype"); }
@font-face { font-family: "Mukta"; font-weight: 800; font-display: swap; src: url("../../fonts/mukta/Mukta-ExtraBold.ttf") format("truetype"); }
@font-face { font-family: "Inter"; font-weight: 100 900; font-display: swap; src: url("../../fonts/inter/Inter[opsz,wght].ttf") format("truetype"); }
@font-face { font-family: "Noto Serif"; font-weight: 100 900; font-display: swap; src: url("../../fonts/noto-serif/NotoSerif[wdth,wght].ttf") format("truetype"); }
@font-face { font-family: "Noto Serif Devanagari"; font-weight: 100 900; font-display: swap; src: url("../../fonts/noto-serif-devanagari/NotoSerifDevanagari[wdth,wght].ttf") format("truetype"); }
*/
""")
    (OUT / "css/typography.css").write_text("\n".join(t))

    sp = [header, ":root {"]
    for k, v in space.items():
        sp.append(f"  --am-space-{k}: {v / 16:.4g}rem;  /* {v}px */")
    for k, v in radius.items():
        sp.append(f"  --am-radius-{k}: {v}px;")
    sp += ["  --am-layout-max-width: 1200px;", "  --am-layout-gutter: 24px;", "  --am-layout-columns: 12;",
           "  /* Breakpoints (reference only; custom properties cannot be used in media queries) */",
           "  --am-breakpoint-sm: 640px;", "  --am-breakpoint-md: 768px;",
           "  --am-breakpoint-lg: 1024px;", "  --am-breakpoint-xl: 1280px;",
           "  --am-duration-fast: 120ms;", "  --am-duration-base: 200ms;", "  --am-duration-slow: 320ms;",
           "  --am-ease-standard: cubic-bezier(0.2, 0, 0, 1);", "}\n"]
    (OUT / "css/spacing.css").write_text("\n".join(sp))

    br = [header, '@import url("./colors.css");', '@import url("./typography.css");', '@import url("./spacing.css");', "",
          ":root {", "  /* Semantic brand roles */"]
    for k, v in roles.items():
        ref = v.strip("{}").split(".")
        var = f"--am-{ref[2]}" if ref[1] in ("brand", "extended") else f"--am-{ref[1]}-{ref[2]}"
        br.append(f"  --am-color-{k}: var({var});")
    br += ["",
           "  /* Logo */",
           "  --am-logo-clear-space: 0.25;  /* × symbol height */",
           "  --am-logo-min-symbol: 16px;",
           "  --am-logo-min-horizontal: 96px;",
           "}", "",
           "/* Brand surfaces */",
           ".am-surface-light { background: var(--am-color-background); color: var(--am-color-text); }",
           ".am-surface-warm { background: var(--am-color-background-warm); color: var(--am-color-text); }",
           ".am-surface-dark { background: var(--am-color-background-dark); color: var(--am-color-text-on-dark); }",
           ".am-surface-deep { background: var(--am-color-background-deep); color: var(--am-color-text-on-dark); }",
           ""]
    (OUT / "css/brand.css").write_text("\n".join(br))

    # ---------------- application UI tokens ----------------
    ui = {
        "$description": "Application UI tokens built on the brand tokens. For products, dashboards and mobile apps.",
        "meta": {"version": VERSION, "dependsOn": "tokens/tokens.json"},
        "light": {
            "surface": {"canvas": "#FFFFFF", "subtle": NEUTRAL["50"], "raised": "#FFFFFF", "sunken": NEUTRAL["100"], "inverse": "#002B5C"},
            "text": {"primary": NEUTRAL["900"], "secondary": NEUTRAL["600"], "disabled": NEUTRAL["400"], "inverse": "#FFFFFF", "link": "#002B5C"},
            "border": {"default": NEUTRAL["200"], "strong": NEUTRAL["300"], "focus": scales["sky"]["600"]},
            "action": {"primary": "#002B5C", "primaryHover": scales["navy"]["800"], "primaryText": "#FFFFFF",
                       "secondary": scales["navy"]["50"], "secondaryText": "#002B5C",
                       "accent": "#B02A5D", "accentHover": scales["rose"]["700"], "accentText": "#FFFFFF"},
            "status": {k: {"fg": scales[k]["700"], "bg": scales[k]["50"], "border": scales[k]["200"], "solid": h}
                       for k, h, _, _ in FUNCTIONAL},
        },
        "dark": {
            "surface": {"canvas": NEUTRAL["950"], "subtle": "#151A31", "raised": "#1C223B", "sunken": "#0B0E1E", "inverse": "#FFFFFF"},
            "text": {"primary": "#F3F2EF", "secondary": "#B9BBC8", "disabled": "#6E7186", "inverse": NEUTRAL["900"], "link": scales["sky"]["300"]},
            "border": {"default": "#2C3350", "strong": "#3E4666", "focus": scales["sky"]["300"]},
            "action": {"primary": scales["sky"]["300"], "primaryHover": scales["sky"]["200"], "primaryText": NEUTRAL["950"],
                       "secondary": "#1F2846", "secondaryText": "#E5E9F5",
                       "accent": "#F06292", "accentHover": scales["rose"]["300"], "accentText": NEUTRAL["950"]},
            "status": {k: {"fg": scales[k]["300"], "bg": scales[k]["950"], "border": scales[k]["800"], "solid": scales[k]["400"]}
                       for k, _, _, _ in FUNCTIONAL},
        },
        "radius": {"control": "8px", "card": "12px", "dialog": "16px"},
        "elevation": {"1": "0 1px 2px rgba(16,20,42,.06), 0 1px 3px rgba(16,20,42,.08)",
                      "2": "0 4px 12px rgba(16,20,42,.08)", "3": "0 12px 32px rgba(16,20,42,.12)"},
        "control": {"heightSm": "32px", "heightMd": "40px", "heightLg": "48px", "touchTarget": "44px"},
    }
    (OUT / "ui/ui-tokens.json").write_text(json.dumps(ui, indent=2) + "\n")

    def flat(d, prefix):
        for k, v in d.items():
            if isinstance(v, dict):
                yield from flat(v, f"{prefix}-{k}")
            else:
                yield f"{prefix}-{k}", v

    u = [f"/* Amakomaya application UI tokens v{VERSION} — generated by scripts/build_tokens.py.\n"
         "   Use with ../css/brand.css. Light by default; dark via [data-theme=\"dark\"] or prefers-color-scheme. */", ":root {"]
    u += [f"  {k}: {v};" for k, v in flat(ui["light"], "--am-ui")]
    u += [f"  {k}: {v};" for k, v in flat({"radius": ui["radius"], "elevation": ui["elevation"], "control": ui["control"]}, "--am-ui")]
    u.append("}")
    dark = [f"    {k}: {v};" for k, v in flat(ui["dark"], "--am-ui")]
    u.append('@media (prefers-color-scheme: dark) {\n  :root:not([data-theme="light"]) {\n' + "\n".join(dark) + "\n  }\n}")
    u.append('[data-theme="dark"] {\n' + "\n".join(d[2:] for d in dark) + "\n}\n")
    (OUT / "ui/ui.css").write_text("\n".join(u))

    print(f"tokens written: {len(report)} scale colors, {len(key_pairs)} contrast pairs")
    for p in key_pairs:
        print(f"  {p['label']:<22} {p['ratio']:>5}  {p['rating']}")
    for key in ("navy", "rose", "teal", "marigold", "sky", "clay"):
        print(f"  {key:<9}", " ".join(scales[key].values()))


if __name__ == "__main__":
    build()
