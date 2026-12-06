#!/usr/bin/env python3
"""Entry for "Your Job in 2027: The Sharpest Line".

Writes a single sharp line — a prediction/roast about what AI does to
a software developer's job by 2027 — to /output/entry.txt.

The line names the job (code review / pull requests) and lands the
twist in a single beat: the AI learned to code by reading the
developer's own work, so the developer's remaining job is
rubber-stamping its pull requests. No setup, no second sentence —
one line, one punch.
"""

from pathlib import Path

LINE = (
    "By 2027 my job is rubber-stamping pull requests "
    "from the AI that learned to code by reading mine."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
