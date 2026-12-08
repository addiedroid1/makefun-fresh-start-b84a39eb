import os

# Advice for a fresh start, one sentence.
LINE = (
    "Shrink today until it fits the strength you actually have: "
    "shower, sunlight, one errand — then stop, proudly."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
