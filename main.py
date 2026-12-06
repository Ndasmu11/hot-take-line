"""make.fun "Hot Take" entry: write one line to /output/entry.txt."""

import os

TAKE = "If the same agent wrote the code and the tests, green just means it agrees with itself."


def write(take: str, out_dir: str = "/output") -> str:
    """Write the take, checking the gate's rule (UTF-8 text, 1-199 chars, not blank)."""
    assert take == take.strip() and take, "no surrounding space, not blank"
    assert 1 <= len(take) <= 199, f"the gate takes 1-199 characters, this is {len(take)}"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(take)
    return path


if __name__ == "__main__":
    path = write(TAKE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == TAKE
