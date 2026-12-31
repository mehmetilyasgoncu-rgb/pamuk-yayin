"""31 Aralik - Pamuk ve Mavis ile Ingilizce, Bolum 1: Renkler (red, blue, yellow, green)."""
import sys, os, math, json, hashlib
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from obj_oruntu import wt
from obj_giysi import oda
import kit

RED, BLUE, YEL, GRN = "#E8283C", "#2E8BFF", "#FFC928", "#27B55F"
COL = {"red": (RED, "#8E1022", "kırmızı"), "blue": (BLUE, "#12488F", "mavi"),
       "yellow": (YEL, "#8A5600", "sarı"), "green": (GRN, "#0F6B33", "yeşil")}
ORDER = ["red", "blue", "yellow", "green"]
WALLS = {"red": ("#FFD3D8", "#FFEEF0"), "blue": ("#C8E3FF", "#E9F4FF"), "yellow": ("#FFEFA8", "#FFF8D8"),
         "green": ("#D0F2D0", "#ECFBEC"), "mor": ("#E6D5FF", "#F6EBFF")}


def room(c, key):
    rug = {"red": "#FF9AA8", "blue": "#7ACBFF", "yellow": "#FFC928", "green": "#6FD68A", "mor": "#B9A2FF"}[key]
    layer(c, "ing_" + key, lambda cc: oda(cc, WALLS[key], ("#E8B58A", "#C98E52"), "nokta", 4, rug))


def ui(c, fn):
    c.save(); c.identity_matrix(); fn(); c.restore()


def plate(x, s, color, y=110, size=60, t0=0.3, px=W / 2):
    ui(x.c, lambda: plate_text(x.c, s, px, y, size, color, pop(x.t, t0, 0.45)))


def word(c, s, cx, cy, size, key, t, t0, sub=True, pulse=0.0):
    """buyuk Ingilizce kelime + altinda Turkcesi"""
    k = pop(t, t0, 0.45)
    if k <= 0.03: return
    fill, dark, tr = COL[key]
    c.save(); c.translate(cx, cy); k2 = k * (1 + pulse * 0.05 * math.sin(t * 9)); c.scale(k2, k2)
    text(c, s, 0, 8, size, "#2A1B4A", a=0.2)
    text(c, s, 0, 0, size, fill, dark, 16)
    text(c, s, 0, 0, size, fill, "#FFFFFF", 7)
    c.restore()
    if sub:
        plate_text(c, tr, cx, cy + size * 0.55 + 14, int(size * 0.32), dark, pop(t, t0 + 0.15, 0.4))


def turn(x, i, color, cx=640, cy=640):
    """'sira sende' gostergesi: i. cumle bitince, sonraki baslayana kadar"""
    c, t = x.c, x.t
    a, b = x.end(i), (x.at(i + 1) if i + 1 < len(x.cues) else x.dur - 0.3)
    if not (a <= t < b - 0.05): return
    k = pop(t, a, 0.35)
    ui(c, lambda: plate_text(c, "Sıra sende!", cx, cy, 48, color, k))
    for j in range(3):
        r = ((t - a) * 1.3 + j / 3) % 1
        for sx in (-1, 1):
            c.save(); c.set_line_width(7); col(c, color, 1 - r)
            ang = 0 if sx > 0 else math.pi
            c.new_sub_path(); c.arc(cx + sx * 190, cy - 16, 14 + 34 * r, ang - 0.7, ang + 0.7); c.stroke(); c.restore()


def obj(c, name, cx, cy, s, t):
    if name == "apple": apple(c, cx, cy, 1.25 * s, t=t)
    elif name == "strawberry": strawberry(c, cx, cy - 8 * s, 1.25 * s, t)
    elif name == "sun": kit.sun(c, cx, cy, 68 * s, t, color="#FFB224")
    elif name == "banana":
        kit.banana(c, cx, cy, 1.35 * s, -0.15, 0.0, t)
    elif name == "leaf": leaf(c, cx, cy, 1.25 * s, "#2EAD4B", -0.5)
    elif name == "bluefish":
        kit.fish(x_f[0], cx, cy, 1.1 * s, "#2E9BFF", t, fin="#7FD4FF")
    elif name == "turtle": tospik(c, cx - 8 * s, cy + 62 * s, 0.75 * s, t, 0.0, "happy", False, shell="#27B55F")
    elif name == "balloon_red": balloon(c, cx, cy, 1.2 * s, RED, t, True, 0.55)
    elif name == "balloon_blue": balloon(c, cx, cy, 1.2 * s, BLUE, t, True, 0.55)
    elif name == "balloon_yellow": balloon(c, cx, cy, 1.2 * s, YEL, t, True, 0.55)
    elif name == "balloon_green": balloon(c, cx, cy, 1.2 * s, GRN, t, True, 0.55)


x_f = [None]


def panel(x, cx, cy, r, key, name, t0, label=None, big=False):
    """nesne karti: daire + nesne + Ingilizce ad"""
    c, t = x.c, x.t
    k = pop(t, t0, 0.5)
    if k <= 0.03: return
    fill, dark, tr = COL[key]
    bob = 8 * math.sin(t * 2.4 + cx * 0.01)
    c.save(); c.translate(cx, cy + bob); c.scale(k, k)
    ell(c, 6, 12, r, r, "#000000", 0.13)
    ell(c, 0, 0, r, r, "#FFFFFF", 0.96, fill, 12)
    x_f[0] = x.f
    obj(c, name, 0, 0, r / 130, t)
    c.restore()
    if label:
        ui(c, lambda: plate_text(c, label, cx, cy + r + 58, 46 if not big else 56, dark, pop(t, t0 + 0.15, 0.4)))
    if t - t0 < 1.4:
        for j in range(6):
            a = j * 1.047 + t
            twinkle(c, t, cx + math.cos(a) * (r + 26), cy + math.sin(a) * (r + 26), 20, "#FFF3A0", j)


def bowl(x, cx, cy, r):
    fishbowl(x.f, cx, cy, r, x.t, True)


# =============================================================== 0) acilis kancasi
L0 = ["Bak, kocaman bir balon! Bu balon ne renk?", "Kırmızı! Peki İngilizcesi ne? Red!"]
W0b = ["Kırmızı!", "Peki", "İngilizcesi", "ne?", "Red!"]
def f0(x):
    c, t = x.c, x.t
    outdoor(c, t, "bahar")
    w = wt(x, 1, W0b)
    tred = w[4]
    rise = ease_out(seg(t, 0.0, 1.0))
    by = 900 - 590 * rise + 12 * math.sin(t * 2.6)
    s = 2.5 + 0.35 * ease_io(seg(t, x.at(0), x.end(0)))
    hit = t >= tred
    bx = 640 - 250 * ease_io(seg(t, tred - 0.05, tred + 0.5))
    balloon(c, bx, by, s * (1 - 0.18 * ease_io(seg(t, tred, tred + 0.4))), RED, t, True, 0.9)
    lift, sq = hop(t, tred, 60, 0.5, 2)
    pamuk(c, 165, 705, 0.82, t, "laugh" if hit else "surprise", "up" if hit else "point_r", x.m, lift, sq)
    tospik(c, 1150, 700, 0.75, t, 0.0, "happy", True)
    if t < x.at(1):
        k = pop(t, x.at(0) + x.cues.lens[0] * 0.62, 0.45)
        if k > 0.03:
            c.save(); c.translate(960, 300); c.scale(k, k); c.rotate(0.12 * math.sin(t * 4))
            text(c, "?", 0, 60, 200, "#FFFFFF", "#7A55C8", 14); c.restore()
    elif not hit:
        plate(x, "kırmızı", "#8E1022", 320, 84, w[0], 1010)
    else:
        word(c, "RED", 900, 350, 220, "red", t, tred, pulse=1)
        confetti(c, t - tred, 640, 300, seed=5)
s0 = scene(L0, f0, gaps=[0.9, 0.5], lead=0.45, tail=0.9, sfx=[(0.05, "whoosh"), (1.0, "pop")], trans=False)

# =============================================================== 1) baslik
L1 = ["Pamuk ve Maviş ile İngilizce! Birinci bölüm: renkler.", "Ben söyleyeceğim, sen de tekrar et. Hazır mısın? Başlıyoruz!"]
def title_art(c, t, f, m=0.0, t0=0.2):
    outdoor(c, t, "gun", sun_xy=None)
    for i, key in enumerate(ORDER):
        bx = (110, 250, 1030, 1170)[i]; by = (300, 390, 390, 300)[i] + 14 * math.sin(t * 2 + i * 1.7)
        k = pop(t, t0 + 0.12 * i, 0.5)
        if k > 0.03: balloon(c, bx, by, 1.15 * k, COL[key][0], t, True, 0.8)
    pamuk(c, 420, 700, 0.9, t, "happy", "wave", m)
    fishbowl(f, 700, 625, 80, t, True)
    tospik(c, 940, 700, 0.85, t, 0.0, "happy", True)
def f1(x):
    c, t = x.c, x.t
    title_art(c, t, x.f, x.m)
    ui(c, lambda: rainbow_text(c, "İNGİLİZCE", W / 2, 150, 118 * pop(t, 0.3, 0.5), ["#FF4D6D", "#FF9F1C", "#F5B800", "#22B573", "#2E8BFF", "#9B5DE5"], "#FFFFFF", 13))
    plate(x, "Pamuk ve Maviş", "#5B3FA8", 230, 44, 0.8)
    plate(x, "Bölüm 1: Renkler", "#E0457B", 320, 52, x.at(0) + x.cues.lens[0] * 0.55)
s1 = scene(L1, f1, gaps=[0.5, 0.4], lead=0.5, tail=0.6, sfx=[(0.3, "pop"), (0.8, "ding")], wipe="#C084FC")


# =============================================================== renk sahneleri
def intro_and_say(x, key, W_intro):
    """0: tanitim, 1: sen de soyle"""
    c, t = x.c, x.t
    fill, dark, tr = COL[key]
    w = wt(x, 0, W_intro)
    return w


# ---- red
L2 = ["İlk rengimiz red. Red, kırmızı demek.", "Haydi, sen de söyle: red!", "Süper! Kırmızı elma: red apple!", "Kırmızı çilek: red strawberry!"]
def color_head(x, key, m_arms="point_r"):
    c, t = x.c, x.t
    room(c, key)
    fill, dark, tr = COL[key]
    say = x.end(1) <= t < x.at(2)
    mood = "laugh" if t >= x.at(2) else "happy"
    lift, sq = hop(t, x.at(2), 55, 0.5, 2)
    pamuk(c, 150, 708, 0.86, t, mood, "cheek" if say else m_arms, x.m, lift, sq)


def intro_word(x, key):
    """ilk iki cumle: ortada dev kelime ve renk damlasi"""
    c, t = x.c, x.t
    fill, dark, tr = COL[key]
    w = wt(x, 0, ["İlk", "rengimiz", "red.", "Red,", "kırmızı", "demek."])
    k = pop(t, 0.35, 0.6)
    if k > 0.03:
        c.save(); c.translate(690, 390); c.scale(k, k)
        r = 228 + 8 * math.sin(t * 3)
        for j in range(12):
            a = j * 0.5236 + t * 0.35
            ball(c, math.cos(a) * r, math.sin(a) * r, 34, 34, fill)
        ell(c, 0, 0, 205, 205, "#FFFFFF", 0.97, fill, 16)
        c.restore()
    say = x.end(1) <= t
    word(c, key, 690, 400, 130 if key == "yellow" else 160, key, t, w[2], sub=t >= w[4], pulse=1 if say or x.at(1) <= t else 0)


def f2(x):
    c, t = x.c, x.t
    color_head(x, "red")
    if t < x.at(2) - 0.15:
        intro_word(x, "red")
        turn(x, 1, "#8E1022", 690, 672)
        tospik(c, 1140, 705, 0.62, t, 0.0, "happy", True)
    else:
        panel(x, 530, 370, 165, "red", "apple", x.at(2), "red apple", False)
        panel(x, 1005, 370, 165, "red", "strawberry", x.at(3), "red strawberry", False)
    plate(x, "RED = kırmızı", "#8E1022", 100, 54, x.at(2))
s2 = scene(L2, f2, gaps=[0.5, 2.6, 1.0, 0.5], lead=0.6, tail=1.6, sfx=[(1, "pop"), (2, "ding"), (3, "ding")], wipe="#FF7A8A")

# ---- blue
L3 = ["Sıradaki rengimiz blue. Blue, mavi demek.", "Haydi, sen de söyle: blue!", "Aferin! Bak, Maviş de mavi. Blue fish, mavi balık!"]
def f3(x):
    c, t = x.c, x.t
    color_head(x, "blue")
    if t < x.at(2) - 0.15:
        intro_word(x, "blue")
        turn(x, 1, "#12488F", 690, 672)
        fishbowl(x.f, 1130, 600, 88, t, True)
    else:
        W3 = ["Aferin!", "Bak,", "Maviş", "de", "mavi.", "Blue", "fish,", "mavi", "balık!"]
        w = wt(x, 2, W3)
        k = ease_io(seg(t, x.at(2) - 0.1, x.at(2) + 0.8))
        r = lerp(88, 215, k)
        fishbowl(x.f, lerp(1130, 640, k), lerp(600, 420, k), r, t, True)
        word(c, "blue fish", 1020, 360, 100, "blue", t, w[5], sub=False)
        plate(x, "mavi balık", "#12488F", 450, 48, w[7], 1020)
        for j in range(6):
            a = j * 1.047 + t * 0.8
            twinkle(c, t, 640 + math.cos(a) * 270, 420 + math.sin(a) * 240, 20, "#FFF3A0", j)
    plate(x, "BLUE = mavi", "#12488F", 100, 54, x.at(2))
s3 = scene(L3, f3, gaps=[0.5, 2.6, 0.5], lead=0.6, tail=1.6, sfx=[(1, "pop"), (2, "chime")], wipe="#6FB8FF")

# =============================================================== 4) soru: hangi balon red
L4 = ["Soru zamanı! Hangi balon red? Parmağınla göster bakalım!", "Evet, bu balon red! Yani kırmızı. Harikasın!"]
def f4(x):
    c, t = x.c, x.t
    room(c, "mor")
    ans = t > x.at(1)
    names = ["balloon_blue", "balloon_red", "balloon_yellow"]
    quiz_cards(x, 0, 1, 3, [360, 660, 960], 400, 135,
               lambda i, cx, cy, r, hl: obj(c, names[i], 0, -22, 0.9, t), 1, None, "Hangi balon red?", "#8E1022", 0)
    pamuk(c, 100, 708, 0.6, t, "laugh" if ans else "think", "up" if ans else "down", x.m)
    tospik(c, 1185, 706, 0.55, t, 0.0, "happy", True)
    if ans:
        word(c, "red!", 660, 630, 100, "red", t, x.at(1) + 0.3, sub=False)
s4 = scene(L4, f4, gaps=[3.2, 0.6], tail=1.0, sfx=[(1, "chime")], wipe="#9B8CFF")

# ---- yellow
L5 = ["Şimdi sıra yellow renginde. Yellow, sarı demek.", "Haydi, sen de söyle: yellow!", "Harika! Sarı güneş: yellow sun!", "Sarı muz: yellow banana!"]
def f5(x):
    c, t = x.c, x.t
    color_head(x, "yellow")
    if t < x.at(2) - 0.15:
        intro_word(x, "yellow")
        turn(x, 1, "#8A5600", 690, 672)
        tospik(c, 1140, 705, 0.62, t, 0.0, "happy", True)
    else:
        panel(x, 530, 370, 165, "yellow", "sun", x.at(2), "yellow sun", False)
        panel(x, 1005, 370, 165, "yellow", "banana", x.at(3), "yellow banana", False)
    plate(x, "YELLOW = sarı", "#8A5600", 100, 54, x.at(2))
s5 = scene(L5, f5, gaps=[0.5, 2.6, 1.0, 0.5], lead=0.6, tail=1.6, sfx=[(1, "pop"), (2, "ding"), (3, "ding")], wipe="#FFC928")

# ---- green
L6 = ["Son rengimiz green. Green, yeşil demek.", "Haydi, sen de söyle: green!", "Bravo! Tospik de yeşil. Green turtle, yeşil kaplumbağa!"]
def f6(x):
    c, t = x.c, x.t
    color_head(x, "green")
    if t < x.at(2) - 0.15:
        intro_word(x, "green")
        turn(x, 1, "#0F6B33", 690, 672)
        tospik(c, 1120, 705, 0.75, t, 0.0, "happy", True, shell=GRN)
    else:
        w = wt(x, 2, ["Bravo!", "Tospik", "de", "yeşil.", "Green", "turtle,", "yeşil", "kaplumbağa!"])
        k = ease_io(seg(t, x.at(2) - 0.1, x.at(2) + 0.9))
        lift, sq = hop(t, x.at(2) + 1.0, 40, 0.5, 3)
        tospik(c, lerp(1120, 620, k), lerp(705, 640, k) - lift, lerp(0.75, 1.9, k), t, x.m * 0.0, "happy", True, shell=GRN)
        word(c, "green turtle", 850, 240, 96, "green", t, w[4], sub=False)
        plate(x, "yeşil kaplumbağa", "#0F6B33", 340, 44, w[6], 850)
    plate(x, "GREEN = yeşil", "#0F6B33", 100, 54, x.at(2))
s6 = scene(L6, f6, gaps=[0.5, 2.6, 0.5], lead=0.6, tail=1.6, sfx=[(1, "pop"), (2, "chime")], wipe="#5BD68A")


# =============================================================== 7-8) tahmin oyunu
def guess(x, thing, opts, good, title):
    c, t = x.c, x.t
    room(c, "mor")
    ans = t > x.at(1)
    ell(c, 640, 408, 120, 16, "#000000", .12)
    by = 285 + 10 * math.sin(t * 2.2)
    obj(c, thing, 640, by, 1.45 + (0.07 * math.sin(t * 8) if ans else 0), t)
    fill, dark, tr = COL[opts[good]]
    for i, key in enumerate(opts):
        cx = (330, 950)[i]; hl = ans and i == good
        k = pop(t, x.at(0) + 0.6 + 0.25 * i, 0.45)
        if k <= 0.03: continue
        r = 112 * (1.12 if hl else 1.0) * k
        yy = 520 - (18 * abs(math.sin(t * 6)) if hl else 0)
        ell(c, cx + 6, yy + 10, r, r, "#000000", 0.15)
        ball(c, cx, yy, r, r, COL[key][0])
        if ans and not hl:
            ell(c, cx, yy, r, r, "#FFFFFF", 0.6)
        ui(c, lambda: plate_text(c, key, cx, yy + 16, 50, COL[key][1], k))
    ui(c, lambda: plate_text(c, title, W / 2, 108, 58, "#5B3FA8", pop(t, x.at(0), 0.4)))
    if x.end(0) < t < x.at(1):
        dots(c, t, x.end(0), W / 2, 660, "#7A55C8", 3, 0.8)
    if ans:
        confetti(c, t - x.at(1), (330, 950)[good], 460, seed=11)
        word(c, opts[good] + "!", 640, 640, 92, opts[good], t, x.at(1), sub=False)
    pamuk(c, 100, 708, 0.55, t, "laugh" if ans else "think", "up" if ans else "down", x.m)


L7 = ["Tahmin oyunu! Yaprak ne renk? Red mi, green mi?", "Green! Yaprak yeşil renkte."]
def f7(x): guess(x, "leaf", ["red", "green"], 1, "Yaprak ne renk?")
s7 = scene(L7, f7, gaps=[2.8, 0.5], tail=0.9, sfx=[(1, "chime")], wipe="#9B8CFF")

L8 = ["Peki güneş ne renk? Blue mu, yellow mu?", "Yellow! Güneş sarı renkte."]
def f8(x): guess(x, "sun", ["blue", "yellow"], 1, "Güneş ne renk?")
s8 = scene(L8, f8, gaps=[2.8, 0.5], tail=0.9, sfx=[(1, "chime")], wipe="#FFC928")

# =============================================================== 9) hizli oyun
L9 = ["Şimdi hızlı oyun! Kırmızının İngilizcesi ne?", "Cevap red! Çok güzel.", "Mavinin İngilizcesi ne?", "Cevap blue! Harikasın.",
      "Sarının İngilizcesi ne?", "Cevap yellow! Süpersin.", "Yeşilin İngilizcesi ne?", "Cevap green! Bravo sana."]
def f9(x):
    c, t = x.c, x.t
    i = 0
    for j in range(1, 4):
        if t >= x.at(2 * j) - 0.15: i = j
    key = ORDER[i]; fill, dark, tr = COL[key]
    room(c, "mor")
    q, a = 2 * i, 2 * i + 1
    ans = t > x.at(a)
    t0 = 0.3 if i == 0 else x.at(q) - 0.1
    k = pop(t, t0, 0.5)
    if k > 0.03:
        c.save(); c.translate(640, 370); c.scale(k, k)
        ell(c, 8, 14, 200, 200, "#000000", 0.14)
        ball(c, 0, 0, 200, 200, fill)
        if not ans:
            c.rotate(0.1 * math.sin(t * 5)); text(c, "?", 0, 76, 220, "#FFFFFF", dark, 12)
        c.restore()
    ui(c, lambda: plate_text(c, tr + " = ?" if not ans else tr + " = " + key, W / 2, 110, 60, dark, k))
    if ans:
        word(c, key, 640, 410, 120 if key == "yellow" else 140, key, t, x.at(a), sub=False, pulse=1)
        confetti(c, t - x.at(a), 640, 300, seed=20 + i)
    elif t > x.end(q):
        left = max(0.0, 1 - (t - x.end(q)) / max(0.1, x.at(a) - x.end(q)))
        rrect(c, 420, 628, 440, 34, 17, "#FFFFFF", 0.95)
        rrect(c, 426, 634, max(22, 428 * left), 22, 11, fill)
    # ilerleme yildizlari
    for j in range(4):
        done = t > x.at(2 * j + 1)
        star(c, 1010 + 62 * j, 190, 26 if done else 20, COL[ORDER[j]][0] if done else "#FFFFFF", 0, "#7A55C8", 4)
    pamuk(c, 150, 708, 0.8, t, "laugh" if ans else "think", "up" if ans else "down", x.m)
    tospik(c, 1140, 705, 0.65, t, 0.0, "happy", True)
s9 = scene(L9, f9, gaps=[2.6, 0.9, 2.6, 0.9, 2.6, 0.9, 2.6, 0.9], lead=0.6, tail=0.6,
           sfx=[(1, "chime"), (3, "chime"), (5, "chime"), (7, "chime")], wipe="#FF9CC0")

# =============================================================== 10) renk tekerlemesi
L10 = ["Şimdi renkleri birlikte söyleyelim!", "Red, red, kırmızı elma.", "Blue, blue, mavi balık.", "Yellow, yellow, sarı güneş.", "Green, green, yeşil yaprak."]
THINGS = ["apple", "bluefish", "sun", "leaf"]
def f10(x):
    c, t = x.c, x.t
    outdoor(c, t, "yaz", sun_xy=None, ground=520)
    cur = -1
    for j in range(4):
        if t >= x.at(j + 1) - 0.1: cur = j
    fin = t > x.end(4) + 0.2
    for i, key in enumerate(ORDER):
        fill, dark, tr = COL[key]
        cx = 190 + 300 * i
        k = pop(t, 0.3 + 0.2 * i, 0.5)
        if k <= 0.03: continue
        on = (i == cur and not fin) or fin
        up = 34 * abs(math.sin(t * 6.5)) if on else 0.0
        r = (135 if on else 108) * k
        cy = 340 - up
        ell(c, cx + 6, cy + 12, r, r, "#000000", 0.14)
        ell(c, cx, cy, r, r, "#FFFFFF", 0.97, fill, 16 if on else 9)
        x_f[0] = x.f
        obj(c, THINGS[i], cx, cy, r / 140, t)
        word(c, key, cx, 560, 66 if key == "yellow" else 78, key, t, 0.3 + 0.2 * i, sub=False, pulse=1 if on else 0)
    plate(x, "Birlikte söyleyelim!", "#5B3FA8", 100, 56, 0.3)
    lift, sq = hop(t, x.at(1), 36, 0.6, 14)
    pamuk(c, 640, 716, 0.42, t, "laugh", "up" if cur >= 0 else "wave", x.m, lift, sq)
    if fin: confetti(c, t - x.end(4) - 0.2, 640, 250, seed=31)
s10 = scene(L10, f10, gaps=[0.5, 1.5, 1.5, 1.5, 0.8], lead=0.6, tail=1.6, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop")], wipe="#2EC27E")

# =============================================================== 11) kapanis
L11 = ["Bugün dört renk öğrendik: red, blue, yellow ve green!", "İkinci bölümde İngilizce sayıları öğreneceğiz: one, two, three!", "Görüşürüz! Bye bye!"]
W11 = ["Bugün", "dört", "renk", "öğrendik:", "red,", "blue,", "yellow", "ve", "green!"]
W11b = ["İkinci", "bölümde", "İngilizce", "sayıları", "öğreneceğiz:", "one,", "two,", "three!"]
def f11(x):
    c, t = x.c, x.t
    outdoor(c, t, "gun", sun_xy=None)
    w = wt(x, 0, W11); w2 = wt(x, 1, W11b)
    if t < x.at(1) - 0.2:
        for i, key in enumerate(ORDER):
            t0 = w[(4, 5, 6, 8)[i]] - 0.1
            cx = 220 + 280 * i
            k = pop(t, t0, 0.5)
            if k > 0.03:
                balloon(c, cx, 260 + 10 * math.sin(t * 2 + i), 1.55 * k, COL[key][0], t, True, 0.5)
                word(c, key, cx, 480, 60, key, t, t0, sub=False)
        plate(x, "4 renk öğrendik!", "#5B3FA8", 100, 56, 0.3)
    elif t < x.at(2) - 0.2:
        plate(x, "2. bölüm: Sayılar", "#E0457B", 120, 60, x.at(1) - 0.1)
        for i, (n, en) in enumerate((("1", "one"), ("2", "two"), ("3", "three"))):
            t0 = w2[5 + i] - 0.1
            cx = 340 + 300 * i
            k = pop(t, t0, 0.5)
            if k > 0.03:
                c.save(); c.translate(cx, 320); c.scale(k, k)
                ell(c, 6, 10, 112, 112, "#000000", 0.15)
                ball(c, 0, 0, 112, 112, (RED, BLUE, GRN)[i])
                text(c, n, 0, 48, 140, "#FFFFFF", "#2A1B4A", 6); c.restore()
                ui(c, lambda: plate_text(c, en, cx, 490, 48, "#5B3FA8", k))
    else:
        ui(c, lambda: rainbow_text(c, "Bye bye!", W / 2, 260, 160 * pop(t, x.at(2), 0.5), ["#FF4D6D", "#FF9F1C", "#F5B800", "#22B573", "#2E8BFF", "#9B5DE5"], "#FFFFFF", 16))
        confetti(c, t - x.at(2) - 0.2, 640, 330, seed=41)
    bye = t >= x.at(2) - 0.2
    pamuk(c, 420 if bye else 130, 705, 0.95 if bye else 0.55, t, "laugh", "wave", x.m)
    fishbowl(x.f, 700 if bye else 1050, 630 if bye else 660, 80 if bye else 52, t, True)
    tospik(c, 940 if bye else 1200, 705, 0.85 if bye else 0.45, t, 0.0, "happy", True)
s11 = scene(L11, f11, gaps=[0.8, 0.8, 0.4], lead=0.5, tail=2.2, sfx=[(0, "pop"), (2, "chime")], wipe="#FF8FB1")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
NAME = "20261231_ing1_renkler"
EPISODES = [(NAME, SCENES, 1280, 720, 311)]

# tum satirlar Nika onbelleginde olmali
for _sc in SCENES:
    for _ln in _sc.lines:
        _k = hashlib.md5((kit.VOICE + _ln + "0.92" + "1.0").encode()).hexdigest()
        assert os.path.exists(f"/home/claude/work/tts_cache/{_k}.npy"), _ln


def cover(f):
    c = f.c
    outdoor(c, 1.0, "gun", sun_xy=None)
    for i, key in enumerate(ORDER):
        cx = (600, 760, 920, 1100)[i]; cy = (410, 340, 420, 350)[i]
        balloon(c, cx, cy, 1.9, COL[key][0], 1.0, True, 0.8)
        word(c, key.upper(), (610, 770, 930, 1110)[i], (600, 660, 600, 660)[i], 54, key, 9, 0, sub=False)
    pamuk(c, 250, 712, 1.22, 1.0, "laugh", "wave", 0.6)
    fishbowl(f, 455, 640, 70, 1.0, True)
COVERS = {NAME: cover}
