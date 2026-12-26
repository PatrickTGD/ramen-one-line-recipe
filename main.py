"""Write the one-line ramen recipe to /output/entry.txt.

One sentence, under 200 characters: the broth and how it is built, the
tare that seasons it, the noodles and their cooking time, the toppings,
and the one trick that makes the bowl memorable.
"""

import os

RECIPE = (
    "Simmer wings, ginger and scallions 40 minutes, season with "
    "miso-soy-sesame tare, add ramen cooked 90 seconds, top with jammy "
    "egg, corn and chili oil, and finish with brown-butter garlic crumbs.\n"
)


def main():
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    path = os.path.join(output_directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
