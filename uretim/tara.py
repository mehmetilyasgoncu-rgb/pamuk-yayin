"""Hizli hata taramasi: her sahnenin tum karelerini (adim sn) cizer, video yazmaz. Kullanim: python3 tara.py ep_adi [adim]"""
import sys, importlib
sys.path.insert(0, '/home/claude/scripts')
from kit import *
mod = importlib.import_module(sys.argv[1]); name, scenes, W, H, seed = mod.EPISODES[0]
step = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
voice = tts_lines(sorted({l for s in scenes for l in s.lines})); tl, total = build_timeline(scenes, voice)
f = Frame(W, H); bad = 0
for i, (t0, dur, cues) in enumerate(tl):
    t = 0.0
    while t < dur:
        try:
            f.c.identity_matrix(); f.c.set_operator(cairo.OPERATOR_SOURCE); f.c.set_source_rgba(0, 0, 0, 1); f.c.paint(); f.c.set_operator(cairo.OPERATOR_OVER)
            scenes[i].draw(f, t, dur, cues)
        except Exception as e:
            print("HATA sahne", i, "t=%.2f" % t, repr(e)); bad += 1; break
        t += step
print("tarama bitti:", name, round(total, 1), "sn, hata:", bad)
