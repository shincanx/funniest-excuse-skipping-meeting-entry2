#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting -- entry 2.

Writes one line, the funniest excuse for skipping a meeting, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

LINE = "Sorry, my smart lock has decided I don't live here anymore, and it's winning the argument."


def main():
    # Gate (RULES.txt): entry.txt must be UTF-8 text of 1-140 characters,
    # not only whitespace, on a single line. Fail loudly instead of
    # shipping an invalid entry.
    assert "\n" not in LINE, "entry must be a single line"
    n = len(LINE.encode("utf-8"))
    assert 1 <= n <= 140 and LINE.strip(), "entry must be 1-140 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
