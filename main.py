"""Elevator excuse entry.

Writes one first-person elevator excuse, at most 160 characters,
to entry.txt in the output directory the grader provides.

The humour rests on a petty machine grudge with a long memory:
a specific passenger has abused the alarm button hundreds of
times purely for fun, so the elevator stops between floors and
at last serves him exactly what he kept ordering - silence.
Specificity (floors 7 and 8, flat 8B, 214 presses) makes the
grudge feel counted rather than invented, and the punchline
lands in the final clause instead of the setup.
"""

import os

ENTRY = (
    "I stopped between 7 and 8 because the boy from 8B has "
    "mashed my alarm button 214 times for fun, so today I "
    "gave him the full silence he kept ordering."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
