#!/usr/bin/env python3
"""Static cards of the profile README (hero, buttons, projects, stack, highlights,
experience, certification), each in a light and a dark version.

Run:  python .github/readme/cards.py
"""
import base64, os

from design import (SS_DEFS, delay, shooting_star, HERE, THEMES, T, begin, chip, chips, esc, eyebrow, frame, gradient, icon_svg,
                    label, measure, planet, readable, stars, svg_doc, wrap, write, TWINKLE_CSS)
from icons import ICONS

W = 1200

# Simple line icons (24x24, stroke) for the buttons and for tools without a logo.
GLYPHS = {
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4.5 20c1.2-3.6 4-5.5 7.5-5.5s6.3 1.9 7.5 5.5"/>',
    "camera": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".9"/>',
    "db": '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v13c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8v-13M4.5 12c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8"/>',
    "cloud": '<path d="M7 18h10.5a4 4 0 0 0 .6-8 6 6 0 0 0-11.5 1.6A3.3 3.3 0 0 0 7 18z"/>',
    "api": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 5l-3 14"/>',
    "desktop": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
}


def glyph(name, x, y, size, color, sw=1.7):
    s = size / 24
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw/s*s:.2f}" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[name]}</g>')


def arrow(cx, cy, color, r=6):
    return (f'<path d="M{cx-r*0.7:.1f} {cy+r*0.7:.1f} L{cx+r*0.7:.1f} {cy-r*0.7:.1f} M{cx-r*0.2:.1f} {cy-r*0.7:.1f} '
            f'H{cx+r*0.7:.1f} V{cy+r*0.2:.1f}" fill="none" stroke="{color}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def logo(name, x, y, size, c, theme):
    if name in ICONS:
        hexcol, d = ICONS[name]
        return icon_svg(d, x, y, size, readable(hexcol, c, theme))
    return glyph({"SQL Server": "db", "AWS": "cloud", "REST": "api"}.get(name, "api"), x, y, size, c["muted"])


# ------------------------------------------------------------------ HERO
def hero(theme):
    c = THEMES[theme]; begin()
    H = 460
    defs = gradient("g", c)
    b = [frame(W, H, c, rx=24)]
    # left column
    x = 60
    b.append(T(x, 86, "DO", 24, c["text"], 500, ls=-0.5))
    b.append(f'<rect x="{x+46}" y="66" width="1" height="26" fill="{c["line"]}"/>')
    b.append(T(x + 62, 85, "David Oviedo", 17, c["text"], 500))
    b.append(f'<g class="fu"{delay(.1)}>' + T(x, 178, "I help founders", 58, c["text"], 300, ls=-1.9) + '</g>')
    b.append(f'<g class="fu"{delay(.3)}>' + T(x, 244, "turn ideas into", 58, c["text"], 300, ls=-1.9) + '</g>')
    b.append(f'<g class="fu"{delay(.55)}>' + T(x - 2, 318, "digital experiences", 64, "url(#g)", 400, fam="serif", ls=-0.6) + '</g>')
    b.append(f'<g class="fu"{delay(.8)}>' + T(x, 368, "Mobile & Multiplatform Developer · Flutter, React Native & Next.js", 17.5, c["muted"]) + '</g>')
    b.append(f'<g class="fu"{delay(1)}><circle cx="{x+4}" cy="402" r="4" fill="{c["amber"]}"/>'
             f'<circle cx="{x+4}" cy="402" r="4" fill="{c["amber"]}" class="ping"/>'
             + label(x + 20, 406.5, "Open to work · first role · Ontinyent, Spain", c, 12.5, c["muted"]) + '</g>')

    # right panel: the portfolio's night sky with the planet horizon (dark in both themes)
    px, py, pw, ph = 700, 36, 464, 388
    defs += f'<clipPath id="pc"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18"/></clipPath>'
    pd, pb = planet("hp", px + pw / 2, py + ph - 92, pw, R=900)
    defs += pd
    panel = [f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#050505"/>',
             stars(pw, ph - 90, 70, 7, px, py)]
    # mini nav like the site
    items = ["Home", "About", "Highlights", "Work"]
    fs, gap = 12, 18
    ws = [measure(t, fs) for t in items]
    nw = sum(ws) + gap * (len(items) - 1) + 32
    nx = px + (pw - nw) / 2
    panel.append(f'<rect x="{nx:.1f}" y="{py+22}" width="{nw:.1f}" height="32" rx="16" fill="#0d0d0d" stroke="#ffffff" stroke-opacity=".09"/>')
    cx_ = nx + 16
    for i, (t, w_) in enumerate(zip(items, ws)):
        if i == 0:
            panel.append(f'<rect x="{cx_-9:.1f}" y="{py+27}" width="{w_+18:.1f}" height="22" rx="11" fill="#1c1c1c"/>')
        panel.append(T(cx_, py + 42.5, t, fs, "#ffffff" if i == 0 else "#8a8a8a"))
        cx_ += w_ + gap
    hw = measure("Hello, I'm David", 30, 300, ls=-0.8)
    panel.append(f'<g class="fi"{delay(.4)}>' + T(px + pw / 2 - 6, py + 150, "Hello, I'm David", 30, "#ffffff", 300, anchor="middle", ls=-0.8) +
                 f'<rect x="{px + pw/2 + hw/2 - 2:.1f}" y="{py+126}" width="2.5" height="30" fill="#BFF0FB" class="ca"/></g>')
    # rotating roles, like the site's rotating words
    roles = ["Mobile apps", "Web platforms", "Desktop software"]
    css_roles = ""
    for i, r in enumerate(roles):
        panel.append(f'<g class="ro{i}">' + label(px + pw / 2, py + 186, r, {"dim": "#8a8a8a"}, 11.5, anchor="middle") + '</g>')
    panel.append(shooting_star(px + pw - 40, py + 70, 1.5))
    panel.append(shooting_star(px + pw - 150, py + 40, 6, 60))
    panel.append(f'<g class="br">{pb}</g>')
    b.append(f'<g clip-path="url(#pc)">{"".join(panel)}</g>')
    b.append(f'<rect x="{px+.5}" y="{py+.5}" width="{pw-1}" height="{ph-1}" rx="18" fill="none" stroke="#ffffff" stroke-opacity=".08"/>')
    roles_css = "".join(f".ro{i}{{opacity:0;animation:ro 9s ease-in-out infinite {i*3}s}}" for i in range(3)) + \
        "@keyframes ro{0%{opacity:0;transform:translateY(6px)}4%,29%{opacity:1;transform:none}33%,100%{opacity:0;transform:translateY(-6px)}}"
    return svg_doc(W, H, "".join(b), "David Oviedo. I help founders turn ideas into digital experiences. "
                   "Mobile & Multiplatform Developer with Flutter, React Native and Next.js. Open to work.",
                   defs + SS_DEFS, TWINKLE_CSS + roles_css)


# ------------------------------------------------------------------ BUTTONS
def button(theme, text, glyph_name, primary=False):
    c = THEMES[theme]; begin()
    fs, H = 16, 60
    tw = measure(text, fs, 500)
    Wb = int(22 + 22 + 10 + tw + 18 + 34 + 12)
    defs = gradient("g", c)
    b = [f'<rect x=".75" y=".75" width="{Wb-1.5}" height="{H-1.5}" rx="{H/2-1}" fill="{c["surface"]}" '
         f'stroke="{"url(#g)" if primary else c["line"]}" stroke-width="{1.5 if primary else 1}"/>']
    b.append(glyph(glyph_name, 20, H / 2 - 11, 22, c["text"]))
    b.append(T(54, H / 2 + fs * 0.36, text, fs, c["text"], 500))
    cx = Wb - 12 - 17
    b.append(f'<circle cx="{cx}" cy="{H/2}" r="17" fill="{"url(#g)" if primary else c["raised"]}" '
             f'stroke="{c["line"] if not primary else "none"}"/>')
    b.append(f'<g class="nu">{arrow(cx, H / 2, "#0a0a0a" if primary else c["text"], 5.5)}</g>')
    return svg_doc(Wb, H, "".join(b), text, defs)


# ------------------------------------------------------------------ PROJECT CARDS
def project(theme, num, kind, badge, title, desc, tags, link_text, accent="cyan"):
    c = THEMES[theme]; begin()
    Wc, H = 600, 300
    acc = c[accent]
    defs = gradient("g", c) + (
        f'<radialGradient id="glow" cx="{Wc}" cy="0" r="{Wc*0.95}" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{acc}" stop-opacity="{.15 if theme == "dark" else .10}"/>'
        f'<stop offset="1" stop-color="{acc}" stop-opacity="0"/></radialGradient>'
        f'<clipPath id="cc"><rect width="{Wc}" height="{H}" rx="20"/></clipPath>')
    b = [frame(Wc, H, c), f'<g clip-path="url(#cc)"><rect width="{Wc}" height="{H}" fill="url(#glow)" class="br"/>']
    if theme == "dark":
        b.append(stars(Wc, 70, 10, sum(map(ord, title))))
    b.append("</g>")
    b.append(label(32, 50, f"{num} — {kind}", c, 12))
    bw = measure(badge.upper(), 11, fam="mono", ls=1.6) + 26
    b.append(f'<rect x="{Wc-32-bw:.1f}" y="32" width="{bw:.1f}" height="26" rx="13" fill="{c["raised"]}" stroke="{c["line"]}"/>')
    b.append(f'<circle cx="{Wc-32-bw+12:.1f}" cy="45" r="3" fill="{acc}"/><circle cx="{Wc-32-bw+12:.1f}" cy="45" r="3" fill="{acc}" class="ping"/>')
    b.append(T(Wc - 32 - bw + 20, 49, badge.upper(), 11, c["muted"], fam="mono", ls=1.6))
    b.append(f'<g class="fu"{delay(.1)}>' + T(31, 112, title, 38, c["text"], 400, fam="serif") + '</g>')
    b.append(f'<rect x="32" y="128" width="84" height="2" rx="1" fill="url(#g)" class="gx"{delay(.5)}/>')
    y = 164
    txt = []
    for line in wrap(desc, 16.5, Wc - 64)[:2]:
        txt.append(T(32, y, line, 16.5, c["muted"])); y += 25
    b.append(f'<g class="fu"{delay(.3)}>' + "".join(txt) + '</g>')
    s, _ = chips(tags, 32, 212, c, Wc - 64, h=28, size=11.5, pad=12)
    b.append(f'<g class="fi"{delay(.6)}>{s}</g>')
    b.append(T(32, 274, link_text, 14.5, c["cyan"], 500))
    lw = measure(link_text, 14.5, 500)
    b.append(f'<g class="nu">{arrow(32 + lw + 12, 269, c["cyan"], 4.5)}</g>')
    return svg_doc(Wc, H, "".join(b), f"{title}: {desc}", defs)


PROJECTS = [
    ("designo-studio", "01", "Web App", "Internship", "Designo Studio",
     "Full brand presence for a design studio: web platform, e-commerce and custom UI built to attract new clients.",
     ["Next.js", "React", "TypeScript", "Sanity CMS", "Docker"], "Visit designostudio.com", "amber"),
    ("applemusic-presence", "02", "macOS App", "Own project", "applemusic-presence",
     "Discord Rich Presence for Apple Music on macOS, with verified album covers. Ships as a Homebrew service.",
     ["Go", "macOS", "Homebrew", "Discord RPC"], "View repository", "cyan"),
    ("cuidemjunts", "03", "Full-Stack", "Class project", "CuidemJunts",
     "Phone follow-up platform for elderly people at risk of loneliness: calls, work groups and emergency contacts.",
     ["Flutter", "NestJS", "PostgreSQL", "Docker"], "View repository", "cyan"),
    ("viniloteca", "04", "Mobile App", "Class project", "Viniloteca",
     "Mobile app to search vinyl records and browse your collection, powered by the Discogs API.",
     ["React Native", "Expo", "Supabase", "Zustand"], "View repository", "amber"),
    ("nexusarena", "05", "ERP Module", "Class project", "Nexus Arena",
     "Odoo 18 module for eSports tournaments: brackets, registrations, standings and automatic invoicing.",
     ["Odoo 18", "Python", "PostgreSQL", "Docker"], "View repository", "amber"),
    ("discoteca", "06", "Desktop App", "Class project", "Discoteca",
     "WPF desktop app for nightclub management with a layered architecture, reports, tests and an installer.",
     ["C#", ".NET", "WPF", "MySQL"], "View repository", "cyan"),
]


# ------------------------------------------------------------------ STACK
STACK = [
    ("Mobile & UI", [("Flutter", "Flutter + Dart"), ("React", "React Native + Expo"), ("Next.js", "Next.js + React"),
                     ("TypeScript", "TypeScript"), ("Tailwind CSS", "Tailwind CSS")]),
    ("Backend", [("NestJS", "Node.js + NestJS"), (".NET", ".NET + C#"), ("Go", "Go"),
                 ("JSON", "REST APIs + JWT"), ("Supabase", "Supabase")]),
    ("Data", [("PostgreSQL", "PostgreSQL"), ("MySQL", "MySQL / MariaDB"), ("MongoDB", "MongoDB"),
              ("SQL Server", "SQL Server"), ("Odoo", "Odoo + Python")]),
    ("Tooling", [("Docker", "Docker"), ("GitHub", "Git + GitHub"), ("Linux", "Linux"),
                 ("AWS", "AWS Academy"), ("Homebrew", "Homebrew")]),
]
ALSO = ["Riverpod", "go_router", "Dio", "Zustand", "TypeORM", "Swagger", "WPF", "Sanity CMS",
        "HTML & CSS", "Figma", "Android Studio", "VS Code", "Notion", "Claude"]


def stack(theme):
    c = THEMES[theme]; begin()
    H = 560
    b = [frame(W, H, c)]
    b += eyebrow(48, 58, "Tools I ship production code with", c)
    colw = (W - 96) / 4
    for i, (head, items) in enumerate(STACK):
        x = 48 + i * colw
        b.append(T(x, 112, head, 20, c["text"], 500))
        b.append(f'<rect x="{x}" y="126" width="{colw-28:.1f}" height="1.5" fill="{c["line"]}"/>')
        b.append(f'<rect x="{x}" y="126" width="36" height="1.5" fill="{c["cyan"] if i % 2 == 0 else c["amber"]}" class="gx"{delay(.2 + i*.15)}/>')
        y = 160
        for j, (icon, name) in enumerate(items):
            b.append(f'<g class="fu"{delay(.15 + i * .12 + j * .08)}>'
                     f'<rect x="{x}" y="{y-21}" width="32" height="32" rx="9" fill="{c["raised"]}" stroke="{c["line"]}"/>'
                     + logo(icon, x + 7, y - 14, 18, c, theme) + T(x + 46, y + 0.5, name, 16, c["text"]) + '</g>')
            y += 50
    b.append(f'<rect x="48" y="420" width="{W-96}" height="1" fill="{c["line"]}"/>')
    b.append(label(48, 456, "Also worked with", c, 12))
    # one long row that scrolls forever, like the site's tech marquee
    row, x = [], 0.0
    for it in ALSO:
        cs, w = chip(x, 0, it, c, h=30, size=12, pad=13)
        row.append(cs); x += w + 8
    seq = x
    defs_m = (f'<clipPath id="mq"><rect x="48" y="470" width="{W-96}" height="40"/></clipPath>'
              f'<linearGradient id="fe" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
              f'<stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
              f'<mask id="fm"><rect x="48" y="470" width="{W-96}" height="40" fill="url(#fe)"/></mask>'
              f'<g id="row">{"".join(row)}</g>')
    b.append(f'<g clip-path="url(#mq)" mask="url(#fm)"><g transform="translate(48 474)"><g class="mq">'
             f'<use href="#row"/><use href="#row" x="{seq:.1f}"/><use href="#row" x="{2*seq:.1f}"/></g></g></g>')
    mq_css = f".mq{{animation:mq {seq/28:.1f}s linear infinite}}@keyframes mq{{to{{transform:translateX(-{seq:.1f}px)}}}}"
    alt = "Stack by layers. " + " ".join(f"{h}: " + ", ".join(n for _, n in it) + "." for h, it in STACK) + \
          " Also worked with " + ", ".join(ALSO) + "."
    return svg_doc(W, H, "".join(b), alt, gradient("g", c) + defs_m, mq_css)


# ------------------------------------------------------------------ HIGHLIGHTS (bento, like the site)
def highlights(theme):
    c = THEMES[theme]; begin()
    H = 380
    gap, pad = 20, 0
    tw = (W - 2 * gap) / 3
    defs = gradient("g", c)
    b = []
    tiles = [(i * (tw + gap), 0) for i in range(3)]
    for i, (x, y) in enumerate(tiles):
        defs += f'<clipPath id="t{i}"><rect x="{x}" y="0" width="{tw}" height="{H}" rx="20"/></clipPath>'
    # tile 1: collaboration — overlapping rings with the DO monogram
    x, _ = tiles[0]
    t1 = [f'<rect x="{x+.5}" y=".5" width="{tw-1}" height="{H-1}" rx="20" fill="{c["surface"]}" stroke="{c["line"]}"/>']
    cx, cy = x + tw / 2, 142
    for k, (dx, r) in enumerate([(-118, 52), (-62, 62), (62, 62), (118, 52)]):
        t1.append(f'<circle cx="{cx+dx}" cy="{cy}" r="{r}" fill="none" stroke="{c["text"]}" stroke-opacity=".12" class="dr{k}"/>')
    t1.append(f'<circle cx="{cx}" cy="{cy}" r="66" fill="{c["surface"]}" stroke="{c["text"]}" stroke-opacity=".18"/>')
    t1.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="{c["raised"]}" class="ping" style="animation-duration:3.2s" stroke="{c["cyan"]}" stroke-opacity=".5"/>')
    t1.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="{c["raised"]}" stroke="url(#gr)" stroke-width="2"/>')
    defs += (f'<linearGradient id="gr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["g1"]}"/>'
             f'<stop offset=".5" stop-color="{c["g2"]}"/><stop offset="1" stop-color="{c["g3"]}"/>'
             f'<animateTransform attributeName="gradientTransform" type="rotate" from="0 .5 .5" to="360 .5 .5" dur="6s" repeatCount="indefinite"/></linearGradient>')
    t1.append(T(cx, cy + 9, "DO", 26, c["text"], 500, anchor="middle", ls=-0.5))
    t1.append(label(x + 28, H - 78, "Collaboration", c, 12))
    t1.append(T(x + 28, H - 52, "Open communication, async updates,", 15.5, c["muted"]))
    t1.append(T(x + 28, H - 29, "zero surprises", 15.5, c["muted"]))
    b.append(f'<g clip-path="url(#t0)">{"".join(t1)}</g>')
    # tile 2: remote / global / async — night sky + planet (dark in both themes)
    x, _ = tiles[1]
    pd, pb = planet("hl", x + tw * 0.86, 120, tw * 1.1, R=260, glow=.6)
    defs += pd
    t2 = [f'<rect x="{x}" y="0" width="{tw}" height="{H}" fill="#050505"/>', stars(tw, H, 46, 21, x, 0)]
    t2.append(pb.replace('fill="#060a0d"', 'fill="#071017"'))
    # city lights on the planet
    import math as _m, random as _r
    rnd = _r.Random(4)
    pcx, pcy = x + tw * 0.86, 120 + 260
    defs += f'<clipPath id="pl"><circle cx="{pcx}" cy="{pcy}" r="258"/></clipPath>'
    lights = []
    for k in range(170):
        a = rnd.uniform(0, 2 * _m.pi); rr = 258 * _m.sqrt(rnd.uniform(0, 1))
        cls = f' class="tw{k % 4}"' if rnd.random() < .4 else ""
        lights.append(f'<circle cx="{pcx + rr*_m.cos(a):.1f}" cy="{pcy + rr*_m.sin(a):.1f}" r="{rnd.choice([.6,.8,1.1])}" '
                      f'fill="#BFF0FB" opacity="{rnd.uniform(.3,.9):.2f}"{cls}/>')
    # the planet slowly turns: its city lights rotate around the centre
    t2.append(f'<g clip-path="url(#pl)"><g>{"".join(lights)}<animateTransform attributeName="transform" type="rotate" '
              f'from="0 {pcx:.1f} {pcy}" to="-360 {pcx:.1f} {pcy}" dur="120s" repeatCount="indefinite"/></g></g>')
    # orbiting satellite
    t2.append(f'<g><circle cx="{pcx:.1f}" cy="{pcy-300}" r="2.2" fill="#F59E0B"/><circle cx="{pcx:.1f}" cy="{pcy-300}" r="6" fill="#F59E0B" fill-opacity=".25"/>'
              f'<animateTransform attributeName="transform" type="rotate" from="0 {pcx:.1f} {pcy}" to="360 {pcx:.1f} {pcy}" dur="22s" repeatCount="indefinite"/></g>')
    t2.append(shooting_star(x + tw - 30, 40, 3))
    t2.append(label(x + 28, 52, "Remote. Global. Async.", {"dim": "#8a8a8a"}, 12))
    t2.append(T(x + 28, 80, "Flexible with time zone communications", 15.5, "#bdbdbd"))
    b.append(f'<g clip-path="url(#t1)">{"".join(t2)}</g>')
    b.append(f'<rect x="{x+.5}" y=".5" width="{tw-1}" height="{H-1}" rx="20" fill="none" stroke="#ffffff" stroke-opacity=".09"/>')
    # tile 3: built to perform — platforms
    x, _ = tiles[2]
    t3 = [f'<rect x="{x+.5}" y=".5" width="{tw-1}" height="{H-1}" rx="20" fill="{c["surface"]}" stroke="{c["line"]}"/>']
    # phone outline
    fx, fy = x + tw / 2 - 52, 44
    ph_ = [f'<rect x="{fx}" y="{fy}" width="104" height="196" rx="20" fill="{c["raised"]}" stroke="{c["text"]}" stroke-opacity=".25" stroke-width="1.5"/>',
           f'<rect x="{fx+38}" y="{fy+9}" width="28" height="7" rx="3.5" fill="{c["text"]}" fill-opacity=".25"/>',
           f'<rect x="{fx+10}" y="{fy+30}" width="84" height="54" rx="9" fill="url(#g)" fill-opacity=".85"/>']
    for k in range(3):
        ph_.append(f'<rect x="{fx+10}" y="{fy+96+k*30}" width="{84 if k != 1 else 60}" height="20" rx="6" fill="{c["text"]}" fill-opacity=".12" class="sk"{delay(k*.35)}/>')
    t3.append(f'<g class="fl">{"".join(ph_)}</g>')
    t3.append(f'<ellipse cx="{x+tw/2}" cy="{fy+214}" rx="44" ry="5" fill="{c["text"]}" fill-opacity=".06" class="br"/>')
    t3.append(label(x + tw / 2, H - 100, "Built to perform.", c, 12, anchor="middle"))
    t3.append(T(x + tw / 2, H - 74, "Apps that impact your business.", 15.5, c["muted"], anchor="middle"))
    plats = [("Android", "Android"), ("Apple", "iOS"), ("globe", "Web"), ("desktop", "Desktop")]
    ws_ = [measure(p.upper(), 11, fam="mono", ls=1.2) + 22 + 16 for _, p in plats]
    sx = x + (tw - sum(ws_) - 6 * 3) / 2
    for (ic, p), w_ in zip(plats, ws_):
        t3.append(f'<rect x="{sx:.1f}" y="{H-52}" width="{w_:.1f}" height="26" rx="13" fill="{c["raised"]}" stroke="{c["line"]}"/>')
        if ic in ICONS:
            t3.append(icon_svg(ICONS[ic][1], sx + 10, H - 45, 12, c["muted"]))
        else:
            t3.append(glyph(ic, sx + 10, H - 45, 12, c["muted"], 1.6))
        t3.append(T(sx + 27, H - 34.8, p.upper(), 11, c["muted"], fam="mono", ls=1.2))
        sx += w_ + 6
    b.append(f'<g clip-path="url(#t2)">{"".join(t3)}</g>')
    return svg_doc(W, H, "".join(b), "Highlights. Collaboration: open communication, async updates, zero surprises. "
                   "Remote, global, async: flexible with time zone communications. Built to perform: apps for "
                   "Android, iOS, web and desktop.", defs + SS_DEFS,
                   TWINKLE_CSS + "".join(f".dr{k}{{animation:dr 7s ease-in-out infinite {k*.6}s}}" for k in range(4)) +
                   "@keyframes dr{0%,100%{transform:translateX(0)}50%{transform:translateX(" + "6px)}}")


# ------------------------------------------------------------------ EXPERIENCE (like the site's timeline)
def experience(theme):
    c = THEMES[theme]; begin()
    H = 250
    b = [frame(W, H, c)]
    b.append(label(40, 62, "Work experience", c, 12))
    b.append(T(40, 92, "A summary of my professional career.", 16, c["muted"]))
    lx = 400
    b.append(f'<rect x="{lx}" y="44" width="1.5" height="{H-88}" fill="{c["line"]}"/>')
    b.append(f'<rect x="{lx}" y="44" width="1.5" height="{H-88}" fill="url(#g)" class="gx" style="transform-origin:center top;animation-name:gy"/>')
    b.append(f'<circle cx="{lx+.75}" cy="62" r="5" fill="{c["cyan"]}"/><circle cx="{lx+.75}" cy="62" r="5" fill="{c["cyan"]}" class="ping"/>')
    x = lx + 40
    b.append(T(x, 66, "2026 · Completed  •  Full-Stack Development / DAM Internship", 13, c["dim"], fam="mono", ls=0.4))
    a = "Web & Mobile Developer at "
    b.append(f'<g class="fu"{delay(.2)}>' + T(x, 104, a, 24, c["text"], 500, ls=-0.4) +
             T(x + measure(a, 24, 500, ls=-0.4) + 2, 104, "Designo Studio", 27, "url(#g)", fam="serif") + '</g>')
    desc = ("Worked alongside other developers to build the company's new website and mobile app for clients and "
            "employees. Contributed to boosting the company's digital presence and optimizing internal management. "
            "Completed as part of my DAM degree internship.")
    y = 142
    dl = []
    for line in wrap(desc, 16, W - x - 48):
        dl.append(T(x, y, line, 16, c["muted"])); y += 25
    b.append(f'<g class="fu"{delay(.4)}>' + "".join(dl) + '</g>')
    return svg_doc(W, H, "".join(b), "Work experience. 2026: Web & Mobile Developer at Designo Studio "
                   "(Full-Stack Development / DAM internship). " + desc, gradient("g", c),
                   "@keyframes gy{from{transform:scaleY(0)}to{transform:scaleY(1)}}")


# ------------------------------------------------------------------ CERTIFICATION
def certification(theme):
    c = THEMES[theme]; begin()
    H = 176
    png = base64.b64encode(open(os.path.join(HERE, "aws-academy-cloud-foundations.png"), "rb").read()).decode()
    b = [frame(W, H, c)]
    b.append(f'<rect x="32" y="24" width="128" height="128" rx="16" fill="#ffffff" stroke="{c["line"]}"/>')
    b.append(f'<image x="40" y="32" width="112" height="112" href="data:image/png;base64,{png}"/>')
    defs_c = ('<clipPath id="bc"><rect x="32" y="24" width="128" height="128" rx="16"/></clipPath>'
              '<linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
              '<stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    b.append('<g clip-path="url(#bc)"><rect x="-40" y="0" width="40" height="190" fill="url(#sh)" transform="skewX(-20)" class="sh"/></g>')
    x = 192
    b += eyebrow(x, 62, "Certification", c, c["amber"])
    b.append(f'<circle cx="{x+4}" cy="57.5" r="4" fill="{c["amber"]}" class="ping"/>')
    b.append(T(x, 100, "AWS Academy Graduate: Cloud Foundations", 26, c["text"], 500, ls=-0.4))
    b.append(T(x, 130, "Amazon Web Services Training and Certification · Training badge", 16, c["muted"]))
    t = "Verify on Credly"
    bw = measure(t, 15, 500) + 60
    bx = W - 36 - bw
    b.append(f'<rect x="{bx:.1f}" y="{H/2-22}" width="{bw:.1f}" height="44" rx="22" fill="{c["raised"]}" stroke="url(#g)" stroke-width="1.3"/>')
    b.append(T(bx + 22, H / 2 + 5.5, t, 15, c["text"], 500))
    b.append(f'<g class="nu">{arrow(bx + bw - 22, H / 2, c["text"], 4.5)}</g>')
    return svg_doc(W, H, "".join(b), "AWS Academy Graduate: Cloud Foundations, by Amazon Web Services. Verify on Credly.",
                   gradient("g", c) + defs_c,
                   ".sh{animation:sh 5s ease-in-out infinite 1s}@keyframes sh{0%{transform:skewX(-20deg) translateX(0)}"
                   "40%,100%{transform:skewX(-20deg) translateX(260px)}}")


if __name__ == "__main__":
    for th in ("dark", "light"):
        write(f"hero-{th}.svg", hero(th))
        write(f"portfolio-{th}.svg", button(th, "dev-id.dev", "globe", primary=True))
        write(f"email-{th}.svg", button(th, "hello@dev-id.dev", "mail"))
        write(f"linkedin-{th}.svg", button(th, "LinkedIn", "user"))
        write(f"instagram-{th}.svg", button(th, "Instagram", "camera"))
        for slug, *args in PROJECTS:
            write(f"{slug}-{th}.svg", project(th, *args))
        write(f"stack-{th}.svg", stack(th))
        write(f"highlights-{th}.svg", highlights(th))
        write(f"experience-{th}.svg", experience(th))
        write(f"certification-{th}.svg", certification(th))
