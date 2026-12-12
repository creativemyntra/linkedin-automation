---
name: pm-content-rules
description: "The owner's LinkedIn content rules as a working checklist: focus and positioning from their voice profile, the rule switches in their profile.json (dates, quantities, banned AI-signature phrasing, em dashes, claims that AI replaces people), the blocked-names list, and how to rewrite a flagged line. Overrides upstream linkedin-skills defaults that call for numbers when those rules are on. Use before writing, reviewing or designing any public text."
---

# The owner's content rules

Three local files decide the rules. All live in the state folder and are
filled in by `/setup`:

- `voice-profile.md`: focus, pillars, positioning, voice and the hard rules in
  the owner's own words. It is the source of truth for anything a script can't
  check (tone, positioning, what to avoid saying).
- `profile.json` → `rules`: switches for the mechanical checks. Every switch
  is on by default. Only the owner can change one, by typing `rule <name> off`
  or `rule <name> on` in the chat (see `docs/CONFIGURATION.md`).
- `denylist.txt`: names that must never appear (companies, clients, people,
  the owner's own project names). Always checked; no switch.

The hooks run the same checks mechanically (`scripts/lint_content.py`, word
lists in `config/rules.json`).

## Focus and positioning

Read them from the voice profile every time. The plugin's default focus is
AI for project managers and workflow automation for PMs, told from a delivery
seat. Whatever the focus, AI supports people's thinking; never imply that a
team, a PM or a role can be replaced (the `replace_people` switch).

## What the default switches block, anywhere public

Post, first comment, poll, article and visual text:

- `dates`: a specific month, weekday, year, or relative date ("last week",
  "this year"), and any digit.
- `quantities`: any quantity in digits or words (counts, durations,
  percentages, money, team sizes) and the symbols % $ € £ ₹ ×. Use bullets,
  not numbered lists or "Step 1". Write "a named approver", not "one named
  approver".
- `banned_phrases`: AI-signature phrasing such as leverage, landscape,
  journey, deep dive, unlock, streamline, game changer, "it's not just X,
  it's Y", "That's the shift", "It was never X", certificate-share wording,
  "Agree?", "Thoughts?", "follow for more", plus the owner's
  `extra_banned_phrases`.
- `em_dash`: em dashes.
- `replace_people`: claims that AI replaces a team or a role.
- Always: names in `denylist.txt`. Describe the owner's own builds instead
  ("a Claude skill I built that drafts my weekly report and stops for my
  approval").

Timing words with no date are fine: recently, every sprint, now, soon.
Statistics and figures also need a source the reader can open; when the
`quantities` switch is on, leave them out altogether.

## Upstream defaults this overrides

The linkedin-skills bundle prefers odd-precision numbers, money hooks, time
anchors and "one number per post". When the `dates` or `quantities` switch is
on, pick hook shapes that work without a figure: contrast ("Most PMs don't
have a prompt problem"), an admitted wrong assumption, "the bottleneck moved",
a direct question, a practical rule.

## Rewriting a flagged line

| Flagged | Rewrite |
| --- | --- |
| "Five checks before go-live" | "The checks I run before go-live" |
| "In May I tried..." | "Recently I tried..." |
| "Saved 3 hours a week" | "Took the weekly report off my plate" |
| "Our client's Jira" | "A delivery team's Jira" |
| "<project name>'s gates" | "the gates in a delivery framework I built" |
| "Step 1, Step 2" | bullets |
| "30% fewer defects" | drop the figure, keep the pattern you saw |

## Every post also

- Ends with a practical first step or a genuine question about the reader's
  own work.
- Follows the voice profile's formatting (by default: one idea per line,
  plain text, no emoji) and the hashtag range in `profile.json`.
- Every factual claim has a source in the item's `## Sources`; a claim with
  no source is cut.
- Examples from the owner's work are de-identified unless the voice profile
  says otherwise.

When the rule check flags a word that is genuinely not a date or quantity
(a product name with a digit), the reviewer may add it to the item's
`allow:` line with a note. The owner sees every allowed word in the review
pack. The allow line never covers blocked names, em dashes or
replaces-people claims.
