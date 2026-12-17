"""Midnight Pantry Rescue Recipe Card entry.

Judging criteria, in order (from the bounty rules):
1. A practical midnight pantry/kitchen rescue recipe: a real late-night
   dish from staples already on hand, laid out across several lines.
2. Ingredients, exact ratios and a step-by-step method specific enough
   to cook from without guessing, plus a real, non-obvious pro tip.
3. Clarity: a bleary-eyed cook follows it on a single pass, with no
   ambiguity about quantities, heat or timing.
4. Flavour and usefulness: genuinely good to eat at midnight, solving a
   real kitchen problem with what is already there.
5. Economy: every line earns its place; a card scannable in seconds
   reads better than a long one. Target band is 600-950 characters,
   hard gate cap 1000.

Candidate evaluation (pairwise, criteria in order):
- Chilli-peanut noodles: practical and tasty, but the field is crowded
  with near-identical titles, so it loses on flavour/usefulness novelty
  against any equally clear card and risks reading as generic.
- Aglio e olio with crispy crumbs: clear and economical, but light for
  a hungry midnight cook and likewise crowded; loses on usefulness.
- Sardine-tomato toast: distinctive flavour and true pantry tins, but
  polarising; a tired cook who dislikes sardines would not cook it, so
  it loses on criterion 1/4 against a universally liked melt.
- Black-bean and egg skillet: filling, but needs onion/tomato freshness
  and a longer simmer; loses on clarity/economy at midnight.
- Crispy tuna-pickle melt on stale bread (winner): one tin, stale
  bread rescued instead of wasted, exact sauce ratio (mayo:mustard:
  pickle brine), timed toasting on stated heat, pickle acidity and
  mustard cut the richness so it tastes bright, not heavy, and the
  pro tip (dry-toast the inner faces first) solves the classic soggy
  tuna-melt failure with no extra ingredient. It beats each rival on
  the first criterion where they differ, and stays scannable.

Polish notes for the finalist: quantities in grams, spoons and slices
so nothing is guessed; heat named (medium-low) with minutes per side
and a visual cue (deep gold, cheese just slumping); one labelled pro
tip only, as required; no padding adjectives, every line is either a
quantity, an action, a timing or the tip.
"""

import os

ENTRY = """Midnight Crispy Tuna-Pickle Melt
Serves 1 | 8 minutes | one tin + stale bread

Ingredients
1 tin tuna in water (145 g), drained hard to about 100 g
1 tbsp mayonnaise, 1 tsp mustard, 1 tsp pickle brine (3:1:1)
1 tbsp finely chopped pickles or capers
1/4 tsp black pepper, 2-3 dashes hot sauce
2 slices stale bread, 40 g cheddar (2 slices), 2 tsp butter

Method
1. Press the tin lid on the tuna to squeeze out water. Flake; stir in mayo, mustard, brine, pickles, pepper, hot sauce.
2. Dry-toast inner bread faces in a pan on medium heat, 30 seconds, until firm. Butter outer faces, 1 tsp each.
3. Cheese on both inner faces, tuna between. Cook medium-low 2-3 minutes per side, pressing lightly, until deep gold and cheese slumps.
4. Rest 1 minute, cut diagonally, eat hot.

Pro tip: that dry toast seals stale bread, so wet tuna cannot make the middle soggy while the outside crisps."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
