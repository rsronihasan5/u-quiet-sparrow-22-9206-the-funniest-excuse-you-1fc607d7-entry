"""Entry for the make.fun competition u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.

Writes the single judged line to /output/entry.txt after validating
the gate: UTF-8 text, 1-120 characters, not only white space.
Standard library only. Never removes the output directory itself;
only the entry file inside it is written.
"""

import os
import sys

ENTRY = "At 7:00 my smartwatch scored my sleep 62/100 and said 'improve immediately,' so I took the medical advice until 9:40."
MAX_CHARS = 120
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write atomically-ish via a temp file in the same directory so a
    # populated /output keeps every other file untouched.
    tmp = OUTPUT_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.replace(tmp, OUTPUT_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
