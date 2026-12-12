"""Monday Morning Excuses Marathon entry.

Writes one short excuse for being late on a Monday morning to
/output/entry.txt, where the judge reads it.
"""

import os

EXCUSE = (
    "Sorry I'm late — my front door updated its firmware at 7:58, "
    "rejected my face, accepted my neighbour Mrs. Patel's, so I waited "
    "on the landing while she let me out of my own flat."
)


def main() -> None:
    # The gate accepts 1 to 280 characters; keep the excuse inside it.
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
