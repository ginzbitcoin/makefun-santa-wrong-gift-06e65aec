"""Write the one-line entry for the Santa Wrong Gift competition."""

from pathlib import Path

ENTRY = (
    "Ho ho ho, sorry! I got peckish over the Atlantic, ate your gingerbread "
    "house, and left you the toothbrush to cover my tracks."
)


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    for output in (Path("/output/entry.txt"), Path("output/entry.txt")):
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
