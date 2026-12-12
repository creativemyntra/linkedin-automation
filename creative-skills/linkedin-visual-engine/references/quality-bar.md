# Quality bar for every visual

Shared by all creative skills. A visual is shown to Amar only when it passes all three parts.

## 1. First-glance test (the human half)

Open the `-sheet.png` contact sheet, where each page is 360 px wide, the size of a phone feed.

- Look for about two seconds per page. Say the one idea in one sentence. If you cannot, the picture is not doing the work: redesign, don't polish.
- The idea is carried by a picture (scene, large icon, diagram), not by sentences.
- One focal point and one reading path, top to bottom or along the road.
- Each point is an icon plus a label of one to five words, with at most one short line under it.
- The headline reads as balanced lines, with no single word alone on a line.

## 2. Automated checks (`qa.py`, run by `render.py`)

| Check | Rule |
| --- | --- |
| Picture | Every LinkedIn page has at least one scene or large icon |
| Headline | Single image and cover: 10 words or fewer. Carousel inner pages: 9. Closing question: 14 |
| Words to read | Single image 35, explainer 60, carousel page 40, ebook cover 25 (headers and footers not counted) |
| Size | No text under 20 px on a 1080 canvas; body text 28 px or more |
| Contrast | WCAG AA: 4.5:1 under 40 px, 3:1 at 40 px and above |
| Signal | The vermilion accent on one element at most |
| No numbers | No month or weekday names, dates, years, digits, number symbols or quantity words (two, five, dozen, percent, half and so on) in any text, header, footer and stamp included. "One" and ordinals such as "first" are allowed because they name a role or an order |

`render.py` exits with code 1 and prints the issue when a check fails. Fix the spec (cut words, split the page) and render again.

## 3. Anti-generic checklist (fail any one, redesign)

- Navy or purple gradients, glow, circuit boards, robot heads, brains, neural-network meshes.
- Stock photos, smiling people, handshakes, laptops on desks, 3D renders.
- Downloaded icon packs or clichés: lightbulbs, gears, rockets, targets.
- Everything centred with equal spacing and no hierarchy.
- Canva default fonts or more than the three house families.
- Emoji, clip-art arrows, drop shadows, bevels, glass effects.
- The post repeated word for word as a wall of text.
- Accent colour sprinkled on several elements.
- Any month, weekday, date, year, count or other quantity on the asset, including page numbers.
- Could be posted by any AI influencer unchanged.

## 4. Content rules (Amar's channel rules)

- Words match the approved post. No new claims.
- Never put a specific month, date or any quantity in posts or visuals. That covers figures, statistics, years, weekdays, counts such as "five checks", percentages and page numbers. Write "the checks", not "five checks". Carousels show position with progress dots, not page numbers.
- Content focus: AI for project managers and workflow automation for PMs. Examples come from that world, de-identified.
- No company, client or product names. Describe a build; don't name it.
- Delivery-leader tone: calm and precise, not hype.
- Nothing is posted or scheduled from these skills. Every asset goes to Amar for approval first.
