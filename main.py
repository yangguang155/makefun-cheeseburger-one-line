"""Write the one-line cheeseburger recipe to the output directory.

Editor revision at submission time (2026-12-26): entrypoint rewritten
in a plainer style; the recipe line is byte-identical to the final
that won the blind judging rounds.
"""

import os

RECIPE = (
    "Smash 60g beef paper-thin, smear 1 tsp mustard on top, flip at 90s to "
    "fry in; salt, pepper, American cheese, steamed bun, onion, 2 pickles, "
    "ketchup\u2014wrap 1 min."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
