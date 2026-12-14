"""Deliver one morning-after alibi, blanket negotiations included."""

import os

LINE = "My alarm went off at 6, I negotiated a ceasefire, and somehow woke up at 9 as a hostage of my own blanket."
MAX_CHARS = 120


def vet_alibi(candidate: str) -> None:
    """Keep the excuse short, single-line, and neatly trimmed."""
    if not 1 <= len(candidate) <= MAX_CHARS:
        raise ValueError(f"excuse must fit 1..{MAX_CHARS} characters")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("excuse must not spill onto another line")
    if candidate != candidate.strip():
        raise ValueError("excuse must not start or end with whitespace")


def main() -> None:
    vet_alibi(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as stream:
        reread = stream.read()
    if reread != LINE:
        raise RuntimeError("written excuse does not match LINE")
    print(LINE)


if __name__ == "__main__":
    main()
