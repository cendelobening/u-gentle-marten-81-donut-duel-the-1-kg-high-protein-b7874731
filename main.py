#!/usr/bin/env python3
"""Donut Duel: 1 kg high-protein flour donut recipe.

Writes the complete recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to /output/entry.txt). Pure Python standard library.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS — crisp outside, pillowy inside (makes ~24)

INGREDIENTS: 1kg high-protein flour, 11g instant yeast, 90g sugar, 3 eggs, 480ml warm milk, 80g soft butter, 12g salt.

1. MIX: Dissolve yeast + sugar in 40C milk, rest 10 min until foamy. Add flour, eggs, salt; knead 10 min until it pulls from bowl.
2. BUTTER: Work in butter, knead 8 min more until smooth, elastic, windowpane.
3. PROOF: Cover, rise 60-90 min at 28C until doubled; poke test: dent springs back slowly.
4. SHAPE: Roll 1.5cm thick, cut 8cm rings, rest 30 min at 28C until puffy.
5. FRY: Oil 175C, 3-4 at a time, 60-90 sec per side until golden. Drain on a rack.

TOPPINGS: (1) Vanilla glaze: 200g icing sugar + 3 tbsp milk + 1 tsp vanilla. (2) Cinnamon sugar: 100g sugar + 2 tsp cinnamon, toss warm donuts.

TIPS: (1) Oil at 175C: cooler soaks grease, hotter browns raw centres. (2) Do not over-proof: puffy, not collapsed, or they deflate. (3) Cool on a rack and glaze warm; sealed box keeps them soft 2 days.
"""


def main():
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"gate: {len(text)} chars"
    assert text.strip(), "gate: only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "verify: read-back mismatch"
    print(f"wrote {path}: {len(text)} chars, mode 0644")


if __name__ == "__main__":
    main()
