#!/usr/bin/env python3
"""Gull Watch — entry program for make.fun's The Hundred-Play Pitch Jam.

Reads the four-line pitch from pitch.txt beside this file and writes it
to /output/entry.txt, where the grader reads it. Deterministic: no input,
no network, no randomness, no clock — the same run always writes the
same bytes.
"""
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    pitch = (here / "pitch.txt").read_text(encoding="utf-8")
    lines = pitch.strip().split("\n")
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert 1 <= len(pitch) <= 800, "pitch must be 1-800 characters"
    assert len(pitch.split()) <= 120, "pitch must be at most 120 words"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(pitch, encoding="utf-8")


if __name__ == "__main__":
    main()
