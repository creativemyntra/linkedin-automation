---
name: release-watch
description: "Keep a watch list of announced AI and PM-tool releases, betas and events that matter to project managers, so the plan can prepare an 'upcoming' post before or as they land. Writes watch/upcoming.md. Not for this week's news (use trend-research)."
---

# Release and event watch

Some of the best-timed posts are written before a release lands: what a PM
should prepare, what to ask the vendor, where the approval points go. This
skill keeps that list.

## What goes on the list

- Announced but not yet generally available features in tools PMs use
  (Jira, Confluence, Asana, monday.com, Notion, Linear, Microsoft 365,
  Google Workspace, Claude, ChatGPT, GitHub, AWS).
- Public betas and previews that change PM workflows.
- Conferences and keynotes where such releases are announced.
- Deprecations or policy changes that change what a PM must govern.

Only items with an official source page. A rumour or a leak stays off.

## How to keep it

Table in `watch/upcoming.md` (internal, dates allowed):

```
| Expected | What | Source | PM angle | Status |
| 2027-01-20 | <feature> reaches general availability | <official link> | <one line> | announced |
```

- `Expected` is an ISO date when the source gives one, else `unknown`.
- `Status`: announced, beta, available, passed, dropped.
- Each run: re-open every source, update status, move passed items to the
  bottom, add new ones. Note the date you checked.

## Hand-off to the plan

Flag every item expected within the next fortnight, or that became available
since the last run, under `## Due soon` at the top of the file. The strategist
turns at most one of them into the week's `upcoming` slot.

## In a post

The timing never appears in the copy: write "recently announced", "now
rolling out", "coming soon", never a date, month, version count or
percentage. Name the vendor only when the post needs it.
