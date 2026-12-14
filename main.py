"""Print one funny excuse for oversleeping, in at most 120 characters.

The joke is built from the pattern that wins one-line excuse contests:
a concrete time (6:58), a small specific stake (the last two minutes),
and a twist ending (a dream promotion) instead of a plain apology.
It avoids the saturated angles in this contest's visible titles --
unionized alarms, cats, blanket custody and hostage negotiations.
"""

LINE = (
    "I woke at 6:58, invested my last two minutes in a dream "
    "where I was already at work, and got promoted before 9:40."
)


def check(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the contest rules."""
    if "\n" in line:
        raise ValueError("the excuse must stay on one line")
    if len(line) > 120:
        raise ValueError(f"the excuse is {len(line)} characters, over the 120 limit")
    return line


def main() -> None:
    print(check(LINE))


if __name__ == "__main__":
    main()
