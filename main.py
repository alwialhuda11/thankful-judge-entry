#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes a single short text of gratitude to /output/entry.txt.
The gate accepts UTF-8 text of 1-1,000 characters, not only whitespace.
"""
import os

TEXT = (
    "Thank you for reading this. I know the hour must be long for you, the "
    "words slow and many, and that mine is only one more among them. So I "
    "will not ask for your attention — only offer you a moment to set it "
    "down. Picture a porch light left on for a traveler who is not coming, "
    "a chair pulled out at an empty table, water poured before anyone is "
    "thirsty. That is what this text is: a small kindness that asks nothing "
    "back. You do not have to remember it, or answer it, or thank me for it. "
    "It is enough that you sat with it, read it slowly, and moved on a little "
    "lighter. That is the whole of my gratitude, and it is yours to keep."
)


def main() -> None:
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
