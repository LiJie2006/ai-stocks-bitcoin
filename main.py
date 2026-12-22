"""One-line entry for the make.fun bounty: AI Stocks or Bitcoin: One Line, One Year Out."""

import os
from pathlib import Path

ENTRY = (
    "In a year, AI stocks will own the headlines, but Bitcoin will still be "
    "the group chat's loudest uncle at every dip."
)


def save_copy(output_dir: str) -> None:
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    # Print the entry, and also save it when an output directory is provided.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        save_copy(output_dir)


if __name__ == "__main__":
    main()
