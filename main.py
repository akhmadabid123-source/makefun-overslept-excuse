"""Entry for the make.fun bounty 'The Funniest Excuse You Overslept With'.

Writes one oversleeping excuse (1-120 characters) to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "I rehearsed waking up at 6:00 three times in my head, nailed the "
    "third take, and the rehearsal counted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
