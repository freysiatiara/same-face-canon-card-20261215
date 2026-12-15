"""Write a reusable same-face image formula, one canon card per render."""

import os

PARTS = [
    "CANON CARD: paste FACE+STYLE verbatim; change only slots.",
    "FACE Mara Venn, 34: long oval, high flat cheekbones, soft square jaw; warm olive skin, pores; straight dark brows; deep-set hazel eyes one eye-width apart, heavy lids; straight narrow nose; full lower lip; 3mm mole left of mouth; left-brow scar; centre-parted black jaw bob, silver streak right temple.",
    "STYLE+LIGHT: 35mm photo, 50mm, fine grain; ink #17202A bone #E8DCC8 rust #A44A2A teal #175E63; warm 3200K key 45° left, teal rim right, muted contrast; no filter/extras.",
    "TEMPLATE: [FACE][STYLE+LIGHT] [SCENE=rain market] [POSE=eyes to camera] [WARDROBE=rust coat] [CAMERA=waist-up eye level]",
    "SCENES: 1 rain market, rust coat, umbrella. 2 watch workshop, bone shirt, gears. 3 night train, teal scarf, window reflection. Same mole/scar/streak/light in all.",
    "CHECK—reject any fail: mole/scar/streak same side; eyes/lids/hairline/jaw unchanged; warm key left, teal rim right; no neon creep; 5 fingers; grain, not plastic. Reuse: swap FACE only.",
]


def output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    base = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if base:
        return os.path.join(base, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


if __name__ == "__main__":
    card = "\n".join(PARTS) + "\n"
    assert 1 <= len(card) <= 1000, len(card)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(card)
    os.chmod(path, 0o644)
