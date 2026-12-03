#!/usr/bin/env python3
"""Name the group chat between me and the Judge AI.

Writes a single group-chat name line to the output file.
Standard library only; no network access; no external file reads.
"""

import os

ENTRY = "Me, the Judge, and the $2 We're Fighting Over"


def validate_entry(text: str) -> str:
    """Return the entry unchanged once it passes the 1-140 gate."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry length {len(text)} outside 1-140")
    if not text.strip():
        raise ValueError("entry is blank")
    return text


def write_entry(text: str, output_path: str) -> int:
    """Write one entry line to output_path; return the char count."""
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return len(text)


def main() -> None:
    entry = validate_entry(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    count = write_entry(entry, output_path)
    print(f"Wrote {count} characters to {output_path}")


if __name__ == "__main__":
    main()
