"""Kitchen Bleu: a 30 g inspired-by perfume recipe written to entry.txt."""

import os

RECIPE = """Kitchen Bleu (30.0 g, inspired by Bleu de Chanel)
Top: lemon 1.1 g, grapefruit 0.8 g, mint 0.3 g.
Heart: ginger 0.5 g, grapefruit 0.5 g.
Base: cedarwood 1.4 g, sandalwood 0.8 g, incense 0.6 g.
Perfumer's alcohol 24.0 g. Total 30.0 g, 20% scent oils.
1) On a 0.1 g scale, weigh base oils into a glass bottle, then
ginger and grapefruit, then top notes. 2) Add alcohol, cap, shake
30 seconds. 3) Macerate 14 days in a dark cupboard, shaking daily
for 7 days, then rest. 4) Chill 2 hours, filter through a coffee
filter into a spray bottle, label with the date, store cool/dark.
Patch test: spray once on the inner elbow and wait 24 hours; do
not use it if skin turns red, itchy or burning, and keep it off
broken skin and away from eyes and flames.
"""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(RECIPE)


if __name__ == "__main__":
    main()
