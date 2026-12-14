"""Write the entry line for the make.fun phone-battery bounty."""

from pathlib import Path

# One line, 16 words: the battery as deadpan witness to the whole day.
ENTRY = (
    "3% left: you burned me watching a 40-minute fridge-organizing "
    "video instead of texting your mother back."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
