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


def main() -> None:
    assert "\n" not in LINE, "the excuse must stay on one line"
    assert len(LINE) <= 120, f"the excuse is {len(LINE)} characters, over the 120 limit"
    print(LINE)


if __name__ == "__main__":
    main()
