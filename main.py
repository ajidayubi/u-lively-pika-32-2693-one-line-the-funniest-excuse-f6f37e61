#!/usr/bin/env python3
"""Write one excuse for being late to work, at most 160 characters.

The joke: the speaker actually arrived early, sat in the car, then
remembered this is where they work and needed a minute to grieve.
The twist turns an ordinary lateness excuse into a small, honest
moment of dread that anyone with a job recognises.
"""
import os

EXCUSE = (
    "Sorry I'm late — I got here early, sat in the car, "
    "remembered I work here, and needed a minute to grieve."
)
MAX_CHARS = 160


def validate(text):
    """Return the text if it passes the one-line gate, else raise."""
    if not text or "\n" in text.strip():
        raise ValueError("excuse must be a single non-empty line")
    if len(text) > MAX_CHARS:
        raise ValueError("excuse exceeds 160 characters")
    if text != text.strip() or "  " in text:
        raise ValueError("excuse has stray whitespace")
    if not text.endswith((".", "!", "?")):
        raise ValueError("excuse should end with punctuation")
    return text


def main():
    line = validate(EXCUSE)
    targets = ["/output/entry.txt", "output/entry.txt"]
    for target in targets:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            print(line)
            return
        except OSError:
            continue
    print(line)


if __name__ == "__main__":
    main()
