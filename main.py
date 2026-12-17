"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

ENTRY = (
    "Weigh 100g coarse coffee (sea-salt size)+500g cold water (1:5) in jar; "
    "stir, fridge 16h. Paper-filter, never squeeze grounds. "
    "Mix 1 part concentrate+2 parts water/milk over ice."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
