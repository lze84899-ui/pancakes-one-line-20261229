"""One-Line Recipe for the Perfect Pancakes.

Writes one cookable pancake recipe sentence to /output/entry.txt.
"""
import os

LINE = (
    "Stir 1 cup flour, 2 tsp baking powder, 1/2 tsp soda/salt into "
    "3/4 cup buttermilk (4:3 flour:liquid), 1 yolk, 2 tbsp brown "
    "butter; rest 10 min, fold whipped white, fry med-low, flip at "
    "popped bubbles."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
