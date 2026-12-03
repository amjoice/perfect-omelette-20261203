#!/usr/bin/env python3
"""Golden Miso-Corn Cheese Omelette — make.fun entry program.

Writes one fixed recipe text to entry.txt inside the output folder.
The grader mounts that folder at /output; for local runs set
MAKEFUN_OUTPUT_DIR to any writable directory. Pure standard library,
fully deterministic: repeated runs always emit the same bytes.

    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

RECIPE = {
    "title": "Golden Miso-Corn Cheese Omelette",
    "meta": "Serves 1, 5 min, 20cm non-stick pan.",
    "ingredients": (
        "3 eggs",
        "1 tbsp milk",
        "1 tsp white miso",
        "1/4 tsp salt, pinch black pepper",
        "10g butter",
        "60g sweetcorn, drained",
        "1 spring onion, sliced",
        "30g grated Cheddar",
    ),
    "steps": (
        "Whisk eggs, milk, miso, salt, pepper 20 sec until no white streaks.",
        "Medium-low heat: melt butter 30 sec until foaming, not brown. Add corn 1 min.",
        "Pour eggs in. Stir gently 30 sec, then tilt pan to fill gaps.",
        "Low heat 2 min until edges set, centre glossy. Scatter cheese + onion.",
        "Fold in half, slide onto warm plate. Rest 30 sec. Eat at once.",
    ),
    "variations": (
        "Kimchi-cheese: swap corn for 60g chopped kimchi, add 1/2 tsp gochugaru.",
        "Salmon-dill: swap corn+Cheddar for 40g smoked salmon, 1 tbsp cream cheese, 1 tsp dill.",
    ),
    "tips": (
        "Whisk just to combine; over-whisking toughens eggs.",
        "Keep heat low, stop while centre is glossy; carryover finishes it, never rubbery.",
        "Warm plate + 30-sec rest keeps it fluffy and golden.",
    ),
}

SECTION_ORDER = ("ingredients", "steps", "variations", "tips")
SECTION_HEADINGS = {
    "ingredients": "Ingredients:",
    "steps": "Steps:",
    "variations": "Variations:",
    "tips": "Tips:",
}


def _bulleted(items):
    """Render items as dash-prefixed lines."""
    return "\n".join(f"- {item}" for item in items)


def _numbered(items):
    """Render items as 1-based numbered lines."""
    lines = []
    for position, item in enumerate(items, start=1):
        lines.append(f"{position}. {item}")
    return "\n".join(lines)


def _render_section(key):
    """Render one recipe section including its heading."""
    body = _bulleted(RECIPE[key]) if key == "ingredients" else _numbered(RECIPE[key])
    return f"{SECTION_HEADINGS[key]}\n{body}"


def assemble_recipe():
    """Assemble header plus ordered sections into the entry text."""
    header = f"{RECIPE['title']}\n{RECIPE['meta']}"
    rendered = [_render_section(key) for key in SECTION_ORDER]
    return header + "\n\n" + "\n\n".join(rendered) + "\n"


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(assemble_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
