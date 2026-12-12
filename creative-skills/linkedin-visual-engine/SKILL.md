---
name: linkedin-visual-engine
description: Shared drawing engine for Amar's picture-led LinkedIn visuals in the "Signed off" identity. Turns a JSON spec into PNG pages, a PDF, a 360 px glance sheet and a QA report, using an original house icon set and illustrated scenes (road, inspect, compare, filter, strip). Use it through the carousel, explainer, metaphor and ebook skills, or directly when a visual needs a custom spec.
---

# LinkedIn visual engine

The engine behind four skills: `linkedin-metaphor-image`, `linkedin-explainer-visual`, `linkedin-carousel-builder` and `linkedin-ebook-designer`. It exists because text-only cards were hard to read at first glance. Every page it makes is picture-first: an illustrated scene or a large icon carries the idea, and words are labels.

## Before you start

1. Read the approved post. Visuals are made only for a post Amar has approved or asked to see a visual for.
2. Read `references/quality-bar.md`. It holds the glance test, the automated limits, the anti-generic checklist and Amar's content rules.
3. Read `references/spec-format.md` for every layout, scene and icon.

## Setup (once per machine)

```bash
python3 -m pip install cairosvg pillow
```

CairoSVG needs the system Cairo library (present on most Linux images; on a Mac `brew install cairo`). Pillow with Raqm gives proper kerning; without Raqm the output still renders.

Fonts ship in `assets/fonts/` under the SIL Open Font Licence: Instrument Serif (Regular and Italic), IBM Plex Mono Medium, Inter (Regular, Medium, SemiBold). Licence texts sit beside them. The engine looks in `$LINKEDIN_BRAND_FONTS`, then `assets/fonts/`, then the shared brand folder, then system Inter, then a font cache, and only then downloads the open-licence files from the google/fonts repository.

## Render

```bash
python3 -I scripts/render.py <spec.json> <out_dir> [--name slug]
```

Output in `out_dir`:
- `<slug>.png` for one page, or `<slug>-p01.png` onwards plus `<slug>.pdf` for several pages.
- `<slug>-sheet.png`: every page at 360 px, for the glance test.
- `<slug>-qa.json`: the automated checks. The command exits with code 1 if any check fails.

## How it draws

- Pictures are SVG (icons, scenes, panels, stamp), rasterised with CairoSVG at 2x.
- Text is drawn with Pillow at 2x with the house fonts, then the page is scaled down for clean edges.
- Every text call records its words, size and contrast, so `qa.py` can check the page without guessing.

## Identity tokens

| Token | Value | Use |
| --- | --- | --- |
| Paper | #F3EFE6 | Background |
| Ink | #15171A | Headlines, line art |
| Graphite | #5B5F66 | Notes, captions |
| Hairline | #CFC8B8 | Rules |
| Signal | #D9452B | One element per page: the stamp or the decision |
| Signal text | #A8331D | Small stamp text on Paper (passes AA) |
| Tints | clay, sky, sage, sand, stone | Soft fills behind pictures only |

Type: Instrument Serif for headlines (one italic phrase), Inter for labels and body, IBM Plex Mono for running headers, tags and the stamp.

## Extend it

- New icon: add a function to `scripts/icons.py` on the 64 grid with the same stroke and register it in `ICONS`. Render the icon sheet and compare it with the others before using it.
- New scene: add a function to `scripts/scenes.py` that takes `(p, x, y, w, h, ...)`, scales to the box it is given, and marks its main shape with `picture=True`. Register it in `SCENES` and in `layouts._scene`.
- New layout: add it to `scripts/layouts.py`, set `p.manifest["kind"]`, and register it in `LAYOUTS`.

## Optional routes (not required, not tested end to end)

- **Canva:** `generate-image` can make one hero picture when the house scenes can't. Brief it flat, in the palette, with no people, text or numbers, and lay the words on locally. Canva cannot export files in this setup, so Amar downloads approved designs himself.
- **Figma:** `generate_image` and `generate_vector_illustration` use paid AI credits. Use them only after Amar says yes for that piece.
- Any generated picture still has to pass the quality bar.

## Limits

- Nothing is posted or scheduled from this skill.
- Words come from the approved post: no company or client names, builds described not named.
- No specific month, weekday, date, year or quantity anywhere on the asset: no digits, no number words such as two or five, no percentages, no page numbers. `qa.py` fails the render if it finds one. (Amar's rule, 12 Dec 2026.)
- Content focus: examples and sample topics come from AI for project managers and workflow automation for PMs.
