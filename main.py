"""A polite note from a houseplant that remembers every dry week.

Written for the make.fun bounty The Houseplant's Long
Memory, this program carries one line: the note a neglected
houseplant leaves for the person who forgot to water it.
The brief rewards notes that stay polite on the surface
while cutting underneath, that use one concrete detail of
plant life, and that never explain themselves, so this
entry opens with a courteous dismissal, then lets a third
yellow leaf and an ignored watering can deliver the guilt.
"""

from pathlib import Path

ENTRY = "No rush at all — I've saved you the trouble of guessing by dropping my third yellow leaf this week, right beside the watering can you walk past daily."


def sounds_polite_on_the_surface(text: str) -> bool:
    """Confirm the note opens with courtesy, not a complaint.

    The strongest guilt arrives dressed as manners, so this
    helper requires the opening words to wave the owner off
    with a relaxed no-rush, the sort of phrase a forgiving
    friend might use, before any accusation is allowed in.
    """
    return text.startswith("No rush at all")


def counts_the_dropped_leaves(text: str) -> bool:
    """Confirm the plant keeps a specific, countable record.

    A long memory needs evidence, so this helper requires
    the note to number the loss: the third yellow leaf this
    week, a tally no vague complaint could invent and one
    the owner can verify by looking down at the floor.
    """
    return "third yellow leaf this week" in text


def places_the_watering_can(text: str) -> bool:
    """Confirm the ignored watering can appears as evidence.

    The can is the concrete detail of plant life that makes
    the neglect inexcusable, so this helper requires it to
    sit right beside the fallen leaf, in plain daily sight,
    rather than hidden away in a cupboard or a garage.
    """
    return "watering can you walk past daily" in text


def speaks_as_the_plant_itself(text: str) -> bool:
    """Confirm the voice belongs to the plant, not its owner.

    The note must sound like the plant's own weary voice,
    so this helper requires the first person throughout:
    the plant saved the owner the trouble of guessing, and
    it dropped the leaf itself, rather than being described
    from outside by a person writing about a plant.
    """
    return "I've saved you the trouble" in text and "dropping my third" in text


def never_explains_itself(text: str) -> bool:
    """Confirm the note offers no setup and no explanation.

    A line that explains its own joke sags, so this helper
    rejects any second sentence, any line break and any
    apologetic aside: the leaf and the can must do all of
    the talking, and the reader must feel the sting alone.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.count(".") == 1


def line_fits_limit(text: str) -> bool:
    """Check the whole note stays within 200 characters.

    The bounty gate accepts UTF-8 text of 1 to 200
    characters, so this helper counts every character
    including spaces and the closing full stop, because a
    note that overflows the gate is never judged at all.
    """
    stripped = text.strip()
    return 1 <= len(stripped) <= 200 and stripped.endswith(".")


def main() -> None:
    assert sounds_polite_on_the_surface(ENTRY), "the note must open politely"
    assert counts_the_dropped_leaves(ENTRY), "the plant must count its yellow leaves"
    assert places_the_watering_can(ENTRY), "the watering can must appear as evidence"
    assert speaks_as_the_plant_itself(ENTRY), "the plant itself must be speaking"
    assert never_explains_itself(ENTRY), "one sentence, with no explanation"
    assert line_fits_limit(ENTRY), "one line, at most 200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
