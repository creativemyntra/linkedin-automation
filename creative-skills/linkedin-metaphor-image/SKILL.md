---
name: linkedin-metaphor-image
description: Make one picture-led LinkedIn image (1080 x 1350) that explains an approved post through a single visual metaphor, such as a road with checkpoints, a document under a magnifier, a filter, or two routes compared. Use when Amar wants a single image for a post rather than a carousel.
---

# LinkedIn metaphor image

One image, one idea, read in about two seconds. The picture does the explaining; the headline names it; one takeaway line closes it.

## Before you start

- Read the approved post and write its one idea as one sentence.
- Read `../linkedin-visual-engine/references/quality-bar.md`.
- Layout and scene keys are in `../linkedin-visual-engine/references/spec-format.md`.

## Content rules

- No specific month, weekday, date, year or quantity anywhere on the asset: no digits, no number words such as two or five, no percentages, no page numbers. `qa.py` fails the render if it finds one. (Amar's rule, 12 Dec 2026.)
- No company, client or product names; describe builds, don't name them.
- Content focus: examples and sample topics come from AI for project managers and workflow automation for PMs.
- Nothing is posted or scheduled without Amar's approval.

## Pick the metaphor

| The post is about | Scene | Picture |
| --- | --- | --- |
| A sequence of checks or steps | `road` | The AI output travels a road through one checkpoint per step to the client, signed off before it arrives |
| One hidden flaw | `inspect` | A document with one wrong line under a magnifier |
| Where to spend effort | `filter` | Many outputs pour into a funnel; one signed item comes out |
| The risky way and the right way | `compare` (layout `flow`) | Two lanes side by side |

If none fits, write the metaphor in one line and add a scene to the engine rather than falling back to text.

## Steps

1. Write two metaphor options in one line each and pick the one a stranger would get without the caption.
2. Write the spec with the `metaphor` layout (or `flow` for `compare`):
   - `kicker`: a short tag, in mono caps.
   - `headline`: 10 words or fewer, one italic phrase.
   - Scene labels: one to five words each, taken from the post.
   - `takeaway`: one sentence from the post.
3. Render: `python3 -I ../linkedin-visual-engine/scripts/render.py spec.json out/`
4. Open the PNG at full size and the `-sheet.png` at 360 px. Run the first-glance test and the anti-generic checklist. Fix and re-render until both pass and `qa.json` is green.
5. Save to `linkedin/visuals/<date>-<slug>-<scene>.png` and note the scene in the post log.

## Examples

- `examples/verification-checklist-road.json`: the five checks as a road to the client.
- `examples/verification-checklist-filter.json`: where the review gate belongs.

## Output to Amar

The image, the scene chosen and why in one line, and what the checks fixed. Nothing is posted or scheduled from this skill.
