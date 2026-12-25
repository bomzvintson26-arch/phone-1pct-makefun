"""Write the phone's one-line excuse for dying at 1% battery."""

import os

LINE = (
    "I didn't die at 1% \u2014 I heroically conserved just enough power "
    "to display this excuse, which is more follow-through than you've "
    "shown any charger all week."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
