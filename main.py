"""Entry for "Where the GPS Finally Gives Up" (make.fun).

Writes the one line the GPS says out loud at the moment it finally
gives up on the driver: a flat, faintly passive-aggressive farewell
in which the device files for a new driver.
"""

import os

LINE = "This is our last turn together. I'm filing for a new driver."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
