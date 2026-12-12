"""Entry: The Funniest One-Line Excuse for Being Late (max 120 characters)."""

import os

LINE = "My alarm worked perfectly; I negotiated with it three times and lost on points."


def main() -> None:
    assert len(LINE) <= 120, "line exceeds the 120-character cap"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
