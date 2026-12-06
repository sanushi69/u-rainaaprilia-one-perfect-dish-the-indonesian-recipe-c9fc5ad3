#!/usr/bin/env python3
"""One Perfect Dish: Garang Asem Ayam (Central Java).

Writes the single recipe to /output/entry.txt.
"""
import os

RECIPE = """GARANG ASEM AYAM \u2014 Central Java, serves 4. Sour-spicy chicken steamed in banana leaf.
Ingredients: 800 g chicken thighs, bone-in; 3 belimbing wuluh, sliced; 2 tomatoes, wedged; 200 ml coconut milk; 2 stalks lemongrass, bruised; 4 kaffir lime leaves; 3 cm galangal, sliced; 8 shallots; 4 garlic cloves; 5 bird's eye chilies, whole; 1 tsp salt; 1/2 tsp sugar; banana leaves, softened over flame.
Blend shallots, garlic and 2 chilies to a coarse paste. Rub into the chicken with salt and sugar; rest 15 minutes. Fold chicken, belimbing, tomato, lemongrass, galangal, lime leaves and remaining chilies into banana-leaf parcels; pour in the coconut milk and pin shut with toothpicks. Steam over high heat 35 minutes until the chicken is tender and the juices run clear. Rest 5 minutes, then open at the table: the leaf gives up a rush of sour lemongrass steam, and the meat falls off the bone into a pale, tangy broth."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
    print(f"\n[chars: {len(RECIPE)}]")

if __name__ == "__main__":
    main()
