# Unionized With the Printer
"""Unionized With the Printer: write the one-line entry to /output/entry.txt."""

import os

LINE = "Out of office for New Year's Day — this auto-reply is the only colleague who came in, and it has already unionized with the printer."
LIMIT = 280


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
