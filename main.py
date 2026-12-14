#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner about daily life with AI assistants
to /output/entry.txt. The gate requires 1-140 characters of UTF-8 text,
so the line is kept short, tight, and exactly one line.
"""

import os

LINE = "I asked my AI to summarise my inbox. It summarised 400 emails into one sentence: 'You are behind on everything.'"


def main() -> None:
    # Gate guard: one line, 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    entry = "/output/entry.txt"
    with open(entry, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads entry.txt as another user (uid 65534): a plain
    # open() on this VM leaves mode 0660, so set it readable explicitly.
    # Never chmod /output itself (EPERM as that user).
    os.chmod(entry, 0o644)
    # Read-back: confirm what landed on disk is exactly the line (plus
    # trailing newline), not a partial or empty write, before we exit.
    with open(entry, "r", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt content mismatch after write"


if __name__ == "__main__":
    main()
