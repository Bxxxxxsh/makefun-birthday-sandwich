"""Excuse for forgetting a birthday, kept within 200 characters.

The defence is not forgetfulness but over-remembering: the birthday
was remembered so hard yesterday that the brain filed it as done,
and a sandwich stood in for the whole celebration.
"""

from pathlib import Path

CHARACTER_LIMIT = 200
DENIAL = "I didn't forget your birthday"
EXPLANATION = "I remembered it so hard yesterday that my brain filed it under 'done'"
CELEBRATION = "and celebrated you with a sandwich"
LINE = f"{DENIAL} - {EXPLANATION} {CELEBRATION}."


def build_entry_text() -> str:
    """Return the excuse as one line, checked against the limit."""
    text = LINE.strip()
    assert len(text) <= CHARACTER_LIMIT, len(text)
    assert "sandwich" in text
    assert "\n" not in text
    return text


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
