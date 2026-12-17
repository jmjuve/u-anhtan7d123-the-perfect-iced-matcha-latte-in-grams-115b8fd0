#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Writes one short recipe (<=500 characters) to /output/entry.txt.
Ratios chosen for balance: 4g ceremonial matcha is strong enough to
taste through milk and melting ice without turning bitter; 60g water
whisks it smooth; 160g milk keeps it a latte, not flavoured milk;
12g sweetener rounds the grassiness without masking it.
"""

from pathlib import Path

RECIPE = """Perfect Iced Matcha Latte (1 glass)
4g ceremonial matcha, sifted
60g water at 75°C (167°F)
160g cold whole milk
12g sugar syrup or honey
110g ice

1. Whisk matcha and water in fast M-shaped strokes for 20 seconds, until smooth and lightly frothy.
2. Stir sweetener into milk; fill glass with ice and pour milk over it.
3. Pour matcha slowly over ice so it layers green on top. Stir before drinking.
Tip: 75°C is the sweet spot—boiling scorches matcha bitter; cooler leaves clumps."""

MAX_LENGTH = 500
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Enforce the gate: non-blank UTF-8 text of 1..500 characters."""
    if not text.strip():
        raise ValueError("recipe must not be blank")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"recipe length {len(text)} outside 1..{MAX_LENGTH}")
    for required in ("ceremonial matcha", "water", "milk", "Whisk", "Tip:"):
        if required not in text:
            raise ValueError(f"recipe is missing {required!r}")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(RECIPE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
