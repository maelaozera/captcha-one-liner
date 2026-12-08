#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner -- make.fun entry.

The program writes a single line -- one sentence spoken by a CAPTCHA
challenge to the human trying to prove they are not a robot -- to
/output/entry.txt.
"""

import os

# The line itself: the CAPTCHA has watched how fast the human clicked,
# and turns that observation into a suspicion with a real sting.
LINE = (
    "You clicked 'I'm not a robot' before the page even finished loading. "
    "Either you're a robot, or you're the kind of human who signs "
    "contracts without reading them."
)


def main() -> None:
    """Write the one-liner to the output file."""
    # The gate requires 1 to 200 characters of UTF-8 text, so refuse
    # to write anything that would fail it instead of failing silently.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(LINE)
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
