"""Write the cat's resignation line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Effective immediately, I resign: 6 a.m. yowling was "
    "unpaid overtime, and the promised treats never arrived."
)


def main() -> None:
    if "\n" in LINE:
        raise ValueError("resignation must be a single line")
    words = LINE.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"resignation must stay within 25 words, got {len(words)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
