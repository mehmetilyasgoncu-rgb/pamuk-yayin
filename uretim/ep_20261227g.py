"""27 Aralik - uzun video: Ormanda Uyku Vakti (konusmasiz uyku videosu, 4 x 115 sn = 7:40).
Patika ve atesbocekleri, golet kiyisi, agac kovugu (sincap + baykus), yildizli kamp (Pamuk + Tospik battaniye altinda)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit
from obj_orman import *

kit.MUSIC_BPM = 46
kit.MUSIC_MEL = 0.40
kit.AMBIENT_VOL = 0.95
SEG = 115.0


# ------------------------------------------------------------------ 1) orman patikasi
def s_patika(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.07 * ease_io(seg(t, 0, dur)), 640 + 25 * math.sin(t * 0.05), 470)
    def bg(cc):
        lin(cc, 0, 0, 0, 560, [(0, "#080C33"), (0.55, "#1E2C78"), (1, "#3E58A6")]); cc.rectangle(0, 0, 1280, 720); cc.fill()
        hill_band(cc, 430, 38, 0.004, 0.8, "#2C4594", "#223A80")
        hill_band(cc, 468, 30, 0.006, 2.1, "#233B80", "#192E6A")
        hill_band(cc, 520, 20, 0.008, 4.0, "#1B4466", "#0F2748")
        cc.new_path(); cc.move_to(450, 725); cc.curve_to(500, 650, 640, 610, 622, 548); cc.curve_to(610, 510, 636, 490, 646, 470)
        cc.line_to(666, 470); cc.curve_to(682, 492, 704, 520, 724, 552); cc.curve_to(766, 618, 910, 655, 950, 725); cc.close_path()
        lin(cc, 0, 470, 0, 725, [(0, "#3B5090"), (1, "#7F94CC")]); cc.fill()
        for i, (px, py, rx, ry) in enumerate(((600, 650, 70, 9), (760, 640, 60, 8), (650, 585, 38, 5), (700, 560, 26, 4), (560, 700, 80, 10), (840, 690, 70, 9))):
            ell(cc, px, py, rx, ry, "#A9BCEB", 0.22)
    layer(c, "o_patika_bg", bg)
    stars(c, t, 11, 80, 380)
    shooting(c, t, 37.0, 5.0)
    moon(c, 1090, 205, 58)
    kit.cloud_c(c, ((t * 4 + 900) % 1900) - 300, 215, 1.3, "#C9D6FF", 0.16)
    mist(c, t, 472, 10, 0.10)
    for i, x in enumerate(range(20, 1300, 64)):
        if 540 < x < 740:
            continue
        pine(c, x + (i % 3) * 10, 470 + (i % 2) * 8, 0.42 + 0.05 * (i % 3), "#203685", t, i, 0.6)
    mist(c, t, 520, 14, 0.09, seed=8, speed=4.0)
    for i, (x, s_, kind) in enumerate(((120, 0.85, 0), (250, 0.75, 1), (390, 0.8, 0), (480, 0.6, 1), (830, 0.62, 1), (920, 0.8, 0), (1040, 0.75, 1), (1170, 0.85, 0))):
        if kind == 0:
            pine(c, x, 560 + (i % 2) * 14, s_, "#172B66", t, i * 1.3, 0.8)
        else:
            roundtree(c, x, 566, s_, "#1C3A74", t, i * 1.3, "#1A2456")
    for (mx, my, ms, mc) in ((610, 520, 0.3, "#F0708F"), (560, 575, 0.5, "#8FD0FF"), (745, 585, 0.55, "#FF9F6B"), (350, 640, 0.7, "#FF9F6B"),
                             (960, 655, 0.7, "#F0708F"), (400, 672, 1.0, "#F0708F"), (900, 690, 1.15, "#B58CFF")):
        mushroom(c, mx, my, ms, t, mx * 0.01, mc, 0.7)
    for i, (x, s_) in enumerate(((60, 1.9), (215, 1.5), (1230, 1.9), (1075, 1.55))):
        pine(c, x, 735, s_, "#0E1E4E", t, i * 0.9 + 2, 1.0)
    fireflies(c, t, 26, 5, 100, 1180, 230, 680)
    fireflies(c, t, 8, 9, 420, 880, 420, 640, 1.3)
    c.identity_matrix()
    title_card(c, t, 3.0, 12.0, "Ormanda Uyku Vakti", "Ateşböcekleri yolu aydınlatıyor", 640, 110, 176, 76, 44)
    fade(f, t, dur)


# ------------------------------------------------------------------ 2) golet kiyisi
def s_golet(f, t, dur, cues):
    c = f.c
    pan = ease_io(seg(t, 0, dur))
    camera(c, 1.10, lerp(600, 700, pan), 450)
    def bg(cc):
        lin(cc, 0, 0, 0, 380, [(0, "#0A1040"), (1, "#3050A0")]); cc.rectangle(0, 0, 1280, 400); cc.fill()
        hill_band(cc, 372, 22, 0.006, 1.2, "#1B3070", "#142660", y1=392)
        lin(cc, 0, 380, 0, 720, [(0, "#35529E"), (0.4, "#1D3B84"), (1, "#0D2352")]); cc.rectangle(0, 392, 1280, 330); cc.fill()
    layer(c, "o_golet_bg", bg)
    stars(c, t, 17, 90, 340)
    shooting(c, t, 43.0, 20.0, 50)
    moon(c, 1000, 150, 66)
    for i, x in enumerate(range(10, 1300, 58)):
        pine(c, x, 386 + (i % 2) * 4, 0.20 + 0.05 * (i % 4), "#16286A", t, i, 0.3)
    mist(c, t, 392, 8, 0.12, seed=3, speed=5.0)
    for i in range(14):
        yy = 396 + i * 17; wd = (110 - i * 5) * (1 + 0.12 * math.sin(t * 0.8 + i * 1.3)); a_ = 0.30 - i * 0.017
        ell(c, 1000 + 6 * math.sin(t * 0.5 + i), yy, max(wd, 12), 3.2, "#FFF3C2", max(a_, 0.04))
    for rx, ry, per, off in ((380, 612, 11, 0), (950, 566, 13, 4), (640, 676, 17, 9)):
        q = ((t + off) % per) / per
        for j in range(3):
            qq = q - j * 0.12
            if 0 < qq < 1:
                ring(c, rx, ry, 18 + 130 * qq, (18 + 130 * qq) * 0.28, "#CFE0FF", 0.35 * (1 - qq), 2.2)
    for (px, py, ps, bud) in ((200, 620, 0.9, None), (560, 655, 1.2, "#FFD0E8"), (760, 612, 1.0, "#FF9FD0"), (1040, 628, 1.1, None), (1160, 566, 0.8, "#FF9FD0")):
        lilypad(c, px, py, ps, t, px * 0.01, bud)
    lilypad(c, 900, 562, 1.3, t, 0.5)
    frog(c, 900, 558, 1.15, t)
    ring(c, 360, 584, 100 + 3 * math.sin(t * 0.7), 14, "#CFE0FF", 0.28)
    duck(c, 360, 576, 1.25, t)
    duck(c, 474, 592, 0.55, t + 1.3); duck(c, 520, 584, 0.5, t + 2.1)
    reeds(c, 80, 705, 1.0, t, 0.0, 6); reeds(c, 165, 716, 0.8, t, 2.0, 5)
    reeds(c, 1205, 706, 1.1, t, 1.0, 6); reeds(c, 1125, 718, 0.8, t, 3.0, 5)
    fireflies(c, t, 22, 7, 80, 1200, 250, 560)
    c.identity_matrix()
    title_card(c, t, 3.0, 11.0, "Gölet Kıyısı", "Kurbağa ve ördek uykuda", 640, 110, 176, 80, 46)
    fade(f, t, dur)


# ------------------------------------------------------------------ 3) agac kovugu: sincap + baykus
def s_kovuk(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.10 * ease_io(seg(t, 0, dur)), 600, 400)
    def bg(cc):
        lin(cc, 0, 0, 0, 720, [(0, "#0A1038"), (0.5, "#173A58"), (1, "#0F2A3E")]); cc.rectangle(0, 0, 1280, 720); cc.fill()
        r = random.Random(5)
        for i in range(9):
            x = 60 + i * 150 + r.random() * 60; w = 40 + r.random() * 40
            rrect(cc, x, -20, w, 680, 14, "#122E4E", 0.8)
        hill_band(cc, 640, 14, 0.006, 1.0, "#1B4A4E", "#0E2A33")
        cc.new_path(); cc.move_to(250, 735); cc.curve_to(300, 665, 335, 600, 345, 480); cc.curve_to(350, 300, 330, 120, 340, -10)
        cc.line_to(700, -10); cc.curve_to(690, 120, 705, 300, 700, 480); cc.curve_to(695, 600, 740, 670, 790, 735); cc.close_path()
        lin(cc, 250, 0, 790, 0, [(0, "#6E5A80"), (0.35, "#4B3A5E"), (1, "#2E2444")]); cc.fill()
        for bx, k in ((388, 0), (430, 1), (600, 2), (650, 3)):
            curve(cc, [(bx, -10), (bx + 8 * (k % 2 * 2 - 1), 200), (bx - 10 * (k % 2 * 2 - 1), 460), (bx + 4, 700)], "#2E2444", 4, 0.45)
        ell(cc, 520, 470, 100, 135, "#241628")
        cc.new_path(); cc.save(); cc.translate(520, 470); cc.scale(104, 139); cc.arc(0, 0, 1, 0, 6.29); cc.restore()
        col(cc, "#7E6892"); cc.set_line_width(9); cc.stroke()
        cc.new_path(); cc.move_to(690, 300); cc.curve_to(820, 300, 950, 270, 1180, 210); cc.line_to(1180, 250); cc.curve_to(950, 320, 820, 350, 690, 360); cc.close_path()
        lin(cc, 0, 210, 0, 360, [(0, "#6E5A80"), (1, "#3E3050")]); cc.fill()
    layer(c, "o_kovuk_bg", bg)
    moon(c, 1100, 120, 44)
    poly(c, [(1100, 120), (980, 720), (1200, 720)], "#CFE0FF", 0.04)
    for i in range(8):
        ball(c, 120 + i * 135 + 10 * math.sin(t * 0.4 + i), 55 + 30 * (i % 3), 115, 85, ("#1E4A52", "#2C6A5E", "#245A58")[i % 3])
    for i in range(5):
        ell(c, 200 + i * 210 + 30 * math.sin(t * 0.2 + i), 150 + 40 * math.sin(t * 0.3 + i * 2), 60, 22, "#BFD8FF", 0.05)
    c.save(); c.new_path(); c.save(); c.translate(520, 470); c.scale(98, 133); c.arc(0, 0, 1, 0, 6.29); c.restore(); c.clip()
    glow(c, 520, 600, 160, "#FFB46A", 0.34)
    squirrel(c, 515, 565, 0.95, t)
    c.restore()
    owl(c, 960, 272, 0.95, t, ease_io(seg(t, 10, 80)))
    for (mx, my, ms, mc) in ((760, 690, 1.1, "#B58CFF"), (830, 706, 0.7, "#F0708F"), (230, 700, 0.9, "#FF9F6B"), (170, 692, 0.6, "#8FD0FF")):
        mushroom(c, mx, my, ms, t, mx * 0.01, mc, 0.7)
    leaf_fall(c, t, 6, 2, 100, 1180, 16)
    fireflies(c, t, 18, 3, 60, 1220, 200, 660)
    zzz(c, 600, 430, t, 14, 40)
    zzz(c, 1040, 130, t, 70, 36)
    c.identity_matrix()
    title_card(c, t, 3.0, 11.0, "Ağaç Kovuğu", "Sincap ve baykuş uykuya dalıyor", 640, 110, 176, 80, 44)
    fade(f, t, dur)


# ------------------------------------------------------------------ 4) yildizli kamp: Pamuk + Tospik
def pamuk_yatiyor(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(-1.38)
    pamuk(c, 0, 0, s, t, "sleep", "belly", 0, shade=False)
    c.restore()

def s_battaniye(f, t, dur, cues):
    c = f.c
    camera(c, 1.08 - 0.08 * ease_io(seg(t, 0, dur)), 640, 560)
    def bg(cc):
        lin(cc, 0, 0, 0, 520, [(0, "#050830"), (0.6, "#1B2A78"), (1, "#3E58A6")]); cc.rectangle(0, 0, 1280, 720); cc.fill()
        cc.save(); cc.translate(640, 230); cc.rotate(-0.33)
        for i in range(11):
            ell(cc, -560 + i * 112, 0, 150, 34 + 10 * math.sin(i * 1.3), "#B8A8FF", 0.07)
        cc.restore()
        r = random.Random(8)
        for i in range(300):
            a = r.gauss(0, 55); u = (r.random() - 0.5) * 1300
            x = 640 + u * math.cos(-0.33) - a * math.sin(-0.33); y = 230 + u * math.sin(-0.33) + a * math.cos(-0.33)
            if 0 < y < 470:
                ell(cc, x, y, 1.0 + r.random() * 0.8, 1.0 + r.random() * 0.8, "#FFFFFF", 0.35 + r.random() * 0.45)
        hill_band(cc, 500, 30, 0.005, 1.0, "#1A2F6C", "#14295C")
        hill_band(cc, 540, 22, 0.007, 3.0, "#1B4466", "#103050")
        hill_band(cc, 585, 12, 0.006, 0.5, "#2A6A52", "#123C44")
    layer(c, "o_battaniye_bg", bg)
    stars(c, t, 21, 70, 430, 0.8)
    shooting(c, t, 41.0, 12.0)
    moon(c, 1130, 240, 56)
    for i, x in enumerate(range(0, 1300, 70)):
        pine(c, x + (i % 3) * 12, 548 + (i % 2) * 6, 0.45 + 0.08 * (i % 3), "#142A60", t, i, 0.5)
    mist(c, t, 560, 10, 0.08, seed=5, speed=4.0)
    glow(c, 780, 634, 460, "#FFD27A", 0.05 + 0.10 * (1 - ease_io(seg(t, 25, dur - 12))))
    ell(c, 940, 692, 230, 22, "#0A1A30", 0.22)
    ball(c, 702, 642, 66, 32, "#FFFFFF", "#FFFFFF", "#DCD8F0")
    pamuk_yatiyor(c, 870, 650, 0.95, t)
    br = 1 + 0.012 * math.sin(t * 1.2)
    c.save(); c.translate(0, 692); c.scale(1, br); c.translate(0, -692)
    quilt(c, 775, 562, 325, 130, t)
    c.restore()
    tospik(c, 395, 664, 0.85, t, 0, "sleep")
    fishbowl(f, 250, 632, 52, t * 0.4)
    lantern(c, 115, 690, 0.9, t, 1.0 - 0.8 * ease_io(seg(t, 25, dur - 12)))
    mushroom(c, 1190, 696, 1.0, t, 0.5, "#B58CFF", 0.7); mushroom(c, 1238, 704, 0.6, t, 1.5, "#F0708F", 0.7)
    fireflies(c, t, 14, 12, 80, 1200, 300, 640)
    zzz(c, 690, 524, t, 12, 46)
    zzz(c, 450, 584, t, 30, 36)
    c.identity_matrix()
    title_card(c, t, 3.0, 11.0, "Yıldızların Altında", "Pamuk ve Tospik uyuyor", 640, 110, 176, 78, 46)
    title_card(c, t, dur - 34, dur - 7, "İyi Geceler", "Tatlı rüyalar", 640, 130, 214, 92, 54)
    fade(f, t, dur, 2.5, 4.5)


SC = [
    kit.Scene([], s_patika, lead=0, tail=0, min_dur=SEG, name="patika", ambient=["crickets", "wind"]),
    kit.Scene([], s_golet, lead=0, tail=0, min_dur=SEG, name="golet", ambient=["crickets", "waves"]),
    kit.Scene([], s_kovuk, lead=0, tail=0, min_dur=SEG, name="kovuk", ambient=["wind", "crickets"]),
    kit.Scene([], s_battaniye, lead=0, tail=0, min_dur=SEG, name="battaniye", ambient=["crickets", "wind"]),
]
EPISODES = [("20261227_u7_orman_uyku", SC, 1280, 720, 77)]


# ------------------------------------------------------------------ kapak
def cover(f):
    c = f.c
    lin(c, 0, 0, 0, 520, [(0, "#070B3A"), (0.6, "#243690"), (1, "#4A64B4")]); c.rectangle(0, 0, 1280, 720); c.fill()
    stars(c, 3.0, 31, 120, 380)
    moon(c, 930, 385, 92)
    hill_band(c, 470, 28, 0.005, 1.0, "#1E3478", "#16286A")
    for x, s_ in ((80, 1.9), (250, 1.35), (1230, 1.5), (1090, 0.8), (430, 0.9)):
        pine(c, x, 745, s_, "#101F52", 0, 0, 0)
    hill_band(c, 590, 14, 0.006, 0.5, "#2A6A52", "#123C44")
    glow(c, 760, 620, 380, "#FFD27A", 0.12)
    ball(c, 640, 628, 78, 40, "#FFFFFF", "#FFFFFF", "#DCD8F0")
    pamuk_yatiyor(c, 880, 628, 1.0, 1.0)
    quilt(c, 760, 540, 440, 150, 1.0)
    mushroom(c, 180, 712, 1.5, 3.0, 0.0, "#F0708F", 0.9); mushroom(c, 290, 722, 0.95, 3.0, 1.0, "#B58CFF", 0.9)
    fireflies(c, 3.0, 16, 5, 60, 1220, 300, 560, 1.2)
    zzz(c, 660, 480, 12.0, 4.0, 62)
    text(c, "ORMANDA UYKU", 640, 140, 120, "#FFE9A8", "#1B1F5E", 12)
    text(c, "7 Dakika • Huzurlu Orman Müziği", 640, 236, 56, "#FFFFFF", "#1B1F5E", 8)
COVERS = {"20261227_u7_orman_uyku": cover}
