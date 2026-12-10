"""make.fun entry writer: drops the entry text into /output/entry.txt."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = Path("/output")


def write_entry(entry_text: str) -> Path:
    """Strip and persist the make.fun entry to the output directory.

    Returns the path written to.
    """
    cleaned = entry_text.strip()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(cleaned + "\n", encoding="utf-8")
    return target


def main() -> None:
    source = BASE_DIR / "entry.txt"
    text = source.read_text(encoding="utf-8").strip()
    if not text:
        raise SystemExit("entry.txt is empty or missing")
    write_entry(text)


if __name__ == "__main__":
    main()