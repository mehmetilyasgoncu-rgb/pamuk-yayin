"""3D bolum kosucusu: python3 calistir3d.py ep3d_adi  (ep dosyasinda EPISODES ve JS tanimli). Cikti /home/claude/work/final/ (loudnorm dahil)."""
import sys, os, subprocess, json, importlib, time
sys.path.insert(0, '/home/claude/scripts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, k3d
mod = importlib.import_module(sys.argv[1]); only = set(sys.argv[2:])
OUT, FIN = "/home/claude/work/out", "/home/claude/work/final"; os.makedirs(FIN, exist_ok=True)
for name, scenes, W, H, seed in mod.EPISODES:
    if only and name not in only: continue
    t0 = time.time(); raw, total = k3d.build3d(name, scenes, W, H, seed, mod.JS, outdir=OUT)
    fin = f"{FIN}/{name}.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-movflags", "+faststart", fin + ".tmp.mp4"])
    os.replace(fin + ".tmp.mp4", fin); subprocess.call(["cp", f"{OUT}/{name}.srt", f"{FIN}/{name}.srt"])
    print("TAMAM", name, round(total, 1), "sn", round(os.path.getsize(fin) / 1e6, 2), "MB", round(time.time() - t0), "sn uretim", flush=True)
