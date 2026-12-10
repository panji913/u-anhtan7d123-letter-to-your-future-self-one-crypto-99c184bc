#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single-line letter to entry.txt.
Gate: UTF-8 text, 1-500 characters, not only whitespace.
"""
import os

LETTER = (
    "Dear future me, remember the night you sold everything at 2 a.m. just to "
    "stop the bleeding, then watched it triple by spring from an empty wallet "
    "\u2014 the coins weren't the loss, the panic was; so before the next red "
    "candle, write your plan down while you're calm, and trust the you who did "
    "the homework, not the you refreshing the chart at midnight. \u2014 Panji"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    text = LETTER.strip()
    assert 1 <= len(text) <= 500, f"letter is {len(text)} chars"
    assert text.strip(), "letter must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
