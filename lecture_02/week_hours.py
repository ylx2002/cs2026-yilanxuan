"""week_hours.py: Mai's hours in one week.

Practice: lists and return.
1. Run this file (▶ top right). Read the ❌ lines and the error.
2. Fix each TODO. Run again until you see only ✅.
3. Source Control: read the diff, stage ONLY this file (+), commit.
   Message idea: "Fix week_hours: add all shifts"
"""


def week_hours(shifts):
    """Give back the total hours of all shifts in the list."""
    # TODO 1: a chatbot wrote this line. It adds only the first 3 shifts.
    return sum(shifts)


def shift_count(shifts):
    """Give back the number of shifts."""
    # TODO 2
    return len(shifts)


def longest_shift(shifts):
    """Give back the longest shift."""
    # TODO 3
    return max(shifts)


# ---------------------------------------------------------------------------
# Checks. Do not change the code below.
# They run only when you run THIS file (not when main.py uses it).

def check(name, got, expected):
    if got == expected:
        print("✅", name)
    else:
        print("❌", name, "· got", repr(got), "· expected", repr(expected))


if __name__ == "__main__":
    check("week_hours([6, 4, 7])", week_hours([6, 4, 7]), 17)
    check("week_hours([6, 4, 7, 5, 8])", week_hours([6, 4, 7, 5, 8]), 30)
    check("shift_count([6, 4, 7, 5, 8])", shift_count([6, 4, 7, 5, 8]), 5)
    check("longest_shift([6, 4, 7, 5, 8])", longest_shift([6, 4, 7, 5, 8]), 8)
    check("week_hours([5, 3])", week_hours([5, 3]), 8)    # a short week
