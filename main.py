#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- a make.fun bounty entry.

The program holds one complete recipe and writes it to the file the
harness reads. Before writing it checks the text against the bounty
gate, so a bad edit fails loudly here instead of on the server.
"""

import os
import sys

MAX_CHARS = 1000

RECIPE = """Golden Pound Banana Cake
One pound (454 g) each: plain flour, soft butter, caster sugar, eggs (about 8), very ripe bananas (about 4, skins nearly black). Plus 1 tsp baking soda, 1 tsp cinnamon, 1/2 tsp salt, 1 tsp vanilla.
Heat oven to 175°C (350°F). Grease and line a 23 cm loaf tin. Mash bananas with vanilla until almost smooth. Beat butter and sugar 4 min until pale and fluffy, add eggs one at a time, then fold in flour, soda, cinnamon and salt, then the bananas — stop as soon as no dry flour shows. Bake 55–65 min until a skewer comes out with moist crumbs. Cool 10 min in the tin, then on a rack.
Variations: fold in 100 g dark chocolate chunks and a pinch of chilli; or swap half the sugar for brown sugar and add 80 g toasted walnuts.
Tips: 1) Black-spotted bananas are the flavour — underripe ones bake bland. 2) Don't overmix once flour goes in, or the crumb turns tough. 3) Tent foil over the top after 40 min so it rises evenly and never burns."""


def gate(text):
    """Refuse any text that would fail the bounty gate."""
    if not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main():
    # Strip only the wrapper newlines: the recipe's own line breaks
    # are part of the entry and stay exactly as written above.
    text = RECIPE.strip("\n")
    gate(text)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
