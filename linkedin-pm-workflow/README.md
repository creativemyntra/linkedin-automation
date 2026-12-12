# linkedin-pm-workflow

A Claude Code plugin that runs Amar's LinkedIn work as a workflow: one agent
per stage, skills that hold the method, and hooks that enforce the rules and
the approval step. Focus: AI for project managers and workflow automation for
PMs. Design and gap audit: [docs/DESIGN.md](docs/DESIGN.md).

## What it does

- Research: `release-watcher` and `trend-scout` find the week's anchor story
  and upcoming releases from primary sources.
- Plan: `content-strategist` turns them into three slots (anchor, upcoming or
  pillar, pillar) and stops for `approve plan <monday>`.
- Make: `post-writer`, `longform-writer` and `visual-designer` write the posts,
  polls, articles or ebooks and render the visual.
- Review: `compliance-reviewer` checks rules and facts and builds the review
  pack, then stops for `approve <ITEM-ID>`.
- Publish: `publisher` schedules approved items in Publora, or hands polls,
  articles, carousels and ebooks to Amar to post by hand.
- Learn: `reach-analyst` logs results and proposes learnings for Amar to agree.

## Hooks

- Nothing is scheduled or published unless Amar approved that exact text.
  Editing it afterwards voids the approval.
- Every item an agent writes is checked for dates, weekdays, quantities,
  digits, %, currency, listed names, banned phrases and "replaces the team"
  claims.
- Agents can't write the approval ledger, the rules or the hook file.

## Set up

```
claude --plugin-dir ./linkedin-pm-workflow
python3 -I linkedin-pm-workflow/scripts/state_cli.py init
```

Then add the names that must never appear (employer, clients, colleagues, his
own build names), one per line, to `linkedin-state/denylist.txt`. That file is
local and gitignored. Publishing stays blocked until it exists.

The state folder is `./linkedin-state`, or `LINKEDIN_STATE_DIR` if set.

Visuals need the graphics skills in `creative-skills/` (separate pull request).

## Daily use

- `/weekly-cycle` runs the stages that are due and stops at each gate.
- `/lw-status` shows what waits on Amar.
- Type `approve plan <monday>`, `approve <ITEM-ID>` or `revoke <ITEM-ID>`.

## Tests

```
python3 -m unittest discover -s linkedin-pm-workflow/tests
```

Tests use sample text in a temporary folder, never real posts.

## Limits

Hooks run only in Claude Code with this plugin installed. Scheduled routines
and the claude.ai chat don't load it, so there the rules rely on prompts.
