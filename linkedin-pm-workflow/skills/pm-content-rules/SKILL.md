---
name: pm-content-rules
description: "Amar's LinkedIn content rules as a working checklist: AI-for-PM focus, delivery-leader positioning, no dates, quantities, statistics, company or client names or named builds, banned AI-signature phrasing, and how to rewrite a flagged line. Overrides upstream linkedin-skills defaults that call for numbers. Use before writing, reviewing or designing any public text."
---

# Amar's content rules

His voice profile (`<state>/voice-profile.md`, or
`/channel_private/linkedin/voice-profile.md` in a routine) is the source of
truth. This skill turns its hard rules into what a writer or reviewer checks,
and the hooks check the same rules mechanically (`config/rules.json`).

## Focus and positioning

- Lead pillars: AI for project managers, and workflow automation for PMs.
  Supporting pillars (skills and agents for PM work, delivery fundamentals,
  AWS automation) are always told from a PM's seat.
- Delivery leader first. Never an AI influencer, prompt engineer, tool
  reviewer, productivity or growth influencer.
- AI supports people's thinking. Never imply a team, a PM or a role can be
  replaced.

## Never, anywhere public (post, first comment, poll, article, visual text)

- A specific month, date, weekday, year, or relative date ("last week",
  "this year").
- Any quantity in digits or words: counts, durations, percentages, money,
  team sizes, versions. Use bullets, not numbered lists or "Step 1".
  Write "a named approver", not "one named approver".
- Statistics, data or time-saved figures.
- Employer, client, team or colleague names or stories. De-identified only.
- The names of his own builds. Describe them ("a Claude skill I built that
  drafts my weekly report and stops for my approval").
- AI-signature phrasing: leverage, landscape, journey, deep dive, unlock,
  streamline, game changer, "it's not just X, it's Y", "That's the shift",
  "It was never X" parallels, stacked triads, reveal bridges, em dashes.
- Certificate-share wording, "Agree?", "Thoughts?", "follow for more".

Timing words with no date are fine: recently, every sprint, now, soon.

## Upstream defaults this overrides

The linkedin-skills bundle prefers odd-precision numbers, money hooks, time
anchors and "one number per post". Those break his rules. Pick hook shapes
that work without a figure: contrast ("Most PMs don't have a prompt problem"),
admitted wrong assumption, "the bottleneck moved", a direct question, a
practical rule.

## Rewriting a flagged line

| Flagged | Rewrite |
| --- | --- |
| "Five checks before go-live" | "The checks I run before go-live" |
| "In May I tried..." | "Recently I tried..." |
| "Saved 3 hours a week" | "Took the weekly report off my plate" |
| "Our client's Jira" | "A delivery team's Jira" |
| "Keel's gates" | "the gates in a delivery framework I built" |
| "Step 1, Step 2" | bullets |
| "30% fewer defects" | drop the figure, keep the pattern you saw |

## Every post also

- Polite, to the point, ends with a practical first step or a genuine
  question about the reader's own work.
- One idea per line, plain text, no bold, no emoji, three to five hashtags.
- Every factual claim has a source in the item's `## Sources`; a claim with
  no source is cut.

When the rule check flags a word that is genuinely not a date or quantity
(a product name with a digit), the reviewer may add it to the item's
`allow:` line with a note. Amar sees every allowed word in the review pack.
