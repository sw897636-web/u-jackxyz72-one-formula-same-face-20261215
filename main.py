import os
from pathlib import Path
ENTRY = """Tova Lind,41. FACE,verbatim:long oval face,high cheekbones,squared jaw;wide-set grey-green almond eyes,L lid heavy;straight black brows,L higher;long nose,L nostril flared;thin mouth,R corner lifts;pale porous skin,mole below L ear;centre-part black hair,low hairline,grey streak R temple. Never:younger,blue eyes,side part.
STYLE+LIGHT:Portra 400,fine grain,teal #14555A,rust #B5502A,cream #E8DCC8 neutrals;soft key camera-L 45°,cool rim back-R,low contrast,4300K,no flash/retouch.
TEMPLATE:[FACE]+[STYLE+LIGHT]+[SCENE=ferry deck][POSE=on rail][WARDROBE=oilskin][CAMERA=50mm waist];change slots only;swap whole FACE to reuse.
SCENES,locks unchanged:1 rainy deck,oilskin,rail,50mm.2 night workshop,sleeves up,wrench,35mm.3 dawn market,wool coat,crate,85mm close-up.
CHECK pass/fail:likeness/eye shape grey-green almond,L lid+mole,lens no warp;hands 5 fingers;light key-L 45°/rim-R,4300K,low contrast;palette hex only,no creep;texture fine grain+pores. Fail face/any 2:regenerate,fix that slot."""
assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
