"""Midnight Red Lentil Coconut Curry: a pantry rescue recipe card.

No-soak red lentils collapse into coconut milk in one small pot; the
pro tip blooms the curry powder in oil before any liquid. Stdlib only.
"""

import os

CARD = """Midnight Red Lentil Coconut Curry (1 hungry bowl, 15 minutes)
You need: 75g red lentils (no soak), 200ml coconut milk, 100ml water, 1 tbsp curry powder, 1 tbsp tomato paste, 1 tbsp oil, 1/2 tsp salt, 1 tsp vinegar or lime juice, rice or bread to serve.
1. Heat the oil in a small pot on medium; fry the curry powder and tomato paste 30 seconds until dark red and fragrant.
2. Add lentils, coconut milk and water. Simmer gently, lid ajar, 12 minutes, stirring twice, until the lentils collapse into a thick sauce; splash in water if it catches.
3. Off the heat, stir in the salt and vinegar. Rest 2 minutes, then spoon over rice or mop up with bread.
Pro tip: bloom the spices in oil before any liquid. Thirty seconds turns dusty curry powder into deep, rounded flavour that no extra simmering can fake."""


def main() -> None:
    assert 600 <= len(CARD) <= 1000, len(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
