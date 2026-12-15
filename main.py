import os

TEXT = """Kitchen Perfumery: a sweet fruity-floral inspired by La Vie Est Belle (original blend, not the proprietary formula)

You need a 0.1g kitchen scale, glass beaker, and dark spray bottle. Weigh in, base first:
Base: praline 1.3g, vanilla 1.5g, patchouli 0.5g, tonka bean 1.0g
Heart: iris 1.5g, jasmine 1.2g, orange blossom 1.0g
Top: blackcurrant 0.8g, pear 1.2g
Use cosmetic-grade fragrance oils/accords (10.0g total). Stir 1 minute, add perfumer's alcohol 40g for 50g of perfume, and stir again.
Funnel into the bottle and cap tightly. Macerate 14 days in a cool, dark place: shake gently daily in week one, leave undisturbed in week two, then rest 2 days.
Safety: patch-test on your inner elbow and wait 24 hours before wider use; do not wear it if redness or itching appears.
"""


def main():
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
