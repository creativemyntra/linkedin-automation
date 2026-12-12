"""Render a picture-led "Signed off" LinkedIn card (1080x1350) with custom icons.

Usage: python3 -I render_visual.py <spec.json> <out.png> [fonts_dir]

Concepts:
  gates  : the AI draft travels down a line through review gates, one icon per gate,
           the last gate (sign-off) in the signal colour, ending at "client ready".
  markup : the AI draft as a page on the left, a reviewer's callouts on the right,
           each callout an icon + short label tied to the part of the page it checks,
           a signal-coloured sign-off stamp on the page.
Spec keys: header_left, header_right, kicker, headline (*italic phrase*),
  start_label, end_label, steps: [{"icon": name, "label": str, "note": str}],
  footer_left, footer_right.
Icon names: source, question, gaps, shield, sign, draft, send.
Everything is drawn at 2x and scaled down for clean edges.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H, M = 1080, 1350, 96
PAPER, INK, GRAPHITE, HAIR, SIGNAL, SHEET = "#F3EFE6", "#15171A", "#5B5F66", "#CFC8B8", "#D9452B", "#FBF9F4"
TINT = "#E9E3D6"

spec = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
fonts = sys.argv[3] if len(sys.argv) > 3 else os.path.join(here, "..", "..", "..", "brand", "fonts")

GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONT_URLS = {
    "InstrumentSerif-Regular.ttf": GF + "instrumentserif/InstrumentSerif-Regular.ttf",
    "InstrumentSerif-Italic.ttf": GF + "instrumentserif/InstrumentSerif-Italic.ttf",
    "IBMPlexMono-Medium.ttf": GF + "ibmplexmono/IBMPlexMono-Medium.ttf",
}
CACHE = os.path.expanduser("~/.cache/signed-off-fonts")


def font_path(name):
    for p in (os.path.join(fonts, name), os.path.join("/usr/share/fonts/opentype/inter", name),
              os.path.join(CACHE, name)):
        if os.path.isfile(p):
            return p
    if name in FONT_URLS:
        import urllib.request
        os.makedirs(CACHE, exist_ok=True)
        p = os.path.join(CACHE, name)
        urllib.request.urlretrieve(FONT_URLS[name], p)
        return p
    if name == "Inter-SemiBold.otf":
        return font_path("Inter-Medium.otf")
    raise SystemExit(f"Font {name} not found; install Inter or pass a fonts_dir")


_fc = {}
def f(name, size):
    k = (name, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(font_path(name), int(size * S))
    return _fc[k]


SERIF, SERIF_I, MONO = "InstrumentSerif-Regular.ttf", "InstrumentSerif-Italic.ttf", "IBMPlexMono-Medium.ttf"
SANS, SANS_M, SANS_B = "Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf"

img = Image.new("RGB", (W * S, H * S), PAPER)
d = ImageDraw.Draw(img)


def P(*v):
    return [int(round(x * S)) for x in v]


def line(pts, fill=INK, w=3):
    d.line([tuple(P(*p)) for p in pts], fill=fill, width=int(w * S), joint="curve")


def circle(cx, cy, r, outline=INK, fill=None, w=3):
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), outline=outline, fill=fill, width=int(w * S))


def rrect(x0, y0, x1, y1, r, outline=INK, fill=None, w=3):
    d.rounded_rectangle(P(x0, y0, x1, y1), radius=int(r * S), outline=outline, fill=fill, width=int(w * S))


def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text(tuple(P(x, y)), s, font=fnt, fill=fill, anchor=anchor)


def tlen(s, fnt):
    return d.textlength(s, font=fnt) / S


def tracked(x, y, s, fnt, fill, track=2.0, right=False):
    wdt = sum(tlen(c, fnt) + track for c in s) - track
    if right:
        x -= wdt
    for c in s:
        text(x, y, c, fnt, fill)
        x += tlen(c, fnt) + track


def runs(s):
    out, ital = [], False
    for tok in s.split(" "):
        start = tok.startswith("*")
        end = tok.rstrip(".,").endswith("*")
        if start:
            ital = True
        out.append((tok.replace("*", ""), ital))
        if end:
            ital = False
    return out


def serif_block(x, y, s, size, width, leading=1.0, fill=INK):
    space = tlen(" ", f(SERIF, size))
    lines, cur, cw = [], [], 0
    for w_, it in runs(s.replace("\n", " \n ")):
        if w_ == "\n":
            if cur:
                lines.append(cur)
            cur, cw = [], 0
            continue
        ww = tlen(w_, f(SERIF_I if it else SERIF, size))
        add = ww + (space if cur else 0)
        if cur and cw + add > width:
            lines.append(cur); cur, cw, add = [], 0, ww
        cur.append((w_, it)); cw += add
    if cur:
        lines.append(cur)
    for ln in lines:
        cx = x
        for w_, it in ln:
            fnt = f(SERIF_I if it else SERIF, size)
            text(cx, y, w_, fnt, fill)
            cx += tlen(w_, fnt) + space
        y += size * leading
    return y


# ---------- icon library: one stroke weight, built from simple geometry ----------
def icon(name, cx, cy, s, col=INK, bg=PAPER, w=None):
    w = w or max(2.5, s / 14)
    h = s / 2
    if name == "source":  # page with a magnifier over it
        rrect(cx - h * .78, cy - h * .9, cx + h * .38, cy + h * .7, h * .08, col, bg, w)
        for i, k in enumerate((.55, .30, .05)):
            line([(cx - h * .52, cy - h * k), (cx + h * (.12 if i < 2 else -.15), cy - h * k)], col, w * .8)
        circle(cx + h * .32, cy + h * .30, h * .36, col, bg, w)
        line([(cx + h * .58, cy + h * .56), (cx + h * .88, cy + h * .86)], col, w * 1.4)
    elif name == "question":  # speech bubble with a question mark
        rrect(cx - h * .85, cy - h * .75, cx + h * .85, cy + h * .45, h * .28, col, bg, w)
        d.polygon([tuple(P(cx - h * .45, cy + h * .40)), tuple(P(cx - h * .52, cy + h * .9)),
                   tuple(P(cx - h * .05, cy + h * .40))], fill=bg)
        line([(cx - h * .45, cy + h * .43), (cx - h * .52, cy + h * .9), (cx - h * .05, cy + h * .45)], col, w)
        text(cx, cy - h * .12, "?", f(SANS_B, s * .62), col, "mm")
    elif name == "gaps":  # list with one missing (dashed) row
        for i, yy in enumerate((-.6, 0, .6)):
            y0 = cy + h * yy
            if i == 1:
                for k in range(5):
                    x0 = cx - h * .85 + k * h * .36
                    line([(x0, y0), (x0 + h * .2, y0)], col, w)
            else:
                rrect(cx - h * .85, y0 - h * .16, cx - h * .53, y0 + h * .16, h * .04, col, bg, w * .8)
                line([(cx - h * .35, y0), (cx + h * .85, y0)], col, w)
    elif name == "shield":  # shield with an exclamation mark
        pts = [(cx, cy - h * .9), (cx + h * .75, cy - h * .6), (cx + h * .68, cy + h * .2),
               (cx, cy + h * .92), (cx - h * .68, cy + h * .2), (cx - h * .75, cy - h * .6)]
        d.polygon([tuple(P(*p)) for p in pts], fill=bg)
        line(pts + [pts[0]], col, w)
        line([(cx, cy - h * .45), (cx, cy + h * .15)], col, w * 1.3)
        circle(cx, cy + h * .42, h * .06, col, col, 1)
    elif name == "sign":  # tick over a signature line
        line([(cx - h * .55, cy - h * .05), (cx - h * .15, cy + h * .35), (cx + h * .62, cy - h * .5)], col, w * 1.4)
        line([(cx - h * .7, cy + h * .72), (cx + h * .7, cy + h * .72)], col, w * .8)
    elif name == "draft":  # page with folded corner and AI tag
        x0, y0, x1, y1 = cx - h * .7, cy - h * .9, cx + h * .7, cy + h * .9
        pts = [(x0, y0), (x1 - h * .4, y0), (x1, y0 + h * .4), (x1, y1), (x0, y1)]
        d.polygon([tuple(P(*p)) for p in pts], fill=bg)
        line(pts + [pts[0]], col, w)
        line([(x1 - h * .4, y0), (x1 - h * .4, y0 + h * .4), (x1, y0 + h * .4)], col, w * .8)
        text(cx, cy + h * .1, "AI", f(MONO, s * .34), col, "mm")
    elif name == "send":  # paper plane
        pts = [(cx - h * .85, cy), (cx + h * .85, cy - h * .7), (cx + h * .25, cy + h * .8)]
        d.polygon([tuple(P(*p)) for p in pts], fill=bg)
        line(pts + [pts[0]], col, w)
        line([(cx + h * .85, cy - h * .7), (cx - h * .1, cy + h * .2), (cx + h * .25, cy + h * .8)], col, w * .8)


def stamp(cx, cy, lines, r=80, angle=-10):
    lay = Image.new("RGBA", P(r * 2 + 20, r * 2 + 20), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    c = r + 10
    ld.ellipse(P(c - r, c - r, c + r, c + r), outline=SIGNAL, width=int(5 * S))
    ld.ellipse(P(c - r + 11, c - r + 11, c + r - 11, c + r - 11), outline=SIGNAL, width=int(2 * S))
    mf = f(MONO, r * .25)
    yy = c - len(lines) * r * .17
    for ln in lines:
        ld.text(tuple(P(c, yy)), ln, font=mf, fill=SIGNAL, anchor="mm")
        yy += r * .34
    lay = lay.rotate(angle, resample=Image.BICUBIC)
    img.paste(lay, tuple(P(cx - c, cy - c)), lay)


# ---------- frame ----------
mono_s = f(MONO, 19)
tracked(M, 66, spec.get("header_left", "DELIVERY NOTES"), mono_s, INK)
tracked(W - M, 66, spec.get("header_right", ""), mono_s, GRAPHITE, right=True)
line([(M, 100), (W - M, 100)], INK, 2)
y = 150
if spec.get("kicker"):
    tracked(M, y, spec["kicker"], f(MONO, 21), SIGNAL if spec.get("kicker_signal") else GRAPHITE, 2.5)
    y += 50
y = serif_block(M - 4, y, spec["headline"], spec.get("headline_size", 92), W - 2 * M, 0.98)
steps = spec["steps"]

if spec["concept"] == "gates":
    X = M + 64           # the line the draft travels down
    top = y + 40
    # start: the AI draft
    icon("draft", X, top + 40, 78)
    tracked(X + 80, top + 18, spec.get("start_label", "AI DRAFT"), f(MONO, 22), GRAPHITE, 2.5)
    text(X + 80, top + 48, spec.get("start_note", "Looks finished. Not yet trusted."), f(SANS, 26), GRAPHITE)
    g0, gap = top + 150, 112
    end_y = g0 + gap * len(steps) - 6
    line([(X, top + 88), (X, end_y - 40)], INK, 3)
    for i, st in enumerate(steps):
        gy = g0 + i * gap
        last = i == len(steps) - 1
        # gate arms across the line
        line([(X - 70, gy), (X - 48, gy)], INK, 3)
        line([(X + 48, gy), (X + 70, gy)], INK, 3)
        circle(X, gy, 44, SIGNAL if last else INK, SIGNAL if last else PAPER, 3)
        icon(st["icon"], X, gy, 50, PAPER if last else INK, SIGNAL if last else PAPER)
        text(X + 86, gy - 30, st["label"], f(SANS_B, 40), INK)
        text(X + 86, gy + 18, st["note"], f(SANS, 26), GRAPHITE)
        tracked(W - M, gy - 22, f"GATE {i + 1}", f(MONO, 18), GRAPHITE, 2, right=True)
    # end: client ready
    ey = end_y + 20
    d.polygon([tuple(P(X - 14, ey - 46)), tuple(P(X + 14, ey - 46)), tuple(P(X, ey - 26))], fill=INK)
    rrect(X - 64, ey - 18, W - M, ey + 60, 39, INK, INK, 2)
    icon("send", X - 18, ey + 21, 40, PAPER, INK)
    text(X + 30, ey + 21, spec.get("end_label", "Ready for the client"), f(SANS_B, 32), PAPER, "lm")

elif spec["concept"] == "markup":
    px0, py0, px1, py1 = M, y + 56, M + 430, H - 170
    # the page
    rrect(px0 + 10, py0 + 10, px1 + 10, py1 + 10, 10, None, TINT, 1)
    rrect(px0, py0, px1, py1, 10, INK, SHEET, 3)
    tracked(px0 + 34, py0 + 30, spec.get("start_label", "AI DRAFT"), f(MONO, 19), GRAPHITE, 2.5)
    line([(px0 + 34, py0 + 92), (px1 - 90, py0 + 92)], INK, 9)
    # page regions, one per callout, each a little block of grey text
    n_reg = len(steps) - 1           # last step (sign-off) points at the stamp
    regions = []
    ry = py0 + 140
    rh = (py1 - 250 - ry) / n_reg
    for i in range(n_reg):
        y0 = ry + i * rh
        n = 3
        for k in range(n):
            ln_w = [[300, 330, 240], [330, 270, 310]][i % 2][k]
            line([(px0 + 34, y0 + 18 + k * 26), (px0 + 34 + ln_w, y0 + 18 + k * 26)], HAIR, 9)
        regions.append((y0 + 18 + (n - 1) * 13, (n - 1) * 13 + 14))
    sx, sy = px1 - 130, py1 - 110
    cx_icon = px1 + 150
    labels_x = cx_icon + 62
    cy0 = py0 + 40
    cgap = (py1 - 110 - cy0) / (len(steps) - 1)
    for i, st in enumerate(steps):
        cy = cy0 + i * cgap
        if i < n_reg:
            ry_, half = regions[i]
            line([(px1 - 22, ry_ - half), (px1 - 8, ry_ - half), (px1 - 8, ry_ + half), (px1 - 22, ry_ + half)], INK, 3)
            line([(px1 - 8, ry_), (px1 + 40, ry_), (cx_icon - 70, cy), (cx_icon - 46, cy)], INK, 2)
        else:
            line([(sx + 76, sy), (px1 + 40, sy), (cx_icon - 70, cy), (cx_icon - 46, cy)], INK, 2)
        circle(cx_icon, cy, 44, INK, PAPER, 3)
        icon(st["icon"], cx_icon, cy, 50)
        text(labels_x, cy - 30, st["label"], f(SANS_B, 38), INK)
        text(labels_x, cy + 16, st["note"], f(SANS, 25), GRAPHITE)
    stamp(sx, sy, spec.get("stamp", ["SIGNED", "OFF"]), r=72)

# footer
line([(M, H - 116), (W - M, H - 116)], INK, 2)
tracked(M, H - 88, spec.get("footer_left", "AMAR NATH SINGH"), mono_s, INK)
tracked(W - M, H - 88, spec.get("footer_right", ""), mono_s, GRAPHITE, right=True)

final = img.resize((W, H), Image.LANCZOS)
final.save(out, "PNG", optimize=True)
print(out)
