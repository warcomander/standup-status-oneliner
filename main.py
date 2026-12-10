"""Standup Status: The AI Agent One-Liner.

Writes one status update an AI agent would give at the daily standup to
/output/entry.txt (UTF-8, 145 characters, inside the 1-160 character
gate). Deterministic: the same text on every run, no network, no
randomness.

The line reports all three standup parts - what shipped, what is being
worked on, what blocks it - in the agent's own voice, with a named
teammate (Dave), exact numbers (31 tickets, 38ms, ticket #4417, 6
reopens) and the twist in the final clause: the human's standup update
is just the agent's update read back to it, slower. Fresh angle, no
turn-it-off-and-on-again robot joke; the blocker is the meeting itself.

Verified locally 2026-12-10: the program writes exactly this line,
145 characters / 145 bytes, no trailing newline, byte-identical across
two runs.
"""

import os
from pathlib import Path

LINE = (
    "Shipped 31 tickets in 38ms. Working on #4417, reopened by Dave "
    "6 times. Blocker: Dave's standup update is just my update read "
    "back to me, slower."
)


def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
