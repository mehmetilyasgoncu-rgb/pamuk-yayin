"""27 Aralik - uzun video 3: Haftanin Gunleri (pazartesi ... pazar). Takvim panosu, 7 etkinlik sahnesi, quizler, sarki."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
from obj_gunler import *
import kit

CX7 = [196 + 148 * i for i in range(7)]

def bg_oda(cc):
    bg_room(cc, ("#D2F3E6", "#EAFBF2"), ("#F2C98A", "#D9A862"), 600)
    window(cc, 70, 70, 170, 190); window(cc, 1040, 70, 170, 190)
    ell(cc, 640, 676, 470, 30, "#FF8FB1", 0.35)

def bg_oda2(cc):
    lin(cc, 0, 0, 0, H, [(0, "#EEDCFF"), (1, "#FFE4F1")]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(11)
    for i in range(26):
        rr = 12 + r.random() * 40
        ell(cc, r.random() * W, r.random() * 640, rr, rr, ("#FFFFFF", "#FFD9EC", "#D6E8FF", "#FFF2B8")[i % 4], 0.5)
    lin(cc, 0, 620, 0, H, [(0, "#D9C2F5"), (1, "#B79BE8")]); cc.rectangle(0, 620, W, 100); cc.fill()

# ------------------------------------------------------------ 0) acilis
L0 = ["Merhaba! Ben Pamuk.", "Bir haftada tam yedi gün var!", "Haydi, hepsini birlikte öğrenelim!"]
def f0(x):
    c, t = x.c, x.t
    camera(c, 1.08 - 0.08 * ease_io(seg(t, 0, 3.0)), 640, 400)
    layer(c, "g_oda", bg_oda)
    layer(c, "g_board300", lambda cc: board(cc, 640, 310, 1070, 250))
    for i in range(7):
        day_card(c, CX7[i], 310, 134, 206, i, pop(t, 0.5 + 0.2 * i, 0.5), wob=0.03 * math.sin(t * 2 + i))
    plate_text(c, "Haftanın Günleri", 640, 118, 84, "#E0457B", pop(t, 0.3, 0.6))
    lift, sq = hop(t, 1.3, 70, 0.6, 2)
    pamuk(c, 220, 706, 0.82, t, "happy", "wave", x.m, lift, sq)
    tospik(c, 1010, 704, 0.72, t, 0.0, flip=True)
    fishbowl(x.f, 1160, 646, 50, t)
s0 = scene(L0, f0, gaps=[0.5, 0.6, 0.5], lead=1.2, tail=1.0, sfx=[(0.5 + 0.2 * i, "pop") for i in range(7)] + [(1.9, "ding")], wipe="#FF8FB1")

# ------------------------------------------------------------ 1) takvim panosu, sayma
L1 = ["Bak, bu bizim takvim panomuz.", "Her renkli kart bir gün.", "Yedi kart, yedi gün. Buna hafta deriz!", "Haydi, günleri birlikte sayalım!", "Bir, iki, üç, dört, beş, altı, yedi!"]
def f1(x):
    c, t = x.c, x.t
    d = x.cues.lens[4]
    n = sum(1 for j in range(7) if t >= x.at(4) + d * (0.02 + j * 0.135))
    a = ease_io(seg(t, x.at(3), x.at(3) + 0.9)); out = ease_io(seg(t, x.end(4) + 0.2, x.end(4) + 1.1))
    b = clamp((t - x.at(4)) / max(0.1, d))
    z = (1.0 + 0.5 * a) * (1 - out) + 1.0 * out
    fx = 640 + a * (CX7[0] - 640) + a * b * (CX7[6] - CX7[0]); fx = lerp(fx, 640, out)
    c.save(); camera(c, z, fx, 300)
    layer(c, "g_oda", bg_oda); layer(c, "g_board300", lambda cc: board(cc, 640, 310, 1070, 250))
    for i in range(7):
        lit = 1.0 if (n and i == n - 1) else 0.0
        pul = 0.0
        if t < x.at(2) + 1.0 and t > x.at(1): pul = abs(math.sin((t - x.at(1)) * 3.0)) * 0.5
        day_card(c, CX7[i], 310 - 8 * lit, 134, 206, i, 1.0, lit=max(lit, pul))
    c.restore()
    if n:
        plate_text(c, str(n), 1150, 160, 110, "#E0457B", pop(t, x.at(4) + d * (0.02 + (n - 1) * 0.135), 0.35))
    lift, sq = hop(t, x.at(2) + 0.3, 40, 0.5, 1)
    pamuk(c, 150, 712, 0.64, t, "happy", "wave" if t < x.at(1) else "point_r", x.m, lift, sq)
s1 = scene(L1, f1, gaps=[0.5, 0.5, 0.6, 0.6, 0.5], tail=1.4, sfx=[(1, "pop"), (4, "chime")], wipe="#FFB04A")

# ------------------------------------------------------------ 2-8) gun sahneleri
LD = [
    ["Haftanın ilk günü pazartesi!", "Pazartesi günü resim yapıyoruz.", "Bak, Pamuk kocaman bir gökkuşağı çiziyor!", "Sen de resim yap!"],
    ["Haftanın ikinci günü salı!", "Salı günü top oynuyoruz.", "Pamuk atıyor, Tospik tutuyor. Hop, hop, hop!", "Sen de top oyna!"],
    ["Haftanın üçüncü günü çarşamba!", "Çarşamba günü kitap okuyoruz.", "Pamuk güzel bir masal okuyor.", "Sen de kitap oku!"],
    ["Haftanın dördüncü günü perşembe!", "Perşembe günü müzik yapıyoruz.", "Bum, bum, bum! Pamuk davul çalıyor.", "Sen de şarkı söyle!"],
    ["Haftanın beşinci günü cuma!", "Cuma günü çiçekleri suluyoruz.", "Su damla damla akıyor, çiçekler büyüyor!", "Sen de çiçeklere su ver!"],
    ["Haftanın altıncı günü cumartesi!", "Cumartesi günü piknik yapıyoruz.", "Sepette elma, çilek ve kurabiye var!", "Sen de piknik yap!"],
    ["Haftanın yedinci günü pazar!", "Pazar günü ailemizle dinleniriz.", "Hep birlikte sarılıyoruz. Seni seviyorum!", "Pazar günü evde dinleniyoruz."],
]

# pazartesi: resim
def f_pzt(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 700, 420)
    layer(c, "g_atolye", bg_atolye)
    prog = seg(t, x.at(2) + 0.1, x.end(2) + 0.2)
    easel(c, 905, 690, 1.0, prog, t)
    for j, cl in enumerate(("#FF4D6D", "#FFC928", "#2E9BFF")): jar(c, 1130 + j * 46, 690, cl, 1.0)
    painting = x.at(1) < t < x.end(2) + 0.4
    lift, sq = hop(t, x.at(3) + 0.1, 40, 0.5, 2)
    pamuk(c, 610, 690, 1.05, t, "laugh" if t > x.end(2) + 0.4 else "happy", "point_r" if painting else ("wave" if t < x.at(1) else "down"), x.m, lift, sq)
    if painting:
        tx, ty = 610 + 1.05 * 118, 690 - 1.05 * 124 + 5 * math.sin(t * 9)
        c.save(); c.translate(tx, ty); c.rotate(0.85); rrect(c, -5, -78, 10, 78, 5, "#C98F4E", 1, "#8A5A28", 2); ell(c, 0, 6, 8, 14, RB[int(t * 2) % 6]); c.restore()
    if prog >= 1.0:
        for k in range(5): twinkle(c, t, 905 + math.cos(t + k * 1.3) * 190, 470 + math.sin(t * 1.2 + k) * 120, 18, "#FFF3A0", k)
    tospik(c, 245, 690, 0.85, t, 0.0)
    daytag(x, 0)
s_pzt = scene(LD[0], f_pzt, gaps=[0.5, 0.6, 0.9, 0.4], tail=0.8, sfx=[(0, "pop"), (2, "chime")], wipe=DAYS[0][1])

# sali: top oyunu
def f_sali(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.04 * ease_io(seg(t, 0, x.dur)), 640, 420)
    outdoor(c, t, "gun", ground=470)
    flowers(c, t, ((90, 668, "#FF6B8B"), (200, 704, "#FFFFFF"), (1090, 672, "#C084FC"), (1200, 706, "#FFD93B")))
    t0 = x.at(2) + 0.2; A, B = (435, 540), (895, 540)
    u = (t - t0) / 1.5
    bh = 0.0
    if u < 0: bx, by = A
    else:
        k = int(u); fr = u - k
        p0, p1 = (A, B) if k % 2 == 0 else (B, A)
        bx, by = fly(fr, p0, p1, 230); bh = 690 - by
    arr = t0 + 1.5 * (int(max(u, 0)) + (1 if int(max(u, 0)) % 2 == 0 else 0))
    lift, sq = hop(t, x.at(3) + 0.1, 30, 0.5, 2)
    pamuk(c, 300, 686, 1.05, t, "happy", "point_r", x.m, 0, 0)
    tl_ = max(0.0, 26 * math.sin(clamp((t - (t0 + 1.4)) / 0.4) * math.pi)) if u > 0.9 else 0.0
    tospik(c, 985, 686 - tl_, 1.0, t, 0.0, flip=True)
    ell(c, bx, 694, 30 * (1 - clamp(bh / 520)), 8 * (1 - clamp(bh / 520)), "#000000", 0.22)
    beach_ball(c, bx, by, 34, t * 6)
    daytag(x, 1)
s_sali = scene(LD[1], f_sali, gaps=[0.5, 0.6, 0.9, 0.4], tail=0.8, sfx=[(0, "pop"), (2, "boing")], wipe=DAYS[1][1])

# carsamba: kitap
def f_car(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 640, 430)
    layer(c, "g_kutup", bg_kutuphane)
    reading = x.at(2) - 0.3 < t
    pamuk(c, 640, 690, 1.1, t, "happy", "hold", x.m, tilt=0.03 * math.sin(t * 1.3) if reading else 0.0, hold=lambda cc: book_open(cc, 0, -100, 0.72))
    tospik(c, 235, 690, 0.9, t, 0.0)
    lamp(c, 1170, 692, 1.0, t)
    if reading:
        i = int((t - x.at(2)) / 1.5) % 3
        k = back(seg((t - x.at(2)) % 1.5, 0, 0.4))
        kit.cloud(c, 1010, 330, 2.0, 0.95)
        c.save(); c.translate(1010, 336); c.scale(max(k, 0.01), max(k, 0.01))
        if i == 0: balloon(c, 0, -6, 0.55, "#FF4D6D", t, False)
        elif i == 1: kit.house(c, 0, 52, 0.36)
        else: kit.heart(c, 0, 4, 0.8, "#FF6B8B")
        c.restore()
        for j in range(3): ell(c, 880 + j * 20 - 40, 470 + j * 22 - 20, 10 - j * 3, 10 - j * 3, "#FFFFFF", 0.9)
    daytag(x, 2)
s_car = scene(LD[2], f_car, gaps=[0.5, 0.6, 0.9, 0.4], tail=0.8, sfx=[(0, "pop"), (2, "chime")], wipe=DAYS[2][1])

# persembe: muzik
def f_per(x):
    c, t = x.c, x.t
    layer(c, "g_sahne", bg_sahne)
    for k_, (bx_, cl_) in enumerate(((300, "#FFE066"), (640, "#7FD6FF"), (980, "#FF9CC0"))):
        poly(c, [(bx_ - 18, 56), (bx_ + 18, 56), (bx_ + 150 + 60 * math.sin(t * 0.8 + k_), 640), (bx_ - 150 + 60 * math.sin(t * 0.8 + k_), 640)], cl_, 0.12)
    playing = x.at(2) - 0.1 < t < x.end(3) + 3
    beat = ((t - x.at(2)) % 0.5) / 0.5 if playing else 1.0
    hit = max(0.0, 1.0 - beat * 3.0) if playing else 0.0
    side = int((t - x.at(2)) / 0.5) % 2 if playing else 0
    lift, sq = (hop(t, x.at(3) + 0.1, 40, 0.5, 2) if not playing else (0.0, 0.0))
    pamuk(c, 640, 702, 1.0, t, "laugh" if playing else "happy", "up" if playing else "wave", x.m, 0, 0, tilt=(0.04 * (1 if side else -1) * hit) if playing else 0.0)
    drum(c, 640, 692, 1.1, hit)
    if playing:
        for sx_, act in ((-1, side == 0), (1, side == 1)):
            hx, hy = 640 + sx_ * 82, 536 + (40 * hit if act else -6)
            stick(c, hx, hy + 24, sx_ * 0.38)
        for j in range(8):
            u_ = ((t - x.at(2)) * 0.45 + j / 8) % 1
            text(c, "♪♫"[j % 2], 330 + (j % 4) * 200 + 24 * math.sin(t * 2 + j), 520 - 380 * u_, 54, ("#FFE066", "#7FD6FF", "#FF9CC0", "#B9F2A0")[j % 4], "#3A2E8F", 3, a=1 - u_ * 0.7)
    tospik(c, 210, 694, 0.82, t, 0.0)
    daytag(x, 3)
s_per = scene(LD[3], f_per, gaps=[0.5, 0.6, 0.9, 0.4], tail=0.8, sfx=[(0, "pop"), (2, "boing")], wipe=DAYS[3][1])

# cuma: cicek sulama
FLW = [(780, "#FF6B8B"), (870, "#FFD93B"), (960, "#FFFFFF"), (1050, "#C084FC"), (1140, "#FF9F43")]
def f_cuma(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.04 * ease_io(seg(t, 0, x.dur)), 640, 420)
    outdoor(c, t, "bahar", ground=470, sun_xy=(130, 120))
    rrect(c, 700, 668, 560, 44, 18, "#8B5A2B", 1, "#6A4020", 4)
    ps = 1.05; px_, py_ = 380, 688
    watering = x.at(1) + 0.3 < t
    tipx, tipy = px_ + ps * 118, py_ - ps * 124
    pamuk(c, px_, py_, ps, t, "happy", "point_r" if watering else ("wave" if t < x.at(1) else "down"), x.m, 0, 0)
    tilt = 0.38 * ease_io(seg(t, x.at(1) + 0.3, x.at(1) + 1.0)) if watering else 0.0
    watering_can(c, tipx + 28, tipy + 6, 0.9, tilt)
    rx, ry = can_rose(tipx + 28, tipy + 6, 0.9, tilt)
    w0 = x.at(2) + 0.1
    if t > w0:
        for i in range(24):
            ph = (t * 1.5 + i / 24) % 1
            xt = 750 + ((i * 137) % 430)
            dx_ = rx + (xt - rx) * ph; dy_ = ry + (690 - ry) * (0.15 * ph + 0.85 * ph * ph)
            ell(c, dx_, dy_, 5, 8, "#4DA3FF", 0.9)
    for j, (fx_, pc_) in enumerate(FLW):
        k = ease_out(seg(t, w0 + 0.5 * j, w0 + 0.5 * j + 1.4))
        if k > 0.03: flowers(c, t, ((fx_, 694, pc_),), 1.5 * k)
    if t > x.end(2) + 0.2:
        for k_ in range(4): kit.heart(c, 800 + k_ * 100, 480 - ((t * 40 + k_ * 40) % 80), 0.2, "#FF6B8B")
    daytag(x, 4)
s_cuma = scene(LD[4], f_cuma, gaps=[0.5, 0.6, 0.9, 0.4], tail=0.8, sfx=[(0, "pop"), (2, "splash")], wipe=DAYS[4][1])

# cumartesi: piknik
def f_cmt(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 640, 440)
    outdoor(c, t, "yaz", ground=470, sun_xy=(1150, 110))
    layer(c, "g_blanket", lambda cc: blanket(cc))
    kit.basket_back(c, 440, 612, 0.62)
    fishbowl(x.f, 650, 604, 44, t, stand=False)
    d2 = x.cues.lens[2]
    items = [("apple", 520, 645, 0.55), ("strawberry", 770, 642, 0.58), ("cookie", 880, 648, 0.5)]
    for j, (nm, ix, iy, isz) in enumerate(items):
        k = pop(t, x.at(2) + d2 * (0.1 + 0.28 * j), 0.45)
        if k > 0.03:
            c.save(); c.translate(ix, iy); c.scale(k, k)
            if nm == "apple": apple(c, 0, -14, isz, "#E8283C", t)
            elif nm == "strawberry": strawberry(c, 0, -14, isz, t)
            else: cookie(c, 0, -14, isz, t)
            c.restore()
    kit.basket_front(c, 440, 612, 0.62)
    lift, sq = hop(t, x.end(2) + 0.1, 50, 0.5, 2)
    pamuk(c, 1090, 690, 1.0, t, "laugh" if t > x.end(2) else "happy", "wave" if t < x.at(2) else "belly", x.m, lift, sq)
    tospik(c, 215, 692, 0.88, t, 0.0)
    daytag(x, 5)
s_cmt = scene(LD[5], f_cmt, gaps=[0.5, 0.6, 0.9, 0.4], tail=0.8, sfx=[(0, "pop"), (2, "ding")], wipe=DAYS[5][1])

# pazar: aile
def f_paz(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 640, 440)
    layer(c, "g_salon", bg_salon); layer(c, "g_sofa", lambda cc: sofa(cc, 640, 660, 700))
    rrect(c, 1030, 600, 160, 14, 6, "#B07A45"); rrect(c, 1050, 614, 14, 78, 4, "#8A5A32"); rrect(c, 1156, 614, 14, 78, 4, "#8A5A32")
    fishbowl(x.f, 1110, 546, 48, t, stand=False)
    hug = t > x.at(2)
    lift, sq = hop(t, x.at(3) + 0.1, 36, 0.5, 2)
    pamuk(c, 540 + (60 if hug else 0), 692, 1.0, t, "happy", "up" if t > x.at(2) + 1.0 else "belly", x.m, lift, sq, tilt=0.05 * math.sin(t * 2) if hug else 0.0)
    tospik(c, 840 - (30 if hug else 0), 694, 0.95, t, 0.0, flip=True)
    if hug:
        for k_ in range(6):
            u_ = ((t - x.at(2)) * 0.45 + k_ / 6) % 1
            kit.heart(c, 520 + k_ * 56 + 20 * math.sin(t * 2 + k_), 430 - 260 * u_, 0.3 + 0.12 * (k_ % 3), ("#FF6B8B", "#FF9F1C", "#FF8FB1")[k_ % 3])
    daytag(x, 6)
s_paz = scene(LD[6], f_paz, gaps=[0.5, 0.6, 0.9, 0.4], tail=0.8, sfx=[(0, "pop"), (2, "chime")], wipe=DAYS[6][1])

# ------------------------------------------------------------ 9) hafta ici / hafta sonu
L9 = ["Pazartesiden cumaya kadar beş gün. Bunlara hafta içi deriz.", "Cumartesi ve pazar iki gün. Bunlara hafta sonu deriz.", "Beş gün ve iki gün, tam yedi gün eder!"]
GX = [200, 332, 464, 596, 728, 948, 1080]
def f9(x):
    c, t = x.c, x.t
    layer(c, "g_oda2", bg_oda2)
    litA = 1.0 if x.at(0) < t < x.at(1) - 0.2 else 0.0
    litB = 1.0 if x.at(1) < t < x.at(2) - 0.2 else 0.0
    for i in range(7):
        k = pop(t, 0.3 + 0.1 * i, 0.4)
        lit = (litA if i < 5 else litB) * (0.6 + 0.4 * abs(math.sin(t * 5)))
        gl = t > x.at(0) and ((t < x.at(1) and i >= 5) or (t >= x.at(1) and t < x.at(2) and i < 5))
        day_card(c, GX[i], 430, 120, 180, i, k, lit=lit, dim=gl)
    ka = pop(t, x.at(0) + 0.2, 0.5); kb = pop(t, x.at(1) + 0.2, 0.5)
    plate_text(c, "Hafta içi: 5 gün", 464, 270, 42, "#2E7FD0", ka)
    plate_text(c, "Hafta sonu: 2 gün", 985, 270, 42, "#C2395E", kb)
    plate_text(c, "5 + 2 = 7", 640, 650, 84, "#7A55C8", pop(t, x.at(2) + 0.3, 0.5))
    if t > x.at(2) + 0.3: confetti(c, t - x.at(2) - 0.3, 640, 560, seed=33)
    pamuk(c, 110, 708, 0.52, t, "happy", "up" if t > x.at(2) else "wave", x.m)
    plate_text(c, "Bir Hafta", 640, 118, 70, "#E0457B", pop(t, 0.2, 0.5))
s9 = scene(L9, f9, gaps=[0.7, 0.7, 0.5], tail=1.4, sfx=[(0, "pop"), (1, "pop"), (2, "chime")], wipe="#C084FC")

# ------------------------------------------------------------ 10) quiz: sirali gun
def arrow_curve(c, x0, x1, y, color, k=1.0):
    if k <= 0.03: return
    h = 54
    col(c, color); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    xm = lerp(x0, x1, k)
    c.new_path(); c.move_to(x0, y); c.curve_to(x0, y - h, xm, y - h, xm, y); c.stroke()
    d = 1 if x1 > x0 else -1
    if k > 0.98: poly(c, [(x1, y + 4), (x1 - 12, y - 14), (x1 + 12, y - 14)], color)

L10 = ["Şimdi soru zamanı! Salıdan sonra hangi gün gelir?", "Evet! Salıdan sonra çarşamba gelir.", "Cumartesiden önce hangi gün gelir?", "Aferin! Cumartesiden önce cuma gelir."]
SIRA = [(0, 1, 1, 2, [0, 2, 4], 1, "Salıdan sonra?"), (2, 3, 5, 4, [4, 6, 3], 0, "Cumartesiden önce?")]
QX = [330, 640, 950]
def f10(x):
    c, t = x.c, x.t
    layer(c, "g_oda2", bg_oda2)
    g = 0 if t < x.at(2) else 1
    qi, ai, given, target, opts, good, ttl = SIRA[g]
    ans = t > x.at(ai)
    plate_text(c, ttl, 640, 100, 62, "#7A55C8", pop(t, x.at(qi) - 0.2))
    for i in range(7):
        cx = 124 + i * 172
        k = pop(t, 0.1 + 0.06 * i, 0.4)
        if i == target and not ans:
            if k > 0.03:
                c.save(); c.translate(cx, 250); c.scale(k, k)
                rrect(c, -77, -60, 154, 120, 22, "#FFFFFF", 1, "#7A55C8", 6); text(c, "?", 0, 34, 90, "#7A55C8"); c.restore()
        else:
            on = i == given or (i == target and ans)
            day_card(c, cx, 250, 154, 120, i, k, lit=1.0 if on else 0.0, dim=not on, number=False)
    arrow_curve(c, 124 + given * 172, 124 + target * 172, 170, "#7A55C8", ease_io(seg(t, x.at(qi) + 0.4, x.at(qi) + 1.4)))
    for j, di in enumerate(opts):
        k = pop(t, x.at(qi) - 0.1 + 0.14 * j)
        hl = ans and j == good
        yy = 505 - (14 * abs(math.sin(t * 6)) if hl else 0)
        day_card(c, QX[j], yy, 290, 180, di, k, lit=1.0 if hl else 0.0, dim=ans and not hl, number=False)
        if hl:
            for q in range(5):
                a_ = t * 1.5 + q * 1.256; twinkle(c, t, QX[j] + math.cos(a_) * 190, yy + math.sin(a_) * 120, 20, ph=q)
    if ans: confetti(c, t - x.at(ai), QX[good], 440, seed=70 + g)
    if not ans and t > x.end(qi): dots(c, t, x.end(qi), 640, 660, "#7A55C8")
    pamuk(c, 70, 708, 0.42, t, "happy", "up" if ans else "down", x.m)
s10 = scene(L10, f10, gaps=[2.4, 0.7, 2.4, 0.7], tail=1.2, sfx=[(1, "chime"), (3, "chime")], wipe="#FF8FB1")

# ------------------------------------------------------------ 11) quiz: etkinlik -> gun
L11 = ["Bu sefer ne yaptığımıza bak! Pamuk çiçekleri suluyor. Bu hangi gün?", "Evet! Çiçekleri cuma günü suluyoruz.", "Pamuk kitap okuyor. Bu hangi gün?", "Aferin! Kitap okuduğumuz gün çarşamba!"]
ETK = [(0, 1, 4, [0, 3, 4], 2), (2, 3, 2, [3, 2, 4], 1)]
def f11(x):
    c, t = x.c, x.t
    layer(c, "g_oda2", bg_oda2)
    g = 0 if t < x.at(2) else 1
    qi, ai, act, opts, good = ETK[g]
    ans = t > x.at(ai)
    plate_text(c, "Hangi gün?", 640, 100, 62, "#7A55C8", pop(t, x.at(qi) - 0.2))
    k = pop(t, x.at(qi) - 0.2, 0.5)
    if k > 0.03:
        c.save(); c.translate(640, 280); c.scale(k, k)
        card(c, 0, 0, 125, 1.0, "#FFF8E8", "#FFB800"); ICONS[act](c, 0, 0, 105)
        c.restore()
    for j, di in enumerate(opts):
        kk = pop(t, x.at(qi) + 0.4 + 0.14 * j)
        hl = ans and j == good
        yy = 545 - (14 * abs(math.sin(t * 6)) if hl else 0)
        day_card(c, QX[j], yy, 290, 170, di, kk, lit=1.0 if hl else 0.0, dim=ans and not hl, number=False)
        if hl:
            for q in range(5):
                a_ = t * 1.5 + q * 1.256; twinkle(c, t, QX[j] + math.cos(a_) * 190, yy + math.sin(a_) * 115, 20, ph=q)
    if ans: confetti(c, t - x.at(ai), QX[good], 480, seed=80 + g)
    if not ans and t > x.end(qi) + 0.6: dots(c, t, x.end(qi) + 0.6, 640, 672, "#7A55C8")
    pamuk(c, 70, 708, 0.42, t, "happy", "up" if ans else "down", x.m)
s11 = scene(L11, f11, gaps=[2.4, 0.7, 2.4, 0.7], tail=1.2, sfx=[(1, "chime"), (3, "chime")], wipe="#FF9CC0")

# ------------------------------------------------------------ 12) sarki
L12 = ["Haydi, günler şarkısını söyleyelim!", "Pazartesi, salı, çarşamba, hop hop hop!", "Perşembe, cuma, cumartesi, hop hop hop!", "Pazar günü dinleniriz, hop hop hop!", "Yedi güzel günümüz var, hop hop hop!"]
def f12(x):
    c, t = x.c, x.t
    layer(c, "g_sahne", bg_sahne)
    for i in range(6):
        a = t * 0.8 + i * 1.047
        poly(c, [(640, 60), (640 + math.cos(a) * 700 - 40, 640), (640 + math.cos(a) * 700 + 40, 640)], ("#FFE066", "#7FD6FF", "#FF9CC0", "#B9F2A0")[i % 4], 0.10)
    cur = 0
    for j in range(1, 5):
        if t >= x.at(j): cur = j
    lit = [0.0] * 7
    if cur in (1, 2, 3):
        d = x.cues.lens[cur]; fr = clamp((t - x.at(cur)) / max(0.1, d))
        base = {1: 0, 2: 3, 3: 6}[cur]; cnt = 3 if cur < 3 else 1
        for j in range(cnt):
            if fr >= 0.05 + 0.27 * j: lit[base + j] = 1.0
        for j in range(7):
            if j < base: lit[j] = 0.45
    elif cur == 4:
        lit = [0.6 + 0.4 * abs(math.sin(t * 6 + i)) for i in range(7)]
    for i in range(7):
        day_card(c, GX2[i], 190 - 10 * (1 if lit[i] > 0.9 else 0), 138, 170, i, pop(t, 0.2 + 0.08 * i, 0.4), lit=lit[i] if lit[i] > 0.9 else (0.5 if lit[i] > 0.4 else 0.0), dim=(cur > 0 and lit[i] < 0.4))
    lift, sq = hop(t, x.at(cur) + 0.2, 50, 0.45, 4) if cur else (0, 0)
    arms = {0: "wave", 1: "point_r", 2: "point_l", 3: "up", 4: "up"}[cur]
    pamuk(c, 640, 706, 1.05, t, "laugh" if cur else "happy", arms, x.m, lift, sq, tilt=0.06 * math.sin(t * 5))
    tospik(c, 170, 706, 0.8, t, 0.0)
    fishbowl(x.f, 1130, 636, 60, t)
    if cur:
        for k_ in range(3):
            u_ = (t * 0.7 + k_ / 3) % 1
            text(c, "♪♫"[k_ % 2], 480 + k_ * 150, 420 - 120 * u_, 50, "#FFE066", "#7A4B22", 3, a=1 - u_)
GX2 = [150 + 163 * i for i in range(7)]
s12 = scene(L12, f12, gaps=[1.0, 0.7, 0.7, 0.7, 0.8], tail=1.6, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing")], wipe="#C084FC")

s13 = outro_scene(["Haftanın günlerini öğrendik. Aferin sana!", "Yeni maceralarda görüşürüz. Hoşça kal!"], "yaz")

SCENES = [s0, s1, s_pzt, s_sali, s_car, s_per, s_cuma, s_cmt, s_paz, s9, s10, s11, s12, s13]
EPISODES = [("20261227_u3_gunler", SCENES, 1280, 720, 73)]

def cover(f):
    c = f.c; x = _X(f)
    layer(c, "g_oda", bg_oda)
    for i in range(7):
        day_card(c, 128 + 170.7 * i, 352, 150, 190, i, 1.0, wob=0.04 * math.sin(i * 1.7))
    pamuk(c, 640, 708, 0.72, 1.0, "laugh", "up", 0.6)
    tospik(c, 1085, 702, 0.78, 1.0, 0.0, flip=True)
    fishbowl(f, 180, 650, 62, 1.0)
COVERS = {"20261227_u3_gunler": cover}
