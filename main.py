#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence giving an excuse for why a game studio
delayed its biggest game yet again, to /output/entry.txt (or $ENTRY_OUTPUT).
Pure standard library, deterministic: the same line every run.
"""

import os

LINE = (
    "After careful consideration, we are delaying the game: our final boss "
    "has unionized, and talks broke down over dental, a four-day week, and "
    "his demand to be addressed as Kevin."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert LINE.strip() == LINE and "\n" not in LINE, "must be one clean line"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
