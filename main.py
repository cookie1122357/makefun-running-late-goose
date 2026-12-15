import os

LINE = (
    "A municipal goose mistook my briefcase for a diplomatic pouch, and "
    "I had to negotiate its release through a hedge with one breadstick "
    "and no interpreter."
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
