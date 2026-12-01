"""Donut Duel entry: writes the 1 kg high-protein donut recipe to /output/entry.txt.

Recipe math (baker's percentages on 1000 g flour):
  milk 550 g (55%), yeast 14 g (1.4%), sugar 120 g (12%), eggs 100 g (10%),
  butter 100 g (10%), salt 18 g (1.8%), vanilla 5 g.
  Total dough 1907 g -> 24 donuts at ~79.5 g each.
  Effective hydration ~57% (milk, egg and butter water), right for strong
  13%-protein flour after a 20-minute autolyse.
  Protein ~161 g in the batch -> ~6.7 g per donut before glazing.
"""

import os

TEXT = """Golden Cloud Donuts (1kg strong flour, 24 donuts)
Dough: 1000g high-protein bread flour (13% protein), 550g warm milk (38°C), 14g instant yeast, 120g sugar, 2 eggs (100g), 100g soft butter, 18g salt, 5g vanilla.
1. Whisk milk, yeast, 20g sugar; rest 5 min till foamy.
2. Add flour, rest of sugar, salt, eggs, vanilla. Rest 20 min (autolyse), knead 8-10 min, add butter, knead 5 min to a smooth windowpane.
3. Proof covered 60-75 min at 24-26°C, till doubled.
4. Roll 12mm thick, cut 8cm rings, proof 30-40 min till puffy, jiggling like jelly.
5. Fry in neutral oil at 175-180°C, 60-75 sec a side, deep golden. Drain on rack.
Glaze A vanilla: 200g icing sugar + 35g milk + 2g vanilla; dip warm.
Glaze B cinnamon: toss hot donuts in 150g sugar + 6g cinnamon.
Tips: 1) Keep oil 175-180°C — cooler = greasy, hotter = raw middle. 2) Proof by jiggle, not clock — under-proofed = dense. 3) Add butter late; keep dough covered so no dry skin forms.
~7g protein each: crisp shell, pillowy centre."""

OUTPUT_PATHS = ["/output/entry.txt", os.path.join("output", "entry.txt")]


def validate(text):
    """The competition gate requires UTF-8 text of 1 to 1000 characters.

    Guard both counts: characters and UTF-8 bytes stay under 1000, so the
    entry passes however the scorer measures length.
    """
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > 1000:
        raise ValueError(f"entry text is {len(text)} chars, over the 1000 limit")
    if len(text.encode("utf-8")) > 1000:
        raise ValueError("entry text is over 1000 UTF-8 bytes")


def main():
    validate(TEXT)
    written = None
    for path in OUTPUT_PATHS:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT + "\n")
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise OSError("could not write entry.txt to any output path")
    with open(written, encoding="utf-8") as f:
        if f.read().rstrip("\n") != TEXT:
            raise ValueError("written entry.txt does not match the entry text")
    print(TEXT)


if __name__ == "__main__":
    main()
