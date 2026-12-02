#!/usr/bin/env python3
"""Write the Midnight Honey-Butter Cinnamon Toast recipe to /output/entry.txt."""

import os

RECIPE = """Midnight Honey-Butter Cinnamon Toast

One thick slice of white bread. Butter, honey, ground cinnamon, and a pinch of flaky sea salt -- that's everything.

Toast the bread until golden at the edges and still soft in the middle. While it's hot, spread on a generous knob of butter and watch it melt into every crumb. Drizzle honey in slow ribbons so it pools in the nooks. Dust with cinnamon until it smells like a bakery at midnight, then finish with a pinch of flaky salt -- the salt turns the honey into caramel.

Eat it warm, sticky fingers and all. Two minutes, one knife to wash.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
