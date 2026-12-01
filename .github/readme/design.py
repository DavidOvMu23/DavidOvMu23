"""Shared tokens and helpers for the README SVGs (light and dark).

Same identity as the portfolio (https://www.dev-id.dev): near-black night sky,
light Geist headlines with the key word in Playfair Display italic over a
cyan -> ice -> amber gradient, Geist Mono labels in uppercase, and a glowing
planet horizon. Fonts are embedded (subset) so GitHub renders them exactly.
"""
import base64, io, logging, math, os, random
logging.getLogger("fontTools").setLevel(logging.ERROR)
from fontTools.ttLib import TTFont
from fontTools import subset as ftsubset

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ASSETS = os.path.join(ROOT, "assets")

FONT_FILES = {
    ("sans", 300): "geist-300.woff2",
    ("sans", 400): "geist-400.woff2",
    ("sans", 500): "geist-500.woff2",
    ("mono", 400): "geist-mono-400.woff2",
    ("serif", 400): "playfair-400-italic.woff2",
}
FONT_FILES = {k: os.path.join(HERE, "fonts", v) for k, v in FONT_FILES.items()}
_fonts = {k: TTFont(p) for k, p in FONT_FILES.items()}
FAMILY_CSS = {"sans": "DG", "mono": "DGM", "serif": "DPF"}

THEMES = {
    "dark": dict(bg="#050505", surface="#0a0a0a", raised="#131313", line="#1f1f1f", soft="#171717",
                 text="#F5F5F5", muted="#9A9A9A", dim="#6B6B6B",
                 g1="#6FD3E9", g2="#BFF0FB", g3="#F59E0B", cyan="#6FD3E9", amber="#F59E0B",
                 lang=["#6FD3E9", "#F59E0B", "#F5F5F5", "#4A4A4A"],
                 heat=["#151515", "#123a44", "#1f7a90", "#6FD3E9", "#F59E0B"]),
    "light": dict(bg="#FAFAFA", surface="#FFFFFF", raised="#F5F5F5", line="#E5E5E5", soft="#EFEFEF",
                  text="#0A0A0A", muted="#5C5C5C", dim="#8A8A8A",
                  g1="#0E8AA6", g2="#3FA9BF", g3="#C77A06", cyan="#0E8AA6", amber="#C77A06",
                  lang=["#0E8AA6", "#D98706", "#0A0A0A", "#BDBDBD"],
                  heat=["#EDEDED", "#C4E9F2", "#7CCFE1", "#1597B5", "#D98706"]),
}

_used = {k: set() for k in FONT_FILES}


def measure(s, size, weight=400, ls=0.0, fam="sans"):
    f = _fonts[(fam, weight)]
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    w = sum(hmtx[cmap[ord(ch)]][0] if ord(ch) in cmap else upm * 0.5 for ch in s)
    return w * size / upm + ls * max(len(s) - 1, 0)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def T(x, y, s, size, fill, weight=400, fam="sans", ls=0, anchor="start", extra=""):
    _used[(fam, weight)].update(s)
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    l = f' letter-spacing="{ls}"' if ls else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" class="{fam}" '
            f'fill="{fill}"{l}{a}{extra}>{esc(s)}</text>')


def wrap(s, size, width, weight=400, fam="sans"):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if measure(t, size, weight, fam=fam) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur]


def gradient(id_, c, flow=True, dur=7):
    """Signature gradient of the portfolio (cyan -> ice -> amber). With flow=True
    the colours slide back and forth, like the animated text on the site."""
    anim = (f'<animateTransform attributeName="gradientTransform" type="translate" '
            f'values="0 0;-0.5 0;0 0" dur="{dur}s" repeatCount="indefinite" '
            f'calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/>') if flow else ""
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="2" y2="0" spreadMethod="reflect">'
            f'<stop offset="0" stop-color="{c["g1"]}"/><stop offset=".25" stop-color="{c["g2"]}"/>'
            f'<stop offset=".5" stop-color="{c["g3"]}"/><stop offset=".75" stop-color="{c["g2"]}"/>'
            f'<stop offset="1" stop-color="{c["g1"]}"/>{anim}</linearGradient>')


ANIM_CSS = (
    # entrance: fade + rise
    ".fu{animation:fu 1s cubic-bezier(.2,.7,.2,1) both}"
    "@keyframes fu{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}"
    ".fi{animation:fi 1.2s ease-out both}@keyframes fi{from{opacity:0}to{opacity:1}}"
    # grow from the left (bars, underlines)
    ".gx{transform-box:fill-box;transform-origin:left center;animation:gx 1.4s cubic-bezier(.2,.7,.2,1) both}"
    "@keyframes gx{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
    # pop in (cells, chips)
    ".pop{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.2,.9,.3,1.3) both}"
    "@keyframes pop{from{opacity:0;transform:scale(.3)}to{opacity:1;transform:none}}"
    # status ping
    ".ping{transform-box:fill-box;transform-origin:center;animation:ping 2.4s cubic-bezier(0,0,.2,1) infinite}"
    "@keyframes ping{0%{transform:scale(.6);opacity:.7}80%,100%{transform:scale(2.2);opacity:0}}"
    # slow breathing glow
    ".br{animation:br 5s ease-in-out infinite}@keyframes br{0%,100%{opacity:.55}50%{opacity:1}}"
    # floating
    ".fl{animation:fl 6s ease-in-out infinite}@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}"
    # arrow nudge
    ".nu{animation:nu 3s ease-in-out infinite}@keyframes nu{0%,70%,100%{transform:none}80%{transform:translate(2px,-2px)}}"
    # skeleton shimmer
    ".sk{animation:sk 2.2s ease-in-out infinite}@keyframes sk{0%,100%{opacity:.5}50%{opacity:1}}"
    # blinking caret
    ".ca{animation:ca 1s steps(1) infinite}@keyframes ca{50%{opacity:0}}"
    # shooting star
    ".ss{animation:ss 9s linear infinite}@keyframes ss{0%{transform:translate(0,0);opacity:0}"
    "2%{opacity:1}9%{transform:translate(-260px,130px);opacity:0}100%{transform:translate(-260px,130px);opacity:0}}"
)


def delay(s):
    return f' style="animation-delay:{s:.2f}s"'


def shooting_star(x, y, d=0.0, length=80):
    return (f'<g class="ss" style="animation-delay:{d}s"><line x1="{x}" y1="{y}" x2="{x+length}" y2="{y-length/2}" '
            f'stroke="url(#ssg)" stroke-width="1.4" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="1.6" fill="#fff"/></g>')


SS_DEFS = ('<linearGradient id="ssg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/>'
           '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')


def label(x, y, s, c, size=13, fill=None, anchor="start"):
    """Uppercase mono label, like the portfolio's section eyebrows."""
    return T(x, y, s.upper(), size, fill or c["dim"], fam="mono", ls=2.2, anchor=anchor)


def eyebrow(x, y, s, c, dot=None):
    return [f'<circle cx="{x+4}" cy="{y-4.5}" r="4" fill="{dot or c["cyan"]}"/>', label(x + 18, y, s, c)]


def chip(x, y, s, c, size=12.5, h=30, pad=13, icon=None, icon_color=None):
    """Mono uppercase pill, like the portfolio's tags. Returns (svg, width)."""
    iw = 18 if icon else 0
    w = measure(s.upper(), size, fam="mono", ls=1.2) + pad * 2 + iw
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{c["raised"]}" stroke="{c["line"]}"/>']
    if icon:
        out.append(icon_svg(icon, x + pad, y + h / 2 - 7, 14, icon_color or c["text"]))
    out.append(T(x + pad + iw, y + h / 2 + size * 0.36, s.upper(), size, c["muted"], fam="mono", ls=1.2))
    return "".join(out), w


def chips(items, x, y, c, maxw, gap=8, h=30, **kw):
    out, cx, cy = [], x, y
    for it in items:
        w = measure(it.upper(), kw.get("size", 12.5), fam="mono", ls=1.2) + 2 * kw.get("pad", 13)
        if cx + w > x + maxw and cx > x:
            cx, cy = x, cy + h + gap
        s, w = chip(cx, cy, it, c, h=h, **kw)
        out.append(s); cx += w + gap
    return "".join(out), cy + h


def icon_svg(path_d, x, y, size, fill):
    s = size / 24
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({s:.4f})" d="{path_d}" fill="{fill}"/>'


def readable(hexcol, c, theme):
    """Brand colour, or the text colour when the brand colour would vanish on this theme."""
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if theme == "dark" and lum < 0.36: return c["text"]
    if theme == "light" and lum > 0.75: return c["text"]
    return hexcol


def stars(w, h, n, seed, x0=0, y0=0, twinkle=True, tint=True):
    rnd = random.Random(seed)
    cols = ["#ffffff"] * 8 + (["#6FD3E9", "#BFF0FB", "#F59E0B"] if tint else [])
    out = []
    for i in range(n):
        x, y = x0 + rnd.uniform(0, w), y0 + rnd.uniform(0, h)
        r = rnd.choice([0.5, 0.6, 0.7, 0.8, 1.0, 1.2, 1.5])
        cls = f' class="tw{i % 4}"' if twinkle and rnd.random() < 0.35 else ""
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{rnd.choice(cols)}" '
                   f'opacity="{rnd.uniform(.25, .9):.2f}"{cls}/>')
    return "".join(out)


TWINKLE_CSS = (".tw0{animation:tw 3.2s ease-in-out infinite}.tw1{animation:tw 4.1s ease-in-out infinite .8s}"
               ".tw2{animation:tw 2.7s ease-in-out infinite 1.6s}.tw3{animation:tw 5s ease-in-out infinite 2.4s}"
               "@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}"
               "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")


def planet(id_, cx, top, w, R=1400, glow=0.55):
    """The portfolio's glowing planet horizon. Returns (defs, body)."""
    cy = top + R
    defs = (f'<radialGradient id="{id_}a" cx="{cx}" cy="{top}" r="{w*0.6}" gradientUnits="userSpaceOnUse" '
            f'gradientTransform="translate({cx} {top}) scale(1 .4) translate({-cx} {-top})">'
            f'<stop offset="0" stop-color="#2a8fb0" stop-opacity="{glow}"/>'
            f'<stop offset=".45" stop-color="#14506a" stop-opacity=".16"/>'
            f'<stop offset="1" stop-color="#050505" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{id_}r" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6FD3E9" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="#BFF0FB"/><stop offset="1" stop-color="#6FD3E9" stop-opacity="0"/></linearGradient>'
            f'<filter id="{id_}b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="12"/></filter>')
    body = (f'<rect x="{cx-w}" y="{top-400}" width="{2*w}" height="800" fill="url(#{id_}a)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#6FD3E9" stroke-opacity=".5" stroke-width="20" filter="url(#{id_}b)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#060a0d"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="url(#{id_}r)" stroke-width="1.6"/>')
    return defs, body


def _font_css():
    out = []
    for (fam, w), used in _used.items():
        if not used:
            continue
        opts = ftsubset.Options(); opts.flavor = "woff2"; opts.layout_features = ["kern", "liga", "calt"]
        f = TTFont(FONT_FILES[(fam, w)])
        s = ftsubset.Subsetter(opts); s.populate(text="".join(sorted(used)) + " "); s.subset(f)
        buf = io.BytesIO(); f.flavor = "woff2"; f.save(buf)
        data = base64.b64encode(buf.getvalue()).decode()
        style = "italic" if fam == "serif" else "normal"
        out.append(f"@font-face{{font-family:{FAMILY_CSS[fam]};font-weight:{w};font-style:{style};"
                   f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")
    return "".join(out)


def begin():
    """Start a new SVG: each file only embeds the glyphs it uses."""
    for s in _used.values():
        s.clear()


def svg_doc(w, h, body, title, defs="", extra_css=""):
    css = _font_css()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(title)}">\n<title>{esc(title)}</title>\n'
            f'<style>{css}text{{font-kerning:normal}}'
            f'.sans{{font-family:DG,"Segoe UI",system-ui,-apple-system,sans-serif}}'
            f'.mono{{font-family:DGM,ui-monospace,Menlo,monospace}}'
            f'.serif{{font-family:DPF,Georgia,serif;font-style:italic}}{ANIM_CSS}{extra_css}'
            f'@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>\n'
            f'<defs>{defs}</defs>\n{body}\n</svg>\n')


def write(name, svg):
    os.makedirs(ASSETS, exist_ok=True)
    with open(os.path.join(ASSETS, name), "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(f"{name:34s} {len(svg)//1024:4d} KB")


def frame(w, h, c, rx=20):
    return (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="{c["surface"]}" '
            f'stroke="{c["line"]}"/>')
