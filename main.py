"""Funniest One-Line Alarm Clock Review.

Final (v2): review-blurb voice, the denial stamp lands last;
91 of 140 characters.
"""

import os

TEXT = (
    "Five stars: a metallic banshee that screams at dawn to announce "
    "my dreams have been denied."
)

LIMIT = 140


def check(text):
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
