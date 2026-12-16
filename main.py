# Kitchen candle: an original inspired-by recipe from public scent notes.
# The program writes the finished recipe card for the judge.
import os

TITLE = "Mahogany Teakwood-Inspired Candle (original blend, not the proprietary formula)"

# One 200 ml jar, about 75 mm across. Weights are for a kitchen scale.
INGREDIENTS = [
    "170 g soy-coconut container wax",
    "14 g fragrance oils total (8% of the wax weight):",
    "  6 g rich mahogany, 4 g black teakwood,",
    "  2.5 g dark oak, 1.5 g frosted lavender",
    "1 cotton wick, CD-12 size (about 1 g), for a 75 mm jar",
]

STEPS = [
    "1. Stick the wick to the centre of a clean, dry 200 ml jar; hold it upright with a peg across the rim.",
    "2. Melt the wax in a jug in a pan of simmering water (never direct heat) to 75 C, stirring now and then.",
    "3. Take it off the heat, cool to 60 C, add all 14 g fragrance, and stir slowly for 2 minutes so it binds.",
    "4. Pour at about 55 C in one steady stream, leaving 1 cm headspace; tap the jar gently to release bubbles.",
    "5. Leave undisturbed 24 hours, trim wick to 5 mm, then cure 10-14 days before burning for full throw.",
]

SAFETY = "Safety: burn on a heatproof surface, never leave it unattended, and stop after 4 hours or when 1 cm of wax remains."


def build_recipe():
    lines = [TITLE, "", "Makes one 200 ml candle. You need:"]
    lines.extend("- " + item if not item.startswith(" ") else item for item in INGREDIENTS)
    lines.append("")
    lines.append("Method:")
    lines.extend(STEPS)
    lines.append("")
    lines.append(SAFETY)
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
