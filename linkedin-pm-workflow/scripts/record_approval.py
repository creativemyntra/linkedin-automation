#!/usr/bin/env python3
"""UserPromptSubmit hook: record Amar's approvals from his own typed message.

Only a prompt the user submits reaches this hook, so a line here is the one
mechanical proof that Amar approved something. Agents cannot write the
ledger (guard_ledger.py blocks it).

Recognised lines (anywhere in the prompt, one per line, case-insensitive):
    approve <ITEM-ID>          Gate B: the exact reviewed text of one item
    approve plan <YYYY-MM-DD>  Gate A: the week plan for that Monday
    revoke <ITEM-ID>           withdraw an item approval
    revoke plan <YYYY-MM-DD>

An item approval is recorded only when the item exists, its compliance review
passed on the current text, and the rule check passes now. The hash of the
text is stored, so any later edit voids the approval.

The hook never blocks the prompt; it adds a short note to the context so
Claude can tell Amar what was or wasn't recorded.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lint_content  # noqa: E402
import wf_state  # noqa: E402

LINE = re.compile(r"^\s*/?(approve|revoke)\s+(plan\s+)?([A-Za-z0-9._-]+)\s*\.?\s*$", re.I | re.M)


def review_ok(root: pathlib.Path, path: pathlib.Path, item_id: str, full_sha: str) -> tuple[bool, str]:
    review = path.parent.parent / "review" / f"{item_id}.json"
    if not review.is_file():
        return False, "no compliance review on file"
    try:
        data = json.loads(review.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return False, "compliance review file is not valid JSON"
    if data.get("verdict") != "pass":
        return False, f"compliance review verdict is {data.get('verdict')!r}"
    if data.get("full_sha") != full_sha:
        return False, "the text changed after the compliance review"
    return True, ""


def approve_item(root: pathlib.Path, item_id: str, session: str) -> str:
    path = wf_state.find_item(root, item_id)
    if not path:
        return f"NOT recorded: no item {item_id} in {root}"
    meta, body = wf_state.read_item(path)
    hashes = wf_state.item_hashes(body)
    ok, why = review_ok(root, path, path.stem, hashes["full_sha"])
    if not ok:
        return f"NOT recorded for {path.stem}: {why}. Run the compliance reviewer first."
    report = lint_content.lint_item(path, root)
    if not report["ok"]:
        return f"NOT recorded for {path.stem}: the rule check fails now.\n" + lint_content.format_report(report)
    if not report["denylist_found"]:
        return f"NOT recorded for {path.stem}: no denylist.txt in {root}, so names cannot be checked."
    wf_state.append_approval(root, {"action": "approve", "kind": "item", "id": path.stem,
                                    "type": meta.get("type", "post"), "session": session, **hashes})
    meta["status"] = "approved"
    meta["approved_sha"] = hashes["full_sha"][:16]
    wf_state.write_item(path, meta, body)
    note = f"Recorded Amar's approval of {path.stem} (text hash {hashes['post_sha'][:12]})."
    if report["allowed"]:
        note += " Words allowed past the date and quantity check: " + ", ".join(report["allowed"]) + "."
    return note


def approve_plan(root: pathlib.Path, week: str, session: str) -> str:
    plan = wf_state.plan_path(root, week)
    if not plan.is_file():
        return f"NOT recorded: no plan for the week of {week}"
    digest = wf_state.sha(plan.read_text(encoding="utf-8"))
    wf_state.append_approval(root, {"action": "approve", "kind": "plan", "id": f"plan-{week}",
                                    "post_sha": digest, "session": session})
    moved = []
    for path in sorted((root / "weeks" / week / "items").glob("*.md")):
        meta, body = wf_state.read_item(path)
        if meta.get("status") == "planned":
            meta["status"] = "plan-approved"
            wf_state.write_item(path, meta, body)
            moved.append(path.stem)
    return f"Recorded Amar's approval of the plan for {week}. Ready to draft: {', '.join(moved) or 'none'}."


def revoke(root: pathlib.Path, target: str, is_plan: bool, session: str) -> str:
    item_id = f"plan-{target}" if is_plan else target
    wf_state.append_approval(root, {"action": "revoke", "id": item_id, "session": session})
    if not is_plan:
        path = wf_state.find_item(root, target)
        if path:
            meta, body = wf_state.read_item(path)
            if meta.get("status") == "approved":
                meta["status"] = "reviewed"
                wf_state.write_item(path, meta, body)
    return f"Recorded Amar's withdrawal of {item_id}."


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    prompt = event.get("prompt") or ""
    matches = LINE.findall(prompt)
    if not matches:
        return 0
    root = wf_state.state_dir(event.get("cwd"))
    session = event.get("session_id", "")
    notes = []
    for verb, plan_word, target in matches:
        if verb.lower() == "revoke":
            notes.append(revoke(root, target, bool(plan_word), session))
        elif plan_word:
            notes.append(approve_plan(root, target, session))
        else:
            notes.append(approve_item(root, target, session))
    out = {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                  "additionalContext": "[approval hook] " + "\n".join(notes)}}
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
