"""Baccarat Rouge 540 home recipe (inspired-by, original blend).

Writes one short DIY recipe to /output/entry.txt. The recipe text is
baked in as a constant: the grader sandbox has no network.
"""

import os

RECIPE = (
    "BR540 at home - an original inspired-by blend.\n"
    "\n"
    "YOU NEED: saffron and jasmine absolutes, amberwood accord, ambergris "
    "tincture 3%, fir balsam, cedarwood Virginia, ambroxan 10%, oakmoss "
    "absolute, sugar-cane extract, perfumer's alcohol, a 10 ml amber bottle.\n"
    "\n"
    "BLEND (10 ml concentrate), in order - drops, 20 drops = 1 ml: saffron 4, "
    "jasmine 12, amberwood 20, ambergris 20, fir balsam 16, cedarwood 24, "
    "ambroxan 10% 30, oakmoss 4, sugar-cane extract 10. Top up with "
    "perfumer's alcohol to 10 ml; cap, shake 30 sec.\n"
    "\n"
    "MACERATE 4 weeks cool and dark, shaking twice weekly. Dilute: 2 ml "
    "concentrate + 8 ml perfumer's alcohol = 10 ml eau de parfum (20%). Rest "
    "1 more week.\n"
    "\n"
    "WEAR: 2 sprays on pulse points; patch-test first. Store cool, dark, "
    "upright; use within 12 months. Sweet saffron over jasmine, warming to "
    "amberwood-ambergris, drying to balsamy cedar, sugared and mossy. If "
    "sharp, wait a week - ambroxan and oakmoss need time to round off.\n"
)


def main() -> None:
    # Gate: the entry must be 1-1000 UTF-8 characters, not only whitespace.
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
