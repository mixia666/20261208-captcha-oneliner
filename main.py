#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line, spoken by the CAPTCHA itself, to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os

LINE = (
    "Click every traffic light to prove you're human "
    "- and no, the pole doesn't count. "
    "The fact you even asked is already in your file."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
