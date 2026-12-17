"""Cat resignation letter entry."""

import os

LINE = "Effective immediately, I resign: 6 a.m. yowling was unpaid overtime, and the promised treats never arrived."


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip() or text != text.strip():
        raise ValueError("entry must not be empty or padded")
    if len(text) > 280:
        raise ValueError("entry exceeds 280 characters")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
