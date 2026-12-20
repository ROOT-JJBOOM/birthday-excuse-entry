"""Write the birthday-excuse entry using only the Python standard library."""

from pathlib import Path

EXCUSE = (
    "I hid your birthday reminder in a cake recipe, then spent the whole day "
    "waiting for my calendar to preheat."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not EXCUSE.strip() or len(EXCUSE) > 200 or "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("The entry must be one non-empty line of at most 200 characters.")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8", newline="\n") as output:
        output.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
