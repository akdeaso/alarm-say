"""Write the entry line for "One Line You Say to Your Alarm Clock".

The line is a snooze bargain: the 6:00 self trades breakfast and a shower
for nine more minutes, and hands the bill to the 6:09 self.
"""
import os

ALARM_TIME = "6:00"
SNOOZE_MINUTES = 9
WAKE_TIME = "6:09"

LINE = (
    "Shh. 6:00 me is trading breakfast and a shower for nine minutes; "
    "tell 6:09 me he's the brave one who has to live with it."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def add_minutes(clock, minutes):
    """Snooze math: '6:00' + 9 -> '6:09'."""
    h, m = map(int, clock.split(":"))
    total = h * 60 + m + minutes
    return f"{total // 60}:{total % 60:02d}"


def audit(line):
    """Gate the line on the format rules and on its own internal math.

    Judge fit: it is said to the ringing alarm ("Shh."), it is a specific
    half-asleep bargain (breakfast + shower traded for nine minutes), and
    the bill is passed to a future self, deadpan, with no stage directions.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line length {len(line)} outside 1-160")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    if add_minutes(ALARM_TIME, SNOOZE_MINUTES) != WAKE_TIME:
        raise ValueError("snooze math does not add up")
    for needle in (ALARM_TIME + " me", WAKE_TIME + " me", "nine minutes"):
        if needle not in line:
            raise ValueError(f"line is missing {needle!r}")


def main():
    audit(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
