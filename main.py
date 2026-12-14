#!/usr/bin/env python3
"""Write one late excuse to /output/entry.txt.

The excuse, in full:

    Sorry I'm late — I got stuck behind a man carrying a wedding
    cake across the road like a man who had already dropped one today.

Why this line, against the judge brief (most important first):

1. A real excuse with a twist: being stuck behind a slow stranger is
   an ordinary reason to be late, and the last clause reveals why he
   is slow — this is his second cake of the day.
2. Fresh: no traffic jam, no alarm clock, no dog. The image is a man
   crossing a road at the pace of someone re-carrying a wedding cake.
3. Tight: one sentence, one scene, and the funny beat is the final
   clause, ending on the word "today".
4. Sayable: it is the sentence you would actually give a boss, a
   friend or a date, half apology and half confession.
5. Good-natured: the joke is on the situation and on the teller for
   being stuck behind it, never on a group of people.

The text is 127 characters (129 UTF-8 bytes), inside the kit gate of
1 to 160 characters of UTF-8 text that is not only white space.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I got stuck behind a man carrying a wedding cake "
    "across the road like a man who had already dropped one today."
)

OUTPUT = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Raise unless the text passes the kit gate and stays one sentence."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"gate: need 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("gate: text must not be only white space")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("gate: text must be a single trimmed line")
    enders = sum(text.count(mark) for mark in ".!?")
    if enders != 1 or not text.endswith("."):
        raise ValueError("brief: the excuse must be a single sentence")
    text.encode("utf-8").decode("utf-8")  # the gate reads UTF-8 text


def main() -> None:
    check_gate(EXCUSE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(EXCUSE.encode("utf-8"))
    if OUTPUT.read_bytes() != EXCUSE.encode("utf-8"):
        raise RuntimeError("entry.txt does not hold the excuse")
    print(EXCUSE)


if __name__ == "__main__":
    main()
