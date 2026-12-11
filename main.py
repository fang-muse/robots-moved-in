from pathlib import Path

LINE = "My fridge locks itself at midnight now and slides a note under the door that just says: 'We talked about this.'"

OUTPUT = Path("/output/entry.txt")

def validate(line: str) -> None:
    """Enforce the bounty contract: exactly one line, 1-240 characters, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 240:
        raise ValueError("entry must be 1-240 characters")

def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
