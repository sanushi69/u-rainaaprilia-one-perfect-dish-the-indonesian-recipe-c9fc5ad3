#!/usr/bin/env python3
"""Entry 2 for One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe - Arsik Ikan Mas, Batak carp simmered
in andaliman and torch ginger from Lake Toba, North Sumatra - to
/output/entry.txt. The text is fixed: every run writes the same bytes.
"""
import os

RECIPE = """ARSIK IKAN MAS — Batak carp in andaliman and torch ginger (Lake Toba, North Sumatra)

For 4: 2 carp (ikan mas), 600 g total, cleaned and scored; 1 tbsp andaliman, lightly crushed; 1 torch-ginger bud (kecombrang), thinly sliced; 3 cm turmeric; 5 shallots; 3 garlic cloves; 3 candlenuts; 2 lemongrass stalks, bruised; 3 kaffir-lime leaves; 2 tomatoes, wedged; 1 tsp salt; 500 ml water.

1. Pound shallots, garlic, turmeric and candlenuts to a smooth paste.
2. Rub the paste and salt into the fish; rest 10 minutes.
3. Lay lemongrass and lime leaves in a wide pan, set the fish on top, scatter andaliman, kecombrang and tomato.
4. Pour in the water, bring to a boil, then simmer covered on medium-low 25 minutes, until the sauce thickens and the flesh flakes at the thickest part.
5. Rest 5 minutes off the heat.

The andaliman leaves a citrus tingle on the tongue, the kecombrang smells floral and green, and the carp turns buttery in its golden, peppery broth. Serve hot with steamed rice."""

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main():
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Read back and enforce the competition gate: UTF-8 text of 1 to 1000
    # characters, not only white space. Fail loudly instead of shipping
    # an entry the scorer would refuse.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == RECIPE, "written entry differs from the recipe"
    assert 1 <= len(written) <= 1000, "entry outside the 1-1000 char gate"
    assert written.strip(), "entry is only white space"


if __name__ == "__main__":
    main()
