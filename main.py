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
# v5 is the most human one: everyone has sat down for one
# minute and woken up hours later, already tucked in.
# v6 is the final: the day itself is on probation, and pants
# are the reward it has not earned yet.
# v7 beats it on the judge's order: funnier and more human.
# Everyone has bargained with an alarm; the treaty framing
# makes the pajamas a term of surrender, not a choice.
# v8 is the most relatable yet: real effort, zero witnesses,
# and the universe gets blamed for the change back.
# v9 flips it smug: pockets beat plans, preparedness is a
# technicality and the pajamas win it.
# v10 gives the bed agency: standing up is now a police
# matter, and staying in pajamas is just cooperating.
# v11 promotes the pajamas to coworker: loyalty, not laziness,
# is why nobody is changing before the deadline.
# v12 goes loyal-friend: the pajamas stayed through the worst,
# the jeans only appear for the highlight reel.
ENTRY = (
    "My pajamas stayed through three naps, a cry, and a snack "
    "run; my jeans only visit when life looks presentable."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
