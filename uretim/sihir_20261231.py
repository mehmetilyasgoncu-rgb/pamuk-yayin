"""31 Aralik - Sihirli Sozcukler: Google Flow (Veo 3.1 Lite) klipleri + Nika anlatim + cizim katmani.
Klipler s1..s6.mp4 bu dosyayla ayni klasorde beklenir (Flow projesinden alinir; depoya konmaz)."""
import sys, os, math, json, hashlib, subprocess, wave
import numpy as np, cairocffi as cairo
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
import kit

NAME = "20261231_sihirli_sozler"
W, H, FPS, SR = 1280, 720, 30, kit.SR
S = json.load(open('sahneler.json'))


def voice(t):
    k = hashlib.md5((kit.VOICE + t + "0.92" + "1.0").encode()).hexdigest()
    return np.load(f"/home/claude/work/tts_cache/{k}.npy")


def clip(i):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f's{i}.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 4)


# sahne: (klip, satir araliklari, son bekleme, devam sekli, yakinlastirma odagi)
PLAN = [
    dict(c=1, lead=0.6, gaps=[0.5, 0.9], end="sallan", fx=640, fy=430),
    dict(c=2, lead=0.5, gaps=[0.6, 0.9], end="sallan", fx=500, fy=400),
    dict(c=3, lead=0.9, gaps=[0.8, 0.8, 3.0], end="sallan", fx=440, fy=420),
    dict(c=4, lead=0.8, gaps=[0.8, 0.8, 3.0], end="sallan", fx=600, fy=450),
    dict(c=5, lead=1.1, gaps=[1.4, 0.8, 1.6], end="dur", fx=680, fy=400),
    dict(c=6, lead=0.7, gaps=[0.8, 2.6], end="sallan", fx=420, fy=420),
]
TEASER = 3.2


def timeline(i):
    p, lines = PLAN[i], S[i]
    t = p["lead"]; cues = []; lens = []
    for ln, g in zip(lines, p["gaps"]):
        d = len(voice(ln)) / SR; cues.append(t); lens.append(d); t += d + g
    return cues, lens, max(8.0, t)


def ui_big(c, s, y, color, t, t0, size=58):
    k = pop(t, t0, 0.45)
    if k > 0.02: plate_text(c, s, W / 2, y, size, color, k)


def hearts(c, t, t0, n=6, y=610):
    if t < t0: return
    for j in range(n):
        u = ((t - t0) * 0.35 + j / n) % 1
        x = (90, 1190, 180, 1100, 60, 1225)[j % 6] + 14 * math.sin(t * 3 + j)
        kit.heart(c, x, y - 430 * u, 0.42 * min(1, (t - t0) * 2) * (1 - u * 0.6), ("#FF6B8B", "#FF4D6D", "#FF9CC0")[j % 3])


def stars(c, t, pts, size=22):
    for j, (x, y) in enumerate(pts):
        twinkle(c, t, x, y, size, "#FFF3A0", j * 1.7)


def turn(c, t, a, text_, color):
    """'sira sende' karti"""
    if t < a: return
    plate_text(c, "Sıra sende!", W / 2, 110, 56, "#E0457B", pop(t, a, 0.4))
    plate_text(c, text_, W / 2, 646, 62, color, pop(t, a + 0.2, 0.4))
    for j in range(3):
        r = ((t - a) * 1.2 + j / 3) % 1
        for sx in (-1, 1):
            c.save(); c.set_line_width(8); col(c, "#FFFFFF", 1 - r); ang = 0 if sx > 0 else math.pi
            c.new_sub_path(); c.arc(640 + sx * 205, 92, 16 + 36 * r, ang - 0.7, ang + 0.7); c.stroke(); c.restore()


def overlay(c, i, t, cues, lens, dur):
    end = lambda j: cues[j] + lens[j]
    if i == 0:
        ui_big(c, "Sihirli değnek!", 650, "#7A3FC8", t, cues[0] + 2.0)
    elif i == 1:
        ui_big(c, "Gerçek sihir: güzel sözler", 650, "#B9770E", t, cues[0] + 1.8, 52)
    elif i == 2:
        if t < cues[1] - 0.2:
            ui_big(c, "1. sihirli cümle", 100, "#7A3FC8", t, cues[0], 48)
            ui_big(c, "Anneciğim, seni seviyorum!", 650, "#D6336C", t, cues[0] + 1.5, 62)
        elif t < cues[2] - 0.2:
            ui_big(c, "Sihir tamam!", 650, "#D6336C", t, cues[1] + lens[1] * 0.62, 76)
            hearts(c, t, cues[1])
        else:
            turn(c, t, cues[2] - 0.2, "“Seni seviyorum!”", "#D6336C"); hearts(c, t, cues[2])
    elif i == 3:
        if t < cues[1] - 0.2:
            ui_big(c, "2. sihirli cümle", 100, "#7A3FC8", t, cues[0], 48)
            ui_big(c, "Teşekkür ederim!", 650, "#0F7A40", t, cues[0] + 1.3, 66)
        elif t < cues[2] - 0.2:
            ui_big(c, "Sihir tamam!", 650, "#0F7A40", t, cues[1] + lens[1] * 0.75, 76)
            if t > cues[1] + lens[1] * 0.75: stars(c, t, [(180, 130), (1100, 150), (320, 620), (960, 610), (640, 90)])
        else:
            turn(c, t, cues[2] - 0.2, "“Teşekkür ederim!”", "#0F7A40")
    elif i == 4:
        if t < cues[1] - 0.2:
            ui_big(c, "Eyvah! Kule devrildi.", 650, "#C25A00", t, cues[0] + 2.4, 54)
        elif t < cues[2] - 0.2:
            ui_big(c, "3. sihirli cümle", 100, "#7A3FC8", t, cues[1], 48)
            ui_big(c, "Özür dilerim!", 650, "#1F6FD0", t, cues[1] + 1.3, 70)
        else:
            ui_big(c, "Sihir tamam!", 650, "#1F6FD0", t, cues[2] + lens[2] * 0.7, 76)
            if t > cues[2] + lens[2] * 0.6: stars(c, t, [(150, 120), (1120, 130), (250, 600), (1030, 620), (640, 80), (880, 200)])
    elif i == 5:
        if t < cues[1] - 0.2:
            ui_big(c, "En güzel sihir kalbinde", 650, "#D6336C", t, cues[0] + 0.4, 54)
        else:
            ui_big(c, "“Seni seviyorum!”", 650, "#D6336C", t, cues[1] + 2.2, 66)
            hearts(c, t, cues[1] + 2.0)
            ui_big(c, "İyi geceler!", 120, "#5B3FA8", t, cues[1] + lens[1] - 1.0, 68)


def src_frame(fr, st, end_mode):
    """kaynak zamani (sn) -> kare; klip bitince son 2 sn ileri-geri ya da son karede dur"""
    n = len(fr); pos = st * 24.0
    if pos > n - 1:
        if end_mode == "sallan":
            span = 40; u = (pos - (n - 1)) * 0.7 % (2 * span)
            pos = n - 1 - (u if u <= span else 2 * span - u)
        else:
            pos = n - 1
    i0 = int(pos); a = pos - i0; i1 = min(n - 1, i0 + 1)
    if a < 0.02: return fr[i0].copy()
    return (fr[i0].astype(np.uint16) * int(256 * (1 - a)) + fr[i1].astype(np.uint16) * (256 - int(256 * (1 - a))) >> 8).astype(np.uint8)


def draw_video(f, arr, z, fx, fy):
    buf = bytearray(arr.tobytes())
    surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W * 4)
    c = f.c; c.save(); camera(c, z, fx, fy); c.set_source_surface(surf, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()


def encode(path, n, fn):
    f = kit.Frame(W, H)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-g", "30", path + ".tmp.mp4"], stdin=subprocess.PIPE)
    for k in range(n):
        f.c.identity_matrix(); fn(f, k / FPS); p.stdin.write(f.bytes())
    p.stdin.close(); assert p.wait() == 0
    os.replace(path + ".tmp.mp4", path)


def title_over(c, t):
    k = pop(t, 0.15, 0.5)
    if k > 0.02:
        rainbow_text(c, "SİHİRLİ SÖZCÜKLER", W / 2, 130, 96 * k, ["#FF4D6D", "#FF9F1C", "#F5C400", "#2EC27E", "#2E9BFF", "#9B5DE5"], "#FFFFFF", 12)
    plate_text(c, "Pamuk ve Maviş", W / 2, 645, 46, "#5B3FA8", pop(t, 0.9, 0.45))


def render():
    paths = []
    fr = clip(2)
    def teaser(f, t):
        draw_video(f, src_frame(fr, 4.8 + t, "dur"), 1.0 + 0.03 * t / TEASER, 560, 360)
        title_over(f.c, t)
        iris(f.c, 1 - seg(t, TEASER - 0.4, TEASER - 0.02), "#FFD76A")
    encode("out/t0.mp4", int(round(TEASER * FPS)), teaser); paths.append("out/t0.mp4")
    for i, p in enumerate(PLAN):
        cues, lens, dur = timeline(i)
        fr = clip(p["c"])
        stretch = min(1.3, max(1.0, dur / 8.0))
        def fn(f, t, i=i, p=p, cues=cues, lens=lens, dur=dur, fr=fr, stretch=stretch):
            st = t / stretch
            z = 1.0 + 0.07 * ease_io(seg(t, 8.0 * stretch - 1.0, dur))
            draw_video(f, src_frame(fr, st, p["end"]), z, p["fx"], p["fy"])
            f.c.identity_matrix(); overlay(f.c, i, t, cues, lens, dur)
            k = min(seg(t, 0, 0.45), 1 - seg(t, dur - 0.42, dur - 0.02) if i < len(PLAN) - 1 else 1.0)
            iris(f.c, k, "#FFD76A")
        path = f"out/c{i}.mp4"
        encode(path, int(round(dur * FPS)), fn); paths.append(path)
        print("sahne", i, round(dur, 2), flush=True)
    return paths


def audio(total):
    n = int(total * SR) + SR
    mix = np.zeros(n, np.float32)
    mix += kit.music_bed(total + 1, 7, root=293.66)[:n] * 0.38
    def add(sig, at, g=1.0):
        i0 = int(at * SR); mix[i0:i0 + len(sig)] += sig[:max(0, n - i0)] * g
    add(kit.SFX["whoosh"](), 0.05, 0.8); add(kit.SFX["chime"](), 0.4, 0.8)
    t0 = TEASER
    for i, p in enumerate(PLAN):
        cues, lens, dur = timeline(i)
        add(kit.SFX["whoosh"](), t0, 0.5)
        for ln, cu in zip(S[i], cues): add(voice(ln), t0 + cu, 0.95)
        if i in (2, 3): add(kit.SFX["chime"](), t0 + cues[1] + lens[1] + 0.05, 0.8)
        if i == 4: add(kit.SFX["chime"](), t0 + cues[2] + lens[2] + 0.05, 0.8)
        if i == 0: add(kit.SFX["ding"](), t0 + cues[0] + 2.0, 0.6)
        t0 += dur
    pk = np.abs(mix).max()
    if pk > 0.95: mix *= 0.95 / pk
    with wave.open("out/a.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix[:int(total * SR)] * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    paths = render()
    total = TEASER + sum(int(round(timeline(i)[2] * FPS)) / FPS for i in range(len(PLAN)))
    audio(total)
    open("out/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in paths))
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "out/list.txt", "-c", "copy", "out/video.mp4"])
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", "out/video.mp4", "-i", "out/a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                           "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-movflags", "+faststart",
                           f"/home/claude/work/final/{NAME}.mp4"])
    print("TAMAM", round(total, 1), "sn")
