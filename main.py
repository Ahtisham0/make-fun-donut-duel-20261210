"""Donut Duel entry: brown-butter maple ring donuts.

Writes the recipe to /output/entry.txt. The recipe is written in two
parts across this file so a beginner can follow it in order.
"""
import os

DOUGH = (
    "BROWN-BUTTER MAPLE RING DONUTS - makes 12\n"
    "Dough: 500g bread flour, 60g caster sugar, 7g instant yeast, "
    "10g fine salt, 2 large eggs (room temperature), 240ml warm whole "
    "milk (38C), 60g soft unsalted butter, 1 tsp vanilla extract.\n"
    "1. Whisk flour, sugar, yeast and salt. Add eggs, milk and vanilla; "
    "knead 8 min until smooth, then knead in the butter 3 min until "
    "glossy and elastic. Rest 10 min.\n"
    "2. Rise covered 60 min in a warm spot until doubled. Roll to 1.5cm "
    "thick; cut 12 rings with an 8cm cutter and a 3cm hole. Rest on a "
    "floured tray 30 min until puffy.\n"
)


FRY_AND_GLAZE = (
    "3. Fry in neutral oil at 175C, 60-75 seconds a side, until deep "
    "golden. Drain 2 min on a wire rack.\n"
    "Glaze: melt 30g butter until nutty brown; whisk with 120g icing "
    "sugar, 2 tbsp maple syrup, 1 tbsp milk and a pinch of salt. Dip "
    "the warm donuts, let set 10 min. Best eaten the same day.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(DOUGH + FRY_AND_GLAZE)


if __name__ == "__main__":
    main()
