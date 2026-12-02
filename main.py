import os
from pathlib import Path


RECIPE = """Midnight Honey-Butter Brioche

Toast a thick slice of brioche until the edges turn crisp and golden.
Spread 2 tbsp of soft butter over the warm surface so it melts into the crumb.
Return the slice to the toaster or a dry pan and toast it a second time, just until the butter foams lightly and the crust deepens.
Drizzle 1 tsp of honey over the top in a thin ribbon.
Scatter a pinch of flaky sea salt over the honey, then eat it at once while the middle stays soft and warm.
"""


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
