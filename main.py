import os
from pathlib import Path

CARD = """Midnight Red-Lentil Dal, Garlic Tadka (2 bowls, 20 min)
No soak. Ingredients: 90g red lentils, rinsed; 360g water (lentil:water 1:4); 120g canned tomato; 60g diced onion; 10g oil; 3g cumin; 2g turmeric; 2g chili flakes; 5g salt; 15g lemon juice; 8g sliced garlic; 40g torn stale bread.
Method: 1) Medium: soften onion in half the oil, 4 min. 2) Add lentils, water, tomato, cumin, turmeric; boil, simmer low 12-14 min, stir twice, till lentils collapse thickly. 3) Salt; mash a spoonful on pan for body. 4) Small pan, medium-high: rest of oil, garlic, chili, 45-60 sec to pale gold; pour sizzling over dal. 5) Lemon off heat; toast bread there, 1 min/side.
Pro tip: Lemon only once tender: early acid firms lentil cell walls, keeping them grainy.
Audit: 715g in, ~65g steam off = ~650g out (2 x 325g). Silky dal, crisp garlic/bread, lemon heat."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
