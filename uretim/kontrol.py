"""Bir bolumun kare kontrol sayfasini uretir.
Kullanim: python3 /home/claude/scripts/kontrol.py ep_YYYYMMDD isim [sutun] [kare_basina_sahne]
Her sahneden (varsayilan 3) kare alir: %25, %60 ve son cumleden 0.8 sn sonrasi.
Cikti: /home/claude/work/kontrol_<isim>.png  (Read ile bak)
"""
import sys, importlib
sys.path.insert(0, '/home/claude/scripts')
from kit import *
from PIL import Image

mod = importlib.import_module(sys.argv[1]); isim = sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 3
per = int(sys.argv[4]) if len(sys.argv) > 4 else 3
ep = [e for e in mod.EPISODES if e[0] == isim][0]
_, scenes, W, H, seed = ep
voice = tts_lines(sorted({ln for sc in scenes for ln in sc.lines}))
tl, total = build_timeline(scenes, voice)
ims = []
for i, (t0, dur, cues) in enumerate(tl):
    pts = [dur * 0.25, dur * 0.60, (min(dur - 0.05, cues[-1] + cues.lens[-1] + 0.8) if len(cues) else dur * 0.85)][:per]
    for k, t in enumerate(pts):
        p = f"/home/claude/work/_k{i}_{k}.png"
        still(scenes, voice, i, t, p, W, H); ims.append(Image.open(p).convert("RGB"))
sw, sh = ims[0].size
sc = min(1.0, 1500 / (sw * cols)); tw, th = int(sw * sc), int(sh * sc)
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (tw * cols, th * rows), "white")
for n, im in enumerate(ims):
    sheet.paste(im.resize((tw, th)), ((n % cols) * tw, (n // cols) * th))
out = f"/home/claude/work/kontrol_{isim}.png"
sheet.save(out); print(out, len(ims), "kare", round(total, 1), "sn")
