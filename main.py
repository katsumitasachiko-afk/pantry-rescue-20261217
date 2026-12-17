#!/usr/bin/env python3
"""Generate the Make Fun pantry-rescue entry deterministically."""

import os
from pathlib import Path

ENTRY = """RED LENTIL PORRIDGE + OATS
1 serving; cupboard-only, no shop trip.

Ingredients
50g red lentils, 30g rolled oats, 240ml water or stock, 2 garlic cloves, 1 tbsp oil, 1 tbsp vinegar, 1 tsp cumin, salt, pepper.

Ratio
3ml liquid per 1g dry mix; double for 2 servings; keep the same pan and time.

Method
1. In an 18cm saucepan on medium heat, fry chopped garlic in oil 60 seconds, until pale gold.
2. Stir in lentils, oats and cumin 30 seconds; add liquid and salt.
3. Boil, turn to a bare simmer, cover and cook 8 minutes, stirring once.
4. Uncover 1 minute until glossy. Add vinegar and pepper; rest 2 minutes.

At 11 p.m., open the half-bag of lentils, make a filling bowl, skip the shop trip.

Pro tip: if oats made it gluey, whisk hard off the heat for 30 seconds; it loosens but keeps body. This replaces an expensive café bowl of spiced dal.

Too thick? Add 20ml hot water at a time; too loose? Simmer 1 minute, then serve."""

GATE_MIN = 600
GATE_MAX = 950
STRICT_CAP = 1000


def main() -> None:
    length = len(ENTRY)
    assert GATE_MIN <= length <= GATE_MAX, (
        f"entry length {length} is outside the {GATE_MIN}-{GATE_MAX} character gate"
    )
    assert length <= STRICT_CAP, f"entry length {length} exceeds strict cap {STRICT_CAP}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt changed during writing"
    assert GATE_MIN <= len(written) <= GATE_MAX, (
        f"written length {len(written)} is outside the {GATE_MIN}-{GATE_MAX} character gate"
    )


if __name__ == "__main__":
    main()
