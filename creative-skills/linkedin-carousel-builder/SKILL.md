---
name: linkedin-carousel-builder
description: Build a LinkedIn document carousel (6 to 9 pages, 1080 x 1350, exported as a PDF) from an approved post, with one idea and one large picture per page, a cover that names the promise, a summary page and a closing page with the post's question. Use when a post has several points that deserve a page each.
---

# LinkedIn carousel builder

A swipeable PDF where every page is understood at a glance. Readers see the cover in the feed, so the cover sells the swipe; each page after that makes one point with one picture.

## Before you start

- Read the approved post and its closing question.
- Read `../linkedin-visual-engine/references/quality-bar.md` and `references/spec-format.md` there.

## Content rules

- No specific month, weekday, date, year or quantity anywhere on the asset: no digits, no number words such as two or five, no percentages, no page numbers. `qa.py` fails the render if it finds one. (Amar's rule, 12 Dec 2026.)
- No company, client or product names; describe builds, don't name them.
- Content focus: examples and sample topics come from AI for project managers and workflow automation for PMs.
- Nothing is posted or scheduled without Amar's approval.

## Page plan (6 to 9 pages)

| Page | Layout | Job |
| --- | --- | --- |
| 1 | `cover` | The promise in 10 words or fewer, a three-icon strip showing the journey, one sub line, a swipe cue |
| 2 | `scene` | Why it matters: one illustrated scene (`inspect`, `filter`, `compare` or `road`) |
| 3 to 7 | `point` | One point per page: a large icon panel, a title of 9 words or fewer, one sentence. Mark the last or decisive page with `accent: true` (the one Signal use) |
| 8 | `summary` | Every point as icon plus label on one page, and one "start here" tip |
| 9 | `close` | The post's own question, a prompt to comment, the stamp. Dark page for contrast |

Drop the scene page or the summary for a shorter post; never go under six pages or over nine.

## Steps

1. Write the page plan as one line per page. Each line must make sense alone.
2. Keep words from the post: 40 words to read per page at most.
3. Use the same `series` header and footer on every page so the PDF reads as one document. Progress dots on point pages show where the reader is.
4. Render: `python3 -I ../linkedin-visual-engine/scripts/render.py spec.json out/`
5. Open `-sheet.png`. Every page at 360 px must pass the first-glance test on its own. Run the anti-generic checklist on the set. Re-render until `qa.json` is green.
6. Save the PDF to `linkedin/visuals/<date>-<slug>-carousel.pdf`.

## Posting note

LinkedIn takes a carousel as a document upload (PDF). Publora does not take PDFs, so Amar posts carousels by hand after approving them. Nothing is posted or scheduled from this skill.

## Example

`examples/verification-checklist.json`: the AI verification checklist as nine pages.
