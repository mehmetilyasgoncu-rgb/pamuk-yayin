"""27 Aralik - uzun video 4: Sayilar 11-20 (onluk cerceve, ikiser sayma, quiz, sarki)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
from obj_sayilar import *
import kit

def bgp(c): layer(c, "s_pano", bg_pano)

def pam(x, c, t, mood="happy", arms="down", lift=0.0, sq=0.0, px=100, py=708, ps=0.52):
    pamuk(c, px, py, ps, t, mood, arms, x.m, lift, sq)

# ------------------------------------------------------------ 0) acilis
L0 = ["Merhaba! Ben Pamuk.", "Bugün on birden yirmiye kadar sayıları öğreneceğiz.", "Hazır mısın? Haydi başlayalım!"]
def f0(x):
    c, t = x.c, x.t
    camera(c, 1.08 - 0.08 * ease_io(seg(t, 0, 3.0)), 640, 420)
    bgp(c)
    for i in range(10):
        k = pop(t, 0.4 + 0.12 * i, 0.5)
        n = 11 + i
        cx = 345 + (i % 5) * 185; cy = 330 + (i // 5) * 150
        num_tile(c, cx, cy, 160, 128, n, RB[i % 6], k, word=False)
    plate_text(c, "Sayılar 11-20", 640, 112, 88, "#E0457B", pop(t, 0.3, 0.6))
    lift, sq = hop(t, 1.4, 70, 0.6, 2)
    pamuk(c, 140, 708, 0.85, t, "happy", "wave", x.m, lift, sq)
    tospik(c, 1010, 706, 0.72, t, 0.0, flip=True)
    fishbowl(x.f, 1170, 646, 48, t)
s0 = scene(L0, f0, gaps=[0.5, 0.7, 0.5], lead=1.2, tail=1.0, sfx=[(0.5 + 0.12 * i, "pop") for i in range(10)] + [(2.0, "ding")], wipe="#2E9BFF")

# ------------------------------------------------------------ 1) ona kadar
L1 = ["Önce ona kadar hatırlayalım.", "Bir, iki, üç, dört, beş, altı, yedi, sekiz, dokuz, on!", "Çerçevemiz doldu. Tam on yıldız var!"]
def f1(x):
    c, t = x.c, x.t
    bgp(c)
    d = x.cues.lens[1]
    times = [x.at(1) + d * (0.02 + 0.092 * i) for i in range(10)]
    tenframe(c, t, 640, 330, 96, times, it_star)
    n = sum(1 for tt in times if t >= tt)
    plate_text(c, "Ona kadar", 640, 110, 76, "#2E7FD0", pop(t, 0.3, 0.5))
    if n and t <= x.at(2) + 0.2: plate_text(c, str(n), 1130, 250, 120, "#E0457B", pop(t, times[n - 1], 0.35))
    if t > x.at(2) + 0.2:
        plate_text(c, "10", 640, 600, 120, "#7A55C8", pop(t, x.at(2) + 0.2, 0.5)); confetti(c, t - x.at(2) - 0.2, 640, 400, seed=21)
    lift, sq = hop(t, x.at(2) + 0.1, 40, 0.5, 2)
    pam(x, c, t, "laugh" if t > x.at(2) else "happy", "up" if t > x.at(2) else "point_r", lift, sq)
s1 = scene(L1, f1, gaps=[0.6, 0.8, 0.5], tail=1.5, sfx=[(1, "pop"), (2, "chime")], wipe="#FFB04A")

# ------------------------------------------------------------ 2-6) onluk cerceve + yeni sayilar
def pair_scene(a, item, color, wipe, L):
    n1 = a - 10; n2 = n1 + 1
    last = (a == 19)
    def fn(x):
        c, t = x.c, x.t
        bgp(c)
        d1 = x.cues.lens[1]
        tl = [x.at(0) + 0.5 + 0.06 * i for i in range(10)]
        tr = [None] * 10
        for i in range(n1): tr[i] = x.at(1) + d1 * (0.08 + 0.55 * i / max(1, n1))
        tr[n1] = x.at(2) + 0.35
        tenframe(c, t, 330, 330, 76, tl, item)
        tenframe(c, t, 950, 330, 76, tr, item)
        text(c, "+", 640, 360, 100, "#FFFFFF", "#00000040", 4)
        c.save(); c.identity_matrix()
        cur = 0 if t < x.at(1) else (1 if t < x.at(2) else 2)
        if cur >= 1:
            n = a if cur == 1 else a + 1
            st = x.at(1) if cur == 1 else x.at(2)
            plate_text(c, NW[n], 640, 112, 80, color, pop(t, st, 0.5))
            if (cur == 1 and t > x.at(1) + d1 * 0.62) or cur == 2:
                tt = (x.at(1) + d1 * 0.62) if cur == 1 else x.at(2) + 0.8
                plate_text(c, f"10 + {n - 10} = {n}", 640, 618, 78, color, pop(t, tt, 0.45))
        else:
            plate_text(c, "On", 640, 112, 80, color, pop(t, 0.3, 0.5))
        c.restore()
        if t > x.at(3):
            for q in range(5):
                twinkle(c, t, 950 + math.cos(t * 1.3 + q * 1.256) * 230, 330 + math.sin(t * 1.3 + q * 1.256) * 140, 20, "#FFF3A0", q)
            if last: confetti(c, t - x.at(3), 640, 330, seed=90)
        lift, sq = hop(t, x.at(2) + 0.4, 40, 0.5, 1) if cur == 2 else (0.0, 0.0)
        pam(x, c, t, "laugh" if cur == 2 else "happy", "up" if cur == 2 else "point_r", lift, sq)
        tospik(c, 1190, 708, 0.5, t, 0.0, flip=True)
    return scene(L, fn, gaps=[0.5, 0.5, 0.5, 0.4], tail=1.0, sfx=[(1, "pop"), (2, "ding"), (3, "chime")], wipe=wipe)

s2 = pair_scene(11, it_star, "#E8A800", "#FFD43B", ["Yıldızlarla başlayalım! Soldaki çerçevede on yıldız var.", "Bir tane daha ekleyelim. On ve bir daha, on bir!", "Bir tane daha! On ve iki daha, on iki!", "Hepsi birlikte on iki yıldız!"])
s3 = pair_scene(13, it_apple, "#D6337C", "#FF6B8B", ["Şimdi elmalar! Soldaki çerçevede on elma var.", "Üç tane daha ekleyelim: bir, iki, üç. On ve üç daha, on üç!", "Bir tane daha! On ve dört daha, on dört!", "Hepsi birlikte on dört elma!"])
s4 = pair_scene(15, it_balloon, "#2E7FD0", "#5BB8FF", ["Şimdi balonlar! Soldaki çerçevede on balon var.", "Beş tane daha ekleyelim: bir, iki, üç, dört, beş. On ve beş daha, on beş!", "Bir tane daha! On ve altı daha, on altı!", "Hepsi birlikte on altı balon!"])
s5 = pair_scene(17, it_cookie, "#9A5B1E", "#E0A458", ["Şimdi kurabiyeler! Soldaki çerçevede on kurabiye var.", "Yedi tane daha ekleyelim: bir, iki, üç, dört, beş, altı, yedi. On ve yedi daha, on yedi!", "Bir tane daha! On ve sekiz daha, on sekiz!", "Hepsi birlikte on sekiz kurabiye!"])
s6 = pair_scene(19, it_straw, "#C2395E", "#FF7A8E", ["Son olarak çilekler! Soldaki çerçevede on çilek var.", "Dokuz tane daha ekleyelim: bir, iki, üç, dört, beş, altı, yedi, sekiz, dokuz. On ve dokuz daha, on dokuz!", "Bir tane daha! İki çerçeve de doldu. İki tane on, yirmi!", "Hepsi birlikte yirmi çilek!"])

# ------------------------------------------------------------ 7) ikiser ikiser (gol, tas atlama)
L7 = ["Şimdi ikişer ikişer sayalım! Pamuk iki adım ileri zıplıyor.", "On, on iki, on dört, on altı, on sekiz, yirmi!", "Çok hızlı saydık. Aferin!"]
STX = [150 + 196 * j for j in range(6)]
def f7(x):
    c, t = x.c, x.t
    layer(c, "s_gol", bg_gol)
    d = x.cues.lens[1]
    ht = [x.at(1) + d * (0.04 + 0.18 * j) for j in range(1, 6)]
    cur = sum(1 for h_ in ht if t >= h_ + 0.55)
    for j in range(6):
        stone(c, STX[j], 590, 10 + 2 * j, pop(t, 0.2 + 0.1 * j, 0.4), 1.0 if j == cur and t > x.at(1) else 0.0)
    kit.fish(x.f, 400 + 120 * math.sin(t * 0.8), 690 + 8 * math.sin(t * 2), 0.5, "#2E9BFF", t, math.cos(t * 0.8) < 0, "#7FD4FF")
    kit.fish(x.f, 900 + 110 * math.sin(t * 0.6 + 2), 668 + 8 * math.sin(t * 2.4), 0.4, "#FF9F1C", t, math.cos(t * 0.6 + 2) < 0, "#FFD38A")
    # Pamuk tas tas ziplar
    px, py, lift = STX[0], 556, 0.0
    for j, h_ in enumerate(ht):
        if t >= h_:
            u = clamp((t - h_) / 0.55)
            x0, x1 = STX[j], STX[j + 1]
            if u < 1.0:
                px = lerp(x0, x1, ease_io(u)); lift = 120 * 4 * u * (1 - u)
            else:
                px, lift = x1, 0.0
            if u < 1.0 and j + 1 <= 5:
                plate_text(c, "+2", (x0 + x1) / 2, 330 - 40 * u, 56, "#7A55C8", pop(t, h_, 0.3))
    pamuk(c, px, py, 0.78, t, "laugh" if t > ht[-1] else "happy", "up" if lift > 1 else "down", x.m, lift, 0.0, shade=False)
    plate_text(c, "İkişer ikişer", 640, 100, 66, "#2E7FD0", pop(t, 0.3, 0.5))
    if t > x.at(2): confetti(c, t - x.at(2), 1000, 400, seed=17)
s7 = scene(L7, f7, gaps=[0.6, 0.8, 0.5], tail=1.5, sfx=[(1, "boing"), (2, "chime")], wipe="#5BB8FF")

# ------------------------------------------------------------ 8) hepsini birlikte say
L8 = ["Şimdi on birden yirmiye kadar hep birlikte sayalım!"] + [NW[n] + "." for n in range(11, 21)] + ["Harika! Yirmiye kadar saydık!"]
def f8(x):
    c, t = x.c, x.t
    bgp(c)
    plate_text(c, "Hep birlikte sayalım!", 640, 100, 62, "#E0457B", pop(t, 0.3, 0.5))
    cur = 0
    for n in range(1, 11):
        if t >= x.at(n): cur = n
    for i in range(10):
        cx = 190 + (i % 5) * 225; cy = 250 + (i // 5) * 205
        k = pop(t, x.at(i + 1) - 0.05, 0.4)
        num_tile(c, cx, cy, 196, 170, 11 + i, RB[i % 6], k, lit=1.0 if cur == i + 1 and t < x.end(i + 1) + 0.3 else 0.0)
    if t > x.at(11): confetti(c, t - x.at(11), 640, 400, seed=55)
    lift = 36 * abs(math.sin((t - x.at(max(cur, 1))) * 5)) if 0 < cur and t < x.end(cur) + 0.2 else 0
    pamuk(c, 110, 708, 0.52, t, "laugh" if cur else "happy", "up" if cur else "wave", x.m, lift, 0)
    tospik(c, 1190, 708, 0.5, t, 0.0, flip=True)
s8 = scene(L8, f8, gaps=[0.6] + [0.2] * 10 + [0.5], lead=0.5, tail=1.6, sfx=[(i, "pop") for i in range(1, 11)] + [(11, "chime")], wipe="#FF9CC0")

# ------------------------------------------------------------ 9) quiz: kac tane var?
L9 = ["Şimdi soru zamanı! Kaç tane balon var?", "Evet! On dört balon var.", "Peki kaç tane kurabiye var?", "Doğru! On yedi kurabiye var."]
QZ = [(0, 1, it_balloon, 14, [13, 14, 15], 1), (2, 3, it_cookie, 17, [16, 18, 17], 2)]
def f9(x):
    c, t = x.c, x.t
    bgp(c)
    g = 0 if t < x.at(2) else 1
    qi, ai, item, n, opts, good = QZ[g]
    t0 = x.at(qi) + 0.2
    tl = [t0 + 0.07 * i for i in range(10)]
    tr = [t0 + 0.7 + 0.07 * i if i < n - 10 else None for i in range(10)]
    tenframe(c, t, 330, 272, 78, tl, item); tenframe(c, t, 950, 272, 78, tr, item)
    text(c, "+", 640, 298, 80, "#FFFFFF", "#00000040", 4)
    QX = [310, 640, 970]
    quiz_cards(x, qi, ai, 3, QX, 540, 100, lambda i, cx, cy, r, hl: text(c, str(opts[i]), cx, cy + r * 0.34, r * 0.98, "#2E7FD0" if not hl else "#1C9A5A", "#FFFFFF", 5), good, None, "Kaç tane?", "#E0457B", 0)
    pam(x, c, t, "happy", "up" if t > x.at(ai) else "down")
s9 = scene(L9, f9, gaps=[2.4, 0.7, 2.4, 0.7], tail=1.2, sfx=[(1, "chime"), (3, "chime")], wipe="#FFD43B")

# ------------------------------------------------------------ 10) quiz: eksik sayi
L10 = ["Bir oyun daha! On iki, on üç, soru işareti, on beş. Hangi sayı eksik?", "Evet! On dört eksikmiş."]
EK = [(0, 1, [12, 13, None, 15], 14, [14, 11, 16], 0)]
def f10(x):
    c, t = x.c, x.t
    bgp(c)
    g = 0
    qi, ai, seq, miss, opts, good = EK[g]
    ans = t > x.at(ai)
    for i, n in enumerate(seq):
        cx = 220 + i * 280; k = pop(t, x.at(qi) - 0.2 + 0.1 * i, 0.4)
        if n is None:
            if ans: num_tile(c, cx, 250, 220, 150, miss, "#2EC27E", pop(t, x.at(ai), 0.4), lit=1.0, word=False)
            elif k > 0.03:
                c.save(); c.translate(cx, 250); c.scale(k, k); rrect(c, -110, -75, 220, 150, 22, "#FFFFFF", 0.2, "#FFE066", 6); text(c, "?", 0, 50, 130, "#FFE066"); c.restore()
        else:
            num_tile(c, cx, 250, 220, 150, n, RB[(n + 1) % 6], k, word=False)
    quiz_cards(x, qi, ai, 3, [310, 640, 970], 520, 100, lambda i, cx, cy, r, hl: text(c, str(opts[i]), cx, cy + r * 0.34, r * 0.98, "#2E7FD0" if not hl else "#1C9A5A", "#FFFFFF", 5), good, None, "Eksik sayı?", "#E0457B", 0)
    pam(x, c, t, "happy", "up" if ans else "down")
s10 = scene(L10, f10, gaps=[2.4, 0.7], tail=1.2, sfx=[(1, "chime")], wipe="#2EC27E")

# ------------------------------------------------------------ 11) sarki
L11 = ["Haydi, sayı şarkısını söyleyelim!", "On bir, on iki, hop hop hop!", "On üç, on dört, hop hop hop!", "On beş, on altı, hop hop hop!", "On yedi, on sekiz, hop hop hop!", "On dokuz, yirmi, hop hop hop!"]
def f11(x):
    c, t = x.c, x.t
    layer(c, "s_sahne", bg_sahne2)
    for i in range(6):
        a = t * 0.8 + i * 1.047
        poly(c, [(640, 40), (640 + math.cos(a) * 760 - 40, 600), (640 + math.cos(a) * 760 + 40, 600)], ("#FFE066", "#7FD6FF", "#FF9CC0", "#B9F2A0")[i % 4], 0.10)
    cur = 0
    for j in range(1, 6):
        if t >= x.at(j): cur = j
    for i in range(10):
        on = cur and (i // 2 + 1 == cur)
        num_tile(c, 100 + i * 120, 120, 92, 86, 11 + i, RB[i % 6], pop(t, 0.2 + 0.06 * i, 0.4), lit=1.0 if on else 0.0, word=False)
    if cur:
        n1, n2 = 9 + 2 * cur, 10 + 2 * cur
        for sx_, nn, ph in ((240, n1 + 0, 0.0), (1040, n2 + 0, 0.5)):
            k = pop(t, x.at(cur) + ph * 0.4, 0.4)
            if k > 0.03:
                c.save(); c.translate(sx_, 400 - 26 * abs(math.sin((t - x.at(cur)) * 6 + ph * 3))); c.scale(k, k)
                text(c, str(nn), 0, 60, 180, RB[(nn) % 6], "#FFFFFF", 12); c.restore()
    lift, sq = hop(t, x.at(cur) + 0.2, 50, 0.45, 4) if cur else (0, 0)
    arms = {0: "wave", 1: "point_r", 2: "point_l", 3: "up", 4: "cheek", 5: "up"}[cur]
    pamuk(c, 640, 706, 1.05, t, "laugh" if cur else "happy", arms, x.m, lift, sq, tilt=0.06 * math.sin(t * 5))
    tospik(c, 170, 706, 0.8, t, 0.0)
    fishbowl(x.f, 1130, 636, 60, t)
    if cur == 5 and t > x.end(5) - 1.5: confetti(c, t - (x.end(5) - 1.5), 640, 300, seed=61)
    if cur:
        for k_ in range(3):
            u_ = (t * 0.7 + k_ / 3) % 1
            text(c, "♪♫"[k_ % 2], 470 + k_ * 160, 430 - 120 * u_, 50, "#FFE066", "#7A4B22", 3, a=1 - u_)
s11 = scene(L11, f11, gaps=[1.0, 0.7, 0.7, 0.7, 0.7, 0.8], tail=2.2, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing"), (5, "boing")], wipe="#C084FC")

s12 = outro_scene(["On birden yirmiye kadar saymayı öğrendik. Aferin sana!", "Yeni maceralarda görüşürüz. Hoşça kal!"], "gun")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s9, s10, s11, s12]   # s8 (hep birlikte say) sure icin cikarildi, sarki ayni isi yapiyor
EPISODES = [("20261227_u4_sayilar11", SCENES, 1280, 720, 74)]

def cover(f):
    c = f.c; x = _X(f)
    layer(c, "s_pano", bg_pano)
    for i in range(10):
        num_tile(c, 225 + 190 * (i % 5), 345 + 150 * (i // 5), 170, 134, 11 + i, RB[i % 6], 1.0, word=False)
    pamuk(c, 1165, 706, 0.74, 1.0, "laugh", "up", 0.6)
COVERS = {"20261227_u4_sayilar11": cover}
