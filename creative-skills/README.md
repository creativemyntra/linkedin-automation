# Creative skills for LinkedIn visuals

Picture-led graphics skills for Amar's LinkedIn personal brand, in the "Signed off" identity: warm paper, ink line art, one vermilion accent. Every visual has to be understood in about two seconds at phone size, so pictures carry the idea and words stay as labels.

| Skill | Makes | Typical use |
| --- | --- | --- |
| `linkedin-metaphor-image` | One 1080 x 1350 image built on one visual metaphor (road, magnifier, filter, two routes) | A single-image post |
| `linkedin-explainer-visual` | An infographic: one illustrated icon per step, or two lanes compared | Checklists, frameworks, before and after |
| `linkedin-carousel-builder` | A 6 to 9 page PDF carousel, one idea and one big picture per page | Posts with several points |
| `linkedin-ebook-designer` | An A4-ratio guide: cover, contents, chapters | Lead magnets and guides |
| `linkedin-visual-engine` | The shared renderer, house icon set, scenes and quality checks the four skills use | Custom specs, new icons or scenes |
| `linkedin-design-concept` | The earlier art-direction skill (Gates, Markup, Ledger, Statement concepts) | Kept as is; maintained in the content workflow |

## Quick start

```bash
python3 -m pip install cairosvg pillow
python3 -I creative-skills/linkedin-visual-engine/scripts/render.py \
  creative-skills/linkedin-carousel-builder/examples/verification-checklist.json out/
```

This writes each page as a PNG, a PDF, a 360 px glance sheet and a QA report. The command fails if a page breaks a rule (too many words, no picture, low contrast, accent used twice).

## Quality bar

`linkedin-visual-engine/references/quality-bar.md` holds the first-glance test, the automated limits, the anti-generic checklist and the content rules:

- Never a specific month, date or any quantity on an asset. The renderer fails a page that has one.
- No company or client names; builds described, not named.
- Nothing posted or scheduled without Amar's approval.

Content focus: AI for project managers and workflow automation for PMs.

## Samples

`samples/` holds the renders of the AI verification checklist post made while testing these skills.

## Why a separate folder

`skills/` holds the upstream linkedin-skills bundle, whose tests expect exactly its twelve skills. Keeping these skills in `creative-skills/` leaves those tests untouched.

Credits for the research behind these skills are in `SOURCES.md`.
