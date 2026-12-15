import os

TEXT = """LOCK: paste FACE+LIGHT verbatim each render; edit {slots} only (L/R=viewer).
FACE: Mara Venn, 38, long oval, high flat cheekbones, wide-set almond hazel eyes, low straight brows, narrow upturned nose, full lower lip, L mouth corner raised, mole under R eye, warm-olive skin, pores/fine lines, black centre-part hair tucked back, widow's peak, silver L-temple streak.
LIGHT: cinematic photo; amber #D9903F/teal #173F3A/bone only; soft 3200K amber key camera-L 45°, teal rim camera-R, 4:1, teal shadows, no fill/blue/white light.
USE: [FACE]+[LIGHT]+{SCENE}+{POSE}+{WARDROBE}+{CAMERA=waist-up 50mm}. Avoid: stranger/filter/plastic skin/extra fingers/moved mole/hair change.
PROOF: 1 Rainy market, wet coat, crate. 2 Night train, sweater, reading. 3 Desert noon, linen, squinting—keep palette+4:1, never white sun.
PASS only if mole R; streak+raised mouth L; spacing/brows/peak match; key L, rim R; pores show; 5 fingers/hand. Drift: re-render, never edit LOCK. New character: swap FACE only."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
