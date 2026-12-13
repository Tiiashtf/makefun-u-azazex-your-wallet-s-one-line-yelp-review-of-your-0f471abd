import os

LINE = "★☆☆☆☆ Opened me at 2:13 a.m. for a $47 'emergency' garlic press, then renewed the meditation app he hasn't breathed near since March — I'm leather, not his lifestyle sponsor."

def main():
    # Gate: one line, 1-199 characters. Fail loudly rather than ship invalid.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
