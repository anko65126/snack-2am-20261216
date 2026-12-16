import os

RECIPE = """Miso Butter Toast, 2 A.M. Edition

Exactly three ingredients:
1. One thick slice of bread
2. One teaspoon of white miso
3. One tablespoon of soft butter

Toast the bread until the edges crisp, about 3 minutes.
Mash miso and butter with the back of a spoon until no white streaks remain.
Spread edge to edge on the hot toast; return to the heat 30 seconds, until the surface bubbles at the corners.
Eat standing at the counter, over the sink, like a person who planned this.

It tastes like grilled cheese and miso soup agreed to meet on toast, which at 2 a.m. is real ambition."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
