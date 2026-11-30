"""One Word for Monday — writes the replacement name for Monday.

The entry is a single word: "Morrow", the old word for tomorrow and the
morning. It is short, brisk, and also a real surname, so it reads as a name
on a calendar and slides into any sentence where Monday would go
("Happy Morrow!", "See you on Morrow", "Morrow morning").

The program is deterministic: it writes the same bytes on every run.
"""

import os

WORD = "Morrow"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = WORD
    assert 1 <= len(text) <= 20, "entry must be 1-20 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert " " not in text, "entry must be a single word with no spaces"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
