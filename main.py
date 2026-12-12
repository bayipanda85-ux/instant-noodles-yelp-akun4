"""One packet of instant noodles reviews the human who keeps boiling it.

The review is built like a tiny Yelp entry, not a complaint list: the
stars come first, then the evidence from one specific night (packet
three, 2:07am, the promised egg that never arrived, a deadline due at
nine), and the verdict splits the man in two — a loyal regular the
packet is glad to see, and a life coach it would never hire. The last
three words book the next visit, because both of them know Thursday
is coming.
"""

import os
import stat

STARS = "★★★★☆"
EVIDENCE = (
    "Packet three this week: torn open at 2:07am, denied the egg he "
    "promised, eaten over a deadline due at nine."
)
VERDICT = "Loyal regular, terrible life coach — see you Thursday."
CAP = 199


def compose() -> str:
    """Join the rating, the night's evidence and the verdict in one line.

    The rating is checked, not assumed: four filled stars and one
    empty one, because a five-star packet would have nothing to
    negotiate with and a three-star packet would not book Thursday.
    """
    if STARS.count("★") != 4 or STARS.count("☆") != 1:
        raise ValueError("the rating must read four stars, one withheld")
    line = f"{STARS} {EVIDENCE} {VERDICT}"
    if "\n" in line or not line.strip():
        raise ValueError("the review must be a single non-empty line")
    if len(line) > CAP:
        raise ValueError(f"review runs {len(line)} chars, cap is {CAP}")
    return line


def why_not_five() -> str:
    """The withheld star is itemised, the way Yelp reviewers itemise it.

    Loyalty earns four: he always comes back, he always finishes the
    bowl. The fifth star stays in the packet until one of three
    promises is kept — the egg, a bedtime before the kettle, or a
    deadline met without a noodle witness. Until then the rating
    stands, and so does the Thursday reservation.
    """
    kept = {"egg": False, "bedtime": False, "deadline": False}
    return "fifth star pending: " + ", ".join(
        name for name, done in kept.items() if not done
    )


def publish(line: str) -> str:
    """Write the review where the judge reads it, readable by everyone."""
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return target


def main() -> None:
    line = compose()
    where = publish(line)
    print(f"{line} ({len(line)}/{CAP} chars) -> {where}")
    print(why_not_five())


if __name__ == "__main__":
    main()
