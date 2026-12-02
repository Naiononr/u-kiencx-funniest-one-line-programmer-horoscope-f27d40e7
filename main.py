#!/usr/bin/env python3
"""Write one fixed one-line programmer horoscope to /output/entry.txt.

Standard library only, deterministic, no network, no randomness.
The line is a fixed string: the output is byte-identical on every run.
"""

import os

LINE = (
    "This week, the stars predict your 'quick five-minute fix' will "
    "outlive your employment, your team, and the company."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
