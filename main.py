"""The Funniest One-Line Excuse for Forgetting a Birthday.

Remembering a birthday so hard yesterday that the brain filed it under done, with a sandwich.
"""

from pathlib import Path

LINE = (
    "I didn't forget your birthday - I remembered it so hard yesterday that my brain filed it under 'done' and celebrated you with a sandwich."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
