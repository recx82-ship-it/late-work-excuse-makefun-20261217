"""Write the funniest excuse for being late to work to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_LINE_CHARS = 200

LINE = (
    "Sorry I'm late; a goose seized my street, demanded tribute, and I "
    "respect chain of command too much to argue."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the entry rules."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_LINE_CHARS}")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> str:
    """Write the line to path, falling back to ./entry.txt if unwritable.

    Returns the path actually written. Raises only if both writes fail.
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as entry:
            entry.write(line)
        return path
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as entry:
            entry.write(line)
        return fallback


def main() -> None:
    """Write the excuse where the grader expects it, and print it."""
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
