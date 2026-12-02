#!/usr/bin/env python3
"""Midnight toast recipe: one slice of bread, four pantry ingredients.

This little midnight recipe writes a single toast entry for the contest.
The bread is named, the ingredients are counted, and the steps stay
beginner-friendly: crisp toast, nutty butter, honey, and chilli warmth.
"""

import os
from pathlib import Path

# The toast recipe text. Keep it tight, vivid, and under 600 characters.
RECIPE = (
    "Midnight Brown-Butter Honey-Chilli Toast\n"
    "Ingredients (4): 1 thick slice of sourdough bread; "
    "1 tbsp butter; 2 tsp honey; 1/2 tsp chilli flakes.\n"
    "1. Toast the bread until deep gold and crisp at the edges.\n"
    "2. Melt butter in a small pan over medium heat, swirling "
    "1-2 minutes until amber and nutty.\n"
    "3. Off the heat, stir in honey and chilli flakes; "
    "it will foam and turn glossy.\n"
    "4. Spoon slowly over the hot toast, letting it pool in the crumb. "
    "Rest 30 seconds, then eat while crackling, sweet, buttery "
    "and warmly spiced."
)


def main() -> None:
    """Write the midnight toast recipe to entry.txt in the output dir."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

