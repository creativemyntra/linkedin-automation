# Featured + continuation plan (Amar Nath Singh) — v2

Rule for this plan: you are still employed, so no company or client stories.
Everything below is built from posts you already published, plus general practice.

## 1. Featured section (from existing posts, no new writing)

| Slot | Existing post | Why | Impressions |
|---|---|---|---|
| 1 | Article: "Google I/O 2026 Showed Where AI Is Really Going" (Agentic Stack) | Your best performer; Agentic AI keyword | 1,109 |
| 2 | "AI Verification" post (not prompting, verification) | AI governance + regulated industries angle, fits TPM hiring | 301 |
| 3 | "The value isn't in prompting. It's in designing better workflows" (Claude Code) | Agentic workflows, guardrails, orchestration | 372 |
| alt | "AI made planning more important" | Matches your About hook word for word | 222 |

Remove from Featured: the certificate posts (certs already show in Licenses).

Do NOT feature: "status reports 2 hours, 90% time saved" (488 imp). Your profile says 35%. A recruiter who sees both will ask which is true.

## 2. Continuation week (each post is a sequel to one you already wrote)

| Day (IST) | Continues | Format | Formula | Goal |
|---|---|---|---|---|
| Mon | commenting only, 10-15 comments | - | - | - |
| Tue 8:30 | AI Verification post | Text | F15 Explain-to-Kids (checklist) | Saves |
| Wed 8:30 | "Bottleneck moved" post | Text | F10 Contrarian | Comments |
| Thu 8:30 | "AI made planning more important" post | Document (1-page PDF) | F15 variant: template | Saves / reposts |
| Fri 9:00 | Google I/O article ("cost per completed task") | Poll | - | Comments |

If Tue or Wed beats ~400 impressions, swap it into Featured.

Hashtags: your past posts carry 10-20. Use 3-5 (e.g. #AIGovernance #TechnicalProgramManagement #AgenticAI).

---

## Tue · continues "AI Verification" (~1,050 chars)

A few months ago I wrote that the next big AI skill isn't prompting. It's verification.

This is the follow-up: what verification looks like inside a delivery plan that ships LLM or RAG output.

1. Source check: every answer can point to the document it came from
2. Access check: retrieval only returns what that user is allowed to see
3. Eval set: a fixed list of real questions with expected answers, rerun on every prompt or model change
4. Human sign-off: a named owner approves anything client-facing
5. Audit trail: prompt, model version, sources and approver are logged
6. Rollback: the feature can be switched off without a release

None of this is new. It's release gates, QA and change control, applied to a system that can be confidently wrong.

In regulated work this list isn't extra process. It's what makes the feature shippable.

Which of these six gets skipped most often in your team?

#AIGovernance #GenerativeAI #RAG #TechnicalProgramManagement

## Wed · continues "the bottleneck moved" (~950 chars)

Earlier this year I wrote that AI coding tools didn't make shipping faster. They moved the bottleneck.

Code got cheap. Review, testing, approvals and deployment didn't.

So if I planned an AI-assisted delivery today, I'd budget the downstream first:
• Review capacity: more code means more review hours, not fewer
• Test ownership: AI drafts test cases, a person still owns coverage
• Definition of done: "AI-generated parts reviewed by a named person"
• Security scans inside the pipeline, not after it
• Release cadence: if output doubles and releases don't, the backlog just moves to staging

Velocity charts will look great. Lead time is the number to watch.

Typing speed was never the constraint. Coordination was.

Where did the bottleneck land in your team after AI tools arrived?

#AgenticAI #SoftwareDelivery #TechnicalProgramManagement

## Thu · continues "AI made planning more important" (post + 1-page PDF)

I wrote that AI made planning more important, not less.

Here's the part of planning I now change for every LLM or RAG project: the RAID log.

Classic RAID was built for software that does the same thing twice. AI features don't. 4 rows I add:

Risk: answers drift when the model or prompt changes. Owner + eval rerun before each release.
Assumption: the knowledge base is current, and users may see every document it returns.
Issue: the eval questions don't look like real user questions.
Dependency: security and data-residency review of the model provider, booked before build.

One-page template attached. Save it for your next AI kickoff.

#RAIDLog #AIGovernance #ProjectManagement #LLM

PDF: one table, columns Type / Item / Owner / Trigger / Check, the 4 rows + 2 blank rows.

## Fri · continues the Google I/O article (poll)

Text: In my Google I/O piece I suggested "cost per completed task" may become the key AI metric. Testing that.
Question: Which metric will matter most for enterprise AI agents in 2027?
Options: Cost per completed task · Accuracy on an eval set · Time saved per user · Errors caught by human review

---

# v3 — Trend-led plan (researched 8 Dec 2026)

Each trend is tied to one of your keywords and one post you've already written, so every post reads as your next point, not a news repost. No employer stories.

| Trend (Dec 2026) | Your keyword | Builds on your post |
|---|---|---|
| Agents stuck in pilot: most firms experimenting, under 1 in 4 scaled to production | Agentic AI delivery | "The bottleneck moved" |
| Agent identity + security (Salesforce agent identity 3 Dec, Akamai agent security) | Regulated / SOC 2 | "AI Verification" |
| EU AI Act Digital Omnibus: high-risk duties moved to Dec 2027 / Aug 2028; GenAI marking transition ended 2 Dec 2026 | AI governance, compliance | "AI Verification" |
| Agent pricing: buyers pushing back on usage billing, moving to enterprise licences | Program budgets | Google I/O article ("cost per completed task") |
| TPM hiring: governance, human-in-the-loop, launch-readiness gating named as AI-TPM skills | TPM | "AI made planning more important" |

## Week of 14 Dec (IST)

| Day | Time | Trend | Format | Formula | Hook (first line) | Goal |
|---|---|---|---|---|---|---|
| Mon | - | commenting: agent-security + AI Act posts | - | - | - | - |
| Tue | 8:30 | Pilot-to-production gap | Text | F10 Contrarian | "Most AI agents aren't failing. They're stuck in pilot, and the model isn't the reason." | Comments |
| Wed | 8:30 | Agent identity | Text | F15 Explain-to-Kids | "If an AI agent can change a record, it needs what a new hire gets: an ID, limited access, a manager and an exit process." | Saves |
| Thu | 8:30 | EU AI Act delay | Document (1-page timeline) | F18 False-Binary Dissolve | "The EU just gave high-risk AI one more year. That's not a delay. That's a program plan." | Saves / reposts |
| Fri | 9:00 | Agent pricing | Poll | - | "Usage billing or enterprise licence: how should AI agents be priced?" | Comments |

Check: Authority 3, Community 1, Narrative 0 (gap: if you want one, use the Flash 2008 to TPM 2026 career post, it's about you, not your employer). Formulas not repeated. Goals spread.

Before posting Thu: confirm the AI Act dates against the official EU text (Regulation (EU) 2026/1744). The sources found were secondary.
