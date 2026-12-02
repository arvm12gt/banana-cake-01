#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry generator.

Writes one complete classic banana cake recipe to /output/entry.txt.
Deterministic: the same text is produced on every run.
"""

RECIPE = (
    "One-Pound Banana Cake\n"
    "\n"
    "Flour 1 lb (454 g), butter 1 lb (454 g), sugar 1 lb (454 g), "
    "eggs 1 lb (454 g, about 9), very ripe bananas 1 lb (454 g, "
    "about 4, black skins).\n"
    "\n"
    "Heat oven to 180\u00b0C (350\u00b0F); butter and line two 23 cm round "
    "tins. Cream butter and sugar 4 minutes until pale. "
    "Mash bananas; beat in eggs one at a time. Fold in flour in two "
    "lots, until no streaks remain. Bake 50-60 min, until a "
    "skewer comes out clean and the tops spring back. Cool 10 min in "
    "the tins, then turn out.\n"
    "\n"
    "Golden outside, soft damp crumb, warm banana and brown "
    "butter in every bite.\n"
    "\n"
    "Variations: 1) Brown-butter walnut: brown the butter first, fold "
    "in 100 g walnuts. 2) Spiced cocoa: swap 30 g flour for "
    "cocoa, add 1 tsp cinnamon.\n"
    "\n"
    "Tips: 1) Moist crumb: weigh the eggs - too much dries the cake; "
    "underbake by 2 min rather than overbake. 2) Even rise: stop "
    "folding once the flour disappears, or the middle sinks. "
    "3) Banana flavour: only black-skinned bananas bake through; "
    "yellow ones taste faint."
)


def main() -> None:
    text = RECIPE.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
