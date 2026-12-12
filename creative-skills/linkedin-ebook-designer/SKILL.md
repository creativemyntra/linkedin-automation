---
name: linkedin-ebook-designer
description: Design an ebook or lead-magnet PDF (A4 ratio, 1240 x 1754) in the "Signed off" identity, with an illustrated cover, an icon contents page and chapter pages that open with an icon, short paragraphs, a "try this" callout and a pull quote. Use when Amar turns a post series or framework into a downloadable guide.
---

# LinkedIn ebook designer

A calm, editorial guide that looks like a delivery leader's field notes, not a template. The cover must still pass the two-second test; inner pages are for reading, so they get more words but keep one picture per chapter.

## Before you start

- Get Amar's approved outline: title, subtitle, chapters, and the text of each chapter.
- Read `../linkedin-visual-engine/references/quality-bar.md` and `references/spec-format.md` there.

## Page plan

| Page | Layout | Rules |
| --- | --- | --- |
| Cover | `ebook_cover` | Title 12 words or fewer with one italic phrase, a subtitle of one sentence, an illustration of three or four house icons joined by arrows, 25 words to read at most |
| Contents | `ebook_toc` | One row per chapter: icon, title, one-line note |
| Chapter | `ebook_chapter` | Icon and title opener, two to four short paragraphs, one `callout` the reader can act on, one `pull_quote`. The pull quote bar is the page's one Signal use |

## Steps

1. Map each chapter to a house icon; the same icon is used on the contents row and the chapter opener.
2. Keep paragraphs short (three sentences or fewer). Wording comes from Amar's outline. No numbers, no company or client names.
3. Render: `python3 -I ../linkedin-visual-engine/scripts/render.py spec.json out/`
4. Check the cover on the 360 px sheet (it is what people see when the guide is shared), then read every inner page at full size for overflow. Run the anti-generic checklist.
5. Save the PDF to `linkedin/ebooks/<date>-<slug>.pdf`.

## Example

`examples/verification-checklist-guide.json`: a cover, contents page and first chapter built from the verification checklist post.

Nothing is shared, posted or scheduled from this skill.
