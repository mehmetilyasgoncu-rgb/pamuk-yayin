import sys, os, subprocess, wave, math
sys.path.insert(0, '/home/claude/scripts')
import numpy as np, cv2, cairocffi as cairo
import kit
os.chdir('/home/claude/work/renk')
W, H, FPS, SR = 1280, 720, 24, kit.SR
XF = 0.45
GOK = ["#FF3B47", "#FF9F1C", "#FFD23F", "#2FBF5B", "#2F86F6", "#9B5DE5"]

# satir zamanlari (tts.wav icinde)
SATIR = [(0.00,5.23),(5.62,9.49),(10.09,16.57),(17.90,23.55),(24.78,29.96),(31.07,35.19),(35.94,39.75),(40.78,44.52),(45.09,48.39),(49.47,53.60)]
# (klip, sahne suresi, sozun baslama ani)
SAHNE = [("s1",6.7,0.9),("s2",5.8,0.5),("s3",8.0,0.5),("s4",7.2,0.5),("s5",7.0,0.5),
         ("s6",6.2,0.6),("s7",6.0,0.6),("s8",6.0,0.6),("s9",6.2,0.7),("s10",8.0,0.6)]
# renk kartlari: sahne -> (ad, renk, soz icinde an)
KART = {2:("KIRMIZI","#FF3B47",1.05), 3:("SARI","#FFC400",0.55), 4:("MAVİ","#2F86F6",0.55),
        5:("YEŞİL","#2FBF5B",0.15), 6:("TURUNCU","#FF8A1C",0.15), 7:("MOR","#9B5DE5",0.1)}
T0 = []; T = 0.0
for _, d, _ in SAHNE: T0.append(T); T += d

_c = {}
def klip(ad):
    if ad not in _c:
        while len(_c) >= 2: _c.pop(next(iter(_c)))
        raw = subprocess.run(['ffmpeg','-v','error','-i',f'c_{ad}.mp4','-f','rawvideo','-pix_fmt','bgra','-'],capture_output=True,check=True).stdout
        _c[ad] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 4)
    return _c[ad]

def kare(i, t):
    k = klip(SAHNE[i][0]); n = int(round(t * FPS)); son = len(k) - 1
    if n <= son: return k[max(0, n)].copy()
    z = 1.0 + min(0.05, (n - son) / FPS * 0.02)   # klip bitince hafif yaklasma
    M = np.float32([[z, 0, W/2*(1-z)], [0, z, H/2*(1-z)]])
    return cv2.warpAffine(k[son], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def rozet(c, i, ad, renk, k, t):
    s = kit.back(min(1, k / 0.4))
    c.save(); c.translate(W / 2 if ad == "MAVİ" else W - 222, 128); c.scale(s, s)
    c.rotate(0.035 * math.sin(t * 3.2))
    kit.rrect(c, -198, -84, 396, 168, 48, "#FFFFFF", a=0.96, line=renk, lw=10)
    kit.ell(c, -128, 0, 46, 46, renk, line="#FFFFFF", lw=6)
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(100)
    boy = min(72, 100 * 232 / c.text_extents(ad)[2])
    kit.text(c, ad, 54, boy * 0.36, boy, renk)
    c.restore()

def noktalar(c, tg):
    # ogrenilen renkler ust solda birikir
    ogr = []
    for i, (ad, renk, an) in KART.items():
        bas = T0[i] + SAHNE[i][2] + an
        if tg >= bas: ogr.append((i, renk, tg - bas))
    if not ogr or tg > T0[9]: return
    sira = list(KART)
    kit.rrect(c, 22, 22, 6 * 54 + 18, 66, 33, "#FFFFFF", a=0.55)
    for j, i in enumerate(sira):
        x = 58 + j * 54
        o = [o for o in ogr if o[0] == i]
        if not o:
            kit.ell(c, x, 55, 15, 15, "#FFFFFF", line="#8A93B0", lw=3); continue
        s = kit.back(min(1, o[0][2] / 0.45))
        hop = 7 * abs(math.sin(tg * 6 + j * 0.7)) if tg >= T0[8] else 0
        kit.ell(c, x, 55 - hop, 22 * s, 22 * s, o[0][1], line="#FFFFFF", lw=4)

def kaplama(f, i, t, tg):
    surf = cairo.ImageSurface.create_for_data(memoryview(f).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
    c = cairo.Context(surf)
    bas = SAHNE[i][2]
    if i == 0 and 0.25 < t < 6.2:
        s = kit.back(min(1, (t - 0.25) / 0.55))
        if t > 5.8: s *= max(0, (6.2 - t) / 0.4)
        c.save(); c.translate(W / 2, 640); c.scale(s, s)
        kit.rainbow_text(c, "Renk Treni", 0, 0, 110, GOK, ow=18)
        c.restore()
    if i == 1:
        for n, (an, yazi) in enumerate([(1.45, "Çuf!"), (1.85, "Çuf!"), (2.25, "Çuf!")]):
            k = t - bas - an + 0.05
            if 0 < k and t < bas + 3.9:
                s = kit.back(min(1, k / 0.3))
                c.save(); c.translate(820 + n * 165, 135 + (n % 2) * 55); c.scale(s, s); c.rotate((-0.1, 0.08, -0.05)[n])
                kit.text(c, yazi, 0, 0, 68, "#FFFFFF", outline="#E8503A", ow=14); c.restore()
    if i in KART:
        ad, renk, an = KART[i]; k = t - bas - an
        if k > 0: rozet(c, i, ad, renk, k, t)
    if i == 8:
        k = t - bas - 0.1
        if k > 0:
            s = kit.back(min(1, k / 0.5))
            c.save(); c.translate(W / 2, 645); c.scale(s, s)
            kit.rainbow_text(c, "Gökkuşağı!", 0, 0, 96, GOK, ow=17); c.restore()
    if i == 9:
        for an, yazi, son in [(0.1, "Aferin sana!", 3.05), (3.35, "Hoşça kal!", 99)]:
            k = t - bas - an
            if 0 < k and t - bas < son:
                s = kit.back(min(1, k / 0.45))
                c.save(); c.translate(W / 2, 642); c.scale(s, s)
                kit.rainbow_text(c, yazi, 0, 0, 92, GOK, ow=17); c.restore()
    noktalar(c, tg)
    surf.flush()

def goruntu(tg):
    i = max(j for j in range(len(SAHNE)) if T0[j] <= tg + 1e-9)
    t = tg - T0[i]
    f = kare(i, t)
    if i and t < XF:
        a = t / XF
        f = cv2.addWeighted(f, a, kare(i - 1, tg - T0[i - 1]), 1 - a, 0)
    kaplama(f, i, t, tg)
    if tg < 0.5: f = cv2.convertScaleAbs(f, alpha=tg / 0.5)
    if tg > T - 1.2: f = cv2.convertScaleAbs(f, alpha=max(0, (T - tg) / 1.2))
    return f

# ---------- ses ----------
def duduk(dur=0.55):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2*np.pi*fr*(t + 0.0015*np.sin(2*np.pi*6*t))) for fr in (587.3, 740.0, 880.0)) / 3
    env = np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.15)
    return (s * env * 0.6).astype(np.float32)

def cuf(seed):
    rng = np.random.default_rng(seed); n = int(0.16 * SR)
    g = rng.standard_normal(n).astype(np.float32)
    g = cv2.blur(g.reshape(1, -1), (9, 1)).ravel()
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.012) * np.exp(-t * 22)
    return (g / np.abs(g).max() * env).astype(np.float32)

def ses():
    w = wave.open('tts.wav'); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    open('tts24.raw','wb').write(a.tobytes())
    # ses guzellestirme: alt ugultu temizligi, hafif sicaklik ve parlaklik, yumusak sikistirma
    raw = subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','tts24.raw','-af',
        'highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-18dB:ratio=2:attack=8:release=160:makeup=1.5',
        '-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    a = np.frombuffer(raw, np.float32)
    n = int(T * SR); nar = np.zeros(n, np.float32); fx = np.zeros(n, np.float32)
    def koy(buf, s, t, g=1.0):
        i = int(t * SR); L = min(len(s), n - i)
        if L > 0: buf[i:i + L] += s[:L] * g
    for i, (s, e) in enumerate(SATIR):
        sec = a[int(max(0, s - 0.06) * SR):int((e + 0.12) * SR)].copy()
        m = int(0.02 * SR); sec[:m] *= np.linspace(0, 1, m); sec[-m:] *= np.linspace(1, 0, m)
        bas = T0[i] + SAHNE[i][2]
        assert SAHNE[i][2] + (e - s) <= SAHNE[i][1] - 0.2, ('tasma', i)
        koy(nar, sec, bas - 0.06)
    pop, ding = kit.synth_pop(), kit.synth_ding()
    for i, (ad, renk, an) in KART.items():
        koy(fx, pop, T0[i] + SAHNE[i][2] + an, 0.30); koy(fx, ding, T0[i] + SAHNE[i][2] + an + 0.08, 0.16)
    koy(fx, duduk(0.35), T0[1] + 0.05, 0.22)
    koy(fx, duduk(0.7), T0[1] + SAHNE[1][2] + 3.95, 0.24)
    for k in range(14):
        koy(fx, cuf(k), T0[1] + 2.9 + k * 0.21, 0.10)
    for k, fr in enumerate([523, 659, 784, 1046]):
        tt = np.arange(int(0.9 * SR)) / SR
        koy(fx, (np.sin(2*np.pi*fr*tt) * np.exp(-tt * 4.5)).astype(np.float32), T0[8] + 0.15 + k * 0.13, 0.14)
    koy(fx, duduk(0.8), T0[9] + SAHNE[9][2] + 4.35, 0.18)
    muz = kit.music_bed(n / SR + 0.5, 11, bpm=96)[:n]
    akt = cv2.blur((np.abs(nar) > 0.015).astype(np.float32).reshape(1, -1), (int(0.6 * SR) | 1, 1)).ravel()
    mix = nar * 1.0 + muz * (0.62 - 0.40 * np.clip(akt * 2.5, 0, 1)) + fx
    f1 = int(0.4 * SR); f2 = int(1.6 * SR); mix[:f1] *= np.linspace(0, 1, f1); mix[-f2:] *= np.linspace(1, 0, f2)
    mix = np.clip(mix, -1, 1)
    with wave.open('ses.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype(np.int16).tobytes())

print('sure', T, [round(x, 1) for x in T0])
if sys.argv[1:] and sys.argv[1] == 'kare':
    G = []
    for s in sys.argv[2:]:
        f = cv2.resize(goruntu(float(s)), (426, 240))[:, :, :3].copy()
        cv2.putText(f, s, (6, 232), 0, 0.5, (255, 255, 255), 1); G.append(f)
    while len(G) % 3: G.append(np.zeros_like(G[0]))
    cv2.imwrite('kare.png', np.vstack([np.hstack(G[i:i + 3]) for i in range(0, len(G), 3)]))
else:
    ses()
    enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-i','ses.wav','-c:v','libx264','-preset','slow','-crf','19','-pix_fmt','yuv420p',
        '-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','renk_treni.mp4'], stdin=subprocess.PIPE)
    for n in range(int(T * FPS)):
        enc.stdin.write(goruntu(n / FPS).tobytes())
    enc.stdin.close(); enc.wait()
    print('BITTI', os.path.getsize('renk_treni.mp4'), enc.returncode)
