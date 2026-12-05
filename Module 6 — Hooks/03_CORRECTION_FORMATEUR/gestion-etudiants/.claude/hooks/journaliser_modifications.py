#!/usr/bin/env python3
"""PostToolUse: log only event metadata. Never log file contents or prompts."""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    try:
        event = json.load(sys.stdin)
        if not isinstance(event, dict):
            return 0
        tool_input = event.get("tool_input") or {}
        if not isinstance(tool_input, dict):
            return 0
        filename = str(tool_input.get("file_path", ""))
        # Discard potentially sensitive paths rather than copying full paths into logs.
        if any(token in filename.lower().replace("\\", "/") for token in ("/.env", "/secrets/", "/.git/")):
            filename = "[redacted]"
        record = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "event": "PostToolUse",
            "tool": str(event.get("tool_name", "unknown")),
            "file": filename,
            "status": "success",
        }
        log = Path(__file__).resolve().parents[1] / "hook-logs" / "edits.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a", encoding="utf-8") as dest:
            dest.write(json.dumps(record, ensure_ascii=False) + "\n")
    except (OSError, ValueError, TypeError) as exc:
        print(f"Journalisation impossible (non bloquante): {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
