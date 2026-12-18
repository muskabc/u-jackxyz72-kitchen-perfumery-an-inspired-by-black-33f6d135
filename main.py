import os

ENTRY = """Coffee-Vanilla Perfume (Black Opium-inspired), 25g/~30ml.
Weigh (0.1g kitchen scale, glass bottle, gloves; tare between adds; 20% = pre-diluted in ethanol):
21.0g perfumer's alcohol (190-proof ethanol ok); 0.4g vanillin (vanilla); 1.0g black coffee absolute 20%; 0.5g jasmine absolute 20%; 0.5g orange blossom absolute 20%; 0.5g pear accord 20%; 0.3g pink pepper oil 20%; 0.4g patchouli oil; 0.4g cedarwood oil.
Mix: stir vanillin into alcohol till dissolved (warm-water bath, no flame). Swirl in patchouli, cedar, coffee; then jasmine, orange blossom; pear and pink pepper last. Cap and shake.
Macerate sealed, dark/cool, 3 weeks (2-4 fine), shake daily week 1; if cloudy, rest 48h and coffee-filter into a spray bottle.
Safety: flammable; keep from heat/eyes, never drink. Keep jasmine, orange blossom and pink pepper diluted as listed, no more: they can irritate/sensitise skin. Patch test: dab inside elbow, wait 24h; use only if no redness/itching, avoid broken skin, stop if irritated.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
