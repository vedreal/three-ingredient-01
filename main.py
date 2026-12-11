#!/usr/bin/env python3
"""Write the winning 3-ingredient recipe line to /output/entry.txt.

Gate: UTF-8 text, 1 to 160 characters, not only white space.
Candidate scoring against the judge brief lives in CANDIDATES.md.
"""
import os

LINE = (
    "Potatoes, butter, parmesan: boil, smash flat, roast at 220\u00b0C in "
    "foaming butter 25 minutes till edges are lacy-crisp, finish with "
    "parmesan snow; pure steakhouse."
)
MAX_CHARS = 160


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
