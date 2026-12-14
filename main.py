"""Name a Tiny Holiday for Today.

A holiday name plus a one-line way to celebrate it, at most 140
characters total, written to /output/entry.txt.
"""
import os

LINE = (
    "Almost Day: pick one thing you nearly did — text the friend, water "
    "the plant, send the draft — and actually finish it before dinner."
)

assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
