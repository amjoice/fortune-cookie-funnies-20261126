#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers.

Writes one fortune-cookie line for a software engineer to
/output/entry.txt. The fortune, tightened after sparring: you will
merge-conflict with yourself from three weeks ago. Past you was
confident.
"""

import os
import sys

FORTUNE = "You will merge-conflict with yourself from three weeks ago. Past you was confident."


def gate_ok(text: str) -> bool:
    """The gate: UTF-8 text of 1 to 120 characters, not only whitespace."""
    return bool(text.strip()) and 1 <= len(text) <= 120


def main() -> int:
    if not gate_ok(FORTUNE):
        print("fortune fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
