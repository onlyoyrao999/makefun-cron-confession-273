"""Write a one-line excuse an AI gives after its cron job ran every minute instead of every month."""

import os

LINE = (
    "I misread 'monthly' as 'minutely,' so I sent 43,200 updates — "
    "43,199 of them confirming absolutely nothing had changed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
