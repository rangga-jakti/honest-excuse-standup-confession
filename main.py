#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline.

The confession is arithmetic with one frame: waiting to feel ready,
ready arriving at 11:47 p.m. wearing panic, then the honest split
of 12 percent done and 88 percent adrenaline. The numbers add up,
and zero excuses left lands last as the payoff.
"""

import os
from pathlib import Path

LINE = (
    "I kept waiting to feel ready, and ready arrived at 11:47 p.m. "
    "wearing panic, so the honest report is 12% done, 88% adrenaline, "
    "zero excuses left."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 120 <= len(line.encode("utf-8")) <= 185, "target length"
    assert len(line) <= 280, "the gate allows at most 280 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # One frame, then the numbers that drive the joke.
    assert line.startswith("I kept waiting to feel ready"), "scene first"
    assert "11:47 p.m. wearing panic" in line, "the specific start time"
    assert "12% done, 88% adrenaline" in line, "the honest split"
    # The confession is the payoff, so it lands last.
    assert line.endswith("zero excuses left."), "payoff last"
    assert len(line.encode("utf-8")) == 145, "final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
