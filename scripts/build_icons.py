#!/usr/bin/env python3
"""Build the Amakomaya icon set.

Grid 24×24, 2px padding, 1.75px stroke, round caps and joins, currentColor.
The peak motif from the symbol appears where it is meaningful (roofs, pins,
speech, the mother-and-child icon). No crosses, hearts or syringes.

Outputs:
  graphics/icons/svg/<name>.svg       individual icons
  graphics/icons/amakomaya-icons.svg  SVG sprite (<symbol id="am-<name>">)
  graphics/icons/icons.json           manifest: name, label, category, keywords
  graphics/icons/png/icon-sheet.png   contact sheet
Run: python3 scripts/build_icons.py
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

from lib.brand import CREAM, INK, NAVY, ROSE

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "graphics" / "icons"

DOT = 'fill="currentColor" stroke="none"'

# name: (label, category, keywords, svg-body)
ICONS = {
    "mother-child": ("Mother and child", "care", "mother child family embrace brand",
                     '<circle cx="12" cy="4.4" r="2"/><path d="M3.5 21L10.7 10.6Q12 8.7 13.3 10.6L20.5 21"/>'
                     '<circle cx="12" cy="15.3" r="1.25"/><path d="M9.2 21L11.3 19.1Q12 18.5 12.7 19.1L14.8 21"/>'),
    "pregnancy": ("Pregnancy", "care", "pregnant antenatal mother expecting",
                  '<circle cx="10" cy="4.5" r="2"/><path d="M8.6 21V15.6C7.3 14.6 7.2 11.6 8.4 9.8C9.2 8.6 10.9 8.6 11.7 9.7'
                  'C12.1 10.3 12.3 11 12.3 11.6C15 12.2 16.5 14.1 16.3 16.2C16.1 18.1 14.6 19.2 12.6 19.2V21"/>'),
    "newborn": ("Newborn", "care", "baby infant newborn swaddle postnatal",
                '<circle cx="12" cy="6.3" r="2.6"/><rect x="8" y="10.4" width="8" height="10.6" rx="4"/>'
                '<path d="M8.4 16.2L15.6 13"/>'),
    "health-worker": ("Health worker", "people", "fchv nurse midwife community health worker volunteer",
                      '<circle cx="12" cy="6.2" r="2.7"/><path d="M5.5 21V18.5A6.5 6.5 0 0 1 18.5 18.5V21"/>'
                      '<path d="M10.2 18.6L12 16.5L13.8 18.6"/>'),
    "community": ("Community", "people", "group people mothers group community",
                  '<circle cx="6" cy="8.5" r="1.8"/><circle cx="12" cy="6.5" r="2.1"/><circle cx="18" cy="8.5" r="1.8"/>'
                  '<path d="M2.5 17.5A3.5 3.5 0 0 1 9 15.8"/><path d="M7.5 19.5A4.5 4.5 0 0 1 16.5 19.5"/>'
                  '<path d="M15 15.8A3.5 3.5 0 0 1 21.5 17.5"/>'),
    "health-post": ("Health post", "places", "health facility clinic hospital health post",
                    '<path d="M3 10.6L10.9 4.3Q12 3.4 13.1 4.3L21 10.6"/><path d="M5.5 9V20.5H18.5V9"/>'
                    '<path d="M10 20.5V15.8H14V20.5"/>'),
    "location": ("Facility location", "places", "map pin location nearest facility gps",
                 '<path d="M12 21.2S5.5 15.6 5.5 10A6.5 6.5 0 0 1 18.5 10C18.5 15.6 12 21.2 12 21.2Z"/>'
                 '<path d="M9.6 11.6L11.4 9.2Q12 8.4 12.6 9.2L14.4 11.6"/>'),
    "checkup": ("Check-up", "care", "antenatal anc visit checkup clipboard",
                '<path d="M8 4.8H6.5A1.5 1.5 0 0 0 5 6.3V19.5A1.5 1.5 0 0 0 6.5 21H17.5A1.5 1.5 0 0 0 19 19.5V6.3A1.5 1.5 0 0 0 17.5 4.8H16"/>'
                '<rect x="8" y="3" width="8" height="3.4" rx="1"/><path d="M8.6 13.4L11 15.8L15.4 11"/>'),
    "appointment": ("Next visit", "care", "calendar appointment schedule date visit",
                    '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 9.5H20.5"/>'
                    '<path d="M8 3V6.5"/><path d="M16 3V6.5"/><path d="M9.2 16.8L11.4 14.1Q12 13.4 12.6 14.1L14.8 16.8"/>'),
    "reminder": ("Reminder", "communication", "bell notification alert reminder",
                 '<path d="M6 16.5V11A6 6 0 0 1 18 11V16.5L19.5 18.5H4.5Z"/><path d="M10 21A2 2 0 0 0 14 21"/>'),
    "counselling": ("Counselling", "communication", "chat midwife counselling advice message talk",
                    '<path d="M4 5.8A1.8 1.8 0 0 1 5.8 4H18.2A1.8 1.8 0 0 1 20 5.8V14.7A1.8 1.8 0 0 1 18.2 16.5H10.5L6.5 20V16.5H5.8'
                    'A1.8 1.8 0 0 1 4 14.7Z"/><path d="M9.2 12.6L11.4 9.8Q12 9 12.6 9.8L14.8 12.6"/>'),
    "sms": ("SMS message", "communication", "sms text message reminder chat",
            '<path d="M4 5.8A1.8 1.8 0 0 1 5.8 4H18.2A1.8 1.8 0 0 1 20 5.8V14.7A1.8 1.8 0 0 1 18.2 16.5H10.5L6.5 20V16.5H5.8'
            f'A1.8 1.8 0 0 1 4 14.7Z"/><circle cx="8.5" cy="10.3" r="1" {DOT}/><circle cx="12" cy="10.3" r="1" {DOT}/>'
            f'<circle cx="15.5" cy="10.3" r="1" {DOT}/>'),
    "hotline": ("Hotline", "communication", "phone call helpline hotline toll free",
                '<rect x="5" y="2.8" width="10" height="18.4" rx="2.4"/><path d="M9 17.8H11"/>'
                '<path d="M18 9A3.6 3.6 0 0 1 18 14"/><path d="M20.4 6.8A7 7 0 0 1 20.4 16.2"/>'),
    "mobile-app": ("Mobile app", "digital", "app smartphone mobile amakomaya app",
                   '<rect x="6.5" y="2.8" width="11" height="18.4" rx="2.4"/><path d="M11 18H13"/>'
                   '<path d="M9.3 12.8L11.4 9.8Q12 9 12.6 9.8L14.7 12.8"/>'),
    "video-learning": ("Video learning", "digital", "video learn education play watch",
                       '<rect x="3" y="4.5" width="18" height="12.5" rx="2"/><path d="M10.5 8.4V13.1L14.6 10.75Z"/>'
                       '<path d="M8 20.5H16"/>'),
    "ambulance": ("Ambulance", "places", "ambulance transport emergency referral",
                  '<path d="M3 17V7.5A1.5 1.5 0 0 1 4.5 6H13.5V17"/><path d="M13.5 9H17L21 13V17H19"/>'
                  '<circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/><path d="M9 17.2H15"/>'
                  '<path d="M6 10.2H10.5"/><path d="M8 3.5V6"/>'),
    "danger-sign": ("Danger sign", "alerts", "warning danger sign emergency risk alert",
                    '<path d="M10.3 4.3L2.8 17.6A2 2 0 0 0 4.5 20.6H19.5A2 2 0 0 0 21.2 17.6L13.7 4.3A2 2 0 0 0 10.3 4.3Z"/>'
                    f'<path d="M12 9.5V13.8"/><circle cx="12" cy="17" r="1.05" {DOT}/>'),
    "heatwave": ("Heatwave", "climate", "heat sun temperature climate heatwave",
                 '<circle cx="8.5" cy="9" r="3"/><path d="M8.5 2.8V3.8"/><path d="M8.5 14.2V15.2"/><path d="M2.3 9H3.3"/>'
                 '<path d="M13.7 9H14.7"/><path d="M4.1 4.6L4.8 5.3"/><path d="M12.2 12.7L12.9 13.4"/><path d="M4.1 13.4L4.8 12.7"/>'
                 '<path d="M12.2 5.3L12.9 4.6"/><path d="M17 12.2V5A1.6 1.6 0 0 1 20.2 5V12.2A3 3 0 1 1 17 12.2Z"/>'
                 '<path d="M18.6 9V15"/>'),
    "flood": ("Flood and monsoon", "climate", "flood rain monsoon water climate",
              '<path d="M7 13A3.8 3.8 0 0 1 7.6 5.5A5 5 0 0 1 16.9 7A3 3 0 0 1 17 13Z"/>'
              '<path d="M3 17.2Q5.25 15.4 7.5 17.2T12 17.2T16.5 17.2T21 17.2"/>'
              '<path d="M3 20.8Q5.25 19 7.5 20.8T12 20.8T16.5 20.8T21 20.8"/>'),
    "safe-water": ("Safe water", "climate", "water drop clean safe drinking hygiene",
                   '<path d="M12 3S6 9.8 6 14A6 6 0 0 0 18 14C18 9.8 12 3 12 3Z"/><path d="M9.4 14.4L11.2 16.2L14.6 12.6"/>'),
    "nutrition": ("Nutrition", "care", "food nutrition diet iron meal bowl",
                  '<path d="M3.5 12H20.5A8.5 8.5 0 0 1 3.5 12Z"/><path d="M12.5 12C12.5 7.8 14.8 5 18.5 4.3C18.5 8 16.3 11 12.5 12Z"/>'
                  '<path d="M8.5 12C8.5 10 7.6 8.6 6 7.6"/>'),
    "growth": ("Child growth", "data", "growth chart height weight development",
               '<path d="M4 3.5V20H20.5"/><path d="M7 16.5C10 15.6 11.8 11.6 14 10C15.6 8.8 17.5 8 20 7.6"/>'
               f'<circle cx="14" cy="10" r="1.2" {DOT}/>'),
    "dashboard": ("Dashboard", "data", "data dashboard analytics chart dhis2 report",
                  '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7.5 16V13"/><path d="M10.5 16V9.5"/>'
                  '<path d="M13.5 16V11.5"/><path d="M16.5 16V8"/>'),
    "health-record": ("Health record", "data", "record file erecord document history",
                      '<path d="M14 3H7A2 2 0 0 0 5 5V19A2 2 0 0 0 7 21H17A2 2 0 0 0 19 19V8Z"/><path d="M14 3V8H19"/>'
                      '<path d="M8.5 13H15.5"/><path d="M8.5 16.5H13"/>'),
    "privacy": ("Privacy and consent", "digital", "privacy security consent shield protect data",
                '<path d="M12 3L19.5 6V11.5C19.5 16 16.3 19.6 12 21C7.7 19.6 4.5 16 4.5 11.5V6Z"/>'
                '<path d="M9 12L11.2 14.2L15.2 10"/>'),
    "interoperability": ("Interoperability", "digital", "fhir connect integration api link systems",
                         '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/>'
                         '<path d="M8.3 10.9L15.7 7.1"/><path d="M8.3 13.1L15.7 16.9"/>'),
    "lab-test": ("Lab test", "care", "lab test blood test laboratory screening",
                 '<path d="M9 3H15"/><path d="M10 3V8L5.4 17.8A2.2 2.2 0 0 0 7.4 21H16.6A2.2 2.2 0 0 0 18.6 17.8L14 8V3"/>'
                 '<path d="M7.4 14.5H16.6"/>'),
    "cycle": ("Period and cycle", "care", "period menstrual cycle tracker calendar",
              '<path d="M20 12A8 8 0 1 1 17.7 6.3"/><path d="M20.2 3.5V7H16.7"/>'
              '<path d="M12 8.6S9.6 11.3 9.6 12.8A2.4 2.4 0 0 0 14.4 12.8C14.4 11.3 12 8.6 12 8.6Z"/>'),
    "partnership": ("Partnership", "people", "partners collaboration partnership together",
                    '<circle cx="9" cy="12" r="5.6"/><circle cx="15" cy="12" r="5.6"/>'),
    "globe": ("Reach", "places", "global reach countries world international",
              '<circle cx="12" cy="12" r="9"/><path d="M3 12H21"/><path d="M12 3C14.5 5.5 15.6 8.6 15.6 12S14.5 18.5 12 21'
              'C9.5 18.5 8.4 15.4 8.4 12S9.5 5.5 12 3Z"/>'),
}

ATTRS = ('xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" '
         'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"')


def main():
    (OUT / "svg").mkdir(parents=True, exist_ok=True)
    (OUT / "png").mkdir(parents=True, exist_ok=True)
    manifest, symbols = [], []
    for name, (label, cat, kw, body) in ICONS.items():
        (OUT / "svg" / f"{name}.svg").write_text(f'<svg {ATTRS} aria-hidden="true">{body}</svg>\n')
        symbols.append(f'<symbol id="am-{name}" viewBox="0 0 24 24"><title>{label}</title>{body}</symbol>')
        manifest.append({"name": name, "label": label, "category": cat, "keywords": kw.split()})
    (OUT / "amakomaya-icons.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" style="display:none" fill="none" stroke="currentColor" '
        'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">' + "".join(symbols) + "</svg>\n")
    (OUT / "icons.json").write_text(json.dumps({"grid": 24, "stroke": 1.75, "icons": manifest}, indent=2) + "\n")

    cols, cell = 6, 120
    rows = (len(ICONS) + cols - 1) // cols
    W, H = cols * cell, rows * cell
    cells = []
    for i, (name, (label, _, _, body)) in enumerate(ICONS.items()):
        x, y = (i % cols) * cell, (i // cols) * cell
        color = ROSE if name == "mother-child" else NAVY
        cells.append(f'<g transform="translate({x + 36} {y + 22}) scale(2)" color="{color}" fill="none" stroke="currentColor" '
                     f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
                     f'<text x="{x + cell / 2}" y="{y + 100}" text-anchor="middle" font-family="Inter, sans-serif" '
                     f'font-size="10.5" fill="{INK}">{label}</text>')
    sheet = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
             f'<rect width="{W}" height="{H}" fill="{CREAM}"/>' + "".join(cells) + "</svg>\n")
    (OUT / "icon-sheet.svg").write_text(sheet)
    subprocess.run(["rsvg-convert", "-w", str(W * 2), str(OUT / "icon-sheet.svg"), "-o",
                    str(OUT / "png" / "icon-sheet.png")], check=True)
    print(f"{len(ICONS)} icons built")


if __name__ == "__main__":
    main()
