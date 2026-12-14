"""Friday Force-Push Excuses entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives
for force-pushing to main on a Friday.
"""

import os

LINE = (
    "Sorry, I force-pushed main this Friday: 'never deploy on Friday' "
    "fell out of my context window to make room for this apology."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
