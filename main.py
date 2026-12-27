#!/usr/bin/env python3
"""Write the router's one-line excuse for dropping a download at 99%."""

import os
from pathlib import Path

ENTRY = (
    "99% was the free trial; the final packet is premium, "
    "and this blinking light is firmware's paywall."
)


def validate(entry: str) -> str:
    """Return ``entry`` if it is a single line of 1-180 characters."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError("entry must be between 1 and 180 characters")
    return entry


def main(output_dir: str | os.PathLike[str] | None = None) -> Path:
    """Validate the entry and write it to ``entry.txt``."""
    directory = Path(
        output_dir
        if output_dir is not None
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    directory.mkdir(parents=True, exist_ok=True)
    output_path = directory / "entry.txt"
    output_path.write_text(validate(ENTRY) + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    print(main())
