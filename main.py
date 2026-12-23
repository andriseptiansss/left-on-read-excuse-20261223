#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Writes one sentence (1-240 characters) to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
"""
import os
from pathlib import Path

LINE = (
    "sorry, i read it with chicken hands at 6:15, tapped it open "
    "with my knuckle, and then washed up and ate dinner like that "
    "counted as replying"
)


def main() -> None:
    if not 1 <= len(LINE) <= 240 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-240")
    if "\n" in LINE:
        raise SystemExit("entry has to stay one line")
    if "http" in LINE or "@" in LINE:
        raise SystemExit("no links or handles allowed")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
