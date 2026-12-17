#!/usr/bin/env python3
"""Space 343: one-line excuse from an umbrella that vanished in the rain.

Writes the entry to /output/entry.txt (falling back to ./entry.txt when
/output is not writable) and prints it.
"""

import os
import sys

ENTRY = (
    "I didn't vanish \u2014 the wind flipped me inside out and whispered, "
    '"You could be a kite," so I chose flight over another broken rib.'
)


def validate(text: str) -> str:
    """Return the cleaned entry, or raise ValueError if it breaks the rules."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    # Competition window is 1-280 characters; 280 is a ceiling, not a target.
    if not 1 <= len(cleaned) <= 280:
        raise ValueError(f"entry is {len(cleaned)} characters; allowed range is 1-280")
    return cleaned


def write_entry(text: str) -> str:
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return path
        except OSError as error:  # not writable here; try the next candidate
            last_error = error
    raise last_error


def main() -> int:
    entry = validate(ENTRY)
    write_entry(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
