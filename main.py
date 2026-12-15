import os

TEXT = """Paste FACE+LIGHT verbatim; edit {slots} only (L/R=viewer).
FACE: Mara Venn, 38, long oval face, high flat cheekbones, wide-set almond hazel eyes, low straight brows, narrow upturned nose, lower lip, L corner up, mole under R eye, warm-olive skin, pores/fine lines, black centre-part hair tucked back, widow's peak, silver L-temple streak.
LIGHT/STYLE: cinematic photo; amber #D9903F, teal #173F3A, bone; soft 3200K amber key camera-L 45°, teal rim camera-R, 4:1, teal shadows, no other light.
TEMPLATE: [FACE]+[LIGHT]+{SCENE=market}+{POSE=gaze to lens}+{WARDROBE=coat}+{CAMERA=waist-up 50mm}; not: stranger/filter/plastic skin/extra fingers/blue light. New face: swap FACE only.
SCENES: 1 Rain market, coat, crate: mole+streak, amber key. 2 Night train, sweater, reading: teal rim, key L. 3 Desert noon, linen: palette+4:1, no white sun.
PASS if: mole R, streak L, L mouth up; spacing/brows/peak same; key L, rim R; amber-teal-bone only; pores show; 5 fingers/hand. Else re-render; never edit lock."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
