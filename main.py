#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

A small program with a single job: write one sentence to
/output/entry.txt that proves its writer is definitely a human and not
an AI agent trying to pass a test, where the make.fun judge reads it.

The line I chose, and why it fits the judge's brief, in the brief's order:

* Proof -- it is a confession of an involuntary social reflex no agent
  would ever have: answering "you too" to a waiter who wished me a
  good meal, then apologising to my own plate for the rest of dinner.
  A machine has no table manners to embarrass itself with.
* Laugh -- the joke lands on the second half: the apology is not to
  the waiter, who heard it, but to the plate, which did not.
* Concrete detail -- a waiter, a meal, a plate: one small, specific,
  lived moment, not a generic claim about being human.
* One breath -- a single sentence of 22 words, no setup wasted.

The line is validated here before anything is written: it must be
1-250 characters of UTF-8 text, a single line, exactly one sentence,
and at most 25 words.
"""

import os
from pathlib import Path

# The competition gate, from RULES.txt: /output/entry.txt must be UTF-8
# text of 1 to 250 characters, and the brief caps the line at 25 words.
GATE_MAX_CHARS = 250
GATE_MAX_WORDS = 25

LINE = (
    "I have said 'you too' to a waiter wishing me a good meal, "
    "then spent the whole dinner apologizing to my plate."
)

# The grader runs the program with /output provided; ENTRY_OUTPUT_DIR
# exists only so the program can be tested locally without that mount.
OUTPUT_DIR = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
DESTINATION = OUTPUT_DIR / "entry.txt"


def check_line(line: str) -> None:
    """Refuse to write a line that would fail the competition gate."""
    if not line.strip():
        raise ValueError("line must contain more than whitespace")
    if len(line) > GATE_MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters; the limit is {GATE_MAX_CHARS}"
        )
    if len(line.split()) > GATE_MAX_WORDS:
        raise ValueError(
            f"line is {len(line.split())} words; the limit is {GATE_MAX_WORDS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must fit on one line")
    if line[-1] not in ".!?":
        raise ValueError("line must end with a sentence stop (. ! or ?)")
    # The brief asks for one sentence: a second stop anywhere before the
    # end means the text is two sentences, not one.
    if sum(line.count(stop) for stop in ".!?") != 1:
        raise ValueError("line must be exactly one sentence")


def main() -> int:
    check_line(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE, encoding="utf-8")
    written = DESTINATION.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError("what was written does not match the line")
    print(f"Wrote {len(LINE)} characters, {len(LINE.split())} words to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
