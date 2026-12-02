"""Midnight toast entry: writes the recipe text for the grader."""
import os
from pathlib import Path

TITLE = "Midnight Honey-Butter Brioche"
BODY = (
    "Toast one thick slice of brioche twice, until the surface turns deep "
    "golden and the rim crisps dark. Spread 2 tbsp softened butter over "
    "the hot crumb so it melts into every pocket. Drizzle 1 tsp honey in "
    "a thin ribbon, then scatter a pinch of flaky sea salt. Charred edges, "
    "sticky honey, salt and butter, gone in four bites."
)
RECIPE = TITLE + "\n\n" + BODY


def output_path():
    base = os.environ.get("OUTPUT_DIR", "/output")
    try:
        Path(base).mkdir(parents=True, exist_ok=True)
        return Path(base) / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main():
    target = output_path()
    target.write_text(RECIPE + "\n", encoding="utf-8")
    print("Wrote", len(RECIPE), "characters to", target)


if __name__ == "__main__":
    main()
