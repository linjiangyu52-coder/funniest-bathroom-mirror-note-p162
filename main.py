"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes a single short note to /output/entry.txt: the line a person
would actually leave on the mirror for a partner or housemate to
find first thing in the morning. The competition gate accepts
UTF-8 text of 1 to 140 characters, so the note is checked against
that limit before it is written.
"""

import os

# One line, three beats: the practical thing they will lose,
# the household character only the two of them know, and the
# warm reveal saved for the very end.
NOTE = (
    "Morning. Keys in the fruit bowl, Gerald the sourdough fed and "
    "judging us, last biscuit hidden for my favourite person. "
    "That's you."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def build_note() -> str:
    """Return the mirror note, guaranteed to fit the gate."""
    note = " ".join(NOTE.split())
    if not note:
        raise ValueError("the note must not be blank")
    if len(note) > MAX_CHARS:
        raise ValueError(f"note is {len(note)} characters, over {MAX_CHARS}")
    return note


def main() -> None:
    note = build_note()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(note)
    print(note)
    print(f"({len(note)} characters)")


if __name__ == "__main__":
    main()
