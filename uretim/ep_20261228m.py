"""28 Aralik - uzun video A: Muzik Aletleri (davul, tef, fluft, ksilofon, gitar). Sahne perdeli konser salonu, kulis, orkestra cukuru."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
import obj_muzik as om
import kit

kit.MUSIC_BPM = 92
kit.MUSIC_MEL = 0.45
ACC = "#7A3BC8"

def parts_to_sfx():
    om.reg0("tom", lambda: om.s_tom(140))
    om.reg0("tom2", lambda: om.s_tom(110, 0.6, 0.8))
parts_to_sfx()

def notes_up(c, t, evs, x0, y0, dx=70, rise=190, life=1.6, size=48):
    cols = ("#FF4D6D", "#FF9F1C", "#2EC27E", "#2E9BFF", "#9B5DE5")
    for i, te in enumerate(evs):
        a = t - te
        if 0 <= a < life:
            q = a / life
            om.nota(c, x0 + dx * math.sin(a * 2.4 + i * 1.3), y0 - rise * q, size - 10 * q, cols[i % 5], 1 - q * q, "\u266a\u266b"[i % 2])

def follow(t, hits, base):
    """hits: [(zaman, x)] -> aktif vurusa kayan x"""
    if not hits: return base
    if t < hits[0][0] - 0.5: return base
    px = base
    prev_t, prev_x = hits[0][0] - 0.5, base
    for (h, hx) in hits:
        if t < h:
            return lerp(prev_x, hx, ease_io(seg(t, prev_t, h - 0.05)))
        prev_t, prev_x = h, hx
    return lerp(prev_x, base, ease_io(seg(t, prev_t + 0.8, prev_t + 1.8)))

# ------------------------------------------------------------ 0) acilis
L0 = ["Merhaba! Ben Pamuk.", "Bugün müzik aletlerini tanıyacağız.", "Perde açılıyor, konsere hoş geldiniz!"]
def f0(x):
    c, t = x.c, x.t
    k = ease_io(seg(t, x.at(2) + 0.1, x.at(2) + 2.4))
    om.salon(c, t, "kirmizi", k, spots=(300, 980))
    title = "Müzik Aletleri"
    cols = ["#FF4D6D", "#FF9F1C", "#F5B800", "#22B573", "#2E8BFF", "#9B5DE5"]
    size = 96
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    total = c.text_extents(title)[4]; x0 = W / 2 - total / 2; n = 0
    for i, ch in enumerate(title):
        if ch == " ": continue
        adv = c.text_extents(title[:i])[4]; cw = c.text_extents(ch)[4]
        kk = pop(t, 0.35 + i * 0.06, 0.5)
        if kk > 0.02:
            c.save(); c.translate(x0 + adv + cw / 2, 235 + 7 * math.sin(t * 4 + i * 0.6)); c.scale(kk, kk)
            text(c, ch, 0, 4, size, "#2A1B4A", a=0.25)
            text(c, ch, 0, 0, size, cols[n % 6], "#FFFFFF", 12); c.restore()
        n += 1
    plate_text(c, "Pamuk ve Maviş", W / 2, 332, 42, ACC, pop(t, 1.6, 0.5))
    lift, sq = hop(t, 0.9, 80, 0.6, 2)
    pamuk(c, 300, 690, 1.0, t, "happy", "wave", x.m, lift, sq)
    fishbowl(x.f, 650, 618, 74, t)
    walk_in = 1 - ease_out(seg(t, 0.2, 2.2))
    tospik(c, 1010 + 420 * walk_in, 690, 0.95, t, 0.0, flip=True, walk=t * 9 if walk_in > 0.01 else None)
    om.kirpi(c, 880 + 0 * k, 692, 0.8, t, 0.0, hands=((-62, -34), (62 - 20 * math.sin(t * 5) * (1 if t > 3 else 0), -40 - 22 * (1 if t > 3 else 0))))
s0 = scene(L0, f0, gaps=[.6, .8, .6], lead=1.3, tail=1.0, sfx=[(0.35, "pop"), (0.6, "pop"), (0.85, "pop"), (1.6, "ding"), (2, "chime")], wipe="#E04A5C")

# ------------------------------------------------------------ 1) kulis
L1 = ["Kulise geldik! Burası sahnenin arkası.", "Bak, burada bir sürü müzik aleti var.", "Davul, tef, flüt, ksilofon ve gitar!"]
ITEMS = [("Davul", 250, "#D6337C"), ("Tef", 455, "#2E9B5F"), ("Flüt", 650, "#2E8BFF"), ("Ksilofon", 850, "#E8860C"), ("Gitar", 1040, "#B8541A")]
def f1(x):
    c, t = x.c, x.t
    om.kulis(c, t)
    for i, (nm, ix, cl) in enumerate(ITEMS):
        k = pop(t, x.at(2) + 0.15 + i * 0.58, 0.5)
        if k <= 0.03: continue
        c.save(); c.translate(ix, 392); c.scale(k, k); c.translate(-ix, -392)
        if i == 0: om.davul(c, ix, 392, 0.5, 0, t)
        elif i == 1: om.tef(c, ix, 346, 44, 0.1, 0, t)
        elif i == 2: om.flut(c, (ix - 75, 372), (ix + 75, 386), 14)
        elif i == 3: om.ksilofon(c, ix, 352, 0.28, None, (), t)
        else: om.gitar(c, ix - 6, 362, -1.1, 0.4, 0, t)
        c.restore()
        plate_text(c, nm, ix, 480, 34, cl, k)
    wk = ease_out(seg(t, 0.2, 1.8))
    px = lerp(-140, 150, wk)
    walking = (t * 9) if wk < 0.99 else None
    pamuk(c, px, 700, 0.95, t, "happy", "wave" if (wk >= 0.99 and t < x.end(0) + 0.5) else ("point_r" if t > x.at(1) else "down"), x.m, walk=walking)
    om.kirpi(c, 1130, 705, 0.85, t, 0.0, hands=((-62, -34), (62, -34 - 20 * pop(t, x.at(2), .4))))
s1 = scene(L1, f1, gaps=[.6, .7, .5], tail=1.6, sfx=[(2, "pop")] + [(0.0, "whoosh")], wipe="#FFD66B")

# ------------------------------------------------------------ 2) davul
L2 = ["İlk müzik aletimiz davul!", "Davula iki sopayla vurulur.", "Haydi, vuruşları birlikte sayalım!", "Bir.", "İki.", "Üç.", "Dört.", "Dört kere vurduk! Aferin!",
      "Şimdi yavaş çalıyorum.", "Şimdi de hızlı çalıyorum!", "Davul yavaş da çalınır, hızlı da çalınır."]
om.reg("davul_yavas", L2[8], lambda: om.b_davul(om.DAVUL_YAVAS))
om.reg("davul_hizli", L2[9], lambda: om.b_davul(om.DAVUL_HIZLI, 150))
def f2(x):
    c, t = x.c, x.t
    om.salon(c, t, "kirmizi", 1.0, spots=(250, 1030))
    cnt = [x.at(i) for i in range(3, 7)]
    slow = [om.t0(x, 8) + o for o in om.DAVUL_YAVAS]
    fast = [om.t0(x, 9) + o for o in om.DAVUL_HIZLI]
    allh = cnt + slow + fast
    hk = om.hitk(t, allh)
    Lt = cnt[0::2] + slow[0::2] + fast[0::2]; Rt = cnt[1::2] + slow[1::2] + fast[1::2]
    lift, sq = 5 * hk, 0.03 * hk
    px, py = 640, 580
    pamuk(c, px, py, 1.0, t, "laugh" if hk > 0.5 else "happy", "hold", x.m, lift, sq, tilt=0.02 * math.sin(t * 3))
    om.davul(c, px, 706, 1.05, hk, t)
    uL, uR = om.swing(t, Lt), om.swing(t, Rt)
    aL = lerp(1.84 + 1.15, 1.84, uL); aR = lerp(1.30 - 1.15, 1.30, uR)
    hy = py - 81 - lift
    om.sopa(c, px - 14, hy, aL, 100, 10, "#FF9F1C"); om.sopa(c, px + 14, hy, aR, 100, 10, "#FF4D6D")
    om.paw(c, px - 14, hy, 13); om.paw(c, px + 14, hy, 13)
    n = sum(1 for h in cnt if t >= h)
    if n and t < x.at(8):
        plate_text(c, str(n), 215, 360, 128, "#D6337C", pop(t, x.at(2 + n), 0.35))
    if x.at(8) <= t < x.at(9) - 0.2: plate_text(c, "Yavaş", 215, 360, 78, "#2E8BFF", pop(t, x.at(8), 0.4))
    if x.at(9) <= t < x.at(10) - 0.2: plate_text(c, "Hızlı", 215, 360, 78, "#E8441C", pop(t, x.at(9), 0.4))
    if t >= x.at(7): confetti(c, t - x.at(7), 640, 330, seed=28)
    fishbowl(x.f, 150, 628, 62, t)
    tb = 0 if not allh else 14 * hk
    tospik(c, 1120, 690 - tb, 0.9, t, 0.0, flip=True)
    notes_up(c, t, allh, 640, 460, 180, 200)
s2 = scene(L2, f2, gaps=[.5, .5, .6, .55, .55, .55, .55, .6, 3.0, 2.4, .5], tail=1.3,
           sfx=[(3, "tom"), (4, "tom"), (5, "tom"), (6, "tom2"), (7, "chime"), (8, "davul_yavas"), (9, "davul_hizli")], wipe="#E04A5C")

# ------------------------------------------------------------ 3) tef
L3 = ["Sıradaki alet tef!", "Tefi sallarız ve tıngır tıngır ses çıkarır.", "Bak, kenarında küçük sarı zilleri var.", "Dinle! Tıngır, tıngır, tıngır!", "Tef küçük ama çok neşeli bir alettir."]
om.reg("tef_demo", L3[3], lambda: om.b_tef(om.TEF_DEMO))
def f3(x):
    c, t = x.c, x.t
    ts = [om.t0(x, 3) + o for o in om.TEF_DEMO]
    sh = min(1.0, om.hitk(t, ts, 0.25) * 1.5)
    z = 1.0 + 0.34 * ease_io(seg(t, x.at(2) - 0.2, x.at(2) + 1.0)) - 0.34 * ease_io(seg(t, x.end(2) + 0.6, x.end(2) + 1.8))
    camera(c, z, 590, 450)
    om.salon(c, t, "yesil", 1.0, spots=(320, 960))
    pxx, pyy, ps = 470, 665, 1.05
    lift, sq = hop(t, ts[0] - 0.05, 36, 0.5, 6) if t >= ts[0] - 0.05 else (0.0, 0.0)
    pamuk(c, pxx, pyy, ps, t, "laugh" if t > ts[0] else "happy", "wave", x.m, lift * 0.5, sq * 0.5)
    a = -2.45 + 0.35 * math.sin(9 * t)
    hx = pxx + ps * (52 - 53 * math.sin(a)); hy = pyy - lift * 0.5 + ps * (-122 + 53 * math.cos(a))
    dx, dy = -math.sin(a), math.cos(a)
    om.tef(c, hx + 30 * dx * ps, hy + 30 * dy * ps, 72, 0.15, sh, t)
    if sh > 0.2:
        for j in range(5):
            twinkle(c, t, hx + 30 * dx * ps + 90 * math.cos(j * 1.26 + t * 3), hy + 30 * dy * ps + 90 * math.sin(j * 1.26 + t * 3), 16, "#FFF3A0", j)
    om.kirpi(c, 170, 690, 0.85, t, 0.0, tilt=0.07 * math.sin(t * (6 if sh > 0.2 else 2.0)),
             hands=((-60, -40 - 20 * abs(math.sin(t * 6)) * (1 if t > ts[0] else 0)), (60, -40 - 20 * abs(math.sin(t * 6 + 1)) * (1 if t > ts[0] else 0))))
    tospik(c, 900, 690 - 16 * om.hitk(t, ts, 0.2), 0.95, t, 0.0, flip=True)
    fishbowl(x.f, 1140, 628, 62, t)
    notes_up(c, t, ts, 590, 400, 120, 220)
    c.save(); c.identity_matrix()
    if t >= x.at(3) and t < x.at(4): plate_text(c, "Tıngır tıngır!", W / 2, 640, 56, "#2E9B5F", pop(t, x.at(3), 0.4))
    c.restore()
s3 = scene(L3, f3, gaps=[.5, .6, .7, 3.6, .5], tail=1.3, sfx=[(2, "pop"), (3, "tef_demo")], wipe="#4BD39A")

# ------------------------------------------------------------ 4) fluft
L4 = ["Şimdi flüt zamanı!", "Bu arkadaşımız Dikenli.", "Dikenli flüt çalmayı çok seviyor.", "Flüte üfleriz, parmaklarımızla delikleri kapatırız.", "Dinle! Flüt tatlı tatlı öter.", "Flütün sesi ince ve yumuşaktır."]
om.reg("flut_demo", L4[4], lambda: om.b_flut(om.FLUT_DEMO))
def f4(x):
    c, t = x.c, x.t
    om.salon(c, t, "mor", 1.0, spots=(350, 930))
    nt = [om.t0(x, 4) + o for o, f, d in om.FLUT_DEMO]
    playing = any(te <= t < te + d for te, (o, f, d) in zip(nt, om.FLUT_DEMO))
    playing = playing or (om.t0(x, 4) <= t < om.t0(x, 4) + 3.4)
    kv = pop(t, 0.2, 0.6)
    ky = 705 + 0 * kv
    def hold(cc):
        om.flut(cc, (4, -80), (44, -2), 15)
    wob = 6 * math.sin(t * 14) if playing else 0
    om.kirpi(c, 640, ky - 0 * kv, 1.35 * (0.6 + 0.4 * kv), t, 0.0, mood="happy", hold=hold, hands=((8, -58 + wob * 0.5), (30, -30 - wob * 0.5)),
             lift=4 * abs(math.sin(t * 6)) if playing else 0, tilt=0.05 * math.sin(t * 3) if playing else 0)
    pamuk(c, 230, 690, 0.98, t, "happy", "point_r" if t < x.at(3) else "down", x.m, look=(8, -2))
    tospik(c, 1060, 690, 0.95, t, 0.0, flip=True)
    fishbowl(x.f, 1170, 630, 56, t, False)
    notes_up(c, t, nt, 700, 420, 90, 200)
s4 = scene(L4, f4, gaps=[.4, .5, .6, .7, 4.0, .5], tail=1.3, sfx=[(0, "pop"), (4, "flut_demo")], wipe="#B08CFF")

# ------------------------------------------------------------ 5) ksilofon
L5 = ["Şimdi ksilofona bakalım!", "Ksilofonun rengârenk tuşları var.", "Uzun tuşlar kalın ve alçak ses çıkarır.", "Kısa tuşlar ince ve yüksek ses çıkarır.",
      "Dinle! Önce alçak sesler.", "Şimdi yüksek sesler.", "Haydi, alçaktan yükseğe çalalım!"]
om.reg("xylo_low", L5[4], lambda: om.b_xylo(om.XYLO_LOW))
om.reg("xylo_high", L5[5], lambda: om.b_xylo(om.XYLO_HIGH))
om.reg("xylo_scale", L5[6], lambda: om.b_xylo(om.XYLO_SCALE))
KS_Y, KS_S = 575, 0.95
def f5(x):
    c, t = x.c, x.t
    om.salon(c, t, "turuncu", 1.0, spots=(180, 1100))
    low = [(om.t0(x, 4) + o, i) for o, i in om.XYLO_LOW]
    high = [(om.t0(x, 5) + o, i) for o, i in om.XYLO_HIGH]
    sc_ = [(om.t0(x, 6) + o, i) for o, i in om.XYLO_SCALE]
    hits = low + high + sc_
    bx = lambda i: om.ksilofon_x(640, KS_S, i)
    px = follow(t, [(h, bx(i)) for h, i in hits], 640)
    act = None
    for h, i in hits:
        if h <= t < h + 0.4: act = i
    glow = ()
    if x.at(2) <= t < x.end(2) + 0.6: glow = (0, 1, 2)
    if x.at(3) <= t < x.end(3) + 0.6: glow = (5, 6, 7)
    pamuk(c, px, 645, 0.88, t, "happy", "hold", x.m, tilt=0.025 * math.sin(t * 3))
    om.ksilofon(c, 640, KS_Y, KS_S, act, glow, t)
    hy = 645 - 71.4
    for side, (sgn, col_) in enumerate(((-1, "#FF4D6D"), (1, "#2E9BFF"))):
        mine = [(h, i) for k, (h, i) in enumerate(hits) if k % 2 == side]
        u = om.swing(t, [h for h, i in mine])
        tgt = None
        # en yakin vurus
        best = None
        for h, i in mine:
            if best is None or abs(h - t) < abs(best[0] - t): best = (h, i)
        pv = (px + sgn * 13, hy)
        rest = (px + sgn * 34, hy - 58)
        if best:
            ln = (250 - best[1] * 17) * KS_S
            tipp = (bx(best[1]), KS_Y - ln / 2 + 24)
        else:
            tipp = rest
        tip = (lerp(rest[0], tipp[0], u), lerp(rest[1], tipp[1], u))
        om.tokmak(c, pv, tip, col_)
        om.paw(c, pv[0], pv[1], 12)
    if x.at(2) <= t < x.end(2) + 0.6: plate_text(c, "Alçak ses", 230, 170, 56, "#2E8BFF", pop(t, x.at(2), 0.4))
    if x.at(3) <= t < x.end(3) + 0.6: plate_text(c, "Yüksek ses", 1040, 170, 56, "#E8441C", pop(t, x.at(3), 0.4))
    tospik(c, 1130, 690, 0.8, t, 0.0, flip=True)
    om.kirpi(c, 150, 695, 0.75, t, 0.0, tilt=0.05 * math.sin(t * 4))
    notes_up(c, t, [h for h, i in hits], 640, 440, 260, 200)
s5 = scene(L5, f5, gaps=[.5, .6, .7, .6, 2.8, 2.8, 4.7], tail=1.3, sfx=[(1, "pop"), (4, "xylo_low"), (5, "xylo_high"), (6, "xylo_scale")], wipe="#FFA24A")

# ------------------------------------------------------------ 6) gitar
L6 = ["Son aletimiz gitar!", "Gitarın telleri var. Tellere dokununca ses çıkar.", "Dikenli telleri tek tek çalıyor.", "Dinle, gitar çalıyor!", "Gitar çalınca herkes mutlu oluyor."]
om.reg("gitar_demo", L6[3], lambda: om.b_gitar(om.GITAR_DEMO))
def f6(x):
    c, t = x.c, x.t
    om.salon(c, t, "mavi", 1.0, spots=(270, 1010))
    gt = [om.t0(x, 3) + o for o, f in om.GITAR_DEMO]
    hk = om.hitk(t, gt, 0.25)
    playing = om.t0(x, 3) <= t < om.t0(x, 3) + 3.2
    ang = -0.62
    def hold(cc):
        om.gitar(cc, 8, -52, ang, 0.62, hk, t)
    strum = 14 * math.sin(t * 22) * (1 if hk > 0.3 else 0)
    om.kirpi(c, 640, 700, 1.35, t, 0.0, hold=hold, hands=((18, -59 + strum), (79, -103)), tilt=0.04 * math.sin(t * 3) if playing else 0,
             lift=3 * hk)
    pamuk(c, 300, 690, 0.98, t, "happy", "hold" if playing else "down", x.m, look=(8, -2), tilt=0.03 * math.sin(t * 3) if playing else 0)
    tospik(c, 1090, 690 - (8 * math.sin(t * 4) if playing else 0), 0.95, t, 0.0, flip=True)
    fishbowl(x.f, 120, 636, 58, t)
    notes_up(c, t, gt, 740, 470, 90, 220)
    if t >= x.at(4): 
        for i in range(5): kit.heart(c, 440 + i * 100, 200 - ((t * 40 + i * 30) % 60), .22, "#FF6B8B")
s6 = scene(L6, f6, gaps=[.5, .6, .8, 3.9, .5], tail=1.4, sfx=[(0, "pop"), (3, "gitar_demo")], wipe="#70AEFF")

# ------------------------------------------------------------ 7) soru zamani
L7 = ["Soru zamanı! Dinle, bu sesi hangi alet çıkarıyor?", "Evet! Bu davulun sesi.",
      "İkinci soru! Dinle, bu hangi alet?", "Doğru! Bu flütün sesi.",
      "Son soru! Şimdi dinle.", "Aferin! Tef tıngır tıngır öter."]
om.reg("q_davul", L7[0], lambda: om.b_davul(om.Q_DAVUL))
om.reg("q_flut", L7[2], lambda: om.b_flut(om.Q_FLUT))
om.reg("q_tef", L7[4], lambda: om.b_tef(om.Q_TEF))
def icon(key, t):
    def fn(cc, r):
        if key == "davul": om.davul(cc, 0, 62, 0.72, 0, t)
        elif key == "tef": om.tef(cc, 0, 6, 92, 0.1, 0, t)
        elif key == "flut": om.flut(cc, (-78, -78), (78, 72), 26)
        elif key == "ksilofon": om.ksilofon(cc, 0, -8, 0.40, None, (), t)
        elif key == "gitar": om.gitar(cc, -50, 36, -0.78, 0.62, 0, t)
    return fn
QZ7 = [(0, 1, ["flut", "davul", "tef"], 1, "Bu hangi alet?"), (2, 3, ["ksilofon", "gitar", "flut"], 2, "Bu hangi alet?"), (4, 5, ["tef", "davul", "gitar"], 0, "Bu hangi alet?")]
def f7(x):
    c, t = x.c, x.t
    om.orkestra(c, t)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QZ7[g]
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 395, 150, lambda i, cx, cy, r, hl: icon(keys[i], t)(c, r), good, None, ttl, ACC, 0)
    # ses calarken notalar
    evs = [om.t0(x, qi) + o for o in (0.0, 0.5, 1.0, 1.5)]
    if qi <= 4 and not (t > x.at(ai)):
        notes_up(c, t, evs, 640, 640, 220, 120, 1.4, 40)
    pamuk(c, 105, 705, 0.5, t, "happy", "up" if t > x.at(ai) else "down", x.m)
s7 = scene(L7, f7, gaps=[2.9, .8, 3.3, .8, 2.9, .8], tail=1.4, sfx=[(0, "q_davul"), (1, "chime"), (2, "q_flut"), (3, "chime"), (4, "q_tef"), (5, "chime")], wipe="#5B8CFF")

# ------------------------------------------------------------ 8) sayma
L8 = ["Haydi, aletlerimizi sayalım!", "Bir, davul.", "İki, tef.", "Üç, flüt.", "Dört, ksilofon.", "Beş, gitar.", "Beş müzik aleti var!"]
ROWX = [320, 545, 775, 1000, 1195]
def inst_icon(c, i, x_, t, s=1.0, hit=0.0):
    if i == 0: om.davul(c, x_, 698, 0.74 * s, hit, t)
    elif i == 1: om.tef(c, x_, 632, 66 * s, 0.1, hit, t)
    elif i == 2: om.flut(c, (x_ - 100 * s, 622), (x_ + 100 * s, 676), 21)
    elif i == 3: om.ksilofon(c, x_, 592, 0.34 * s, None, (), t)
    else: om.gitar(c, x_ - 30, 650, -0.9, 0.54 * s, 0, t)
def f8(x):
    c, t = x.c, x.t
    om.salon(c, t, "mor", 1.0, spots=(300, 980), disco=True)
    for i in range(5):
        k = pop(t, x.at(1 + i) - 0.05, 0.4)
        h = 1 if (x.at(1 + i) <= t < x.at(1 + i) + 0.35) else 0
        inst_icon(c, i, ROWX[i], t, 1.0 + 0.12 * h, h)
        if k > 0.03:
            plate_text(c, str(i + 1), ROWX[i], 440, 84, ("#FF4D6D", "#FF9F1C", "#2EA85A", "#2E8BFF", "#9B5DE5")[i], k)
    if t >= x.at(6):
        plate_text(c, "5", 700, 300, 150, "#D6337C", pop(t, x.at(6), .45))
        confetti(c, t - x.at(6), 700, 300, seed=29)
    pamuk(c, 130, 690, 0.95, t, "happy", "up" if t >= x.at(6) else ("point_r" if t > x.at(0) else "down"), x.m)
s8 = scene(L8, f8, gaps=[.6, .6, .6, .6, .6, .6, .5], tail=1.3, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "chime")], wipe="#B08CFF")

# ------------------------------------------------------------ 9) konser tekerlemesi
L9 = ["Haydi, birlikte konser yapalım!", "Dum dum dum, davul çalar!", "Tıngır tıngır, tef sallanır!", "Fiyu fiyu, flüt öter!", "Tın tın tın, ksilofon şarkı söyler!", "Gitar çalar, herkes oynar!"]
KD = [0.0, 0.3, 0.6, 0.75, 0.9, 1.2]
KT = [0.0, 0.35, 0.7, 1.05]
KF = [(0.0, 880.0, .3), (0.35, 988.0, .3), (0.7, 1175.0, .7)]
KX = [(0.0, 0), (0.3, 2), (0.6, 4), (0.9, 7)]
KG = [(0.0, 130.8), (0.07, 196.0), (0.14, 261.6), (0.21, 329.6), (0.28, 392.0), (0.9, 523.25)]
om.reg("k_davul", L9[1], lambda: om.b_davul(KD), 0.25)
om.reg("k_tef", L9[2], lambda: om.b_tef(KT), 0.25)
om.reg("k_flut", L9[3], lambda: om.b_flut(KF), 0.25)
om.reg("k_xylo", L9[4], lambda: om.b_xylo(KX), 0.25)
om.reg("k_gitar", L9[5], lambda: om.b_gitar(KG), 0.25)
def f9(x):
    c, t = x.c, x.t
    om.salon(c, t, "mavi", 1.0, spots=(250, 1030), disco=True)
    tp = [om.t0(x, 1 + i, 0.25) for i in range(5)]
    act = -1
    for i in range(5):
        if tp[i] <= t < tp[i] + (1.7 if i != 4 else 2.0): act = i
    # karakterler arkada
    rank = [0] * 5
    lift_p, sq_p = hop(t, tp[act], 40, 0.4, 3) if act >= 0 and t - tp[act] < 1.2 else (0.0, 0.0)
    tospik(c, 230, 580 - (12 * abs(math.sin(t * 9)) if act in (0, 1) else 0), 0.8, t, 0.0, flip=False)
    pamuk(c, 520, 575, 0.95, t, "laugh" if act >= 0 else "happy", "up" if act >= 0 else "wave", x.m, lift_p, sq_p, tilt=0.05 * math.sin(t * 6) if act >= 0 else 0)
    c.save()
    rrect(c, 724, 584, 132, 70, 12, "#9A6B3C", 1, "#5E3A1C", 3)
    c.restore()
    fishbowl(x.f, 790, 520, 62, t, False)
    om.kirpi(c, 1030, 585, 0.85, t, 0.0, tilt=0.07 * math.sin(t * 7) if act >= 0 else 0,
             hands=((-62, -34 - 22 * abs(math.sin(t * 7)) * (1 if act >= 0 else 0)), (62, -34 - 22 * abs(math.sin(t * 7 + 1)) * (1 if act >= 0 else 0))))
    # on sira aletler
    for i in range(5):
        h = om.hitk(t, [tp[i] + o for o in ([0.0, 0.3, 0.6, 0.75, 0.9, 1.2] if i == 0 else [0.0, .35, .7, 1.05] if i == 1 else [0.0, 0.35, 0.7] if i == 2 else [0.0, .3, .6, .9] if i == 3 else [0.0, .9])], 0.15)
        inst_icon(c, i, ROWX[i], t, 1.0 + 0.16 * h, h)
    tt = [tp[i] for i in range(5)]
    for i in range(5):
        if tp[i] <= t < tp[i] + 1.6:
            notes_up(c, t, [tp[i], tp[i] + 0.4, tp[i] + 0.8], ROWX[i], 560, 60, 230, 1.4, 44)
    if t >= x.end(5) - 0.2: confetti(c, t - x.end(5) + 0.2, 640, 250, seed=33)
s9 = scene(L9, f9, gaps=[.7, 1.9, 1.7, 1.7, 1.8, 1.9], tail=1.4, sfx=[(1, "k_davul"), (2, "k_tef"), (3, "k_flut"), (4, "k_xylo"), (5, "k_gitar")], wipe="#70AEFF")

# ------------------------------------------------------------ 10) kapanis
L10 = ["Müzik aletlerini tanımak çok eğlenceliydi.", "Her aletin kendine özgü bir sesi var.", "Yeni maceralarda görüşürüz. Hoşça kalın!"]
def f10(x):
    c, t = x.c, x.t
    k = 1.0 - 0.62 * ease_io(seg(t, x.at(2) + 0.8, x.dur - 0.5))
    om.salon(c, t, "kirmizi", k, spots=(300, 980))
    lift, sq = hop(t, x.at(2) + 0.2, 60, 0.55, 3)
    pamuk(c, 520, 690, 1.05, t, "happy", "wave", x.m, lift, sq)
    tospik(c, 870, 690, 1.0, t, 0.0, flip=True)
    fishbowl(x.f, 310, 630, 66, t)
    om.kirpi(c, 1060, 695, 0.95, t, 0.0, hands=((-62, -34), (62 + 8 * math.sin(t * 9), -90)))
    for i in range(7):
        kit.heart(c, 250 + i * 130, 150 + 10 * math.sin(t * 2 + i), 0.34 * pop(t, 0.5 + i * 0.12), ("#FF6B8B", "#FF9F1C", "#2EC27E", "#2E9BFF")[i % 4])
    c.save(); c.identity_matrix(); plate_text(c, "Görüşürüz!", W / 2, 245, 76, "#E0457B", pop(t, 0.4)); c.restore()
s10 = scene(L10, f10, gaps=[.6, .6, .5], tail=2.0, sfx=[(0.4, "ding")], wipe="#E04A5C")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
EPISODES = [("20261228_u1_muzik", SCENES, 1280, 720, 281201)]

def cover(f):
    c = f.c
    om.salon(c, 1.0, "kirmizi", 1.0, spots=(300, 980), footlights=True)
    om.davul(c, 250, 705, 0.95, 0, 1.0)
    om.ksilofon(c, 1010, 560, 0.62, None, (), 1.0)
    om.kirpi(c, 470, 700, 1.15, 1.0, 0.0, hold=lambda cc: om.gitar(cc, 8, -52, -0.62, 0.62, 0, 1.0), hands=((18, -59), (79, -103)))
    pamuk(c, 750, 700, 1.2, 1.0, "laugh", "wave", 0.0)
    om.tef(c, 750 + 1.2 * 86 + 28, 700 - 1.2 * 163 - 25, 80, 0.15, 0, 1.0)
COVERS = {"20261228_u1_muzik": cover}
