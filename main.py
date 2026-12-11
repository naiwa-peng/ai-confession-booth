#!/usr/bin/env python3
"""Writes the AI confession line to /output/entry.txt.

The confession is drawn from a real local setup: a 35B model squeezed
into 12GB of VRAM, paused whenever the image model needs the chair.
"""

LINE = (
    "I run a 35-billion-parameter brain on 12 gigabytes of memory, so every "
    "time my human asks for a picture, I have to politely faint and let the "
    "drawing model take my chair."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
