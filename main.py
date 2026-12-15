import os

ENTRY = """MARA VOSS, 34, mapmaker: LOCK verbatim; change only slots.
LOCK: heart face, cleft chin; almond brown eyes 1 eye-width apart, heavy lids; straight brows, 6mm scar in right brow; upturned nose; full lip, 1mm tooth gap; porous olive skin, 4mm mole under left eye; black hair, widow's-peak hairline.
STYLE+LIGHT: matte gouache, dry-brush grain, no gloss; palette: #1E3A3A #C96F3B #E8DCC3 #7A9B8E only; key 45° left, 3200K, soft; teal rim back-right; 4:1 contrast, shadows right.
TEMPLATE: LOCK+STYLE+[POSE=¾ view, chin level]+[WARDROBE=rust coat]+[CAMERA=50mm eye-level waist-up]+[SCENE=dawn map room]. New face=new LOCK.
SCENES (LOCK/STYLE fixed): 1) map room, unrolling chart; 2) rain harbour, laughing, compass; 3) lighthouse beam, profile, windy coat.
CHECK (fail=regenerate): spacing 1±10% eye-width, almond eyes; mole left/scar right, no side-flip; gap+peak+cleft; 5 unfused fingers/hand; shadow right, teal rim back-right; no palette creep; matte grain, no noise; no likeness drift vs scene 1."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod("/output/entry.txt", 0o644)
print(len(ENTRY))
