#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one single-sentence BTC/USD close call for tomorrow to
/output/entry.txt.
"""

import os

LINE = "BTC closes tomorrow at $44,400 \u2014 the options-expiry pin releases, dealers stop defending $46,000, and the Bitfinex floor gets its first real test."


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
