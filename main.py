import os

# Advice for a fresh start, one sentence.
LINE = (
    "Keep today embarrassingly small: shower, sunlight, "
    "one errand — momentum loves a finish line it can reach."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
