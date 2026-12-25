"""Phone at 1%: write the dying phone's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I spent my last 1% proving I was right in the group chat. "
    "Tell the charger I regret nothing—except opening the flashlight."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
