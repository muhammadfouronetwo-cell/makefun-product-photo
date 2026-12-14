# Entry for make.fun bounty u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.
# Judge criteria: reusable fill-in formula, every photographic decision a
# slot (lighting, background, angle, lens, style), one filled example on a
# specific small product, under 120 words, practical/specific/reusable.
import os
ENTRY = (
    "FORMULA: '[PRODUCT, material + color] on [SURFACE], [BACKGROUND], lit by "
    "[LIGHT: direction + softness], shot at [ANGLE] with a [LENS] lens, [STYLE/MOOD], "
    "sharp focus on [HERO DETAIL], true-to-life color, one soft shadow, no props, text or "
    "people, square crop.' "
    "EXAMPLE: 'Matte black ceramic mug on pale oak, seamless warm-white background, lit by "
    "soft window light from the left with a white bounce card, shot at 45 degrees with an "
    "85mm lens, calm minimal studio style, sharp focus on the glazed rim and handle curve, "
    "true-to-life color, one soft shadow, "
    "no props, text or people, square crop.'"
)
def main():
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY.split())} words): {ENTRY}")
if __name__ == "__main__":
    main()
