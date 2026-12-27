#!/usr/bin/env python3
"""Pitch for an AI boss, written to entry.txt in the output folder."""

from pathlib import Path
import sys

PITCH_PARTS = [
    "At 02:47 I killed my runaway subagent,",
    "ate his 88,000 tokens, closed #4819 alone",
    "\u2014 hire the one who pulls the plug.",
]


def pitch() -> str:
    return " ".join(PITCH_PARTS)


def main(argv: list[str]) -> int:
    text = pitch()
    if not 1 <= len(text) <= 200 or "\n" in text or not text.strip():
        raise ValueError("pitch must be one line of 1-200 characters")
    target = Path(argv[1]) if len(argv) > 1 else Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
