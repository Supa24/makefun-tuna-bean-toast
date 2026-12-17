"""Midnight Pantry Rescue: a no-cook card from two cans and stale bread."""

CARD = """Midnight Tuna-White Bean Smash on Crispy Toast
Serves 1 in 8 minutes; the only cooking is toast.

Ingredients
1 can tuna (145 g), drained
120 g canned white beans, drained and rinsed
1 tbsp olive oil, plus extra for the toast
2 tsp lemon juice or vinegar
1 tsp Dijon mustard
1/4 tsp chilli flakes, 1/4 tsp salt, black pepper
2 thick slices bread
Optional: 1 tbsp chopped pickles or capers

Method
1. Toast the bread 2 minutes per side until crisp at the edges. Drizzle with olive oil.
2. Mash half the beans with a fork until creamy; fold the rest in whole.
3. Flake in the tuna. Stir in oil, lemon, mustard, chilli, salt and plenty of pepper.
4. Taste: bright first, salty second. Add lemon before adding more salt.
5. Pile onto the toast, scatter pickles or capers, eat at once.

Pro tip: mashing only half the beans makes a creamy binder with no mayo, while the whole beans stop the smash turning to paste."""


def main() -> None:
    import os

    assert 600 <= len(CARD) <= 950, "card stays scannable at midnight"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
