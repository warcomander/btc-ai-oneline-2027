"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. One line, no trailing newline. Deterministic:
every run produces byte-identical output.
"""

import os

LINE = (
    "In 2027 Bitcoin hits $200,000, and an AI agent buys its first "
    "Bitcoin with money it earned \u2014 then files its own tax return."
)


def main() -> None:
    # Gate: the sealed scorer accepts 1-180 UTF-8 characters, one line.
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
