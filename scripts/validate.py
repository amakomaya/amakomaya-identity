#!/usr/bin/env python3
"""Validate the repository: well-formed SVGs, PNG exports, spelling, contrast, docs links.

Exit code 1 on any failure. Run: python3 scripts/validate.py
"""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from lib.color import contrast

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []


def fail(msg: str):
    errors.append(msg)


# 1. Every SVG parses and has a viewBox; no raster images or scripts embedded in brand SVGs.
svgs = [p for d in ("logos", "graphics", "templates") for p in (ROOT / d).rglob("*.svg")]
for p in svgs:
    try:
        root = ET.parse(p).getroot()
    except ET.ParseError as e:
        fail(f"invalid SVG {p.relative_to(ROOT)}: {e}")
        continue
    text = p.read_text()
    if "viewBox" not in root.attrib and "<symbol" not in text:  # sprites carry a viewBox per <symbol>
        fail(f"missing viewBox: {p.relative_to(ROOT)}")
    if "<script" in text or "<image" in text:
        fail(f"embedded script/raster in {p.relative_to(ROOT)}")

# 2. Every logo lockup has five color versions, each with its PNG exports.
widths = {"primary": (400, 1200, 2400), "secondary": (400, 1200, 2400), "vertical": (300, 900, 1800),
          "vertical-bilingual": (300, 900, 1800), "symbol": (256, 512, 1024)}
for layout, ws in widths.items():
    found = list((ROOT / "logos" / layout).glob("*.svg"))
    if len(found) != 5:
        fail(f"logos/{layout} should contain 5 color versions, found {len(found)}")
    for svg in found:
        for w in ws:
            if not (svg.parent / "png" / f"{svg.stem}-{w}.png").exists():
                fail(f"missing PNG {layout}/png/{svg.stem}-{w}.png")

# 3. Spelling: "Aamakomaya" never appears in assets or site copy (docs that explain the rule are exempt).
explains_rule = {"LogoPages.tsx", "Overview.tsx"}
for p in [*svgs, *(ROOT / "templates").rglob("*.html"), *(ROOT / "web/src").rglob("*.tsx")]:
    if p.name not in explains_rule and re.search(r"\bAamakomaya\b", p.read_text(), re.I):
        fail(f"misspelling 'Aamakomaya' in {p.relative_to(ROOT)}")

# 4. Contrast of the documented text pairings and functional colors.
tokens = json.loads((ROOT / "tokens/tokens.json").read_text())
must_pass = {"Ink on White": 7, "Navy on White": 7, "Rose on White": 4.5, "White on Navy": 7, "Blush on Navy": 4.5,
             "White on Teal": 4.5, "Navy on Marigold": 4.5, "Neutral 600 on White": 4.5}
for pair in tokens["$extensions"]["org.amakomaya"]["contrastPairs"]:
    need = must_pass.get(pair["label"])
    if need and contrast(pair["fg"], pair["bg"]) < need:
        fail(f"contrast {pair['label']} below {need}:1")
for k, v in tokens["color"]["functional"].items():
    if contrast(v["$value"], "#FFFFFF") < 4.5:
        fail(f"functional color {k} fails 4.5:1 on white")

# 5. Relative links and images in Markdown point to existing files.
mds = [*ROOT.glob("*.md"), *(ROOT / "guidelines").glob("*.md"), *(ROOT / "fonts").glob("*.md"), *(ROOT / "logos").rglob("*.md")]
for md in mds:
    body = md.read_text()
    for link in re.findall(r"\]\(([^)#\s]+)", body) + re.findall(r'<img src="([^"]+)"', body):
        if link.startswith(("http", "mailto:")):
            continue
        if not (md.parent / link).exists():
            fail(f"broken link in {md.relative_to(ROOT)} -> {link}")

# 6. Font licenses present.
for d in ("mukta", "inter", "noto-serif", "noto-serif-devanagari"):
    if not (ROOT / "fonts" / d / "OFL.txt").exists():
        fail(f"missing license fonts/{d}/OFL.txt")

print(f"checked {len(svgs)} SVGs, logo exports, spelling, contrast, {len(mds)} markdown files, font licenses")
if errors:
    print(f"{len(errors)} problem(s):")
    for e in errors:
        print("  ✕", e)
    sys.exit(1)
print("validation passed ✓")
