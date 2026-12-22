"""Pajama excuse entry: writes one line to /output/entry.txt."""

import os

# The excuse needs a petty, concrete cause up front and the
# punchline saved for the back half of the line. The courtroom
# framing lands harder when the pajamas sound like a sentence
# being served rather than a choice being defended. The uniform
# angle is stronger still: it reframes laziness as employment,
# and the accidental clock-in makes the whole day a shift.
# v3 goes human instead: a real attempt, undone by one neighbor
# and the oldest force in the world, peer pressure.
# v4 escalates the stakes: the pants are not dirty, they are
# hostages, and getting dressed is now a negotiation.
ENTRY = (
    "My washing machine ate every pair of pants I own and left a "
    "ransom note, so until negotiations end, it's pajamas."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
