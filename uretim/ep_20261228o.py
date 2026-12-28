"""28 Aralik - uzun video D: Sirada Ne Var? Desenler ve Siralama (boncuk, blok, ayicik, cicek, kaydirak sirasi, flama tekerlemesi)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from obj_oruntu import *
import kit

def pam(x, c, t, mood="happy", arms="down", lift=0.0, sq=0.0, px=100, py=708, ps=0.52):
    pamuk(c, px, py, ps, t, mood, arms, x.m, lift, sq)

def badge(c, x, y, n, k, color="#E0457B"):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 3, 6, 34, 34, "#000000", 0.2); ell(c, 0, 0, 34, 34, color, 1, "#FFFFFF", 5)
    text(c, str(n), 0, 17, 46, "#FFFFFF"); c.restore()

# ------------------------------------------------------------ 0) acilis
s0 = title_scene("Sırada Ne Var?", "Pamuk ve Maviş",
                 ["Merhaba! Ben Pamuk.", "Bugün desenleri ve sıralamayı öğreneceğiz.", "Boncuklarımızı alalım, haydi başlayalım!"],
                 "sabah", "#E0457B")

# ------------------------------------------------------------ 1) atolye masasi: kirmizi-mavi deseni
L1 = ["Burası bizim atölye masamız. Boncuklardan kolye yapacağız.",
      "Kırmızı, mavi, kırmızı, mavi, kırmızı, mavi.",
      "Bu bir desen! Desen, aynı şeylerin tekrar tekrar gelmesidir.",
      "Bak, sırada ne var? Kırmızı! Sonra mavi! Sonra yine kırmızı! Desen böyle devam ediyor."]
XS1 = [160 + 120 * i for i in range(9)]
CL1 = ["kirmizi", "mavi"] * 4 + ["kirmizi"]
def f1(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 640, 330)
    layer(c, "d28_masa", bg_masa)
    w1 = wt(x, 1, ["Kırmızı,", "mavi,", "kırmızı,", "mavi,", "kırmızı,", "mavi."])
    w3 = wt(x, 3, ["Bak,", "sırada", "ne", "var?", "Kırmızı!", "Sonra", "mavi!", "Sonra", "yine", "kırmızı!", "Desen", "böyle", "devam", "ediyor."])
    tm = w1 + [w3[4], w3[6], w3[9]]
    rrect(c, 70, 312, 1140, 6, 3, "#7A5230")
    npl = 0
    for i in range(9):
        if t >= tm[i]: npl += 1
        bead(c, XS1[i], 315, 48, BC[CL1[i]], pop(t, tm[i], 0.4), glow=1.0 if tm[i] <= t < tm[i] + 0.45 else 0.0)
    if 6 <= npl < 9 and t >= x.at(3):
        ghost_bead(c, XS1[npl], 315, 48, t, pop(t, x.at(3), 0.4), "#B85A34")
    if x.at(2) <= t < x.at(3) + 0.4:
        d = x.cues.lens[2]
        for g in range(3):
            st = x.at(2) + d * (0.22 + g * 0.22)
            k = pop(t, st, 0.4)
            if k > 0.03:
                c.save(); c.translate(XS1[2 * g] + 60, 315); c.scale(k, k)
                rrect(c, -122, -66, 244, 132, 42, "#FFFFFF", 0.0, ("#FF8FB1", "#FF9F1C", "#7A55C8")[g], 6); c.restore()
    in_desen = x.at(2) <= t < x.at(3)
    plate_text(c, "Desen" if in_desen else "Boncuk deseni", 640, 100, 70, "#B85A34", pop(t, x.at(2) if in_desen else 0.3, 0.45), "#FFF8E8")
    if t > w3[13]: confetti(c, t - w3[13], 640, 330, seed=11)
    lift, sq = hop(t, w3[13] + 0.1, 40, 0.5, 2) if t > w3[13] else (0.0, 0.0)
    done = t > w3[13]
    pam(x, c, t, "laugh" if done else "happy", "up" if done else ("point_r" if t < x.at(3) else "wave"), lift, sq, 110, 708, 0.52)
s1 = scene(L1, f1, gaps=[0.6, 0.8, 0.6, 0.5], tail=1.1, sfx=[(1, "pop"), (3, "ding")], wipe="#FFB04A")

# ------------------------------------------------------------ 2) quiz: boncuk deseninde siradaki
L2 = ["Şimdi sen söyle! Sarı, yeşil, sarı, yeşil, sarı, soru işareti. Sırada hangi boncuk gelir?",
      "Evet! Sırada yeşil boncuk gelir. Aferin!"]
XS2 = [215 + 170 * i for i in range(6)]
CL2 = ["sari", "yesil", "sari", "yesil", "sari", "yesil"]
OPT2 = ["mor", "sari", "yesil"]
def f2(x):
    c, t = x.c, x.t
    layer(c, "d28_pastel1", lambda cc: bg_pastel(cc, "#EBDFFF", "#FFE1F0"))
    w0 = wt(x, 0, ["Şimdi", "sen", "söyle!", "Sarı,", "yeşil,", "sarı,", "yeşil,", "sarı,", "soru", "işareti.", "Sırada", "hangi", "boncuk", "gelir?"])
    rrect(c, 90, 297, 1100, 6, 3, "#7A5230")
    for i in range(5):
        bead(c, XS2[i], 300, 54, BC[CL2[i]], pop(t, w0[3 + i], 0.4), glow=1.0 if w0[3 + i] <= t < w0[3 + i] + 0.45 else 0.0)
    at1 = x.at(1) + 0.3
    if t >= at1:
        bead(c, XS2[5], 300, 54, BC["yesil"], pop(t, at1, 0.45), glow=1.0 if t < at1 + 1.0 else 0.0)
    elif t >= w0[8]:
        ghost_bead(c, XS2[5], 300, 54, t, pop(t, w0[8], 0.35), "#7A55C8")
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 545, 92,
               lambda i, cx, cy, r, hl: bead(c, 0, 0, r * 0.62, BC[OPT2[i]]), 2, None, "Sırada hangisi?", "#7A55C8", 0)
    pam(x, c, t, "happy", "up" if t > x.at(1) else "down")
s2 = scene(L2, f2, gaps=[2.3, 0.7], tail=1.0, sfx=[(1, "chime")], wipe="#C084FC")

# ------------------------------------------------------------ 3) ip ve boncuk yakin plan: kirmizi-sari-yesil deseni
L3 = ["Şimdi daha uzun bir desen yapalım! Bu desende üç renk var.",
      "Kırmızı, sarı, yeşil. Kırmızı, sarı, yeşil.",
      "Desen tekrar ediyor! Her seferinde aynı üç renk geliyor.",
      "Haydi bitirelim! Sırada kırmızı, sonra sarı, sonra yeşil."]
XS3 = [175 + 116 * i for i in range(9)]
CL3 = ["kirmizi", "sari", "yesil"] * 3
BRK = ["#FF8FB1", "#FFB04A", "#9AE6FF"]
def f3(x):
    c, t = x.c, x.t
    zz = ease_io(seg(t, 0, x.dur))
    camera(c, 1.0 + 0.06 * zz, 640, 330)
    layer(c, "d28_teal", bg_teal)
    w0 = wt(x, 0, ["Şimdi", "daha", "uzun", "bir", "desen", "yapalım!", "Bu", "desende", "üç", "renk", "var."])
    w1 = wt(x, 1, ["Kırmızı,", "sarı,", "yeşil.", "Kırmızı,", "sarı,", "yeşil."])
    w3 = wt(x, 3, ["Haydi", "bitirelim!", "Sırada", "kırmızı,", "sonra", "sarı,", "sonra", "yeşil."])
    tm = [w0[8], w0[9], w0[10]] + w1[3:6] + [w3[3], w3[5], w3[7]]
    glow_t = w1[0:3]
    rope(c, 70, 1210, 330, 0, "#E8D9B0", 7)
    npl = 0
    for i in range(9):
        if t >= tm[i]: npl += 1
        g = 0.0
        if i < 3 and any(gt <= t < gt + 0.5 for gt in [glow_t[i]]): g = 1.0
        if tm[i] <= t < tm[i] + 0.45: g = 1.0
        bead(c, XS3[i], 330, 54, BC[CL3[i]], pop(t, tm[i], 0.4), glow=g)
    if 6 <= npl < 9 and t >= x.at(3):
        ghost_bead(c, XS3[npl], 330, 54, t, pop(t, x.at(3), 0.4), "#FFE066")
    if x.at(2) - 0.2 <= t < x.at(3) + 1.2:
        d = x.cues.lens[2]
        for g in range(2):
            st = x.at(2) + d * (0.12 + g * 0.30)
            k = pop(t, st, 0.4)
            if k > 0.03:
                gx = XS3[3 * g + 1]
                c.save(); c.translate(gx, 330); c.scale(k, k)
                rrect(c, -(116 + 54 + 14), -90, 2 * (116 + 54 + 14), 180, 46, "#FFFFFF", 0.0, BRK[g], 7); c.restore()
    plate_text(c, "Üç renkli desen", 640, 112, 66, "#0E6E80", pop(t, 0.3, 0.45), "#E6FBFF")
    if t > w3[7] + 0.3: confetti(c, t - w3[7] - 0.3, 640, 330, seed=23)
    pam(x, c, t, "laugh" if t > w3[7] else "happy", "up" if t > w3[7] else "point_r", 0, 0, 105, 708, 0.52)
    tospik(c, 1180, 708, 0.52, t, 0.0, flip=True)
s3 = scene(L3, f3, gaps=[0.6, 0.7, 0.6, 0.5], tail=1.1, sfx=[(1, "pop"), (3, "ding")], wipe="#2E9BFF")

# ------------------------------------------------------------ 4) raf: eksik blok quiz
L4 = ["Bu rafta bloklar var. Yıldız, daire, kare. Yıldız, daire, kare.",
      "Ama bir blok kaybolmuş! Yıldız, soru işareti, kare. Hangi blok eksik?",
      "Evet! Eksik olan daire! Yıldız, daire, kare. Desen tamam!"]
KD = ["star", "circle", "square", "star", "circle", "square"]
XS4 = [215 + 170 * i for i in range(6)]
OPT4 = ["circle", "triangle", "square"]
def f4(x):
    c, t = x.c, x.t
    layer(c, "d28_raf", bg_raf)
    w0 = wt(x, 0, ["Bu", "rafta", "bloklar", "var.", "Yıldız,", "daire,", "kare.", "Yıldız,", "daire,", "kare."])
    t_gone = x.at(1) + 0.2; t_back = x.at(2) + 0.3
    for i in range(6):
        k = pop(t, w0[4 + i], 0.4)
        lit = 1.0 if w0[4 + i] <= t < w0[4 + i] + 0.45 else 0.0
        if i == 4:
            if t_gone <= t < t_back:
                k = max(0.0, 1.0 - seg(t, t_gone, t_gone + 0.45))
            elif t >= t_back:
                k = pop(t, t_back, 0.45); lit = 1.0 if t < t_back + 0.9 else 0.0
        block(c, XS4[i], 300, 54, KD[i], k, lit)
    if t_gone + 0.3 <= t < t_back:
        qslot(c, XS4[4], 300, 124, 124, t, pop(t, t_gone + 0.3, 0.4), "#B85A34")
    if t < x.at(1) - 0.2:
        plate_text(c, "Blok deseni", 640, 112, 66, "#B85A34", pop(t, 0.3, 0.45), "#FFF8E8")
    quiz_cards(x, 1, 2, 3, [310, 640, 970], 548, 90,
               lambda i, cx, cy, r, hl: block(c, 0, 4, r * 0.52, OPT4[i], 1.0, 0.0), 0, None, "Hangisi eksik?", "#B85A34", 0)
    pam(x, c, t, "think" if x.at(1) <= t < x.at(2) else "happy", "up" if t > x.at(2) else "down")
s4 = scene(L4, f4, gaps=[0.7, 2.3, 0.6], tail=1.0, sfx=[(1, "boing"), (2, "chime")], wipe="#FFC928")

# ------------------------------------------------------------ 5) ayicik siralamasi: kucukten buyuge
L5 = ["Bak, burada üç ayıcık var! Biri küçük, biri orta, biri büyük.",
      "Şimdi onları küçükten büyüğe sıralayalım.",
      "Önce en küçük ayıcık. Sonra orta ayıcık. En sonda büyük ayıcık.",
      "Küçükten büyüğe sıralandı! Merdiven gibi oldu."]
X5 = {0: 330, 1: 640, 2: 980}
S5 = {1: 330, 2: 640, 0: 980}
NAME5 = {0: "küçük", 1: "orta", 2: "büyük"}
def bx5(size, x, t):
    u = ease_io(seg(t, x.at(1) + 0.5, x.at(1) + 2.4))
    return lerp(S5[size], X5[size], u), 90 * 4 * u * (1 - u)
def f5(x):
    c, t = x.c, x.t
    layer(c, "d28_oda", bg_oda)
    w0 = wt(x, 0, ["Bak,", "burada", "üç", "ayıcık", "var!", "Biri", "küçük,", "biri", "orta,", "biri", "büyük."])
    w2 = wt(x, 2, ["Önce", "en", "küçük", "ayıcık.", "Sonra", "orta", "ayıcık.", "En", "sonda", "büyük", "ayıcık."])
    wl = {0: w0[6], 1: w0[8], 2: w0[10]}
    wb = {0: w2[0], 1: w2[4], 2: w2[7]}
    # merdiven (son cumle)
    if t >= x.at(3):
        for sz in (0, 1, 2):
            k = pop(t, x.at(3) + 0.15 * sz, 0.4)
            if k > 0.03:
                hh = 256 * BEAR[sz][2] + 14
                c.save(); c.translate(X5[sz], 640); c.scale(1, k)
                rrect(c, -105, -hh, 210, hh, 18, "#FFFFFF", 0.38, "#FFFFFF", 4); c.restore()
    for sz in (0, 1, 2):
        px, lf = bx5(sz, x, t)
        lf2, _ = hop(t, x.at(3) + 0.5 + 0.45 * sz, 55, 0.5, 1)
        bear(c, px, 640, BEAR[sz][2], t, sz, pop(t, 0.5 + 0.2 * (sz + 1), 0.5), lf + lf2, sz * 1.3, "laugh" if t > x.at(3) else "happy")
    for sz in (0, 1, 2):
        px, lf = bx5(sz, x, t)
        kk = pop(t, wl[sz], 0.4)
        if kk > 0.03 and t < x.at(2) + 6:
            plate_text(c, NAME5[sz], px, 694, 34, "#7A55C8", kk)
        if t >= wb[sz]:
            badge(c, px, 640 - 256 * BEAR[sz][2] - 52, sz + 1, pop(t, wb[sz], 0.4), ("#2E8BFF", "#FFC928", "#E8283C")[sz])
    ttl = "Küçükten büyüğe" if t >= x.at(1) else "Üç ayıcık"
    plate_text(c, ttl, 640, 112, 64, "#E0457B", pop(t, x.at(1) if t >= x.at(1) else 0.3, 0.45))
    if t > x.at(3) + 0.3: confetti(c, t - x.at(3) - 0.3, 640, 300, seed=33)
    pam(x, c, t, "happy", "point_r" if x.at(2) <= t < x.at(3) else "down", 0, 0, 100, 708, 0.5)
    tospik(c, 1195, 706, 0.5, t, 0.0, flip=True)
s5 = scene(L5, f5, gaps=[0.7, 0.8, 0.6, 0.5], tail=1.2, sfx=[(1, "boing"), (3, "chime")], wipe="#FF9CC0")

# ------------------------------------------------------------ 6) cicek saksilari: buyukten kucuge
L6 = ["Şimdi çiçeklere bakalım! Burada dört çiçek var: bir, iki, üç, dört.",
      "Bu sefer büyükten küçüğe sıralayalım. Önce en büyük çiçek, sonra biraz küçük, sonra daha küçük, en sonda en küçük çiçek.",
      "Çiçekler büyükten küçüğe sıralandı. Basamak basamak alçalıyorlar!"]
H6 = [230, 170, 115, 65]
PET6 = ["#FF6B8B", "#FF9F43", "#B58CFF", "#4EA8FF"]
XF = [330, 520, 710, 900]
INIT = [2, 3, 0, 1]            # slot -> cicek no
SLOT0 = {f: INIT.index(f) for f in range(4)}
def f6(x):
    c, t = x.c, x.t
    layer(c, "d28_sera", bg_sera)
    w0 = wt(x, 0, ["Şimdi", "çiçeklere", "bakalım!", "Burada", "dört", "çiçek", "var:", "bir,", "iki,", "üç,", "dört."])
    w1 = w0[7:11]
    w2 = wt(x, 1, ["Bu", "sefer", "büyükten", "küçüğe", "sıralayalım.", "Önce", "en", "büyük", "çiçek,", "sonra", "biraz", "küçük,", "sonra", "daha", "küçük,", "en", "sonda", "en", "küçük", "çiçek."])
    rank_t = [w2[7], w2[11], w2[14], w2[18]]
    u = ease_io(seg(t, x.at(1) + 0.2, x.at(1) + 2.2))
    for f in range(4):
        px = lerp(XF[SLOT0[f]], XF[f], u)
        lf = 70 * 4 * u * (1 - u)
        lit = 1.0 if rank_t[f] <= t < rank_t[f] + 0.9 else 0.0
        potflower(c, px, 600 - lf, H6[f], PET6[f], t, pop(t, 0.4 + 0.18 * SLOT0[f], 0.5), f * 1.1, lit)
        if lit: twinkle(c, t, px + 36, 600 - lf - 84 - H6[f] - 30, 18, "#FFF3A0", f)
    if t < x.at(1):
        for s_ in range(4):
            if t >= w1[s_]:
                f = INIT[s_]
                badge(c, XF[s_], 200, s_ + 1, pop(t, w1[s_], 0.4), ("#E8283C", "#FF9F1C", "#2EC27E", "#2E8BFF")[s_])
    ttl = "Büyükten küçüğe" if t >= x.at(1) else "Dört çiçek"
    plate_text(c, ttl, 640, 112, 66, "#2E7D32", pop(t, x.at(1) if t >= x.at(1) else 0.3, 0.45), "#F4FFF0")
    if t > x.at(2) + 0.2:
        for q in range(5):
            twinkle(c, t, 330 + q * 150 + 20 * math.sin(t * 2 + q), 330 + 40 * math.cos(t * 1.7 + q), 18, "#FFF3A0", q)
    pam(x, c, t, "laugh" if t > x.at(2) else "happy", "up" if t > x.at(2) else "point_r", 0, 0, 105, 708, 0.52)
    tospik(c, 1185, 706, 0.52, t, 0.0, flip=True)
s6 = scene(L6, f6, gaps=[0.6, 0.8, 0.5], tail=1.2, sfx=[(1, "boing"), (2, "chime")], wipe="#5BD68A")

# ------------------------------------------------------------ 7) quiz: ortaya hangi ayicik
L7 = ["Bir soru! Küçük ayıcık, soru işareti, büyük ayıcık. Ortaya hangi ayıcık gelir?",
      "Evet! Ortaya orta boy ayıcık gelir. Küçük, orta, büyük!"]
X7 = [330, 640, 950]
OPT7 = [2, 1, 0]
FS7 = 0.85
def f7(x):
    c, t = x.c, x.t
    layer(c, "d28_pastel2", lambda cc: bg_pastel(cc, "#FFF2B8", "#FFD9EC"))
    ans = t >= x.at(1) + 0.3
    bear(c, X7[0], 392, BEAR[0][2] * FS7, t, 0, pop(t, 0.5, 0.5), 0, 0.3)
    bear(c, X7[2], 392, BEAR[2][2] * FS7, t, 2, pop(t, 0.7, 0.5), 0, 1.3)
    if ans:
        bear(c, X7[1], 392, BEAR[1][2] * FS7, t, 1, pop(t, x.at(1) + 0.3, 0.5), 0, 2.1, "laugh")
    else:
        qslot(c, X7[1], 290, 170, 240, t, pop(t, x.at(0) + 2.0, 0.45), "#E0457B")
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 548, 90,
               lambda i, cx, cy, r, hl: bear(c, 0, r * 0.68, BEAR[OPT7[i]][2] * 0.5, t, OPT7[i], 1.0, 0, i, "happy", False), 1, None, "Ortaya kim?", "#E0457B", 0)
    pam(x, c, t, "happy", "up" if ans else "down")
s7 = scene(L7, f7, gaps=[2.3, 0.7], tail=1.0, sfx=[(1, "chime")], wipe="#FF9CC0")

# ------------------------------------------------------------ 8) oyun parki: kaydirak sirasi
L8 = ["Haydi oyun parkına gidelim! Kaydırağa sırayla çıkacağız.",
      "Tospik birinci. Pamuk ikinci. Maviş üçüncü.",
      "Sırada beklemek güzel bir davranıştır. Herkes sırasını bekler.",
      "Şimdi sıra birinci arkadaşımızda. Tospik çıkıyor, kayıyor. Hop! Yere indi!"]
SLX, SLY, SLS = 880, 650, 1.0
def f8(x):
    c, t = x.c, x.t
    outdoor(c, t, "yaz", sun_xy=(1130, 110))
    kaydirak(c, SLX, SLY, SLS)
    w1 = wt(x, 1, ["Tospik", "birinci.", "Pamuk", "ikinci.", "Maviş", "üçüncü."])
    ts = x.at(3) + 1.3
    # Tospik yolu: yuru -> merdiven -> platform -> kay -> in
    A, B, C_, D, E = 0.9, 1.4, 0.5, 1.3, 0.6
    p0 = (620, 650); p1 = (SLX - 108, 650); p2 = (SLX - 8, SLY - 250); p3 = sl_pos(0.0, SLX, SLY, SLS); p3 = (p3[0], p3[1])
    rot = 0.0; walking = None
    if t < ts:
        tx, ty = p0
    elif t < ts + A:
        u = ease_io((t - ts) / A); tx, ty = lerp(p0[0], p1[0], u), 650; walking = t * 9
    elif t < ts + A + B:
        u = ease_io((t - ts - A) / B); tx, ty = lerp(p1[0], p2[0], u), lerp(p1[1], p2[1], u); rot = -0.85; walking = t * 9
    elif t < ts + A + B + C_:
        u = (t - ts - A - B) / C_; tx, ty = lerp(p2[0], p3[0], u), lerp(p2[1], p3[1], u); walking = t * 9
    elif t < ts + A + B + C_ + D:
        u = ease_io((t - ts - A - B - C_) / D); tx, ty = sl_pos(u, SLX, SLY, SLS)
        ua, ub = max(0.0, u - 0.02), min(1.0, u + 0.02)
        xa, ya = sl_pos(ua, SLX, SLY, SLS); xb, yb = sl_pos(ub, SLX, SLY, SLS); rot = math.atan2(yb - ya, xb - xa) * 0.9
    else:
        q = ease_io(min(1.0, (t - ts - A - B - C_ - D) / E)); e0 = sl_pos(1.0, SLX, SLY, SLS)
        tx, ty = lerp(e0[0], 1150, q), lerp(e0[1], 652, q); walking = t * 9 if q < 1 else None
    # kuyruk
    adv = ease_io(seg(t, ts + A + 0.3, ts + A + 1.5))
    pxp = lerp(470, 620, adv); fxp = lerp(320, 470, adv)
    pam_walk = t * 9 if 0.0 < adv < 1.0 else None
    pamuk(c, pxp, 650, 0.5, t, "happy", "wave" if t < x.at(1) else "down", x.m, 0, 0, walk=pam_walk)
    fishbowl(x.f, fxp, 588, 58, t)
    c.save(); c.translate(tx, ty); c.rotate(rot)
    tospik(c, 0, 0, 0.8 if t < ts + A + B else 0.6, t, x.m, "happy", False, walking)
    c.restore()
    if t < ts:
        for (n, bxp, kk) in ((1, 620, w1[1]), (2, 470, w1[3]), (3, 320, w1[5])):
            badge(c, bxp, 400, n, pop(t, kk, 0.4), ("#2E8BFF", "#E8283C", "#2EC27E")[n - 1])
    plate_text(c, "Sıra bekleyelim", 520, 118, 60, "#E0457B", pop(t, 0.4, 0.45))
    if t > ts + A + B + C_ + D + 0.2: confetti(c, t - ts - A - B - C_ - D - 0.2, 1150, 520, 40, 61)
s8 = scene(L8, f8, gaps=[0.6, 0.7, 0.6, 0.4], tail=1.2, sfx=[(1, "pop"), (3, "boing")], min_dur=26.0, wipe="#FFD43B")

# ------------------------------------------------------------ 9) quiz: ikinci kim?
L9 = ["Soru zamanı! Sırada ikinci kim? Maviş mi, Tospik mi, Pamuk mu?",
      "Evet! İkinci Pamuk! Birinci Tospik, ikinci Pamuk, üçüncü Maviş."]
def f9(x):
    c, t = x.c, x.t
    outdoor(c, t, "yaz", sun_xy=None, ground=470)
    kaydirak(c, 1010, 425, 0.55)
    ans = t > x.at(1)
    w1 = wt(x, 1, ["Evet!", "İkinci", "Pamuk!", "Birinci", "Tospik,", "ikinci", "Pamuk,", "üçüncü", "Maviş."])
    tospik(c, 840, 425, 0.55, t, 0.0, "happy", False)
    pamuk(c, 690, 425, 0.34, t, "happy", "up" if ans else "down", x.m, 0, 0)
    fishbowl(x.f, 560, 385, 40, t)
    if ans:
        for (n, bxp, kk) in ((1, 840, w1[4]), (2, 690, w1[6]), (3, 560, w1[8])):
            badge(c, bxp, 292, n, pop(t, kk, 0.4), ("#2E8BFF", "#E8283C", "#2EC27E")[n - 1])
    def card_draw(i, cx, cy, r, hl):
        if i == 0: fishbowl(x.f, 0, 4, r * 0.62, t, False)
        elif i == 1: tospik(c, -14, 54, 0.54, t, 0.0, "happy", False)
        else: pamuk(c, 0, 68, 0.30, t, "happy", "down", 0.0, 0, 0, shade=False)
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 568, 88, card_draw, 2, None, "İkinci kim?", "#E0457B", 0)
s9 = scene(L9, f9, gaps=[2.3, 0.6], tail=1.0, sfx=[(1, "chime")], wipe="#2E9BFF")

# ------------------------------------------------------------ 10) tekerleme: flamalar
L10 = ["Haydi, desen tekerlemesini söyleyelim!",
       "Kırmızı, mavi, kırmızı, mavi, desen böyle devam eder!",
       "Sarı, yeşil, sarı, yeşil, sırada ne var, bil bakalım!",
       "Küçük, orta, büyük, hop hop hop, sıralayalım sıra sıra!"]
RA = dict(x0=90, x1=1190, y0=135, sag=30)
RB_ = dict(x0=90, x1=1190, y0=255, sag=30)
RC = dict(x0=90, x1=1190, y0=372, sag=26)
def flag_times(x, line, words, nfix, ntot):
    w = wt(x, line, words)
    out = list(w[:nfix])
    a, b = w[nfix], w[-1] + 0.3
    for j in range(ntot - nfix):
        out.append(lerp(a, b, j / max(1, ntot - nfix - 1)))
    return out
def f10(x):
    c, t = x.c, x.t
    outdoor(c, t, "bahar", sun_xy=None)
    # satir A: kirmizi-mavi
    tA = flag_times(x, 1, ["Kırmızı,", "mavi,", "kırmızı,", "mavi,", "desen", "böyle", "devam", "eder!"], 4, 10)
    tB = flag_times(x, 2, ["Sarı,", "yeşil,", "sarı,", "yeşil,", "sırada", "ne", "var,", "bil", "bakalım!"], 4, 10)
    tC = flag_times(x, 3, ["Küçük,", "orta,", "büyük,", "hop", "hop", "hop,", "sıralayalım", "sıra", "sıra!"], 3, 9)
    for R in (RA, RB_, RC):
        rope(c, R["x0"], R["x1"], R["y0"], R["sag"], "#6B4A2B", 5)
    for i in range(10):
        fx = 150 + i * 110
        fy = rope_y(fx, RA["x0"], RA["x1"], RA["y0"], RA["sag"])
        flag(c, fx, fy, 84, 96, ("#E8283C", "#2E8BFF")[i % 2], pop(t, tA[i], 0.4), t, i * 0.7, 1.0 if tA[i] <= t < tA[i] + 0.4 else 0.0)
        fy = rope_y(fx, RB_["x0"], RB_["x1"], RB_["y0"], RB_["sag"])
        flag(c, fx, fy, 84, 96, ("#FFC928", "#2EC27E")[i % 2], pop(t, tB[i], 0.4), t, i * 0.7 + 1, 1.0 if tB[i] <= t < tB[i] + 0.4 else 0.0)
    SZ = [(48, 56), (66, 80), (88, 106)]
    for i in range(9):
        fx = 170 + i * 115
        fy = rope_y(fx, RC["x0"], RC["x1"], RC["y0"], RC["sag"])
        w_, h_ = SZ[i % 3]
        flag(c, fx, fy, w_, h_, ("#9B5DE5", "#FF8FB1", "#FF9F1C")[i % 3], pop(t, tC[i], 0.4), t, i * 0.7 + 2, 1.0 if tC[i] <= t < tC[i] + 0.4 else 0.0)
    cur = 0
    for j in range(1, 4):
        if t >= x.at(j): cur = j
    lift, sq = hop(t, x.at(max(cur, 1)) + 0.2, 36, 0.5, 8) if cur else (0.0, 0.0)
    arms = {0: "wave", 1: "point_r", 2: "point_l", 3: "up"}[cur]
    pamuk(c, 640, 708, 0.6, t, "laugh" if cur else "happy", arms, x.m, lift, sq, tilt=0.05 * math.sin(t * 5) if cur else 0.0)
    tospik(c, 200, 706, 0.7, t, 0.0)
    fishbowl(x.f, 1090, 640, 58, t)
    if cur == 3 and t > x.end(3) - 1.5: confetti(c, t - (x.end(3) - 1.5), 640, 330, seed=71)
    if cur:
        for k_ in range(3):
            u_ = (t * 0.7 + k_ / 3) % 1
            text(c, "♪♫"[k_ % 2], 440 + k_ * 190, 560 - 90 * u_, 46, "#FFE066", "#7A4B22", 3, a=1 - u_)
s10 = scene(L10, f10, gaps=[0.9, 0.6, 0.6, 0.7], tail=1.4, sfx=[(1, "boing"), (2, "boing"), (3, "boing")], wipe="#C084FC")

# ------------------------------------------------------------ 11) kapanis
s11 = outro_scene(["Desenleri ve sıralamayı öğrendik. Aferin sana!", "Yeni maceralarda görüşürüz. Hoşça kalın!"], "gun")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s10, s11]   # s9 (ikinci kim?) sure icin cikarildi
EPISODES = [("20261228_u4_oruntu", SCENES, 1280, 720, 281204)]

def cover(f):
    c = f.c
    layer(c, "d28_pastel_cov", lambda cc: bg_pastel(cc, "#FFE9A8", "#FFD0E4"))
    XSC = [150 + 122 * i for i in range(9)]
    cols = ["kirmizi", "mavi"] * 4
    rrect(c, 80, 322, 1120, 7, 3, "#7A5230")
    for i in range(8): bead(c, XSC[i], 325, 52, BC[cols[i]])
    ghost_bead(c, XSC[8], 325, 52, 1.2, 1.0, "#7A55C8")
    for sz, bx in ((0, 220), (1, 400), (2, 640)): bear(c, bx, 690, BEAR[sz][2], 1.0, sz)
    pamuk(c, 1100, 712, 0.82, 1.0, "laugh", "up", 0.6)
COVERS = {"20261228_u4_oruntu": cover}
