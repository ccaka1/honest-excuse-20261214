#!/usr/bin/env python3
"""Status-Meeting Finished.

A one-line entry for make.fun's "The Honest Excuse": the excuse
a person gives their boss for missing a deadline, honest in a
way that is slightly too honest to be safe and still funny
rather than a complaint. The gate accepts UTF-8 text of 1 to
280 characters. Standard library only, deterministic: the
program writes the line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when run outside the grader).

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# The sealed scorer's gate: 1 to 280 characters of UTF-8 text.
MAX_CHARS = 280

# The excuse: a specific, small confession anyone who has sat
# through a status meeting recognises. Tuesday's work went on
# making the job look finished for the update; the rest of the
# week went on making it actually finished. The twist is the
# gap between those two kinds of finished, told flatly enough
# that a boss might accept it.
LINE = (
    "Sorry - on Tuesday I made it look finished for the status "
    "meeting, and I have spent the rest of the week making it "
    "actually finished."
)


def build_line() -> str:
    """Return the excuse plus a trailing newline."""
    return LINE + "\n"


def check_gate(text: str) -> None:
    """Fail loudly if the line breaks the sealed scorer's gate.

    The gate accepts UTF-8 text of 1 to 280 characters that is
    not only whitespace; the competition also asks for a single
    line, so check that too before writing anything.
    """
    body = text.rstrip("\n")
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} characters"
    assert body.strip(), "line is blank"
    assert body == body.strip(), "line must not pad with whitespace"
    assert "  " not in body, "line must not contain double spaces"
    assert "\n" not in body, "excuse must be exactly one line"
    # Plain ASCII keeps the byte count the judge sees predictable:
    # one character is one byte, so the Size column the judge's
    # tie-break reads is exactly the character count checked above.
    assert body.isascii(), "line must be plain ASCII"
    assert len(text.encode("utf-8")) == len(text), "bytes must equal chars"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = build_line()
    check_gate(text)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
