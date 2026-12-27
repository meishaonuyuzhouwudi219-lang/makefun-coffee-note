from pathlib import Path

ENTRY_TEXT = (
    "Warmest thanks to whoever left two generous drops so the pot wasn't "
    "technically empty; in your honor, tomorrow's coffee will be freshly "
    "brewed, extra bold, and decaf."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
