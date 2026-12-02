#!/usr/bin/env python3
"""Emit this entry's one-liner for "The Alarm Clock's Funniest Excuse".

The joke is a single fixed sentence spoken in the alarm clock's own
voice: it insists it did its job, then admits the snooze negotiation
got the better of it. This script's only job is to place that sentence,
byte for byte, into ``entry.txt`` inside the output directory named by
the MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).

Nothing here depends on the current time, randomness, the network, or
any third-party package, so repeated runs always produce the same file.
"""

import os

# The submitted sentence. It is stored verbatim on purpose: the wording
# is the entry, and any drift would change what gets judged.
SENTENCE = "I did ring — nine times. You negotiated like a hostage negotiator, and I folded."


def payload_bytes() -> bytes:
    """Return the exact bytes destined for entry.txt (sentence + newline)."""
    return (SENTENCE + "\n").encode("utf-8")


def sanity_check() -> None:
    """Guard rails so a careless edit cannot silently corrupt the entry.

    The competition caps an entry at 100 characters on a single line, and
    the punchline only works if the clock's confession keeps its shape:
    an exact count of rings up front and the surrender at the very end.
    """
    if not 1 <= len(SENTENCE) <= 100:
        raise SystemExit("entry sentence length is out of bounds")
    if SENTENCE != SENTENCE.strip():
        raise SystemExit("entry sentence has stray surrounding whitespace")
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise SystemExit("entry sentence must stay on one line")
    if not SENTENCE.startswith("I did ring"):
        raise SystemExit("the clock no longer speaks first")
    if not SENTENCE.endswith("and I folded."):
        raise SystemExit("the closing surrender went missing")


def destination() -> str:
    """Resolve the output path for entry.txt."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def run() -> None:
    sanity_check()
    with open(destination(), "wb") as handle:
        handle.write(payload_bytes())


if __name__ == "__main__":
    run()
