#!/usr/bin/env python3
"""Perfect Omelette entry (Python 3.13, standard library only).

Assembles the recipe from named sections (title, ingredients, steps,
variations, tips) and writes it to /output/entry.txt. MAKEFUN_OUTPUT_DIR
stands in for /output outside the grader's container. Deterministic:
no network, no clock, no randomness, so both graded runs write
identical bytes.

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

TITLE = "Golden Miso-Corn Cheese Omelette"
META = "Serves 1, 5 min, 20cm non-stick pan."

INGREDIENTS = [
    "3 eggs",
    "1 tbsp milk",
    "1 tsp white miso",
    "1/4 tsp salt, pinch black pepper",
    "10g butter",
    "60g sweetcorn, drained",
    "1 spring onion, sliced",
    "30g grated Cheddar",
]

STEPS = [
    "Whisk eggs, milk, miso, salt, pepper 20 sec until no white streaks.",
    "Medium-low heat: melt butter 30 sec until foaming, not brown. Add corn 1 min.",
    "Pour eggs in. Stir gently 30 sec, then tilt pan to fill gaps.",
    "Low heat 2 min until edges set, centre glossy. Scatter cheese + onion.",
    "Fold in half, slide onto warm plate. Rest 30 sec. Eat at once.",
]

VARIATIONS = [
    "Kimchi-cheese: swap corn for 60g chopped kimchi, add 1/2 tsp gochugaru.",
    "Salmon-dill: swap corn+Cheddar for 40g smoked salmon, 1 tbsp cream cheese, 1 tsp dill.",
]

TIPS = [
    "Whisk just to combine; over-whisking toughens eggs.",
    "Keep heat low, stop while centre is glossy; carryover finishes it, never rubbery.",
    "Warm plate + 30-sec rest keeps it fluffy and golden.",
]


def build_entry():
    """Join the named sections into the final recipe text."""
    ingredient_block = "\n".join("- " + item for item in INGREDIENTS)
    step_block = "\n".join(
        "{}. {}".format(number, text) for number, text in enumerate(STEPS, start=1)
    )
    variation_block = "\n".join(
        "{}. {}".format(number, text)
        for number, text in enumerate(VARIATIONS, start=1)
    )
    tip_block = "\n".join(
        "{}. {}".format(number, text) for number, text in enumerate(TIPS, start=1)
    )
    return (
        TITLE + "\n" + META + "\n\n"
        + "Ingredients:\n" + ingredient_block + "\n\n"
        + "Steps:\n" + step_block + "\n\n"
        + "Variations:\n" + variation_block + "\n\n"
        + "Tips:\n" + tip_block + "\n"
    )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
