"""One-line excuse for forgetting a birthday (137 of 200 characters).

Remembered so hard yesterday that the brain filed it under done, sandwich and all.
"""

from pathlib import Path

LINE = (
    "I didn't forget your birthday - I remembered it so hard yesterday "
    "that my brain filed it under 'done' and celebrated you with a sandwich."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
