"""Core of the "Signed off" visual engine.

A Page holds two layers:
  1. graphics: SVG markup (shapes, icons, illustrated scenes), rendered by CairoSVG
     so every curve is anti-aliased vector art;
  2. text: drawn with Pillow + FreeType/Raqm from the brand font files, so kerning
     and the exact weights (Inter Medium, SemiBold) are kept.
Both are drawn at SCALE x size and downsampled once, which keeps edges crisp.

Every text call is logged in page.manifest so qa.py can run the glance test
(word counts, sizes, contrast, signal colour use, picture present).
"""
import io
import os
import re

from PIL import Image, ImageDraw, ImageFont

try:
    import cairosvg
except ImportError:  # pragma: no cover
    raise SystemExit("CairoSVG is missing. Install it once with: python3 -m pip install cairosvg")

HERE = os.path.dirname(os.path.abspath(__file__))
SCALE = 2

# ---------------------------------------------------------------- tokens
PAPER = "#F3EFE6"
INK = "#15171A"
GRAPHITE = "#5B5F66"
HAIR = "#CFC8B8"
SIGNAL = "#D9452B"
SIGNAL_TEXT = "#A8331D"  # Signal darkened for small text (AA on Paper); the ring stays SIGNAL
# Illustration tints: fills for pictures only, never for text.
TINTS = {
    "clay": "#EDCBB8",   # warm, pairs with Signal
    "sky": "#C7D8E0",
    "sage": "#CFDCC4",
    "sand": "#E7D9B8",
    "stone": "#DDD6C8",
}
DARK = {"PAPER": "#15171A", "INK": "#F3EFE6", "GRAPHITE": "#A9ADB4", "HAIR": "#3A3D42"}

FONT_FILES = {
    "display": "InstrumentSerif-Regular.ttf",
    "display_i": "InstrumentSerif-Italic.ttf",
    "mono": "IBMPlexMono-Medium.ttf",
    "sans": "Inter-Regular.otf",
    "sans_m": "Inter-Medium.otf",
    "sans_sb": "Inter-SemiBold.otf",
}
GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONT_URLS = {
    "InstrumentSerif-Regular.ttf": GF + "instrumentserif/InstrumentSerif-Regular.ttf",
    "InstrumentSerif-Italic.ttf": GF + "instrumentserif/InstrumentSerif-Italic.ttf",
    "IBMPlexMono-Medium.ttf": GF + "ibmplexmono/IBMPlexMono-Medium.ttf",
}
CACHE = os.path.expanduser("~/.cache/signed-off-fonts")


def font_dirs():
    dirs = []
    if os.environ.get("LINKEDIN_BRAND_FONTS"):
        dirs.append(os.environ["LINKEDIN_BRAND_FONTS"])
    dirs += [
        os.path.join(HERE, "..", "assets", "fonts"),
        "/mnt/project-files/linkedin/brand/fonts",
        "/usr/share/fonts/opentype/inter",
        CACHE,
    ]
    return dirs


def font_path(name):
    for d in font_dirs():
        p = os.path.join(d, name)
        if os.path.isfile(p):
            return p
    if name in FONT_URLS:
        import urllib.request
        os.makedirs(CACHE, exist_ok=True)
        p = os.path.join(CACHE, name)
        urllib.request.urlretrieve(FONT_URLS[name], p)
        return p
    raise SystemExit(f"Font {name} not found. Put the brand fonts in assets/fonts or set LINKEDIN_BRAND_FONTS.")


_font_cache = {}


def font(role, size):
    key = (role, int(round(size * SCALE)))
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(font_path(FONT_FILES[role]), key[1])
    return _font_cache[key]


# ---------------------------------------------------------------- colour maths
def _lin(c):
    c = c / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hexcol):
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# ---------------------------------------------------------------- page
class Page:
    def __init__(self, w=1080, h=1350, dark=False, bg=None, name="page"):
        self.w, self.h, self.name = w, h, name
        self.c = {"PAPER": PAPER, "INK": INK, "GRAPHITE": GRAPHITE, "HAIR": HAIR, "SIGNAL": SIGNAL}
        if dark:
            self.c.update(DARK)
        self.bg = bg or self.c["PAPER"]
        self.svg = []
        self.text_ops = []
        self.manifest = {"name": name, "w": w, "h": h, "bg": self.bg, "texts": [],
                         "signal_uses": 0, "pictures": 0, "kind": None}

    # ---- graphics layer
    def add(self, markup, picture=False, signal=False):
        self.svg.append(markup)
        if picture:
            self.manifest["pictures"] += 1
        if signal:
            self.manifest["signal_uses"] += 1

    def rect(self, x, y, w, h, fill="none", stroke=None, sw=2, r=0, dash=None):
        s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s}{d}/>')

    def line(self, x1, y1, x2, y2, stroke=None, sw=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke or self.c["INK"]}" '
                 f'stroke-width="{sw}" stroke-linecap="round"{d}/>')

    def place(self, inner, x, y, w, h, vb, picture=True, signal=False):
        """Place an SVG fragment drawn in viewBox vb=(vw, vh) into a box."""
        vw, vh = vb
        self.add(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {vw} {vh}" '
                 f'overflow="visible">{inner}</svg>', picture=picture, signal=signal)

    # ---- text layer
    def text(self, x, y, txt, role="sans", size=28, color=None, kind="body", anchor="la",
             tracking=0.0, upper=False, signal=False):
        """Single line. anchor: la (left top), ra (right top), ma (centre top)."""
        color = color or self.c["INK"]
        if upper:
            txt = txt.upper()
        f = font(role, size)
        width = self._width(txt, f, tracking)
        if anchor == "ra":
            x -= width
        elif anchor == "ma":
            x -= width / 2
        self.text_ops.append(("line", x, y, txt, role, size, color, tracking))
        self._log(txt, role, size, color, kind, signal)
        if signal:
            self.manifest["signal_uses"] += 1
        return width

    def para(self, x, y, txt, maxw, role="sans", size=28, color=None, kind="body", leading=1.35,
             align="left", italic_role=None, signal_words=False):
        """Wrapped paragraph. *phrase* switches to italic_role (serif headlines).
        Returns the height used."""
        color = color or self.c["INK"]
        lines = self.wrap(txt, maxw, role, size, italic_role)
        lh = size * leading
        for i, ln in enumerate(lines):
            lw = sum(self._width(w, font(r, size)) for w, r in ln) + font(role, size).getlength(" ") / SCALE * (len(ln) - 1)
            lx = x if align == "left" else (x + (maxw - lw) / 2 if align == "center" else x + maxw - lw)
            self.text_ops.append(("rich", lx, y + i * lh, ln, size, color, role))
        plain = txt.replace("*", "")
        self._log(plain, role, size, color, kind, False, lines=len(lines))
        return len(lines) * lh

    def wrap(self, txt, maxw, role, size, italic_role=None):
        words, italic = [], False
        for tok in txt.split():
            start = tok.startswith("*")
            if start:
                italic = True
            r = italic_role if (italic and italic_role) else role
            clean = tok.replace("*", "")
            if tok.endswith("*") or (start and tok.count("*") == 2):
                words.append((clean, r))
                italic = False
            else:
                words.append((clean, r))
        lines, cur, curw = [], [], 0.0
        space = font(role, size).getlength(" ") / SCALE
        for w, r in words:
            ww = self._width(w, font(r, size))
            add = ww if not cur else ww + space
            if cur and curw + add > maxw:
                lines.append(cur)
                cur, curw = [(w, r)], ww
            else:
                cur.append((w, r))
                curw += add
        if cur:
            lines.append(cur)
        # avoid a single orphan word on the last line
        if len(lines) > 1 and len(lines[-1]) == 1 and len(lines[-2]) > 2:
            lines[-1].insert(0, lines[-2].pop())
        return lines

    def measure_para(self, txt, maxw, role="sans", size=28, leading=1.35, italic_role=None):
        return len(self.wrap(txt, maxw, role, size, italic_role)) * size * leading

    @staticmethod
    def _width(txt, f, tracking=0.0):
        if not tracking:
            return f.getlength(txt) / SCALE
        return sum(f.getlength(ch) / SCALE + tracking for ch in txt) - tracking

    def _log(self, txt, role, size, color, kind, signal, lines=1):
        self.manifest["texts"].append({
            "text": txt, "role": role, "size": size, "color": color, "kind": kind,
            "words": len(re.findall(r"[A-Za-z0-9'’-]+", txt)), "lines": lines,
            "contrast": round(contrast(color, self.bg), 2), "signal": signal,
        })

    # ---- output
    def render(self):
        S = SCALE
        body = "".join(self.svg)
        doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w * S}" height="{self.h * S}" '
               f'viewBox="0 0 {self.w} {self.h}"><rect width="100%" height="100%" fill="{self.bg}"/>{body}</svg>')
        png = cairosvg.svg2png(bytestring=doc.encode("utf-8"))
        img = Image.open(io.BytesIO(png)).convert("RGB")
        d = ImageDraw.Draw(img)
        for op in self.text_ops:
            if op[0] == "line":
                _, x, y, txt, role, size, color, tracking = op
                f = font(role, size)
                if tracking:
                    cx = x * S
                    for ch in txt:
                        d.text((cx, y * S), ch, font=f, fill=color)
                        cx += f.getlength(ch) + tracking * S
                else:
                    d.text((x * S, y * S), txt, font=f, fill=color)
            else:
                _, x, y, words, size, color, base_role = op
                cx = x * S
                space = font(base_role, size).getlength(" ")
                for w, r in words:
                    f = font(r, size)
                    d.text((cx, y * S), w, font=f, fill=color)
                    cx += f.getlength(w) + space
        return img.resize((self.w, self.h), Image.LANCZOS)


# ---------------------------------------------------------------- shared furniture
M = 88  # outer margin on a 1080 canvas


def chrome(p, left="DELIVERY NOTES", right="", footer_left="AMAR NATH SINGH", footer_right="", page_no=None):
    """Running header and footer strip that makes every asset read as one series."""
    c = p.c
    p.text(M, 64, left, "mono", 20, c["INK"], kind="meta", tracking=3)
    if right:
        p.text(p.w - M, 64, right, "mono", 20, c["GRAPHITE"], kind="meta", anchor="ra", tracking=3)
    p.line(M, 100, p.w - M, 100, c["INK"], 2)
    p.line(M, p.h - 96, p.w - M, p.h - 96, c["INK"], 2)
    p.text(M, p.h - 76, footer_left, "mono", 20, c["INK"], kind="meta", tracking=3)
    # page_no is accepted but not drawn: no numbers on any asset (Amar's rule, 12 Dec 2026).
    # Progress dots on carousel pages show position instead.
    fr = footer_right
    if fr:
        p.text(p.w - M, p.h - 76, fr, "mono", 20, c["GRAPHITE"], kind="meta", anchor="ra", tracking=3)


def stamp(p, cx, cy, r=86, line1="SIGNED", line2="OFF", rot=-12):
    """Vermilion review seal. Counts as the page's one Signal element."""
    p.add(f'<g transform="rotate({rot} {cx} {cy})">'
          f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{p.bg}" stroke="{SIGNAL}" stroke-width="{max(3, r / 17):.1f}"/>'
          f'<circle cx="{cx}" cy="{cy}" r="{r * 0.86:.1f}" fill="none" stroke="{SIGNAL}" stroke-width="2"/>'
          f'</g>', signal=True)
    size = max(20, round(r * 0.27))
    col = SIGNAL_TEXT if p.manifest["bg"] != DARK["PAPER"] else "#EE6F55"
    p.text(cx, cy - size * 1.2, line1, "mono", size, col, kind="meta", anchor="ma", tracking=size * 0.12)
    p.text(cx, cy + size * 0.1, line2, "mono", size, col, kind="meta", anchor="ma", tracking=size * 0.12)
