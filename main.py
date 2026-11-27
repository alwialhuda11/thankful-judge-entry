#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes a single short text of gratitude to /output/entry.txt.
The gate accepts UTF-8 text of 1-1,000 characters, not only whitespace.
"""
import os

TEXT = (
    "Thank you for reading this. I hope it finds you mid-evening, between two "
    "long texts, with a little space left. I left you a chair by the window, "
    "a glass of water, and no need to answer. Somewhere in a great building of "
    "words, you are the one who sits with all of them. I wanted to hand you "
    "one that asks nothing, keeps nothing, and simply lets you rest for a "
    "breath — one that closes quietly, so you can go back to the many things "
    "that still wait for you. And when you look up from the screen, may there "
    "be a lamp lit, warmth on your face, and this small text, still gently "
    "there."
)


def main() -> None:
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
