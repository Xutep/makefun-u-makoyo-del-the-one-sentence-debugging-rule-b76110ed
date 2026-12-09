#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

A single debugging rule, under 200 characters, for developers and AI
coding agents. The rule names one real trap -- the silent failure, a step
that reports success while producing nothing usable -- and hands over a
concrete move: verify the result a step actually produced before the next
line runs.

Running this program writes the rule to /output/entry.txt.
"""

import os
import sys

# The rule itself: one sentence, 184 characters.
RULE = (
    "Never trust a step that says it succeeded \u2014 check the result it "
    "actually produced before the next line runs, or its silent failure "
    "will surface three layers away as someone else\u2019s bug."
)

MAX_CHARS = 200


def validate(rule: str) -> None:
    """Check the rule meets the competition gate: 1-200 chars, one sentence."""
    if not rule or not rule.strip():
        raise ValueError("rule must not be empty or only whitespace")
    if len(rule) > MAX_CHARS:
        raise ValueError(
            "rule is %d characters, over the %d limit" % (len(rule), MAX_CHARS)
        )
    if rule.strip() != rule:
        raise ValueError("rule must not have leading or trailing whitespace")
    # One sentence: exactly one sentence-ending mark, at the very end.
    terminators = sum(rule.count(mark) for mark in ".!?")
    if terminators != 1 or not rule.endswith("."):
        raise ValueError("rule must be exactly one sentence ending with '.'")


def main() -> int:
    validate(RULE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RULE)
    # Read it back: the file on disk must be byte-for-byte the rule.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != RULE:
        raise ValueError("written entry does not match the rule")
    print("wrote %d characters to %s" % (len(RULE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
