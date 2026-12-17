import os

ENTRY = """Velvet Vanilla Coffee Simmer

Ingredients: 750 ml water; 2 tbsp coarse dark roast coffee; 1.5 tsp vanilla extract, divided; 1 tbsp brown sugar; 5 cm cinnamon stick; 2 orange peel strips, no pith; 2 cracked cardamom pods; 1 tsp cocoa powder; 1/8 tsp salt.

Steps: 1. Add all but vanilla to a pan. 2. Heat on low to 85 to 90 C, small bubbles only; boiling turns coffee harsh. 3. Simmer uncovered 15 minutes, stir twice, top up to at least 600 ml with hot water. 4. Off heat, add 1 tsp vanilla, rest 5 minutes, add 0.5 tsp. Room scent only; do not drink or apply to skin. Discard after use.

Scent: silky vanilla cream over roasted coffee, caramel and cocoa depth, soft cinnamon and cardamom, bright orange lift. Luxurious, cosy and clean, not sweet, with vanilla and coffee in balance.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
