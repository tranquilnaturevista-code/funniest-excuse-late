#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes one excuse line to /output/entry.txt (or $OUTPUT_DIR/entry.txt
for local testing). Deterministic.

The crowded lanes in this field are traffic, alarms, cats, and lost
keys, so the entry goes somewhere quieter and stranger: a staring
contest with a pigeon, lost over the course of three stops. The
apology is flat, the opponent is specific, "three stops" gives the
delay a concrete duration, and "I lost" admits defeat without
explaining why losing meant staying. That missing explanation is
the joke, and it lands in one read.

Rivals considered and dropped:
- An elevator stopping at every floor for nobody, its confidence
  respected - deadpan and specific, but longer and the image is
  a familiar one.
- Arriving early, panicking, going home to wait, and overshooting
  - a clean mechanism, but a well-worn joke shape in this field.
- Finding the keys already in hand and needing to sit with that -
  short and dry, yet lost-keys is one of the generic lanes.
- A reflection looking unconvinced after getting dressed, so the
  two of them had to talk - warm, but the delay is vaguer than
  three stops.

The program validates the line against the gate before writing:
UTF-8 text, 1-200 characters, a single line, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late. A pigeon held eye contact for three stops, "
    "and I lost."
)

GATE_MIN = 1
GATE_MAX = 200


def gate_problems(text):
    """Return a list of gate failures for text ([] means it passes)."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("entry contains control characters")
    return problems


def main():
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Byte-exact read-back so a stray BOM or trailing newline
    # cannot hide behind text-mode translation.
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != ENTRY.encode("utf-8"):
        print("entry on disk differs from the chosen line",
              file=sys.stderr)
        return 1
    try:
        written = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        print("entry on disk is not valid UTF-8", file=sys.stderr)
        return 1
    problems = gate_problems(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: %s" % problem,
                  file=sys.stderr)
        return 1

    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(raw)))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
