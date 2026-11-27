#!/usr/bin/env python3
"""Build Amakomaya brand application templates.

Every template is an editable SVG: logos are outlined vectors, all copy is live
text set in Mukta / Inter / Noto Serif (install from /fonts before editing).
Print templates use millimetre viewBoxes; bleed requirements are noted in <desc>.

Outputs:
  templates/digital/*.svg   website, app, dashboard, login, report cover, email signature (+ .html)
  templates/social/*.svg    Facebook, LinkedIn, post templates
  templates/print/*.svg     letterhead, business card, document, report, presentation, certificate, banner
  templates/programs/*.svg  RMNCH, maternal campaign, community, climate, partnership slides
  templates/**/png/*.png    previews
Run: FONTCONFIG_FILE=scripts/fonts.conf python3 scripts/build_templates.py
"""
from __future__ import annotations

import subprocess
from html import escape
from pathlib import Path

from lib.brand import BLUSH, CREAM, INK, MARIGOLD, NAVY, ROSE, TEAL, VARIANTS, WHITE, c, fmt, lockup, svg_doc

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "templates"
G = ROOT / "graphics"
BRAND = "Mukta, 'Noto Sans Devanagari', sans-serif"
UI = "Inter, Mukta, sans-serif"
SERIF = "'Noto Serif', 'Noto Serif Devanagari', Georgia, serif"
MUTED = c("neutral.600")


# ------------------------------------------------------------------ helpers
def logo(layout: str, variant: str, x: float, y: float, height: float):
    """Place a lockup at (x, y) scaled to ``height``. Returns (svg, width, height)."""
    w, h, body = lockup(layout, VARIANTS[variant], symbol_ids=False)
    s = height / h
    return f'<g transform="translate({fmt(x)} {fmt(y)}) scale({s:.5f})">{body}</g>', w * s, h * s


def logo_centered(layout: str, variant: str, cx: float, y: float, height: float):
    w, h, _ = lockup(layout, VARIANTS[variant], symbol_ids=False)
    return logo(layout, variant, cx - w * height / h / 2, y, height)[0]


def text(x, y, s, size, color=INK, weight=400, family=BRAND, anchor="start", ls=0.0, lang=None, extra=""):
    lg = f' xml:lang="{lang}"' if lang else ""
    sp = f' letter-spacing="{fmt(ls)}"' if ls else ""
    return (f'<text x="{fmt(x)}" y="{fmt(y)}" font-family="{family}" font-size="{fmt(size)}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}"{sp}{lg}{extra}>{escape(s)}</text>')


def lines(x, y, rows, size, lh, color=INK, weight=400, family=BRAND, anchor="start", lang=None):
    return "".join(text(x, y + i * lh, r, size, color, weight, family, anchor, lang=lang) for i, r in enumerate(rows))


def rect(x, y, w, h, fill, rx=0, extra=""):
    r = f' rx="{fmt(rx)}"' if rx else ""
    return f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}"{r} fill="{fill}"{extra}/>'


def peaks(cx, base, colors, start=60, step=80, sw=22, n=6):
    """Nested-peak supergraphic anchored on a baseline."""
    out = []
    for i in range(n):
        half = start + i * step
        hgt = half / 0.4335
        lx, rx_, ay = cx - half, cx + half, base - hgt
        sx, sy = lx + (cx - lx) * 0.88, base + (ay - base) * 0.88
        ex = rx_ + (cx - rx_) * 0.88
        out.append(f'<path d="M{fmt(lx)} {fmt(base)}L{fmt(sx)} {fmt(sy)}Q{fmt(cx)} {fmt(ay)} {fmt(ex)} {fmt(sy)}'
                   f'L{fmt(rx_)} {fmt(base)}" stroke="{colors[i % len(colors)]}"/>')
    return (f'<g fill="none" stroke-width="{fmt(sw)}" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(reversed(out)) + "</g>")


def embed(rel: str, x, y, w, h, cover: bool = False):
    """Inline another repository SVG (illustration, map, pattern) scaled into a box (contain or cover)."""
    src = (ROOT / rel).read_text()
    vb = src.split('viewBox="')[1].split('"')[0].split()
    inner = src.split(">", 1)[1].rsplit("</svg>", 1)[0]
    inner = inner.split("</desc>", 1)[1] if "</desc>" in inner else inner.split("</title>", 1)[-1]
    sx, sy = w / float(vb[2]), h / float(vb[3])
    s = max(sx, sy) if cover else min(sx, sy)
    return f'<g transform="translate({fmt(x)} {fmt(y)}) scale({s:.5f})">{inner}</g>'


def clipped(id_, x, y, w, h, content, rx=0):
    return (f'<clipPath id="{id_}"><rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" rx="{fmt(rx)}"/></clipPath>'
            f'<g clip-path="url(#{id_})">{content}</g>')


def icon(name, x, y, size, color):
    body = (G / "icons/svg" / f"{name}.svg").read_text().split(">", 1)[1].rsplit("</svg>", 1)[0]
    return (f'<g transform="translate({fmt(x)} {fmt(y)}) scale({size / 24:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" color="{color}">{body}</g>')


def save(group: str, name: str, w, h, body, title, desc="", unit="", png_w=1600):
    p = T / group / f"{name}.svg"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(svg_doc(w, h, body, title, desc, f"{fmt(w)}{unit}", f"{fmt(h)}{unit}"))
    out = T / group / "png" / f"{name}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["rsvg-convert", "-w", str(png_w), str(p), "-o", str(out)], check=True)


NAVY_PEAKS = [c("navy.800"), c("navy.700"), BLUSH, c("navy.700"), MARIGOLD, c("navy.800")]


# ------------------------------------------------------------------ digital
def website():
    W, H = 1440, 1100
    b = [rect(0, 0, W, H, WHITE), logo("primary", "color", 80, 32, 40)[0]]
    nav = ["Our work", "Programs", "Impact", "App", "Resources", "About"]
    b += [text(560 + i * 108, 58, n, 16, INK, 500, UI) for i, n in enumerate(nav)]
    b += [rect(1222, 30, 138, 44, NAVY, 22), text(1291, 58, "Partner with us", 14, WHITE, 600, UI, "middle"),
          f'<line x1="0" y1="104" x2="{W}" y2="104" stroke="{c("neutral.100")}"/>']
    b += [rect(0, 104, W, 560, CREAM),
          clipped("hero-art", 760, 104, 680, 560, embed("graphics/illustrations/mother-child.svg", 760, 104, 680, 560, True)),
          text(80, 210, "MATERNAL & CHILD HEALTH · NEPAL", 13, ROSE, 700, UI, ls=1.6),
          lines(80, 290, ["Every mother deserves", "a happy, healthy,", "fearless pregnancy."], 60, 68, NAVY, 800),
          text(80, 520, "हरेक आमाको सुरक्षित र खुसी गर्भावस्था", 26, ROSE, 600, lang="ne"),
          lines(80, 568, ["Free counselling, reminders and trusted guidance in Nepali —",
                          "for mothers, families and health workers since 2009."], 19, 30, MUTED),
          rect(80, 612, 190, 52, ROSE, 26), text(175, 644, "Get the app", 17, WHITE, 600, UI, "middle")]
    fy = 760
    b += [rect(0, fy, W, H - fy, NAVY), logo("secondary", "reversed", 80, fy + 70, 56)[0],
          text(80, fy + 175, "Wishing every mother a happy, healthy,", 16, c("navy.200")),
          text(80, fy + 199, "fearless, joyful pregnancy.", 16, c("navy.200"))]
    cols = {"Programs": ["RMNCH", "Climate-smart care", "Amakomaya Care"],
            "Resources": ["Health guides", "Reports", "Brand book"],
            "Contact": ["Kathmandu, Nepal", "hello@amakomaya.com", "LinkedIn · Facebook"]}
    for i, (h_, items) in enumerate(cols.items()):
        x = 640 + i * 250
        b.append(text(x, fy + 90, h_, 14, BLUSH, 700, UI, ls=0.8))
        b += [text(x, fy + 124 + j * 30, it, 15, WHITE, 400, UI) for j, it in enumerate(items)]
    b += [f'<line x1="80" y1="{fy + 260}" x2="{W - 80}" y2="{fy + 260}" stroke="{c("navy.700")}"/>',
          text(80, fy + 296, "© 2026 Amakomaya · Aamako Maya Apps Pvt. Ltd.", 13, c("navy.300"), 400, UI),
          text(W - 80, fy + 296, "Privacy · Terms · Accessibility", 13, c("navy.300"), 400, UI, "end")]
    save("digital", "website-header-footer", W, H, "".join(b), "Website header, hero and footer",
         "Contact details are placeholders.")


def phone(x, y, screen, key):
    w, h = 390, 844
    return (f'<g transform="translate({fmt(x)} {fmt(y)})">{rect(-10, -10, w + 20, h + 20, "#11131C", 58)}'
            + clipped(f"ph-{key}", 0, 0, w, h, screen, 48) + rect(w / 2 - 60, 12, 120, 32, "#11131C", 16) + "</g>")


def mobile_app():
    W, H = 1500, 1000
    splash = (rect(0, 0, 390, 844, NAVY) + peaks(195, 900, [c("navy.800"), c("navy.700"), BLUSH, c("navy.700")], 50, 70, 16, 5)
              + logo_centered("vertical-bilingual", "reversed", 195, 230, 160)
              + text(195, 470, "आमाको माया, हरेक पाइलामा", 18, c("navy.200"), 500, anchor="middle", lang="ne"))

    login = (rect(0, 0, 390, 844, WHITE) + logo_centered("symbol", "color", 195, 110, 56)
             + text(195, 225, "स्वागत छ", 30, NAVY, 700, anchor="middle", lang="ne")
             + text(195, 258, "Welcome to Amakomaya", 16, MUTED, 400, UI, "middle"))
    for i, (lab, val) in enumerate([("Mobile number", "98XX-XXXXXX"), ("PIN", "• • • •")]):
        y = 320 + i * 96
        login += (text(32, y, lab, 13, INK, 600, UI) + rect(32, y + 10, 326, 52, c("neutral.50"), 10, f' stroke="{c("neutral.200")}"')
                  + text(48, y + 43, val, 16, MUTED, 400, UI))
    login += (rect(32, 540, 326, 54, NAVY, 27) + text(195, 573, "Log in · लग इन", 16, WHITE, 600, UI, "middle")
              + text(195, 630, "New here? Create an account", 14, ROSE, 600, UI, "middle")
              + rect(32, 720, 326, 70, c("rose.50"), 14) + icon("hotline", 48, 740, 30, ROSE)
              + text(92, 750, "Free counselling", 14, INK, 600, UI) + text(92, 772, "Talk to a midwife today", 13, MUTED, 400, UI))

    home = (rect(0, 0, 390, 844, CREAM) + rect(0, 0, 390, 250, NAVY)
            + text(24, 96, "नमस्ते, सीता", 26, WHITE, 700, lang="ne") + text(24, 124, "Week 24 of your pregnancy", 15, c("navy.200"), 400, UI)
            + rect(24, 150, 342, 150, WHITE, 18) + text(44, 186, "NEXT CHECK-UP", 11, ROSE, 700, UI, ls=1.2)
            + text(44, 222, "Thursday, 4th visit", 22, INK, 700) + text(44, 250, "Tokha Health Post · 10:00", 14, MUTED, 400, UI)
            + icon("appointment", 312, 176, 34, NAVY))
    cards = [("counselling", "Counselling", ROSE), ("danger-sign", "Danger signs", c("error.600")),
             ("nutrition", "Nutrition", TEAL), ("heatwave", "Heat alerts", c("marigold.600"))]
    for i, (ic, lab, col) in enumerate(cards):
        x, y = 24 + (i % 2) * 176, 330 + (i // 2) * 136
        home += rect(x, y, 166, 120, WHITE, 16) + icon(ic, x + 18, y + 18, 32, col) + text(x + 18, y + 96, lab, 15, INK, 600, UI)
    home += rect(0, 770, 390, 74, WHITE) + "".join(icon(n, 40 + i * 88, 786, 26, ROSE if i == 0 else NAVY)
                                                   for i, n in enumerate(["mother-child", "appointment", "counselling", "health-record"]))
    b = rect(0, 0, W, H, c("navy.50")) + phone(90, 78, splash, "a") + phone(555, 78, login, "b") + phone(1020, 78, home, "c")
    save("digital", "mobile-app", W, H, b, "Mobile app branding: splash, login and home",
         "Sample name and appointment shown for illustration.")


def dashboard():
    W, H = 1440, 900
    b = [rect(0, 0, W, H, c("neutral.50")), rect(0, 0, 248, H, NAVY), logo("primary", "reversed", 28, 30, 32)[0]]
    nav = [("dashboard", "Overview"), ("pregnancy", "Pregnancies"), ("appointment", "Visits"), ("danger-sign", "Alerts"),
           ("community", "Health workers"), ("location", "Facilities"), ("health-record", "Reports")]
    for i, (ic, lab) in enumerate(nav):
        y = 120 + i * 52
        if i == 0:
            b.append(rect(16, y - 30, 216, 44, c("navy.800"), 10))
        b += [icon(ic, 32, y - 20, 22, BLUSH if i == 0 else c("navy.200")),
              text(68, y - 3, lab, 15, WHITE if i == 0 else c("navy.200"), 600 if i == 0 else 400, UI)]
    b += [text(288, 66, "Maternal care overview", 26, INK, 700),
          text(288, 92, "Bagmati Province · last 12 months · SAMPLE DATA", 14, MUTED, 400, UI),
          rect(1180, 44, 220, 40, WHITE, 8, f' stroke="{c("neutral.200")}"'), text(1196, 70, "Jan – Dec 2026  ▾", 14, INK, 500, UI)]
    kpis = [("Registered pregnancies", "12,480", "+8.2%", NAVY), ("4+ ANC visits", "71%", "+3 pts", c("dataviz.categorical.3")),
            ("Facility births", "79%", "+2 pts", c("dataviz.categorical.5")), ("Open danger alerts", "36", "−12", c("error.600"))]
    for i, (lab, v, d, col) in enumerate(kpis):
        x = 288 + i * 284
        b += [rect(x, 120, 268, 130, WHITE, 12), rect(x, 120, 5, 130, col, 2), text(x + 24, 156, lab, 14, MUTED, 500, UI),
              text(x + 22, 210, v, 40, INK, 700, UI, ls=-1), text(x + 24, 236, d + " vs last year", 13, c("success.700"), 600, UI)]
    b += [rect(288, 274, 700, 400, WHITE, 12), embed("graphics/dataviz/chart-line.svg", 300, 286, 676, 380),
          rect(1004, 274, 396, 400, WHITE, 12), text(1024, 306, "Coverage by province", 16, INK, 700),
          embed("graphics/maps/nepal-choropleth-example.svg", 1014, 330, 376, 300)]
    b += [rect(288, 694, 1112, 180, WHITE, 12), text(312, 728, "Upcoming high-risk visits", 16, INK, 700)]
    rows = [("Sita K.", "Week 34", "Tokha HP", "High blood pressure", "error"),
            ("Maya T.", "Week 28", "Gokarneshwor", "Anaemia", "warning"),
            ("Rita B.", "Week 38", "Paropakar", "Previous C-section", "info")]
    for i, (n, w_, f, r, st) in enumerate(rows):
        y = 768 + i * 34
        b += [text(312, y, n, 14, INK, 600, UI), text(480, y, w_, 14, MUTED, 400, UI), text(620, y, f, 14, MUTED, 400, UI),
              rect(860, y - 17, 180, 24, c(f"{st}.50"), 12), text(950, y, r, 12, c(f"{st}.700"), 600, UI, "middle")]
    save("digital", "dashboard", W, H, "".join(b), "Dashboard identity", "Names and figures are fictional samples.")


def login_screen():
    W, H = 1440, 900
    art = peaks(720, H + 30, [c("navy.800"), c("navy.700"), BLUSH, c("navy.700")], 60, 100, 30, 4)
    b = [rect(0, 0, W, H, WHITE), rect(0, 0, 720, H, NAVY), clipped("lg", 0, 0, 720, H, art),
         logo("secondary", "reversed", 80, 80, 64)[0], lines(80, 640, ["Care that reaches", "every mother."], 44, 52, WHITE, 800),
         text(80, 760, "Amakomaya Health Worker Portal", 17, c("navy.200"), 400, UI)]
    x0 = 860
    b += [text(x0, 250, "Sign in", 36, INK, 700),
          text(x0, 284, "Use your facility account · आफ्नो खाता प्रयोग गर्नुहोस्", 15, MUTED, 400, UI, lang="ne")]
    for i, (lab, val) in enumerate([("Email or mobile", "health.worker@facility.gov.np"), ("Password", "••••••••••")]):
        y = 350 + i * 100
        b += [text(x0, y, lab, 14, INK, 600, UI), rect(x0, y + 12, 440, 52, WHITE, 8, f' stroke="{c("neutral.300")}"'),
              text(x0 + 16, y + 45, val, 15, MUTED, 400, UI)]
    b += [rect(x0, 580, 440, 54, NAVY, 8), text(x0 + 220, 613, "Sign in", 16, WHITE, 600, UI, "middle"),
          text(x0, 680, "Forgot password?", 14, ROSE, 600, UI), icon("privacy", x0, 760, 20, TEAL),
          text(x0 + 30, 776, "Protected health information. Access is logged.", 13, MUTED, 400, UI)]
    save("digital", "login-screen", W, H, "".join(b), "Login screen")


def report_cover_digital():
    W, H = 1240, 1754
    b = [rect(0, 0, W, H, NAVY), clipped("rcd", 0, 0, W, H, peaks(W * 0.85, H + 40, NAVY_PEAKS, 120, 150, 46, 5)),
         logo("primary", "reversed", 100, 110, 70)[0], text(100, 520, "ANNUAL REPORT 2026", 26, BLUSH, 700, UI, ls=3),
         lines(100, 640, ["Every mother,", "every step."], 104, 112, WHITE, 800),
         text(100, 900, "हरेक आमा, हरेक पाइला", 44, c("navy.200"), 600, lang="ne"),
         text(100, 1640, "amakomaya.com", 24, c("navy.200"), 500, UI)]
    save("digital", "digital-report-cover", W, H, "".join(b), "Digital report cover", png_w=900)


def email_signature():
    W, H = 600, 170
    b = [rect(0, 0, W, H, WHITE), logo("symbol", "color", 24, 28, 64)[0],
         f'<line x1="112" y1="24" x2="112" y2="146" stroke="{c("neutral.200")}" stroke-width="1.5"/>',
         text(132, 46, "Sunita Shrestha", 20, NAVY, 700), text(132, 70, "Program Manager, Maternal Health", 14, INK, 400, UI),
         text(132, 100, "+977 98XX XXX XXX  ·  sunita@amakomaya.com", 13, MUTED, 400, UI),
         text(132, 122, "amakomaya.com", 13, ROSE, 600, UI),
         text(132, 148, "Wishing every mother a happy, healthy, fearless pregnancy.", 12, MUTED, 400, SERIF, extra=' font-style="italic"')]
    save("digital", "email-signature", W, H, "".join(b), "Email signature", "Sample name and contact details.", png_w=1200)
    (T / "digital" / "email-signature.html").write_text("""<!-- Amakomaya email signature. Replace the name, role, phone and email.
     Host logos/symbol/png/amakomaya-symbol-color-256.png on amakomaya.com and update the src.
     Tables + inline styles are used because email clients ignore stylesheets. -->
<table cellpadding="0" cellspacing="0" border="0" style="font-family: Mukta, Inter, Arial, sans-serif; color:#1A1F33;">
  <tr>
    <td style="padding-right:16px; border-right:1.5px solid #DCD8D1; vertical-align:top;">
      <img src="https://amakomaya.com/brand/amakomaya-symbol-color-256.png" width="56" height="58" alt="Amakomaya" style="display:block;">
    </td>
    <td style="padding-left:16px; vertical-align:top;">
      <div style="font-size:18px; font-weight:700; color:#002B5C; line-height:1.2;">Full Name</div>
      <div style="font-size:14px; line-height:1.5;">Job title, Team</div>
      <div style="font-size:13px; color:#5C5A57; line-height:1.6;">+977 98XX XXX XXX &nbsp;·&nbsp; name@amakomaya.com</div>
      <div style="font-size:13px; line-height:1.6;"><a href="https://amakomaya.com" style="color:#B02A5D; font-weight:600; text-decoration:none;">amakomaya.com</a></div>
      <div style="font-size:12px; color:#5C5A57; font-style:italic; padding-top:4px;">Wishing every mother a happy, healthy, fearless pregnancy.</div>
    </td>
  </tr>
</table>
""")


# ------------------------------------------------------------------ social
def facebook_cover():
    W, H = 1640, 624
    b = [rect(0, 0, W, H, NAVY), clipped("fb", 0, 0, W, H, peaks(1420, H + 30, NAVY_PEAKS, 60, 80, 24, 6)),
         text(120, 250, "Wishing every mother a", 54, WHITE, 800), text(120, 314, "happy, healthy, fearless pregnancy.", 54, WHITE, 800),
         text(120, 382, "हरेक आमाको सुरक्षित र खुसी गर्भावस्थाको कामना", 30, BLUSH, 600, lang="ne"),
         logo("primary", "reversed", 120, 440, 44)[0]]
    save("social", "facebook-cover", W, H, "".join(b), "Facebook cover",
         "1640×624. Keep text inside the central safe area; the profile picture covers the lower left on desktop.")


def linkedin_banner():
    W, H = 1584, 396
    b = [rect(0, 0, W, H, CREAM), clipped("li", 1120, 0, 464, H, embed("graphics/patterns/pattern-community.svg", 1120, 0, 594, 396, True)),
         text(440, 170, "Digital health for every mother in Nepal", 36, NAVY, 800),
         text(440, 220, "Counselling · Reminders · Interoperable records · Data for decisions", 19, MUTED, 400, UI),
         logo("primary", "color", 440, 268, 40)[0]]
    save("social", "linkedin-banner", W, H, "".join(b), "LinkedIn banner",
         "1584×396. The profile photo overlaps the left 400 px — keep content right of x=440.")


def post_impact():
    W, H = 1080, 1080
    b = [rect(0, 0, W, H, NAVY), clipped("pi", 0, 0, W, H, peaks(W - 40, H + 30, [c("navy.800"), c("navy.700"), BLUSH], 60, 90, 24, 5)),
         text(90, 150, "OUR IMPACT SINCE 2009", 26, BLUSH, 700, UI, ls=3),
         text(84, 430, "2.5M", 240, WHITE, 700, UI, ls=-8), text(90, 520, "women supported through", 44, WHITE, 600),
         text(90, 576, "pregnancy and early motherhood", 44, WHITE, 600),
         f'<line x1="90" y1="660" x2="400" y2="660" stroke="{BLUSH}" stroke-width="6" stroke-linecap="round"/>',
         text(90, 730, "100K+ children benefited · Nepal + 6 countries", 26, c("navy.200"), 400, UI),
         text(90, 1000, "Source: Amakomaya programme figures, as published.", 20, c("navy.300"), 400, UI),
         logo("symbol", "reversed", 900, 90, 90)[0]]
    save("social", "post-impact-statistic", W, H, "".join(b), "Social post: impact statistic", png_w=1080)


def post_announcement():
    W, H = 1080, 1080
    b = [rect(0, 0, W, H, c("rose.50")), embed("graphics/illustrations/health-worker-visit.svg", 160, 0, 760, 570),
         rect(0, 560, W, 520, WHITE), text(90, 650, "ANNOUNCEMENT · सूचना", 24, ROSE, 700, UI, ls=2, lang="ne"),
         lines(90, 730, ["Free midwife counselling", "now open 24 hours"], 62, 72, NAVY, 800),
         text(90, 900, "निःशुल्क परामर्श अब २४ घण्टा", 36, INK, 600, lang="ne"),
         rect(90, 950, 330, 64, ROSE, 32), text(255, 992, "Call 1660-XX-XXXXX", 24, WHITE, 600, UI, "middle"),
         logo("primary", "color", 700, 965, 44)[0]]
    save("social", "post-announcement", W, H, "".join(b), "Social post: announcement", "Hotline number is a placeholder.", png_w=1080)


def post_campaign():
    W, H = 1080, 1350
    b = [rect(0, 0, W, H, TEAL), clipped("cp", 0, 1090, W, 260, peaks(W - 80, H + 30, [c("teal.700"), c("teal.800"), MARIGOLD], 60, 90, 24, 6)),
         text(90, 170, "#HarekAamaSurakshit", 34, MARIGOLD, 700, UI),
         lines(90, 300, ["Know the", "danger signs."], 112, 118, WHITE, 800),
         text(90, 560, "खतराका संकेत चिनौं", 56, c("teal.100"), 600, lang="ne")]
    for i, s in enumerate(["Bleeding", "Severe headache or blurred vision", "Baby moving less"]):
        y = 640 + i * 80
        b += [rect(90, y, 760, 62, WHITE, 31, ' fill-opacity="0.14"'), icon("danger-sign", 110, y + 14, 34, MARIGOLD),
              text(164, y + 42, s, 28, WHITE, 600)]
    b += [text(90, 1000, "Go to a health facility immediately.", 34, WHITE, 700),
          text(90, 1050, "तुरुन्त स्वास्थ्य संस्था जानुहोस्।", 30, c("teal.100"), 500, lang="ne"),
          logo("primary", "reversed", 90, 1230, 50)[0]]
    save("social", "post-campaign", W, H, "".join(b), "Social post: campaign", png_w=1080)


# ------------------------------------------------------------------ print (mm)
def letterhead():
    W, H = 210, 297
    b = [rect(0, 0, W, H, WHITE), logo("secondary", "color", 20, 18, 15)[0], rect(0, 0, 6, H, NAVY), rect(0, 0, 6, 40, ROSE),
         text(190, 24, "Aamako Maya Apps Pvt. Ltd.", 3.2, INK, 600, UI, "end"),
         text(190, 29, "Kathmandu, Nepal", 3, MUTED, 400, UI, "end"),
         text(190, 34, "hello@amakomaya.com · amakomaya.com", 3, MUTED, 400, UI, "end"),
         text(20, 60, "17 November 2026", 3.6, INK), text(20, 74, "Subject: Letter heading in Mukta SemiBold", 4.2, NAVY, 600),
         lines(20, 86, ["Body copy is set in Mukta Regular 10.5 pt with 1.5 line spacing. Keep 20 mm side margins.",
                        "The navy edge bar and rose tab are fixed elements; do not move or recolor them.",
                        "Nepali uses the same typeface: हरेक आमाको सुरक्षित र खुसी गर्भावस्था।"], 3.7, 5.6),
         f'<line x1="20" y1="277" x2="190" y2="277" stroke="{c("neutral.200")}" stroke-width="0.3"/>',
         text(20, 283, "Wishing every mother a happy, healthy, fearless, joyful pregnancy.", 2.8, MUTED, 400, SERIF, extra=' font-style="italic"'),
         text(190, 283, "amakomaya.com", 2.8, ROSE, 600, UI, "end")]
    save("print", "letterhead-a4", W, H, "".join(b), "Letterhead A4", "210×297 mm. Add 3 mm bleed for the edge bar.", "mm", 1240)


def business_card():
    W, H, gap = 85, 55, 8
    front = (rect(0, 0, W, H, NAVY) + clipped("bc", 0, 0, W, H, peaks(68, H + 2, [c("navy.800"), c("navy.700"), BLUSH], 5, 7, 2.2, 5))
             + logo("vertical-bilingual", "reversed", 8, 12, 26)[0])
    back = (rect(0, 0, W, H, WHITE) + rect(0, H - 3, W, 3, ROSE) + logo("symbol", "color", 70, 7, 8)[0]
            + text(7, 16, "Sunita Shrestha", 4.4, NAVY, 700) + text(7, 21.5, "Program Manager, Maternal Health", 2.7, INK, 400, UI)
            + text(7, 34, "+977 98XX XXX XXX", 2.6, INK, 400, UI) + text(7, 38.5, "sunita@amakomaya.com", 2.6, INK, 400, UI)
            + text(7, 43, "amakomaya.com", 2.6, ROSE, 600, UI))
    TW, TH = W * 2 + gap * 3, H + gap * 2
    b = (rect(0, 0, TW, TH, c("neutral.100")) + f'<g transform="translate({gap} {gap})">{front}</g>'
         + f'<g transform="translate({W + gap * 2} {gap})">{back}</g>')
    save("print", "business-card", TW, TH, b, "Business card front and back", "85×55 mm each, 3 mm bleed. Sample name.", "mm", 1400)


def document_template():
    W, H = 210, 297
    b = [rect(0, 0, W, H, WHITE), logo("primary", "color", 20, 14, 9)[0], text(190, 21, "Internal · v1.0 · 2026", 2.8, MUTED, 400, UI, "end"),
         f'<line x1="20" y1="30" x2="190" y2="30" stroke="{NAVY}" stroke-width="0.5"/>',
         text(20, 48, "POLICY DOCUMENT", 3, ROSE, 700, UI, ls=0.5), text(20, 60, "Data Protection and Consent Policy", 8, NAVY, 700),
         text(20, 76, "1. Purpose", 5, NAVY, 600),
         lines(20, 85, ["Headings: Mukta SemiBold, Ama Navy. Body: Mukta Regular 10.5 pt, Ink, 1.5 line spacing.",
                        "Tables use Inter with tabular numerals. Callouts sit on Navy 50 with a 1 mm navy rule."], 3.7, 5.6),
         text(20, 108, "2. Key figures", 5, NAVY, 600), rect(20, 114, 170, 8, c("navy.50"))]
    for j, h_ in enumerate(["Indicator", "2025", "2026", "Change"]):
        b.append(text(24 + j * 42, 119.5, h_, 3, NAVY, 600, UI))
    rows = [["Consent recorded", "88%", "94%", "+6"], ["Requests answered", "120", "164", "+44"], ["Breaches reported", "0", "0", "0"]]
    for i, r in enumerate(rows):
        b += [text(24 + j * 42, 130 + i * 8, v, 3.2, INK, 400, UI) for j, v in enumerate(r)]
        b.append(f'<line x1="20" y1="{133 + i * 8}" x2="190" y2="{133 + i * 8}" stroke="{c("neutral.200")}" stroke-width="0.2"/>')
    b += [rect(20, 165, 170, 22, c("navy.50")), rect(20, 165, 1, 22, NAVY), text(26, 174, "Note", 3.6, NAVY, 700),
          text(26, 181, "Figures in this template are samples only.", 3.4), text(105, 287, "Page 1 of 4", 2.8, MUTED, 400, UI, "middle")]
    save("print", "document-template-a4", W, H, "".join(b), "Official document template", "210×297 mm.", "mm", 1240)


def report_cover_print():
    W, H = 210, 297
    b = [rect(0, 0, W, H, CREAM), clipped("rc", 0, 150, W, 147, embed("graphics/illustrations/climate-care.svg", 0, 150, 210, 158, True)),
         logo("primary", "color", 20, 20, 11)[0], text(20, 62, "RESEARCH REPORT · 2026", 3.4, ROSE, 700, UI, ls=0.6),
         lines(20, 82, ["Heat, monsoon and", "safe motherhood"], 13, 14.5, NAVY, 800),
         text(20, 118, "Climate-resilient pregnancy care in Nepal's Terai", 5, INK, 400, SERIF),
         text(20, 128, "तराईमा जलवायु-अनुकूल गर्भावस्था हेरचाह", 4.6, MUTED, 500, lang="ne")]
    save("print", "report-cover-a4", W, H, "".join(b), "A4 report cover", "210×297 mm, 3 mm bleed.", "mm", 1240)


def presentation_cover():
    W, H = 1920, 1080
    b = [rect(0, 0, W, H, NAVY), embed("graphics/maps/nepal-dotted-reversed.svg", 960, 330, 900, 420),
         logo("primary", "reversed", 120, 100, 60)[0], text(120, 420, "PARTNER BRIEFING · 2026", 26, BLUSH, 700, UI, ls=3),
         lines(120, 530, ["Digital health that", "reaches every mother"], 80, 92, WHITE, 800),
         text(120, 760, "Presenter name · Role · Date", 28, c("navy.200"), 400, UI)]
    save("print", "presentation-cover", W, H, "".join(b), "Presentation cover (16:9)", png_w=1600)


def certificate():
    W, H = 297, 210
    b = [rect(0, 0, W, H, WHITE), rect(8, 8, W - 16, H - 16, "none", 0, f' stroke="{NAVY}" stroke-width="0.6"'),
         rect(11, 11, W - 22, H - 22, "none", 0, f' stroke="{c("navy.200")}" stroke-width="0.3"'),
         clipped("ce", 11, 172, W - 22, 27, embed("graphics/patterns/pattern-dhaka.svg", 11, 172, 275, 183, True)),
         logo_centered("vertical-bilingual", "color", W / 2, 20, 30),
         text(W / 2, 70, "CERTIFICATE OF APPRECIATION", 5, ROSE, 700, UI, "middle", ls=1),
         text(W / 2, 82, "This certificate is presented to", 4, MUTED, 400, SERIF, "middle"),
         text(W / 2, 102, "Recipient Name", 14, NAVY, 700, anchor="middle"),
         text(W / 2, 116, "for outstanding volunteer counselling of mothers during 2026.", 4.4, INK, 400, SERIF, "middle"),
         f'<line x1="60" y1="150" x2="120" y2="150" stroke="{INK}" stroke-width="0.3"/>',
         f'<line x1="177" y1="150" x2="237" y2="150" stroke="{INK}" stroke-width="0.3"/>',
         text(90, 156, "Executive Director", 3.2, MUTED, 400, UI, "middle"), text(207, 156, "Date", 3.2, MUTED, 400, UI, "middle")]
    save("print", "certificate-a4-landscape", W, H, "".join(b), "Certificate", "297×210 mm.", "mm", 1600)


def event_banner():
    W, H = 850, 2000
    b = [rect(0, 0, W, H, NAVY), clipped("eb", 0, 0, W, H, peaks(W / 2, H + 40, NAVY_PEAKS, 90, 110, 34, 4)),
         logo_centered("vertical-bilingual", "reversed", W / 2, 140, 260),
         text(W / 2, 620, "Safe Motherhood", 86, WHITE, 800, anchor="middle"), text(W / 2, 712, "Summit 2026", 86, WHITE, 800, anchor="middle"),
         text(W / 2, 800, "सुरक्षित मातृत्व सम्मेलन", 50, BLUSH, 600, anchor="middle", lang="ne"),
         text(W / 2, 900, "Kathmandu · 12–13 March", 36, c("navy.200"), 500, UI, "middle")]
    save("print", "event-banner-rollup", W, H, "".join(b), "Event roll-up banner",
         "850×2000 mm roll-up. Keep the bottom 150 mm free of content (stand base). Sample event.", "mm", 800)


# ------------------------------------------------------------------ programs
def program_sheet(name, title_en, title_ne, tag, color, light, art, msg, bullets, icons):
    """Program identity sheet: program name endorsed by the Amakomaya logo, as an A4 poster."""
    W, H = 1240, 1754
    b = [rect(0, 0, W, H, WHITE), rect(0, 0, W, 900, light), clipped(f"pg-{name}", 0, 0, W, 900, embed(art, 0, 80, 1240, 930, True)),
         rect(0, 0, W, 270, light, extra=' fill-opacity="0.92"'),
         rect(80, 80, 6, 150, color), text(110, 116, tag, 22, color, 700, UI, ls=2),
         text(110, 176, title_en, 52, NAVY, 800), text(110, 228, title_ne, 34, color, 600, lang="ne"),
         lines(80, 1000, msg, 56, 66, NAVY, 800)]
    for i, (ic, line) in enumerate(zip(icons, bullets)):
        y = 1180 + i * 92
        b += [rect(80, y, 64, 64, light, 16), icon(ic, 96, y + 16, 32, color), text(170, y + 42, line, 28, INK, 500)]
    b += [logo("primary", "color", 80, 1600, 64)[0], text(W - 80, 1648, "A programme by Amakomaya", 22, MUTED, 500, UI, "end")]
    save("programs", name, W, H, "".join(b), f"{title_en} — program identity", png_w=900)


def partnership_deck():
    W, H = 1920, 1080
    s1 = (rect(0, 0, W, H, CREAM) + embed("graphics/shapes/nested-peaks-cream.svg", 1000, 230, 920, 850, True)
          + logo("primary", "color", 120, 100, 56)[0] + text(120, 400, "INNOVATION & PARTNERSHIP", 26, ROSE, 700, UI, ls=3)
          + lines(120, 500, ["Building Nepal's", "maternal health", "infrastructure, together"], 76, 88, NAVY, 800)
          + text(120, 830, "Partner presentation · 2026", 28, MUTED, 400, UI))
    save("programs", "innovation-partnership-title", W, H, clipped("s1", 0, 0, W, H, s1), "Partnership presentation — title slide", png_w=1600)

    s2 = (rect(0, 0, W, H, WHITE) + rect(0, 0, W, 8, NAVY) + logo("symbol", "color", 1780, 60, 50)[0]
          + text(120, 140, "HOW WE WORK WITH PARTNERS", 22, ROSE, 700, UI, ls=2) + text(120, 210, "One platform, many hands", 56, NAVY, 800))
    cols = [("interoperability", "Interoperable", ["FHIR and DHIS2 links connect", "the app with government", "records."]),
            ("community", "Community-led", ["Health workers and volunteer", "midwives counsel families", "in Nepali."]),
            ("dashboard", "Data for decisions", ["Dashboards show coverage", "gaps for local governments."]),
            ("privacy", "Safe by design", ["Consent, privacy and security", "are built in from day one."])]
    for i, (ic, h_, rows) in enumerate(cols):
        x = 120 + i * 430
        s2 += (rect(x, 300, 400, 420, CREAM, 20) + rect(x + 32, 336, 80, 80, WHITE, 20) + icon(ic, x + 52, 356, 40, NAVY)
               + text(x + 32, 480, h_, 32, NAVY, 700) + lines(x + 32, 530, rows, 22, 32, INK, 400, UI))
    s2 += rect(120, 790, 1680, 180, NAVY, 20)
    for i, (v, l_) in enumerate([("2.5M", "women supported*"), ("100K+", "children benefited*"), ("2009", "serving Nepal since")]):
        x = 180 + i * 560
        s2 += text(x, 900, v, 72, WHITE, 700, UI, ls=-2) + text(x + 250, 893, l_, 24, c("navy.200"), 400, UI)
    s2 += text(120, 1030, "*As published by Amakomaya. Verify before external use.", 18, MUTED, 400, UI)
    save("programs", "innovation-partnership-content", W, H, s2, "Partnership presentation — content slide", png_w=1600)


def programs():
    program_sheet("rmnch-program", "RMNCH Programme", "प्रजनन, मातृ, नवजात तथा बाल स्वास्थ्य", "PROGRAMME IDENTITY", NAVY, c("navy.50"),
                  "graphics/illustrations/mother-child.svg", ["Care for every stage —", "from first period to first steps."],
                  ["Reproductive health and cycle tracking", "Antenatal and postnatal reminders", "Newborn and child growth",
                   "Counselling in Nepali, 24 hours"], ["cycle", "appointment", "growth", "counselling"])
    program_sheet("maternal-health-campaign", "Safe Motherhood Campaign", "सुरक्षित मातृत्व अभियान", "CAMPAIGN", ROSE, c("rose.50"),
                  "graphics/illustrations/health-worker-visit.svg", ["Four visits.", "One safe birth."],
                  ["Attend at least 4 antenatal check-ups", "Know the danger signs", "Plan your birth at a facility",
                   "Call free counselling any time"], ["checkup", "danger-sign", "health-post", "hotline"])
    program_sheet("community-health-communication", "Community Health Communication", "सामुदायिक स्वास्थ्य सञ्चार", "COMMUNITY",
                  c("marigold.700"), c("marigold.50"), "graphics/illustrations/community.svg",
                  ["Mothers' groups and health", "workers, one voice."],
                  ["Monthly mothers' group sessions", "Video lessons in local languages", "SMS reminders to every family",
                   "Referral to the nearest facility"], ["community", "video-learning", "sms", "location"])
    program_sheet("climate-resilient-care", "Climate-Resilient Pregnancy Care", "जलवायु-अनुकूल गर्भावस्था हेरचाह", "CLIMATE & HEALTH",
                  TEAL, c("teal.50"), "graphics/illustrations/climate-care.svg", ["Stay cool, drink safe water,", "rest in the shade."],
                  ["Heatwave alerts on your phone", "Safe drinking water during floods", "Know when heat becomes dangerous",
                   "Plan transport before the monsoon"], ["heatwave", "safe-water", "danger-sign", "flood"])
    partnership_deck()


def main():
    for fn in (website, mobile_app, dashboard, login_screen, report_cover_digital, email_signature, facebook_cover,
               linkedin_banner, post_impact, post_announcement, post_campaign, letterhead, business_card, document_template,
               report_cover_print, presentation_cover, certificate, event_banner, programs):
        fn()
    print("templates built")


if __name__ == "__main__":
    main()
