"""Render a "Signed off" brand card for LinkedIn (1080x1350).

Usage: python3 -I render_card.py <spec.json> <out.png> [fonts_dir]

Spec keys:
  concept: "ledger" | "statement"
  header_left, header_right, kicker: short uppercase labels
  headline: text; wrap one phrase in *asterisks* for italic
  rows: [[question, answer], ...]           (ledger)
  annotation: short reviewer note             (statement)
  closing: one line in serif italic (optional)
  stamp: [line1, line2] text inside the vermilion seal (optional)
  footer_left, footer_right
  dark: true for the ink-background variant
"""
import json
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H, M = 1080, 1350, 96
PAPER, INK, GRAPHITE, HAIR, SIGNAL = "#F3EFE6", "#15171A", "#5B5F66", "#CFC8B8", "#D9452B"

spec = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
fonts = sys.argv[3] if len(sys.argv) > 3 else os.path.join(here, "..", "..", "..", "brand", "fonts")

if spec.get("dark"):
    PAPER, INK, GRAPHITE, HAIR = "#15171A", "#F3EFE6", "#A9ADB4", "#3A3D42"


GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONT_URLS = {
    "InstrumentSerif-Regular.ttf": GF + "instrumentserif/InstrumentSerif-Regular.ttf",
    "InstrumentSerif-Italic.ttf": GF + "instrumentserif/InstrumentSerif-Italic.ttf",
    "IBMPlexMono-Medium.ttf": GF + "ibmplexmono/IBMPlexMono-Medium.ttf",
}
CACHE = os.path.expanduser("~/.cache/signed-off-fonts")


def font_path(name):
    """Brand folder, then the system Inter install, then a one-time download
    of the open-licence font from the google/fonts repository."""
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
    raise SystemExit(f"Font {name} not found; install Inter or pass a fonts_dir")


def f(name, size):
    return ImageFont.truetype(font_path(name), size)


SERIF, SERIF_I = "InstrumentSerif-Regular.ttf", "InstrumentSerif-Italic.ttf"
MONO = "IBMPlexMono-Medium.ttf"
SANS, SANS_M = "Inter-Regular.otf", "Inter-Medium.otf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def tracked(x, y, text, font, fill, track=2.0, anchor_right=False):
    """Draw letter-spaced text (for mono labels)."""
    width = sum(d.textlength(c, font=font) + track for c in text) - track
    if anchor_right:
        x -= width
    for c in text:
        d.text((x, y), c, font=font, fill=fill)
        x += d.textlength(c, font=font) + track
    return width


def runs(text):
    """Split 'a *b c* d' into [(word, italic)]."""
    out, ital = [], False
    for tok in text.split(" "):
        start = tok.startswith("*")
        end = tok.endswith("*") or tok.endswith("*,") or tok.endswith("*.")
        clean = tok.replace("*", "")
        if start:
            ital = True
        out.append((clean, ital))
        if end:
            ital = False
    return out


def wrap_runs(words, size, width):
    lines, cur, cur_w = [], [], 0
    space = d.textlength(" ", font=f(SERIF, size))
    for w, it in words:
        ww = d.textlength(w, font=f(SERIF_I if it else SERIF, size))
        add = ww + (space if cur else 0)
        if cur and cur_w + add > width:
            lines.append(cur)
            cur, cur_w = [], 0
            add = ww
        cur.append((w, it))
        cur_w += add
    if cur:
        lines.append(cur)
    return lines


def draw_serif(x, y, text, size, width, leading=1.0, fill=None):
    fill = fill or INK
    space = d.textlength(" ", font=f(SERIF, size))
    lines = wrap_runs(runs(text), size, width)
    for line in lines:
        cx = x
        for w, it in line:
            fnt = f(SERIF_I if it else SERIF, size)
            d.text((cx, y), w, font=fnt, fill=fill)
            cx += d.textlength(w, font=fnt) + space
        y += int(size * leading)
    return y


def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def stamp(cx, cy, lines, r=92, angle=-11):
    layer = Image.new("RGBA", (r * 2 + 20, r * 2 + 20), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    c = r + 10
    ld.ellipse([c - r, c - r, c + r, c + r], outline=SIGNAL, width=5)
    ld.ellipse([c - r + 12, c - r + 12, c + r - 12, c + r - 12], outline=SIGNAL, width=2)
    mf = f(MONO, 23)
    total = len(lines) * 32
    yy = c - total / 2 - 4
    for ln in lines:
        tw = sum(ld.textlength(ch, font=mf) + 4 for ch in ln) - 4
        xx = c - tw / 2
        for ch in ln:
            ld.text((xx, yy), ch, font=mf, fill=SIGNAL)
            xx += ld.textlength(ch, font=mf) + 4
        yy += 32
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=False)
    img.paste(layer, (int(cx - c), int(cy - c)), layer)


mono_s = f(MONO, 19)
# running header
tracked(M, 70, spec.get("header_left", "DELIVERY NOTES"), mono_s, INK)
tracked(W - M, 70, spec.get("header_right", ""), mono_s, GRAPHITE, anchor_right=True)
d.line([(M, 104), (W - M, 104)], fill=INK, width=2)

y = 168
if spec.get("kicker"):
    tracked(M, y, spec["kicker"], f(MONO, 21), GRAPHITE, track=2.5)
    y += 58

if spec["concept"] == "ledger":
    y = draw_serif(M - 4, y, spec["headline"], 100, W - 2 * M, leading=0.98)
    y += 44
    d.line([(M, y), (W - M, y)], fill=INK, width=2)
    qcol, acol = M + 60, M + 400
    qf, af = f(SERIF, 44), f(SANS, 26)
    for i, (q, a) in enumerate(spec["rows"]):
        top = y
        # tick box
        d.rectangle([M, top + 38, M + 24, top + 62], outline=INK, width=2)
        d.text((qcol, top + 22), q, font=qf, fill=INK)
        ay = top + 36
        for ln in wrap(a, af, W - M - acol):
            d.text((acol, ay), ln, font=af, fill=GRAPHITE)
            ay += 36
        y = max(top + 114, ay + 32)
        d.line([(M, y), (W - M, y)], fill=HAIR if i < len(spec["rows"]) - 1 else INK, width=1 if i < len(spec["rows"]) - 1 else 2)
    rule_y = y
    if spec.get("closing"):
        draw_serif(M, y + 44, "*" + spec["closing"] + "*", 44, 600, leading=1.1)
    if spec.get("stamp"):
        stamp(W - M - 96, rule_y + 112, spec["stamp"])

elif spec["concept"] == "statement":
    y += 40
    y = draw_serif(M - 6, y, spec["headline"], 150, W - 2 * M, leading=0.95)
    if spec.get("annotation"):
        ay = y + 70
        d.line([(M, ay), (M + 120, ay)], fill=INK, width=2)
        tracked(M, ay + 26, "REVIEWER NOTE", f(MONO, 19), GRAPHITE)
        yy = ay + 70
        for ln in wrap(spec["annotation"], f(SANS_M, 32), 640):
            d.text((M, yy), ln, font=f(SANS_M, 32), fill=INK)
            yy += 44
    if spec.get("stamp"):
        stamp(W - M - 110, H - 330, spec["stamp"], r=104)

# footer
d.line([(M, H - 120), (W - M, H - 120)], fill=INK, width=2)
tracked(M, H - 92, spec.get("footer_left", "AMAR NATH SINGH"), mono_s, INK)
tracked(W - M, H - 92, spec.get("footer_right", ""), mono_s, GRAPHITE, anchor_right=True)

img.save(out, "PNG", optimize=True)
print(out)
