from pathlib import Path

LINE = "Sorry I'm late — I got ready early, sat down, and that was the tactical error."


def validate(line: str) -> str:
    line = " ".join(line.split())
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1 to 180 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
