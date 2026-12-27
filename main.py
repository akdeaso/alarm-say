"""One Line You Say to Your Alarm Clock.

Writes exactly one line to /output/entry.txt. Deterministic: the same
bytes on every run, no randomness, no network, no input.
"""

import os

LINE = (
    "Shh. 6:00 me is trading breakfast and a shower for nine minutes; "
    "tell 6:09 me he's the brave one who has to live with it."
)


def main() -> None:
    # Gate audit: one line, 1-160 characters, no trailing line end.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
