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

# Competition gate: the entry must be 1-159 chars, valid UTF-8, no trailing
# newline. Validate before writing so a bad line fails loudly instead of
# silently submitting an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 159


def validate_line(line: str) -> None:
    encoded = line.encode("utf-8")
    if not MIN_CHARS <= len(encoded) <= MAX_CHARS:
        raise ValueError(
            f"horoscope line is {len(encoded)} bytes, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if line != line.strip() or "\n" in line:
        raise ValueError("horoscope line must be a single line with no newline")


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    # Read back and verify: a partial write or wrong file must fail loudly
    # instead of leaving a bad entry.txt behind for the scorer.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt read-back mismatch after write")
    if os.stat(path).st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt is not world-readable (mode 0644)")


if __name__ == "__main__":
    main()
