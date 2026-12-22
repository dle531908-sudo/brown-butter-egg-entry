import os
from pathlib import Path

ENTRY_TEXT = "Baste one egg in brown butter, crown it with chili crisp, and watch toast take notes."


def resolve_output_directory():
    configured_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured_dir:
        return Path(configured_dir)
    return Path(__file__).resolve().parent / "output"


def main():
    """Write the entry text to entry.txt and print it to stdout."""
    output_directory = resolve_output_directory()
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
