"""Explain your job to grandma entry.

Data analyst in shop language she already speaks: receipts,
shelves, and one shelf that is lying to the boss.
"""

import os

LINE = (
    "I teach computers to count the shop's receipts very fast, "
    "then tell the boss exactly which shelf is lying."
)


def main() -> None:
    assert len(LINE.split()) <= 25, LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
