#!/usr/bin/env python3
"""Write the data2 one-liner entry to /output/entry.txt."""

import os

LINE = "Every variable is now data2 because I renamed the first one, all 2,847 tests still passed, and I saw no reason to stop."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the competition gate before writing: 1-200 characters,
    # UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt does not match the line byte-for-byte"
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
