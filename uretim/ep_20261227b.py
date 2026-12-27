"""27 Aralik - uzun video A2: Sihirli Kelimeler (gunaydin, lutfen, tesekkur ederim, ozur dilerim, afiyet olsun, paylasmak). Ic mekan."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
import obj_nezaket as on

PINK = "#E0457B"; ORG = "#E8890C"; VIO = "#7A55C8"; BLU = "#2E8BFF"; GRN = "#2EA05A"
KEYS = ["gunaydin", "lutfen", "tesekkur", "ozur", "afiyet"]
WORD = {"gunaydin": ("Günaydın!", ORG), "lutfen": ("Lütfen!", VIO), "tesekkur": ("Teşekkür ederim!", PINK),
        "ozur": ("Özür dilerim!", BLU), "afiyet": ("Afiyet olsun!", GRN)}
TXT = {"gunaydin": ["Günaydın"], "lutfen": ["Lütfen"], "tesekkur": ["Teşekkür", "ederim"], "ozur": ["Özür", "dilerim"], "afiyet": ["Afiyet", "olsun"]}


def mouths(x, tl=()):
    """(pamuk_agzi, tospik_agzi): tl'deki cumlelerde Tospik konusur"""
    if any(x.at(i) <= x.t < x.end(i) for i in tl):
        return 0.0, x.m
    return x.m, 0.0


def sihir(c, t, t0, cx, cy, n=10, R=120, seed=0.0):
    k = t - t0
    if k < 0 or k > 1.7:
        return
    for i in range(n):
        a = i * 6.2832 / n + seed
        rr = R * ease_out(clamp(k / .9)) * (.72 + .28 * ((i * 7) % 3) / 2)
        s_ = (1 - k / 1.7) * (14 + 6 * (i % 3))
        twinkle(c, t, cx + math.cos(a) * rr, cy + math.sin(a) * rr * .8, s_, ("#FFF3A0", "#FFFFFF", "#FFC2DA")[i % 3], i)


def bubble(x, s, color, key, cx, cy, t0, tail, size=54, hide=None):
    c, t = x.c, x.t
    k = pop(t, t0, .45)
    if hide is not None:
        k *= 1 - seg(t, hide, hide + .25)
    ic = (lambda cc, ix, iy: on.ikon(cc, key, ix, iy, 44, t)) if key else None
    on.balon_yazi(c, s, cx, cy + 3 * math.sin(t * 3), size, color, k, ic, tail)


def item(c, x, y, k, fn):
    if k > 0.03:
        c.save(); c.translate(x, y); c.scale(k, k); fn(c); c.restore()


# ------------------------------------------------------------ sahneler
# 0) acilis
def f0(x):
    c, t = x.c, x.t
    camera(c, 1.0, W / 2, H / 2)
    on.oda(c, "mutfak", t, sun_k=1.0)
    rrect(c, 70, 66, 1140, 232, 44, "#FFFFFF", .6)
    TITLE = "Sihirli Kelimeler"
    cols = ["#FF4D6D", "#FF9F1C", "#F5B800", "#22B573", "#2E8BFF", "#9B5DE5"]
    size = 92
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    while c.text_extents(TITLE)[4] > 1050:
        size -= 4; c.set_font_size(size)
    total = c.text_extents(TITLE)[4]; x0 = W / 2 - total / 2; n = 0
    for i, ch in enumerate(TITLE):
        if ch == " ":
            continue
        adv = c.text_extents(TITLE[:i])[4]; cw = c.text_extents(ch)[4]
        k = pop(t, .35 + i * .06, .5)
        if k > .02:
            c.save(); c.translate(x0 + adv + cw / 2, 165 + 7 * math.sin(t * 4 + i * .6)); c.scale(k, k)
            text(c, ch, 0, 4, size, "#2A1B4A", a=.18)
            text(c, ch, 0, 0, size, cols[n % 6], "#FFFFFF", 12); c.restore()
        n += 1
    plate_text(c, "Pamuk ve Maviş", W / 2, 268, 40, VIO, pop(t, 1.6, .5))
    lift, sq = hop(t, .9, 80, .6, 2)
    pamuk(c, 280, 692, 1.0, t, "happy", "wave", x.m, lift, sq)
    fishbowl(x.f, 650, 612, 70, t)
    wi = 1 - ease_out(seg(t, .2, 2.2))
    tospik(c, 1010 + 420 * wi, 694, 1.0, t, 0.0, flip=True, walk=t * 9 if wi > .01 else None)
    for i, key in enumerate(KEYS):
        k = pop(t, x.at(1) + .9 + i * .4, .45)
        if k > .03:
            cx_ = 470 + i * 130; cy_ = 420 + 8 * math.sin(t * 2 + i)
            if card(c, cx_, cy_, 54, k, "#FFF7E8", WORD[key][1]):
                c.save(); c.translate(cx_, cy_); c.scale(k, k); on.ikon(c, key, 0, 0, 48, t); c.restore()
s0 = scene(["Merhaba! Ben Pamuk.", "Bugün sihirli kelimeleri öğreneceğiz.", "Bu kelimeleri söyleyince herkes mutlu olur!"], f0, lead=1.3, tail=.8,
           sfx=[(.35, "pop"), (.6, "pop"), (.85, "pop"), (1.6, "ding")], wipe="#FFC93B")

# 1) gunaydin
L1 = ["Sabah oldu ve güneş doğdu.", "Pamuk mutfağa geldi. Tospik de oradaydı.", "Pamuk gülümsedi ve dedi ki:", "Günaydın!",
      "Tospik de gülümsedi: Günaydın, Pamuk!", "Sabah birini görünce günaydın deriz.", "Sen de herkese günaydın de!"]
def f1(x):
    c, t = x.c, x.t
    camera(c, 1.0 + .05 * ease_io(seg(t, 0, x.dur)), 640, 420)
    on.oda(c, "mutfak", t, sun_k=seg(t, .3, 4.2))
    wk = ease_out(seg(t, .5, 3.4)); px = lerp(-140, 400, wk)
    mp, mt = mouths(x, (4,))
    arms = "wave" if x.at(3) <= t < x.end(3) + .6 else ("up" if t >= x.at(6) else "down")
    tospik(c, 930, 692, 1.0, t, mt, flip=True)
    pamuk(c, px, 692, 1.0, t, "happy", arms, mp, walk=t * 9 if wk < .985 else None)
    sihir(c, t, x.at(3), 470, 520, seed=.3)
    sihir(c, t, x.at(4), 860, 560, seed=1.1)
    bubble(x, "Günaydın!", ORG, "gunaydin", 450, 250, x.at(3) + .05, (-50, 74), 56)
    bubble(x, "Günaydın!", ORG, "gunaydin", 960, 410, x.at(4) + .05, (-80, 108), 50)
s1 = scene(L1, f1, gaps=[.5, .5, .45, .75, .5, .45, .45], tail=1.0, sfx=[(3, "chime"), (4, "chime")], wipe="#FFC93B")

# 2) lutfen
L2 = ["Sonra Pamuk oyun odasına gitti.", "Tospik'in yanında renkli bir top vardı.", "Pamuk topla oynamak istedi. Ama almadı, nazikçe sordu:",
      "Tospik, topu bana verir misin, lütfen?", "Bir şey isterken lütfen deriz. Çok nazik bir kelimedir."]
def f2(x):
    c, t = x.c, x.t
    camera(c, 1.0 + .05 * ease_io(seg(t, 0, x.dur)), 640, 420)
    on.oda(c, "oyun", t)
    wk = ease_out(seg(t, .4, 3.0)); px = lerp(-140, 440, wk)
    shadow(c, 860, 696, 52, .22)
    on.top(c, 860, 640, 56, 0)
    tospik(c, 1070, 694, 1.0, t, 0.0, flip=True)
    asking = t >= x.at(3)
    arms = "hold" if asking else ("point_r" if t >= x.at(2) else "down")
    pamuk(c, px, 692, 1.0, t, "happy" if (asking or t < x.at(2)) else "think", arms, x.m, walk=t * 9 if wk < .985 else None,
          look=(8, 0) if x.at(1) <= t < x.at(3) else (0, 0))
    sihir(c, t, x.at(3), 520, 520, seed=.5)
    bubble(x, "Lütfen!", VIO, "lutfen", 480, 245, x.at(3) + .05, (-40, 78), 60)
s2 = scene(L2, f2, gaps=[.5, .6, .7, .7, .45], tail=1.1, sfx=[(1, "pop"), (3, "chime")], wipe="#9BD0FF")

# 3) tesekkur ederim / rica ederim
L3 = ["Tospik gülümsedi ve topu Pamuk'a yuvarladı.", "Pamuk topu tuttu ve çok sevindi.", "Hemen dedi ki: Teşekkür ederim!", "Tospik de dedi ki: Rica ederim!",
      "Biri bize bir şey verince teşekkür ederim deriz."]
def f3(x):
    c, t = x.c, x.t
    camera(c, 1.0 + .05 * ease_io(seg(t, 0, x.dur)), 640, 420)
    on.oda(c, "oyun", t)
    t0 = x.at(0) + .7
    rk = ease_io(seg(t, t0, t0 + 1.5))
    t1 = x.at(1) + .3
    ck = ease_out(seg(t, t1, t1 + .5))
    px = 440
    bx = lerp(860, 580, rk); by = 640
    if t >= t1:
        bx = lerp(580, px, ck); by = lerp(640, 604, ck) - 40 * math.sin(ck * math.pi)
    tk = 1070 - 26 * math.sin(math.pi * seg(t, t0 - .3, t0 + .5))
    mp, mt = mouths(x, (3,))
    shadow(c, bx, 696, 50 * (1 - .4 * ck), .22)
    tospik(c, tk, 694, 1.0, t, mt, flip=True)
    pamuk(c, px, 692, 1.0, t, "happy", "hold" if t >= t1 else "down", mp)
    on.top(c, bx, by, 56 if t < t1 else lerp(56, 50, ck), (bx - 860) / 56.0)
    sihir(c, t, x.at(2), 480, 520, seed=.2)
    bubble(x, "Teşekkür ederim!", PINK, "tesekkur", 520, 240, x.at(2) + .05, (-60, 80), 50)
    bubble(x, "Rica ederim!", GRN, None, 985, 430, x.at(3) + .05, (-20, 112), 50)
s3 = scene(L3, f3, gaps=[.6, .5, .7, .7, .45], tail=1.1, sfx=[(2, "chime"), (3, "pop")], wipe="#FF9CC0")

# 4) ozur dilerim
L4 = ["Pamuk ve Tospik blokla yüksek bir kule yaptı.", "Sonra Pamuk heyecanla koştu.", "Ve kuleye yanlışlıkla çarptı. Bloklar yere düştü!",
      "Pamuk çok üzüldü ve hemen dedi ki:", "Özür dilerim, yanlışlıkla oldu!", "Tospik gülümsedi: Sorun değil, hadi birlikte yapalım!",
      "Yanlış yapınca özür dileriz. Özür dilemek çok güzeldir."]
def f4(x):
    c, t = x.c, x.t
    camera(c, 1.0 + .04 * ease_io(seg(t, 0, x.dur)), 640, 420)
    on.oda(c, "oyun", t)
    nb = int(clamp((t - .3) / .5 + 1, 0, 5))
    th = x.at(2) + .55
    tr = x.at(5) + 1.0
    fall = ease_out(seg(t, th, th + 1.0)) * (1 - ease_io(seg(t, tr, tr + 1.7)))
    runk = ease_io(seg(t, x.at(1) + .1, th))
    px = lerp(250, 530, runk)
    running = x.at(1) + .1 < t < th
    if nb > 0:
        on.bloklar(c, 660, 672, 1.0, nb, fall, t)
    mood = "laugh" if t >= tr + 1.2 else ("sad" if t >= x.at(3) else ("surprise" if t >= th else "happy"))
    arms = "up" if t >= tr + 1.2 else ("hold" if x.at(4) <= t < x.end(4) + .4 else "down")
    mp, mt = mouths(x, (5,))
    hl, hs = hop(t, tr + 1.3, 40, .45, 2)
    c.save(); c.translate(0, -hl); tospik(c, 1130, 694, 1.0, t, mt, flip=True); c.restore()
    pamuk(c, px, 692, 1.0, t, mood, arms, mp, walk=t * 14 if running else None)
    if t >= tr and t < tr + 2.0:
        sihir(c, t, tr, 660, 520, n=12, R=170, seed=.4)
    bubble(x, "Özür dilerim!", BLU, "ozur", 500, 250, x.at(4) + .05, (30, 68), 54, hide=tr)
s4 = scene(L4, f4, gaps=[.55, .45, .7, .55, .8, .6, .45], tail=1.1, sfx=[(.5, "pop"), (.9, "pop"), (1.3, "pop"), (1.7, "pop"), (2.1, "pop"), (2, "boing"), (4, "chime"), (5, "ding")], wipe="#8FD0FF")

# 5) afiyet olsun
L5 = ["Sonra kahvaltı vakti geldi.", "Masada elma, çilek, marul ve portakal suyu vardı.", "Pamuk güldü ve dedi ki: Afiyet olsun!",
      "Tospik de dedi ki: Sana da afiyet olsun!", "Yemeğe başlarken afiyet olsun deriz. Birlikte yemek çok güzeldir."]
def f5(x):
    c, t = x.c, x.t
    camera(c, 1.14 + .08 * ease_io(seg(t, 0, x.dur)), 640, 560)
    on.oda(c, "mutfak", t, sun_k=1.0)
    YB = 606
    mp, mt = mouths(x, (3,))
    pamuk(c, 390, 680, 1.0, t, "happy", "up" if x.at(2) <= t < x.end(2) + 1.0 else "belly", mp)
    on.masa(c, 570, "#FFE3EC", "#FFB3CE")
    k1 = pop(t, x.at(1) + .2, .45); k2 = pop(t, x.at(1) + .8, .45); k3 = pop(t, x.at(1) + 1.4, .45); k4 = pop(t, x.at(1) + 2.0, .45)
    kit.plate(c, 530, YB, .6); kit.plate(c, 830, YB, .5)
    item(c, 498, YB - 30, k1, lambda cc: kit.apple(cc, 0, 0, .4)); item(c, 568, YB - 20, k2, lambda cc: kit.strawberry(cc, 0, 0, .34))
    item(c, 810, YB - 22, k3, lambda cc: kit.leaf(cc, 0, 0, 1.0, "#2EAD4B", -.3)); item(c, 855, YB - 18, k3, lambda cc: kit.leaf(cc, 0, 0, .9, "#43C25A", .4))
    fl = ease_io(seg(t, x.at(1) + 1.6, x.at(1) + 3.2))
    item(c, 330, YB + 14, k4, lambda cc: kit.juice_glass(cc, 0, 0, .72, .1 + .9 * fl))
    item(c, 1065, YB + 14, k4, lambda cc: kit.juice_glass(cc, 0, 0, .72, .1 + .9 * fl))
    tospik(c, 985, YB - 2, .7, t, mt, flip=True)
    fishbowl(x.f, 690, YB - 50, 50, t)
    sihir(c, t, x.at(2), 450, 470, seed=.2)
    sihir(c, t, x.at(3), 930, 520, seed=.9)
    bubble(x, "Afiyet olsun!", GRN, "afiyet", 770, 392, x.at(2) + .05, (-340, 112), 50, hide=x.at(3) - .1)
    bubble(x, "Afiyet olsun!", GRN, None, 880, 420, x.at(3) + .05, (50, 84), 42)
s5 = scene(L5, f5, gaps=[.6, .8, .7, .7, .45], tail=1.2, sfx=[(1, "pop"), (2, "chime"), (3, "chime")], wipe="#9BE475")

# 6) paylasmak
L6 = ["Pamuk'un dört tane kurabiyesi vardı.", "Tospik de bir kurabiye istiyordu.", "Pamuk dedi ki: Gel, kurabiyelerimi seninle paylaşalım!", "Bir.", "İki.",
      "Şimdi Pamuk'ta iki, Tospik'te de iki kurabiye var.", "Paylaşınca herkes mutlu olur. Paylaşmak çok güzeldir!"]
CK = [(-56, -7), (-19, -11), (19, -11), (56, -7)]
def f6(x):
    c, t = x.c, x.t
    camera(c, 1.12 + .07 * ease_io(seg(t, 0, x.dur)), 640, 560)
    on.oda(c, "salon", t)
    YB = 616; CS = .26
    mp, mt = mouths(x, (1,))
    arm = "point_r" if x.at(2) <= t < x.end(2) + .3 else ("up" if t >= x.at(6) else "down")
    pamuk(c, 260, 680, 1.0, t, "laugh" if t >= x.at(5) else "happy", arm, mp)
    on.masa(c, 580, "#FFF2B8", "#FFD97A")
    kit.plate(c, 460, YB, .7); kit.plate(c, 740, YB, .7)
    n_a = 4; n_b = 0; fl = []
    for j in range(2):
        s0_ = x.at(3 + j) - .1; k = seg(t, s0_, s0_ + 1.0)
        if k > 0:
            n_a -= 1
            if k >= 1: n_b += 1
            else: fl.append((j, k))
    for i in range(4):
        sent = (i == 3 and t >= x.at(3) - .1) or (i == 2 and t >= x.at(4) - .1)
        if not sent:
            kit.cookie(c, 460 + CK[i][0], YB + CK[i][1], CS)
    for j in range(n_b):
        kit.cookie(c, 740 + CK[1 + j][0], YB + CK[1 + j][1], CS)
    for j, k in fl:
        sx_, sy_ = 460 + CK[3 - j][0], YB + CK[3 - j][1]
        ex_, ey_ = 740 + CK[1 + j][0], YB + CK[1 + j][1]
        px_, py_ = fly(k, (sx_, sy_), (ex_, ey_), 140)
        kit.cookie(c, px_, py_, CS + .03 * math.sin(k * math.pi))
    tospik(c, 990, YB - 2, .8, t, mt, flip=True)
    if t >= x.at(0) + .6:
        plate_text(c, str(n_a), 460, 490, 76, PINK, pop(t, x.at(0) + .6, .4))
    if t >= x.at(3):
        plate_text(c, str(n_b), 740, 490, 76, GRN, pop(t, x.at(3) + .6, .4))
    if t >= x.at(5):
        confetti(c, t - x.at(5), 640, 400, seed=62)
    if t >= x.at(6):
        for i in range(5):
            kit.heart(c, 360 + i * 140, 280 - ((t * 30 + i * 25) % 50), .22, "#FF6B8B")
s6 = scene(L6, f6, gaps=[.5, .5, .7, .5, .5, .7, .4], tail=1.2, sfx=[(3, "pop"), (4, "pop"), (5, "chime")], wipe="#FFD97A")

# 7) quiz
L7 = ["Soru zamanı! Biri sana oyuncak verdi. Ne dersin?", "Evet! Teşekkür ederim, deriz.", "Peki, yanlışlıkla birine çarptın. Ne dersin?", "Doğru! Özür dilerim, deriz.",
      "Bir şey istiyorsun. Nazikçe ne dersin?", "Aferin! Lütfen, deriz."]
QZ = [(0, 1, ["lutfen", "tesekkur", "ozur"], 1, "Oyuncak verdi!"), (2, 3, ["gunaydin", "afiyet", "ozur"], 2, "Yanlışlıkla çarptın!"),
      (4, 5, ["lutfen", "gunaydin", "afiyet"], 0, "Bir şey istiyorsun!")]
def kart(c, key, r, t):
    on.ikon(c, key, 0, -r * .26, r * .66, t)
    ln = TXT[key]; col_ = WORD[key][1]
    if len(ln) == 1:
        text(c, ln[0], 0, r * .66, 38, col_)
    else:
        text(c, ln[0], 0, r * .50, 36, col_); text(c, ln[1], 0, r * .50 + 40, 36, col_)
def f7(x):
    c, t = x.c, x.t
    on.oda(c, "salon", t)
    rrect(c, 0, 0, W, H, 0, "#FFFFFF", .42)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QZ[g]
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 395, 150, lambda i, cx, cy, r, hl: kart(c, keys[i], r, t), good, None, ttl, VIO, 0)
    pamuk(c, 110, 705, .5, t, "happy", "up" if t > x.at(ai) else "down", x.m)
s7 = scene(L7, f7, gaps=[.55, 1.9, .7, 1.9, .7, 1.9], tail=1.0, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#B58CFF")

# 8) sarki
L8 = ["Haydi, sihirli kelime şarkısını söyleyelim!", "Sabah olunca günaydın, günaydın!", "Bir şey isteyince lütfen, lütfen!", "Biri verince teşekkür ederim, teşekkür ederim!",
      "Yanlış yapınca özür dilerim, özür dilerim!", "Sofraya otururken afiyet olsun, afiyet olsun!"]
def bg_sahne(c, t):
    def b(cc):
        lin(cc, 0, 0, 0, 570, [(0, "#5B3A99"), (.6, "#A57BDB"), (1, "#E3C6FF")]); cc.rectangle(0, 0, W, 570); cc.fill()
        rng = random.Random(7)
        for i in range(40):
            poly(cc, kit.star_pts(rng.random() * W, rng.random() * 330, 6 + rng.random() * 8, rng.random() * 3), ("#FFFFFF", "#FFE680", "#FFC2DA")[i % 3], .6)
        lin(cc, 0, 560, 0, H, [(0, "#E7B070"), (1, "#B67536")]); cc.rectangle(0, 560, W, H - 560); cc.fill()
        for k in range(0, 14):
            col(cc, "#8A5424", .35); cc.set_line_width(3); cc.new_path(); cc.move_to(k * 100, 560); cc.line_to(k * 100 - 60, H); cc.stroke()
        rrect(cc, -10, 552, W + 20, 16, 0, "#FFFFFF", .5)
    layer(c, "n27_sahne", b)
    for i, (sx, cl) in enumerate(((330, "#FFE9A8"), (640, "#FFFFFF"), (950, "#FFC2DA"))):
        poly(c, [(sx - 30, -10), (sx + 30, -10), (sx + 220, 600), (sx - 220, 600)], cl, .09 + .05 * math.sin(t * 1.5 + i * 2))
    on.perde(c, .85)
def f8(x):
    c, t = x.c, x.t
    bg_sahne(c, t)
    cur = 0
    for j in range(1, 6):
        if t >= x.at(j): cur = j
    for i, key in enumerate(KEYS):
        isc = cur == i + 1
        r_ = 70 * (1.2 + .06 * abs(math.sin(t * 8)) if isc else 1.0)
        cy_ = 270 - (14 * abs(math.sin(t * 6)) if isc else 0)
        if card(c, 300 + i * 170, cy_, r_, pop(t, x.at(0) + .5 + i * .25, .45), "#FFF7E8", WORD[key][1] if isc else "#FFB800"):
            on.ikon(c, key, 300 + i * 170, cy_, r_ * .9, t)
        if isc:
            for j in range(4):
                a = t * 1.6 + j * 1.57
                twinkle(c, t, 300 + i * 170 + math.cos(a) * (r_ + 30), cy_ + math.sin(a) * (r_ + 28), 16, ph=j)
    if cur:
        plate_text(c, WORD[KEYS[cur - 1]][0], 640, 118, 62, WORD[KEYS[cur - 1]][1], pop(t, x.at(cur), .35))
    else:
        plate_text(c, "Sihirli Kelime Şarkısı", 640, 118, 54, VIO, pop(t, .4, .4))
    fishbowl(x.f, 250, 640, 52, t)
    tospik(c, 1040, 700, .8, t, 0.0, flip=True)
    lift, sq = hop(t, x.at(cur) + .15, 45, .45, 4) if cur else (0, 0)
    pamuk(c, 640, 706, .8, t, "laugh" if cur else "happy", "up" if cur else "wave", x.m, lift, sq, tilt=.05 * math.sin(t * 5) if cur else 0)
    if cur:
        for k in range(3):
            q = (t * .7 + k / 3) % 1
            text(c, "♪♫"[k % 2], 520 + k * 120, 470 - 90 * q, 48, "#FFE066", "#7A4B22", 3, a=1 - q)
s8 = scene(L8, f8, gaps=[.8, .55, .55, .6, .6, .6], tail=1.5, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing"), (5, "boing")], wipe="#C084FC")

# 9) kapanis
L9 = ["Bugün beş sihirli kelime öğrendik.", "Günaydın, lütfen, teşekkür ederim, özür dilerim ve afiyet olsun.", "Güzel kelimeler herkesi mutlu eder. Hoşça kal!"]
def f9(x):
    c, t = x.c, x.t
    camera(c, 1.0 + .05 * ease_io(seg(t, 0, x.dur)), W / 2, H * .6)
    on.oda(c, "salon", t)
    for i in range(7):
        kit.heart(c, 250 + i * 130, 330 + 20 * math.sin(t * 2 + i), .4 * pop(t, .5 + i * .12), ("#FF6B8B", "#FF9F1C", "#2EC27E", "#2E9BFF")[i % 4])
    lift, sq = hop(t, x.at(2), 40, .55, 3)
    fishbowl(x.f, 270, 625, 66, t)
    pamuk(c, 560, 690, 1.0, t, "happy", "wave", x.m, lift, sq)
    tospik(c, 930, 690, .95, t, 0.0, flip=True)
    for i, key in enumerate(KEYS):
        k = pop(t, x.at(1) + .5 + i * .85, .45)
        if k > .03:
            cx_ = 360 + i * 140; cy_ = 208 + 6 * math.sin(t * 2 + i)
            if card(c, cx_, cy_, 44, k, "#FFF7E8", WORD[key][1]):
                c.save(); c.translate(cx_, cy_); c.scale(k, k); on.ikon(c, key, 0, 0, 40, t); c.restore()
    c.identity_matrix(); plate_text(c, "Görüşürüz!", W / 2, 110, 76, PINK, pop(t, .4))
s9 = scene(L9, f9, lead=.6, tail=1.8, sfx=[(.4, "ding")], wipe="#FF9CC0")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
EPISODES = [("20261227_u2_nezaket", SCENES, 1280, 720, 72)]

def cover(f):
    c = f.c; t = 1.0
    on.oda(c, "salon", t)
    pamuk(c, 240, 722, 1.2, t, "laugh", "wave", 0.0)
    tospik(c, 1110, 706, 1.15, t, 0.0, flip=True)
    for key, cx, cy, r in (("gunaydin", 470, 575, 80), ("afiyet", 860, 575, 80), ("tesekkur", 665, 455, 108)):
        card(c, cx, cy, r, 1.0, "#FFF7E8", WORD[key][1]); on.ikon(c, key, cx, cy, r * .9, t)
    for i in range(7):
        twinkle(c, t + i, 380 + i * 90, 300 + 30 * math.sin(i * 2.3), 18, ("#FFF3A0", "#FFFFFF", "#FFC2DA")[i % 3], i)
COVERS = {"20261227_u2_nezaket": cover}
