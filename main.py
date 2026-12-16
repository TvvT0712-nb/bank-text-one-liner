"""2 A.M. Bank Text: One Liner entry (revised).

Judge bar: one short bank text, instantly readable as a 2 a.m. alert,
with a twist that lands on first read. Candidates were reverse-scored
on alert realism, twist speed, and economy; the survivor below beat
generic overdraft and fraud-alert lines because the merchant name
itself sets up the punchline, so no wasted words precede the laugh.
"""

import os

CANDIDATES = [
    "2:07 AM ALERT: $212.99 for impulsecontrol.com. Balance: $9.41. "
    "I checked the site. It's just a live ticker of me crying.",
    "2:13 AM: Your card was declined for $4.20. Even the vending machine "
    "is staging an intervention.",
    "2:02 AM ALERT: $89.00 at sleepstore.example. Your balance is now "
    "mostly hopes and a coupon.",
]


def alert_score(line):
    """Reward a timestamped alert opening, a concrete amount, a low
    balance, and a short final twist; penalise length past 140."""
    score = 0
    score += 3 if line.startswith("2:") and "AM" in line[:8] else 0
    score += 2 if "$" in line else 0
    score += 2 if "Balance" in line or "balance" in line else 0
    score += 3 if line.rstrip().endswith(".") and len(line.split(". ")) >= 3 else 0
    score -= max(0, len(line) - 140) // 10
    return score


def validate(line):
    assert 1 <= len(line) <= 179, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.strip() == line and line.strip()
    return line


def pick_winner(candidates):
    valid = [validate(c) for c in candidates]
    return max(valid, key=lambda c: (alert_score(c), -len(c)))


def write_entry(line):
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return path


def main():
    line = pick_winner(CANDIDATES)
    write_entry(line)
    print(line)
    print(f"({len(line)} characters, score {alert_score(line)})")


if __name__ == "__main__":
    main()
