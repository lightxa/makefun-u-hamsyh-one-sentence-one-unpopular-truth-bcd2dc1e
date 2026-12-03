"""One Sentence, One Unpopular Truth.

Writes a single original sentence to /output/entry.txt.
Pure stdlib, deterministic, no network.
"""

import os

TRUTH = (
    "Everyone has a drawer full of cables for devices they threw away "
    "three years ago, and nobody will ever throw the cables away."
)

# Why this line: one concrete incident (the junk-cable drawer) with one
# counted detail (three years), deadpan, no advice, no explanation, and a
# habit almost everyone has but almost nobody admits out loud.


def main() -> None:
    text = TRUTH.strip()
    if not text or len(text) > 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.endswith("."):
        raise ValueError("entry must end with a single period")
    body = text[:-1]
    if any(ch in body for ch in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if not all(ch.isprintable() or ch == " " for ch in text):
        raise ValueError("entry must be printable text")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
