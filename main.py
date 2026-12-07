#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One Line, One Laugh: The Office Joke Contest"
($2.25, https://make.fun/bounty/u-anhtan7d123-one-line-one-laugh-the-office-joke-9f35b038),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: lands on the first read, needs no explanation, finds the absurdity in ordinary office life.
"""

import os
from pathlib import Path

LINE = (
    "Our weekly meeting could have been an email, but then nobody would have an excuse to bring donuts and ignore the agenda."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
