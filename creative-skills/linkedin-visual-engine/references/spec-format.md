# Spec format

A spec is one JSON file. `render.py` turns it into PNG pages, a PDF when there is more than one page, a 360 px contact sheet and a QA report.

```json
{
  "slug": "2026-12-12-verification-carousel",
  "series": {"header_left": "DELIVERY NOTES", "header_right": "AI VERIFICATION",
             "footer_left": "AMAR NATH SINGH", "footer_right": "VERIFICATION CHECKLIST"},
  "dark": false,
  "pages": [ {"layout": "...", ...}, ... ]
}
```

Text rules for every field:
- Wrap one phrase in `*asterisks*` to set it in Instrument Serif Italic. One phrase per headline at most.
- Use `\n` only to force a headline break; the engine already balances lines and avoids a single word alone on the last line.
- No month, weekday, date, year, digit or quantity word anywhere. No company, client or product names. Words come from the approved post.
- `allow_words` (top level, optional): a list of words the no-numbers check should let through. Use it only when Amar has approved the wording.

## Single post image layouts (1080 x 1350)

| Layout | Keys | Use |
| --- | --- | --- |
| `metaphor` | `kicker`, `headline`, `headline_size` (80), `scene`, `takeaway` | One picture carries the idea; one line of takeaway under it |
| `flow` | same as `metaphor` | Same frame, used for process scenes such as `compare` |
| `steps` | `kicker`, `headline`, `steps` ([icon, title, note] x 3 to 5), `closing`, `stamp` ([line1, line2]) | Explainer or infographic: one icon tile per step |

## Carousel layouts (1080 x 1350 per page, 6 to 9 pages)

| Layout | Keys |
| --- | --- |
| `cover` | `kicker`, `headline`, `headline_size` (128), `strip` ([icon, LABEL] x 3), `sub` |
| `scene` | `tag`, `title`, `title_size` (80), `scene`, `body` |
| `point` | `tag`, `progress` ([index, total]), `icon`, `tint` (0 to 4), `accent` (true on the one Signal page), `title`, `title_size` (100), `body` |
| `summary` | `tag`, `title`, `items` ([icon, label] x 3 to 6), `tip`, `tip_label` |
| `close` | `tag`, `question`, `size` (92), `icon` (chat), `prompt`, `stamp`, `dark` (true by default) |

## Ebook layouts (1240 x 1754, A4 ratio)

| Layout | Keys |
| --- | --- |
| `ebook_cover` | `series`, `edition`, `title`, `title_size` (150), `subtitle`, `illustration` (icons, 3 or 4), `author`, `tag` |
| `ebook_toc` | `running`, `title`, `entries` ([icon, title, one-line note] x 3 to 6) |
| `ebook_chapter` | `part`, `running`, `icon`, `title`, `paragraphs`, `callout` ({icon, label, text}), `pull_quote` |

## Scenes (`"scene": {"type": ...}`)

| Type | Keys | Picture |
| --- | --- | --- |
| `road` | `steps` ([icon, label] x 2 to 6), `start`, `end`, `stamp_text`, `label_size` | Serpentine road from the AI output to the client with one checkpoint per step and the sign-off stamp before the client |
| `inspect` | `flaw_label`, `lines` | A document with one wrong line under a magnifier and a leader line to the label |
| `compare` | `left_title`, `right_title`, `left`, `right` ([icon, label] x 2 to 4 each) | Two lanes: the risky route and the checked route |
| `filter` | `top_label`, `bottom_label` | Many AI outputs pour into a funnel; one signed item comes out |
| `strip` | `items` ([icon, LABEL]), `size`, `label_size`, `accent_last` | A left-to-right chain of icons with arrows |

## House icons

`source`, `assumption`, `missing`, `risk`, `signoff`, `magnifier`, `ai_output`, `person`, `team`, `gate`, `client`, `leader`, `checklist`, `stack`, `chat`, `clock`, `lock`, `eye`, `flag`, `handoff`, `code`, `report`.

All are drawn in `scripts/icons.py` on a 64-unit grid: ink line art, one stroke weight, round caps, a soft tint shape behind. Add new icons there in the same style; never import downloaded icon sets.

Tints rotate through clay, sky, sage, sand and stone (`tint` 0 to 4). They are fills behind pictures only, never text colours.
