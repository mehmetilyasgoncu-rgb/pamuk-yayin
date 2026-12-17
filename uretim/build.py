import sys, time; sys.path.insert(0, '/home/claude/scripts')
import kit
JOBS = {
 "v1_renkler": ("ep_long", "V1", 1280, 720, 1), "v2_sayilar": ("ep_long", "V2", 1280, 720, 2), "v3_sekiller": ("ep_long", "V3", 1280, 720, 3),
 "short_balon": ("ep_short", "S1", 720, 1280, 4), "short_kuslar": ("ep_short", "S2", 720, 1280, 5), "short_saklambac": ("ep_short", "S3", 720, 1280, 6),
}
import importlib
for name in sys.argv[1:]:
    mod, var, W, H, seed = JOBS[name]
    m = importlib.import_module(mod); sc = getattr(m, var)
    if not isinstance(sc, list): sc = [sc]
    t0 = time.time(); out, total = kit.build(name, sc, W, H, seed)
    print(name, out, round(total, 1), "s video; took", round(time.time() - t0), "s", flush=True)
