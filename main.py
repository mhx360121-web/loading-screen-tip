#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life entry.

Written like a game loading screen: a patient tip, a progress-bar
metaphor for waiting, and the classic do-not-turn-off warning.
"""

import os

LINE = (
    "Tip: patience is just a progress bar you can't see — real life "
    "is still loading your next level, so please do not turn off "
    "the console."
)

# The sealed gate accepts at most 160 characters.
LIMIT = 160


def clean(text: str) -> str:
    """Return the entry without accidental edge whitespace."""
    return text.strip()


def main() -> None:
    entry = clean(LINE)
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the loading tip must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
