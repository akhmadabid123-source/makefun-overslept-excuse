"""Entry for the make.fun bounty 'The Funniest Excuse You Overslept With'.

Writes one oversleeping excuse (1-120 characters) to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "My sleep app flunked last night at 61, so I stayed in bed for makeup "
    "sleep until my grade reached a passing 70."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
