"""Funniest 3 AM Trading Bot Status Line — one-line entry.

Writes the bot's 3 AM status line to /output/entry.txt (the path the
make.fun program/v1 harness grades) and prints it. When /output is not
writable (running locally), it still prints the line and exits cleanly.
"""

import os

LINE = (
    '03:00 status: you said "wake me only if it halves." '
    "It's down 49%. I've been sitting here rehearsing for the other 1%."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "gate: entry must be 1-140 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass  # local run without /output: the printed line is the entry
    print(LINE)


if __name__ == "__main__":
    main()
