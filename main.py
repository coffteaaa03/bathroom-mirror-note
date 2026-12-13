import os

ENTRY = "Brush the back ones too, Leo \u2014 Dr. Patel counts. Pancakes at 7:30, red cap by the door, proud of you already. Dad"


def main():
    # Gate: one line of 1-140 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
