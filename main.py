"""Emit the one-line cheeseburger recipe for the make.fun bounty entry."""

import os
from pathlib import Path

RECIPE = (
    "Smash 60g beef paper-thin, smear 1 tsp mustard on top, flip at 90s to "
    "fry in; salt, pepper, American cheese, steamed bun, onion, 2 pickles, "
    "ketchup\u2014wrap 1 min."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
