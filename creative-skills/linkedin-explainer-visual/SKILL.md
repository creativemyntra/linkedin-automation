---
name: linkedin-explainer-visual
description: Make an infographic or explainer image (1080 x 1350) for an approved LinkedIn post, with one illustrated icon per step, short labels and one-line notes, or a two-lane comparison of the risky route and the checked route. Use for checklists, frameworks, step-by-step posts and before-and-after posts.
---

# LinkedIn explainer visual

An infographic that teaches the post's list or process at a glance. Each point gets its own picture; text stays as labels.

## Before you start

- Read the approved post and list its points. Three to five points fit one image. More than five: use `linkedin-carousel-builder`.
- Read `../linkedin-visual-engine/references/quality-bar.md` and `references/spec-format.md` there.

## Content rules

- No specific month, weekday, date, year or quantity anywhere on the asset: no digits, no number words such as two or five, no percentages, no page numbers. `qa.py` fails the render if it finds one. (Amar's rule, 12 Dec 2026.)
- No company, client or product names; describe builds, don't name them.
- Content focus: examples and sample topics come from AI for project managers and workflow automation for PMs.
- Nothing is posted or scheduled without Amar's approval.

## Pick the form

| Post shape | Layout | Notes |
| --- | --- | --- |
| A checklist or set of steps | `steps` | Icon tile, a title of one to four words, one short note. Optional closing line and stamp |
| Before and after, or two ways of working | `flow` with scene `compare` | Two to four steps per lane; the checked lane ends on the sign-off |
| A chain of three or four stages | `metaphor` with scene `strip` | Icons joined by arrows, mono labels |

## Steps

1. Map each point to a house icon (`source`, `assumption`, `missing`, `risk`, `signoff`, `checklist`, `handoff`, and others in the spec format). Draw a new icon in the engine if none fits; never use a downloaded one.
2. Cut each point to a title of one to four words and a note of one short line from the post.
3. Write the spec; headline 12 words or fewer, 60 words to read at most.
4. Render: `python3 -I ../linkedin-visual-engine/scripts/render.py spec.json out/`
5. Run the first-glance test on the 360 px sheet and the anti-generic checklist. Re-render until `qa.json` passes and the idea is clear without reading the notes.
6. Save to `linkedin/visuals/<date>-<slug>-explainer.png`.

## Examples

- `examples/verification-checklist-steps.json`: the five checks as an icon list with the sign-off stamp.
- `examples/verification-checklist-compare.json`: forwarded as is versus checked first.

## Output to Amar

The image, which form was used and why, and what the checks fixed. Nothing is posted or scheduled from this skill.
