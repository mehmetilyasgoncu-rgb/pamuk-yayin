"""Bir bolumun butun cumlelerinin sesini onceden uretir (TTS onbellegi). Bellek icin tek seferde tek surec: flock ile calistir.
Kullanim: flock /tmp/claude-0/tts.lock python3 /home/claude/scripts/pregen.py ep_adi
(2D ve 3D bolum dosyalari icin gecerli; EPISODES icindeki Scene.lines toplanir.)"""
import sys, importlib
sys.path.insert(0, '/home/claude/scripts'); sys.path.insert(0, '/home/claude/pamuk-yayin/uretim')
import kit
mod = importlib.import_module(sys.argv[1])
texts = sorted({ln for ep in mod.EPISODES for sc in ep[1] for ln in sc.lines})
v = kit.tts_lines(texts)
print(len(texts), "satir,", round(sum(len(a) for a in v.values()) / kit.SR, 1), "sn ses")
