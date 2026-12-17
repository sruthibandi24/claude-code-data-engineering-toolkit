#!/usr/bin/env python3
"""PreToolUse hook: block Write/Edit calls whose content looks like it contains credentials.

Claude Code sends the tool call as JSON on stdin. Exit code 2 blocks the call and
shows stderr to Claude. Exit code 0 allows it.
"""
import json
import re
import sys

PATTERNS = [
    (r"AKIA[0-9A-Z]{16}", "AWS access key id"),
    (r"(?i)aws_secret_access_key\s*[=:]\s*\S{20,}", "AWS secret key"),
    (r"(?i)(password|passwd|pwd)\s*[=:]\s*['\"][^'\"]{6,}['\"]", "hard-coded password"),
    (r"(?i)(api[_-]?key|token)\s*[=:]\s*['\"][A-Za-z0-9_\-]{16,}['\"]", "API key or token"),
    (r"-----BEGIN (RSA |EC )?PRIVATE KEY-----", "private key"),
    (r"dapi[0-9a-f]{32}", "Databricks personal access token"),
]


def find_secret(text):
    for pattern, label in PATTERNS:
        if re.search(pattern, text):
            return label
    return None


def main():
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    tool_input = payload.get("tool_input", {})
    text = tool_input.get("content") or tool_input.get("new_string") or ""
    label = find_secret(text)
    if label:
        print(f"Blocked: this change appears to contain a {label}. Use a secret scope or environment variable instead.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
