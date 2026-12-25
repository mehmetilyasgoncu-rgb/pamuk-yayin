"""25 Aralik - uzun video 1: Pamuk'un Sebze Corbasi (hikayeli, 5 sebze)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
from kit import carrot, basket_back, basket_front

# ------------------------------------------------------------ sebzeler (merkez 0,0 ; ~160 px)
def face(c, x, y, s=1.0, t=0.0, joy=False):
    blink = (t + x * 0.01) % 3.1 < 0.12
    for sx in (-1, 1):
        ex = x + sx * 19 * s
        if blink or joy:
            curve(c, [(ex - 8 * s, y + 2 * s), (ex - 4 * s, y - 8 * s), (ex + 4 * s, y - 8 * s), (ex + 8 * s, y + 2 * s)], INK, 4 * s)
        else:
            ell(c, ex, y, 8 * s, 10 * s, INK); ell(c, ex + 2.6 * s, y - 3.5 * s, 3 * s, 3 * s, "#FFFFFF")
        ell(c, x + sx * 36 * s, y + 14 * s, 9 * s, 6 * s, "#FF7F9F", 0.6)
    curve(c, [(x - 11 * s, y + 13 * s), (x - 6 * s, y + 25 * s), (x + 6 * s, y + 25 * s), (x + 11 * s, y + 13 * s)], INK, 4 * s)

def havuc(c, x, y, s=1.0, t=0, f=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx, r in ((-18, -0.5), (0, 0), (18, 0.5)):
        c.save(); c.translate(dx * 0.6, -68); c.rotate(r + 0.06 * math.sin(t * 3 + dx)); ball(c, 0, -30, 13, 36, "#4FC04F", line="#2F8F3A"); c.restore()
    c.new_path(); c.move_to(-48, -56); c.curve_to(-44, -84, 44, -84, 48, -56); c.curve_to(42, 0, 16, 72, 0, 100); c.curve_to(-16, 72, -42, 0, -48, -56); c.close_path()
    lin(c, -48, 0, 48, 0, [(0, "#FFB04A"), (0.6, "#FF8A1F"), (1, "#E86F0C")]); c.fill_preserve(); col(c, "#C95E05"); c.set_line_width(4); c.stroke()
    for yy, w in ((28, 16), (52, 11)):
        curve(c, [(-w, yy), (-w * 0.4, yy + 5), (w * 0.2, yy + 5), (w * 0.6, yy + 2)], "#C95E05", 3)
    if f: face(c, 0, -36, 1.0, t)
    c.restore()

def domates(c, x, y, s=1.0, t=0, f=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    ball(c, 0, 6, 76, 68, "#EE3B36", "#FF9B86", "#C41F2E", "#A81B28", 4)
    ell(c, -38, -26, 15, 10, "#FFFFFF", 0.55)
    for a in (-1.35, -0.68, 0, 0.68, 1.35):
        c.save(); c.translate(0, -56); c.rotate(a); ball(c, 0, -15, 9, 24, "#3FB24A", line="#27832F", lw=2.5); c.restore()
    curve(c, [(0, -58), (0, -72), (4, -82), (12, -86)], "#27832F", 8)
    if f: face(c, 0, 0, 1.15, t)
    c.restore()

def patates(c, x, y, s=1.0, t=0, f=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-84, 4); c.curve_to(-88, -58, -26, -72, 18, -56); c.curve_to(66, -48, 92, -18, 82, 22)
    c.curve_to(68, 66, -4, 70, -40, 54); c.curve_to(-72, 48, -82, 32, -84, 4); c.close_path()
    g = cairo.RadialGradient(-28, -24, 8, 0, 0, 110)
    g.add_color_stop_rgb(0, *rgb("#F6D79A")); g.add_color_stop_rgb(1, *rgb("#BC8845"))
    c.set_source(g); c.fill_preserve(); col(c, "#8F622E"); c.set_line_width(4); c.stroke()
    for dx, dy in ((-52, -22), (46, -28), (56, 24), (-50, 28), (8, 46), (10, -44)):
        ell(c, dx, dy, 6, 3.5, "#9C6E36", 0.75)
    if f: face(c, 0, -2, 1.1, t)
    c.restore()

def misir(c, x, y, s=1.0, t=0, f=True, husk=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ball(c, 0, -8, 46, 90, "#FFD629", "#FFF38A", "#F0AE0A", "#D99500", 3)
    for row in range(-5, 6):
        for k in (-2, -1, 0, 1, 2):
            px = k * 17; py = -8 + row * 15
            if (px / 44) ** 2 + ((py + 8) / 86) ** 2 < 0.8 and not (f and abs(row + 1) < 3 and abs(k) < 3):
                ball(c, px, py, 8, 7, "#FFCB1F", "#FFF08A")
    for sx in (-1, 1):
        c.save(); c.translate(sx * 8, 88); c.rotate(sx * (1 - husk) * 1.15)
        c.new_path(); c.move_to(-sx * 8, 4); c.curve_to(sx * 70, -20, sx * 62, -110, sx * 24, -132); c.curve_to(sx * 40, -70, sx * 20, -30, -sx * 8, 4); c.close_path()
        col(c, "#6CC24A"); c.fill_preserve(); col(c, "#3F8F2F"); c.set_line_width(4); c.stroke(); c.restore()
    rrect(c, -11, 82, 22, 30, 8, "#4FA63A")
    if f: face(c, 0, -20, 0.95, t)
    c.restore()

def bezelye(c, x, y, s=1.0, t=0, open_=1.0, n=5, f=True, show=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-132, -8); c.curve_to(-80, 66, 80, 66, 132, -8); c.curve_to(80, 16, -80, 16, -132, -8); c.close_path()
    lin(c, 0, -10, 0, 60, [(0, "#8BD84E"), (1, "#469A2E")]); c.fill()
    m = n if show is None else show
    for i in range(min(n, m)):
        px = (i - (n - 1) / 2) * 44; py = 8 - 10 * open_ + 3 * math.sin(t * 3 + i)
        ball(c, px, py, 23, 23, "#83D63E", "#D8FF9E", "#4E9E25", "#3F8A1E", 2.5)
        if f:
            for ex in (-7, 7): ell(c, px + ex, py - 3, 3.4, 4.4, INK)
            curve(c, [(px - 6, py + 6), (px - 3, py + 12), (px + 3, py + 12), (px + 6, py + 6)], INK, 2.4)
    c.new_path(); c.move_to(-132, -8); c.curve_to(-80, 66, 80, 66, 132, -8); c.curve_to(80, 36 + (1 - open_) * -40, -80, 36 + (1 - open_) * -40, -132, -8); c.close_path()
    lin(c, 0, 0, 0, 60, [(0, "#74C63C"), (1, "#3C8A28")]); c.fill_preserve(); col(c, "#2F7420"); c.set_line_width(4); c.stroke()
    curve(c, [(130, -8), (150, -22), (146, -40), (160, -46)], "#2F7420", 6)
    c.restore()

VEG = [("Havuç", havuc, "#FF8A1F"), ("Domates", domates, "#E8333A"), ("Patates", patates, "#B9853F"), ("Mısır", misir, "#E5A800"),
       ("Bezelye", lambda c, x, y, s=1.0, t=0: bezelye(c, x, y, s * 0.68, t), "#4E9E25")]

# ------------------------------------------------------------ mekanlar
def garden(c, t, sun_=True):
    outdoor(c, t, "gun", sun_xy=(1130, 105) if sun_ else None, ground=420)
    def fence(cc):
        for i in range(0, 1300, 62):
            rrect(cc, i, 372, 26, 108, 12, "#F3D9A4", 1, "#B98F55", 3)
        rrect(cc, -10, 398, 1300, 16, 8, "#E8C58A"); rrect(cc, -10, 444, 1300, 16, 8, "#E8C58A")
        lin(cc, 0, 540, 0, 720, [(0, "#A8713F"), (1, "#73482A")]); cc.new_path(); cc.move_to(-10, 560)
        for x in range(-10, 1310, 40): cc.line_to(x, 556 + 7 * math.sin(x * 0.04))
        cc.line_to(1290, 730); cc.line_to(-10, 730); cc.close_path(); cc.fill()
        rng = random.Random(11)
        for _ in range(130):
            ell(cc, rng.random() * W, 575 + rng.random() * 140, 3 + rng.random() * 7, 2 + rng.random() * 4, "#5C371F", 0.6)
    layer(c, "fence", fence)

FRAME = [None]
def kitchen(x, t):
    FRAME[0] = x.f; c = x.c
    def bg(cc):
        lin(cc, 0, 0, 0, 500, [(0, "#FFE7C2"), (1, "#FFD6A8")]); cc.rectangle(0, 0, W, 500); cc.fill()
        for gx in range(0, W, 80):
            for gy in range(300, 500, 66):
                rrect(cc, gx + 3, gy + 3, 74, 60, 10, "#FFF6E6" if (gx // 80 + gy // 66) % 2 else "#FFEBCB")
        rrect(cc, 70, 60, 300, 210, 18, "#FFFFFF")
        lin(cc, 0, 70, 0, 260, [(0, "#79C6FF"), (1, "#D8F1FF")]); cc.rectangle(84, 74, 272, 182); cc.fill()
        ball(cc, 300, 124, 30, 30, "#FFD43B", "#FFF7B8", "#FFB224")
        kit.cloud(cc, 170, 150, 0.6)
        _h = 200
        cc.new_path(); cc.move_to(84, 256); cc.curve_to(150, 190, 240, 240, 356, 205); cc.line_to(356, 256); cc.close_path(); col(cc, "#77CE5A"); cc.fill()
        rrect(cc, 214, 66, 12, 198, 5, "#FFFFFF"); rrect(cc, 76, 158, 288, 12, 5, "#FFFFFF")
        for px, cl in ((880, "#FF8A65"), (1000, "#4FC3F7"), (1120, "#AED581")):
            rrect(cc, px - 3, 58, 6, 60, 3, "#8D6E63"); ball(cc, px, 150, 46, 40, cl, line="#00000030"); rrect(cc, px - 34, 110, 68, 14, 7, mixc(cl, "#000000", 0.2))
        rrect(cc, 820, 44, 360, 18, 9, "#B98556")
        lin(cc, 0, 500, 0, 720, [(0, "#C98F5A"), (1, "#9C6638")]); cc.rectangle(0, 500, W, 220); cc.fill()
        rrect(cc, -10, 488, W + 20, 30, 12, "#F4E3CC", 1, "#C9A87A", 3)
        for dx in range(60, W, 250):
            rrect(cc, dx, 546, 210, 160, 14, "#B47C4A", 1, "#86572F", 4); ell(cc, dx + 105, 572, 34, 9, "#F4D9A6")
    layer(c, "kitchen", bg)
    fishbowl(FRAME[0], 1184, 428, 60, t)

def pot(c, x, y, s=1.0, t=0, soup=0.0, stir=None, steam=0.0):
    """(x,y)=taban ortasi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -6, 340, 24, 10, "#555A6B")
    for i in range(-3, 4):
        h = 22 + 8 * math.sin(t * 13 + i * 2)
        ball(c, i * 42, 0 - h * 0.25, 11, h * 0.6, "#4AA3FF", "#D6F0FF", "#2E6BE0")
    for sx in (-1, 1):
        rrect(c, sx * 178 - 30, -150, 60, 30, 15, "#C33A45", 1, "#8E2230", 4)
    c.new_path(); c.move_to(-170, -172); c.line_to(170, -172); c.line_to(152, -28); c.curve_to(148, -6, 120, -4, 100, -4); c.line_to(-100, -4); c.curve_to(-140, -4, -150, -10, -152, -28); c.close_path()
    lin(c, -170, 0, 170, 0, [(0, "#FF7A73"), (0.45, "#E8474F"), (1, "#B82F3C")]); c.fill_preserve(); col(c, "#8E2230"); c.set_line_width(5); c.stroke()
    ell(c, 0, -172, 170, 34, "#8E2230")
    ell(c, 0, -171, 156, 27, mixc("#BFE3FF", "#F5A63C", clamp(soup)))
    for i in range(9):
        k = (t * 1.3 + i * 0.37) % 1
        ell(c, -120 + i * 30, -171 + 8 * math.sin(i * 2), 9 * math.sin(k * math.pi), 6 * math.sin(k * math.pi), "#FFFFFF", 0.65)
    if stir is not None:
        sx = math.sin(stir) * 90; sy = math.cos(stir) * 12
        c.save(); c.translate(sx, -170 + sy); c.rotate(0.28 + math.sin(stir) * 0.12)
        rrect(c, -10, -190, 20, 190, 9, "#D9A15B", 1, "#9A6430", 3); c.restore()
    if steam > 0:
        for i in range(5):
            k = (t * 0.45 + i * 0.2) % 1; sx = -100 + i * 50
            curve(c, [(sx, -210 - k * 130), (sx - 24, -240 - k * 130), (sx + 24, -268 - k * 130), (sx, -300 - k * 130)], "#FFFFFF", 14, (1 - k) * 0.75 * steam)
    heart_ = kit.heart
    heart_(c, 0, -88, 0.5, "#FFFFFF")
    c.restore()

def soil_mound(c, x, y, s=1.0):
    ball(c, x, y, 92 * s, 30 * s, "#8E5C33", "#B98556", "#6B4225")

def dirt(c, t0, x, y, n=18, seed=4):
    if t0 <= 0 or t0 > 1.1: return
    rng = random.Random(seed)
    for i in range(n):
        a = -math.pi * (0.15 + 0.7 * rng.random()); v = 220 + rng.random() * 260
        ell(c, x + math.cos(a) * v * t0, y + math.sin(a) * v * t0 + 700 * t0 * t0, 9, 8, "#7A4C2A", clamp(1.3 - t0))

def name_tag(x, i, name, color):
    x.c.save(); x.c.identity_matrix()
    plate_text(x.c, name, W / 2, 112, 76, color, pop(x.t, x.at(i) + 0.1))
    x.c.restore()

def fly(k, p0, p1, h=220):
    k = clamp(k); e = ease_io(k)
    return lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - h * 4 * k * (1 - k)

def basket_with(c, x, y, t, items, s=1.0):
    basket_back(c, x, y, s)
    for i, fn in enumerate(items):
        fn(c, x + (i - 2) * 44 * s, y - (84 + (i % 2) * 14) * s, 0.42 * s, t)
    basket_front(c, x, y, s)

# ------------------------------------------------------------ sahneler
L0 = ["Merhaba! Ben Pamuk.", "Bu da arkadaşım Tospik. Karnı çok acıkmış.", "Haydi ona sıcacık bir sebze çorbası yapalım!"]
s0 = title_scene("Sebze Çorbası", "Pamuk ve Maviş", L0, "gun", "#2E8B3E")

L1 = ["Çorbamız için beş sebze lazım.", "Havuç, domates, patates, mısır ve bezelye.", "Sepetimi aldım. Haydi bahçeye gidelim!"]
def f1(x):
    c, t = x.c, x.t
    garden(c, t)
    walk_off = seg(t, x.at(2) + 0.6, x.dur)
    for i, (nm, fn, cl) in enumerate(VEG):
        k = pop(t, x.at(1) + i * 0.62) if t < x.at(2) else 1 - seg(t, x.at(2), x.at(2) + 0.4)
        cx = 180 + i * 230
        if card(c, cx, 210, 96, k):
            c.save(); c.translate(cx, 215); c.scale(k, k); fn(c, 0, 0, 0.62, t); c.restore()
    if t < x.at(1):
        plate_text(c, "5 sebze", W / 2, 210, 90, "#2E8B3E", pop(t, x.at(0) + 0.5))
    px = 330 + 1100 * walk_off
    pamuk(c, px, 660, 0.92, t, "happy", "hold", x.m, walk=t * 10 if walk_off > 0 else None,
          hold=lambda cc: basket_with(cc, 0, -40, t, [], 0.55))
    tospik(c, 900 + 900 * walk_off, 668, 0.9, t, 0, flip=True, walk=t * 9 if walk_off > 0 else None)
    butterfly(c, t, 640, 420, "#FF8FC0", 0.5, 260)
s1 = scene(L1, f1, sfx=[(1, "pop"), (2, "ding")], tail=2.0, wipe="#7ED65A")

# 2) havuc: topraktan cek
L2 = ["Bakın! Toprağın içinde yeşil yapraklar var.", "Benimle birlikte çekelim. Bir, iki, üç!", "Bu bir havuç! Havuç turuncu renklidir.", "Havuç toprağın altında büyür. Sepete koyalım."]
def f2(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.12 * ease_io(seg(t, x.at(0), x.at(1))) - 0.12 * ease_io(seg(t, x.at(2), x.at(2) + 0.8)), 640, 520)
    garden(c, t)
    out_t = x.end(1) - 0.15
    k = ease_out(seg(t, out_t, out_t + 0.5))
    tug = math.sin(t * 22) * 6 * (x.at(1) < t < out_t)
    bk = seg(t, x.at(3) + 1.8, x.at(3) + 2.7)
    hx, hy = 660 + tug, lerp(612, 340, k)
    if bk > 0: hx, hy = fly(bk, (660, 340), (980, 560))
    basket_back(c, 990, 650, 0.9)
    if k < 0.02:
        for dx, r in ((-18, -0.5), (0, 0), (18, 0.5)):
            c.save(); c.translate(660 + dx * 0.6 + tug, 590); c.rotate(r + 0.08 * math.sin(t * 3 + dx)); ball(c, 0, -34, 14, 40, "#4FC04F", line="#2F8F3A"); c.restore()
        soil_mound(c, 660, 605)
    else:
        soil_mound(c, 660, 605)
        havuc(c, hx, hy, lerp(1.5, 0.5, bk), t)
    basket_front(c, 990, 650, 0.9)
    dirt(c, t - out_t, 660, 600)
    confetti(c, t - out_t - 0.1, 660, 300)
    pulling = x.at(1) < t < out_t
    lift, sq = hop(t, out_t + 0.2, 70, 0.55, 2)
    pamuk(c, 300, 660, 1.05, t, "surprise" if t < x.at(1) else ("laugh" if 0 < t - out_t < 1.3 else "happy"),
          "point_r" if (t < x.at(1) or pulling) else ("up" if t - out_t < 1.3 and k > 0 else "down"),
          x.m, lift, sq, tilt=-0.14 - 0.05 * math.sin(t * 22) if pulling else 0.0, look=(4, 2))
    if pulling:
        n = min(3, 1 + int(seg(t, x.at(1) + x.cues.lens[1] * 0.52, out_t) * 3))
        if t > x.at(1) + x.cues.lens[1] * 0.52:
            plate_text(c, str(n), 660, 300, 120, "#2E8B3E", pop(t, x.at(1) + x.cues.lens[1] * 0.52, 0.3))
    if t > x.at(2): name_tag(x, 2, "Havuç", "#E86F0C")
s2 = scene(L2, f2, gaps=[0.6, 1.2, 0.5, 0.5], tail=2.0, sfx=[(2, "chime")], wipe="#FFB04A")

# 3) domates: dalda say
L3 = ["Şimdi sırada domates var.", "Dalda kaç tane domates görüyorsun? Birlikte sayalım.", "Bir... iki... üç! Üç kırmızı domates.", "Harika saydın! Birini sepetimize alalım."]
def f3(x):
    c, t = x.c, x.t
    garden(c, t)
    rrect(c, 690, 180, 22, 420, 10, "#B98556", 1, "#86572F", 3)
    curve(c, [(700, 610), (690, 470), (720, 330), (700, 190)], "#3E9B36", 18)
    for bx, by, ex, ey in ((700, 300, 520, 270), (705, 390, 900, 330), (698, 480, 570, 440)):
        curve(c, [(bx, by), ((bx + ex) / 2, by - 40), (ex, ey - 110), (ex, ey - 62)], "#3E9B36", 10)
    for lx, ly, r in ((610, 230, -0.6), (800, 250, 0.7), (850, 460, 0.2), (540, 360, -0.3), (770, 520, 0.9), (640, 160, -1.3), (760, 170, -0.4)):
        kit.leaf(c, lx, ly + 4 * math.sin(t * 2 + lx), 0.5, "#4DBB52", r)
    pos = [(520, 290), (900, 350), (570, 462)]
    dur2 = x.cues.lens[2]
    times = [x.at(2) + dur2 * f for f in (0.02, 0.2, 0.38)]
    bk = seg(t, x.at(3) + 1.4, x.at(3) + 2.4)
    basket_back(c, 1080, 660, 0.85); havuc(c, 1040, 570, 0.4, t)
    for i, (px, py) in enumerate(pos):
        sw = math.sin(t * 2 + i * 2) * 5
        hl = seg(t, times[i], times[i] + 0.25) - seg(t, times[i] + 0.5, times[i] + 0.8)
        sc_ = 0.92 * (1 + 0.28 * hl)
        if i == 1 and bk > 0:
            px, py = fly(bk, (900, 350), (1100, 575)); sc_ = lerp(0.92, 0.45, bk); sw = 0
        domates(c, px + sw, py, sc_, t)
        if t > times[i] and bk <= 0:
            plate_text(c, str(i + 1), px + 62, py - 62, 48, "#C41F2E", pop(t, times[i], 0.3))
    basket_front(c, 1080, 660, 0.85)
    lift, sq = hop(t, x.at(3), 70, 0.55, 2)
    pamuk(c, 260, 670, 1.0, t, "think" if x.at(1) < t < x.at(2) else "happy", "point_r" if t < x.at(3) else "up", x.m, lift, sq, look=(4, -2))
    if t > x.at(0): name_tag(x, 0, "Domates", "#C41F2E")
    confetti(c, t - x.at(3), 640, 250, seed=9)
s3 = scene(L3, f3, gaps=[0.5, 1.6, 0.6, 0.5], tail=1.8, sfx=[(2, "pop"), (3, "chime")], wipe="#FF7A73")

# 4) patates: toprak alti
L4 = ["Toprağın altında kim saklanıyor?", "Kazalım bakalım. Kaz, kaz, kaz!", "Aaa! Bu bir patates! Kahverengi ve tombul.", "Günaydın patates! Haydi çorbaya."]
def f4(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.16 * ease_io(seg(t, x.at(0), x.at(0) + 1.2)) - 0.16 * ease_io(seg(t, x.at(3), x.at(3) + 0.8)), 660, 540)
    garden(c, t)
    dig = x.at(1) + x.cues.lens[1] * 0.5
    up = ease_out(seg(t, x.at(2) + 0.1, x.at(2) + 0.7))
    bk = seg(t, x.at(3) + 1.4, x.at(3) + 2.4)
    basket_back(c, 1070, 660, 0.85); havuc(c, 1030, 570, 0.4, t); domates(c, 1095, 575, 0.4, t)
    ell(c, 670, 622, 110, 30, "#4A2C18", seg(t, dig, dig + 0.4))
    if up > 0.02:
        px, py = 670, lerp(640, 430, up)
        if bk > 0: px, py = fly(bk, (670, 430), (1120, 575))
        patates(c, px, py, lerp(1.45, 0.45, bk), t)
    soil_mound(c, 670, 640 - 6 * (1 - up), 1.1 - 0.35 * up)
    if up < 0.02:
        wig = math.sin(t * 9) * 3
        for sx in (-1, 1): ell(c, 670 + sx * 24 + wig, 612, 9, 11, "#FFFFFF"); ell(c, 670 + sx * 24 + wig, 614, 5, 6, INK)
    basket_front(c, 1070, 660, 0.85)
    for i in range(3):
        dirt(c, t - (dig + i * 0.45), 670, 620, 14, 20 + i)
    digging = x.at(1) < t < x.at(2)
    pamuk(c, 370, 665, 1.05, t, "think" if t < x.at(1) else ("surprise" if x.at(2) < t < x.at(2) + 1.2 else "happy"),
          "hold" if digging else ("wave" if t > x.at(3) else "down"), x.m,
          tilt=0.18 * abs(math.sin(t * 8)) if digging and t > dig - 0.2 else 0.0, look=(5, 4))
    if t > x.at(2): name_tag(x, 2, "Patates", "#8F622E")
    elif t > x.at(0): plate_text(c, "?", 670, 440 + 10 * math.sin(t * 4), 110, "#8F622E", pop(t, x.at(0) + 0.4))
    confetti(c, t - x.at(2), 670, 320, seed=12)
s4 = scene(L4, f4, gaps=[0.9, 1.1, 0.5, 0.5], tail=1.8, sfx=[(1, "boing"), (2, "chime")], wipe="#C9975C")

# 5) misir: kabugunu soy
L5 = ["Upuzun bir bitki! Sence bunda ne yetişir?", "Yeşil kabuğunu yavaşça açalım.", "Mısır! Sarı sarı taneleri var.", "Sarı renk, güneşin rengine benzer."]
def f5(x):
    c, t = x.c, x.t
    garden(c, t)
    for px, hh, ph in ((520, 400, 0), (860, 470, 1.5), (1010, 340, 3.0)):
        sw = math.sin(t * 1.4 + ph) * 8
        curve(c, [(px, 620), (px, 500), (px + sw, 640 - hh + 80), (px + sw, 620 - hh)], "#4FA63A", 16)
        for k in range(4):
            yy = 590 - k * hh / 4.6; sx = -1 if k % 2 else 1
            curve(c, [(px + sw * k / 4, yy), (px + sx * 50, yy - 66), (px + sx * 100, yy - 50), (px + sx * 125 + sw, yy - 6)], "#66BF44", 17)
    op = ease_io(seg(t, x.at(1) + 0.4, x.end(1) + 0.3))
    big = ease_io(seg(t, x.at(1) - 0.4, x.at(1) + 0.3))
    bk = seg(t, x.end(3) + 0.3, x.end(3) + 1.2)
    basket_back(c, 1120, 665, 0.8)
    for i, fn in enumerate((havuc, domates, patates)): fn(c, 1070 + i * 46, 580, 0.36, t)
    mx, my = 700, lerp(400, 370, big)
    if bk > 0: mx, my = fly(bk, (700, 370), (1150, 560))
    misir(c, mx, my, lerp(lerp(0.85, 1.75, big), 0.4, bk), t, f=op > 0.5, husk=1 - op)
    basket_front(c, 1120, 665, 0.8)
    if t > x.at(2) and bk <= 0:
        for i in range(6):
            a = t * 0.8 + i * math.pi / 3
            twinkle(c, t, 700 + math.cos(a) * 200, 370 + math.sin(a) * 190, 20, ph=i)
    pamuk(c, 270, 670, 1.0, t, "surprise" if t < x.at(1) else ("laugh" if x.at(2) < t < x.at(2) + 1.2 else "happy"),
          "cheek" if t < x.at(1) else "point_r", x.m, look=(4, -3))
    if t > x.at(2): name_tag(x, 2, "Mısır", "#C98F00")
    confetti(c, t - x.at(2), 700, 250, seed=15)
s5 = scene(L5, f5, gaps=[1.4, 0.8, 0.4, 0.4], tail=1.8, sfx=[(1, "whoosh"), (2, "chime")], wipe="#FFD629")

# 6) bezelye: ac ve say
L6 = ["Son sebzemiz bu yeşil kapsülün içinde.", "Açıl kapsül, açıl!", "Minik minik bezelyeler! Haydi sayalım.", "Bir, iki, üç, dört, beş! Tam beş bezelye."]
def f6(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.10 * ease_io(seg(t, x.at(0), x.at(2))), 690, 380)
    garden(c, t)
    op = ease_out(seg(t, x.end(1), x.end(1) + 0.5))
    d3 = x.cues.lens[3]
    times = [x.at(3) + d3 * f for f in (0.0, 0.11, 0.22, 0.33, 0.45)]
    wig = math.sin(t * 20) * 0.03 * (x.at(1) < t < x.end(1) + 0.1)
    c.save(); c.translate(720, 390); c.rotate(wig)
    bezelye(c, 0, 0, 2.3, t, op, 5, show=None if op > 0.05 else 0)
    c.restore()
    for i in range(5):
        px = 720 + (i - 2) * 44 * 2.3
        if t > times[i]:
            h_, _ = hop(t, times[i], 60, 0.4)
            plate_text(c, str(i + 1), px, 300 - h_, 54, "#3F8A1E", pop(t, times[i], 0.3))
    pamuk(c, 230, 672, 0.98, t, "happy", "point_r" if t < x.at(3) else "up", x.m, look=(5, 0))
    if t > x.at(2): name_tag(x, 2, "Bezelye", "#3F8A1E")
    confetti(c, t - x.end(3), 720, 260, seed=18)
s6 = scene(L6, f6, gaps=[0.6, 1.0, 0.7, 0.6], tail=1.8, sfx=[(1, "boing"), (2, "pop"), (3, "ding")], wipe="#8BD84E")

# 7) quiz
L7 = ["Küçük bir oyun oynayalım!", "Hangisi kırmızı renkli? Parmağınla göster.", "Evet! Domates kırmızı.", "Peki hangisi uzun ve turuncu?", "Bildin! Havuç uzun ve turuncu.", "Toprağın altında saklanan tombul sebze hangisiydi?", "Aferin sana! Patates."]
def f7(x):
    c, t = x.c, x.t
    outdoor(c, t, "bahar", ground=520)
    groups = [(1, 2, [misir, domates, bezelye], 1), (3, 4, [havuc, patates, domates], 0), (5, 6, [misir, havuc, patates], 2)]
    g = 0 if t < x.at(3) else (1 if t < x.at(5) else 2)
    qi, ai, items, good = groups[g]
    start = x.at(qi) - 0.25
    ans = t > x.at(ai)
    for i, fn in enumerate(items):
        k = pop(t, start + i * 0.15)
        cx = 300 + i * 340
        hl = ans and i == good
        cy = 350 - (18 * abs(math.sin(t * 6)) if hl else 0)
        if card(c, cx, cy, 140 * (1.12 if hl else 1.0), k, "#FFFFFF" if not (ans and i != good) else "#E4E2EC", "#2EC27E" if hl else "#FFB800"):
            c.save(); c.translate(cx, cy + 6); c.scale(k * (1.12 if hl else 1), k * (1.12 if hl else 1))
            if fn is bezelye: bezelye(c, 0, 0, 0.78, t)
            else: fn(c, 0, 0, 1.0, t)
            c.restore()
        if hl:
            for j in range(5):
                a = t * 1.5 + j * 1.256
                twinkle(c, t, cx + math.cos(a) * 180, cy + math.sin(a) * 170, 22, ph=j)
    plate_text(c, "Hangisi?", W / 2, 120, 68, "#7A3FC4", pop(t, x.at(0) + 0.2))
    if ans: confetti(c, t - x.at(ai), 300 + good * 340, 300, seed=30 + g)
    lift, sq = hop(t, x.at(ai), 40, 0.45, 2) if ans else (0, 0)
    pamuk(c, 140, 705, 0.66, t, "laugh" if 0 < t - x.at(ai) < 1.0 else "happy", "up" if 0 < t - x.at(ai) < 1.4 else "down", x.m, lift, sq)
    if not ans and t > x.end(qi):
        for i in range(3):
            ell(c, 590 + i * 50, 600, 14, 14, "#7A3FC4" if int((t - x.end(qi)) / 0.55) >= i else "#FFFFFF")
s7 = scene(L7, f7, gaps=[0.6, 2.2, 0.8, 2.2, 0.8, 2.2, 0.6], tail=1.4, sfx=[(2, "chime"), (4, "chime"), (6, "chime")], wipe="#C084FC")

# 8) yikama
L8 = ["Sepetimiz doldu. Şimdi mutfaktayız.", "Sebzeleri pişirmeden önce güzelce yıkarız.", "Şıp şıp şıp! Tertemiz oldular.", "Kesmek ve pişirmek büyüklerin işidir."]
def f8(x):
    c, t = x.c, x.t
    kitchen(x, t)
    washing = x.at(1) + 0.5 < t < x.end(2) + 0.2
    # musluk
    curve(c, [(760, 500), (760, 250), (650, 240), (640, 300)], "#B9C3D4", 30)
    rrect(c, 618, 292, 46, 30, 8, "#9AA6BC"); rrect(c, 736, 470, 60, 30, 10, "#9AA6BC")
    if washing:
        for i in range(26):
            k = (t * 2.4 + i / 26) % 1
            kit.raindrop(c, 641 + 11 * math.sin(i * 7), 325 + k * 150, 0.55, "#6FC4FF", 0.9)
    pos = [(470, 400, havuc), (555, 440, domates), (650, 425, patates), (745, 440, misir), (840, 420, None)]
    for i, (px, py, fn) in enumerate(pos):
        k = pop(t, x.at(0) + 0.3 + i * 0.22)
        if k < 0.02: continue
        bob = 12 * math.sin(t * 7 + i * 1.3) if washing else 3 * math.sin(t * 2 + i)
        if fn: fn(c, px, py + bob, 0.62 * k, t)
        else: bezelye(c, px, py + bob, 0.5 * k, t)
    c.new_path(); c.move_to(390, 440); c.line_to(920, 440); c.curve_to(900, 540, 820, 560, 655, 560); c.curve_to(490, 560, 410, 540, 390, 440); c.close_path()
    lin(c, 0, 440, 0, 560, [(0, "#8FD8FF"), (1, "#3E9FE0")]); c.fill_preserve(); col(c, "#2A78B5"); c.set_line_width(5); c.stroke()
    rrect(c, 374, 428, 562, 28, 14, "#BFEAFF", 1, "#2A78B5", 4)
    if washing:
        rng = random.Random(int(t * 8))
        for i in range(14):
            ell(c, 400 + rng.random() * 510, 430 - rng.random() * 40, 5 + rng.random() * 9, 5 + rng.random() * 9, "#FFFFFF", 0.75)
    if x.at(2) < t < x.at(3):
        for i in range(7):
            twinkle(c, t, 450 + i * 75, 340 + 30 * math.sin(i * 3), 26, "#FFFFFF", i)
    pamuk(c, 210, 690, 1.05, t, "happy", "point_r" if t < x.at(3) else "down", x.m, look=(5, 2))
    tospik(c, 1100, 700, 0.95, t, 0, flip=True)
    if t > x.at(3):
        plate_text(c, "Ocak ve bıçak büyüklerin işi", 800, 130, 40, "#C33A45", pop(t, x.at(3)))
s8 = scene(L8, f8, tail=1.2, sfx=[(2, "splash"), (1, "splash")], wipe="#4FC3F7")

# 9) tencereye at, say
L9 = ["Bir büyüğümüz tencereyi ocağa koydu. Sebzeleri sırayla ekliyoruz.", "Bir: havuç.", "İki: domates.", "Üç: patates.", "Dört: mısır.", "Beş: bezelye!", "Beş sebzenin beşi de tencerede."]
def f9(x):
    c, t = x.c, x.t
    camera(c, 1.04, 640, 360)
    kitchen(x, t)
    soup = seg(t, x.at(1), x.at(5) + 1.0)
    fns = [havuc, domates, patates, misir, None]
    pot(c, 700, 600, 1.15, t, soup, steam=seg(t, x.at(5), x.at(6)))
    cnt = 0
    for i, fn in enumerate(fns):
        st = x.at(i + 1)
        k = seg(t, st + 0.25, st + 1.15)
        if t > st: cnt = i + 1
        if k >= 1:
            if 0 < t - st - 1.15 < 0.5:
                u = t - st - 1.15
                for j in range(9):
                    ell(c, 700 + (j - 4) * 32 * u * 3, 400 - 260 * u + 600 * u * u - 14 * (j % 3), 9, 9, "#F5A63C", 1 - u * 2)
            continue
        if t < st:
            px, py, sc_ = 240 + i * 62, 210 + (i % 2) * 20, 0.34
        else:
            px, py = fly(k, (240 + i * 62, 210), (700, 410), 130); sc_ = lerp(0.34, 0.8, math.sin(k * math.pi) ** 0.5 if k < 1 else 0) if k < 0.8 else lerp(0.8, 0.45, (k - 0.8) * 5)
        c.save(); c.translate(px, py); c.rotate(k * 5 if 0 < k < 1 else 0)
        if fn: fn(c, 0, 0, sc_, t)
        else: bezelye(c, 0, 0, sc_ * 0.75, t)
        c.restore()
    if cnt:
        plate_text(c, str(cnt), 1090, 280, 150, "#E86F0C", pop(t, x.at(cnt), 0.35))
    pamuk(c, 260, 695, 1.0, t, "laugh" if t > x.at(6) else "happy", "up" if t > x.at(6) else "point_r", x.m, look=(5, -2))
    tospik(c, 1120, 700, 0.9, t, 0, flip=True)
    confetti(c, t - x.at(6), 700, 250, seed=44)
s9 = scene(L9, f9, gaps=[0.6, 1.2, 1.2, 1.2, 1.2, 1.2, 0.5], tail=1.5, sfx=[(1, "whoosh"), (2, "whoosh"), (3, "whoosh"), (4, "whoosh"), (5, "whoosh"), (6, "chime")], wipe="#FF9F43")

# 10) tekerleme
L10 = ["Şimdi karıştırma tekerlemesi! Sen de kaşığını çevir.", "Karıştır karıştır, tencere kaynasın.", "Havuçla domates suda oynasın.", "Karıştır karıştır, mis gibi koksun.", "Tospik'in karnı güzelce doysun!", "Bir daha! Karıştır, karıştır, karıştır!"]
def f10(x):
    c, t = x.c, x.t
    camera(c, 1.06 + 0.04 * math.sin(t * 0.7), 640, 400)
    kitchen(x, t)
    on = t > x.at(1)
    spin = t * (4.2 if t < x.at(5) else 8.0) if on else 0.0
    pot(c, 690, 600, 1.2, t, 1.0, stir=spin, steam=1.0)
    for i, (fn, ph) in enumerate(((havuc, 0), (domates, 1.6), (patates, 3.1), (misir, 4.7))):
        a = spin * 0.6 + ph
        px = 690 + math.cos(a) * 150; py = 372 + math.sin(a) * 18 - 22 * abs(math.sin(t * 5 + ph))
        fn(c, px, py, 0.36, t)
    for i in range(8):
        k = (t * 0.4 + i / 8) % 1
        nx = 120 + (i * 167) % 1050; ny = 470 - k * 420
        cl = ("#FF4D6D", "#2E9BFF", "#2EC27E", "#9B5DE5")[i % 4]
        ell(c, nx, ny, 14, 11, cl, 1 - k); curve(c, [(nx + 12, ny - 2), (nx + 12, ny - 20), (nx + 12, ny - 34), (nx + 12, ny - 46)], cl, 5, 1 - k)
    bounce = abs(math.sin(t * 5.2)) * 26 if on else 0
    pamuk(c, 260, 690, 1.05, t, "laugh" if t > x.at(5) else "happy", "up" if t > x.at(5) else "point_r", x.m, bounce, 0.0, tilt=0.07 * math.sin(t * 2.6))
    tospik(c, 1110, 700 - bounce * 0.5, 1.0, t, 0, flip=True)
s10 = scene(L10, f10, gaps=[0.7, 0.35, 0.6, 0.35, 0.8, 0.5], tail=1.6, sfx=[(0, "ding"), (5, "boing")], wipe="#FF6B8B")

# 11) yemek
L11 = ["Çorbamız hazır! Sıcak, o yüzden biraz bekleyip üfleyelim.", "Füüü... füüü...", "Tospik bir kaşık aldı.", "Hımm! Çok lezzetli olmuş, dedi Tospik.", "Sebze yemek bizi güçlü ve neşeli yapar."]
def f11(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.18 * ease_io(seg(t, x.at(2), x.at(3))) - 0.18 * ease_io(seg(t, x.at(4), x.at(4) + 0.8)), 820, 470)
    kitchen(x, t)
    c.save(); c.identity_matrix(); plate_text(c, "Afiyet olsun!", W / 2, 130, 70, "#C33A45", pop(t, x.at(0) + 0.3)); c.restore()
    yum = t > x.at(3)
    pamuk(c, 370, 640, 1.05, t, "laugh" if t > x.at(4) else "happy", "up" if t > x.at(4) + 1 else "down", x.m if t < x.at(3) or yum else 0, look=(5, 2))
    tm = abs(math.sin(t * 9)) * 0.6 if x.at(2) + 0.7 < t < x.at(3) else 0.0
    h_, sq = hop(t, x.at(3) + 0.2, 40, 0.5, 3)
    tospik(c, 900, 610 - h_, 1.3, t, tm, "happy", flip=True)
    rrect(c, 140, 590, 1000, 40, 18, "#D9A15B", 1, "#9A6430", 4)
    for lx in (200, 1040): rrect(c, lx, 626, 40, 100, 12, "#B47C4A")
    for bx in (480, 760):
        ell(c, bx, 592, 104, 14, "#000000", 0.15)
        c.new_path(); c.move_to(bx - 92, 540); c.curve_to(bx - 82, 620, bx + 82, 620, bx + 92, 540); c.close_path()
        lin(c, bx - 90, 0, bx + 90, 0, [(0, "#7FD0FF"), (1, "#3B8FD8")]); c.fill()
        ell(c, bx, 540, 92, 20, "#FFFFFF"); ell(c, bx, 541, 80, 15, "#F5A63C")
        for j, cl in enumerate(("#FF7A1F", "#E8333A", "#FFD629", "#83D63E")):
            ell(c, bx - 45 + j * 30, 540 + 3 * math.sin(t * 2 + j), 9, 5, cl)
        for j in range(3):
            k = (t * 0.6 + j / 3) % 1
            sx = bx - 40 + j * 40 + (30 * k if x.at(1) < t < x.at(2) else 0)
            curve(c, [(sx, 520 - k * 80), (sx - 16, 500 - k * 80), (sx + 16, 482 - k * 80), (sx, 462 - k * 80)], "#FFFFFF", 9, (1 - k) * 0.8)
    if x.at(2) < t < x.at(3):
        k = 0.5 - 0.5 * math.cos((t - x.at(2)) * 3.4)
        c.save(); c.translate(lerp(760, 780, k), lerp(540, 505, k)); c.rotate(-0.5)
        rrect(c, -8, -80, 14, 80, 6, "#C9CFDD"); ell(c, 0, 4, 26, 16, "#C9CFDD"); ell(c, 0, 1, 18, 9, "#F5A63C"); c.restore()
    if yum:
        for i in range(6):
            kk = ((t - x.at(3)) * 0.5 + i / 6) % 1
            kit.heart(c, 900 - 120 + i * 48, 420 - kk * 220, 0.34 * (1 - kk * 0.4), "#FF6B8B")
s11 = scene(L11, f11, gaps=[0.7, 0.8, 1.4, 0.8, 0.5], tail=1.8, sfx=[(3, "chime")], wipe="#FFB04A")

# 12) tekrar
L12 = ["Bugün hangi sebzeleri öğrendik? Sen de söyle!", "Havuç.", "Domates.", "Patates.", "Mısır.", "Bezelye.", "Hepsini bildin. Harikasın!"]
def f12(x):
    c, t = x.c, x.t
    outdoor(c, t, "gun", ground=500)
    for i, (nm, fn, cl) in enumerate(VEG):
        cx = 160 + i * 240; active = x.at(i + 1) <= t < x.at(i + 1) + 1.5
        cy = 330 - (30 * abs(math.sin((t - x.at(i + 1)) * 5)) if active else 0)
        if card(c, cx, cy, 108 * (1.14 if active else 1), 1.0, ring=cl if t >= x.at(i + 1) else "#FFB800"):
            fn(c, cx, cy + 4, 0.74 * (1.14 if active else 1), t)
        if t >= x.at(i + 1):
            plate_text(c, nm, cx, 500, 34, cl, pop(t, x.at(i + 1), 0.35))
    plate_text(c, "Sebzeler", W / 2, 125, 68, "#2E8B3E", pop(t, 0.5))
    lift, sq = hop(t, x.at(6), 60, 0.5, 3)
    pamuk(c, 180, 710, 0.58, t, "happy", "up" if t > x.at(6) else "down", x.m, lift, sq)
    tospik(c, 1110, 712, 0.62, t, 0, flip=True)
    confetti(c, t - x.at(6), 640, 250, seed=60)
s12 = scene(L12, f12, gaps=[1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 0.5], tail=1.6, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "chime")], wipe="#7ED65A")

L13 = ["Bizimle çorba yaptığın için teşekkürler.", "Yeni maceralarda görüşürüz. Hoşça kal!"]
s13 = outro_scene(L13, "gun")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
EPISODES = [("20261225_u1_sebze", SCENES, 1280, 720, 51)]

def cover(f):
    c = f.c; t = 2.0
    outdoor(c, t, "bahar", sun_xy=None, ground=470)
    pot(c, 800, 680, 1.15, 0.4, 1.0, steam=0.8)
    for fn, px, py, s_ in ((havuc, 640, 440, 0.95), (domates, 800, 400, 0.95), (misir, 965, 430, 0.95), (patates, 1120, 610, 0.9), (havuc, 470, 640, 0.7)):
        fn(c, px, py, s_, 1.0)
    pamuk(c, 240, 700, 1.3, 1.0, "laugh", "up", 0.7)
COVERS = {"20261225_u1_sebze": cover}
