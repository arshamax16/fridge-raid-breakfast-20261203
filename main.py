#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein breakfast recipe
to /output/entry.txt (UTF-8, 1-1000 characters).
"""

import os

ENTRY = """THE GOLDEN FRIDGE-RAID SCRAMBLE
10 minutes · 1 pan · ~$1.20 · ~24 g protein

INGREDIENTS (1 serving)
- 2 eggs
- 1 slice bread, torn into chunks
- 30 g grated cheese (any hard cheese)
- 60 g frozen spinach (a big handful)
- 1 tbsp butter or oil
- Salt, black pepper, chilli flakes

STEPS
1. Melt the butter in a pan over medium heat. Tip in the spinach and cook 2 minutes until thawed and steaming.
2. Beat the eggs with a pinch of salt and pepper, then pour over the spinach and stir slowly.
3. When the eggs are half set, scatter in the bread chunks and cheese. Fold gently for 1 minute until the cheese melts, then take it off the heat while the eggs are still glossy.
4. Slide onto a plate, dust with chilli flakes, and eat straight away.

WHY IT WORKS: salty melted cheese, buttery egg and a little chilli heat; bread chunks soak up the pan juices and spinach keeps it fresh -- a proper hot breakfast from whatever the fridge had left."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
