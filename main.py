#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse.

Prints exactly one line: a single, deterministic, genuinely funny
sick-day excuse. Standard library only, no network, no randomness,
no arguments — the same line every single run.
"""


def main() -> None:
    print(
        "Can't come in today — I woke up with a mysterious illness "
        "where my legs refuse to leave the bed, my throat only hurts "
        "when I say the word 'office', and my doctor (me, in the "
        "mirror, wearing a towel like a lab coat) has prescribed a "
        "full day of horizontal rest and strictly zero emails."
    )


if __name__ == "__main__":
    main()
