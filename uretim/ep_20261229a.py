"""29 Aralik - uzun video A: Ne Giyelim? (hava durumuna gore giysi; gardirop, pencere, eldiven cifti, corap eslestirme, sarki)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from obj_oruntu import wt, rope, rope_y
from obj_giysi import *
import kit

NAMES = {"mont": "Mont", "bere": "Bere", "atki": "Atkı", "eldiven": "Eldiven", "cizme": "Çizme", "tisort": "Tişört",
         "sort": "Şort", "sapka": "Şapka", "gozluk": "Güneş gözlüğü", "sandalet": "Sandalet", "yagmurluk": "Yağmurluk",
         "lastik": "Lastik çizme", "semsiye": "Şemsiye"}

R1 = ("g29_r1", ("#E6D5FF", "#F6EBFF"), ("#E8B58A", "#C98E52"), "nokta", 4, "#B9A2FF")
R2 = ("g29_r2", ("#CFE8FF", "#EAF5FF"), ("#E8B58A", "#C98E52"), "cizgi", 5, "#7ACBFF")
R3 = ("g29_r3", ("#FFF0B8", "#FFF9DC"), ("#EBC08E", "#CF9556"), "cizgi", 6, "#FFC928")
R4 = ("g29_r4", ("#C9F1E4", "#E9FBF5"), ("#E3B98B", "#C28C55"), "yildiz", 8, "#5BD6B0")
R5 = ("g29_r5", ("#FFE0EC", "#FFF3F8"), ("#E8B58A", "#C98E52"), "nokta", 9, "#FF9CC0")
R7 = ("g29_r7", ("#D7ECFF", "#F1F8FF"), ("#E8B58A", "#C98E52"), "yildiz", 12, "#9B8CFF")
R9 = ("g29_r9", ("#FFE3F1", "#FFF4FA"), ("#E8B58A", "#C98E52"), "nokta", 14, "#FF9CC0")
R10 = ("g29_r10", ("#E6D5FF", "#F6EBFF"), ("#E8B58A", "#C98E52"), "nokta", 4, "#B9A2FF")


def room(c, R):
    key, wall, floor, motif, seed, rug = R
    layer(c, key, lambda cc: oda(cc, wall, floor, motif, seed, rug))


def stool_bowl(x, cx, cy, r=60, w=130):
    """taburede Maviş: cy = tabure ust cizgisi"""
    sandalye_taburesi(x.c, cx, cy, w)
    fishbowl(x.f, cx, cy - r + 2, r, x.t, False)


def flights(x, plan, src, px, py, ps, dur=0.75, h=210):
    c, t = x.c, x.t
    for nm, t0 in plan:
        if t0 <= t < t0 + dur:
            k = (t - t0) / dur
            tx, ty = ITEM[nm][2]
            X, Y = fly(k, src, (px + tx * ps, py + ty * ps), h)
            fs = ITEM[nm][3] * 1.15 * ps * (1.0 - 0.12 * ease_io(k))
            icon(c, nm, X, Y, fs, rot=0.7 * math.sin(k * 6.28) * (1 - k))
        elif t0 + dur <= t < t0 + dur + 0.55:
            tx, ty = ITEM[nm][2]
            twinkle(c, t, px + tx * ps, py + ty * ps - 10, 20 * ps + 10, "#FFF3A0", t0 * 3)


def dressed(x, plan, px, py, ps, mood="happy", arms="down", dur=0.75, lift=0.0, sq=0.0, cols=None, tilt=0.0, extra=None):
    t = x.t
    items = {nm: pop(t, t0 + dur, 0.4) for nm, t0 in plan}
    if extra: items.update(extra)
    pamuk(x.c, px, py, ps, t, mood, arms, x.m, lift, sq, tilt=tilt, hold=outfit(items, t, arms, mood, cols))


def label(x, plan, default, color, y=118, size=62, t00=0.3):
    c, t = x.c, x.t
    nm, t0 = default, t00
    for n, tt in plan:
        if tt <= t: nm, t0 = NAMES[n], tt
    c.save(); c.identity_matrix()
    plate_text(c, nm, W / 2, y, size, color, pop(t, t0, 0.4))
    c.restore()


def tit(x, s, color, y=118, size=62, t0=0.3):
    c = x.c; c.save(); c.identity_matrix(); plate_text(c, s, W / 2, y, size, color, pop(x.t, t0, 0.45)); c.restore()


# ------------------------------------------------------------ 0) acilis
L0 = ["Merhaba! Ben Pamuk.", "Bugün hava çok değişken. Ne giyeceğimi bilemiyorum!", "Haydi, gardırobuma bakalım!"]
def f0(x):
    c, t = x.c, x.t
    camera(c, 1.08 - 0.08 * ease_io(seg(t, 0, 3.0)), W / 2, H * 0.62)
    room(c, R1)
    ph = (t / 2.4) % 3; kinds = ["kar", "gunes", "yagmur"]; i0 = int(ph)
    pencere(c, 930, 330, 240, 200, kinds[i0], t, "#FF8FB1", kind2=kinds[(i0 + 1) % 3], mix=seg(ph - i0, 0.8, 1.0))
    gardirop(c, 190, 700, 0.8, ease_io(seg(t, x.at(2) - 0.1, x.at(2) + 1.2)), t)
    lift, sq = hop(t, 0.9, 70, 0.6, 2)
    pamuk(c, 640, 690, 0.95, t, "happy", "wave" if t < x.at(2) else "point_l", x.m, lift, sq)
    cols = ["#FF4D6D", "#FF9F1C", "#F5B800", "#22B573", "#2E8BFF", "#9B5DE5"]
    title = "Ne Giyelim?"
    size = 108
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    total = c.text_extents(title)[4]; x0 = W / 2 - total / 2; n = 0
    for i, ch in enumerate(title):
        if ch == " ": continue
        adv = c.text_extents(title[:i])[4]; cw = c.text_extents(ch)[4]
        k = pop(t, 0.35 + i * 0.07, 0.5)
        if k > 0.02:
            c.save(); c.translate(x0 + adv + cw / 2, 150 + 7 * math.sin(t * 4 + i * 0.6)); c.scale(k, k)
            text(c, ch, 0, 4, size, "#2A1B4A", a=0.18)
            text(c, ch, 0, 0, size, cols[n % 6], "#FFFFFF", 12); c.restore()
        n += 1
    c.save(); c.identity_matrix()
    plate_text(c, "Pamuk ve Maviş", W / 2, 258, 40, "#5B3FA8", pop(t, 1.6, 0.5))
    c.restore()
s0 = scene(L0, f0, gaps=[0.5, 0.6, 0.4], lead=1.3, tail=0.8, sfx=[(0.35, "pop"), (0.6, "pop"), (1.6, "ding")], wipe="#C084FC")

# ------------------------------------------------------------ 1) kis
L1 = ["Aa, pencereden dışarı bak! Kar yağıyor, hava çok soğuk.",
      "Soğukta sıcak giysiler giyeriz. Önce mont! Sonra bere. Sonra atkı. Sonra eldiven. Sonra çizme!",
      "Hazırım! Artık hiç üşümem."]
W1 = ["Soğukta", "sıcak", "giysiler", "giyeriz.", "Önce", "mont!", "Sonra", "bere.", "Sonra", "atkı.", "Sonra", "eldiven.", "Sonra", "çizme!"]
def f1(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 620, 430)
    room(c, R1)
    pencere(c, 880, 110, 300, 290, "kar", t, "#FF8FB1")
    gardirop(c, 200, 700, 1.1, ease_io(seg(t, x.at(1) - 0.3, x.at(1) + 0.8)), t)
    stool_bowl(x, 1040, 660, 58, 130)
    tospik(c, 1190, 704, 0.58, t, 0.0, "happy", True, hat=tospik_bere("#FF8FB1"))
    w = wt(x, 1, W1)
    plan = [("mont", w[5]), ("bere", w[7]), ("atki", w[9]), ("eldiven", w[11]), ("cizme", w[13])]
    flights(x, plan, (200, 330), 640, 690, 0.98)
    done = x.at(2)
    arms = "point_r" if t < x.at(1) else ("up" if t > done + 0.3 else "down")
    lift, sq = hop(t, done + 0.4, 55, 0.5, 2)
    dressed(x, plan, 640, 690, 0.98, "surprise" if t < x.at(0) + 2.0 else ("laugh" if t > done else "happy"), arms, lift=lift, sq=sq)
    c.save(); c.identity_matrix()
    if t < x.at(1): plate_text(c, "Kar yağıyor", W / 2, 118, 62, "#2E6FD0", pop(t, 0.5, 0.45))
    else: label(x, plan, "Kış giysileri", "#E0457B", t00=x.at(1))
    c.restore()
s1 = scene(L1, f1, gaps=[0.8, 0.9, 0.5], lead=0.7, tail=1.4, sfx=[(1, "whoosh"), (2, "chime")], wipe="#7ACBFF")

# ------------------------------------------------------------ 2) quiz: kar yagiyor
L2 = ["Soru zamanı! Dışarıda kar yağıyor. Ne giyelim? Şort mu, mont mu, şapka mı?",
      "Evet! Kar yağınca mont giyeriz. Aferin!"]
def f2(x):
    c, t = x.c, x.t
    room(c, R2)
    pencere(c, 490, 150, 300, 250, "kar", t, "#7ACBFF")
    ans = t > x.at(1) + 0.2
    plan = [("mont", x.at(1) + 0.3)]
    flights(x, plan, (640, 560), 110, 704, 0.55, 0.7, 150)
    dressed(x, plan, 110, 704, 0.55, "think" if not ans else "laugh", "up" if ans else "down", dur=0.7)
    names = ["sort", "mont", "sapka"]; sc_ = [0.68, 0.62, 0.72]
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 548, 90,
               lambda i, cx, cy, r, hl: icon(c, names[i], 0, 4, sc_[i]), 1, None, "Ne giyelim?", "#2E6FD0", 0)
s2 = scene(L2, f2, gaps=[2.3, 0.7], tail=1.0, sfx=[(1, "chime")], wipe="#9B8CFF")

# ------------------------------------------------------------ 3) yaz (ayna dizilim)
L3 = ["Şimdi pencereden bakalım. Güneş çıktı, hava çok sıcak!",
      "Sıcakta ince giysiler giyeriz. Önce tişört! Sonra şort. Sonra şapka. Sonra güneş gözlüğü. Sonra sandalet!",
      "Hazırım! Haydi, dışarıda oynayalım!"]
W3 = ["Sıcakta", "ince", "giysiler", "giyeriz.", "Önce", "tişört!", "Sonra", "şort.", "Sonra", "şapka.", "Sonra", "güneş", "gözlüğü.", "Sonra", "sandalet!"]
def f3(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 660, 430)
    room(c, R3)
    pencere(c, 100, 110, 300, 290, "gunes", t, "#FF9F1C")
    gardirop(c, 1070, 700, 1.05, ease_io(seg(t, x.at(1) - 0.3, x.at(1) + 0.8)), t)
    stool_bowl(x, 850, 660, 56, 126)
    tospik(c, 300, 702, 0.6, t, 0.0, "happy", False, hat=tospik_sapka)
    w = wt(x, 1, W3)
    plan = [("tisort", w[5]), ("sort", w[7]), ("sapka", w[9]), ("gozluk", w[12]), ("sandalet", w[14])]
    flights(x, plan, (1070, 330), 620, 690, 0.98)
    done = x.at(2)
    arms = "point_l" if t < x.at(1) else ("wave" if t > done else "down")
    lift, sq = hop(t, done + 0.4, 55, 0.5, 2)
    dressed(x, plan, 620, 690, 0.98, "happy" if t < done else "laugh", arms, lift=lift, sq=sq)
    c.save(); c.identity_matrix()
    if t < x.at(1): plate_text(c, "Güneşli hava", W / 2, 118, 62, "#E08A00", pop(t, 0.5, 0.45))
    else: label(x, plan, "Yaz giysileri", "#E08A00", t00=x.at(1))
    c.restore()
s3 = scene(L3, f3, gaps=[0.8, 0.9, 0.5], lead=0.7, tail=1.4, sfx=[(1, "whoosh"), (2, "chime")], wipe="#FFC928")

# ------------------------------------------------------------ 4) yagmur
L4 = ["Eyvah, yağmur yağıyor! Pat, pat, pat!",
      "Yağmurda yağmurluk giyeriz. Lastik çizme giyeriz. Şemsiye de alırız.",
      "Üç şey seçtik: bir, iki, üç. Artık hiç ıslanmayız!"]
W4 = ["Yağmurda", "yağmurluk", "giyeriz.", "Lastik", "çizme", "giyeriz.", "Şemsiye", "de", "alırız."]
W4c = ["Üç", "şey", "seçtik:", "bir,", "iki,", "üç.", "Artık", "hiç", "ıslanmayız!"]
def f4(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 640, 440)
    room(c, R4)
    pencere(c, 70, 110, 340, 300, "yagmur", t, "#5BD6B0")
    fishbowl(x.f, 345, 410 - 52 + 2, 52, t, False)
    gardirop(c, 1085, 700, 0.9, ease_io(seg(t, x.at(1) - 0.3, x.at(1) + 0.8)), t)
    w = wt(x, 1, W4)
    plan = [("yagmurluk", w[1]), ("lastik", w[4]), ("semsiye", w[6])]
    flights(x, plan, (1085, 340), 590, 690, 0.98, h=240)
    wc = wt(x, 2, W4c)
    done = x.at(2) + x.cues.lens[2] * 0.8
    arms = "point_r" if (x.at(1) <= t) else "down"
    lift, sq = hop(t, done, 55, 0.5, 2)
    dressed(x, plan, 590, 690, 0.98, "surprise" if t < x.at(0) + 1.4 else ("laugh" if t > done else "happy"), arms if t > w[6] else "down", lift=lift, sq=sq)
    # sayma sutunu
    colx = 880
    for i, (nm, ty) in enumerate((("yagmurluk", 250), ("lastik", 410), ("semsiye", 570))):
        k = pop(t, wc[3 + i] - 0.1, 0.45)
        if k > 0.03:
            c.save(); c.translate(colx, ty); c.scale(k, k)
            ell(c, 0, 0, 74, 74, "#FFFFFF", 0.9, ("#5BD6B0"), 6)
            icon(c, nm, 0, 6, 0.62)
            c.restore()
            badge_n(c, colx + 74, ty - 56, i + 1, k)
    c.save(); c.identity_matrix()
    if t < x.at(1): plate_text(c, "Yağmurlu hava", W / 2, 118, 62, "#2E6FD0", pop(t, 0.4, 0.45))
    elif t < x.at(2): label(x, plan, "Yağmur giysileri", "#1E9BA8", t00=x.at(1))
    else: plate_text(c, "Üç şey", W / 2, 118, 62, "#1E9BA8", pop(t, x.at(2), 0.45))
    c.restore()
s4 = scene(L4, f4, gaps=[0.8, 0.9, 0.5], lead=0.7, tail=1.4, sfx=[(1, "whoosh"), (2, "chime")], wipe="#5BD6B0")


def badge_n(c, x, y, n, k, color="#E0457B"):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 3, 6, 30, 30, "#000000", 0.2); ell(c, 0, 0, 30, 30, color, 1, "#FFFFFF", 5)
    text(c, str(n), 0, 15, 40, "#FFFFFF"); c.restore()


# ------------------------------------------------------------ 5) quiz: hangi havada?
L5 = ["Soru zamanı! Bu kalın mont hangi havada giyilir? Güneşli havada mı, karlı havada mı, yağmurlu havada mı?",
      "Evet! Kalın mont karlı havada giyilir. Aferin!"]
def f5(x):
    c, t = x.c, x.t
    room(c, R5)
    ans = t > x.at(1) + 0.2
    by = 310 + 10 * math.sin(t * 2.2)
    ell(c, 640, 436, 110, 16, "#000000", .12)
    icon(c, "mont", 640, by, 1.35 + (0.08 * math.sin(t * 8) if ans else 0.0))
    kinds = ["gunes", "kar", "yagmur"]
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 568, 88,
               lambda i, cx, cy, r, hl: hava_ikon(c, kinds[i], r, t), 1, None, "Hangi havada?", "#E0457B", 0)
    pamuk(c, 100, 706, 0.52, t, "think" if not ans else "laugh", "down" if not ans else "up", x.m, shirt=None)
s5 = scene(L5, f5, gaps=[2.3, 0.7], tail=1.0, sfx=[(1, "chime")], wipe="#FF9CC0")

# ------------------------------------------------------------ 6) balkon: eldiven ciftleri
L6 = ["Burası bizim balkon. İpte altı tane eldiven asılı. Hepsi karışmış!",
      "Eldivenler çift çift olur. Haydi, aynı renkli olanları eşleştirelim!",
      "Kırmızı eldivenin eşi kırmızı. Mavi eldivenin eşi mavi. Sarı eldivenin eşi sarı.",
      "İki eldiven, bir çift. Dört eldiven, iki çift. Altı eldiven, üç çift! Aferin!"]
W6b = ["Kırmızı", "eldivenin", "eşi", "kırmızı.", "Mavi", "eldivenin", "eşi", "mavi.", "Sarı", "eldivenin", "eşi", "sarı."]
W6c = ["İki", "eldiven,", "bir", "çift.", "Dört", "eldiven,", "iki", "çift.", "Altı", "eldiven,", "üç", "çift!", "Aferin!"]
UP = [200 + 176 * i for i in range(6)]
COLS0 = [RED, BLUE, YEL, BLUE, RED, YEL]
GRP = {RED: 0, BLUE: 1, YEL: 2}
LOWX = {0: (240, 360), 1: (580, 700), 2: (920, 1040)}
RU = dict(x0=46, x1=1234, y0=190, sag=44)
RL = dict(x0=46, x1=1234, y0=432, sag=30)
def f6(x):
    c, t = x.c, x.t
    layer(c, "g29_balkon", balkon)
    rope(c, RU["x0"], RU["x1"], RU["y0"], RU["sag"], "#E8D9B0", 6)
    rope(c, RL["x0"], RL["x1"], RL["y0"], RL["sag"], "#E8D9B0", 6)
    wb = wt(x, 2, W6b); wc = wt(x, 3, W6c)
    st = [wb[3], wb[7], wb[11]]
    seen = {}
    for i in range(6):
        colr = COLS0[i]; g = GRP[colr]; second = colr in seen; seen[colr] = True
        t0 = st[g] + (0.4 if second else 0.0)
        u = seg(t, t0, t0 + 1.1)
        sx0 = UP[i]; sy0 = rope_y(sx0, RU["x0"], RU["x1"], RU["y0"], RU["sag"]) + 62
        lx = LOWX[g][1 if second else 0]; ly = rope_y(lx, RL["x0"], RL["x1"], RL["y0"], RL["sag"]) + 62
        # iki rengin kelimesinde parilti
        glow = 0.0
        gs = (wb[0], wb[4], wb[8])[g]
        if gs <= t < st[g]: glow = 1.0
        flip = second
        if u <= 0.0:
            if glow: ell(c, sx0, sy0, 66, 70, "#FFF3A0", 0.55 + 0.2 * math.sin(t * 8))
            mandal(c, sx0, sy0 - 62 - 20, 1.0)
            eldiven(c, sx0, sy0, 0.85, colr, flip, 0.05 * math.sin(t * 2 + i))
        elif u < 1.0:
            X, Y = fly(u, (sx0, sy0), (lx, ly), 110)
            eldiven(c, X, Y, 0.85, colr, flip, 0.3 * math.sin(u * 6.28))
        else:
            mandal(c, lx, ly - 62 - 20, 1.0)
            eldiven(c, lx, ly, 0.85, colr, flip, 0.05 * math.sin(t * 2 + i))
    # cift halkalari + sayilar
    for g in range(3):
        kr = pop(t, wc[3 + 4 * g], 0.45)
        cx = (LOWX[g][0] + LOWX[g][1]) / 2; cy = rope_y(cx, RL["x0"], RL["x1"], RL["y0"], RL["sag"]) + 62
        if kr > 0.03:
            c.save(); c.translate(cx, cy); c.scale(kr, kr)
            set_dash_ring(c, 120, 74, ("#E8283C", "#2E8BFF", "#E0A100")[g])
            c.restore()
            c.save(); c.identity_matrix()
            plate_text(c, "%d çift" % (g + 1), cx, cy + 128, 34, "#5B3FA8", kr)
            c.restore()
        badge_n(c, cx, cy - 98, (2, 4, 6)[g], pop(t, wc[4 * g], 0.4), ("#E8283C", "#2E8BFF", "#E0A100")[g])
    tit(x, "Eldiven çiftleri" if t < x.at(3) else "İkişer ikişer", "#E0457B", 100, 58)
    fin = t > wc[12]
    if fin: confetti(c, t - wc[12], 640, 330, seed=19)
    pamuk(c, 100, 706, 0.52, t, "laugh" if fin else "happy", "up" if fin else ("point_r" if t > x.at(1) else "down"), x.m)
    tospik(c, 1190, 706, 0.5, t, 0.0, "happy", True)
s6 = scene(L6, f6, gaps=[0.7, 0.8, 0.6, 0.5], tail=1.2, sfx=[(1, "pop"), (3, "chime")], wipe="#FFB04A")


def set_dash_ring(c, rx, ry, color):
    c.save(); c.scale(1, ry / rx)
    c.set_dash([16, 11]); col(c, color); c.set_line_width(6 * rx / ry if False else 6)
    c.new_sub_path(); c.arc(0, 0, rx, 0, 6.29); c.stroke(); c.set_dash([])
    c.restore()


# ------------------------------------------------------------ 7) quiz: corabin esi
L7 = ["Eyvah, bir çorabın eşi kaybolmuş! Bu çorabın eşi hangisi?",
      "Evet! Eşi bu çizgili çorap! Şimdi bir çift çorap oldu."]
def f7(x):
    c, t = x.c, x.t
    room(c, R7)
    ans = t > x.at(1) + 0.2
    ell(c, 640, 400, 120, 15, "#000000", .12)
    corap(c, 570 if ans else 640, 330 + 8 * math.sin(t * 2.2), 1.5, PINK, "#FFFFFF", "cizgi")
    if ans:
        k = pop(t, x.at(1) + 0.2, 0.5)
        corap(c, 810, 330 + 8 * math.sin(t * 2.2 + 1), 1.5, PINK, "#FFFFFF", "cizgi", flip=True, k=k)
        for j in range(3): kit.heart(c, 590 + j * 60, 190 - 18 * math.sin(t * 3 + j), 0.3 * k, "#FF6B8B")
    else:
        text(c, "?", 790, 360, 110, "#7A55C8", a=0.9 if int(t * 2) % 2 == 0 else 0.55)
    opts = [("#7FD66B", "nokta"), (PINK, "cizgi"), ("#6FB8FF", "kalp")]
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 568, 88,
               lambda i, cx, cy, r, hl: corap(c, -16, 24, 0.78, opts[i][0], "#FFFFFF", opts[i][1]), 1, None, "Eşi hangisi?", "#5B3FA8", 0)
    pamuk(c, 100, 706, 0.52, t, "think" if not ans else "laugh", "down" if not ans else "up", x.m)
s7 = scene(L7, f7, gaps=[2.3, 0.7], tail=1.0, sfx=[(1, "chime")], wipe="#9B8CFF")

# ------------------------------------------------------------ 8) yanlis giysi (bolmeli ekran)
L8 = ["Dikkat, dikkat! Bakalım Pamuklar doğru giyinmiş mi?",
      "Hava güneşli ama bu Pamuk mont giymiş. Eyvah, çok sıcak! Terledi!",
      "Hava karlı ama bu Pamuk şort giymiş. Eyvah, çok soğuk! Üşüdü!",
      "Havaya uygun giysi seçersek rahat ederiz."]
def f8(x):
    c, t = x.c, x.t
    fix = t > x.at(3) + 0.2
    # sol: gunes, sag: kar
    c.save(); c.rectangle(0, 0, 640, H); c.clip(); pencere_hava(c, "gunes", 640, H, t); c.restore()
    c.save(); c.translate(640, 0); c.rectangle(0, 0, 640, H); c.clip(); pencere_hava(c, "kar", 640, H, t); c.restore()
    rrect(c, 634, 0, 12, H, 0, "#FFFFFF")
    wl = 1.0 if (fix or x.at(1) - 0.2 <= t < x.at(2) - 0.2 or t < x.at(1) - 0.2) else 0.45
    wr = 1.0 if (fix or x.at(2) - 0.2 <= t or t < x.at(1) - 0.2) else 0.45
    if not fix and x.at(1) - 0.2 <= t < x.at(2) - 0.2: wr = 0.45
    # sol Pamuk
    if not fix:
        itemsL = {"mont": pop(t, 0.5, 0.4), "bere": pop(t, 0.7, 0.4)}
        itemsR = {"sort": pop(t, 0.6, 0.4), "tisort": pop(t, 0.8, 0.4)}
    else:
        tf = x.at(3) + 0.2
        itemsL = {"tisort": pop(t, tf, 0.4), "sort": pop(t, tf + .1, 0.4), "gozluk": pop(t, tf + .2, 0.4)}
        itemsR = {"mont": pop(t, tf, 0.4), "bere": pop(t, tf + .1, 0.4), "atki": pop(t, tf + .2, 0.4), "eldiven": pop(t, tf + .3, 0.4)}
    hotmood = "happy" if fix else ("surprise" if t > x.at(1) else "happy")
    coldmood = "happy" if fix else ("sad" if t > x.at(2) else "happy")
    shiver = 0.0 if fix or t < x.at(2) else 4 * math.sin(t * 38)
    lift, sq = hop(t, x.at(3) + 0.3, 50, 0.5, 2) if fix else (0.0, 0.0)
    pamuk(c, 320, 668, 0.95, t, "laugh" if fix else hotmood, "up" if fix else "down", x.m if x.at(1) <= t < x.at(2) else 0.0, lift, sq, hold=outfit(itemsL, t, "up" if fix else "down", hotmood))
    pamuk(c, 960 + shiver, 668, 0.95, t, "laugh" if fix else coldmood, "up" if fix else "down", x.m if x.at(2) <= t < x.at(3) else 0.0, lift, sq, hold=outfit(itemsR, t, "up" if fix else "down", coldmood))
    # ter damlalari ve titreme
    if not fix and t > x.at(1):
        for j in range(4):
            u = (t * 0.9 + j * .25) % 1
            kit.raindrop(c, 320 + (-70 if j % 2 else 70) + 12 * j, 395 + 90 * u, 0.55, "#7FD0FF", 1 - u)
    if not fix and t > x.at(2):
        for j in range(3):
            text(c, "Brr!", 960 + (j - 1) * 110, 330 - 14 * math.sin(t * 9 + j), 40, "#FFFFFF", "#2E6FD0", 4, a=1.0)
    # karartma
    if wl < 1: rrect(c, 0, 0, 640, H, 0, "#1B1240", 0.40)
    if wr < 1: rrect(c, 640, 0, 640, H, 0, "#1B1240", 0.40)
    c.save(); c.identity_matrix()
    plate_text(c, "Güneşli hava", 320, 96, 44, "#E08A00", pop(t, 0.4, 0.4))
    plate_text(c, "Karlı hava", 960, 96, 44, "#2E6FD0", pop(t, 0.55, 0.4))
    if fix: plate_text(c, "Doğru giysiler!", W / 2, 190, 56, "#1F8A5B", pop(t, x.at(3) + 0.3, 0.45))
    elif x.at(1) <= t < x.at(2): plate_text(c, "Çok sıcak!", 320, 190, 48, "#E8283C", pop(t, x.at(1) + 1.0, 0.4))
    elif x.at(2) <= t < x.at(3): plate_text(c, "Çok soğuk!", 960, 190, 48, "#2E6FD0", pop(t, x.at(2) + 1.0, 0.4))
    c.restore()
    if fix:
        for j in range(5):
            twinkle(c, t, 640 + 80 * math.cos(t * 1.4 + j * 1.256), 400 + 60 * math.sin(t * 1.4 + j * 1.256) , 20, "#FFF3A0", j)
s8 = scene(L8, f8, gaps=[0.8, 1.4, 1.4, 0.5], tail=1.2, sfx=[(1, "boing"), (2, "boing"), (3, "chime")], wipe="#FFD43B")

# ------------------------------------------------------------ 9) giysi sarkisi (uc pencere)
L9 = ["Haydi, giysi şarkısını söyleyelim!",
      "Kar yağınca mont giyerim, bere takarım, hop hop hop!",
      "Güneş çıkınca şort giyerim, şapka takarım, hop hop hop!",
      "Yağmur yağınca yağmurluk giyerim, şemsiye açarım, hop hop hop!",
      "Her havaya bir giysi var, giyinelim, hazırız!"]
W9 = ["Haydi,", "giysi", "şarkısını", "söyleyelim!"]
SETS = {1: ("kar", ["mont", "bere", "eldiven", "atki", "cizme"], "Kar: mont, bere", "#2E6FD0"),
        2: ("gunes", ["tisort", "sort", "sapka", "gozluk", "sandalet"], "Güneş: şort, şapka", "#E08A00"),
        3: ("yagmur", ["yagmurluk", "lastik", "semsiye"], "Yağmur: şemsiye", "#1E9BA8")}
def f9(x):
    c, t = x.c, x.t
    room(c, R9)
    cur = 0
    for j in range(1, 5):
        if t >= x.at(j): cur = j
    px = (70, 470, 870)
    for k_, g in enumerate((1, 2, 3)):
        kind, its, lab, lc = SETS[g]
        lit = 1.0 if cur == g else (0.6 if cur in (0, 4) else 0.35)
        panel_hava(c, px[k_], 130, 340, 230, kind, t, lit)
        if cur >= 1:
            c.save(); c.identity_matrix()
            plate_text(c, lab, px[k_] + 170, 108, 28, lc if cur == g else "#8E86A8", pop(t, x.at(1) + .1 * k_, .4))
            c.restore()
    items = {}
    if cur in (1, 2, 3):
        its = SETS[cur][1]
        for i, nm in enumerate(its): items[nm] = pop(t, x.at(cur) + 0.15 + 0.12 * i, 0.4)
        words = ["Kar", "yağınca", "mont", "giyerim,", "bere", "takarım,", "hop", "hop", "hop!"] if cur == 1 else \
                (["Güneş", "çıkınca", "şort", "giyerim,", "şapka", "takarım,", "hop", "hop", "hop!"] if cur == 2 else
                 ["Yağmur", "yağınca", "yağmurluk", "giyerim,", "şemsiye", "açarım,", "hop", "hop", "hop!"])
        w = wt(x, cur, words)
        lift, sq = hop(t, w[6], 46, 0.42, 3)
        arms = "up" if w[6] <= t < w[6] + 1.3 else ("point_r" if cur == 3 and t > w[4] else "wave")
        if cur == 3 and arms != "up": arms = "point_r"
        pamuk(c, 640, 700, 0.84, t, "laugh" if lift > 1 else "happy", arms, x.m, lift, sq, tilt=0.04 * math.sin(t * 7), hold=outfit(items, t, arms, "happy"))
    else:
        lift, sq = hop(t, x.at(4) + 0.4, 50, 0.5, 3) if cur == 4 else (0.0, 0.0)
        pamuk(c, 640, 700, 0.84, t, "laugh" if cur == 4 else "happy", "up" if cur == 4 else "wave", x.m, lift, sq)
    if cur == 4:
        ring = ("mont", "sapka", "semsiye", "yagmurluk", "tisort", "bere")
        for i, nm in enumerate(ring):
            a = t * 1.1 + i * 6.283 / len(ring)
            icon(c, nm, 640 + 330 * math.cos(a), 470 + 70 * math.sin(a) - 30, 0.62, k=pop(t, x.at(4) + .1 * i, .4), rot=0.2 * math.sin(t * 3 + i))
        confetti(c, t - x.at(4) - 0.3, 640, 380, seed=29)
    if cur >= 1:
        for k_ in range(3):
            u_ = (t * 0.7 + k_ / 3) % 1
            text(c, "♪♫"[k_ % 2], 300 + k_ * 340, 600 - 90 * u_, 46, "#FFE066", "#7A4B22", 3, a=1 - u_)
    c.save(); c.identity_matrix()
    if cur == 0: plate_text(c, "Giysi şarkısı", W / 2, 100, 52, "#E0457B", pop(t, 0.3, .45))
    c.restore()
s9 = scene(L9, f9, gaps=[0.8, 0.5, 0.5, 0.5, 0.5], tail=1.6, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "chime")], wipe="#FF9CC0")

# ------------------------------------------------------------ 10) kapanis
L10 = ["Giysilerimizi hava durumuna göre seçmeyi öğrendik. Aferin sana!", "Hoşça kalın!"]
def f10(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.06 * ease_io(seg(t, 0, x.dur)), W / 2, H * 0.62)
    room(c, R10)
    pencere(c, 880, 120, 300, 280, "gunes", t, "#FF8FB1")
    gardirop(c, 200, 700, 1.05, 0.0, t)
    stool_bowl(x, 1040, 660, 58, 130)
    tospik(c, 1190, 704, 0.58, t, 0.0, "happy", True, hat=tospik_bere("#FF8FB1"))
    items = {"mont": 1.0, "bere": 1.0, "atki": 1.0, "eldiven": 1.0}
    lift, sq = hop(t, x.at(1), 60, 0.55, 3)
    pamuk(c, 640, 690, 1.0, t, "happy", "wave", x.m, lift, sq, hold=outfit(items, t, "wave", "happy"))
    for i in range(7):
        kit.heart(c, 250 + i * 130, 200 + 26 * math.sin(t * 2 + i), 0.45 * pop(t, 0.5 + i * 0.12), ("#FF6B8B", "#FF9F1C", "#2EC27E", "#2E9BFF")[i % 4])
    c.save(); c.identity_matrix(); plate_text(c, "Görüşürüz!", W / 2, 112, 76, "#E0457B", pop(t, 0.4)); c.restore()
s10 = scene(L10, f10, gaps=[0.8, 0.5], lead=0.6, tail=2.2, sfx=[(0.4, "ding")], wipe="#C084FC")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
EPISODES = [("20261229_u1_giysiler", SCENES, 1280, 720, 20261230)]


def cover(f):
    c = f.c
    lin(c, 0, 0, 0, 720, [(0, "#CFE8FF"), (1, "#FFFFFF")]); c.rectangle(0, 0, 1280, 720); c.fill()
    # sol: kar, sag: gunes (capraz bolme)
    c.save(); c.new_path(); c.move_to(0, 0); c.line_to(700, 0); c.line_to(580, 720); c.line_to(0, 720); c.close_path(); c.clip()
    pencere_hava(c, "kar", 1280, 720, 1.5); c.restore()
    c.save(); c.new_path(); c.move_to(700, 0); c.line_to(1280, 0); c.line_to(1280, 720); c.line_to(580, 720); c.close_path(); c.clip()
    pencere_hava(c, "gunes", 1280, 720, 1.5); c.restore()
    poly(c, [(690, 0), (712, 0), (592, 720), (570, 720)], "#FFFFFF", 1)
    pamuk(c, 300, 705, 1.0, 1.0, "happy", "down", 0.0, hold=outfit({"mont": 1, "bere": 1, "atki": 1, "eldiven": 1, "cizme": 1}, 1.0, "down", "happy"))
    pamuk(c, 980, 705, 1.0, 1.0, "laugh", "wave", 0.3, hold=outfit({"tisort": 1, "sort": 1, "sapka": 1, "gozluk": 1, "sandalet": 1}, 1.0, "wave", "laugh"))
    icon(c, "semsiye", 640, 470, 0.8, rot=0.0)
    text(c, "?", 640, 640, 130, "#FFFFFF", "#7A55C8", 10)
COVERS = {"20261229_u1_giysiler": cover}
