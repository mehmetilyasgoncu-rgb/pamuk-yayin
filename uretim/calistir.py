"""Gunluk uretim kosucusu.
Kullanim:  python3 /home/claude/scripts/calistir.py ep_20261219  [isim1 isim2 ...]
ep_YYYYMMDD.py icinde su liste tanimli olmali:
    EPISODES = [ (isim, [Scene, ...], W, H, seed), ... ]      # uzun: 1280x720, short: 720x1280
Her bolum kit.build ile uretilir, sonra ses seviyesi (loudnorm) ayarlanir ve /home/claude/work/final/ altina yazilir.
"""
import sys, os, subprocess, json, importlib, time
sys.path.insert(0, '/home/claude/scripts')
import kit

mod = importlib.import_module(sys.argv[1])
only = set(sys.argv[2:])
OUT, FIN = "/home/claude/work/out", "/home/claude/work/final"
os.makedirs(FIN, exist_ok=True)
rapor = []
for name, scenes, W, H, seed in mod.EPISODES:
    if only and name not in only:
        continue
    t0 = time.time()
    raw, total = kit.build(name, scenes, W, H, seed, outdir=OUT)
    fin = f"{FIN}/{name}.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
                           "-movflags", "+faststart", fin + ".tmp.mp4"])
    os.replace(fin + ".tmp.mp4", fin)
    subprocess.call(["cp", f"{OUT}/{name}.srt", f"{FIN}/{name}.srt"])
    pr = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,duration",
                                             "-of", "json", fin]))
    rapor.append({"isim": name, "sure_sn": round(total, 1), "boyut_mb": round(os.path.getsize(fin) / 1e6, 2),
                  "uretim_sn": round(time.time() - t0), "akislar": pr["streams"]})
    print("TAMAM", name, rapor[-1]["sure_sn"], "sn", rapor[-1]["boyut_mb"], "MB", flush=True)
json.dump(rapor, open(f"{FIN}/rapor.json", "w"), ensure_ascii=False, indent=1)
