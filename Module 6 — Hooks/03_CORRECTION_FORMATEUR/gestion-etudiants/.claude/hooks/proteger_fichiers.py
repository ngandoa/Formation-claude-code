#!/usr/bin/env python3
"""PreToolUse: block editing protected paths. Reads Claude's event JSON from stdin."""
import json
import sys
from pathlib import Path

PROTECTED_NAMES = {".env", ".env.local", "id_rsa", "id_ed25519"}
PROTECTED_PARTS = {"secrets", ".git"}


def protected(filename: str) -> bool:
    if not filename or not isinstance(filename, str):
        return False
    # Normalize both Windows and POSIX separators, and deny parent traversal.
    parts = [part.lower() for part in filename.replace("\\", "/").split("/") if part]
    if ".." in parts:
        return True
    return any(part in PROTECTED_PARTS for part in parts) or (bool(parts) and parts[-1] in PROTECTED_NAMES)


def main() -> int:
    try:
        event = json.load(sys.stdin)
        if not isinstance(event, dict):
            raise ValueError("Not a JSON object")
    except (ValueError, json.JSONDecodeError):
        print("Hook: invalid JSON; action blocked for safety.", file=sys.stderr)
        return 2
    tool_input = event.get("tool_input") or {}
    filename = tool_input.get("file_path", "") if isinstance(tool_input, dict) else ""
    if protected(filename):
        print(f"Hook: modification refused for protected path: {filename}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
