import os

LINES = [
    "Kitchen Coffee-Vanilla, inspired by Black Opium (30 g)",
    "Weigh into a glass bottle on a 0.1 g scale:",
    "black coffee CO2 extract 0.9 g; vanilla absolute 1.2 g;",
    "jasmine absolute 0.6 g; orange blossom absolute 0.5 g;",
    "pear accord fragrance oil 0.4 g; pink pepper essential oil 0.2 g;",
    "patchouli essential oil 0.4 g; cedarwood essential oil 0.3 g.",
    "Scent total 4.5 g. Add perfumer's alcohol (96% ethanol)",
    "25.5 g: 30 g total, about 15% strength.",
    "Steps: 1) Vanilla and coffee first, then florals, pear",
    "and pink pepper, then patchouli and cedar.",
    "2) Half the alcohol in, cap, swirl till dissolved.",
    "3) Rest in, cap tight, shake gently 1 minute.",
    "Macerate 14 days cool and dark, shaking daily week one;",
    "cure undisturbed 7 more days. If cloudy, chill overnight",
    "and coffee-filter into a spray bottle.",
    "Patch test: one spray, inner elbow, wait 24 hours;",
    "stop if red or itchy. Avoid eyes, flames, broken skin;",
    "keep from children; label with the date.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    text = "\n".join(LINES) + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
