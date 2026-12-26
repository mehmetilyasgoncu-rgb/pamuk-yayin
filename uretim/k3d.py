"""3D bolum yardimcilari: kit zaman cizelgesi + ses duzenini kullanir, goruntuyu k3d/render3d.js (three.js, headless) cizer.
Bolum dosyasi: EPISODES = [(isim, [Scene3D...], W, H, seed)] ve JS = "bolum_adi" (k3d/<ad>.js icindeki scenes tablosu)."""
import sys, os, json, subprocess
sys.path.insert(0, '/home/claude/scripts')
import kit
from kit import Scene, tts_lines, build_timeline

K3D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "k3d")

class Scene3D(Scene):
    def __init__(self, lines, js, gaps=None, lead=0.5, tail=0.7, sfx=None, min_dur=0.0, ambient=None, params=None):
        super().__init__(lines, None, gaps, lead, tail, sfx, min_dur, js, ambient)
        self.js, self.params = js, params or {}

def timeline_json(name, scenes, outdir="/home/claude/work/out"):
    os.makedirs(outdir, exist_ok=True)
    voice = tts_lines(sorted({ln for sc in scenes for ln in sc.lines}))
    tl, total = build_timeline(scenes, voice)
    data = [{"js": sc.js, "t0": t0, "dur": dur, "cues": list(map(float, cues)), "lens": list(map(float, cues.lens)), "params": sc.params}
            for sc, (t0, dur, cues) in zip(scenes, tl)]
    p = f"{outdir}/{name}_tl.json"; json.dump(data, open(p, "w")); return p, total

def render(tlp, sdir, W, H, js, par=2, still=None):
    cmd = ["node", os.path.join(K3D, "render3d.js"), tlp, sdir, str(W), str(H), js, str(par)]
    if still: cmd += [still[0], str(still[1])]
    env = dict(os.environ, NODE_PATH=subprocess.check_output(["npm", "root", "-g"]).decode().strip())
    subprocess.check_call(cmd, env=env)

def build3d(name, scenes, W, H, seed, js, outdir="/home/claude/work/out", par=2):
    tlp, total = timeline_json(name, scenes, outdir)
    sd = f"{outdir}/{name}_scenes"; os.makedirs(sd, exist_ok=True)
    render(tlp, sd, W, H, js, par)
    return kit.build(name, scenes, W, H, seed, outdir=outdir, skip_render=True)
