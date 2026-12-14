"""Taste of home, one line, one trick.

Candidates drafted:
1. Mum's tomato-and-egg: fry the tomatoes until they slump into a glossy,
   jammy sauce, fold in barely-set eggs, and serve it sloppy over rice —
   if it looks too neat, you've missed home.
2. Dad's beef stew: let the onions go dark mahogany, almost burnt, before
   the stock goes in — that bitter-sweet edge is the whole taste of home,
   and no, he won't let you stir.
3. Grandma's chicken soup: simmer it with the onion skin on for that
   golden colour, then squeeze lemon into each bowl at the table —
   bright, steamy, and instantly like being fussed over.
4. Dad's egg fried rice: use yesterday's cold rice in a smoking wok,
   splash the soy around the hot edge so it sizzles and caramelises
   before it touches the grains — that smoky, savoury hiss is home,
   even if Dad still insists it needs more white pepper.
5. Auntie's mashed potatoes: warm the milk, melt in more butter than
   seems sensible, and leave a few lumps so everyone knows a person,
   not a machine, made them.

Why the final line won: candidate 4 leads with sound and smell (the hiss,
the smoky soy) so it reads mouth-watering before it explains anything;
the trick is genuinely doable and recognisable to home cooks — cold
leftover rice plus soy splashed on the hot wok edge, not poured on the
rice — and the white-pepper aside gives it the warm, funny family voice
the other candidates only hinted at.
"""

import os

LINE = (
    "Dad's egg fried rice: use yesterday's cold rice in a smoking wok, "
    "splash the soy around the hot edge so it sizzles and caramelises "
    "before it touches the golden, egg-flecked grains — that smoky, "
    "savoury hiss is home, "
    "even if Dad still insists it needs more white pepper."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
