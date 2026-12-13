"""Bitcoin Next Friday: One Number, One Reason.

One exact number for Friday Dec 18, 2026, anchored to the Dec 13
spot print near $47,780: a short squeeze off the end of the ETF
outflow streak, capped by supply stacked at the round $50k level.
Gate: /output/entry.txt, UTF-8, 1-160 characters, not only whitespace.
Revised: $49,850 keeps the call checkable, dated, and just under $50k.
"""

import os

TEXT = "$49,850 next Friday (Dec 18): from $47,780 on Dec 13, ETF inflows ending a six-week outflow streak squeeze shorts, but the $50k supply wall caps the bounce."


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
