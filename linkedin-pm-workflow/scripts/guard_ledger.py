#!/usr/bin/env python3
"""PreToolUse hook: agents can't write the approval ledger or loosen the rules.

Matched tools: Write, Edit, MultiEdit, NotebookEdit, Bash.

Blocked targets:
  approvals.jsonl                     only the approval hook writes it
  linkedin-pm-workflow/config/rules.json
  linkedin-pm-workflow/hooks/hooks.json
  denylist.txt (removing names)       an agent may add names, never edit or
                                      overwrite the file

Amar changes these files himself, outside an agent session.
"""
from __future__ import annotations

import json
import re
import sys

PROTECTED = re.compile(r"approvals\.jsonl|linkedin-pm-workflow/config/rules\.json|"
                       r"linkedin-pm-workflow/hooks/hooks\.json|(?:^|/)hooks\.json$")
DENYLIST = re.compile(r"(?:^|/)denylist\.txt$")
BASH_WRITE = re.compile(r"(?:>|>>|\btee\b|\bsed\s+-i|\bmv\b|\bcp\b|\brm\b|\btruncate\b|\bpython3?\b|"
                        r"\bperl\b|\bdd\b|\bln\b|\bchmod\b|\bawk\b.*>)")


def deny(reason: str) -> None:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": "[ledger guard] " + reason}}))


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    tool = event.get("tool_name", "")
    data = event.get("tool_input") or {}
    if tool == "Bash":
        cmd = data.get("command", "")
        if re.search(r"approvals\.jsonl|config/rules\.json|hooks/hooks\.json", cmd) and BASH_WRITE.search(cmd):
            deny("This command could change the approval ledger or the rule files. "
                 "Approvals come only from Amar typing 'approve <ITEM-ID>'.")
            return 0
        if re.search(r"denylist\.txt", cmd) and re.search(r"(?<!>)>(?!>)|\bsed\s+-i|\brm\b|\bmv\b|\btruncate\b", cmd):
            deny("Agents may append names to denylist.txt (>>) but not overwrite or remove it.")
        return 0
    path = str(data.get("file_path") or data.get("notebook_path") or "").replace("\\", "/")
    if PROTECTED.search(path):
        deny(f"{path} is protected. Approvals come only from Amar's own 'approve <ITEM-ID>' "
             "message, and the rule files are his to change.")
    elif DENYLIST.search(path) and tool != "Write":
        deny("Agents may not edit denylist.txt in place. Amar edits it himself.")
    elif DENYLIST.search(path) and tool == "Write":
        deny("Agents may not overwrite denylist.txt. Append a name with >> or ask Amar.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
