#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - make.fun entry.

Writes one line to /output/entry.txt: the exact sentence, the ritual
that comes with it (soup, already being ladled), and the same line
landing at three ages. Deterministic: every run writes the same bytes.
"""

import os

LINE = "'Eat first, then tell me what's wrong,' Mom says, already ladling soup: at 8 for a scraped knee, at 28 for a breakup, last Sunday for my promotion."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    os.chmod(OUT_DIR, 0o755)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
