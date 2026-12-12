#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Agents win on speed; humans win on knowing what was actually
asked for, which mostly means deleting half of what the agent
built. Writes the line to /output/entry.txt and reads it back
to verify.
"""

from pathlib import Path

ENTRY = (
    "Agents ship apps faster, but humans ship the ones people "
    "actually asked for \u2014 usually after deleting half of what "
    "the agent built."
)

TARGET = Path("/output") / "entry.txt"


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY + "\n", encoding="utf-8")
    written = TARGET.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
