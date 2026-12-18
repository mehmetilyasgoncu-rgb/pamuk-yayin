"""Uzun bolum icin 1280x720 kapak resmi: bir sahnenin bir karesi + buyuk baslik.
Kullanim: python3 /home/claude/scripts/kapak.py ep_YYYYMMDD isim sahne_idx zaman "Ust satir" ["Alt satir"]
Cikti: /home/claude/work/thumbs/<isim>.png  (Read ile bak; yazi karakteri/nesneyi kapatmamali, <2 MB)
"""
import sys, importlib, os
sys.path.insert(0, '/home/claude/scripts')
from kit import *

mod = importlib.import_module(sys.argv[1]); isim = sys.argv[2]
idx, t = int(sys.argv[3]), float(sys.argv[4])
satir1 = sys.argv[5]; satir2 = sys.argv[6] if len(sys.argv) > 6 else ""
_, scenes, W, H, seed = [e for e in mod.EPISODES if e[0] == isim][0]
voice = tts_lines(sorted({ln for sc in scenes for ln in sc.lines}))
tl, _ = build_timeline(scenes, voice)
f = Frame(W, H); _, dur, cues = tl[idx]
f.c.set_source_rgba(0, 0, 0, 1); f.c.paint()
if hasattr(mod, 'COVERS') and isim in mod.COVERS:
    mod.COVERS[isim](f)
else:
    scenes[idx].draw(f, t, dur, cues)
c = f.c
rainbow_text(c, satir1, W / 2, 120 if satir2 else 135, 104, ["#FF4D6D", "#FF9F1C", "#F5C400", "#2EC27E", "#2E9BFF", "#9B5DE5"], "#FFFFFF", 12)
if satir2:
    text(c, satir2, W / 2, 215, 70, "#1F5FA8", "#FFFFFF", 9)
os.makedirs("/home/claude/work/thumbs", exist_ok=True)
out = f"/home/claude/work/thumbs/{isim}.png"
f.surf.write_to_png(out); print(out, os.path.getsize(out) // 1024, "KB")
