"""make.fun "Hot Take" entry: write one line to /output/entry.txt."""

import os

TAKE = "If the same agent wrote the code and the tests, green just means it agrees with itself."


def main() -> None:
    assert 1 <= len(TAKE) <= 199 and TAKE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAKE)


if __name__ == "__main__":
    main()
