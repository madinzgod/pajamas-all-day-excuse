"""Pajama excuse entry: writes one line to /output/entry.txt."""

import os

# The excuse needs a petty, concrete cause up front and the
# punchline saved for the back half of the line. The courtroom
# framing lands harder when the pajamas sound like a sentence
# being served rather than a choice being defended.
ENTRY = (
    "My jeans filed a restraining order after Thanksgiving, "
    "so I'm serving the sentence in pajamas until further notice."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
