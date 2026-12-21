#!/usr/bin/env python3
# AI stocks against Bitcoin, twelve months, conviction required.
# The checker below guards the length before anything is written.
from pathlib import Path

LINE = (
    "AI stocks will beat Bitcoin over the next year: earnings compound while Bitcoin "
    "must find a new buyer for the same story, and cash flow wins when money gets expensive."
)
LIMIT = 180
DESTINATION = Path("/output/entry.txt")


def checked(line):
    problems = []
    if not line:
        problems.append("the call is empty")
    if len(line) > LIMIT:
        problems.append("the call runs past %d characters" % LIMIT)
    if line != line.strip():
        problems.append("the call has padding at an edge")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        problems.append("the call spills over one line")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def deliver():
    text = checked(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    deliver()
