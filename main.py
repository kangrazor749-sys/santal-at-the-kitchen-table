"""Write the DIY Santal-style perfume recipe to /output/entry.txt.

Grams for a 100g batch, mixing and maceration steps, curing time and a
patch-test warning, under the gate's 1000-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TEXT = """DIY Santal-style perfume, 100g batch (inspired by, not the original):
Sandalwood oil 12g, cedarwood 6g, cardamom 2g, iris butter 3g, violet leaf 1g, ambroxan 8g, leather accord 2g, papyrus 2g, perfumer alcohol 64g.
1) Weigh oils into a clean glass bottle. 2) Add alcohol, swirl gently. 3) Rest in a dark cupboard 2 weeks, shaking every other day. 4) Chill overnight, filter through a coffee filter, bottle.
Cure 14 days minimum; longer is smoother. Patch test on inner arm 24h before wearing; keep away from eyes, flames and children."""


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"recipe is {len(TEXT)} characters, over the cap")
    # Same bytes on both grader runs: one fixed text, nothing generated.
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"macerating: {len(TEXT)} characters")


if __name__ == "__main__":
    main()
