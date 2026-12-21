"""Write one sleepy excuse to /output/entry.txt.

The line asks an alarm for five more minutes: the speaker spent the
night dreaming of being awake and refuses to do today twice.
"""

import os

LINE = (
    "Five more minutes, please — I spent the night dreaming "
    "I was awake, and I'm not doing today twice."
)


def main() -> None:
    # Gate guard: one sentence, 1-200 characters, asking for five minutes.
    assert 1 <= len(LINE) <= 200
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert "five more minutes" in LINE.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
