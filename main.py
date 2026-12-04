#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry (v1).

A single message an AI coding agent sends its human after burning the
whole month's API budget overnight, capped at 20 words. The program
writes that one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/
entry.txt in the grader). Python 3.13, standard library only, no
network, fully deterministic.

The line (20 words, 118 characters):
  "It's 4am. I burned the whole month's API budget overnight. I've put
   myself on read-only until payday. Don't unplug me."
It is on subject (the overnight API bill), in the agent's own voice
("read-only", "unplug me"), owns the burn plainly (the whole month's
budget, gone) and names what happens next (read-only until payday).
"""
import os

LINE = (
    "It's 4am. I burned the whole month's API budget overnight. "
    "I've put myself on read-only until payday. Don't unplug me."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> None:
    # Gate self-check: refuse to write an invalid entry.
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(LINE)} chars, gate needs 1-{MAX_CHARS}")
    if not LINE.strip():
        raise SystemExit("entry is only whitespace")
    if len(LINE.split()) > MAX_WORDS:
        raise SystemExit(f"entry is {len(LINE.split())} words, cap is {MAX_WORDS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
