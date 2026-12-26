"""26 Aralik - uzun video 3: Meslekler (doktor, itfaiyeci, asci, ogretmen, postaci) - mahalle/sokak duzeni."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *

# ------------------------------------------------------------ amblemler
def em_doktor(c, cx, cy, r, t=0.0):
    ball(c, cx, cy, r * .66, r * .66, "#FFFFFF", line="#CDE3EA", lw=4)
    rrect(c, cx - r * .13, cy - r * .44, r * .26, r * .88, r * .06, "#E8352C"); rrect(c, cx - r * .44, cy - r * .13, r * .88, r * .26, r * .06, "#E8352C")

def em_itfaiye(c, cx, cy, r, t=0.0):
    ball(c, cx, cy - r * .06, r * .64, r * .56, "#E8352C", "#FF8A80", "#B5201A")
    rrect(c, cx - r * .8, cy + r * .3, r * 1.6, r * .17, r * .08, "#B5201A")
    ball(c, cx, cy - r * .02, r * .17, r * .17, "#FFD43B"); rrect(c, cx - r * .06, cy - r * .6, r * .12, r * .42, r * .04, "#FFD43B")

def em_asci(c, cx, cy, r, t=0.0):
    for dx, dy, rr in ((-.34, -.1, .32), (0, -.3, .38), (.34, -.1, .32)):
        ball(c, cx + dx * r, cy + dy * r, rr * r, rr * r, "#FFFFFF", line="#E3DDF2", lw=3)
    rrect(c, cx - r * .46, cy + r * .08, r * .92, r * .38, r * .08, "#FFFFFF", 1, "#E3DDF2", 3)

def em_ogretmen(c, cx, cy, r, t=0.0):
    rrect(c, cx - r * .72, cy - r * .5, r * 1.44, r * 1.0, r * .1, "#2F6B4F", 1, "#A8713F", 6)
    text(c, "ABC", cx, cy + r * .16, int(r * .48), "#FFFFFF")

def em_postaci(c, cx, cy, r, t=0.0):
    rrect(c, cx - r * .66, cy - r * .44, r * 1.32, r * .88, r * .1, "#FFFFFF", 1, "#8FA3C8", 4)
    poly(c, [(cx - r * .66, cy - r * .44), (cx, cy + r * .1), (cx + r * .66, cy - r * .44)], "#E8EEFA", 1, "#8FA3C8", 4)
    rrect(c, cx + r * .32, cy + r * .1, r * .22, r * .22, r * .03, "#FF8F5B")

JOBS = [("doktor", "Doktor", "#2E9E8B", em_doktor), ("itfaiye", "İtfaiyeci", "#D93A2E", em_itfaiye), ("asci", "Aşçı", "#D9801F", em_asci),
        ("ogretmen", "Öğretmen", "#6A45C0", em_ogretmen), ("postaci", "Postacı", "#2E6FD0", em_postaci)]
JD = {k: (nm, cl, fn) for k, nm, cl, fn in JOBS}

# ------------------------------------------------------------ kostumler (pamuk 'hold' ve 'shirt')
def h_steto(c):
    curve(c, [(-30, -132), (-36, -90), (-12, -54), (0, -56)], "#3C3C4E", 5); curve(c, [(30, -132), (36, -90), (12, -54), (0, -56)], "#3C3C4E", 5)
    ball(c, 0, -54, 11, 11, "#C9CFDD", line="#3C3C4E", lw=3)

def h_kask(c):
    ball(c, 0, -250, 62, 44, "#E8352C", "#FF8A80", "#B5201A"); rrect(c, -74, -246, 148, 15, 7, "#B5201A")
    ball(c, 0, -262, 13, 13, "#FFD43B"); rrect(c, -7, -292, 14, 40, 5, "#FFD43B")

def h_asci(c):
    rrect(c, -48, -266, 96, 28, 9, "#FFFFFF", 1, "#E3DDF2", 3)
    for dx, dy, r in ((-36, -292, 28), (0, -306, 34), (36, -292, 28)): ball(c, dx, dy, r, r, "#FFFFFF", line="#E3DDF2", lw=3)

def h_ogr(c):
    for sx in (-1, 1):
        ell(c, sx * 28, -190, 23, 21, "#FFFFFF", 0.0, "#5B3FA8", 5)
    curve(c, [(-5, -192), (-2, -196), (2, -196), (5, -192)], "#5B3FA8", 4)
    curve(c, [(-51, -192), (-62, -190), (-70, -186), (-74, -182)], "#5B3FA8", 4); curve(c, [(51, -192), (62, -190), (70, -186), (74, -182)], "#5B3FA8", 4)

def h_post(c):
    ball(c, 0, -246, 60, 38, "#2E6FD0", "#7FB0F5", "#1F4E9E"); rrect(c, -6, -250, 86, 15, 7, "#1F4E9E")
    ball(c, 0, -254, 11, 11, "#FFD43B")
    curve(c, [(-52, -132), (-20, -100), (30, -70), (62, -40)], "#8A4B1F", 8)
    rrect(c, 42, -80, 66, 56, 10, "#B5733A", 1, "#8A4B1F", 3); rrect(c, 42, -80, 66, 20, 8, "#C98A4B", 1, "#8A4B1F", 3)

# ------------------------------------------------------------ mekanlar
def clinic(c, t):
    def bg(cc):
        lin(cc, 0, 0, 0, 600, [(0, "#E4F7F0"), (1, "#CDEEE3")]); cc.rectangle(0, 0, W, 600); cc.fill()
        lin(cc, 0, 600, 0, H, [(0, "#B5DDD0"), (1, "#8CC7B6")]); cc.rectangle(0, 600, W, 120); cc.fill()
        rrect(cc, 90, 70, 190, 190, 30, "#FFFFFF", 1, "#BFE3D8", 5)
        rrect(cc, 168, 100, 34, 130, 10, "#E8352C"); rrect(cc, 120, 148, 130, 34, 10, "#E8352C")
        rrect(cc, 930, 70, 250, 190, 14, "#FFFFFF", 1, "#BFE3D8", 6)
        lin(cc, 0, 80, 0, 250, [(0, "#79C6FF"), (1, "#DFF4FF")]); cc.rectangle(944, 84, 222, 162); cc.fill()
        kit.cloud(cc, 1010, 150, 0.5); rrect(cc, 1048, 80, 8, 172, 3, "#FFFFFF"); rrect(cc, 940, 160, 232, 8, 3, "#FFFFFF")
        ell(cc, 640, 120, 54, 54, "#FFFFFF", 1, "#BFE3D8", 6)
        rrect(cc, 637, 86, 6, 36, 3, "#3C3C4E"); rrect(cc, 637, 118, 28, 6, 3, "#3C3C4E")
        rrect(cc, 1010, 330, 200, 270, 12, "#F6E0B5", 1, "#C99A52", 4)
        for i in range(3): rrect(cc, 1024, 346 + i * 84, 172, 66, 6, "#FFF4DB", 1, "#C99A52", 3)
        for bx, cl in ((1050, "#FF8A65"), (1100, "#4FC3F7"), (1150, "#AED581")): rrect(cc, bx, 350, 30, 50, 6, cl)
    layer(c, "z26_clinic", bg)

def fire_truck(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 150, 8, 190, 16, "#000000", .18)
    rrect(c, 0, -150, 250, 110, 14, "#E8352C", 1, "#B5201A", 4); rrect(c, 235, -112, 110, 72, 16, "#E8352C", 1, "#B5201A", 4)
    rrect(c, 280, -102, 52, 38, 8, "#BFE9FF", 1, "#FFFFFF", 3)
    rrect(c, 8, -190, 220, 14, 5, "#C9CFDD");
    for i in range(7): rrect(c, 16 + i * 30, -192, 6, 30, 2, "#C9CFDD")
    rrect(c, 10, -96, 220, 10, 4, "#FFD43B")
    for wx in (62, 290):
        ell(c, wx, -34, 38, 38, "#2E2E3E"); ell(c, wx, -34, 16, 16, "#C9CFDD")
    c.restore()

def flame(c, x, y, s, t, ph=0.0):
    if s < 0.05: return
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(math.sin(t * 9 + ph) * 0.12)
    for cl, k in (("#FF5A1F", 1.0), ("#FF9F1C", 0.68), ("#FFE066", 0.38)):
        c.new_path(); c.move_to(0, 0); c.curve_to(-36 * k, -10 * k, -40 * k, -58 * k, 0, -104 * k * (1 + 0.06 * math.sin(t * 11 + ph)))
        c.curve_to(40 * k, -58 * k, 36 * k, -10 * k, 0, 0); col(c, cl); c.fill()
    c.restore()

def bakery(c, t):
    def bg(cc):
        lin(cc, 0, 0, 0, 600, [(0, "#FFE9C4"), (1, "#FFD9A0")]); cc.rectangle(0, 0, W, 600); cc.fill()
        for gy in range(0, 560, 52):
            for gx in range(-60 if (gy // 52) % 2 else 0, W, 120):
                rrect(cc, gx + 3, gy + 3, 114, 46, 6, "#FFDDB0", .55)
        lin(cc, 0, 590, 0, H, [(0, "#C98F5A"), (1, "#9C6638")]); cc.rectangle(0, 590, W, 130); cc.fill()
        rrect(cc, 80, 150, 520, 14, 6, "#B98556"); rrect(cc, 80, 290, 520, 14, 6, "#B98556")
        for i in range(5):
            ball(cc, 130 + i * 96, 128, 36, 22, "#E8A94B", "#FFD58A", "#B57A2A"); ball(cc, 130 + i * 96, 268, 30, 30, "#E39B3D", "#FFD58A", "#B57A2A")
        rrect(cc, 760, 60, 160, 110, 10, "#BFE9FF", 1, "#FFFFFF", 6)
    layer(c, "z26_bakery", bg)

def oven(c, t, open_k, glow):
    rrect(c, 880, 260, 300, 350, 22, "#B5483A", 1, "#7E2C22", 5)
    rrect(c, 920, 330, 220, 190, 16, "#3A2A2A")
    ell(c, 1030, 440, 90 * (0.6 + 0.4 * glow), 70 * (0.6 + 0.4 * glow), "#FF9F1C", .55 + .25 * math.sin(t * 8))
    ell(c, 1030, 450, 60, 44, "#FFD43B", .5 * glow)
    if open_k < 0.5:
        rrect(c, 928, 338, 204, 174, 12, "#C9CFDD", .35, "#8E97AD", 5)
    else:
        poly(c, [(928, 512), (1132, 512), (1160, 580), (900, 580)], "#9AA3B8", 1, "#6E7690", 4)
    for i in range(3): ell(c, 940 + i * 90, 295, 16, 16, "#FFD43B", 1, "#B58A10", 3)

def classroom(c, t):
    def bg(cc):
        lin(cc, 0, 0, 0, 600, [(0, "#FFF3D2"), (1, "#FFE6A8")]); cc.rectangle(0, 0, W, 600); cc.fill()
        lin(cc, 0, 600, 0, H, [(0, "#DDB07A"), (1, "#B98350")]); cc.rectangle(0, 600, W, 120); cc.fill()
        rrect(cc, 250, 118, 780, 330, 18, "#2F6B4F", 1, "#A8713F", 14)
        rrect(cc, 270, 438, 740, 10, 4, "#C99A52")
        ell(cc, 1130, 130, 46, 46, "#FFFFFF", 1, "#B98040", 6); rrect(cc, 1127, 100, 6, 32, 3, "#3C3C4E"); rrect(cc, 1127, 128, 22, 6, 3, "#3C3C4E")
        for i, cl in enumerate(("#FF6B8B", "#FFD93B", "#4FC3F7", "#9B5DE5")): rrect(cc, 60 + i * 34, 150, 26, 80, 8, cl)
        rrect(cc, 50, 230, 150, 12, 6, "#B98556")
    layer(c, "z26_class", bg)

def desk(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -70, 180, 16, 6, "#E0A55F", 1, "#9C6638", 3); rrect(c, -76, -54, 10, 54, 3, "#9C6638"); rrect(c, 66, -54, 10, 54, 3, "#9C6638")
    c.restore()

def street_post(x, t):
    c = x.c
    outdoor(c, t, "gun", sun_xy=(200, 110), ground=470)
    house(c, 1060, 600, 1.25, "#FFC76B", "#C4503A", t)
    house(c, 150, 560, 0.8, "#BFE0FF", "#4F78C4", t)

def flame_set(c, t, k):
    for i, (fx, fy, fs) in enumerate(((990, 322, 0.9), (1050, 300, 1.15), (1110, 326, .8), (1020, 410, .55))):
        flame(c, fx, fy, fs * k * 1.3, t, i * 1.7)

# ------------------------------------------------------------ sahneler
s0 = title_scene("Meslekler", "Pamuk ve Maviş", ["Merhaba! Ben Pamuk.", "Bugün sokakta çalışan arkadaşlarımızı tanıyacağız.", "Kimler var, birlikte bakalım!"], "bahar", "#2E6FD0")

L1 = ["Bugün beş meslek tanıyacağız.", "Doktor, itfaiyeci, aşçı, öğretmen ve postacı.", "Haydi, hepsini ziyaret edelim!"]
def f1(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), W / 2, 400)
    outdoor(c, t, "gun", ground=500)
    ts = [x.at(1) + x.cues.lens[1] * f for f in (0.02, 0.2, 0.42, 0.62, 0.84)]
    wall = ["#CFEFE6", "#FFC9C4", "#FFE1B0", "#E3D5FF", "#CFE2FF"]
    for i, (key, nm, cl, em) in enumerate(JOBS):
        cx = 135 + i * 252; k = pop(t, ts[i], 0.5)
        rrect(c, cx - 100, 310, 200, 220, 8, wall[i], 1, "#00000022", 3)
        poly(c, [(cx - 116, 310), (cx + 116, 310), (cx, 242)], cl, 1, "#00000022", 3)
        rrect(c, cx - 24, 440, 48, 90, 8, "#8D5A32")
        for dx in (-70, 36): rrect(c, cx + dx, 346, 36, 40, 6, "#BFE9FF", 1, "#FFFFFF", 4)
        if k > 0.03:
            act = ts[i] <= t < ts[i] + 0.9
            yy = 176 - (12 * abs(math.sin((t - ts[i]) * 7)) if act else 0)
            card(c, cx, yy, 64, k, "#FFF8E8", cl)
            c.save(); c.translate(cx, yy); c.scale(k, k); em(c, 0, 0, 62); c.restore()
            plate_text(c, nm, cx, 570, 30, cl, k)
    walk = ease_io(seg(t, 0.3, x.dur - 0.5))
    pamuk(c, lerp(80, 1200, walk), 708, 0.72, t, "happy", "wave" if walk < 0.02 else "down", x.m, walk=t * 9 if 0.02 < walk < 0.98 else None)
    tospik(c, lerp(-60, 1090, walk), 708, 0.6, t, 0, flip=True, walk=t * 9 if 0.02 < walk < 0.98 else None)
s1 = scene(L1, f1, gaps=[0.6, 0.8, 0.5], tail=1.2, sfx=[(1, "pop"), (2, "chime")], wipe="#7ED65A")

# 2) doktor
L2 = ["Bu doktor Pamuk! Doktorlar hastaları iyileştirir.", "Stetoskopla kalbi dinler. Tık tık tık!", "Tospik'in ateşi var mı? Ateş ölçerle bakalım.", "Biraz ilaç içince Tospik hemen iyileşti!"]
def f2(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.12 * ease_io(seg(t, x.at(1), x.at(1) + 1.2)) - 0.12 * ease_io(seg(t, x.at(2) - 0.3, x.at(2) + 0.5)), 560, 480)
    clinic(c, t)
    rrect(c, 420, 570, 440, 34, 14, "#FFFFFF", 1, "#B9D8CC", 4); rrect(c, 460, 604, 14, 50, 4, "#B9D8CC"); rrect(c, 806, 604, 14, 50, 4, "#B9D8CC")
    well = t > x.at(3) + 1.3
    tospik(c, 640, 566, 1.0, t, 0, "happy" if (well or t < x.at(1) - 0.5) else "sleep", flip=True)
    if x.at(1) + 0.6 < t < x.end(1) + 0.2:
        b = 0.55 + 0.14 * abs(math.sin(t * 6)); kit.heart(c, 640, 430, b, "#FF4D6D")
        text(c, "tık tık", 750, 410 + 5 * math.sin(t * 6), 34, "#E8352C", "#FFFFFF", 4, a=0.9)
    if x.at(2) + 0.4 < t < x.at(3) - 0.2:
        k = ease_io(seg(t, x.at(2) + 0.4, x.at(2) + 1.8))
        tx_, ty_ = fly(k, (460, 520), (720, 540), 60)
        c.save(); c.translate(tx_, ty_); c.rotate(-0.25)
        rrect(c, -44, -6, 88, 12, 6, "#FFFFFF", 1, "#8FA0B5", 3); ell(c, -44, 0, 11, 11, "#E8352C"); rrect(c, -40, -3, 50 + 14 * k, 6, 3, "#E8352C"); c.restore()
    ik = seg(t, x.at(3) + 0.2, x.at(3) + 1.4)
    if t < x.at(3) + 1.4:
        bx, by = (940, 560) if ik == 0 else fly(ik, (940, 560), (720, 520), 80)
        rrect(c, bx - 24, by - 54, 48, 54, 8, "#FFB74D", 1, "#C98A2E", 3); rrect(c, bx - 18, by - 40, 36, 24, 4, "#FFFFFF"); rrect(c, bx - 14, by - 62, 28, 12, 4, "#C9CFDD")
    if well:
        for i in range(6):
            u = ((t - x.at(3) - 1.3) * 0.5 + i / 6) % 1
            kit.heart(c, 560 + i * 48, 480 - u * 220, 0.32 * (1 - u * .4), "#FF6B8B")
    pamuk(c, 300, 664, 1.15, t, "laugh" if well else "happy", "point_r" if t > x.at(1) - 0.2 else "down", x.m, shirt="#7FD0E8", hold=h_steto, look=(5, 2))
    tag(x, 0, "Doktor", "#2E9E8B", 76)
    c.save(); c.identity_matrix(); k_ = pop(t, x.at(0))
    if k_ > 0.03: card(c, 1130, 170, 64, k_, "#FFF8E8", "#2E9E8B"); c.translate(1130, 170); c.scale(k_, k_); em_doktor(c, 0, 0, 62)
    c.restore()
s2 = scene(L2, f2, gaps=[0.6, 0.9, 0.8, 0.5], tail=1.8, sfx=[(0, "pop"), (1, "pop"), (3, "chime")], wipe="#5ED6B8")

# 3) itfaiyeci
L3 = ["Bu itfaiyeci Pamuk! İtfaiyeciler yangını söndürür.", "Aman, evin çatısında ateş var! Hortumu açalım.", "Şırıl şırıl su sıkıyor. Ateş söndü!", "İtfaiyeciler hepimizi korur."]
def f3(x):
    c, t = x.c, x.t
    outdoor(c, t, "gun", sun_xy=(640, 110), ground=470)
    house(c, 1060, 620, 1.5, "#FFC76B", "#B5651F", t)
    fa = x.at(2) + 0.9
    k = 1.0 if t < x.at(1) else (1.0 if t < fa else 1 - ease_io(seg(t, fa, x.end(2) - 0.2)))
    if t > x.at(1) - 0.6 and k > 0.03:
        flame_set(c, t, pop(t, x.at(1) - 0.6) * k)
        for i in range(4):
            u = (t * 0.4 + i / 4) % 1; ell(c, 1040 + 30 * math.sin(u * 6 + i), 280 - u * 220, 26 + 30 * u, 20 + 22 * u, "#8E8EA0", .35 * (1 - u))
    fire_truck(c, 20, 650, 0.82)
    spray = x.at(2) - 0.2 < t < x.end(2) + 0.6
    curve(c, [(300, 560), (360, 620), (440, 620), (500, 570)], "#F2C14E", 10)
    if spray:
        tgt = (1030, 350)
        for j in range(40):
            kk = (t * 1.3 + j / 40) % 1
            px, py = fly(kk, (590, 542), (tgt[0] + 14 * math.sin(j * 3.1), tgt[1] + 18 * math.cos(j * 2.3)), 150)
            ell(c, px, py, 7, 8, "#9BDCFF", 0.9)
    done = t > x.end(2) + 0.1
    pamuk(c, 480, 664, 1.1, t, "laugh" if done else "surprise" if x.at(1) <= t < x.at(2) else "happy", "up" if done else "point_r", x.m, shirt="#E8352C", hold=h_kask, look=(6, -2))
    if done:
        confetti(c, t - x.end(2) - 0.1, 1050, 300, seed=7)
    tag(x, 0, "İtfaiyeci", "#D93A2E", 76)
s3 = scene(L3, f3, gaps=[0.6, 0.7, 1.0, 0.5], tail=1.8, sfx=[(0, "pop"), (1, "whoosh"), (2, "splash")], wipe="#FF7A5C")

# 4) asci
L4 = ["Bu aşçı Pamuk! Aşçılar lezzetli yemekler yapar.", "Önce hamuru yoğuruyor. Yoğur, yoğur, yoğur!", "Sonra hamuru fırına koyuyor.", "Ding! Sıcacık ekmekler hazır. Afiyet olsun!"]
def f4(x):
    c, t = x.c, x.t
    bakery(c, t)
    kn = x.at(1) < t < x.end(1) + 0.4
    ok = ease_io(seg(t, x.at(3) - 0.5, x.at(3) + 0.1))
    inov = seg(t, x.at(2) + 0.3, x.at(2) + 1.3)
    oven(c, t, ok, 0.3 + 0.7 * seg(t, x.at(2) + 1.0, x.at(3)))
    pamuk(c, 420, 672, 1.2, t, "laugh" if t > x.at(3) else "happy", "belly" if kn else ("point_r" if x.at(2) < t < x.at(3) else "down"), x.m, shirt="#FFE3A3", hold=h_asci,
          tilt=0.05 * math.sin(t * 8) if kn else 0.0)
    lin(c, 0, 586, 0, 720, [(0, "#E2B27A"), (1, "#B5804E")]); c.rectangle(0, 586, 760, 134); c.fill()
    rrect(c, -10, 576, 780, 22, 8, "#F4D9A6", 1, "#B98040", 3)
    if t < x.at(2) + 0.3:
        sq_ = math.sin(t * 8) * 0.22 if kn else 0.0
        ball(c, 420, 578, 58 * (1 + sq_), 40 * (1 - sq_), "#FFE8BF", "#FFFFFF", "#E5C48E")
        if kn:
            for i in range(5):
                u = (t * 1.6 + i / 5) % 1; ell(c, 420 + 40 * math.sin(i * 2.4), 560 - 60 * u, 8, 8, "#FFFFFF", .8 * (1 - u))
    elif inov < 1:
        hx, hy = fly(inov, (420, 570), (1030, 470), 120)
        ball(c, hx, hy, 50 * (1 - 0.4 * inov), 34 * (1 - 0.4 * inov), "#FFE8BF", "#FFFFFF", "#E5C48E")
    if t > x.at(3) + 0.2:
        for i in range(3):
            bk = pop(t, x.at(3) + 0.3 + i * 0.3, 0.4)
            if bk > 0.03:
                c.save(); c.translate(960 + i * 85, 556); c.scale(bk, bk)
                ball(c, 0, 0, 44, 28, "#E8A94B", "#FFD58A", "#B57A2A")
                for dx in (-14, 0, 14): curve(c, [(dx - 4, -14), (dx - 2, -8), (dx + 2, -4), (dx + 6, 0)], "#B57A2A", 3)
                c.restore()
        for i in range(5):
            u = ((t - x.at(3)) * 0.5 + i / 5) % 1; curve(c, [(940 + i * 50, 520 - u * 120), (924 + i * 50, 500 - u * 120), (956 + i * 50, 480 - u * 120), (940 + i * 50, 460 - u * 120)], "#FFFFFF", 7, (1 - u) * .8)
    tag(x, 0, "Aşçı", "#D9801F", 76)
s4 = scene(L4, f4, gaps=[0.6, 0.9, 0.7, 0.5], tail=1.8, sfx=[(0, "pop"), (3, "ding")], wipe="#FFB04A")

# 5) ogretmen
L5 = ["Bu öğretmen Pamuk! Öğretmenler bize yeni şeyler öğretir.", "Tahtaya harfler ve sayılar yazar.", "Bakın: A, B, C. Bir, iki, üç.", "Tospik parmak kaldırdı. Aferin Tospik!"]
def f5(x):
    c, t = x.c, x.t
    classroom(c, t)
    d2 = x.cues.lens[2]
    items = ["A", "B", "C", "1", "2", "3"]
    for i, ch in enumerate(items):
        st = x.at(2) + d2 * (0.02 + i * 0.15)
        kk = pop(t, st, 0.35)
        if kk > 0.03:
            c.save(); c.translate(360 + i * 110, 290 + 6 * math.sin(t * 2 + i)); c.scale(kk, kk)
            text(c, ch, 0, 20, 110, "#FFFFFF" if i < 3 else "#FFE066", "#1F4A36", 3); c.restore()
    desk(c, 1010, 700, 1.1)
    tospik(c, 1010, 640, 0.8, t, 0, flip=True)
    if t > x.at(3):
        kk = pop(t, x.at(3) + 0.2)
        if kk > 0.03:
            star(c, 1010, 480 - 10 * abs(math.sin(t * 5)), 34 * kk, "#FFD43B", t, "#FFFFFF", 4)
        confetti(c, t - x.at(3) - 0.2, 1010, 460, seed=9)
    ptr = x.at(2) < t < x.end(2) + 0.5
    pamuk(c, 160, 690, 1.2, t, "happy", "point_r" if ptr else "down", x.m, shirt="#B58AE8", hold=h_ogr, look=(6, -3) if ptr else (0, 0))
    tag(x, 0, "Öğretmen", "#6A45C0", 72, 70)
s5 = scene(L5, f5, gaps=[0.6, 0.9, 1.0, 0.5], tail=2.0, sfx=[(0, "pop"), (3, "chime")], wipe="#B792F0")

# 6) postaci
L6 = ["Bu postacı Pamuk! Postacılar mektupları ve paketleri dağıtır.", "Çantasında bir sürü mektup var.", "Tık tık! Kapıyı çalıyor ve mektubu kutuya bırakıyor.", "Teşekkürler postacı!"]
def f6(x):
    c, t = x.c, x.t
    street_post(x, t)
    rrect(c, 802, 560, 12, 100, 4, "#6B6B80"); rrect(c, 760, 500, 96, 70, 14, "#2E6FD0", 1, "#1F4E9E", 4); rrect(c, 776, 524, 64, 8, 3, "#0E2A5E")
    w = ease_io(seg(t, 0.3, x.at(2) - 0.3))
    px_ = lerp(120, 560, w)
    drop = seg(t, x.at(2) + 1.2, x.at(2) + 2.0)
    if 0 < drop < 1:
        lx, ly = fly(drop, (px_ + 100, 530), (808, 530), 90)
        c.save(); c.translate(lx, ly); c.rotate(drop * 2); rrect(c, -20, -13, 40, 26, 4, "#FFFFFF", 1, "#8FA3C8", 3); poly(c, [(-20, -13), (0, 2), (20, -13)], "#E8EEFA", 1, "#8FA3C8", 3); c.restore()
    knock = x.at(2) + 0.2 < t < x.at(2) + 1.1
    if knock:
        text(c, "tık tık", 1040, 330 + 6 * math.sin(t * 20), 40, "#8A4B1F", "#FFFFFF", 4)
    open_ = t > x.at(2) + 2.0
    if open_:
        tospik(c, 1040, 668, 0.8, t, 0, "happy", flip=True)
        for i in range(5):
            u = ((t - x.at(2) - 2.0) * 0.5 + i / 5) % 1; kit.heart(c, 980 + i * 34, 520 - u * 180, 0.26, "#FF6B8B")
    pamuk(c, px_, 664, 1.1, t, "laugh" if open_ else "happy", "point_r" if (knock or 0 < drop < 1) else "down", x.m, walk=t * 9 if 0.02 < w < 0.98 else None,
          shirt="#4F8FE8", hold=h_post)
    tag(x, 0, "Postacı", "#2E6FD0", 76)
s6 = scene(L6, f6, gaps=[0.6, 0.6, 1.1, 0.5], tail=1.8, sfx=[(0, "pop"), (2, "boing"), (3, "chime")], wipe="#7FB0F5")

# 7) quiz
L7 = ["Soru zamanı! Yangını kim söndürür?", "Evet! Yangını itfaiyeci söndürür.", "Peki mektupları kim dağıtır?", "Doğru! Mektupları postacı dağıtır.", "Sıcak ekmeği kim pişirir?", "Aferin! Ekmeği aşçı pişirir."]
QR = [(0, 1, ["doktor", "itfaiye", "ogretmen"], 1, "Yangını kim söndürür?"), (2, 3, ["asci", "postaci", "doktor"], 1, "Mektubu kim dağıtır?"), (4, 5, ["ogretmen", "asci", "itfaiye"], 1, "Ekmeği kim pişirir?")]
def f7(x):
    c, t = x.c, x.t
    outdoor(c, t, "sabah", ground=540)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QR[g]
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 372, 150, lambda i, cx, cy, r, hl: JD[keys[i]][2](c, cx, cy, r - 10), good, None, ttl, "#2E6FD0", 0)
    pamuk(c, 120, 700, 0.5, t, "happy", "up" if t > x.at(ai) else "down", x.m)
s7 = scene(L7, f7, gaps=[0.6, 2.4, 0.8, 2.4, 0.8, 2.4], tail=1.4, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#FF8FB1")

# 8) buyuyunce
L8 = ["Peki sen büyüyünce ne olmak istersin?", "Doktor mu olmak istersin?", "İtfaiyeci mi?", "Aşçı mı? Öğretmen mi? Postacı mı?", "Hangisini seçersen seç, çok iyi olacaksın!"]
def f8(x):
    c, t = x.c, x.t
    outdoor(c, t, "sabah", ground=520)
    pamuk(c, 330, 690, 1.3, t, "think" if t < x.at(4) else "laugh", "cheek" if t < x.at(4) else "up", x.m, look=(5, -5))
    if t > x.at(0) + 0.5:
        bk = pop(t, x.at(0) + 0.5, 0.5)
        for i, (bx, by, r) in enumerate(((470, 380, 14), (520, 330, 22))):
            if bk > 0.03: ell(c, bx, by, r * bk, r * bk, "#FFFFFF", .95, "#D8D3EA", 3)
        if bk > 0.03:
            c.save(); c.translate(860, 270); c.scale(bk, bk)
            for dx, dy, rx, ry in ((-120, 20, 100, 70), (0, -50, 120, 90), (120, 20, 100, 70), (0, 40, 150, 80)):
                ell(c, dx, dy, rx, ry, "#FFFFFF", 1, "#D8D3EA", 4)
            c.restore()
    cur = None
    if t >= x.at(1): cur = "doktor"
    if t >= x.at(2): cur = "itfaiye"
    d3 = x.cues.lens[3]
    if t >= x.at(3): cur = "asci"
    if t >= x.at(3) + d3 * 0.36: cur = "ogretmen"
    if t >= x.at(3) + d3 * 0.7: cur = "postaci"
    if t >= x.at(4): cur = None
    if cur:
        t0 = {"doktor": x.at(1), "itfaiye": x.at(2), "asci": x.at(3), "ogretmen": x.at(3) + d3 * 0.36, "postaci": x.at(3) + d3 * 0.7}[cur]
        kk = pop(t, t0, 0.4)
        if kk > 0.03:
            c.save(); c.translate(860, 270); c.scale(kk, kk); JD[cur][2](c, 0, 0, 110); c.restore()
            plate_text(c, JD[cur][0], 860, 440, 44, JD[cur][1], kk)
    if t >= x.at(4):
        for i, (key, nm, cl, em) in enumerate(JOBS):
            kk = pop(t, x.at(4) + 0.2 + i * 0.15, 0.4)
            if kk > 0.03:
                cx = 640 + (i - 2) * 190; cy = 250 - 14 * abs(math.sin(t * 3 + i))
                card(c, cx, cy, 70, kk, "#FFF8E8", cl); c.save(); c.translate(cx, cy); c.scale(kk, kk); em(c, 0, 0, 66); c.restore()
        confetti(c, t - x.at(4) - 0.2, 640, 200, seed=12)
s8 = scene(L8, f8, gaps=[0.8, 1.2, 1.2, 1.2, 0.5], tail=2.0, sfx=[(1, "pop"), (2, "pop"), (4, "chime")], wipe="#FFC24D")

s9 = outro_scene(["Meslekleri tanımak çok eğlenceliydi.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "bahar")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
EPISODES = [("20261226_u3_meslekler", SCENES, 1280, 720, 73)]

def cover(f):
    c = f.c
    outdoor(c, 1.0, "bahar", sun_xy=(1140, 120), ground=470)
    for i, (key, nm, cl, em) in enumerate(JOBS):
        cx, cy = ((600, 400), (820, 400), (1040, 400), (710, 600), (930, 600))[i]
        card(c, cx, cy, 90, 1.0, "#FFF8E8", cl); em(c, cx, cy, 86)
    pamuk(c, 250, 712, 1.22, 1.0, "laugh", "up", 0.5, hold=h_kask, shirt="#E8352C")
COVERS = {"20261226_u3_meslekler": cover}
