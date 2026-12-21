"""Snooze excuse: writes one funny line to /output/entry.txt."""

import os

LINE = (
    "Five more minutes and I'll wake up a better person - snooze me now "
    "and you get the sequel nobody asked for."
)
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "read-back does not match LINE"
    assert written.encode("utf-8").decode("utf-8") == LINE
    print(f"{written} ({len(written)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
