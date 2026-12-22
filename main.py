"""Kitchen perfumery inspired by J'adore's public notes: pear, jasmine, ylang-ylang.

A short, simple DIY recipe with gram amounts, mixing order, maceration
time and a patch-test note. Writes the recipe to entry.txt.
"""

import os
from pathlib import Path

RECIPE = """Golden Hour — a kitchen perfume inspired by J'adore (about 30 ml)

Amounts, in grams (kitchen scale, 0.1 g):
- 0.6 g pear fragrance oil (the bright, juicy opening)
- 0.9 g jasmine (the white-flower heart)
- 0.5 g ylang-ylang (creamy, golden warmth)
- 0.3 g rose (rounds the edges)
- 0.2 g vanilla (the soft landing)
- 0.1 g cedarwood (so it lasts to hour six)
- 27 g perfumer's alcohol (90%+), added last

Mixing order: weigh the oils into a glass bottle heaviest first —
cedarwood, vanilla, rose, ylang-ylang, jasmine, pear on top. Swirl
one minute, add the alcohol, cap, shake gently thirty seconds.

Maceration: dark cupboard, 14 days, shake once a day. Day 3 sharp,
day 7 floral, day 14 sunlight on skin — and the pear comes back.

Patch test: one drop on the inner wrist, wait 24 hours; stop if it
itches or reddens. Keep from eyes and flames.
"""

NOTES = "Pear first impression, jasmine-ylang heart, vanilla-cedar base; grams, order, 14 days, patch test."


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
