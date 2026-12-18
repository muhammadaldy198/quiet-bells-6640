"""Alarm clock, bell-earmuff mechanism.

Stress test found the hostage candidate fragile on
judge criterion one: its orange cat was awake and
the sleepy cat was tabby. This rebuild locks the
brief exactly: orange cat blissfully asleep, alarm
character frantically straining, exhausted rooster
as second victim, bells worn as earmuffs, no text
anywhere and no numerals on the clock face.
"""

import os
import shutil


def main() -> None:
    """Copy the gated 1024x1024 JPEG to /output/entry.png."""
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
