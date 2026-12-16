"""The 2024 TODO Alibi: one deadpan excuse, written to /output/entry.txt.

The angle: the stale TODO stopped being technical debt the moment Legal
quoted it in audits as proof the team knew about the bug. Deleting it is
no longer cleanup; it is destroying evidence, and Legal has already asked
twice for the attempts to stop. Deadpan ownership, one breath, no shrug.
"""

import os

LINE = (
    "Legal quoted my 2024 TODO in 2 audits as proof we knew, so deleting "
    "it isn't cleanup anymore \u2014 it's destroying evidence, and "
    "they've asked me twice to stop trying."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
