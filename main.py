#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes a single line of first-day advice (at most 140 characters)
to entry.txt in the grader output directory.
"""

import os
import sys

ADVICE = (
    "Say your plan before you act: on day one, a wrong turn caught early "
    "costs a sentence, caught late costs the whole job."
)


def main() -> int:
    if len(ADVICE) > 140:
        print("advice exceeds 140 characters", file=sys.stderr)
        return 1
    if "\n" in ADVICE:
        print("advice must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")
    print(ADVICE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
