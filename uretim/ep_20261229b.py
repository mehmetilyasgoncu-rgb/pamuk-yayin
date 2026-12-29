"""29 Aralik - uzun video B: Evimizin Odalari. Kesit ev (2 kat, 4 oda), kamera odadan odaya kayar, merdiven sayma,
quiz x2, esya esleme, ev sarkisi. 1280x720."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
from obj_oda import *
from obj_gunler import fit
import kit

PS = 0.5                       # Pamuk oda ici olcegi
TOSX = 960.0                   # Tospik salonda
RED = "#E85D75"

# ------------------------------------------------------------ yardimcilar
def track(t, pts):
    if t <= pts[0][0]: return pts[0][1]
    for (ta, va), (tb, vb) in zip(pts, pts[1:]):
        if t <= tb: return lerp(va, vb, ease_io(seg(t, ta, tb)))
    return pts[-1][1]

def moving(t, pts, eps=0.05, th=0.08):
    return abs(track(t + eps, pts) - track(t - eps, pts)) > th

def scn(lines, fn, gaps=None, lead=0.6, tail=0.8, sfx=None, wipe="#FFB84D", tin=True, tout=True):
    """sinema.scene gibi; ama giris/cikis irisi ayri ayri kapatilabilir (sahneler arasi kesintisiz kamera icin)"""
    def draw(f, t, dur, cues):
        x = Ctx(f, t, dur, cues, lines)
        x.c.save(); fn(x); x.c.restore()
        k = 1.0
        if tin: k = min(k, seg(t, 0, 0.45))
        if tout: k = min(k, 1 - seg(t, dur - 0.42, dur - 0.02))
        iris(x.c, k, wipe)
    return kit.Scene(lines, draw, gaps, lead, tail, sfx or [], 0.0)

def cam(c, key, z=None):
    fx, fy, zz = CAM[key]
    camera(c, z or zz, fx, fy)

def label(x, i, s, key, y=104, size=70, hide=None):
    c = x.c; c.save(); c.identity_matrix()
    k = pop(x.t, x.at(i) + 0.05, 0.5)
    if hide is not None: k *= 1 - ease_io(seg(x.t, hide, hide + 0.5))
    plate_text(c, s, W / 2, y, size, RCOL[key], k)
    c.restore()

def notes(c, t, x0, y0, t0, n=3, color="#FFE066"):
    if t < t0: return
    for k_ in range(n):
        u_ = ((t - t0) * 0.7 + k_ / n) % 1
        text(c, "♪♫"[k_ % 2], x0 + k_ * 52 + 14 * math.sin(t * 2 + k_), y0 - 110 * u_, 40, color, "#7A4B22", 3, a=1 - u_)

def zzz(c, t, x0, y0, t0):
    if t < t0: return
    for k_ in range(3):
        u_ = ((t - t0) * 0.5 + k_ / 3) % 1
        text(c, "Z", x0 + 24 * u_ + 8 * k_, y0 - 70 * u_, 20 + 10 * k_ + 8 * u_, "#FFFFFF", "#7A6AB8", 3, a=1 - u_ * 0.7)

# ------------------------------------------------------------ 0) acilis: dis cephe
L0 = ["Merhaba! Ben Pamuk.", "Bu benim evim. Evimizin içinde dört güzel oda var!", "Haydi, odaları birlikte gezelim!"]
def f0(x):
    c, t = x.c, x.t
    a2 = x.at(2)
    g = ease_io(seg(t, a2 + 0.4, a2 + 2.4))
    hs = lerp(0.74, 1.0, g); gy = lerp(640, 690, g)
    cover = 1 - ease_io(seg(t, a2 + 0.3, a2 + 1.6))
    st = {"f": x.f, "cover": cover}
    sky_garden(c, t, gy)
    ev(c, t, st, hs, gy, None)
    flowers(c, t, ((60, gy + 40, "#FF6B8B"), (1210, gy + 36, "#FFD93B"), (190, gy + 52, "#FFFFFF")), 0.9)
    # Pamuk cimlerde: selam verir, sonra kapiya yurur
    wp = [(a2 + 0.5, 130.0), (a2 + 3.0, 600.0)]
    px = track(t, wp); mv = moving(t, wp) and t > a2 + 0.5
    py = min(716.0, gy + 56)
    sc_ = lerp(0.9, 0.62, ease_io(seg(t, a2 + 0.5, a2 + 3.0)))
    lift, sq = hop(t, 1.2, 40, 0.55, 2) if t < a2 else (0, 0)
    pamuk(c, px, py, sc_, t, "happy", "wave" if not mv else "down", x.m, lift, sq, walk=(t * 9 if mv else None))
    tw = [(a2 + 0.8, 1180.0), (a2 + 3.0, 790.0)]
    tx = track(t, tw)
    tospik(c, tx, min(714.0, gy + 52), 0.62, t, 0.0, flip=True, walk=(t * 9 if moving(t, tw) and t > a2 + 0.8 else None))
    k = pop(t, 0.35, 0.6) * (1 - ease_io(seg(t, a2 + 0.2, a2 + 0.7)))
    plate_text(c, "Evimizin Odaları", W / 2, 88, 76, RED, k)
s0 = scn(L0, f0, gaps=[0.5, 0.6, 0.5], lead=1.2, tail=2.4, sfx=[(0.35, "pop"), (1, "pop"), (2, "ding")], wipe="#FFB84D")

# ------------------------------------------------------------ 1) genel gorunum: dort oda, sayma
L1 = ["Bak, evimizin içi böyle!", "Aşağıda iki oda var.", "Yukarıda da iki oda var.", "Haydi, sayalım!", "Bir!", "İki!", "Üç!", "Dört!", "Evimizde dört oda var."]
NUMPOS = {"mutfak": (312, 522), "salon": (968, 522), "banyo": (968, 252), "yatak": (312, 252)}
def f1(x):
    c, t = x.c, x.t
    e7 = x.end(8)
    go = [(e7 + 0.2, 0.0), (e7 + 1.6, 1.0)]
    g = track(t, go)
    z = lerp(1.0, 2.0, g); fx = lerp(640, 320, g); fy = lerp(360, 540, g)
    c.save(); camera(c, z, fx, fy)
    sky_garden(c, t)
    a = lambda t0, t1: ease_io(seg(t, t0, t0 + 0.3)) * (1 - ease_io(seg(t, t1 - 0.2, t1 + 0.2)))
    lo_dim = a(x.at(2) - 0.15, x.end(2) + 0.3) * 0.9       # "Yukarida" -> alt katlar sonuk
    up_dim = a(x.at(1) - 0.15, x.end(1) + 0.3) * 0.9       # "Asagida" -> ust katlar sonuk
    dim = {"yatak": up_dim, "banyo": up_dim, "mutfak": lo_dim, "salon": lo_dim}
    st = {"f": x.f, "dim": dim}
    def fg(cc):
        tospik(cc, TOSX, FEET["low"], 0.5, t, 0.0, flip=True)
        px = track(t, [(e7 + 0.2, 640.0), (e7 + 1.6, 410.0)])
        mv = moving(t, [(e7 + 0.2, 640.0), (e7 + 1.6, 410.0)]) and t > e7 + 0.2
        lift, sq = hop(t, 0.6, 30, 0.5, 1)
        arms = "wave" if t < x.at(1) else ("point_r" if x.at(1) < t < x.end(3) else "down")
        pamuk(cc, px, FEET["low"], 0.46, t, "happy", arms if not mv else "down", x.m, lift, sq, walk=(t * 9 if mv else None))
        for i, key in enumerate(ORDER):
            nx, ny = NUMPOS[key]
            sayi_balon(cc, i + 1, nx, ny, 40, RCOL[key], pop(t, x.at(4 + i), 0.4))
    ev(c, t, st, 1.0, 690, fg)
    c.restore()
    if t > x.at(8):
        for q in range(6): twinkle(c, t, 200 + q * 175 + 20 * math.sin(t * 2 + q), 120 + 40 * math.sin(t * 1.7 + q), 20, "#FFF3A0", q)
    c.save(); c.identity_matrix()
    plate_text(c, "4 Oda", W / 2, 96, 66, RED, pop(t, x.at(8), 0.5) * (1 - g))
    c.restore()
s1 = scn(L1, f1, gaps=[0.4, 0.5, 0.6, 0.4, 0.5, 0.5, 0.5, 0.6, 0.6], lead=0.7, tail=1.8,
         sfx=[(4, "pop"), (5, "pop"), (6, "pop"), (7, "pop"), (8, "chime")], wipe="#FFB84D", tin=True, tout=False)

# ------------------------------------------------------------ 2) mutfak
L2 = ["İlk odamız mutfak!", "Mutfakta yemek pişiririz.", "Buzdolabında süt, elma ve havuç saklarız.", "Ocakta tencere kaynar. Dikkat, sıcak!",
      "Sofrada ailemizle birlikte yemek yeriz. Afiyet olsun!"]
def f2(x):
    c, t = x.c, x.t
    e4 = x.end(4)
    PX = [(0.0, 410.0), (x.at(1) - 0.1, 410.0), (x.at(1) + 0.6, 396.0), (x.at(2) - 0.1, 396.0), (x.at(2) + 0.9, 252.0),
          (x.at(3) - 0.2, 252.0), (x.at(3) + 0.8, 398.0), (x.at(4) - 0.1, 398.0), (x.at(4) + 0.7, 410.0),
          (e4 + 0.3, 410.0), (e4 + 2.4, 830.0)]
    px = track(t, PX); mv = moving(t, PX) and t > 0.3
    g = track(t, [(e4 + 0.3, 0.0), (e4 + 2.4, 1.0)])
    c.save(); camera(c, 2.0, lerp(320, 960, g), 540)
    sky_garden(c, t)
    fr = ease_io(seg(t, x.at(2) + 0.9, x.at(2) + 1.5)) * (1 - ease_io(seg(t, x.at(3) - 0.1, x.at(3) + 0.4)))
    buhar = ease_io(seg(t, x.at(1) + 0.3, x.at(1) + 1.3))
    st = {"f": x.f, "fridge": fr, "buhar": buhar}
    def fg(cc):
        tospik(cc, TOSX, FEET["low"], 0.5, t, 0.0, flip=True)
        # kapak: tencerenin yaninda uyari
        wn = ease_out(seg(t, x.at(3) + 1.5, x.at(3) + 2.0)) * (1 - seg(t, x.end(3), x.end(3) + 0.5))
        if wn > 0.03:
            cc.save(); cc.translate(300, 476); cc.scale(wn, wn); ell(cc, 0, 0, 20, 20, "#FF4D6D", 1, "#FFFFFF", 4); text(cc, "!", 0, 11, 30, "#FFFFFF"); cc.restore()
        for i, (ix, iy) in enumerate(((136, 492), (170, 500), (160, 562))):
            tt = x.at(2) + 1.5 + i * 0.9
            if fr > 0.5 and t > tt: twinkle(cc, t, ix, iy, 14, "#FFF3A0", i)
        late = t > e4 + 0.3
        arms = "wave" if (t < x.at(1) - 0.2 or (late and not mv)) else ("point_l" if (x.at(1) < t < x.at(4) - 0.1 and not mv) else ("hold" if t > x.at(4) and not mv else "down"))
        mood = "surprise" if (x.at(3) + 1.5 < t < x.end(3)) else ("laugh" if (x.at(4) + 0.8 < t < e4 + 0.3 and not mv) else "happy")
        lift, sq = hop(t, x.at(4) + 1.5, 30, 0.5, 2)
        pamuk(cc, px, FEET["low"], PS, t, mood, arms if not mv else "down", x.m, lift, sq, walk=(t * 9 if mv else None))
        if t > x.at(4) + 0.5 and t < e4 + 0.3:
            for q in range(4): kit.heart(cc, 440 + q * 28, 520 - 70 * (((t - x.at(4)) * 0.6 + q / 4) % 1), 0.2, ("#FF6B8B", "#FF9F1C")[q % 2])
    ev(c, t, st, 1.0, 690, fg)
    c.restore()
    label(x, 0, "Mutfak", "mutfak", hide=x.end(4) + 0.2)
s2 = scn(L2, f2, gaps=[0.6, 0.6, 0.6, 0.6, 0.5], lead=0.5, tail=2.6, sfx=[(0, "pop"), (2, "ding"), (3, "pop"), (4, "chime")], tin=False, tout=False)

# ------------------------------------------------------------ 3) salon
L3 = ["İkinci odamız salon!", "Salonda oturur ve dinleniriz.", "Koltukta oturup kitap okuruz.", "Kitaplıkta kaç kitap var? Sayalım!",
      "Bir!", "İki!", "Üç!", "Dört!", "Beş!", "Beş kitap var!", "Halının üstünde Tospik ile oyun oynarız."]
def acik_kitap(c):
    c.save(); c.translate(0, -102)
    for sx in (-1, 1):
        c.save(); c.scale(sx, 1); c.rotate(-0.12)
        rrect(c, 0, -26, 34, 52, 5, "#FFFFFF", 1, "#7A55C8", 3); rrect(c, 6, -16, 22, 4, 2, "#C9B8FF"); rrect(c, 6, -6, 18, 4, 2, "#C9B8FF"); rrect(c, 6, 4, 22, 4, 2, "#C9B8FF")
        c.restore()
    c.restore()
def f3(x):
    c, t = x.c, x.t
    e10 = x.end(10)
    PX = [(0.0, 830.0), (x.at(3) - 0.1, 830.0), (x.at(3) + 0.9, 1010.0), (x.at(9) + 0.2, 1010.0), (x.at(10) + 0.2, 836.0),
          (e10 + 0.2, 836.0), (e10 + 2.4, 560.0)]
    px = track(t, PX); mv = moving(t, PX) and t > 0.3
    g = track(t, [(e10 + 0.2, 0.0), (e10 + 2.4, 1.0)])
    c.save(); camera(c, lerp(2.0, 1.7, g), lerp(960, 640, g), 540)
    sky_garden(c, t)
    lifts = []
    for i in range(5):
        a_, b_ = x.at(4 + i), x.end(4 + i)
        l = ease_out(seg(t, a_, a_ + 0.25)) * (1 - ease_io(seg(t, b_ + 0.25, b_ + 0.6)))
        if t > x.at(9): l = max(l, ease_out(seg(t, x.at(9), x.at(9) + 0.3)) * (1 - ease_io(seg(t, x.end(9) + 0.4, x.end(9) + 0.8))))
        lifts.append(l)
    st = {"f": x.f, "kitap": lifts}
    def fg(cc):
        # Tospik halida
        tospik(cc, TOSX, FEET["low"], 0.5, t, 0.0, flip=True)
        reading = x.at(2) < t < x.at(3) - 0.1
        late = t > e10 + 0.3
        arms = "wave" if (t < x.at(1) or (late and not mv)) else ("hold" if reading and not mv else ("point_r" if x.at(3) + 0.9 < t < x.at(9) + 0.3 and not mv else ("up" if t > x.at(10) + 0.3 and not mv else "down")))
        mood = "calm" if (x.at(1) + 0.3 < t < x.at(2)) else ("laugh" if (x.at(9) < t < e10 + 0.3) else "happy")
        lift, sq = hop(t, x.at(10) + 0.3, 36, 0.55, 3) if t > x.at(10) else (0, 0)
        pamuk(cc, px, FEET["low"], PS, t, mood, arms if not mv else "down", x.m, lift, sq, walk=(t * 9 if mv else None),
              hold=(acik_kitap if reading and not mv else None))
        # sayi balonlari
        for i in range(5):
            if x.at(4 + i) - 0.05 < t < x.end(4 + i) + 0.4 and t < x.at(9):
                sayi_balon(cc, i + 1, 1086 + i * 19.5, 392, 24, ("#FF6B6B", "#F0A500", "#2E9BFF", "#2EC27E", "#9B5DE5")[i], pop(t, x.at(4 + i), 0.3))
        if t > x.at(9):
            sayi_balon(cc, 5, 1120, 454, 34, "#E0457B", pop(t, x.at(9) + 0.05, 0.5))
        # top
        if t > x.at(10) + 0.4 and t < e10 + 0.4:
            u = ((t - x.at(10) - 0.4) * 0.9) % 2.0
            k_ = u if u < 1 else 2 - u
            bx = lerp(868, 930, ease_io(k_)); by = 600 - 110 * 4 * (u % 1) * (1 - (u % 1))
            ball(cc, bx, by - 10, 15, 15, "#FF8FB1"); ell(cc, bx, by - 10, 15, 4, "#FFFFFF", 0.7)
        if x.at(1) + 0.4 < t < x.at(2):
            for q in range(3): kit.heart(cc, 800 + q * 40, 540 - 60 * (((t - x.at(1)) * 0.5 + q / 3) % 1), 0.2, "#FF6B8B")
    ev(c, t, st, 1.0, 690, fg)
    c.restore()
    label(x, 0, "Salon", "salon", hide=x.end(10) + 0.2)
    if t > x.at(10) and t < e10: notes(c, t, 560, 460, x.at(10) + 0.5)
s3 = scn(L3, f3, gaps=[0.6, 0.6, 0.6, 0.8, 0.5, 0.5, 0.5, 0.5, 0.5, 0.7, 0.5], lead=0.5, tail=2.6,
         sfx=[(0, "pop"), (4, "pop"), (5, "pop"), (6, "pop"), (7, "pop"), (8, "pop"), (9, "chime"), (10, "boing")], tin=False, tout=False)

# ------------------------------------------------------------ 4) merdiven
L4 = ["Şimdi yukarı çıkacağız.", "Merdiven basamaklarını sayalım!", "Bir!", "İki!", "Üç!", "Dört!", "Beş!", "Altı!", "Yedi!", "Yedi basamak çıktık.", "Aferin!"]
def f4(x):
    c, t = x.c, x.t
    e9 = x.end(10)
    U = [(0.0, 0.0), (x.at(2) - 0.2, 0.0)]
    for i in range(7):
        U += [(x.at(2 + i) - 0.05, i / 7.0), (x.at(2 + i) + 0.5, (i + 1) / 7.0)]
    u = track(t, U)
    sx_, sy_ = stair_pos(u)
    onstairs = 0.0 < u < 1.0 and moving(t, U, 0.03, 0.002)
    # alt kat girisinden (560,660) merdivenin altina, tepeden sag odaya
    pre = [(0.0, 560.0), (x.at(2), 560.0)]
    walk_a = 560.0
    out = [(e9 + 0.1, 0.0), (e9 + 1.9, 1.0)]
    g = track(t, out)
    if u <= 0.0:
        px, py = walk_a, FEET["low"]
    elif u < 1.0 or t < e9 + 0.1:
        px, py = sx_, sy_
    else:
        px, py = sx_, sy_
    px2 = lerp(px, 850.0, g); py2 = lerp(py, FEET["up"], g) if g > 0 else py
    mv = onstairs or (g > 0.001 and g < 0.999) or moving(t, pre) and u <= 0
    fy = lerp(track(t, [(x.at(2) - 0.3, 540.0), (x.end(8) + 0.2, 300.0)]), 270.0, g)
    z = lerp(1.7, 2.0, g); fxx = lerp(640.0, 960.0, g)
    c.save(); camera(c, z, fxx, fy)
    sky_garden(c, t)
    st = {"f": x.f}
    def fg(cc):
        tospik(cc, TOSX, FEET["low"], 0.5, t, 0.0, flip=True)
        mood = "laugh" if x.at(9) < t < e9 + 0.2 else "happy"
        arms = "wave" if (t < x.at(1) or g > 0.995) else ("up" if t > x.at(9) and g < 0.01 else "down")
        pamuk(cc, px2, py2, PS, t, mood, arms if not mv else "down", x.m, walk=(t * 9 if mv else None))
        for i in range(7):
            if x.at(2 + i) - 0.05 < t < x.end(2 + i) + 0.4:
                bx, by = stair_pos((i + 1) / 7.0)
                sayi_balon(cc, i + 1, bx + 70, by - 150, 26, ("#FF6B6B", "#F0A500", "#2E9BFF", "#2EC27E", "#9B5DE5", "#E0457B", "#2BB5C9")[i], pop(t, x.at(2 + i) + 0.1, 0.3))
    ev(c, t, st, 1.0, 690, fg)
    c.restore()
    c.save(); c.identity_matrix()
    plate_text(c, "Merdiven", W / 2, 100, 66, "#B8774A", pop(t, x.at(0) + 0.05, 0.5) * (1 - ease_io(seg(t, e9 + 0.3, e9 + 0.8))))
    c.restore()
    if t > x.at(9):
        for q in range(5): twinkle(c, t, 380 + q * 130 + 12 * math.sin(t * 2 + q), 200 + 40 * math.sin(t * 1.5 + q), 18, "#FFF3A0", q)
s4 = scn(L4, f4, gaps=[0.6, 0.6, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.6, 0.5, 0.5], lead=0.5, tail=2.2,
         sfx=[(2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "pop"), (7, "pop"), (8, "pop"), (9, "chime")], tin=False, tout=False)

# ------------------------------------------------------------ 5) banyo
L5 = ["Üçüncü odamız banyo!", "Banyoda yıkanırız. Küvet köpük köpük!", "Lavaboda ellerimizi yıkarız.", "Dişlerimizi de burada fırçalarız.",
      "Fırça, fırça, fırça! Dişlerimiz pırıl pırıl!"]
def f5(x):
    c, t = x.c, x.t
    e4 = x.end(4)
    PX = [(0.0, 850.0), (x.at(1) - 0.1, 850.0), (x.at(1) + 0.8, 915.0), (x.at(2) - 0.1, 915.0), (x.at(2) + 0.9, 858.0),
          (e4 + 0.4, 858.0), (e4 + 2.5, 410.0)]
    px = track(t, PX); mv = moving(t, PX) and t > 0.3
    g = track(t, [(e4 + 0.4, 0.0), (e4 + 2.5, 1.0)])
    c.save(); camera(c, 2.0, lerp(960, 320, g), 270)
    sky_garden(c, t)
    st = {"f": x.f, "sabun": t > x.at(1) + 0.2 and t < x.at(2) + 0.3, "kuvet_su": x.at(1) + 0.3 < t < x.at(2) - 0.2,
          "lavabo_su": x.at(2) + 1.0 < t < x.at(3) - 0.1}
    def fg(cc):
        brushing = t > x.at(3) + 0.4 and t < e4 + 0.3 and not mv
        def brush(c2):
            sh = 9 * math.sin(t * 14) if t > x.at(4) else 0.0
            c2.save(); c2.translate(56 + sh, -146); c2.rotate(-1.45); fircasi(c2, 0, 0, 0.95); c2.restore()
            if t > x.at(4):
                for q in range(4):
                    k_ = clamp((t - x.at(4)) * 1.4 - q * 0.2)
                    ell(c2, 8 + q * 7 + 3 * math.sin(t * 8 + q), -146 + 5 * math.sin(t * 9 + q), 5 * k_, 5 * k_, "#FFFFFF", 0.95)
        arms = "wave" if (t < x.at(1) or (t > e4 + 0.4 and not mv)) else ("point_r" if brushing else ("hold" if x.at(2) + 0.9 < t < x.at(3) and not mv else "point_r"))
        mood = "laugh" if (x.at(4) + 2.0 < t < e4 + 0.4 and not mv) else "happy"
        pamuk(cc, px, FEET["up"], PS, t, mood, arms if not mv else "down", x.m, walk=(t * 9 if mv else None), hold=(brush if brushing else None))
        if t > x.at(4) + 1.6 and t < e4 + 0.6:
            for q in range(4): twinkle(cc, t, px - 30 + q * 20, 322 + 10 * math.sin(t * 5 + q), 12, "#FFFFFF", q)
        if x.at(1) < t < x.at(2):
            notes(cc, t, 1000, 290, x.at(1) + 0.4, 2, "#BFE9FF")
    ev(c, t, st, 1.0, 690, fg)
    c.restore()
    label(x, 0, "Banyo", "banyo", hide=x.end(4) + 0.4)
s5 = scn(L5, f5, gaps=[0.6, 0.7, 0.7, 0.6, 0.5], lead=0.5, tail=2.7, sfx=[(0, "pop"), (1, "splash"), (2, "splash"), (4, "ding")], tin=False, tout=False)

# ------------------------------------------------------------ 6) yatak odasi
L6 = ["Son odamız yatak odası!", "Yatak odasında uyuruz.", "Yatağın üstünde kaç yastık var? Sayalım!", "Bir!", "İki!", "Üç!", "Üç yastık var!",
      "Şimdi lambayı kapatırız. İyi geceler!"]
def f6(x):
    c, t = x.c, x.t
    off = x.at(7) + 1.5
    gece = ease_io(seg(t, off, off + 1.5))
    lifts = []
    for i in range(3):
        a_, b_ = x.at(3 + i), x.end(3 + i)
        l = ease_out(seg(t, a_, a_ + 0.25)) * (1 - ease_io(seg(t, b_ + 0.25, b_ + 0.6)))
        l = max(l, ease_out(seg(t, x.at(6), x.at(6) + 0.3)) * (1 - ease_io(seg(t, x.end(6) + 0.4, x.end(6) + 0.8))))
        lifts.append(l)
    st = {"f": x.f, "yastik": lifts, "gece": gece, "lamba_kapali": t > off}
    PX = [(0.0, 410.0), (x.at(2) - 0.1, 410.0), (x.at(2) + 0.7, 396.0)]
    px = track(t, PX); mv = moving(t, PX) and t > 0.3
    c.save(); camera(c, 2.0, 320, 270)
    sky_garden(c, t)
    def fg(cc):
        arms = "wave" if t < x.at(1) - 0.1 else ("point_l" if x.at(2) < t < x.end(6) + 0.5 else ("cheek" if t > off else "down"))
        mood = "sleepy" if t > off + 0.6 else ("calm" if x.at(1) + 0.3 < t < x.at(2) else "happy")
        pamuk(cc, px, FEET["up"], PS, t, mood, arms if not mv else "down", x.m, walk=(t * 9 if mv else None))
        for i in range(3):
            if x.at(3 + i) - 0.05 < t < x.end(3 + i) + 0.4:
                sayi_balon(cc, i + 1, 156 + 42 * i, 268, 24, ("#FF6B8B", "#F0A500", "#2E9BFF")[i], pop(t, x.at(3 + i) + 0.05, 0.3))
        if x.at(6) < t < x.end(6) + 1.2:
            sayi_balon(cc, 3, 198, 252, 36, "#E0457B", pop(t, x.at(6) + 0.05, 0.5))
        zzz(cc, t, 190, 300, x.at(1) + 0.8 if t < x.at(2) else (off + 0.8))
    ev(c, t, st, 1.0, 690, fg)
    c.restore()
    label(x, 0, "Yatak Odası", "yatak", size=64)
s6 = scn(L6, f6, gaps=[0.6, 0.6, 0.8, 0.5, 0.5, 0.5, 0.7, 0.5], lead=0.5, tail=2.0, sfx=[(0, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "chime")], tin=False, tout=True, wipe="#9B5DE5")

# ------------------------------------------------------------ quiz arka plani ve kartlari
def bg_quiz(c, t, a, b):
    lin(c, 0, 0, 0, H, [(0, a), (1, b)]); c.rectangle(0, 0, W, H); c.fill()
    rng = random.Random(8)
    for i in range(26):
        xx = (rng.random() * W + t * (6 + rng.random() * 10)) % (W + 80) - 40; yy = rng.random() * H
        ell(c, xx, yy + 8 * math.sin(t * 1.3 + i), 6 + rng.random() * 9, 6 + rng.random() * 9, "#FFFFFF", 0.35)

def quiz_scene(lines, title, order, good, tcol, bg1, bg2):
    CX = [160 + 320 * i for i in range(4)]; CY = 385; R = 130
    def fn(x):
        c, t = x.c, x.t
        bg_quiz(c, t, bg1, bg2)
        ans = t >= x.at(1)
        for i, key in enumerate(order):
            k = pop(t, x.at(0) - 0.1 + i * 0.14, 0.5)
            hl = ans and i == good
            yy = CY - (16 * abs(math.sin(t * 6)) if hl else 0); rr = R * (1.1 if hl else 1.0)
            if card(c, CX[i], yy, rr, k, "#E7E4EF" if ans and not hl else "#FFF7E8", "#2EC27E" if hl else RCOL[key]):
                c.save(); c.translate(CX[i], yy + 6); c.scale(k, k)
                if ans and not hl: c.push_group()
                oda_ikon(c, key, rr * 0.86, t, hl)
                if ans and not hl:
                    c.pop_group_to_source(); c.paint_with_alpha(0.45)
                c.restore()
                text(c, ODA_AD[key], CX[i], CY + rr + 54, 40 if len(ODA_AD[key]) < 9 else 36, RCOL[key] if not (ans and not hl) else "#9A93AE", "#FFFFFF", 6, a=k)
            if hl:
                for j in range(5):
                    a_ = t * 1.5 + j * 1.256
                    twinkle(c, t, CX[i] + math.cos(a_) * (rr + 40), yy + math.sin(a_) * (rr + 36), 20, ph=j)
        sz = fit(c, title, 62, 1130)
        plate_text(c, title, W / 2, 112, sz, tcol, pop(t, x.at(0) - 0.2))
        if ans: confetti(c, t - x.at(1), CX[good], CY - 60, seed=60 + good)
        lift, sq = hop(t, x.at(1) + 0.3, 30, 0.5, 2) if ans else (0, 0)
        pamuk(c, 640, 722, 0.58, t, "laugh" if ans else "think", "up" if ans else "cheek", x.m, lift, sq)
    return scn(lines, fn, gaps=[1.6, 0.6], lead=0.5, tail=1.6, sfx=[(0, "pop"), (1, "ding")], wipe="#FFB84D")

ODA_AD = {"mutfak": "Mutfak", "salon": "Salon", "banyo": "Banyo", "yatak": "Yatak Odası"}
L7 = ["Soru zamanı! Uyumak için hangi odaya gideriz?", "Doğru cevap yatak odası! Aferin!"]
s7 = quiz_scene(L7, "Uyumak için hangi oda?", ["mutfak", "salon", "banyo", "yatak"], 3, "#7A55C8", "#E8DCFF", "#FFE8F0")
L8 = ["Dişlerimizi hangi odada fırçalarız?", "Doğru cevap banyo! Çok güzel!"]
s8 = quiz_scene(L8, "Dişlerimizi nerede fırçalarız?", ["banyo", "mutfak", "yatak", "salon"], 0, "#1FA7BB", "#D6F6F2", "#FFF4D6")

# ------------------------------------------------------------ 9) esyalari odalarina goturelim
L9 = ["Şimdi eşyaları odalarına götürelim!", "Diş fırçası banyoya gider.", "Yastık yatak odasına gider.", "Tencere mutfağa gider.", "Kitap salona gider.", "Hepsi yerine gitti. Bravo!"]
ITEMS9 = [("banyo", fircasi, (830, 278), "Diş fırçası"), ("yatak", yastik_esya, (198, 300), "Yastık"), ("mutfak", tencere_esya, (262, 520), "Tencere"), ("salon", kitap_esya, (1110, 500), "Kitap")]
def f9(x):
    c, t = x.c, x.t
    c.save(); camera(c, 1.0 + 0.03 * ease_io(seg(t, 0, x.dur)), 640, 360)
    sky_garden(c, t)
    dim = {k: 0.0 for k in ORDER}; done = []
    for i, (key, fn_, tgt, nm) in enumerate(ITEMS9):
        t0 = x.at(1 + i) + 0.7; t1 = t0 + 1.0
        act = ease_io(seg(t, x.at(1 + i) - 0.1, x.at(1 + i) + 0.4)) * (1 - ease_io(seg(t, t1 + 0.2, t1 + 0.7)))
        for kk in ORDER:
            if kk != key: dim[kk] = max(dim[kk], 0.85 * act)
    st = {"f": x.f, "dim": dim}
    def fg(cc):
        tospik(cc, TOSX, FEET["low"], 0.5, t, 0.0, flip=True)
        cur = -1
        for i in range(4):
            if t >= x.at(1 + i) - 0.1: cur = i
        pamuk(cc, 620, FEET["low"], 0.46, t, "laugh" if t > x.at(5) else "happy", "up" if t > x.at(5) else ("point_r" if cur in (0, 3) else ("point_l" if cur in (1, 2) else "wave")), x.m,
              *(hop(t, x.at(5) + 0.2, 30, 0.5, 2) if t > x.at(5) else (0, 0)))
        for i, (key, fn_, tgt, nm) in enumerate(ITEMS9):
            ta = x.at(1 + i) - 0.1; t0 = x.at(1 + i) + 0.7; t1 = t0 + 1.0
            if t < ta: continue
            k = pop(t, ta, 0.45)
            if t < t0:
                px, py, sc_ = 640, 470 + 6 * math.sin(t * 4), 1.15 * k
            elif t < t1:
                u = (t - t0) / (t1 - t0)
                px, py = fly(u, (640, 470), tgt, 170); sc_ = lerp(1.15, 0.7, ease_io(u))
            else:
                px, py, sc_ = tgt[0], tgt[1], 0.7 * (1 - 0.5 * ease_io(seg(t, t1, t1 + 0.5)))
            if t < t1 + 0.6: fn_(cc, px, py, sc_, 0.3 * math.sin(t * 5) if t < t0 else u * 5 if t < t1 else 0.0)
            if t >= t1:
                nx, ny = NUMPOS[key]
                tik(cc, nx, ny, 34, pop(t, t1, 0.4))
                for q in range(4): twinkle(cc, t, nx + math.cos(t * 1.4 + q * 1.57) * 62, ny + math.sin(t * 1.4 + q * 1.57) * 52, 14, "#FFF3A0", q)
    ev(c, t, st, 1.0, 690, fg)
    c.restore()
    cur = -1
    for i in range(4):
        if x.at(1 + i) - 0.1 <= t < x.at(2 + i) - 0.1: cur = i
    if cur >= 0:
        c.save(); c.identity_matrix()
        plate_text(c, ITEMS9[cur][3], 640, 100, 62, RCOL[ITEMS9[cur][0]], pop(t, x.at(1 + cur) - 0.1, 0.4)); c.restore()
    if t > x.at(5): confetti(c, t - x.at(5), 640, 300, seed=77)
s9 = scn(L9, f9, gaps=[0.6, 0.7, 0.7, 0.7, 0.7, 0.5], lead=0.5, tail=1.4, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "chime")], wipe="#2EC27E")

# ------------------------------------------------------------ 10) ev sarkisi
L10 = ["Haydi, ev şarkısını söyleyelim!", "Mutfakta yemek yeriz, tıkır tıkır!", "Salonda kitap okuruz, hışır hışır!",
       "Banyoda köpük yaparız, şıpır şıpır!", "Yatakta uyuruz, horul horul!", "Evimiz çok güzel, odalar neşeli!"]
SONGROOM = ["", "mutfak", "salon", "banyo", "yatak", ""]
def f10(x):
    c, t = x.c, x.t
    cur = 0
    for j in range(1, 6):
        if t >= x.at(j): cur = j
    c.save(); camera(c, 1.0 + 0.05 * math.sin(t * 0.6) ** 2, 640, 360)
    sky_garden(c, t)
    key = SONGROOM[cur] if cur else ""
    dim = {k: (0.0 if (cur == 5 or cur == 0 or k == key) else 0.85) for k in ORDER}
    beat = abs(math.sin(t * 6.0))
    st = {"f": x.f, "dim": dim,
          "buhar": 1.0 if key == "mutfak" else 0.0,
          "kitap": [abs(math.sin(t * 6 + q * 0.9)) * (1 if key == "salon" or cur == 5 else 0) for q in range(5)],
          "sabun": key == "banyo", "kuvet_su": key == "banyo", "lavabo_su": key == "banyo",
          "yastik": [abs(math.sin(t * 6 + q * 1.2)) * (1 if key == "yatak" else 0) for q in range(3)],
          "gece": 0.55 * ease_io(seg(t, x.at(4), x.at(4) + 0.5)) * (1 - ease_io(seg(t, x.end(4) + 0.3, x.end(4) + 0.8))) if cur == 4 else 0.0}
    def fg(cc):
        tospik(cc, TOSX, FEET["low"], 0.5, t, 0.0, flip=True)
        lift, sq = hop(t, x.at(cur) + 0.2, 34, 0.4, 5) if cur else (0, 0)
        arms = {0: "wave", 1: "point_l", 2: "point_r", 3: "point_r", 4: "point_l", 5: "up"}[cur]
        pamuk(cc, 640, FEET["low"], 0.48, t, "laugh" if cur else "happy", arms, x.m, lift, sq, tilt=0.06 * math.sin(t * 5))
        if cur and cur < 5:
            nx, ny = NUMPOS[key]
            for q in range(3):
                u_ = (t * 0.7 + q / 3) % 1
                text(cc, "♪♫"[q % 2], nx - 60 + q * 60, ny - 30 - 90 * u_, 44, "#FFE066", "#7A4B22", 3, a=1 - u_)
    ev(c, t, st, 1.0, 690, fg)
    c.restore()
    c.save(); c.identity_matrix()
    plate_text(c, "Ev Şarkısı", W / 2, 100, 64, "#7A55C8", pop(t, 0.3, 0.5))
    c.restore()
    if cur == 5 and t > x.at(5) + 0.6: confetti(c, t - x.at(5) - 0.6, 640, 300, seed=12)
s10 = scn(L10, f10, gaps=[0.8, 0.5, 0.5, 0.5, 0.5, 0.7], lead=0.5, tail=1.6, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing"), (5, "chime")], wipe="#C084FC")

# ------------------------------------------------------------ 11) kapanis: aksam, isiklar yanik ev
L11 = ["Bugün evimizin odalarını öğrendik.", "Aferin sana!", "Mutfak, salon, banyo ve yatak odası.", "Hoşça kalın!"]
def f11(x):
    c, t = x.c, x.t
    c.save(); camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 640, 500)
    sky_garden(c, t, 640, aksam=True)
    ev(c, t, {"f": x.f, "cover": 1.0, "isik": 1.0}, 0.74, 640, None)
    flowers(c, t, ((60, 676, "#FF6B8B"), (1210, 672, "#FFD93B"), (190, 692, "#FFFFFF"), (1100, 696, "#C084FC")), 0.9)
    lift, sq = hop(t, x.at(1), 40, 0.55, 3)
    pamuk(c, 470, 712, 0.78, t, "happy", "wave", x.m, lift, sq)
    tospik(c, 830, 712, 0.62, t, 0.0, flip=True)
    for i in range(7):
        kit.heart(c, 250 + i * 130, 150 + 24 * math.sin(t * 2 + i), 0.42 * pop(t, 0.5 + i * 0.12), ("#FF6B8B", "#FF9F1C", "#FFD93B", "#2E9BFF")[i % 4])
    c.restore()
    plate_text(c, "Görüşürüz!", W / 2, 110, 76, RED, pop(t, 0.4))
s11 = scn(L11, f11, gaps=[0.5, 0.8, 0.5, 0.5], lead=0.6, tail=2.4, sfx=[(0.4, "ding")], wipe="#FFB84D")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
EPISODES = [("20261229_u2_odalar", SCENES, 1280, 720, 20261231)]

# ------------------------------------------------------------ kapak
def cover(f):
    c = f.c; x = _X(f)
    gy = 716.0
    sky_garden(c, 1.0, gy)
    st = {"f": f, "kitap": [1, 0, 0.6, 0, 0.3], "yastik": [0.6, 0, 0], "buhar": 1.0, "fridge": 0.0, "sabun": True, "kuvet_su": True}
    ev(c, 1.0, st, 0.74, gy, None)
    flowers(c, 1.0, ((40, 706, "#FF6B8B"), (1240, 704, "#FFD93B")), 0.9)
    pamuk(c, 120, 712, 0.95, 1.0, "laugh", "wave", 0.6)
    tospik(c, 1136, 704, 0.7, 1.0, 0.0, flip=True)
COVERS = {"20261229_u2_odalar": cover}
