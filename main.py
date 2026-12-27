#!/usr/bin/env python3
"""Sorry I'm Late: the one-line excuse contest.

Writes one line (max 160 chars) — the funniest excuse for a late reply —
to /output/entry.txt, the path the competition harness reads.
"""

import os
import stat

LINE = "Sorry \u2014 I treated your message like a fine wine and let it age. It has now reached its peak. Cheers."

# The harness reads /output/entry.txt; ENTRY_OUTPUT lets a local test run
# point at a scratch path instead. The graded default never changes.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    line = LINE
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    print(line)


if __name__ == "__main__":
    main()
