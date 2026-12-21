"""Gravity Started It, Obviously.

The cat addresses its owner by name, itemizes the vase, and
pleads science instead of guilt. The final clause reveals the
real motive: the mantel was blocking a scheduled staring spot.
"""

import os

ENTRY = (
    "Listen, Karen, I did not knock your $85 vase off the mantel "
    "at 3:07 a.m.; I tapped it twice for science, gravity did the "
    "paperwork, and it was blocking my 4 a.m. staring spot."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "the brief caps the excuse at 280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
