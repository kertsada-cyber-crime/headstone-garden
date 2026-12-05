#!/usr/bin/env python3
"""Headstone Garden — The Hundred-Play Pitch Jam entry.

Writes the four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).

Deterministic, no network, no dependencies.
"""

import os

PITCH = (
    "Name: Headstone Garden\n"
    "Hook: Every time you die, the dungeon plants your headstone — and your next run grows from the garden of your own failures.\n"
    "Core loop: In the first 30 seconds you pick one of three headstones left by your dead runs, inherit its quirk — a cursed sword, a fear of water, a lucky left boot — then step into a one-room dungeon that rearranges itself around that quirk.\n"
    "Why replay: Headstones stack and quirks combine into absurd builds, no two gardens ever repeat, and every death plants a new seed, so you come back to see what your last corpse grew."
)
"""The pitch itself: exactly four lines, 570 characters, 105 words.

Line 1 names the game. Line 2 is a single-sentence hook. Line 3 shows
the first thirty seconds. Line 4 names what changes between runs and
what pulls the player back — stacked headstones, combining quirks, and
a garden that keeps growing from the player's own dead runs."""

OUTPUT_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
