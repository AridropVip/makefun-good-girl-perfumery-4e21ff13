"""Write a Good Girl inspired kitchen perfumery recipe.

The formula keeps the bright tuberose and jasmine sambac heart in
front, coffee and cacao in the warm middle, and almond, tonka bean
and vanilla as the sweet base.  Every note is weighed in grams and
the batch totals exactly 50.0 g, so a beginner can check the maths
on a kitchen scale before mixing anything.
"""

import os
from pathlib import Path


RECIPE = """Good Girl, Inspired: Kitchen Perfume (50 g)
Use cosmetic-grade oils/extracts labelled with each note; perfumer's alcohol is only the mixing medium, not a note.
Weigh: perfumer's alcohol 40.0 g; tuberose 2.5 g; jasmine sambac 2.0 g; coffee 1.5 g; cacao 1.0 g; almond 1.2 g; tonka bean 0.8 g; vanilla 1.0 g. Total 50.0 g. Florals lead, coffee and cacao warm the middle, and almond, tonka and vanilla form the sweet base.
1. In a clean glass bottle on a kitchen scale, add alcohol, then almond, tonka bean and vanilla; swirl 1 minute.
2. Add coffee and cacao, swirl, then jasmine sambac and tuberose last. Cap tightly.
3. Macerate in a cool, dark cupboard for 3 weeks to cure; shake gently daily for week one, then leave undisturbed.
4. Rest 2 days. Patch-test a drop inside the elbow; wait 24 hours and use only with no itching or redness. Avoid broken skin and eyes; keep from flames and children. Label with date and ingredients."""

# The seven public notes, and nothing else, must appear in the text.
NOTES = (
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
)

# Grams for the mixing medium plus each note; the sum is the batch.
GRAMS = {
    "perfumer's alcohol": 40.0,
    "tuberose": 2.5,
    "jasmine sambac": 2.0,
    "coffee": 1.5,
    "cacao": 1.0,
    "almond": 1.2,
    "tonka bean": 0.8,
    "vanilla": 1.0,
}


def check_recipe(text):
    """Refuse anything the competition gate or brief would reject."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("recipe must be non-blank text")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe must be 1-1000 characters, got {len(text)}")
    text.encode("utf-8")
    lowered = text.lower()
    for note in NOTES:
        if note not in lowered:
            raise ValueError(f"missing note: {note}")
    if abs(sum(GRAMS.values()) - 50.0) > 1e-9:
        raise ValueError("grams must total 50.0 g")
    for ingredient, grams in GRAMS.items():
        if f"{ingredient} {grams:.1f} g" not in lowered:
            raise ValueError(f"missing weight for {ingredient}")
    for required in ("macerate", "3 weeks", "patch-test", "24 hours"):
        if required not in lowered:
            raise ValueError(f"missing step: {required}")
    # The floral heart must outweigh the sweet base, as the brief asks.
    floral = GRAMS["tuberose"] + GRAMS["jasmine sambac"]
    base = GRAMS["almond"] + GRAMS["tonka bean"] + GRAMS["vanilla"]
    if floral <= base:
        raise ValueError("floral heart must lead the sweet base")
    return text


def output_path():
    """Use the harness output directory when it provides one."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main():
    recipe = check_recipe(RECIPE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(recipe + "\n", encoding="utf-8")
    print(f"wrote {len(recipe)} characters to {target}")


if __name__ == "__main__":
    main()
