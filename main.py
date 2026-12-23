"""Write the elevator's one-line excuse to the entry output file."""

from pathlib import Path

LINE = "I halted between floors 7 and 8: the man on 7 jabs CLOSE DOOR 41 times daily while holding it open with his umbrella, so I collect the 41 seconds at once."


def validate(line: str) -> None:
    """Fail loudly if the entry ever stops being one clean short line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 0 < len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if line[0] in "\"'" and line[-1] == line[0]:
        raise ValueError("entry must not be wrapped in quotes")
    if not line.startswith("I "):
        raise ValueError("entry must speak in the elevator's first person")


def main() -> None:
    validate(LINE)
    payload = LINE + "\n"
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(payload, encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(payload, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
