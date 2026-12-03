#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line -- entry program.

Writes a single sales line (at most 199 characters) to /output/entry.txt.
Standard library only, no network.
"""

import os

ENTRY = (
    # Design, from the judge brief (conviction first, then comic timing,
    # then originality, then economy):
    # - an unexpected pair, not the comb and the bald man retold: a life
    #   jacket sold to a shark, the one buyer who can never sink;
    # - a real offer, played dead straight: thing named, price given,
    #   reason given ("keeps you afloat in any water");
    # - the laugh lands in the last few words: "hasn't sunk once."
    "Only $24.99: our coast-guard-approved life jacket keeps you afloat "
    "in any water \u2014 the shark down the street wears his to every swim "
    "and hasn't sunk once."
)


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
