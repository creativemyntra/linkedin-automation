# LinkedIn PM workflow: design

Owner: Amar. Status: proposed, for review in this branch's pull request.

## Why this exists

The LinkedIn work started with posts and visuals before the workflow was
settled. Trend research only ran as a side step of the weekly plan, the rules
lived in prose, and approval was a convention in chat. The result drifted from
the goal: AI for project managers and workflow automation for PMs, told by a
delivery leader. This plugin makes the workflow the product: each stage is an
agent with one job, the skills hold the method, and hooks enforce the rules
and the approval step mechanically.

## Gap audit (original goals against what existed)

| Goal | What existed | Gap | Fixed by |
| --- | --- | --- | --- |
| Research and latest trend checks | Ad hoc web searches inside the weekly-plan routine | No source list, no scoring against the PM focus, no record of what was checked | `trend-scout` agent, `trend-research` skill, `research.md` with scores and sources |
| A main trending post each week | None | No fixed slot for the week's biggest AI-for-PM story | `anchor` slot, required by the strategist's handoff check |
| Upcoming updates | None | Nothing watched announced releases or events | `release-watcher` agent, `release-watch` skill, `upcoming` slot |
| Post writing | linkedin-skills post writer, voice profile | Upstream defaults favour numbers and dated hooks that break his rules | `pm-content-rules` skill overrides; lint hook on every draft |
| Polls | None | No format; Publora can't post polls | `poll-builder` skill, manual channel |
| Articles | None | No workflow | `longform-outline` skill, `longform-writer` agent |
| Ebooks | Ebook designer in the graphics PR (not merged) | No writing step feeding it | `longform-writer` writes chapters and the designer spec |
| Visuals | Graphics PR skills plus an earlier design skill, copies out of sync | No place in a pipeline | `visual-designer` agent uses the graphics PR renderer, nothing duplicated |
| Rules (no dates, quantities, names, builds) | Prose in the voice profile; visual QA only | Nothing checked post text | `lint_content.py` with `config/rules.json`, run by hooks and agents |
| Approval before anything goes live | Chat convention | Nothing blocked a schedule call | Approval hook plus publish guard, hash-matched to the exact text |
| Scheduled posts | Publora connector (LinkedIn not yet connected) | No link between approval and the schedule call | `publisher` agent, guarded tools only |
| Learning loop | Empty learnings and post log | No process, no impressions source | `reach-analyst` agent, `reach-review` skill, Gate C |
| One source of truth | Memory, shared folder and repo copies | Copies already disagree | One state folder; memory mirrors it for routines |

## Stages and agents

| Stage | Agent | Reads | Writes | Ends at |
| --- | --- | --- | --- | --- |
| Look back | `reach-analyst` | published items, Apify engagement, impressions Amar gives | `post-log.md`, proposed `learnings.md` lines | Gate C (Amar agrees a learning) |
| Watch | `release-watcher` | official roadmaps, changelogs, event pages | `watch/upcoming.md` with Due soon | |
| Scan | `trend-scout` | primary sources, top LinkedIn posts (format only) | `weeks/<monday>/research.md` | |
| Plan | `content-strategist` | research, watch, learnings | `plan.md`, one item file per slot (`planned`) | Gate A: `approve plan <monday>` |
| Write | `post-writer`, `longform-writer` | approved plan, voice profile, story bank | public sections of items (`drafted`) | |
| Design | `visual-designer` | `## Visual text` | rendered visual, spec (`designed`) | |
| Review | `compliance-reviewer` | items, sources | `review/<ID>.json` (`reviewed`), review pack | Gate B: `approve <ITEM-ID>` |
| Publish | `publisher` | approved items | Publora schedule (`scheduled`) or hand-off to Amar (`manual`) | |

The `weekly-cycle` command runs the stages that are due, in order, and stops
at each gate. Each agent runs `state_cli.py check <stage>` before it reports
done; a failed check stops the hand-off.

### Weekly slots

- Three posts a week (his choice).
- Slot one is always the `anchor`: the research anchor, from a PM's seat.
- One slot becomes `upcoming` when the watch has a due-soon item.
- The rest are `pillar` posts covering both lead pillars.
- Every other week a pillar slot may be a `poll`; a `longform` slot (article
  or ebook) only when a theme has already carried several posts.

## Skills

| Skill | Used by | Holds |
| --- | --- | --- |
| `workflow-state` | all agents | state layout, item format, statuses, gates, commands |
| `trend-research` | trend-scout | sources, queries, scoring, anchor choice, format reverse-engineering |
| `release-watch` | release-watcher | what goes on the watch list, table format, due-soon hand-off |
| `pm-content-rules` | strategist, writers, designer, reviewer | his hard rules as a checklist, rewrites for flagged lines, upstream overrides |
| `poll-builder` | strategist, post-writer | poll shape and limits, manual posting, follow-up |
| `longform-outline` | strategist, longform-writer | article and ebook method, hand-off to the ebook designer |
| `reach-review` | reach-analyst | data sources, post-log, learnings rule |

Reused, not copied: `linkedin-skills` post writer, humanizer, hook extractor,
content planner, engager analytics; the graphics PR's `creative-skills/`
(visual engine, metaphor image, explainer, carousel, ebook designer).

## Hooks

| Event | Script | What it enforces |
| --- | --- | --- |
| UserPromptSubmit | `record_approval.py` | Records an approval only from Amar's own typed line (`approve <ID>`, `approve plan <monday>`, `revoke ...`). An item approval needs a passing review of the current text and a clean rule check; the text hash is stored. |
| PreToolUse (Publora, LinkedIn tools, Bash) | `guard_publish.py` | Scheduling, publishing, comments and reshares pass only when the exact text and first comment match an active approval. Plain drafts pass if the rule check is clean. Every other write (reactions, deletes, company tools) is blocked. Shell posting scripts and direct API calls are blocked. Fails closed, including when the denylist is missing. |
| PreToolUse (Write, Edit, Bash) | `guard_ledger.py` | Agents can't write the approval ledger, the rule file or the hook file, and can only append names to the denylist. |
| PostToolUse (Write, Edit) | `lint_hook.py` | Every item an agent writes is rule-checked; errors go back to the agent. Drafting before Gate A is flagged. Editing an approved item voids the approval and resets it to `drafted`. |
| SessionStart | `state_cli.py summary` | Shows what waits at each gate and what is due on the watch list. |

### The rule check

`config/rules.json` holds the rules as data: months, weekdays, relative dates,
quantity words and phrases, digits, %, currency, banned AI-signature phrases,
"replaces the team" claims, em dashes, length limits and the hashtag range.
Names of his employer, clients, colleagues and his own builds go in the local
`denylist.txt` in the state folder, never in the repo. An item can pass a word
that is truly not a date or quantity (a product version) through its `allow:`
line; the denylist and the em dash can't be allowed, and the review pack shows
Amar every allowed word.

## State and approvals

One folder, `LINKEDIN_STATE_DIR` or `./linkedin-state` (gitignored):
`weeks/<monday>/{research.md, plan.md, items/, review/, visuals/}`,
`watch/upcoming.md`, `approvals.jsonl`, `post-log.md`, `learnings.md`,
`voice-profile.md`, `story-bank.md`, `denylist.txt`.

Handoffs are by status, never by chat: an agent picks up only items at the
status its stage expects and leaves them at the next one. `state_cli.py
set-status` enforces the status table and refuses `approved`.

Approvals are a ledger of hashes. The approval hook writes one line per
approve or revoke with the hash of the post text, the first comment and all
public sections. The publish guard compares the tool call's text to those
hashes, so an edit after approval, by anyone, blocks the schedule until Amar
approves again.

## Routines and the chat

Routine sessions can't open files outside their session and don't load this
plugin, so hooks can't run there. They keep working from channel memory under
`/channel_private/linkedin/`, using the same relative paths (`weeks/<monday>/
plan.md` and so on), and they never publish. Proposed routine mapping:

| Routine | Becomes |
| --- | --- |
| Reach review (Mon) | `reach-analyst` steps, writing memory copies |
| Weekly plan (Mon) | `release-watcher` + `trend-scout` + `content-strategist`, stopping at Gate A in chat |
| Draft batch (Mon, approved plans only) | `post-writer` + `visual-designer` + `compliance-reviewer`, stopping at Gate B in chat |

A Claude Code session with this plugin and the state folder copies memory over
the folder, then does any approval and publishing, where the hooks apply.
Changing the routines is a separate step for Amar to approve.

## Coordination with the graphics PR

The graphics PR adds `creative-skills/` (renderer, icon set, QA that already
fails visuals with digits, dates and quantity words). This plugin doesn't copy
any of it: `visual-designer` calls that renderer by path and stops if the
folder isn't there. Merge the graphics PR first or together.

## Limits and what isn't verified

- Hooks run only where the plugin is installed in Claude Code. Routines and
  the claude.ai chat don't load it, so there the rules rely on the prompts.
- The rule check is lexical. It catches dates, quantities, listed names and
  listed phrases; it can't judge tone, positioning or whether a claim is true.
  The compliance reviewer and Amar still do that.
- Publora tool names differ between installs; the guard matches any MCP tool
  with "publora" or "linkedin" in its name and checks the final part.
- Not yet run live: a full agent cycle on a real week, the publish guard
  against a real Publora call (LinkedIn isn't connected in Publora yet), and
  routines using the memory layout.
