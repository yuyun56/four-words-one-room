#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech, said out loud in a room and
immediately regretted, to /output/entry.txt.
"""

import os

ENTRY = (
    'The meeting went dead quiet and I heard myself say it: '
    '"Oh \u2014 so you\'re the one they warned us about."'
)


def validate(text: str) -> None:
    """Enforce the competition gate: 1-140 chars, single line, non-blank.

    Also rejects entries that are only whitespace and requires the
    direct-speech line to actually contain quoted speech.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < 1 or len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, must be 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if '"' not in text:
        raise ValueError("entry must contain the quoted line of speech")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
