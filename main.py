"""One line to your boss you'd never send.

The joke is built from three painfully recognisable details stacked in
escalating order: the idea presented as the boss's own at the all-hands,
the deck renamed final_v7_REAL, and the 2am ping asking what slide 3
meant. Each detail is specific enough to feel typed-and-deleted, and
the last one lands the punchline: the boss stole the credit without
even understanding the work.
"""

import os

LINE = (
    "Loved the all-hands where you presented my idea as yours, "
    "renamed it final_v7_REAL, then pinged me at 2am to ask "
    "what slide 3 meant."
)


def main() -> None:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
