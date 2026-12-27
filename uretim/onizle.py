"""Cok-isci onizleme (on.py/kontrol.py ortak dosya yollarini kullandigi icin cakisir; bu betik bolum adina ozel yol kullanir).
Kullanim: python3 /home/claude/scripts/onizle.py ep_adi [sahneler: 0,1,2|all] [sahne_basina_kare=3] [kucuk_genislik=420]
Cikti: /home/claude/work/onizle_<ep_adi>.png (her satir bir sahne; Read ile bak)"""
import sys, importlib
sys.path.insert(0, '/home/claude/scripts'); sys.path.insert(0, '/home/claude/pamuk-yayin/uretim')
from kit import *
from PIL import Image

modname = sys.argv[1]; mod = importlib.import_module(modname)
_, scenes, W, H, _ = mod.EPISODES[0]
want = list(range(len(scenes))) if len(sys.argv) < 3 or sys.argv[2] == "all" else [int(a) for a in sys.argv[2].split(",")]
per = int(sys.argv[3]) if len(sys.argv) > 3 else 3
tw = int(sys.argv[4]) if len(sys.argv) > 4 else 420
th = int(tw * H / W)
voice = tts_lines(sorted({l for s in scenes for l in s.lines}))
tl, total = build_timeline(scenes, voice)
tmp = f"/home/claude/work/_on_{modname}.png"
sheet = Image.new("RGB", (tw * per, th * len(want)), "black")
for r, i in enumerate(want):
    _, dur, cues = tl[i]
    last = min(dur - 0.05, cues[-1] + cues.lens[-1] + 0.8) if len(cues) else dur * 0.85
    pts = {1: [dur * 0.5], 2: [dur * 0.35, last], 3: [dur * 0.25, dur * 0.6, last], 4: [dur * 0.2, dur * 0.42, dur * 0.65, last]}.get(per, [dur * (k + 0.5) / per for k in range(per)])
    for k, t in enumerate(pts):
        still(scenes, voice, i, t, tmp, W, H)
        sheet.paste(Image.open(tmp).convert("RGB").resize((tw, th)), (k * tw, r * th))
out = f"/home/claude/work/onizle_{modname}.png"
sheet.save(out); print(out, len(want), "sahne", round(total, 1), "sn")
