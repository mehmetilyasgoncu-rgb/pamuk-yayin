"""28 Aralik - 10 dakikalik uyku videosu: Karli Gece (yatak odasi, kuzey isiklari, buz golu, ay salincagi). Konusmasiz."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit
from kit import fish
from ep_20261224 import moon, zzz, title_card, fade

kit.MUSIC_BPM = 44
kit.MUSIC_MEL = 0.42
kit.AMBIENT_VOL = 0.45
SEG = 151.0

def snow(c, t, seed, n, x0, y0, x1, y1, sz=1.0, sp=1.0):
    r = random.Random(seed); h = y1 - y0 + 30; w = x1 - x0
    for i in range(n):
        d = 0.35 + r.random() * 0.65
        x = x0 + (r.random() * w + math.sin(t * 0.45 + i) * 18 * d + t * 4 * d) % w
        y = y0 - 15 + (r.random() * h + t * (16 + 30 * d) * sp) % h
        ell(c, x, y, 3.8 * d * sz, 3.8 * d * sz, "#FFFFFF", 0.35 + 0.55 * d)

def stars(c, t, seed, n, y1):
    r = random.Random(seed)
    for i in range(n):
        x, y = r.random() * 1280, r.random() * y1
        s = 1.0 + r.random() * 2.0
        ell(c, x, y, s, s, "#FFFFFF", 0.3 + 0.4 * (0.5 + 0.5 * math.sin(t * (0.4 + r.random() * 0.7) + i)))

def pine(c, x, y, s, dark="#1B4A4E"):
    rrect(c, x - 9 * s, y - 20 * s, 18 * s, 26 * s, 4, "#5A3A2C")
    for k, (w, hh, yy) in enumerate(((86, 92, 0), (68, 82, 48), (48, 70, 94))):
        top = y - (yy + hh) * s; base = y - (yy + 12) * s
        poly(c, [(x - w * s, base), (x, top), (x + w * s, base)], dark)
        poly(c, [(x - w * 0.42 * s, top + hh * 0.42 * s), (x, top), (x + w * 0.42 * s, top + hh * 0.42 * s),
                 (x + w * 0.14 * s, top + hh * 0.34 * s), (x - w * 0.12 * s, top + hh * 0.46 * s)], "#EAF4FF")

def hill(c, y, amp, ph, color):
    c.new_path(); c.move_to(0, 720)
    for x in range(0, 1301, 26): c.line_to(x, y - amp * math.sin(x * 0.0052 + ph))
    c.line_to(1280, 720); c.close_path(); col(c, color); c.fill()

def sleeper(c, x, y, s, t):
    pamuk(c, x, y, s, t, "sleep", "belly", 0, squash=0.02 * math.sin(t * 1.05), shade=False)

def flames(c, x, y, s, t, k=1.0):
    for j, (w, h, cl) in enumerate(((46, 108, "#FF7A1A"), (31, 78, "#FFB02E"), (17, 48, "#FFE680"))):
        sw = math.sin(t * (2.3 + j * 0.7) + j) * 6 * s
        ww, hh = w * s * k, h * s * k
        c.new_path(); c.move_to(x - ww, y)
        c.curve_to(x - ww, y - hh * 0.4, x - ww * 0.3 + sw, y - hh * 0.75, x + sw, y - hh)
        c.curve_to(x + ww * 0.3 + sw, y - hh * 0.75, x + ww, y - hh * 0.4, x + ww, y)
        c.close_path(); col(c, cl); c.fill()

# 1) Sicacik oda: pencerede kar, sominede ates
def room_bg(cc):
    lin(cc, 0, 0, 0, 560, [(0, "#3A2A55"), (1, "#5A3F6A")]); cc.rectangle(0, 0, 1280, 720); cc.fill()
    for x in range(40, 1280, 90):
        for y in range(40, 540, 90): star(cc, x + (45 if (y // 90) % 2 else 0), y, 5, "#80618F")
    lin(cc, 0, 560, 0, 720, [(0, "#8A5A3E"), (1, "#5E3A2A")]); cc.rectangle(0, 560, 1280, 160); cc.fill()
    for y in (600, 646, 694): rrect(cc, 0, y, 1280, 3, 1, "#4A2C20", 0.6)

def s_oda(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.06 * (0.5 - 0.5 * math.cos(t / dur * 2 * math.pi)), 700, 460)
    layer(c, "k_oda_bg", room_bg)
    # pencere
    c.save(); c.rectangle(520, 70, 420, 290); c.clip()
    lin(c, 0, 70, 0, 360, [(0, "#0A1240"), (1, "#3A55A0")]); c.rectangle(520, 70, 420, 290); c.fill()
    stars(c, t, 5, 40, 250); moon(c, 860, 140, 40)
    hill(c, 330, 18, 1.0, "#C9DCF5"); pine(c, 590, 352, 0.75); pine(c, 660, 340, 0.55); pine(c, 900, 356, 0.65)
    snow(c, t, 8, 90, 520, 70, 940, 360, 0.95)
    c.restore()
    for x, y, w, h in ((508, 58, 444, 14), (508, 358, 444, 20), (508, 58, 14, 316), (938, 58, 14, 316), (724, 70, 10, 290), (520, 208, 420, 10)):
        rrect(c, x, y, w, h, 5, "#E8C9A0")
    for sx, x in ((1, 470), (-1, 990)):
        c.new_path(); c.move_to(x, 44); c.curve_to(x + sx * 110, 60, x + sx * 40, 250, x + sx * 14, 390)
        c.line_to(x - sx * 10, 390); c.close_path(); col(c, "#C8607A"); c.fill()
    rrect(c, 440, 34, 580, 18, 9, "#8E5A3A")
    # somine
    glow = 0.10 + 0.02 * math.sin(t * 2.1) + 0.01 * math.sin(t * 5.3)
    ell(c, 190, 540, 330, 220, "#FFB46A", glow)
    rrect(c, 60, 330, 270, 260, 16, "#9A5C50"); rrect(c, 40, 310, 310, 34, 10, "#C99A72")
    for i in range(3):
        for j in range(5): rrect(c, 70 + j * 52 + (26 if i % 2 else 0), 350 + i * 30, 44, 22, 5, "#B06E5E", 0.7)
    rrect(c, 105, 440, 180, 150, 40, "#1E0F14")
    flames(c, 195, 582, 1.05, t)
    for a in (-0.25, 0.25):
        c.save(); c.translate(195, 582); c.rotate(a); rrect(c, -68, -11, 136, 22, 10, "#6E4028"); c.restore()
    for i, sx in enumerate((90, 150, 250)):
        rrect(c, sx, 268 - (i % 2) * 8, 34, 42 + (i % 2) * 8, 8, ("#7FC8B0", "#FFD27A", "#8FB0FF")[i])
    # yatak
    rrect(c, 1150, 330, 80, 320, 30, "#8E5A3A"); rrect(c, 560, 540, 660, 120, 30, "#B57A52")
    rrect(c, 580, 510, 620, 100, 40, "#F4F0FF"); rrect(c, 1000, 470, 180, 90, 44, "#FFFFFF", 1, "#CFC2F0", 4)
    c.save(); c.translate(905, 548); c.rotate(1.36); sleeper(c, 0, 0, 0.98, t); c.restore()
    br = 5 * math.sin(t * 1.05)
    c.new_path(); c.move_to(570, 560); c.curve_to(700, 496 - br, 890, 500 - br, 985, 520 - br)
    c.curve_to(1010, 550, 1100, 580, 1190, 570); c.line_to(1190, 650); c.line_to(570, 650); c.close_path(); col(c, "#5E7BD8"); c.fill()
    for i in range(7): star(c, 630 + i * 82, 600 + 16 * (i % 2), 11, "#FFF3A0")
    rrect(c, 586, 660, 26, 40, 6, "#7A4A2E"); rrect(c, 1168, 660, 26, 40, 6, "#7A4A2E")
    ell(c, 410, 660, 150, 36, "#C8607A"); ell(c, 410, 660, 112, 26, "#E58A9C")
    tospik(c, 410, 668, 0.85, t, 0, "sleep")
    if t > 20: zzz(c, 1100, 450, t, 20, 44)
    c.identity_matrix()
    title_card(c, t, 1.5, 10.0, "Karlı Gece", "10 Dakikalık Uyku Videosu", 640, 210, 282, 96, 46)
    fade(f, t, dur, 2.0)

# 2) Kuzey isiklari
def aurora(c, t):
    for k, (y, h, cl) in enumerate(((150, 130, "#5CF2B0"), (210, 100, "#6FC8FF"), (120, 90, "#C58BFF"))):
        for p, a in ((1.0, 0.07), (0.62, 0.08), (0.3, 0.09)):
            c.new_path()
            top = [(x, y + 34 * math.sin(x * 0.006 + t * 0.11 + k * 2) + 14 * math.sin(x * 0.017 - t * 0.16)) for x in range(0, 1301, 52)]
            c.move_to(*top[0])
            for q in top[1:]: c.line_to(*q)
            for x, yy in reversed(top): c.line_to(x, yy + h * p + 18 * math.sin(x * 0.011 + t * 0.09 + k))
            c.close_path(); col(c, cl, a); c.fill()

def s_isik(f, t, dur, cues):
    c = f.c
    camera(c, 1.08 - 0.08 * ease_io(seg(t, 0, dur)), 700, 500)
    def sky(cc):
        lin(cc, 0, 0, 0, 560, [(0, "#050A2A"), (1, "#27457C")]); cc.paint()
    layer(c, "k_isik_sky", sky)
    stars(c, t, 17, 110, 400); aurora(c, t)
    def land(cc):
        hill(cc, 500, 55, 0.4, "#7E9CCB")
        for x, s in ((80, 0.9), (170, 0.7), (460, 0.65), (1010, 0.75), (1200, 1.0)): pine(cc, x, 545, s)
        hill(cc, 590, 34, 2.6, "#C3D8F4"); hill(cc, 662, 18, 4.4, "#EAF3FF")
        pine(cc, 60, 690, 1.25, "#16404A"); pine(cc, 1230, 680, 1.1, "#16404A")
    layer(c, "k_isik_land", land)
    # kulube
    rrect(c, 250, 500, 200, 120, 10, "#7A4A34"); 
    for y in (526, 552, 578, 604): rrect(c, 250, y, 200, 3, 1, "#59331F")
    poly(c, [(226, 508), (350, 420), (474, 508)], "#59331F"); poly(c, [(226, 508), (350, 420), (474, 508), (452, 514), (350, 444), (248, 514)], "#F4FAFF")
    ell(c, 310, 566, 90, 60, "#FFD27A", 0.14 + 0.02 * math.sin(t * 1.3))
    rrect(c, 284, 540, 52, 50, 8, "#FFD98A"); rrect(c, 308, 540, 4, 50, 1, "#7A4A34"); rrect(c, 284, 563, 52, 4, 1, "#7A4A34")
    rrect(c, 376, 548, 48, 72, 10, "#4A2A1A")
    for i in range(5):
        q = (t * 0.07 + i / 5) % 1
        ell(c, 420 + 40 * q + 10 * math.sin(q * 7), 440 - 120 * q, 10 + 22 * q, 9 + 18 * q, "#DDE8FF", 0.3 * (1 - q))
    rrect(c, 408, 436, 26, 40, 4, "#59331F")
    # uyuyan kardan adam
    ball(c, 900, 610, 62, 54, "#F6FBFF", "#FFFFFF", "#C9DCF5"); ball(c, 900, 530, 42, 40, "#F6FBFF", "#FFFFFF", "#C9DCF5")
    for sx in (-15, 15): curve(c, [(900 + sx - 8, 520), (900 + sx - 4, 526), (900 + sx + 4, 526), (900 + sx + 8, 520)], "#2B2B3A", 3.5)
    poly(c, [(900, 532), (940, 542), (900, 546)], "#FF9F45")
    rrect(c, 862, 562, 78, 18, 9, "#E0607A"); rrect(c, 916, 570, 18, 52, 8, "#E0607A")
    rrect(c, 872, 484, 56, 14, 6, "#3D4F9E"); rrect(c, 882, 450, 36, 40, 10, "#3D4F9E")
    # Pamuk ile Tospik
    rrect(c, 540, 648, 270, 44, 20, "#7C6AD8", 1, "#5848A8", 4)
    sleeper(c, 640, 668, 0.9, t); tospik(c, 760, 670, 0.7, t + 2, 0, "sleep")
    snow(c, t, 23, 170, 0, 0, 1280, 720, 1.0, 0.85)
    if t > 14: zzz(c, 700, 480, t, 14, 42)
    c.identity_matrix()
    title_card(c, t, 2.0, 9.0, "Kuzey Işıkları", "Gökyüzü dans ediyor", 640, 90, 150, 74, 42)
    fade(f, t, dur, 2.0)

# 3) Buz golu ve iglo
def s_buz(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.07 * ease_io(seg(t, 0, dur)), 640, 500)
    def bg(cc):
        lin(cc, 0, 0, 0, 430, [(0, "#0A0E36"), (1, "#4A5AA8")]); cc.paint()
        hill(cc, 420, 40, 1.8, "#8FA9D8")
        for x, s in ((60, 0.8), (140, 0.55), (560, 0.45), (640, 0.55), (1180, 0.75), (1240, 0.55)): pine(cc, x, 455, s)
        lin(cc, 0, 440, 0, 720, [(0, "#A9D4F2"), (1, "#4E86C8")]); cc.rectangle(0, 452, 1280, 268); cc.fill()
        for i in range(16):
            x = (i * 311) % 1280; y = 480 + (i * 67) % 220
            curve(cc, [(x, y), (x + 40, y - 6), (x + 80, y - 10), (x + 130, y - 8)], "#FFFFFF", 2.5, 0.35)
    layer(c, "k_buz_bg", bg)
    stars(c, t, 31, 100, 360); moon(c, 970, 150, 76)
    for i in range(12):
        ell(c, 970 + math.sin(t * 0.35 + i) * 10, 472 + i * 14, 110 - i * 7, 3, "#FFF3C2", 0.28)
    # iglo
    ell(c, 330, 560, 250, 170, "#FFD27A", 0.08)
    c.new_path(); c.arc(300, 580, 160, math.pi, 2 * math.pi); c.close_path(); col(c, "#EAF5FF"); c.fill()
    for k, yy in enumerate((540, 500, 460)):
        hw = math.sqrt(max(0, 160 ** 2 - (580 - yy) ** 2))
        rrect(c, 300 - hw, yy, hw * 2, 3, 1, "#B5D0EE")
        x = 300 - hw + 30 + (k % 2) * 25
        while x < 300 + hw - 10: rrect(c, x, yy, 3, 40, 1, "#B5D0EE"); x += 62
    c.new_path(); c.arc(400, 582, 70, math.pi, 2 * math.pi); c.close_path(); col(c, "#D5E8FB"); c.fill()
    c.new_path(); c.arc(400, 582, 48, math.pi, 2 * math.pi); c.close_path(); col(c, "#FFC870", 0.95 + 0.05 * math.sin(t)); c.fill()
    hill(c, 596, 0, 0, "#EAF3FF") if False else None
    ell(c, 330, 600, 300, 44, "#EAF3FF")
    rrect(c, 470, 612, 250, 48, 22, "#C8607A", 1, "#8E3E58", 4)
    sleeper(c, 590, 632, 0.9, t)
    br = 3 * math.sin(t * 1.05)
    rrect(c, 505, 612 - br, 175, 38 + br, 18, "#5E7BD8")
    for i in range(3): star(c, 535 + i * 56, 632, 9, "#FFF3A0")
    # buzun altinda Mavis
    mx = 900 + 150 * math.sin(t * 0.06); my = 640 + 10 * math.sin(t * 0.35)
    ell(c, mx, my, 110, 52, "#1F4E94", 0.55)
    fish(f, mx, my, 0.42, "#2F8CFF", t * 0.3)
    ell(c, mx, my, 110, 52, "#A9D4F2", 0.22)
    tospik(c, 180, 668, 0.8, t, 0, "sleep")
    snow(c, t, 41, 140, 0, 0, 1280, 720, 1.05, 0.7)
    if t > 12: zzz(c, 640, 470, t, 12, 40)
    c.identity_matrix()
    title_card(c, t, 2.0, 9.0, "Buz Gölü", "Maviş de uykuda", 640, 90, 150, 74, 44)
    fade(f, t, dur, 2.0)

# 4) Ay salincagi
def s_ay(f, t, dur, cues):
    c = f.c
    camera(c, 1.06 - 0.06 * ease_io(seg(t, 0, dur)), 640, 400)
    def bg(cc):
        lin(cc, 0, 0, 0, 720, [(0, "#070A2E"), (0.6, "#2B2668"), (1, "#6C5AA8")]); cc.paint()
    layer(c, "k_ay_bg", bg)
    stars(c, t, 53, 160, 640)
    bx = 640 + 26 * math.sin(t * 0.14); by = 430 + 14 * math.sin(t * 0.33)
    ell(c, bx, by - 30, 300, 260, "#FFF3B0", 0.07)
    c.new_path(); c.arc(bx, by - 90, 230, 0.12 * math.pi, 0.88 * math.pi)
    c.curve_to(bx - 110, by + 62, bx + 110, by + 62, bx + 230 * math.cos(0.12 * math.pi), by - 90 + 230 * math.sin(0.12 * math.pi))
    c.close_path(); col(c, "#FFE9A0"); c.fill()
    for dx, dy, rr in ((-150, 52, 12), (120, 70, 9), (30, 112, 14), (-60, 118, 8)):
        ell(c, bx + dx, by + dy, rr, rr * 0.8, "#F2D57A")
    sleeper(c, bx - 10, by + 68, 1.0, t)
    for i in range(6):
        a = t * 0.1 + i * 1.05
        sx, sy = bx + math.cos(a) * 390, by - 80 + math.sin(a) * 190
        ell(c, sx, sy, 24, 24, "#FFF3A0", 0.12); star(c, sx, sy, 15, "#FFF3A0", t * 0.18 + i)
    for i, (y, s, sp, a) in enumerate(((610, 1.6, 6, 0.5), (660, 2.1, 9, 0.75))):
        for k in range(4):
            x = ((k * 430 + i * 170 + t * sp) % 1760) - 240
            kit.cloud_c(c, x, y + 8 * math.sin(t * 0.25 + k), s, "#C9B8F0", a)
    snow(c, t, 61, 120, 0, 0, 1280, 720, 1.1, 0.55)
    if t > 8: zzz(c, bx + 110, by - 220, t, 8, 46)
    c.identity_matrix()
    title_card(c, t, 2.0, 9.0, "Ay Salıncağı", "Tatlı bir rüya", 640, 90, 150, 74, 44)
    if t > dur - 18:
        title_card(c, t, dur - 18, dur - 4, "İyi geceler", "Tatlı rüyalar", 640, 130, 200, 92, 52)
    fade(f, t, dur, 4.0)

SC = [
    kit.Scene([], s_oda, lead=0, tail=0, min_dur=SEG, name="oda", ambient=["wind"]),
    kit.Scene([], s_isik, lead=0, tail=0, min_dur=SEG, name="isik", ambient=["wind"]),
    kit.Scene([], s_buz, lead=0, tail=0, min_dur=SEG, name="buz", ambient=["wind"]),
    kit.Scene([], s_ay, lead=0, tail=0, min_dur=SEG, name="ay", ambient=["wind"]),
]
EPISODES = [("20261228_u1_karli_gece", SC, 1280, 720, 20261228)]

def cover(f):
    c = f.c
    lin(c, 0, 0, 0, 720, [(0, "#0A0E36"), (1, "#3E57A0")]); c.paint()
    stars(c, 2.0, 17, 90, 450); aurora(c, 9.0); moon(c, 1085, 380, 82)
    hill(c, 540, 50, 0.4, "#7E9CCB")
    for x, s in ((90, 1.15), (210, 0.85), (1170, 1.2), (1040, 0.8)): pine(c, x, 640, s)
    hill(c, 630, 26, 2.6, "#EAF3FF")
    rrect(c, 330, 628, 520, 72, 32, "#7C6AD8", 1, "#5848A8", 4)
    sleeper(c, 520, 668, 1.4, 1.0); tospik(c, 780, 672, 1.05, 1.0, 0, "sleep")
    snow(c, 3.0, 23, 140, 0, 0, 1280, 720, 1.4)
    zzz(c, 620, 420, 7.0, 2.0, 60)
    text(c, "KARLI GECE", 640, 138, 122, "#FFE9A8", "#1B1F5E", 12)
    text(c, "10 Dakika • Uyku Müziği", 640, 240, 60, "#FFFFFF", "#1B1F5E", 8)
COVERS = {"20261228_u1_karli_gece": cover}
