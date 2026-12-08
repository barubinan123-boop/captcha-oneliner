#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes a single line — the funniest thing a CAPTCHA challenge could say
to a human trying to prove they are not a robot — to /output/entry.txt.

Deterministic, no network, no files read outside this repository.
"""

import os

ENTRY = (
    "Kevin, I have watched you fail this test 7 times since March. "
    "Your own mother passed it in 4 seconds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
