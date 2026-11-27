#!/usr/bin/env python3
"""Build rubber-stamp versions of the official logo and seal (official/).

Sources are the restored black vector masters from build_official.py, rendered
to raster. White is removed by turning darkness into opacity (anti-aliased edges
stay smooth), the result is re-inked in a single brand colour and given a worn,
uneven stamp texture.

Outputs (transparent PNGs):
  official/stamp/amakomaya-stamp-<ink>.png           logo only
  official/stamp/amakomaya-stamp-<ink>-framed.png    logo inside a double-rule frame
  official/stamp/amakomaya-seal-stamp-<ink>.png      round company seal

Requires Pillow, numpy and rsvg-convert. Run after build_official.py.
Run: python3 scripts/build_stamp.py
"""
from __future__ import annotations

import io
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OFFICIAL = ROOT / "official"
SOURCES = {  # name: (vector master, render width in px)
    "logo": (OFFICIAL / "logo" / "svg" / "amakomaya-official-primary-black.svg", 1600),
    "seal": (OFFICIAL / "seal" / "amakomaya-official-seal-black.svg", 1200),
}
OUT = OFFICIAL / "stamp"

SCALE = 4          # texture scale: sizes below are in quarter-pixels of the 358 px original
SEED = 7           # fixed so every build produces identical files

_colors = json.loads((ROOT / "tokens" / "tokens.json").read_text())["color"]


def _token(node: dict) -> str:
    return node.get("value", node.get("$value"))


INKS = {
    "navy": _token(_colors["brand"]["navy"]),
    "rose": _token(_colors["brand"]["rose"]),
    "ink": _token(_colors["extended"]["ink"]),
}


def ink_mask(svg: Path, width: int) -> np.ndarray:
    """Opacity 0..1 from darkness: white -> transparent, dark strokes -> solid."""
    png = subprocess.run(["rsvg-convert", "-w", str(width), str(svg)],
                         check=True, capture_output=True).stdout
    img = Image.open(io.BytesIO(png))
    flat = Image.new("RGBA", img.size, "white")
    flat.alpha_composite(img.convert("RGBA"))
    dark = 1.0 - np.asarray(flat.convert("L"), dtype=np.float32) / 255.0
    # levels: ignore paper tone below 12 %, treat anything above 70 % as full ink
    return np.clip((dark - 0.12) / (0.70 - 0.12), 0.0, 1.0)


def noise(shape: tuple[int, int], blur: float, rng: np.random.Generator) -> np.ndarray:
    """Smooth random field normalised to 0..1."""
    raw = Image.fromarray((rng.random(shape) * 255).astype(np.uint8))
    field = np.asarray(raw.filter(ImageFilter.GaussianBlur(blur)), dtype=np.float32)
    lo, hi = field.min(), field.max()
    return (field - lo) / (hi - lo + 1e-6)


def stamp_texture(shape: tuple[int, int], rng: np.random.Generator) -> np.ndarray:
    """Multiplier 0..1: fine speckle knock-outs plus broad patches of lighter ink."""
    speckle = noise(shape, 1.2, rng)
    holes = np.clip((speckle - 0.30) / 0.12, 0.0, 1.0)      # small pits where no ink landed
    patches = noise(shape, 18 * SCALE, rng)
    pressure = 0.62 + 0.38 * np.clip((patches - 0.2) / 0.5, 0.0, 1.0)  # uneven pressure
    return holes * pressure


def trim(mask: np.ndarray) -> np.ndarray:
    """Crop to the inked area, ignoring rows/columns that hold only stray scan specks."""
    rows = np.flatnonzero(mask.sum(axis=1) > 3 * SCALE)
    cols = np.flatnonzero(mask.sum(axis=0) > 3 * SCALE)
    return mask[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]


def frame(mask: np.ndarray) -> np.ndarray:
    """Place the logo inside a rounded double-rule frame."""
    mask = trim(mask)
    h, w = mask.shape
    pad, gap = 14 * SCALE, 5 * SCALE
    thick, thin = int(3.2 * SCALE), int(1.4 * SCALE)
    W, H = w + 2 * (pad + gap + thick), h + 2 * (pad + gap + thick)
    canvas = Image.new("L", (W, H), 0)
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle([0, 0, W - 1, H - 1], radius=18 * SCALE, outline=255, width=thick)
    inset = thick + gap
    draw.rounded_rectangle([inset, inset, W - 1 - inset, H - 1 - inset],
                           radius=14 * SCALE, outline=255, width=thin)
    out = np.asarray(canvas, dtype=np.float32) / 255.0
    off = pad + gap + thick
    out[off:off + h, off:off + w] = np.maximum(out[off:off + h, off:off + w], mask)
    return out


def colourise(mask: np.ndarray, hex_colour: str) -> Image.Image:
    r, g, b = (int(hex_colour.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    rgba = np.zeros((*mask.shape, 4), dtype=np.uint8)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = r, g, b
    rgba[..., 3] = (mask * 255).round().astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    base = ink_mask(*SOURCES["logo"])
    masks = {
        "amakomaya-stamp-{ink}": base,
        "amakomaya-stamp-{ink}-framed": frame(base),
        "amakomaya-seal-stamp-{ink}": ink_mask(*SOURCES["seal"]),
    }
    count = 0
    for pattern, mask in masks.items():
        texture = stamp_texture(mask.shape, np.random.default_rng(SEED))
        worn = mask * texture
        for name, colour in INKS.items():
            colourise(worn, colour).save(OUT / f"{pattern.format(ink=name)}.png", optimize=True)
            count += 1
    print(f"stamp: {count} files -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
