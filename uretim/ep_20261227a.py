"""27 Aralik - uzun video A1: Bahcedeki Bocekler (kelebek, ugur bocegi, ari, karinca, salyangoz). Yakin plan + buyutec dili."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
import obj_bocek as ob

GREEN = "#2E9E4B"

# ------------------------------------------------------------ arka planlar
def bokeh(cc, seed, n, cols, ymax=H, rmin=14, rmax=60, a=.28):
    rng = random.Random(seed)
    for i in range(n):
        r_ = rmin + rng.random() * (rmax - rmin)
        ell(cc, rng.random() * W, rng.random() * ymax, r_, r_, cols[i % len(cols)], a)

def bg_yaprak(c, t):
    def b(cc):
        lin(cc, 0, 0, 0, H, [(0, "#C9EE96"), (1, "#4FB35A")]); cc.rectangle(0, 0, W, H); cc.fill()
        bokeh(cc, 3, 26, ["#FFFFFF", "#FFF3A0", "#E7FFC9", "#FFD1E3"], 520)
        ob.yaprak(cc, -80, 560, 1500, 250, -0.16, "#8FE06A", "#3E9E48")
        rng = random.Random(8)
        for i in range(16):
            ob.damla(cc, 200 + rng.random() * 900, 380 + rng.random() * 230, 8 + rng.random() * 10)
    layer(c, "a27_yaprak", b)
    for i in range(5):
        a = 0.10 + 0.08 * math.sin(t * 0.9 + i * 1.7)
        poly(c, [(150 + i * 260, -10), (230 + i * 260, -10), (420 + i * 260, 720), (260 + i * 260, 720)], "#FFFFFF", a)

def bg_cicek(c, t):
    def b(cc):
        lin(cc, 0, 0, 0, H, [(0, "#BFE8FF"), (0.62, "#FFF4D2"), (1, "#9BE475")]); cc.rectangle(0, 0, W, H); cc.fill()
        bokeh(cc, 5, 14, ["#FFFFFF", "#FFF3A0"], 400, 18, 50, .3)
        cc.new_path(); cc.move_to(-10, H)
        for xx in range(-10, W + 30, 14):
            cc.line_to(xx, 600 + 22 * math.sin(xx * .006 + 1) + 8 * math.sin(xx * .02))
        cc.line_to(W + 10, H); cc.close_path(); lin(cc, 0, 580, 0, H, [(0, "#8EDB6A"), (1, "#4DAF4A")]); cc.fill()
    layer(c, "a27_cicek", b)
    for i, (fx, fy, r_, pc) in enumerate(((210, 400, 92, "#FF7BAC"), (500, 340, 108, "#B58CFF"), (780, 420, 92, "#FF9F43"))):
        ob.cicek_buyuk(c, fx, fy, r_, pc, t=t, stem=380, ph=i * 1.7)

def bg_toprak(c, t):
    def b(cc):
        lin(cc, 0, 0, 0, 400, [(0, "#9ADBFF"), (1, "#EAF8FF")]); cc.rectangle(0, 0, W, 400); cc.fill()
        cc.new_path(); cc.move_to(-10, 400)
        for xx in range(-10, W + 30, 12):
            cc.line_to(xx, 330 + 26 * math.sin(xx * .0065 + .6))
        cc.line_to(W + 10, 400); cc.close_path(); lin(cc, 0, 300, 0, 400, [(0, "#B9E6B0"), (1, "#8FD377")]); cc.fill()
        lin(cc, 0, 392, 0, H, [(0, "#A56E3F"), (1, "#5E3A1F")]); cc.rectangle(0, 392, W, H - 392); cc.fill()
        lin(cc, 0, 372, 0, 440, [(0, "#6FCF52"), (1, "#3FA443")]); cc.rectangle(0, 372, W, 62); cc.fill()
        rng = random.Random(4)
        for i in range(70):
            gx = rng.random() * W; hh = 14 + rng.random() * 18
            ob.curve(cc, [(gx, 380), (gx - 3, 380 - hh * .5), (gx + 2, 380 - hh * .8), (gx + 6, 380 - hh)], "#2F8F3A", 4, .85)
        ob.curve(cc, [(-20, 540), (240, 590), (520, 500), (820, 570)], "#3E2412", 48)
        ob.curve(cc, [(820, 570), (1010, 600), (1180, 540), (1310, 600)], "#3E2412", 48)
        ell(cc, 820, 570, 70, 46, "#3E2412")
        for px, py, r_ in ((120, 650, 22), (330, 690, 16), (600, 660, 26), (930, 690, 18), (1120, 650, 24), (460, 470, 14), (1010, 480, 12)):
            ell(cc, px, py, r_, r_ * .75, "#B8956A"); ell(cc, px - r_ * .3, py - r_ * .3, r_ * .35, r_ * .22, "#FFFFFF", .35)
    layer(c, "a27_toprak", b)
    for i, (cy, s_, v) in enumerate(((90, .9, 9), (170, .6, 6))):
        kit.cloud(c, (i * 520 + 200 + t * v) % (W + 340) - 170, cy, s_, .9)

def rainbow(c, cx, cy, r0, a):
    for i, cl in enumerate(("#FF5E6C", "#FFA23E", "#FFE066", "#5FD068", "#4DA3FF", "#9B6BFF")):
        col(c, cl, a); c.set_line_width(16); c.new_sub_path(); c.arc(cx, cy, r0 - i * 16, math.pi, 2 * math.pi); c.stroke()

def bg_yagmur(c, t, dur):
    def b(cc):
        lin(cc, 0, 0, 0, H, [(0, "#AFCBE8"), (1, "#EAF5FF")]); cc.rectangle(0, 0, W, H); cc.fill()
        cc.new_path(); cc.move_to(-10, H)
        for xx in range(-10, W + 30, 12):
            cc.line_to(xx, 470 + 34 * math.sin(xx * .005 + 1.2))
        cc.line_to(W + 10, H); cc.close_path(); lin(cc, 0, 430, 0, H, [(0, "#8DDC72"), (1, "#3FA443")]); cc.fill()
    layer(c, "a27_yagmur", b)
    rainbow(c, 880, 540, 500, 0.62 * ease_io(seg(t, 4.0, 9.0)))
    for i in range(3):
        kit.cloud(c, (i * 470 + 100 + t * 5) % (W + 340) - 170, 80 + i * 40, .9 - i * .15, .8)
    # hafif yagmur: ilk saniyelerde
    ra = max(0.0, 1 - t / 7.0)
    if ra > 0.02:
        for i in range(16):
            xx = (i * 83 + 40) % W; yy = ((t * 280 + i * 197) % (H + 80)) - 40
            kit.raindrop(c, xx, yy, 0.7, "#6FC0FF", .75 * ra)
    # kutuk
    rrect(c, -40, 536, W + 80, 72, 36, "#8A5A32", 1, "#5E3A1C", 4)
    rrect(c, -40, 530, W + 80, 26, 13, "#6FCF52")
    for i in range(9):
        ell(c, 60 + i * 150, 600, 22, 8, "#6A4220", .35)

def peek(x, side="L", mood="happy", arms="down", look=(0, 0), s=0.92, lens=1.0):
    c, t = x.c, x.t
    px = 175 if side == "L" else 1105
    c.save(); c.identity_matrix()
    pamuk(c, px, 815, s, t, mood, arms, x.m, shade=False, look=look)
    if lens > 0.03:
        ob.buyutec(c, px + (120 if side == "L" else -120), 590, 54, 0.9 if side == "L" else -0.9, lens)
    c.restore()

# ------------------------------------------------------------ sahneler
s0 = title_scene("Bahçedeki Böcekler", "Pamuk ve Maviş", ["Merhaba! Ben Pamuk.", "Bugün bahçedeki küçük böcekleri tanıyacağız.", "Büyüteçlerimizi alalım, haydi keşfe çıkalım!"], "bahar", GREEN)

# 1) bahce
L1 = ["Bak, bahçe ne kadar güzel!", "Çiçekler, yapraklar ve minik böcekler var.", "Büyüteçle dikkatli bakarsak onları görebiliriz."]
def f1(x):
    c, t = x.c, x.t
    z = 1.0 + 0.30 * ease_io(seg(t, x.at(2) + 0.2, x.end(2) + 1.2))
    camera(c, z, 760, 520)
    outdoor(c, t, "bahar", ground=470)
    flowers(c, t, ((90, 668, "#FF6B8B"), (190, 702, "#FFFFFF"), (870, 700, "#FF6B8B"), (990, 672, "#C084FC"), (1100, 704, "#FFD93B"), (1200, 668, "#FF9F43")), 1.35)
    k1 = pop(t, x.at(1) + 0.5, .5)
    if k1 > .03:
        ob.kelebek(c, 360 + 40 * math.sin(t * .8), 300 + 20 * math.sin(t * 1.3), .5 * k1, t, "#FF8FC0")
        ob.ari(c, 1040 + 30 * math.sin(t * 1.1), 310 + 18 * math.sin(t * 1.7), .42 * k1, t)
        ob.ugur(c, 1000, 600, .4 * k1, t)
    lift, sq = hop(t, x.at(0) + .3, 50, .5, 2)
    looking = t > x.at(2)
    pamuk(c, 520, 660, 1.2, t, "happy", "hold" if looking else ("wave" if t < x.end(0) else "down"), x.m, lift, sq,
          look=(6 * math.sin(t * 1.2), 0))
    if looking:
        ob.buyutec(c, 640, 474 - lift, 62, 0.75, pop(t, x.at(2) + .1, .4))
s1 = scene(L1, f1, gaps=[.5, .6, .8], tail=1.4, sfx=[(1, "pop")], wipe="#8FD96B")

# 2) kelebek
L2 = ["Bak, bir kelebek! Ne kadar renkli kanatları var.", "Kelebekler uçar ve çiçeklere konar.", "Şimdi bahçedeki kelebekleri sayalım.", "Bir.", "İki.", "Üç.", "Dört.", "Dört kelebek var!"]
KB = [(300, 410, "#FF8FC0"), (570, 380, "#5CA8FF"), (850, 430, "#FFA23E"), (1080, 380, "#B58CFF")]
def f2(x):
    c, t = x.c, x.t
    z = 1.0 + 0.12 * ease_io(seg(t, 0, 3))
    camera(c, z, 640, 380)
    outdoor(c, t, "yaz", ground=520, sun_xy=(1130, 110))
    flowers(c, t, ((110, 690, "#FF6B8B"), (260, 700, "#FFFFFF"), (520, 704, "#C084FC"), (760, 698, "#FFD93B"), (990, 700, "#FF6B8B"), (1160, 690, "#FFFFFF")), 1.7)
    u = ease_io(seg(t, x.at(2), x.at(3)))
    mx = lerp(640, KB[0][0], u) + 36 * math.sin(t * .9) * (1 - u); my = lerp(400, KB[0][1], u) + 24 * math.sin(t * 1.4) * (1 - u)
    ob.kelebek(c, mx + 14 * math.sin(t * 1.9) * u, my + 8 * math.sin(t * 2.7) * u, lerp(1.55, 1.1, u), t, KB[0][2], flap=1.0)
    for i in range(1, 4):
        k = pop(t, x.at(3 + i) - .15, .5)
        if k > .03:
            bx, by, cl = KB[i]
            ob.kelebek(c, bx + 26 * math.sin(t * .8 + i), by + 16 * math.sin(t * 1.3 + i * 2), 1.1 * k, t, cl, flap=1.0, ph=i)
    for i in range(4):
        st = x.at(3 + i)
        if t >= st:
            bx, by, cl = KB[i]
            plate_text(c, str(i + 1), bx, by - 105, 62, "#7A55C8", pop(t, st, .35))
    fin = x.at(7)
    if t >= fin:
        plate_text(c, "4", 640, 640, 120, "#7A55C8", pop(t, fin, .45))
        confetti(c, t - fin, 640, 520, seed=27)
    tag(x, 0, "Kelebek", "#D6337C", 76, 100)
    peek(x, "L", "happy", "down", (5, -3))
s2 = scene(L2, f2, gaps=[.6, .6, .7, .55, .55, .55, .55, .5], tail=1.3, sfx=[(3, "pop"), (4, "pop"), (5, "pop"), (6, "pop"), (7, "chime")], wipe="#FF9CC0")

# 3) ugur bocegi
L3 = ["Bu da uğur böceği.", "Kırmızı kanatları ve siyah benekleri var.", "Benekleri birlikte sayalım!", "Bir.", "İki.", "Üç.", "Dört.", "Beş.", "Altı.", "Yedi.", "Yedi benekli uğur böceği!"]
def f3(x):
    c, t = x.c, x.t
    zc = ease_io(seg(t, x.at(2) - .2, x.at(3)))
    camera(c, 1.0 + 0.22 * zc, 700, 430)
    bg_yaprak(c, t)
    wk = ease_io(seg(t, .2, x.end(0) + .2))
    lx = lerp(250, 700, wk); ly = lerp(520, 430, wk) + 3 * math.sin(t * 8) * (1 - wk)
    turn = (math.pi / 2) * (1 - ease_io(seg(t, x.end(0) - .6, x.end(0) + .6)))
    walking = (t * 9) if (wk < 1 and t < x.end(0) + .6) else None
    S = 1.9
    ob.ugur(c, lx, ly, S, t, 0.0, 7, walk=walking, rot=turn)
    # beneklerin vurgusu
    for i in range(7):
        st = x.at(3 + i)
        if t >= st and t < st + .9:
            px, py = ob.SPOTS[i]
            k = seg(t, st, st + .9)
            r_ = (24 + 16 * math.sin(k * math.pi)) * 1.0
            sx_, sy_ = lx + px * S, ly + py * S
            col(c, "#FFFFFF", .9 * (1 - k * .5)); c.set_line_width(7); c.new_sub_path(); c.arc(sx_, sy_, r_ * 1.5, 0, 6.29); c.stroke()
            twinkle(c, t, sx_ + 36, sy_ - 36, 20, "#FFF3A0", i)
    n = sum(1 for i in range(7) if t >= x.at(3 + i))
    if n:
        plate_text(c, str(n), 1080, 290, 110, "#D62839", pop(t, x.at(2 + n), .35))
    if t >= x.at(10):
        confetti(c, t - x.at(10), 700, 330, seed=71)
    tag(x, 0, "Uğur Böceği", "#D62839", 76, 100)
    peek(x, "L", "happy", "down", (6, -2))
s3 = scene(L3, f3, gaps=[.6, .7, .6, .55, .55, .55, .55, .55, .55, .55, .5], tail=1.3, sfx=[(i, "pop") for i in range(3, 10)] + [(10, "chime")], wipe="#FF5E6C")

# 4) ari
L4 = ["Bu minik arı vızır vızır uçuyor.", "Arılar çiçeklerden tatlı özsu toplar.", "Sonra petekte bal yaparlar.", "Bal çok lezzetlidir. Teşekkürler, arı!"]
def f4(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.06 * ease_io(seg(t, 0, x.dur)), 640, 380)
    bg_cicek(c, t)
    # bal petegi ve kavanoz
    fill_k = ease_io(seg(t, x.at(2), x.end(2) + 1.0))
    ob.petek(c, 930, 330, 30, 4, 4, honey=int(2 + 12 * fill_k))
    ob.bal_kavanozu(c, 1110, 700, 1.0, .1 + .9 * fill_k)
    # ari rotasi
    a0, a1 = x.at(1), x.at(1) + 1.6
    if t < a0:
        bx = 560 + 150 * math.sin(t * 1.3); by = 380 + 36 * math.sin(t * 2.1); fl = math.cos(t * 1.3) < 0
    elif t < a1 + 1.4:
        u = ease_io(seg(t, a0, a0 + 1.5))
        bx = lerp(560, 500, u); by = lerp(380, 300, u) + 8 * math.sin(t * 9) * (1 - u) + 6 * math.sin(t * 3) * u; fl = False
    elif t < x.at(3) - .2:
        u = ease_io(seg(t, x.at(2) - .1, x.at(2) + 1.4))
        w2 = ease_io(seg(t, x.at(2) + 1.8, x.at(3) - .2))
        bx = lerp(500, 1030, u) + (60 * math.sin(t * 2) * w2); by = lerp(300, 430, u) - 50 * math.sin(u * math.pi) + 12 * math.sin(t * 7) * w2; fl = False
    else:
        u = ease_io(seg(t, x.at(3) - .2, x.at(3) + 1.5))
        bx = lerp(1030, 700, u) + 14 * math.sin(t * 3); by = lerp(430, 390, u) + 18 * math.sin(t * 5); fl = True
    sit = a0 + 1.5 < t < a1 + 1.4
    ob.ari(c, bx, by, 1.45, t, 0.0, flip=fl, buzz=0.5 if sit else 1.0)
    if sit:
        for i in range(6):
            q = (t * .9 + i / 6) % 1
            ell(c, 500 + 50 * math.cos(i * 2.2) * q, 290 + 20 * math.sin(i * 1.7) - 70 * q, 5, 5, "#FFE066", 1 - q)
    if x.at(3) <= t:
        for i in range(5):
            kit.heart(c, 760 + i * 70, 190 - ((t * 40 + i * 30) % 60), .18, "#FF6B8B")
    tag(x, 0, "Arı", "#E08A00", 76, 100)
    peek(x, "L", "happy", "down", (6, -4))
s4 = scene(L4, f4, gaps=[.7, .8, .8, .5], tail=1.5, sfx=[(1, "pop"), (3, "chime")], wipe="#FFC93B")

# 5) karinca
L5 = ["Bu da çalışkan karınca.", "Karıncalar çok küçüktür ama çok güçlüdür.", "Büyük bir kırıntıyı birlikte taşırlar.", "Birlikte çalışınca her iş kolay olur!"]
def f5(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.22 * ease_io(seg(t, x.at(2) - .3, x.at(2) + 1.2)), lerp(640, 620, seg(t, 0, x.dur)), 360)
    bg_toprak(c, t)
    v = 95.0
    ax = -200 + 160 * t
    ob.karinca(c, ax, 400, .9, t, 0, False, t * 9, carry=lambda cc: ob.yaprak_parca(cc, -2, -128, .9, -0.1), ph=1)
    bx_ = -800 + v * t
    for k in range(2):
        ob.karinca(c, bx_ + k * 140, 404, .95, t, 0, False, t * 8 + k * 1.1 + 2, ph=k + 2)
    ob.kirinti(c, bx_ + 70, 404 - 154, 1.6, 0.03 * math.sin(t * 8 + 1))
    px_ = -330 + v * t
    for k in range(2):
        ob.karinca(c, px_ + k * 190, 446, 1.35, t, 0, False, t * 8 + k * 1.3, ph=k)
    ob.kirinti(c, px_ + 95, 222, 2.2, 0.02 * math.sin(t * 8))
    if t >= x.at(3):
        for i in range(5):
            kit.heart(c, 440 + i * 90, 190 - ((t * 40 + i * 30) % 60), .2, "#FF6B8B")
    tag(x, 0, "Karınca", "#8A3F2E", 76, 100)
    peek(x, "L", "happy", "down", (8, -2))
s5 = scene(L5, f5, gaps=[.6, .8, .8, .5], tail=1.4, sfx=[(2, "pop"), (3, "chime")], wipe="#C58F55")

# 6) salyangoz
L6 = ["Bu salyangoz. Yağmurdan sonra dışarı çıkar.", "Sırtında kabuğu var. Kabuğu onun evidir.", "Salyangoz çok yavaş gider.", "Tospik de yavaş yürür, ama salyangoz ondan bile yavaştır!"]
def f6(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.1 * ease_io(seg(t, 0, 3)), 620, 450)
    bg_yagmur(c, t, x.dur)
    sx_ = 330 + 10 * t
    # sümüklü iz
    ell(c, (330 + sx_) / 2 - 20, 543, (sx_ - 330) / 2 + 40, 5, "#FFFFFF", .35)
    ob.salyangoz(c, sx_, 540, 1.35, t, 0.0, move=1.0)
    ts0 = x.at(3)
    tx_ = lerp(-140, 930, ease_io(seg(t, ts0 - .2, x.end(3) + .2)))
    walking = (t * 9) if ts0 - .2 < t < x.end(3) + .2 else None
    tospik(c, tx_, 650, .95, t, 0, flip=False, walk=walking)
    tag(x, 0, "Salyangoz", "#C4722F", 76, 100)
    peek(x, "R", "happy", "down", (-8, -2), lens=1.0)
s6 = scene(L6, f6, gaps=[.7, .7, .7, .5], tail=1.6, sfx=[(2, "pop")], wipe="#8FD96B")

# 7) quiz
L7 = ["Soru zamanı! Hangi böcek uçar?", "Evet! Kelebek uçar.", "Peki hangisi bal yapar?", "Doğru! Arı bal yapar.", "Kimin kırmızı kanatları ve siyah benekleri var?", "Aferin! Uğur böceğinin benekleri var."]
def icon(key, t):
    def fn(cc, r):
        if key == "kelebek": ob.kelebek(cc, 0, 10, .86, t, "#FF8FC0")
        elif key == "ugur": ob.ugur(cc, 0, 6, .95, t, 0, 7)
        elif key == "ari": ob.ari(cc, -6, 8, .95, t)
        elif key == "karinca": ob.karinca(cc, -4, 70, 1.0, t, 0)
        elif key == "salyangoz": ob.salyangoz(cc, -4, 72, .8, t, 0)
    return fn
QZ = [(0, 1, ["salyangoz", "kelebek", "karinca"], 1, "Hangi böcek uçar?"), (2, 3, ["karinca", "ugur", "ari"], 2, "Hangisi bal yapar?"), (4, 5, ["ari", "ugur", "salyangoz"], 1, "Kimin benekleri var?")]
def f7(x):
    c, t = x.c, x.t
    outdoor(c, t, "sabah", ground=540)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QZ[g]
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 380, 150, lambda i, cx, cy, r, hl: icon(keys[i], t)(c, r), good, None, ttl, GREEN, 0)
    pamuk(c, 120, 700, 0.5, t, "happy", "up" if t > x.at(ai) else "down", x.m)
s7 = scene(L7, f7, gaps=[.6, 2.4, .8, 2.4, .8, 2.4], tail=1.4, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#9BE475")

# 8) evlerine
L8 = ["Akşam oldu. Böcekler evlerine dönüyor.", "Arı kovanına gidiyor.", "Karınca yuvasına gidiyor.", "Uğur böceği de yaprağına konuyor.", "Hepsi evinde. İyi geceler, küçük dostlar!"]
def f8(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.06 * ease_io(seg(t, 0, x.dur)), 640, 380)
    outdoor(c, t, "guz", ground=500, sun_xy=(1000, 190), clouds=True)
    ob.kovan(c, 250, 600, .95, t)
    ob.yuva(c, 640, 650, 1.0)
    ob.yaprak(c, 790, 640, 330, 62, -0.08, "#86D95C", "#3FA34A")
    # ari: sol ustten kovana
    u1 = ease_io(seg(t, x.at(1), x.end(1) + 1.0))
    ax_, ay_ = fly(u1, (130, 200), (250, 500), 120)
    if u1 < .98:
        ob.ari(c, ax_, ay_, .75, t, 0, buzz=1.0)
    elif t < x.at(4) + 3:
        pass
    # karinca: zeminden yuvaya
    u2 = ease_io(seg(t, x.at(2), x.end(2) + 1.4))
    kx = lerp(-40, 640, u2); ky = lerp(690, 622, seg(u2, .85, 1.0))
    ks = .78 * (1 - .5 * seg(u2, .9, 1.0))
    if u2 < .995:
        ob.karinca(c, kx, ky, ks, t, 0, False, t * 9 if u2 < .98 else None)
    # ugur bocegi: yaprak ustune
    u3 = ease_io(seg(t, x.at(3), x.end(3) + 1.0))
    lx_, ly_ = fly(u3, (330, 300), (930, 604), 130)
    ob.ugur(c, lx_, ly_, lerp(.5, .55, u3), t, 0, 7, walk=None, rot=0.0, flap=0.0 if u3 > .9 else 0.0)
    if t >= x.at(4):
        for i in range(4):
            q = (t * .5 + i * .25) % 1
            text(c, "z", 250 + i * 40 + q * 20, 360 - q * 70, 36 + 12 * i, "#FFFFFF", "#6A4AA0", 3, a=1 - q)
            text(c, "z", 930 + i * 30 + q * 20, 520 - q * 70, 30 + 10 * i, "#FFFFFF", "#6A4AA0", 3, a=1 - q)
    pamuk(c, 1140, 700, .85, t, "calm" if t > x.at(4) else "happy", "wave" if t < x.at(1) else "down", x.m)
    tospik(c, 470, 700, .55, t, 0, flip=True)
s8 = scene(L8, f8, gaps=[.7, 1.2, 1.2, 1.2, .5], tail=1.8, sfx=[(1, "pop"), (2, "pop"), (3, "pop")], wipe="#FFB04A")

# 9) sarki
L9 = ["Haydi, böcek şarkısını söyleyelim!", "Kelebek uçar, çırp çırp çırp!", "Arı vızıldar, vız vız vız!", "Karınca taşır, hop hop hop!", "Salyangoz gider, ağır ağır ağır!", "Uğur böceği, selam selam selam!"]
def f9(x):
    c, t = x.c, x.t
    outdoor(c, t, "bahar", ground=520)
    for i in range(9):   # fesler
        fx = 30 + i * 150
        poly(c, [(fx, 40 + 12 * math.sin(i)), (fx + 100, 40 + 12 * math.sin(i + 1)), (fx + 50, 120 + 12 * math.sin(i + .5))], ("#FF6B8B", "#FFD93B", "#5BB8FF", "#7ED65A")[i % 4], .95)
    cur = 0
    for j in range(1, 6):
        if t >= x.at(j): cur = j
    flowers(c, t, ((80, 700, "#FF6B8B"), (1200, 700, "#FFD93B"), (220, 712, "#FFFFFF"), (1060, 712, "#C084FC")), 1.6)
    def sc(i): return 1.3 + .15 * abs(math.sin(t * 9)) if cur == i else 1.0
    def hp(i): return 22 * abs(math.sin(t * 7)) if cur == i else 0
    ob.kelebek(c, 230, 300 - hp(1), .85 * sc(1), t, "#FF8FC0", flap=1.0)
    ob.ari(c, 1040, 290 - hp(2), .95 * sc(2), t, 0, True, 1.0)
    ob.karinca(c, 820, 650 - hp(3), .9 * sc(3), t, 0, False, t * 9 if cur == 3 else None, carry=lambda cc: ob.kirinti(cc, 0, -128, .55))
    ob.salyangoz(c, 380, 654, .85 * sc(4), t, 0, move=1.0)
    ob.ugur(c, 1180 if False else 1090, 560 - hp(5), .75 * sc(5), t, 0, 7)
    lift, sq = hop(t, x.at(cur) + .15, 55, .45, 4) if cur else (0, 0)
    pamuk(c, 640, 690, 1.1, t, "laugh" if cur else "happy", ("up", "up", "point_r", "up", "cheek", "up")[cur], x.m, lift, sq, tilt=.06 * math.sin(t * 5))
    if cur:
        for k in range(3):
            q = (t * .7 + k / 3) % 1
            text(c, "♪♫"[k % 2], 560 + k * 80, 320 - 130 * q, 50, "#FFE066", "#7A4B22", 3, a=1 - q)
s9 = scene(L9, f9, gaps=[1.0, .7, .7, .7, .7, .8], tail=2.2, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing"), (5, "boing")], wipe="#C084FC")

s10 = outro_scene(["Böcekleri tanımak çok eğlenceliydi.", "Onlara zarar vermeyelim, bahçede nazik olalım.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "bahar")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
EPISODES = [("20261227_u1_bocekler", SCENES, 1280, 720, 71)]

def cover(f):
    c = f.c
    bg_yaprak(c, 1.0)
    ob.kelebek(c, 230, 470, 1.3, 1.0, "#FF8FC0", flap=0)
    ob.ari(c, 1060, 470, 1.4, 1.0, 0.0)
    ob.ugur(c, 640, 500, 1.85, 1.0, 0.7, 7)
    ob.buyutec(c, 1090, 640, 62, 0.8)
COVERS = {"20261227_u1_bocekler": cover}
