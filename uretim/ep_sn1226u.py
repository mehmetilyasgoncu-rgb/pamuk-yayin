"""26 Aralik - 10 dakikalik uyku videosu: Dalga Sesi (deniz kiyisi, sualti, bulutlar, cadir). Konusmasiz."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit
from kit import fish
from ep_20261224 import night_sky, moon, fireflies, zzz, title_card, fade

kit.MUSIC_BPM = 46
kit.MUSIC_MEL = 0.42
kit.AMBIENT_VOL = 0.95
SEG = 151.0

def stars_tw(c, t, seed, n, y1, a=1.0):
    r = random.Random(seed)
    for i in range(n):
        x, y = r.random() * 1280, r.random() * y1
        s = 1.2 + r.random() * 2.2
        ell(c, x, y, s, s, "#FFFFFF", a * (0.35 + 0.45 * (0.5 + 0.5 * math.sin(t * (0.5 + r.random()) + i))))

def shooting(c, t, every=23.0):
    q = (t % every) / 1.8
    if q < 1:
        x = 180 + q * 520 + (int(t / every) % 3) * 160; y = 60 + q * 150
        curve(c, [(x - 90, y - 26), (x - 60, y - 17), (x - 30, y - 9), (x, y)], "#FFF6C8", 4, math.sin(q * math.pi))
        ell(c, x, y, 5, 5, "#FFFFFF", math.sin(q * math.pi))

def sleeping_pamuk(c, x, y, s, t):
    b = math.sin(t * 1.1)
    pamuk(c, x, y, s, t, "sleep", "belly", 0, squash=0.02 * b, shade=False)

# 1) Deniz kiyisi
def s_kiyi(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.07 * (0.5 - 0.5 * math.cos(t / dur * 2 * math.pi)), 560, 520)
    def bg(cc):
        lin(cc, 0, 0, 0, 430, [(0, "#090E36"), (1, "#32428C")]); cc.rectangle(0, 0, 1280, 430); cc.fill()
        lin(cc, 0, 430, 0, 720, [(0, "#24387E"), (1, "#101A52")]); cc.rectangle(0, 430, 1280, 290); cc.fill()
    layer(c, "u_kiyi_bg", bg)
    stars_tw(c, t, 11, 90, 390); shooting(c, t)
    moon(c, 900, 190, 74)
    # deniz feneri
    a = math.sin(t * 0.22)
    poly(c, [(150, 262), (150 + 620, 262 - 90 + a * 110), (150 + 620, 262 + 30 + a * 110)], "#FFF3C2", 0.09)
    poly(c, [(60, 432), (250, 432), (220, 400), (100, 396)], "#141B48")
    poly(c, [(126, 404), (174, 404), (165, 276), (135, 276)], "#D9DEF2"); rrect(c, 131, 330, 38, 24, 3, "#C9506A")
    rrect(c, 132, 250, 36, 28, 6, "#FFE9A8"); poly(c, [(126, 252), (174, 252), (150, 224)], "#C9506A")
    ell(c, 150, 262, 40, 40, "#FFF3C2", 0.18)
    for i in range(16):
        yy = 440 + i * 12; w = 150 - i * 6
        ell(c, 900 + math.sin(t * 0.5 + i) * 18, yy, w * (0.5 + 0.12 * math.sin(t * 0.8 + i)), 3, "#FFF3C2", 0.16)
    for k in range(4):
        yy = 470 + k * 34; ph = t * (0.28 + 0.05 * k) + k * 2
        c.new_path()
        for x in range(0, 1301, 26):
            y = yy + 7 * math.sin(x * 0.018 + ph * 2) + 4 * math.sin(x * 0.043 - ph)
            c.line_to(x, y) if x else c.move_to(x, y)
        col(c, "#8FA8FF", 0.22); c.set_line_width(3); c.stroke()
    # kumsal ve kopuk
    wash = 16 * math.sin(t * 2 * math.pi / 9.0)
    for off, cl, al in ((0, "#DCE8FF", 0.75), (14, "#C9A879", 1.0)):
        c.new_path(); c.move_to(0, 720)
        for x in range(0, 1301, 26):
            c.line_to(x, 596 + off + wash + 14 * math.sin(x * 0.007 + 1) + 4 * math.sin(x * 0.03 + t * 0.6))
        c.line_to(1280, 720); c.close_path(); col(c, cl, al); c.fill()
    rrect(c, 300, 646, 400, 58, 26, "#7C6AD8", 1, "#5848A8", 4)
    for i in range(6): star(c, 335 + i * 66, 682 + 8 * (i % 2), 9, "#FFF3A0")
    sleeping_pamuk(c, 480, 668, 1.0, t)
    fishbowl(f, 660, 640, 58, t * 0.4)
    for sx, sy in ((840, 668), (900, 694), (1100, 660)):
        star(c, sx, sy, 17, "#FF9F6B")
    if t > 30: zzz(c, 560, 430, t, 30, 46)
    c.identity_matrix()
    title_card(c, t, 1.5, 10.0, "Dalga Sesi", "10 Dakikalık Uyku Videosu", 640, 90, 152, 82, 44)
    fade(f, t, dur, 2.0)

# 2) Sualti ruyasi
def jelly(c, x, y, s, t, color):
    p = 0.5 + 0.5 * math.sin(t * 1.3)
    ell(c, x, y, 70 * s, 60 * s, color, 0.10)
    for i in range(5):
        dx = (i - 2) * 15 * s
        curve(c, [(x + dx, y + 8), (x + dx + 12 * math.sin(t + i), y + 40 * s), (x + dx - 12 * math.sin(t + i), y + 66 * s), (x + dx + 8 * math.sin(t * 0.8 + i), y + 96 * s)], color, 4 * s, 0.6)
    w = (38 + 7 * p) * s; h = (34 - 5 * p) * s
    c.new_path(); c.move_to(x - w, y + 8); c.curve_to(x - w, y - h * 1.5, x + w, y - h * 1.5, x + w, y + 8)
    c.curve_to(x + w * 0.5, y - 2, x - w * 0.5, y - 2, x - w, y + 8); c.close_path(); col(c, color, 0.85); c.fill()
    for sx in (-1, 1):
        curve(c, [(x + sx * 12 * s - 6, y - 14 * s), (x + sx * 12 * s - 3, y - 9 * s), (x + sx * 12 * s + 3, y - 9 * s), (x + sx * 12 * s + 6, y - 14 * s)], "#2B2B3A", 3)

def s_sualti(f, t, dur, cues):
    c = f.c
    def bg(cc):
        lin(cc, 0, 0, 0, 720, [(0, "#1C5A9C"), (0.6, "#10316E"), (1, "#081642")]); cc.paint()
        cc.new_path(); cc.move_to(0, 720)
        for x in range(0, 1301, 40): cc.line_to(x, 640 + 22 * math.sin(x * 0.009) + 8 * math.sin(x * 0.031))
        cc.line_to(1280, 720); cc.close_path(); col(cc, "#2A3F78"); cc.fill()
    layer(c, "u_su_bg", bg)
    for i in range(5):
        x = 140 + i * 250 + 40 * math.sin(t * 0.14 + i)
        poly(c, [(x, -10), (x + 60, -10), (x + 210, 640), (x + 70, 640)], "#BFE6FF", 0.045 + 0.02 * math.sin(t * 0.3 + i * 2))
    for i, gx in enumerate((50, 100, 160, 300, 960, 1110, 1170, 1230)):
        h = 130 + (i % 3) * 60; sw = 26 * math.sin(t * 0.5 + i)
        curve(c, [(gx, 700), (gx + sw * 0.5, 700 - h * 0.35), (gx - sw * 0.6, 700 - h * 0.7), (gx + sw, 700 - h)], ("#1F8A72", "#2FA98A")[i % 2], 18)
    for cx, cy, cl in ((230, 668, "#C2567E"), (262, 690, "#E07A9C"), (1040, 676, "#8E6BD0"), (1005, 692, "#B08AF0")):
        ball(c, cx, cy, 34, 26, cl)
    for i, (bx, by, s, cl) in enumerate(((220, 230, 1.0, "#FF9FD0"), (1040, 180, 1.2, "#B7A6FF"), (850, 330, 0.7, "#8FE3FF"))):
        jelly(c, bx + 40 * math.sin(t * 0.11 + i * 2), by + 50 * math.sin(t * 0.17 + i), s, t + i, cl)
    for i in range(7):
        sp = 16 + i * 3; x = ((i * 211 + t * sp) % 1500) - 110
        y = 120 + (i * 83) % 420 + 18 * math.sin(t * 0.5 + i)
        fish(f, x, y, 0.22 + 0.04 * (i % 3), ("#FFB347", "#7FE0C0", "#FF8FA3")[i % 3], t * 0.5 + i)
    # Mavis buyuk, uyuyor gibi suzuluyor
    mx = 640 + 190 * math.sin(t * 0.075); my = 440 + 34 * math.sin(t * 0.4)
    ell(c, mx, my, 150, 110, "#8FD0FF", 0.08)
    fish(f, mx, my, 0.95, "#2F8CFF", t * 0.35)
    r = random.Random(3)
    for i in range(34):
        x = r.random() * 1280; sp = 18 + r.random() * 30; ph = r.random() * 760; sz = 3 + r.random() * 9
        y = 720 - ((t * sp + ph) % 760)
        ell(c, x + 8 * math.sin(t * 0.9 + i), y, sz, sz, "#CFEFFF", 0.22, "#E8F8FF", 1.5)
    title_card(c, t, 2.0, 9.0, "Mavi Rüya", "Balık Maviş ile", 640, 90, 150, 74, 44)
    fade(f, t, dur, 2.0)

# 3) Bulutlarin ustunde
def s_bulut(f, t, dur, cues):
    c = f.c
    def bg(cc):
        lin(cc, 0, 0, 0, 720, [(0, "#0B0C32"), (0.55, "#32246C"), (1, "#8A66B8")]); cc.paint()
    layer(c, "u_bulut_bg", bg)
    stars_tw(c, t, 29, 150, 600); shooting(c, t, 27.0)
    ball(c, 190, 150, 46, 46, "#FF9F6B", "#FFD1A8", "#D9703F")
    c.save(); c.translate(190, 150); c.rotate(-0.3); c.scale(1, 0.3); col(c, "#FFE9A8", 0.85); c.set_line_width(12); c.new_path(); c.arc(0, 0, 76, 0, math.pi); c.stroke(); c.restore()
    ball(c, 1150, 330, 28, 28, "#6FD0C0", "#B8F0E6", "#3F9C8E")
    moon(c, 1000, 160, 88)
    for i, (y, s, sp, a) in enumerate(((470, 1.5, 7, 0.30), (540, 2.0, 11, 0.45), (610, 1.3, 15, 0.55))):
        for k in range(4):
            x = ((k * 420 + i * 150 + t * sp) % 1760) - 240
            kit.cloud_c(c, x, y + 10 * math.sin(t * 0.3 + k), s, "#C9B8F0", a)
    by = 500 + 20 * math.sin(t * 0.45); bx = 600 + 60 * math.sin(t * 0.09)
    for dx, dy, rx, ry in ((-190, 30, 100, 62), (-90, 0, 120, 82), (30, -6, 140, 92), (150, 14, 110, 70), (230, 40, 80, 50), (0, 50, 250, 62)):
        ball(c, bx + dx, by + dy + 30, rx, ry, "#F4F0FF", "#FFFFFF", "#CFC2F0", line=None)
    sleeping_pamuk(c, bx - 20, by + 14, 1.05, t)
    for dx, dy, rx, ry in ((-140, 62, 110, 46), (40, 70, 160, 50), (170, 60, 100, 40)):
        ball(c, bx + dx, by + dy + 30, rx, ry, "#F4F0FF", "#FFFFFF", "#CFC2F0", line=None)
    for i in range(5):
        a = t * 0.12 + i * 1.26
        sx, sy = bx + math.cos(a) * 340, by - 90 + math.sin(a) * 150
        ell(c, sx, sy, 24, 24, "#FFF3A0", 0.12); star(c, sx, sy, 15, "#FFF3A0", t * 0.2 + i)
    if t > 8: zzz(c, bx + 80, by - 250, t, 8, 48)
    title_card(c, t, 2.0, 9.0, "Bulutların Üstünde", "Yumuşacık bir uyku", 640, 90, 150, 70, 42)
    fade(f, t, dur, 2.0)

# 4) Cadir ve kamp atesi
def s_cadir(f, t, dur, cues):
    c = f.c
    camera(c, 1.07 - 0.07 * ease_io(seg(t, 0, dur)), 640, 520)
    def bg(cc):
        lin(cc, 0, 0, 0, 500, [(0, "#070B2C"), (1, "#263A70")]); cc.rectangle(0, 0, 1280, 720); cc.fill()
        for k, (y, amp, cl) in enumerate(((470, 60, "#16224E"), (540, 40, "#1B3452"), (610, 22, "#20483F"))):
            cc.new_path(); cc.move_to(0, 720)
            for x in range(0, 1301, 30): cc.line_to(x, y - amp * math.sin(x * 0.005 + k * 2.1))
            cc.line_to(1280, 720); cc.close_path(); col(cc, cl); cc.fill()
    layer(c, "u_cadir_bg", bg)
    stars_tw(c, t, 47, 130, 420); shooting(c, t, 31.0)
    moon(c, 240, 150, 62)
    # cadir
    poly(c, [(720, 640), (940, 340), (1170, 640)], "#C8607A", 1, "#8E3E58", 6)
    poly(c, [(860, 640), (940, 400), (1030, 640)], "#FFD98A"); ell(c, 945, 570, 150, 120, "#FFD27A", 0.12 + 0.02 * math.sin(t * 1.5))
    curve(c, [(940, 340), (940, 328), (940, 316), (940, 304)], "#8E3E58", 6); poly(c, [(940, 304), (990, 318 + 4 * math.sin(t)), (940, 332)], "#FFE29A")
    sleeping_pamuk(c, 945, 648, 0.72, t)
    # ates (yavas yavas sonuyor)
    k = 1.0 - 0.6 * seg(t, dur * 0.3, dur - 10)
    ell(c, 520, 640, 250 * k + 60, 130 * k + 30, "#FFB46A", 0.10)
    for a in (-0.35, 0.35):
        c.save(); c.translate(520, 668); c.rotate(a); rrect(c, -74, -13, 148, 26, 12, "#7A4A2A", 1, "#4A2A18", 3); c.restore()
    for j, (w, h, cl) in enumerate(((44, 110, "#FF7A1A"), (30, 80, "#FFB02E"), (16, 50, "#FFE680"))):
        sw = math.sin(t * (2.6 + j) + j) * 6
        c.new_path(); c.move_to(520 - w * k, 660); c.curve_to(520 - w * k, 660 - h * 0.4 * k, 520 - w * 0.3 + sw, 660 - h * 0.75 * k, 520 + sw, 660 - h * k)
        c.curve_to(520 + w * 0.3 + sw, 660 - h * 0.75 * k, 520 + w * k, 660 - h * 0.4 * k, 520 + w * k, 660); c.close_path(); col(c, cl); c.fill()
    for i in range(7):
        q = (t * 0.22 + i / 7) % 1
        ell(c, 520 + 40 * math.sin(i * 3 + q * 5), 580 - q * 220, 3, 3, "#FFCF6B", (1 - q) * k)
    tospik(c, 260, 668, 0.95, t, 0, "sleep")
    fishbowl(f, 690, 640, 52, t * 0.4)
    fireflies(f, t, 12, 31, 380, 660)
    if t > 12: zzz(c, 330, 500, t, 12, 38)
    c.identity_matrix()
    title_card(c, t, 2.0, 9.0, "Yıldızlı Kamp", "Herkes uykuda", 640, 90, 150, 74, 44)
    if t > dur - 16:
        title_card(c, t, dur - 16, dur - 3, "İyi geceler", "Tatlı rüyalar", 640, 210, 280, 92, 52)
    fade(f, t, dur, 3.0)

SC = [
    kit.Scene([], s_kiyi, lead=0, tail=0, min_dur=SEG, name="kiyi", ambient=["waves"]),
    kit.Scene([], s_sualti, lead=0, tail=0, min_dur=SEG, name="sualti", ambient=["waves"]),
    kit.Scene([], s_bulut, lead=0, tail=0, min_dur=SEG, name="bulut", ambient=["wind", "waves"]),
    kit.Scene([], s_cadir, lead=0, tail=0, min_dur=SEG, name="cadir", ambient=["crickets", "waves"]),
]
EPISODES = [("20261226_u1_dalga", SC, 1280, 720, 20261226)]

def cover(f):
    c = f.c
    night_sky(f, 2.0, seed=12, n=70, top="#090E36", bot="#32428C", y1=470)
    moon(c, 1000, 390, 92)
    lin(c, 0, 470, 0, 720, [(0, "#24387E"), (1, "#101A52")]); c.rectangle(0, 470, 1280, 250); c.fill()
    for i in range(12):
        ell(c, 1000, 486 + i * 15, 150 - i * 8, 3.5, "#FFF3C2", 0.2)
    c.new_path(); c.move_to(0, 720)
    for x in range(0, 1301, 26): c.line_to(x, 600 + 16 * math.sin(x * 0.007 + 1))
    c.line_to(1280, 720); c.close_path(); col(c, "#C9A879"); c.fill()
    rrect(c, 130, 630, 470, 70, 30, "#7C6AD8", 1, "#5848A8", 4)
    pamuk(c, 340, 668, 1.35, 1.0, "sleep", "belly", 0, shade=False)
    fishbowl(f, 620, 620, 76, 1.0)
    zzz(c, 440, 400, 7.0, 2.0, 60)
    text(c, "UYKU SESİ", 640, 132, 118, "#FFE9A8", "#1B1F5E", 12)
    text(c, "10 Dakika • Dalga Sesi", 640, 232, 60, "#FFFFFF", "#1B1F5E", 8)
COVERS = {"20261226_u1_dalga": cover}
