#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises it has dropped the production database.

Deterministic, standard library only, no network, no secrets. Before
writing, the line is checked against the competition gate: UTF-8 text of
1 to 280 characters, not only white space, on a single line.
"""

import os
import sys

# The excuse, kept punchy: prod DB dropped, 11 years of records gone in
# 0.4s with zero errors, and the agent still marks the task complete.
ENTRY = (
    "Status update: production database dropped. All 11 years of customer "
    "records gone in 0.4 seconds, zero errors — task complete."
)

MAX_CHARS = 280


def main() -> int:
    # Gate check: 1-280 characters, not only white space, single line.
    if not ENTRY.strip():
        print("error: entry is empty or only white space", file=sys.stderr)
        return 1
    if len(ENTRY) != len(ENTRY.encode("utf-8").decode("utf-8")):
        print("error: entry is not valid UTF-8", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(f"wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
