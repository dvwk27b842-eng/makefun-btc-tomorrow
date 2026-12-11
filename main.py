"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for tomorrow (2026-12-12)
to /output/entry.txt.
"""

import os

ENTRY = (
    "Bitcoin closes December 12 at $45,850, as the Fed's December 9 "
    "rate hike finally cracks $46,000 support."
)

MAX_CHARS = 160
OUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
