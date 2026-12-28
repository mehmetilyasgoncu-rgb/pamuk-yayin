"""28 Aralik - Trafik Isiklari (kirmizi, sari, yesil; yaya gecidi; oyun; sarki)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X

RED, YEL, GRN = "#FF3B4E", "#FFC61A", "#22C55E"
DARK = "#2F3350"

def glow(c, x, y, r, color, a=0.8):
    g = cairo.RadialGradient(x, y, r * 0.6, x, y, r * 2.1)
    g.add_color_stop_rgba(0, *rgb(color), a); g.add_color_stop_rgba(1, *rgb(color), 0)
    c.set_source(g); c.new_sub_path(); c.arc(x, y, r * 2.1, 0, 6.29); c.fill()

def face(c, x, y, r, mood="happy", mouth=0.0):
    for sx in (-1, 1):
        ex = x + sx * r * 0.36
        ell(c, ex, y - r * 0.12, r * 0.14, r * 0.18, INK); ell(c, ex + r * 0.05, y - r * 0.19, r * 0.05, r * 0.06, "#FFFFFF")
        ell(c, x + sx * r * 0.6, y + r * 0.22, r * 0.14, r * 0.09, "#FF7FA0", 0.55)
    if mouth > 0.08:
        ell(c, x, y + r * 0.34, r * 0.17, r * (0.08 + 0.18 * mouth), "#7A2745")
    else:
        curve(c, [(x - r * .26, y + r * .24), (x - r * .12, y + r * .46), (x + r * .12, y + r * .46), (x + r * .26, y + r * .24)], INK, r * 0.075)

def lamp(c, x, y, s=1.0, on=(False, False, False), t=0.0, faces=False, pole=170, mouth=0.0, tilt=0.0):
    """(x,y)=direk dibi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 0, 80, 0.22)
    rrect(c, -14, -pole, 28, pole, 8, "#7C83A6")
    rrect(c, -34, -12, 68, 14, 7, "#555C80")
    c.translate(0, -pole); c.rotate(tilt)
    rrect(c, -78, -340, 156, 350, 46, DARK, 1, "#1D2036", 6)
    for i, colr in enumerate((RED, YEL, GRN)):
        cy = -270 + i * 107
        rrect(c, -60, cy - 62, 120, 30, 15, "#1D2036")
        if on[i]:
            glow(c, 0, cy, 46, colr, 0.75 + 0.15 * math.sin(t * 6))
            ball(c, 0, cy, 46, 46, colr, mixc(colr, "#FFFFFF", 0.6), mixc(colr, "#000000", 0.15))
        else:
            ball(c, 0, cy, 46, 46, mixc(colr, DARK, 0.72), mixc(colr, DARK, 0.5), mixc(colr, DARK, 0.85))
        if faces and on[i]:
            face(c, 0, cy, 44, mouth=mouth)
        ell(c, -17, cy - 20, 11, 8, "#FFFFFF", 0.55 if on[i] else 0.18)
    c.restore()

def street_bg(cc):
    lin(cc, 0, 0, 0, 420, [(0, "#7FCBFF"), (1, "#E3F5FF")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(4)
    bx = -20
    cols = ["#FFB3A7", "#FFD98E", "#B9E3A0", "#C9B8F5", "#9FD8E8", "#FFC4DD"]
    i = 0
    while bx < W:
        bw = 150 + rng.random() * 70; bh = 150 + rng.random() * 150; top = 400 - bh
        col_ = cols[i % len(cols)]
        rrect(cc, bx, top, bw - 10, bh + 10, 14, col_)
        rrect(cc, bx - 6, top - 14, bw + 2, 26, 12, mixc(col_, "#6A3A5A", 0.3))
        wy = top + 34
        while wy < 330:
            wx = bx + 22
            while wx < bx + bw - 60:
                rrect(cc, wx, wy, 34, 40, 8, "#FFFFFF"); rrect(cc, wx + 4, wy + 4, 26, 32, 6, "#8FD3FF")
                wx += 56
            wy += 62
        bx += bw; i += 1
    for tx in (70, 420, 880, 1210):
        rrect(cc, tx - 9, 350, 18, 60, 6, "#9A6A42")
        for dx, dy, r in ((-30, 0, 34), (0, -26, 42), (30, 2, 32)):
            ball(cc, tx + dx, 340 + dy, r, r, "#5FC55A")
    # uzak kaldirim
    rrect(cc, 0, 398, W, 56, 0, "#D9D3E3"); rrect(cc, 0, 444, W, 10, 0, "#AFA8BF")
    # yol
    rrect(cc, 0, 454, W, 172, 0, "#5C5F70")
    for x in range(20, W, 120):
        if not (430 < x < 800): rrect(cc, x, 534, 66, 10, 4, "#FFE680")
    # yaya gecidi
    for k in range(6):
        y = 464 + k * 27
        rrect(cc, 486 + k * -5, y, 308 + k * 10, 16, 4, "#FFFFFF")
    # yakin kaldirim
    rrect(cc, 0, 626, W, 10, 0, "#AFA8BF"); rrect(cc, 0, 636, W, H - 636, 0, "#E4DEEC")
    cc.set_line_width(3); col(cc, "#C9C2D6")
    for x in range(0, W + 90, 90):
        cc.move_to(x, 640); cc.line_to(x - 26, H)
    cc.stroke()

def car(c, x, y, color, s=1.0, t=0.0, roll=0.0, flip=False, eyes=True, look=0.0):
    """(x,y)=tekerlek alti orta"""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    shadow(c, 0, 0, 130, 0.25)
    dark = mixc(color, "#3A2060", 0.28)
    # kabin
    c.new_path(); c.move_to(-78, -82); c.curve_to(-66, -150, -40, -158, 0, -158); c.curve_to(44, -158, 62, -140, 84, -82); c.close_path()
    col(c, color); c.fill_preserve(); col(c, dark); c.set_line_width(5); c.stroke()
    for wx, ww in ((-58, 50), (6, 50)):
        rrect(c, wx, -142, ww, 52, 14, "#CDEFFF", 1, "#FFFFFF", 4)
    # govde
    rrect(c, -126, -96, 252, 70, 30, color, 1, dark, 5)
    rrect(c, -112, -88, 224, 16, 8, "#FFFFFF", 0.35)
    ell(c, 118, -66, 11, 15, "#FFF3A0"); ell(c, -120, -62, 7, 12, "#FF5C5C")
    if eyes:
        for ex in (64, 96):
            ell(c, ex, -62, 11, 13, "#FFFFFF"); ell(c, ex + 2 + look, -61, 6.5, 8, INK); ell(c, ex + 4 + look, -65, 2.4, 2.6, "#FFFFFF")
        curve(c, [(66, -42), (74, -34), (86, -34), (94, -42)], INK, 4)
    for wx in (-72, 72):
        ell(c, wx, -26, 30, 30, "#2B2B3C"); ell(c, wx, -26, 14, 14, "#D9DCE8")
        for k in range(3):
            a = roll + k * 2.094
            curve(c, [(wx, -26), (wx + math.cos(a) * 4, -26 + math.sin(a) * 4), (wx + math.cos(a) * 8, -26 + math.sin(a) * 8), (wx + math.cos(a) * 12, -26 + math.sin(a) * 12)], "#70768F", 3.5)
    c.restore()

def traffic(c, t, mode, t0=0.0):
    """mode: 'go' arabalar gecer, 'slow' yavaslar, 'stop' cizgide bekler"""
    if mode == "go":
        for i, (colr, off) in enumerate((("#FF6B6B", 0), ("#4DA3FF", 560), ("#B07CFF", 1120))):
            x = (off + t * 260) % (W + 620) - 260
            car(c, x, 575, colr, 0.9, t, x / 30)
    else:
        u = 1.0 if mode == "stop" else ease_out(seg(t, t0, t0 + 3.5))
        for colr, sx, ex in (("#FF6B6B", 40, 340), ("#4DA3FF", -290, 60)):
            x = lerp(sx, ex, u)
            car(c, x, 575, colr, 0.9, t, x / 30, look=2)
        car(c, lerp(1260, 960, u), 540, "#FFB020", 0.8, t, -lerp(1260, 960, u) / 24, flip=True, look=2)

def bigsign(c, s, color, x, t, k):
    if k <= 0.02: return
    plate_text(c, s, x, 112, 76, color, k * (1 + 0.03 * math.sin(t * 7)))

# ---------------- ikonlar
def hand_icon(c, x, y, r, color=RED):
    ell(c, x, y, r * .82, r * .82, color)
    rrect(c, x - r * .34, y - r * .12, r * .68, r * .6, r * .26, "#FFFFFF")
    for i, h in enumerate((0.34, 0.46, 0.48, 0.38)):
        rrect(c, x - r * .34 + i * r * .175, y - r * .12 - h * r, r * .15, h * r + r * .2, r * .07, "#FFFFFF")
    c.save(); c.translate(x - r * .3, y + r * .2); c.rotate(-0.8); rrect(c, -r * .09, -r * .36, r * .18, r * .4, r * .09, "#FFFFFF"); c.restore()

def walk_icon(c, x, y, r, color=GRN, t=0.0):
    ell(c, x, y, r * .82, r * .82, color)
    sw = math.sin(t * 8) * 0.08
    def limb(a, b, lw):
        curve(c, [a, a, b, b], "#FFFFFF", lw)
    ell(c, x + r * .06, y - r * .44, r * .14, r * .14, "#FFFFFF")
    limb((x, y - r * .22), (x - r * .05, y + r * .12), r * .17)
    limb((x - r * .05, y + r * .12), (x + r * (.22 + sw), y + r * .5), r * .13)
    limb((x - r * .05, y + r * .12), (x - r * (.3 + sw), y + r * .48), r * .13)
    limb((x, y - r * .18), (x + r * (.3 - sw), y + r * .04), r * .1)
    limb((x, y - r * .18), (x - r * (.3 - sw), y), r * .1)

# ---------------- sahneler
from senaryo3 import TRAFIK as L
L = [list(s) for s in L]
L[2][2] = "Kırmızı ışıkta karşıya geçmeyiz, bekleriz."

s0 = title_scene("Trafik Işıkları", "Pamuk ve Maviş", L[0], "gun", "#E0457B",
                 extra=lambda x: lamp(x.c, 1160, 690, 0.55, tuple(int(x.t * 1.6) % 3 == i for i in range(3)), x.t, pole=150))

def park_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#BDE6FF"), (1, "#EAF8FF")]); cc.rectangle(0, 0, W, H); cc.fill()
    for bx, by, r in ((120, 600, 210), (420, 650, 190), (900, 640, 230), (1190, 590, 200)):
        ell(cc, bx, by, r, r * .7, "#A8E08F")
    rrect(cc, 0, 600, W, 120, 0, "#7FCF62")

def f1(x):
    c, t = x.c, x.t
    layer(c, "tr_park", park_bg)
    Ln = x.cues.lens[1]
    on = [t >= x.at(1) + Ln * f for f in (0.0, 0.34, 0.62)]
    camera(c, 1.0 + 0.06 * ease_io(seg(t, 0, x.dur)), 640, 330)
    lamp(c, 640, 680, 1.25, tuple(on), t, pole=150)
    for i, (nm, colr) in enumerate((("Kırmızı", RED), ("Sarı", "#E8A800"), ("Yeşil", GRN))):
        yy = 680 - 1.25 * (150 + 270 - i * 107)
        plate_text(c, nm, 935, yy + 16, 46, colr, pop(t, x.at(1) + Ln * (0.0, 0.34, 0.62)[i]))
    pamuk(c, 300, 690, 1.0, t, "happy", "point_r" if t > x.at(0) + 0.6 else "down", x.m, look=(4, -2))
    tospik(c, 1140, 690, 0.8, t, 0, flip=True)
s1 = scene(L[1], f1, gaps=[0.7, 0.5], tail=1.6, sfx=[(0, "pop"), (1, "ding")], wipe="#2E9BFF")

def f2(x):
    c, t = x.c, x.t
    layer(c, "tr_street", street_bg)
    lamp(c, 872, 448, 0.66, (True, False, False), t)
    traffic(c, t, "go")
    pamuk(c, 660, 712, 0.72, t, "happy", "up" if t > x.at(3) and t < x.end(3) + 0.3 else "down", x.m, look=(-3, -3))
    tospik(c, 520, 710, 0.62, t, 0)
    hand_icon(c, 1130, 300, 110 * pop(t, x.at(1)) if pop(t, x.at(1)) > 0.03 else 0.01) if t > x.at(1) else None
    bigsign(c, "DUR!", RED, 640, t, pop(t, x.at(1)))
s2 = scene(L[2], f2, gaps=[0.9, 0.7, 0.7, 0.6], tail=2.2, sfx=[(0, "pop"), (1, "ding"), (3, "boing")], wipe="#FF3B4E")

def f3(x):
    c, t = x.c, x.t
    layer(c, "tr_street", street_bg)
    lamp(c, 872, 448, 0.66, (False, True, False), t)
    traffic(c, t, "slow", 0.4)
    pamuk(c, 660, 712, 0.72, t, "think" if t > x.at(2) else "happy", "down", x.m, look=(-3, -3))
    tospik(c, 520, 710, 0.62, t, 0)
    bigsign(c, "BEKLE...", "#D99400", 640, t, pop(t, x.at(1)))
    if t > x.at(2): dots(c, t, x.at(2), 1090, 330, "#D99400", 3, 0.7)
s3 = scene(L[3], f3, gaps=[0.6, 0.8, 0.5], tail=2.0, sfx=[(0, "pop"), (1, "ding")], wipe="#FFC61A")

def arrow(c, x, y, dirx, t, k):
    if k <= 0.02: return
    c.save(); c.translate(x + dirx * 16 * math.sin(t * 8), y); c.scale(dirx * k, k)
    poly(c, [(-90, -30), (10, -30), (10, -70), (100, 0), (10, 70), (10, 30), (-90, 30)], "#2E9BFF", 1, "#FFFFFF", 8)
    c.restore()

def f4(x):
    c, t = x.c, x.t
    layer(c, "tr_street", street_bg)
    lamp(c, 872, 448, 0.66, (False, False, True), t)
    traffic(c, t, "stop")
    L2 = x.cues.lens[2]
    a, b, d = x.at(2), x.at(2) + L2 * 0.36, x.at(2) + L2 * 0.66
    lx = 0 if t < a else (-7 if t < b else (7 if t < d else -7))
    if t > x.end(2) + 0.4: lx = 0
    lift, sq = hop(t, x.at(0) + 0.1, 70, 0.5, 2)
    pamuk(c, 640, 712, 0.8, t, "laugh" if t < x.at(1) else "happy", "up" if t < x.at(1) else "down", x.m, lift, sq, look=(lx, 0), tilt=lx * 0.008)
    tospik(c, 470, 710, 0.62, t, 0, flip=lx < 0)
    if t < x.at(2):
        bigsign(c, "GEÇ!", "#16A34A", 640, t, pop(t, x.at(1)))
        if t > x.at(1): walk_icon(c, 1130, 300, 110 * min(1.0, max(0.02, pop(t, x.at(1)))), t=t)
    else:
        lab = "Sola bak" if t < b else ("Sağa bak" if t < d else "Tekrar sola bak")
        plate_text(c, lab, W / 2, 112, 68, "#2E9BFF", 1.0)
        if t < x.end(2) + 0.4:
            arrow(c, 300 if lx < 0 else 980, 250, -1 if lx < 0 else 1, t, 1.0)
s4 = scene(L[4], f4, gaps=[0.6, 0.9, 0.6], tail=1.8, sfx=[(0, "chime"), (1, "ding"), (2, "pop")], wipe="#22C55E")

def f5(x):
    c, t = x.c, x.t
    layer(c, "tr_street", street_bg)
    lamp(c, 872, 448, 0.66, (False, False, True), t)
    traffic(c, t, "stop")
    k = seg(t, x.at(1) - 0.2, x.end(2) + 2.0)
    y = lerp(715, 452, k); s = lerp(1.0, 0.62, k)
    moving = 0.001 < k < 0.999
    if t < x.at(1):
        a = 0.3 + 0.3 * math.sin(t * 7)
        for j in range(6):
            rrect(c, 486 - j * 5, 464 + j * 27, 308 + j * 10, 16, 4, "#FFE14D", a)
    gap = 66 * s
    pamuk(c, 640 + gap + 14, y, 0.82 * s, t, "happy", "point_l" if t > x.at(2) - 0.2 else "down", 0.0, walk=t * 8 if moving else None, shirt="#B07CFF", scarf="#FF6B8B")
    pamuk(c, 640 - gap, y, 0.6 * s, t, "laugh" if t > x.at(2) else "happy", "point_r" if t > x.at(2) - 0.2 else "down", x.m, walk=t * 9 if moving else None)
    plate_text(c, "Yaya Geçidi" if t < x.at(2) else "El ele geçiyoruz!", W / 2, 100, 62, "#7A55C8", pop(t, 0.6))
s5 = scene(L[5], f5, gaps=[0.6, 0.6, 0.6], tail=2.4, sfx=[(0, "pop"), (2, "chime")], wipe="#C084FC")

def qz_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFF6C9"), (1, "#DDF0FF")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(33)
    for i in range(30):
        poly(cc, kit.star_pts(rng.random() * W, rng.random() * H, 10 + rng.random() * 14, rng.random() * 3, 5, 0.5), ("#FFFFFF", "#FFD93B", "#FFB3D1")[i % 3], 0.6)

def f6(x):
    c, t = x.c, x.t
    layer(c, "tr_qz", qz_bg)
    if t < x.at(1) - 0.3:
        plate_text(c, "Oyun Zamanı!", W / 2, 340, 100, "#7A55C8", pop(t, 0.4))
        pamuk(c, 640, 712, 0.8, t, "laugh", "up", x.m)
        return
    second = t >= x.at(3) - 0.2
    qi, ai = (3, 4) if second else (1, 2)
    good = 1 if second else 0
    lamp(c, 150, 700, 0.8, (not second, False, second), t, pole=190)
    def icon(i, cx, cy, r, hl):
        if i == 0: hand_icon(c, cx, cy - 14, 112)
        else: walk_icon(c, cx, cy - 14, 112, t=t if hl else 0)
        text(c, ("Dur", "Geç")[i], cx, cy + 122, 40, INK)
    quiz_cards(x, qi, ai, 2, [480, 830], 390, 158, icon, good, None, "Yeşil yanınca?" if second else "Kırmızı yanınca?", "#16A34A" if second else RED, 0)
    pamuk(c, 1140, 705, 0.65, t, "laugh" if t > x.at(ai) else "think", "up" if t > x.at(ai) else "down", x.m)
s6 = scene(L[6], f6, gaps=[0.6, 2.8, 0.9, 2.8, 0.6], tail=1.8, sfx=[(1, "pop"), (2, "chime"), (3, "pop"), (4, "chime")], wipe="#FFB3D1")

def st_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#2B1B5C"), (1, "#7A45B0")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(2)
    for i in range(70):
        ell(cc, rng.random() * W, rng.random() * 500, 2.5, 2.5, "#FFFFFF", 0.7)
    lin(cc, 0, 610, 0, H, [(0, "#5C3AA0"), (1, "#3A2470")]); cc.rectangle(0, 610, W, 110); cc.fill()

def f7(x):
    c, t = x.c, x.t
    layer(c, "tr_st", st_bg)
    Ln1 = x.cues.lens[1]
    if t < x.at(1): on = tuple(int(t * 2.5) % 3 == i for i in range(3))
    elif t < x.at(1) + Ln1 * 0.55: on = (True, False, False)
    elif t < x.at(2): on = (False, True, False)
    elif t < x.end(2) + 0.3: on = (False, False, True)
    else: on = (True, True, True)
    lift = abs(math.sin(t * 5.2)) * 14
    lamp(c, 640, 668 - lift, 1.12, on, t, faces=True, pole=130, mouth=x.m, tilt=0.07 * math.sin(t * 2.6))
    pamuk(c, 270, 700, 1.0, t, "laugh", "up", x.m, abs(math.sin(t * 5.2)) * 40, 0, tilt=0.06 * math.sin(t * 5.2))
    tospik(c, 1010, 702, 0.9, t, 0, flip=True)
    fishbowl(x.f, 1170, 500, 62, t, stand=False)
    lab, colr = "Trafik şarkısı", "#7A55C8"
    if t >= x.at(1): lab, colr = ("Kırmızıda dur!", RED) if t < x.at(1) + Ln1 * 0.55 else ("Sarıda bekle!", "#D99400")
    if t >= x.at(2): lab, colr = "Yeşilde yürü!", "#16A34A"
    plate_text(c, lab, 270, 130, 58, colr, 1.0)
    for k in range(4):
        u = (t * 0.6 + k / 4) % 1
        text(c, "♪♫"[k % 2], 860 + k * 80 + 20 * math.sin(t * 2 + k), 300 - 200 * u, 56, "#FFE066", a=1 - u)
s7 = scene(L[7], f7, gaps=[1.0, 0.6, 0.5], tail=2.6, sfx=[(0, "pop"), (1, "boing"), (2, "boing")], wipe="#FFC61A")

s8 = outro_scene(L[8], "gun")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
NAME = "20261228_trafik_isiklari"
EPISODES = [(NAME, SCENES, 1280, 720, 81)]

def cover(f):
    c = f.c
    layer(c, "tr_street", street_bg)
    lamp(c, 1070, 700, 0.95, (True, False, False), 1.0, faces=True, pole=130)
    car(c, 170, 590, "#4DA3FF", 1.0, 0, 0)
    pamuk(c, 500, 712, 1.25, 1.0, "laugh", "wave", 0.6)
    tospik(c, 770, 705, 0.85, 1.0, 0.3)
COVERS = {NAME: cover}
