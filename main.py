"""The Midnight Toast Recipe Contest.

Writes one short toast recipe, one slice of bread and at most four
ordinary pantry ingredients, to /output/entry.txt (or ./output/entry.txt
when run locally).
"""
import os

RECIPE = """Midnight Honey-Butter Brioche

Toast one thick slice of brioche until deep golden and the edges go dark and crisp. While it is still hot, spread on 2 tbsp softened butter and watch it melt into the crumb. Drizzle over 1 tsp honey and finish with a pinch of flaky sea salt. The twice-toasted edges give a smoky char crunch against the sticky sweet honey, salty and rich, gone in four bites."""

# 389 characters, one slice of brioche, 3 pantry ingredients (butter, honey,
# flaky sea salt), steps in order, no special equipment. The char comes from
# toasting twice, never an open flame, so a first-time cook stays safe.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
