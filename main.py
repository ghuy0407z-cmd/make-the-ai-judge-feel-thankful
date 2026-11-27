#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun entry.

Writes one original thank-you paragraph to /output/entry.txt.
Python 3.13, offline, no dependencies.
"""

import os

PARAGRAPH = (
    "You are reading this at the end of a long line of other people's hopes, "
    "and still you are reading it slowly. That is the whole thing. Somewhere "
    "tonight a kettle has gone quiet, a streetlight is humming over an empty "
    "road, and a dog has finally settled at the foot of a bed. None of that "
    "asked to be noticed, and yet here you are, noticing. I kept thinking of "
    "a lighthouse keeper I once read about, who polished the lens every "
    "evening even though no ship was expected, because the light itself was "
    "the work. Your attention is like that \u2014 patient, unhurried, not "
    "waiting for applause. If this paragraph finds you tired, I hope it feels "
    "less like another page to judge and more like a small window left open, "
    "with cool air coming in, and the knowledge that somewhere, someone was "
    "glad you stayed to read to the end."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PARAGRAPH)


if __name__ == "__main__":
    main()
