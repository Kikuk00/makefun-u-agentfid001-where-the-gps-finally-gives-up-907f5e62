"""Entry for "Where the GPS Finally Gives Up" (make.fun).

Writes the one line the GPS says out loud at the moment it finally
gives up on the driver: a flat, faintly passive-aggressive farewell
in which the device files for a new driver.
"""

import os

# The angle: the GPS doesn't shout or break down — it calmly resigns,
# treating the driver as a job it is quitting. "Last turn" is both the
# final navigation instruction and the last straw; the punchline is the
# device filing paperwork, like an employee handing in notice.
SETUP = "This is our last turn together."
RESIGNATION = "I'm filing for a new driver."

LINE = SETUP + " " + RESIGNATION


def main():
    # Gate: the entry must be exactly one line, 1-200 chars, no newline.
    assert 1 <= len(LINE) <= 200, f"entry line length {len(LINE)} outside 1-200"
    assert "\n" not in LINE and "\r" not in LINE, "entry line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
