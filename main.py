"""Last Ferry — entry writer for The Hundred-Play Pitch Jam (make.fun).

Writes the four-line pitch to /output/entry.txt (UTF-8 plain text).
The pitch is the deliverable; this program only validates and writes it.
"""

import os
import sys

ENTRY = """Name: Last Ferry
Hook: Rising river, a 400-kilo boat, and a foggy shore begging for one seat too few.
Core loop: In 30 seconds you sweep your lamp over Pier 9, weigh each plea (Bram, 92 kg, "I deserted"; Sari, 54 kg, hiding a fever), and pull the lever: board them or sail past.
Why replay: Sail past Bram and on Night 12 Sari returns in his coat, asking for two seats; fog, current and cargo shift nightly, and the manifest closes on Night 100, when the first soul you left rows out to meet you."""

MAX_CHARS = 800
MAX_WORDS = 120
EXPECTED_LINES = 4


LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def validate(text):
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry over 800 characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry over 120 words")
    lines = text.splitlines()
    if len(lines) != EXPECTED_LINES:
        raise ValueError("entry must be exactly four lines")
    for line, label in zip(lines, LABELS):
        if not line.startswith(label):
            raise ValueError(f"line must start with {label!r}: {line!r}")


def emit(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = emit(ENTRY, out_dir)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
