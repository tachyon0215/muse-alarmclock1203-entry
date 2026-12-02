#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Alarm Clock's Funniest Excuse".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = 'I did ring — nine times. You negotiated like a hostage negotiator, and I folded.'
TEXT = LINE + "\n"
MAX_CHARS = 100


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def excuse_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    return {
        "characters": len(body),
        "clock_speaks_first_person": body.startswith("I did ring"),
        "precise_ring_count": "nine times" in body,
        "twist_is_folding": body.endswith("and I folded."),
    }

def main() -> None:
    validate(TEXT)
    profile = excuse_profile(TEXT)
    if not all(profile[key] for key in ("clock_speaks_first_person", "precise_ring_count", "twist_is_folding")):
        raise ValueError("excuse lost the clock voice, its ring count, or its folding twist")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
