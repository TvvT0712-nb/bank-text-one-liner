"""2 A.M. Bank Text: One Liner entry.

Writes one bank-account text message (under 180 characters, single line)
to /output/entry.txt for the make.fun grader.
"""

import os

LINE = (
    "2:07 AM ALERT: $212.99 for impulsecontrol.com. Balance: $9.41. "
    "I checked the site. It's just a live ticker of me crying."
)


def main() -> None:
    assert 1 <= len(LINE) <= 179, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
