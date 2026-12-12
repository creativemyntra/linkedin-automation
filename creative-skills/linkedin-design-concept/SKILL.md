---
name: linkedin-design-concept
description: Art-direct and produce high-fidelity LinkedIn visuals (single cards, carousel PDFs, ebook covers, video frames) for Amar's delivery-leader brand. Use after a post draft is approved for the visual stage, or whenever a LinkedIn graphic, carousel, cover or thumbnail is requested. Picture-led by default (custom icons, a clear visual metaphor, short labels) and must pass a two-second first-glance test and an anti-generic quality bar. Never ships stock-template looks.
---

# LinkedIn design concept

Turn an approved post into a visual that looks art-directed, not generated. The brand reads like a senior delivery leader's working notes: precise, calm, editorial, signed off. Every asset must be recognisably his at thumbnail size without his name on it, and its point must land at first glance: a reader scrolling past gets the idea in about two seconds from the picture alone.

Amar's feedback (12 Dec 2026) on the text-only Ledger card: hard to understand at first glance; he wants graphics and pictures. So the default is picture-led: a clear visual metaphor, one custom icon per point, short labels instead of sentences, strong hierarchy. Text-led concepts (Ledger, Statement) are kept for single-opinion posts.

## Inputs

- The approved post text (or carousel outline / ebook outline).
- `linkedin/voice-profile.md` hard rules (no figures or statistics, no company or client data, no named builds, delivery-leader positioning).
- `linkedin/learnings.md` for any visual learnings (which formats earned reactions).
- Brand tokens below and fonts in `linkedin/brand/fonts/`.

## The identity: "Signed off"

The visual metaphor is the review gate: a draft that has been checked, annotated and signed. It ties every asset to his core idea (verification, governance, judgement) without robot or brain imagery.

| Token | Value | Use |
| --- | --- | --- |
| Paper | #F3EFE6 (warm off-white) | Default background. Never pure white, never navy gradient |
| Sheet | #FBF9F4 | A drawn page or card sitting on the paper |
| Ink | #15171A | Headlines, primary text, rules, icons |
| Graphite | #5B5F66 | Secondary text, captions |
| Hairline | #CFC8B8 | Rules, dividers, placeholder text lines on a drawn page |
| Signal | #D9452B (vermilion) | One element per asset only: the decision, the stamp, the final gate |
| Dark variant | Ink background, Paper text, same Signal | Max one in four assets, for contrast in the feed |

Type system (all open licence, stored in `linkedin/brand/fonts/`):
- Display: Instrument Serif Regular, with Instrument Serif Italic for the one emphasised phrase. Large, tight leading (0.95 to 1.05).
- Labels and body: Inter SemiBold for point labels (36 to 42 px), Inter Regular for one-line notes (25 to 28 px) on a 1080 canvas.
- Metadata: IBM Plex Mono Medium, uppercase, letter-spaced, 18 to 22 px: gate numbers, section tags, the running header ("DELIVERY NOTES"), the signature line.
- Never more than these three families. Never Canva default fonts (Montserrat, Poppins, Open Sans, Canva Sans).

Icons and illustrations (custom only):
- One house icon set, drawn in code (`scripts/render_visual.py`): line icons, one stroke weight, rounded joins, ink on paper, built from simple geometry. Current set: source (page and magnifier), question (speech bubble), gaps (list with a missing row), shield (risk), sign (tick on a signature line), draft (page tagged AI), send (paper plane). Add new icons to this set in the same style; never mix in downloaded icons.
- Icons sit in an 88 px ring (ink outline on paper). The one decision icon may be a filled signal ring with a paper icon; that counts as the single signal element.
- Illustrations are flat and diagrammatic in the brand palette: a page, a gate, a flow line, a stamp, a leader line. Generated pictures (Canva generate-image, Figma) are allowed for one hero element only if restyled to the palette, flat, with no people, faces or photo realism, and they pass the anti-generic checklist.

Signature motifs (use at least one, at most two per asset):
- **Gate line:** a vertical line the draft travels down, with a ring at each check.
- **Reviewer's markup:** a drawn page with brackets and leader lines out to labelled callouts.
- **Review stamp:** a circular vermilion seal with mono text ("SIGNED OFF", "REVIEWED"), slightly rotated. Used for the conclusion only.
- **Ledger rows:** content as rows divided by hairlines with a tick-box in the margin (text-led concept).
- **Running header and footer:** mono strip top and bottom (left: "DELIVERY NOTES", right: topic tag; footer: "AMAR NATH SINGH" and a short topic). Makes a carousel read as one document.

## Formats and canvases

| Format | Canvas | Notes |
| --- | --- | --- |
| Single card | 1080 x 1350 portrait | Default. Takes the most feed space |
| Carousel PDF | 1080 x 1350 per page, 6 to 9 pages | Cover, one idea per page with one icon or diagram, closing page with the question from the post. Posted by Amar as a document |
| Ebook PDF | A4 or 1080 x 1350 | Cover follows the card system; inner pages use Inter body and Serif heads, one diagram per chapter |
| Video frame / thumbnail | 1080 x 1920 or 1920 x 1080 | Same tokens; one serif statement and one icon per scene |

Grid: 96 px outer margin, 12 columns, 24 px gutter, baseline 8 px. One reading path, top to bottom or left to right.

## Concepts

- **D. Gates (picture-led, coded):** the draft travels down a line through review gates, one icon ring per point with a one-to-three-word label and a one-line note, the last gate in signal, ending in a dark "result" bar. Best for checklists and step-by-step posts.
- **E. Markup (picture-led, coded):** the draft drawn as a page on the left, a reviewer's callouts on the right, each an icon ring with a short label, joined by leader lines to the part of the page it checks; the last callout points at a signal stamp on the page. Best for "check this before it goes out" and quality posts.
- **C. System (picture-led, not yet coded):** a flow, loop or layered stack of hairline boxes, each with an icon and a mono label. Best for processes, agent loops and frameworks.
- **A. Ledger (text-led, coded):** the content as a checked spec sheet. Use only when the words themselves are the point.
- **B. Statement (text-led, coded):** one serif line at poster scale with a reviewer's note. For single opinions and reversals.

## Workflow

1. **Read the post and find the one idea.** Write it as one sentence. If the post has a list, the visual shows the list as a picture (gates or markup); if it has a process, the visual shows the flow; if it has one claim, the visual shows the claim.
2. **Choose concepts.** Write two or three options (name, one-line idea, layout sketch, why it fits). Prefer picture-led concepts. Recommend one.
3. **Produce** with the renderer for exact control, or in Canva/Figma with the brief below. Produce two options in full when Amar compares.
4. **Self-review** with the first-glance test and the quality bar, at full size and at about 360 px wide. Fix and re-render until it passes. Report what was checked.
5. **Save** to `linkedin/visuals/<date>-<slug>-<concept>.png` (or `.pdf`) and note the concept used in `linkedin/post-log.md` so the reach review can compare concepts.

## Producing the asset

**Preferred: render here.** Two Pillow renderers implement the tokens, grid, icons and motifs, so output is exact and repeatable:
- `scripts/render_visual.py` for picture-led concepts (gates, markup), drawn at 2x and scaled down for clean edges. Specs: `examples/gates.json`, `examples/markup.json`.
- `scripts/render_card.py` for text-led concepts (ledger, statement). Specs: `examples/ledger.json`, `examples/statement.json`.
Run with `python3 -I <script> <spec.json> <out.png> [fonts_dir]`. Headlines take `*italic phrase*` and `\n` for a chosen line break. Extend the scripts rather than hand-placing one-off layouts.

**Canva (hero pictures only).** Use generate-image or create-design only for a picture the coded set can't draw. The brief must carry the art direction verbatim:

> Flat editorial illustration for a LinkedIn card, portrait 4:5. Warm off-white paper background (#F3EFE6), ink black line work (#15171A), one vermilion accent (#D9452B) only on [the one element]. Clean single-weight line drawing, simple geometric shapes, lots of empty space. Subject: [the metaphor, for example a document passing through checkpoints]. No people, no faces, no photos, no 3D, no gradients, no shadows, no glow, no robots or brains, no emoji, no text, no numbers.

Canva output must still pass the quality bar; Canva here cannot export files, so Amar downloads approved designs from Canva.

**Figma (for carousel systems and templates).** Build master frames with the tokens as variables and text styles, then duplicate per post.

## First-glance test (run first; a fail means redesign, not polish)

- Shrink to about 360 px wide and look for two seconds. Can you say what the post is about and what the reader should do? If not, the picture is not doing the work.
- The main idea is carried by a picture or diagram (flow, gates, marked-up page), not by sentences.
- Each point is an icon plus a label of one to three words, with at most one short line under it.
- One reading path and one focal element in signal.
- Headline breaks into balanced lines with no single word alone on a line.

## Quality bar (must all pass before showing Amar)

Craft:
- Only the three type families; italic used for one phrase at most.
- Signal colour appears on exactly one element.
- Everything sits on the 96 px margin and the grid, except deliberate bleed.
- Headline readable at 360 px wide; labels at least 36 px and notes at least 25 px on a 1080 canvas.
- Icons all from the house set, same stroke weight and ring size.
- Contrast: text at least WCAG AA against its background.

Brand and content:
- Words match the approved post; no new claims, no figures, no statistics, no company, client or product names.
- No specific month, weekday, date, year or quantity on the asset: no digits, no number words such as two or five, no counts such as "five gates", no percentages, no page numbers (Amar's rule, 12 Dec 2026).
- Content focus: AI for project managers and workflow automation for PMs.
- Someone who only sees the image gets the post's one idea.
- Delivery-leader tone: calm and precise, not hype.

## Anti-generic checklist (fail any one, redesign)

- Navy or purple gradient background, glowing lines, circuit boards, robot heads, brains, neural-network meshes.
- Stock photos, smiling people, handshakes, laptops on desks, 3D renders.
- Downloaded or stock icon sets, or generic symbols (lightbulbs, gears, rockets, targets). Use the house icon set.
- Centred everything with equal spacing and no hierarchy.
- Canva default fonts or more than three font families.
- Emoji, clip-art arrows, drop shadows, bevels, glass effects.
- Text that repeats the post word for word as a wall.
- A card that is mostly sentences with no picture doing the explaining (fails the first-glance test).
- Accent colour sprinkled on several elements.
- Any month, date or quantity on the asset.
- Could be posted by any AI influencer without change. If yes, it is generic.

## Running from a scheduled routine

Routine sessions cannot open `/mnt/project-files`. They read this skill, the renderer sources (`render-visual-script.md` for gates and markup, `render-card-script.md` for ledger and statement) and the example specs (`examples.md`) from channel memory at `/channel_private/linkedin/design-skill/`. To render: write the renderer source to a temp folder, write the spec JSON beside it, and run `python3 -I render_visual.py spec.json out.png`. Fonts load from the brand folder if present, then the system Inter install, then a one-time download of the open-licence Instrument Serif and IBM Plex Mono files from the google/fonts repository into `~/.cache/signed-off-fonts` (Inter SemiBold falls back to Inter Medium). Keep each post's spec JSON in the week's plan in memory so the card can be rendered again later.

## Output to the review pack

For each post: the concept options, the recommended concept, the rendered asset, and a one-line note of what the checks fixed. Nothing is posted or scheduled from this skill.
