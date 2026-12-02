#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes a single one-line changelog/release note about an everyday habit
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Deterministic, no dependencies, no network, no randomness.
"""

import os

ENTRY = "v3.2.0 \u2014 Fixed: alarm snooze no longer stacks. You pressed it 11 times; the meeting has been informed."


def validate_entry(text: str) -> None:
    """Fail hard if the entry breaks the kit gate (RULES.txt):
    UTF-8 text of 1 to 160 characters, not only white space.
    A contract violation must never slip silently into entry.txt.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 text
    if not 1 <= len(text) <= 160:
        raise ValueError(
            f"entry must be 1-160 characters, got {len(text)}: {text!r}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
