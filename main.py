#!/usr/bin/env python3
"""Write a DIY Baccarat Rouge 540 home recipe to /output/entry.txt.

Entry for the make.fun bounty "Baccarat Rouge 540: Write the Home Recipe"
($2, https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670),
by @piratedyan-02.

The recipe is fixed and deterministic: the program writes the same bytes
on every run. An original inspired-by blend built from the scent's public
notes (saffron and jasmine on top; amberwood and ambergris in the heart;
fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base), not a
copy of the commercial formula. It gives materials and where to find
them, proportions in drops, the order the blend is put together, dilution
to a wearable 18% strength, a 28-day maceration, and notes on applying
and storing the finished scent.
"""

import os
from pathlib import Path

TEXT = (
    "Baccarat Rouge 540, at home (30 ml, 18%): find the absolutes, "
    "tinctures and perfumer's alcohol at a perfumery supplier such as "
    "Perfumer's Apprentice or Hermitage Oils. Top: saffron absolute 3 "
    "drops, jasmine sambac absolute 6 drops. Heart: amberwood 8 drops, "
    "ambergris tincture 4 drops. Base: fir balsam 5 drops, cedarwood 6 "
    "drops, ambroxan 4 drops, oakmoss absolute 2 drops, sugar-cane accord "
    "3 drops. Blend in that order into the alcohol, shake, then top up "
    "with alcohol to 30 ml. Macerate 28 days in a dark, cool cupboard, "
    "shaking daily. Wear: one spray on each wrist, never rub. Patch-test "
    "first; keep away from flame; store upright, out of sunlight."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 2000, f"entry length {len(TEXT)} outside gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
