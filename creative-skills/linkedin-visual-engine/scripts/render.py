"""Render a visual spec to PNG pages (and a PDF for carousels and ebooks), then run the glance test.

Usage:
  python3 -I render.py <spec.json> <out_dir> [--name slug]

Writes to out_dir:
  <slug>-p01.png ...        each page at full size (1080 x 1350, ebook 1240 x 1754)
  <slug>.pdf                carousel / ebook only: all pages in one PDF (post a carousel as a LinkedIn document)
  <slug>-sheet.png          360 px thumbnails of every page: the glance-test view
  <slug>-qa.json            the automated checks
Exit code 1 if any automated check fails.

Spec shape: see ../references/spec-format.md
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from layouts import LAYOUTS  # noqa: E402
import qa  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        raise SystemExit(__doc__)
    spec = json.load(open(args[0], encoding="utf-8"))
    out = args[1]
    os.makedirs(out, exist_ok=True)
    slug = spec.get("slug") or os.path.splitext(os.path.basename(args[0]))[0]
    if "--name" in sys.argv:
        slug = sys.argv[sys.argv.index("--name") + 1]
    images, results = [], []
    pages = spec["pages"]
    for i, pg in enumerate(pages, 1):
        layout = LAYOUTS.get(pg["layout"])
        if not layout:
            raise SystemExit(f"Unknown layout {pg['layout']}. Known: {', '.join(LAYOUTS)}")
        pg.setdefault("name", f"{pg['layout']}" if len(pages) == 1 else f"{pg['layout']}-{i:02d}")
        page = layout(spec, pg, i if len(pages) > 1 else None)
        img = page.render()
        path = os.path.join(out, f"{slug}-p{i:02d}.png" if len(pages) > 1 else f"{slug}.png")
        img.save(path, optimize=True)
        images.append(img)
        results.append(qa.check(page.manifest, tuple(w.lower() for w in spec.get("allow_words", []))))
    if len(images) > 1:
        pdf = os.path.join(out, f"{slug}.pdf")
        images[0].save(pdf, save_all=True, append_images=images[1:], resolution=144)
    qa.contact_sheet(images, os.path.join(out, f"{slug}-sheet.png"), cols=min(3, len(images)))
    ok = qa.report(results, os.path.join(out, f"{slug}-qa.json"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
