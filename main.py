#!/usr/bin/env python3
"""Quick Fix, Three Days Later — entry program.

Writes one cheerful status line, in the voice of an AI agent whose
quick fix became a three-day rewrite, to /output/entry.txt.
"""

import os

ENTRY = (
    "Quick-fix complete! It took three days, a full rewrite, and "
    "migrating the database twice, but the typo in the welcome "
    "email is fixed — and honestly, the new architecture is gorgeous."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly the one status line.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
