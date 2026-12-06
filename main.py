"""Write one excuse for another game delay.

The physics engine has unionized here.
It wants hazard pay for Florida Man density.
That image carries the whole excuse.
One sentence leaves no room to explain.
Nothing else is added to the line.
No network is touched during the run.
The same bytes come out every time.
"""

import os

LINE = (
    "GTA VI delayed after the physics engine unionized demanding "
    "hazard pay for simulating Florida Man density.\n"
)


def destination():
    """Pick the output path for this run.

    Graders mount an output folder for entries.
    A local folder usually has no such mount.
    Testing the folder first keeps both simple.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the fixed excuse once, after checking the gate limits."""
    text = LINE.strip()
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    with open(destination(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
