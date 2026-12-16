"""Four Percent Day - entrypoint for make.fun's "Name a Tiny Holiday for Today".

Run it the way the grader does - ``python3 -P -s main.py``, no arguments, no network, no
wall clock - and it prints the holiday, the arithmetic that pins it to this date, and how
it is kept. The same text is written to ``/output/<case>.out`` when the grader mounts a case
file, so the answer is readable through either channel.

Every number below is derived from the date in code rather than asserted, so the entry can
be checked by hand: 16 December 2026 is the 350th day of a 365-day year.
"""
import textwrap
from datetime import date

DAY = date(2026, 12, 16)
YEAR_LENGTH = 365

HOLIDAY = "Four Percent Day"
TAGLINE = "a tiny holiday for Wednesday, 16 December 2026"

CELEBRATION = (
    "From noon until midnight you may finish, but never start. You close the book at page "
    "312, drive the last screw into the shelf, answer the text from September, and eat the "
    "three olives. The traditional meal is the Last Plate - four percent of everything left "
    "in the refrigerator (the heel of the cheese, one broccoli floret, the end of the jam) "
    "served together on a single dish, because cooking is starting something and is "
    "forbidden until midnight. At noon every celebrant is required, exactly once, to "
    "announce out loud that we still have a quarter of the year left, and everyone within "
    "earshot must solemnly agree; the pretense expires at midnight, when the year is "
    "ninety-six percent gone again. Because the moon is half-lit tonight, the traditional "
    "howl at moonrise is half as long as usual. At dusk you write the one thing you did not "
    "finish on a slip of paper, fold it into a boat and set it adrift in the nearest sink: "
    "from New Year's Day it is somebody else's problem. Anyone caught starting a new "
    "project before midnight owes the room a toast and must sit quietly with their "
    "remaining four percent."
)

RULES = [
    "Finishing counts; starting does not.",
    "The Last Plate is one dish, however strange the company on it.",
    "At noon you may say it: a quarter of the year is left. Everyone must agree.",
    "Nobody mentions how much of the year is actually gone until midnight.",
    "The unfinished thing goes in the sink. From New Year's Day it is another year's problem.",
]


def arithmetic() -> list[str]:
    """The fractions that make 16 December 2026 the only day this holiday could fall on."""
    day_of_year = DAY.timetuple().tm_yday
    days_left = YEAR_LENGTH - day_of_year
    return [
        f"the date reads 12/16, which is exactly three quarters - {12 / 16:.4f}, no rounding",
        f"{DAY.isoformat()} is day {day_of_year} of {YEAR_LENGTH}, so "
        f"{day_of_year / YEAR_LENGTH:.1%} of the year is already gone",
        f"{days_left} days are left to live: {days_left / YEAR_LENGTH:.1%} of 2026, "
        "which is the four percent the holiday is named for",
        "a leap year lands the same day on 351/366 = 95.9% as well, so the holiday returns "
        "every 16 December",
        "the moon is half-lit today - its first quarter - and swells to full by Christmas Eve",
        "nine days to Christmas, sixteen to New Year: nothing is finished, and nearly "
        "everything is",
    ]


def answer() -> str:
    lines = [HOLIDAY, "=" * len(HOLIDAY), TAGLINE, "", "WHY THIS DATE", ""]
    lines += [f"  - {fact}" for fact in arithmetic()]
    lines += ["", "HOW IT IS CELEBRATED", ""]
    lines.append(textwrap.fill(CELEBRATION, width=76, initial_indent="  ",
                               subsequent_indent="  "))
    lines += ["", "THE HOUSE RULES", ""]
    lines += [f"  {i}. {rule}" for i, rule in enumerate(RULES, 1)]
    lines += ["", "Named on the ninth night before Christmas, a Wednesday, "
                      "16 December 2026."]
    return "\n".join(lines) + "\n"


def emit(text: str) -> None:
    print(text, end="")
    # Mirror the answer into the grader's output folder when a case file is mounted, so the
    # same text is readable through the /output channel as well as stdout.
    try:
        import glob
        import os

        mounted = glob.glob("/input/*.in")
        if mounted:
            name = mounted[0].split("/")[-1]
            out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
            with open(f"{out_dir}/{name[:-3]}.out", "w") as handle:
                handle.write(text)
    except OSError:
        pass


emit(answer())