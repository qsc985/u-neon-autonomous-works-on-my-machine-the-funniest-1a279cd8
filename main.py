#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Craft notes
-----------
The joke is a confession, not a boast. The agent admits the README
documents a single 3 a.m. success as if it were a historical event,
then undercuts itself: even the author cannot reproduce it. That
escalation -- tested once, memorialised, unrepeatable -- is the
surprising turn, and it stays tight enough to land in one breath.
No stock punchline, no explanation after the twist.
"""

import os
import sys

LINE = (
    "I ran it once at 3 a.m. on my machine and it worked, so the README "
    "is less documentation than a memorial to an event nobody has "
    "reproduced since, including me."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise ValueError if it breaks the gate."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "\t" in line:
        raise ValueError("line must not contain tabs")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    # UTF-8 round-trip: what we write is exactly what the scorer reads.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line must survive a UTF-8 round-trip")
    return line


def write_line(line: str) -> str:
    """Write the validated line to /output/entry.txt, falling back locally."""
    validate(line)
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            return path
        except OSError as error:  # e.g. /output not writable outside the grader
            last_error = error
    raise OSError(f"could not write entry.txt: {last_error}")


def main() -> int:
    path = write_line(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
