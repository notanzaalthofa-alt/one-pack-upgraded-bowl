"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The recipe is a fixed, deterministic string: no clock, no randomness,
no network, no file reads, pure standard library only.
"""

import os
import stat

RECIPE = (
    "SESAME-CHILLI INDOMIE, ONE PACK UPGRADED\n"
    "One 80 g pack Indomie Mi Goreng.\n"
    "Broth boost: 1 tsp each sesame oil, chilli crisp, soy sauce and peanut "
    "butter, 1/2 tsp rice vinegar, 60 ml noodle water.\n"
    "Protein: 60 g sliced chicken thigh. Vegetables: 40 g shredded cabbage, "
    "30 g spring onion. Egg: 1 jammy egg. Toppings: 1 tsp toasted sesame "
    "seeds.\n"
    "1. Boil 500 ml water; cook noodles 2 min, drain, keep 60 ml water.\n"
    "2. Medium heat: fry chicken 3 min until golden, add cabbage 1 min.\n"
    "3. Whisk the broth boost with the 60 ml water; toss noodles in 1 min.\n"
    "4. Soft-boil egg 6 min, cool, halve.\n"
    "Serve in a warm bowl: noodles, chicken, cabbage, egg, spring onion, "
    "sesame.\n"
    "Variations: swap chicken for 60 g firm tofu, fried crisp; swap vinegar "
    "for lime juice and add 20 g crushed peanuts.\n"
    "Tips: the kept noodle water makes the sauce cling; drain noodles fully "
    "so the bowl never goes soggy; serve at once, egg last, so the yolk "
    "stays runny."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"recipe is {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise SystemExit("recipe is only whitespace")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
