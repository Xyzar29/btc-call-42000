#!/usr/bin/env python3
"""Call the Bitcoin number: one price call for 00:00 UTC, 8 December 2026.

The call is a fixed text, written from the live market read on 6 December
2026: Bitcoin traded near $43,100 after a 27.5% slide in a week, Fear &
Greed sat at 8, and the $42,000 level had been defended three times --
the 4 December crash low and twice more on 6 December. The program takes
no input and needs no network: it writes the call to the output directory
the grader mounts.
"""

import os

ENTRY = (
    "$42,000 at 00:00 UTC on 8 December 2026: Bitcoin holds the $42,000 "
    "floor it has now defended three times \u2014 the 4 December crash low "
    "and twice on 6 December \u2014 after a 27.5% weekly slide left Fear "
    "& Greed at 8."
)


def main() -> int:
    # The gate accepts 1 to 280 characters of UTF-8 text; refuse to write
    # anything outside it rather than ship an entry the gate rejects.
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry is {len(ENTRY)} characters, outside 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
