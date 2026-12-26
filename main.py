#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest — a make.fun entry.

The brief asks for the funniest thought while watching someone
type a reply and then stop: one line, at most 140 characters,
carrying one believable personal detail from the writer's day,
with the twist on the typing dots themselves.

The line here waits on dinner instead of the reply: yesterday's
rice reheated twice while the dots blinked, the dots ghosting
anyway, and dinner ending up the only thing that came back.
"""

import os

ENTRY = (
    "I reheated yesterday's rice twice for those dots; "
    "they still ghosted me, and now dinner's the only "
    "thing that came back."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the one-liner, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the line would break the gate or the brief.

    Checks, in order: the text is non-empty and not only white
    space; it fits the 140-character cap; it is a single line;
    it encodes as UTF-8; and it still carries every element the
    brief demands — the typing dots, the personal detail of
    reheating yesterday's rice twice, the ghosting, and the
    closing twist that dinner is what came back.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, with no line breaks")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    required = {
        "the typing dots": "those dots",
        "personal detail": "reheated yesterday's rice twice",
        "the vanishing": "ghosted me",
        "the twist": "dinner's the only thing that came back",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single line, still
    # inside the 140-character gate.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated line")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
