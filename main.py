import os

LINE = (
    "I got trapped in a rogue IKEA display kitchen and the staff "
    "legally adopted me before I could find the exit."
)
LIMIT = 200


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT and "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
