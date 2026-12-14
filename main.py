#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to /output/entry.txt.

Only two placeholders ([PRODUCT], [FINISH]) change between products; every
photographic decision is locked to a concrete default: softbox key light
upper-left with a fill card right, seamless matte-white background,
three-quarter angle 30 degrees above, 85mm lens at f/8, premium catalog
style. The filled example resolves the same slots on a 30ml amber serum
dropper bottle, proving the formula is reusable as-is.
"""

import os

ENTRY = """Swap [PRODUCT] + [FINISH]: 'Studio e-commerce photo of [PRODUCT], [FINISH], front facing camera, centered filling 80% of a square frame, three-quarter angle 30 deg above, 85mm lens, f/8, tack-sharp, seamless matte-white background, softbox key light upper-left, fill card right, faint contact shadow, true color, premium catalog style; no hands, text, props or glare.'
Example: 'Studio e-commerce photo of a 30ml amber serum dropper bottle, brushed-gold cap, front facing camera, centered filling 80% of a square frame, three-quarter angle 30 deg above, 85mm lens, f/8, tack-sharp, seamless matte-white background, softbox key light upper-left, fill card right, faint contact shadow, true color, premium catalog style; no hands, text, props or glare.'
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
