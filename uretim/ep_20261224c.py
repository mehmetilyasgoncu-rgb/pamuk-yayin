import sys; sys.path.insert(0, '/home/claude/scripts')
from kit import *
from ep_long import popk, RAINBOW

# Uzun video (sesli): "Meyveleri öğreniyoruz" — muz, çilek, portakal, üzüm, karpuz.
# Her sahne ayrı düzen: pazar tezgâhı, palmiye, çilek tarlası, portakal bahçesi + meyve suyu, asma çardağı, plaj,
# raf quiz'i, piknik quiz'i, tabakta sayma, sepete düşen meyveler, renk kartları şarkısı, kapanış.

YEL, RED, ORG, PUR, GRN = "#F5B800", "#E8283C", "#FF8A1F", "#8B3FD9", "#2EAD4B"

def chip(c, s, x, y, t, t0, color, size=100):
    w = popk(t, t0, 0.5)
    if w > 0.02:
        text(c, s, x, y, size * w, color, "#FFFFFF", 10)

def pill(c, s, x, y, t, t0, color, tcolor="#FFFFFF", size=44, w=300):
    k = popk(t, t0, 0.45)
    if k > 0.02:
        c.save(); c.translate(x, y); c.scale(k, k)
        rrect(c, -w / 2, -34, w, 68, 34, color, 1, "#FFFFFF", 6)
        text(c, s, 0, 15, size, tcolor)
        c.restore()

def qbubble(c, t, t0, t1, x, y, color):
    if t0 < t < t1:
        q = popk(t, t0, 0.35)
        rrect(c, x - 55 * q, y - 55 * q, 110 * q, 110 * q, 40 * q, "#FFFFFF", 0.95, color, 5)
        text(c, "?", x, y + 36 * q, 100 * q, color)

def pamuk(f, t, cues, x=230, y=685, s=1.1, hop=0.0, wave=0, look=10):
    bunny(f, x, y, s, t, hop=hop, wave=wave, mouth=mouth(t, cues), look=look)

def table(c, cx, top, floor_y, w=430, color="#C98B4B", leg="#9A6430"):
    for dx in (-w / 2 + 34, w / 2 - 34):
        rrect(c, cx + dx - 16, top + 20, 32, floor_y - top - 20, 8, leg, 1, "#00000022", 3)
    rrect(c, cx - w / 2, top, w, 38, 14, color, 1, "#00000026", 4)

def fishbowl(f, x, y, r, t):
    c = f.c
    ell(c, x, y + r * 0.95, r * 0.7, r * 0.12, "#000000", 0.12)
    ell(c, x, y, r, r * 0.92, "#BFE3FF", 0.35, "#E4F2FF", 6)
    ell(c, x, y + r * 0.2, r * 0.9, r * 0.66, "#2F6FD0", 0.30)
    fish(f, x + math.sin(t * 0.9) * r * 0.2, y + r * 0.05 + math.sin(t * 1.3) * 6, r / 130, "#2F8CFF", t, flip=math.cos(t * 0.9) < 0)
    for i in range(3):
        q = ((t * 0.5 + i * 0.33) % 1.0)
        ell(c, x + r * 0.3 + math.sin(t + i) * 6, y - q * r * 0.8, 5 + i, 5 + i, "#FFFFFF", 0.5 * (1 - q), "#FFFFFF", 1)
    ell(c, x - r * 0.45, y - r * 0.4, r * 0.12, r * 0.22, "#FFFFFF", 0.35)

def check(c, x, y, s, color="#2EAD4B"):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 34, 34, "#FFFFFF", 1, color, 6)
    col(c, color); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(-16, 2); c.line_to(-4, 14); c.line_to(18, -12); c.stroke()
    c.restore()

def awning(f, h=110, a="#FF5C6C", b="#FFFFFF"):
    c = f.c; n = 12; w = f.W / n
    for i in range(n):
        cc = a if i % 2 == 0 else b
        rrect(c, i * w, -10, w + 1, h + 10, 0, cc)
        ell(c, i * w + w / 2, h, w / 2, 26, cc, 1, "#00000018", 2)

def palm(c, x, y, s, t, lean=1.0):
    sw = math.sin(t * 1.2) * 3
    col(c, "#A9743F"); c.set_line_width(30 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    tx, ty = x + 25 * s * lean + sw, y - 330 * s
    c.new_path(); c.move_to(x, y); c.curve_to(x + 30 * s * lean, y - 120 * s, x - 10 * s * lean, y - 240 * s, tx, ty); c.stroke()
    for k, ang in enumerate((-3.4, -2.85, -2.3, -1.75, -1.25, -0.75, -0.25, 0.25)):
        c.save(); c.translate(tx, ty); c.rotate(ang + math.sin(t * 1.5 + k) * 0.04)
        c.new_path(); c.move_to(0, 0); c.curve_to(60 * s, -55 * s, 140 * s, -45 * s, 195 * s, 22 * s)
        c.curve_to(130 * s, -8 * s, 60 * s, 2 * s, 0, 0); c.close_path()
        col(c, "#3FAE57"); c.fill_preserve(); col(c, "#2E8A43"); c.set_line_width(3); c.stroke()
        c.restore()
    return tx, ty

def small_tree_orange(c, x, y, s, t):
    tree(c, x, y, s, t)
    for dx, dy in ((-34, -186), (30, -160), (-66, -116), (62, -122), (0, -128), (-4, -222), (40, -206)):
        orange(c, x + dx * s, y + dy * s, 0.3 * s, t, leafy=False)

# ---------------- 1) giriş: pazar tezgâhı ----------------
def m_intro(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFF4DC"), (1, "#FFE0B2")])
    for i in range(7):
        ell(c, 120 + i * 190, 190 + (i % 2) * 26, 9, 9, "#FFFFFF", 0.5)
    awning(f)
    rainbow_text(c, "Meyveler", 800, 290, 125 * popk(t, 0.1), RAINBOW, "#FFFFFF", 10)
    table(c, 800, 580, 720, 840)
    t0 = cues[2] + 0.1; L = cues.lens[2] / 5.2
    items = [
        lambda k: banana(c, 520, 540, 0.7 * k, -0.15),
        lambda k: strawberry(c, 660, 520, 0.8 * k),
        lambda k: orange(c, 800, 526, 0.85 * k, t),
        lambda k: grapes(c, 940, 490, 0.9 * k, PUR, t),
        lambda k: watermelon_slice(c, 1090, 524, 0.8 * k),
    ]
    for i, fn in enumerate(items):
        k = popk(t, t0 + i * L, 0.5)
        if k > 0.02:
            fn(k)
    pamuk(f, t, cues, 200, 705, 1.25, hop=abs(math.sin(t * 3.2)) * 14, wave=1, look=0)

# ---------------- 2) muz: palmiye ----------------
def m_muz(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#9BE0FF"), (1, "#FFF6D8")], 0, 640)
    sun(c, 150, 120, 56, t)
    clouds(f, t, 2, 100)
    hill(f, 560, 14, 0.006, 2.0, "#F2D493"); hill(f, 650, 10, 0.01, 0.5, "#E9C47A")
    tx, ty = palm(c, 1120, 660, 1.05, t, lean=-1.0)
    for i, (dx, rot) in enumerate(((-6, 1.25), (12, 1.45), (30, 1.65))):
        c.save(); c.translate(tx + dx - 20, ty + 18); c.rotate(math.sin(t * 1.4 + i) * 0.05); banana(c, 0, 50, 0.55, rot); c.restore()
    palm(c, 420, 640, 0.6, t + 1.3, lean=1.0)
    k = popk(t, cues[0] + 0.2, 0.55)
    p = seg(t, cues[3] + 0.3, cues[3] + 1.6)
    if k > 0.02:
        c.save(); c.translate(740, 420); c.rotate(-0.25 + math.sin(t * 2.2) * 0.03)
        banana(c, 0, 0, 2.0 * k, 0, peel=p, t=t)
        c.restore()
    chip(c, "MUZ", 740, 190, t, cues[0] + 0.3, YEL, 120)
    pill(c, "SARI", 740, 600, t, cues[1], "#FFD93B", "#6B4A00", 46, 220)
    if t > cues[2] and t < cues[2] + 2.2:
        sparkles(f, t, 740, 420, 230, 8, "#FFFFFF", 14, seed=31)
    pamuk(f, t, cues, 250, 688, 1.1, wave=1 if t > cues[1] else 0)

# ---------------- 3) çilek: tarla ----------------
def m_cilek(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFE3EC"), (1, "#FFF6E0")], 0, 340)
    hill(f, 300, 14, 0.007, 0.5, "#8EDB7E")
    rrect(c, 0, 330, f.W, f.H - 330, 0, "#7FD36C")
    for y0, sc in ((370, 0.55), (460, 0.75), (590, 1.0)):
        rrect(c, 0, y0, f.W, 46 * sc, 0, "#8A5A34")
        for i in range(int(f.W / (150 * sc)) + 2):
            px = i * 150 * sc + (40 if y0 == 460 else 0)
            for dx in (-26, 0, 26):
                ell(c, px + dx * sc, y0 - 4 * sc, 30 * sc, 18 * sc, "#3FB950", 1, "#2C8F3C", 2)
            strawberry(c, px + 8 * sc, y0 - 8 * sc, 0.26 * sc, t, crown=False)
    k = popk(t, cues[0] + 0.2, 0.55)
    if k > 0.02:
        ell(c, 850, 590, 150 * k, 24 * k, "#00000020")
        strawberry(c, 850, 400 + math.sin(t * 2) * 5, 2.4 * k, t)
    chip(c, "ÇİLEK", 850, 150, t, cues[0] + 0.3, RED, 110)
    pill(c, "KIRMIZI", 1110, 270, t, cues[1], RED, "#FFFFFF", 44, 250)
    if t > cues[2] - 0.2 and t < cues[2] + cues.lens[2] + 0.4:
        sparkles(f, t, 850, 410, 140, 10, "#FFE066", 15, seed=37)
        pill(c, "ÇEKİRDEK", 540, 330, t, cues[2], "#FF9F1C", "#FFFFFF", 40, 260)
    pamuk(f, t, cues, 250, 692, 1.1, wave=1 if t > cues[1] else 0)

# ---------------- 4) portakal: bahçe + portakal suyu ----------------
def m_portakal(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#BDEBFF"), (1, "#F0FAFF")], 0, 480)
    hill(f, 430, 18, 0.006, 1.0, "#7AD56B"); hill(f, 540, 14, 0.009, 3.0, "#58BE55")
    clouds(f, t, 2, 90)
    small_tree_orange(c, 230, 660, 1.9, t)
    table(c, 830, 560, 705, 420)
    fill = seg(t, cues[2] + 0.9, cues[3] + 1.0) * 0.82
    juice_glass(c, 930, 560, 1.5, fill, "#FF9F1C", t)
    k = popk(t, cues[0] + 0.2, 0.55)
    p1 = ease_io(seg(t, cues[2] - 0.1, cues[2] + 0.8))
    sq = ease_io(seg(t, cues[2] + 0.8, cues[2] + 2.4))
    ox = lerp(640, 920, p1); oy = lerp(400, 300, p1) + math.sin(t * 2) * (1 - p1) * 4
    if k > 0.02:
        if t < cues[2] + 0.9:
            orange(c, ox, oy, 1.45 * k, t, leafy=(p1 < 0.1))
        else:
            orange_half(c, ox, oy + math.sin(t * 9) * 4, 1.45, 0.5)
    if t > cues[2] + 0.9 and t < cues[3] + 1.2:
        for i in range(4):
            q = ((t * 1.6 + i * 0.25) % 1.0)
            raindrop(c, 920 + (i - 1.5) * 14, 350 + q * 140, 0.8, "#FF9F1C", 1 - q * 0.5)
    chip(c, "PORTAKAL", 640, 120, t, cues[0] + 0.3, ORG, 100)
    pill(c, "TURUNCU", 480, 560, t, cues[1], ORG, "#FFFFFF", 44, 280)
    if t > cues[3] + 1.0 and t < cues[3] + 3.0:
        sparkles(f, t, 930, 470, 120, 7, "#FFE066", 13, seed=41)
    pamuk(f, t, cues, 1130, 700, 1.0, wave=1 if t > cues[3] else 0, look=-12)

# ---------------- 5) üzüm: asma çardağı ----------------
def m_uzum(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#D8F0FF"), (1, "#F4FBFF")], 0, 620)
    hill(f, 520, 16, 0.006, 2.0, "#8EDB7E"); hill(f, 620, 12, 0.009, 0.8, "#6FCF5C")
    rrect(c, 90, 100, 34, 620, 8, "#9A6430", 1, "#00000022", 3); rrect(c, 1156, 100, 34, 620, 8, "#9A6430", 1, "#00000022", 3)
    rrect(c, 60, 100, 1160, 34, 10, "#B27A43", 1, "#00000022", 3)
    for i in range(14):
        leaf(c, 100 + i * 85, 110 + (i % 2) * 28, 0.42, "#3FAE57" if i % 3 else "#2E9A4A", rot=0.5 + (i % 4) * 0.7)
    for i, bx in enumerate((450, 690, 930)):
        k = popk(t, cues[0] + 0.1 + i * 0.12, 0.5)
        if k > 0.02:
            c.save(); c.translate(bx, 134); c.rotate(math.sin(t * 1.3 + i) * 0.04)
            grapes(c, 0, 106 * 1.25 * k, 1.25 * k, PUR if i != 1 else "#7B34C8", t)
            c.restore()
    pb = ease_out(seg(t, cues[3] - 1.8, cues[3]))
    if pb > 0:
        bx = lerp(1420, 1060, pb); by = lerp(300, 78, pb)
        bird(f, bx, by + (math.sin(t * 6) * 3 if pb >= 1 else 0), 0.85, "#6CB6FF", t, flap=pb < 1)
    chip(c, "ÜZÜM", 700, 640, t, cues[0] + 0.3, PUR, 100)
    pill(c, "MOR", 1030, 640, t, cues[2], PUR, "#FFFFFF", 44, 190)
    if t > cues[1] and t < cues[1] + 2.5:
        sparkles(f, t, 690, 300, 160, 9, "#FFE066", 14, seed=43)
    pamuk(f, t, cues, 250, 690, 1.1, wave=1 if t > cues[3] else 0)

# ---------------- 6) karpuz: plaj ----------------
def m_karpuz(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#8FDBFF"), (1, "#E6F8FF")], 0, 340)
    sun(c, 1120, 120, 62, t)
    rrect(c, 0, 330, f.W, 120, 0, "#3AA9F0")
    col(c, "#FFFFFF", 0.55); c.set_line_width(5)
    for r in range(3):
        c.new_path()
        for x in range(0, f.W + 20, 20):
            yy = 362 + r * 34 + math.sin(x * 0.03 + t * 1.5 + r) * 6
            c.line_to(x, yy) if x else c.move_to(x, yy)
        c.stroke()
    rrect(c, 0, 440, f.W, 280, 0, "#F6DDA0")
    umbrella(c, 1060, 350, 1.25, "#FF5C7A", 0.08, 270, t)
    k = popk(t, cues[0] + 0.2, 0.55)
    sw = ease_io(seg(t, cues[1] + 0.9, cues[1] + 1.6))
    if k > 0.02 and sw < 1:
        ell(c, 600, 640, 140 * k, 20 * k, "#00000022")
        watermelon_whole(c, 600, 540, 1.5 * k * (1 - sw), sx=1 + 0.1 * math.sin(t * 3) * 0.2)
    if sw > 0:
        ell(c, 600, 670, 190 * sw, 22 * sw, "#00000022")
        watermelon_slice(c, 600, 540, 1.9 * sw)
    chip(c, "KARPUZ", 600, 200, t, cues[0] + 0.3, GRN, 110)
    if t > cues[2] and t < cues[2] + 2.6:
        sparkles(f, t, 600, 560, 150, 8, "#FFFFFF", 12, seed=47)
    if t > cues[3] and t < cues[3] + 3.0:
        for i in range(5):
            q = ((t * 1.4 + i * 0.2) % 1.0)
            raindrop(c, 470 + i * 65, 470 - 90 * math.sin(q * math.pi), 0.8, "#FF8FA3", 1 - q * 0.6)
    pamuk(f, t, cues, 200, 692, 1.1, wave=1 if t > cues[3] else 0)

# ---------------- 7) quiz 1: raf ----------------
def q_sari(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#E6F7EA"), (1, "#CFEFD8")])
    rrect(c, 250, 520, 780, 34, 10, "#C98B4B", 1, "#00000026", 4)
    for bx in (330, 950):
        poly(c, [(bx - 20, 554), (bx + 20, 554), (bx, 620)], "#9A6430")
    ans = cues[2]
    hop = abs(math.sin(seg(t, ans, ans + 1.6) * math.pi * 3)) * 70 * (1 if ans < t < ans + 1.6 else 0)
    strawberry(c, 430, 470, 1.15, t)
    banana(c, 640, 470 - hop, 1.35, -0.15, t=t)
    grapes(c, 850, 440, 1.1, PUR, t)
    if t > ans:
        a = popk(t, ans, 0.5)
        ell(c, 640, 440 - hop, 150 * a, 110 * a, "#00000000", 0, "#FFD93B", 10)
        check(c, 760, 360 - hop, a)
        sparkles(f, t, 640, 430, 170, 8, "#FFE066", 14, seed=53)
    qbubble(c, t, cues[1] - 0.2, ans, 640, 250, YEL)
    chip(c, "SARI", 640, 190, t, ans, YEL, 110)
    pamuk(f, t, cues, 180, 700, 1.1, wave=1 if t > ans else 0)
    fishbowl(f, 1130, 560, 85, t)

# ---------------- 8) quiz 2: piknik ----------------
def q_turuncu(f, t, dur, cues):
    c = f.c
    meadow(f, t); sun(c, 1140, 105, 48, t); clouds(f, t, 2, 100)
    for r in range(6):
        for q in range(14):
            cc = "#FFB3B3" if (r + q) % 2 == 0 else "#FFFFFF"
            rrect(c, 140 + q * 71, 470 + r * 42, 72, 43, 0, cc)
    ans = cues[1]
    hop = abs(math.sin(seg(t, ans, ans + 1.6) * math.pi * 3)) * 70 * (1 if ans < t < ans + 1.6 else 0)
    for x in (470, 700, 930):
        plate(c, x, 640, 0.6)
    watermelon_slice(c, 470, 595, 1.05)
    orange(c, 700, 560 - hop, 1.25, t)
    banana(c, 930, 575, 1.25, -0.1, t=t)
    if t > ans:
        a = popk(t, ans, 0.5)
        ell(c, 700, 560 - hop, 118 * a, 118 * a, "#00000000", 0, "#FF8A1F", 10)
        check(c, 800, 470 - hop, a)
        sparkles(f, t, 700, 540, 150, 8, "#FFE066", 14, seed=59)
    qbubble(c, t, cues[0] - 0.2, ans, 700, 260, ORG)
    chip(c, "TURUNCU", 700, 190, t, ans, ORG, 100)
    pamuk(f, t, cues, 210, 692, 1.0, wave=1 if t > ans else 0)

# ---------------- 9) sayma: tabakta çilek ----------------
def m_say(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFEAF2"), (1, "#FFD6E6")])
    rrect(c, 0, 520, f.W, 200, 0, "#FFF8E8")
    for q in range(0, f.W, 80):
        rrect(c, q, 520, 40, 200, 0, "#FFE3EC")
    plate(c, 470, 610, 1.4)
    pos = [(290, 553), (410, 553), (530, 553), (650, 553)]
    for i, (px, py) in enumerate(pos):
        k = popk(t, cues[2 + i] - 0.15, 0.45)
        if k > 0.02:
            strawberry(c, px, py, 0.9 * k, t)
    n = sum(1 for i in range(4) if t >= cues[2 + i] - 0.1)
    if n:
        base = max(cues[2 + n - 1] - 0.1, 0)
        w = popk(t, base, 0.4)
        text(c, str(n), 950, 360, 280 * w, RED if n < 4 else GRN, "#FFFFFF", 14)
    if t > cues[5] and t < cues[5] + 3:
        sparkles(f, t, 950, 270, 170, 9, "#FFE066", 15, seed=61)
    chip(c, "ÇİLEK", 640, 110, t, cues[0] + 0.3, RED, 90)
    pamuk(f, t, cues, 1090, 706, 1.0, wave=1 if t > cues[5] else 0, look=-12)

# ---------------- 10) sepete düşen meyveler ----------------
def m_sepet(f, t, dur, cues):
    c = f.c
    meadow(f, t); sun(c, 1150, 100, 46, t); clouds(f, t, 2, 110)
    tree(c, 1130, 640, 1.5, t)
    bx, by, bs = 760, 700, 1.55
    basket_back(c, bx, by, bs)
    # (cue idx, çizim, hedef x, y) — meyveler sepetin içinde kalır
    landing = [
        (1, lambda x, y: banana(c, x, y, 0.62, -0.2), 700, by - 112),
        (2, lambda x, y: strawberry(c, x, y, 0.62), 800, by - 108),
        (3, lambda x, y: orange(c, x, y, 0.72, t, leafy=False), 745, by - 108),
        (4, lambda x, y: grapes(c, x, y - 30, 0.7, PUR, t), 690, by - 112),
        (5, lambda x, y: watermelon_slice(c, x, y - 24, 0.62), 820, by - 112),
    ]
    names = {1: ("MUZ", YEL), 2: ("ÇİLEK", RED), 3: ("PORTAKAL", ORG), 4: ("ÜZÜM", PUR), 5: ("KARPUZ", GRN)}
    for idx, fn, lx, ly in landing:
        d0 = cues[idx] - 0.1
        if t < d0:
            continue
        p = seg(t, d0, d0 + 0.85)
        y = lerp(-120, ly, p * p) - (abs(math.sin(p * math.pi * 2)) * 10 if p >= 1 else 0)
        fn(lx, y)
    basket_front(c, bx, by, bs)
    cur = [i for i in names if t >= cues[i] - 0.1]
    if cur and t < cues[cur[-1]] + 2.2:
        s_, cc = names[cur[-1]]
        chip(c, s_ + "!", 400, 120, t, cues[cur[-1]] - 0.1, cc, 84)
    if t > cues[6]:
        sparkles(f, t, 760, 560, 190, 10, "#FFE066", 15, seed=67)
    pamuk(f, t, cues, 260, 700, 1.15, wave=1, hop=(abs(math.sin(t * 6)) * 22 if t > cues[6] else 0))

# ---------------- 11) meyve şarkısı: renk kartları ----------------
CARDS = [("MUZ", "#FFD93B", "muz"), ("ÇİLEK", "#E8283C", "cilek"), ("PORTAKAL", "#FF8A1F", "portakal"), ("ÜZÜM", "#8B3FD9", "uzum"), ("KARPUZ", "#2EAD4B", "karpuz")]

def card_fruit(c, kind, x, y, s, t):
    if kind == "muz": banana(c, x, y - 8 * s, 0.85 * s, -0.15, t=t)
    elif kind == "cilek": strawberry(c, x, y - 8 * s, 0.9 * s, t)
    elif kind == "portakal": orange(c, x, y, 1.0 * s, t)
    elif kind == "uzum": grapes(c, x, y + 12 * s, 0.85 * s, "#8B3FD9", t)
    else: watermelon_whole(c, x, y, 0.8 * s)

def m_sarki(f, t, dur, cues):
    c = f.c
    act = -1
    for i in range(5):
        if cues[i + 1] - 0.1 <= t < cues[i + 1] + cues.lens[i + 1] + 0.4:
            act = i
    base = ("#FFF8E1", "#FFE3F1")
    if act >= 0:
        tint = CARDS[act][1]
        vgrad(f, [(0, mixc(base[0], tint, 0.25)), (1, mixc(base[1], tint, 0.35))])
    else:
        vgrad(f, [(0, base[0]), (1, base[1])])
    r = random.Random(5)
    for i in range(16):
        x = r.random() * f.W; y = (r.random() * f.H + t * 28) % f.H
        star(c, x, y, 8 + 5 * math.sin(t * 2 + i), ["#FFE066", "#FF9FB5", "#9ED0FF"][i % 3], t + i)
    text(c, "Meyve Şarkısı", 640, 100, 66 * popk(t, 0.2), "#FF6B8B", "#FFFFFF", 8)
    for i, (lab, cc, kind) in enumerate(CARDS):
        x = 150 + i * 245; y = 290
        k = popk(t, cues[i + 1] - 0.5, 0.5)
        on = (i == act)
        sc = (1.18 if on else 1.0) * (0.6 + 0.4 * k)
        c.save(); c.translate(x, y); c.scale(sc, sc)
        ell(c, 0, 0, 105, 105, "#FFFFFF", 1, cc, 12 if on else 6)
        ell(c, 0, 0, 90, 90, mixc(cc, "#FFFFFF", 0.78))
        card_fruit(c, kind, 0, 4, 0.9, t)
        c.restore()
        if k > 0.3:
            text(c, lab, x, 455, 36 * sc, cc if cc != "#FFD93B" else "#E0A800", "#FFFFFF", 6)
        if on:
            sparkles(f, t, x, y, 150, 6, "#FFE066", 14, seed=70 + i)
    pamuk(f, t, cues, 640, 712, 0.8, hop=(abs(math.sin(t * 5)) * 18 if act >= 0 else 0), wave=1)

# ---------------- 12) kapanış ----------------
def m_outro(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFE9F3"), (1, "#E4F1FF")])
    r = random.Random(4)
    for i in range(16):
        x = r.random() * f.W; y = (r.random() * f.H + t * 30) % f.H
        star(c, x, y, 10 + 6 * math.sin(t * 2 + i), ["#FFE066", "#FF9FB5", "#9ED0FF"][i % 3], t + i)
    text(c, "Aferin!", 640, 110, 100 * popk(t, 0.3), "#FF6B8B", "#FFFFFF", 9)
    bx, by, bs = 760, 690, 1.7
    basket_back(c, bx, by, bs)
    banana(c, 660, by - 124, 0.7, -0.2); strawberry(c, 790, by - 118, 0.7); orange(c, 720, by - 126, 0.8, t, leafy=False)
    grapes(c, 640, by - 140, 0.8, PUR, t); watermelon_slice(c, 850, by - 136, 0.7)
    basket_front(c, bx, by, bs)
    for i, (lab, cc, kind) in enumerate(CARDS):
        k = popk(t, cues[1] + 0.2 + i * 0.5, 0.5)
        if k > 0.02:
            x = 300 + i * 175
            c.save(); c.translate(x, 230); c.scale(k, k)
            ell(c, 0, 0, 70, 70, "#FFFFFF", 1, cc, 8); card_fruit(c, kind, 0, 4, 0.62, t)
            c.restore()
    bunny(f, 250, 705, 1.3, t, hop=abs(math.sin(t * 3.4)) * 20, wave=1, mouth=mouth(t, cues))
    fishbowl(f, 1130, 580, 80, t)
    sparkles(f, t, 760, 520, 330, 10, "#FFE066", 16, seed=9)

MEYVE = [
    Scene(["Merhaba çocuklar! Ben Tavşan Pamuk.", "Bugün meyveleri öğreneceğiz!", "Muz, çilek, portakal, üzüm ve karpuz!"], m_intro, [0.3, 0.3, 0.2], name="intro"),
    Scene(["Bu bir muz.", "Muz sarıdır.", "Muz çok tatlıdır!", "Muzun kabuğunu soyarız."], m_muz, [0.4, 0.4, 0.5, 0.2], sfx=[(0, "pop"), (3, "boing")], tail=1.6, name="muz"),
    Scene(["Bu bir çilek.", "Çilek kırmızıdır.", "Üzerinde minik çekirdekler var.", "Çilek hem tatlı hem ekşidir."], m_cilek, [0.4, 0.4, 0.5, 0.2], sfx=[(0, "pop"), (2, "ding")], name="cilek"),
    Scene(["Bu bir portakal.", "Portakal turuncudur.", "Portakalı sıkarsak portakal suyu olur.", "Portakal suyu bardağa doldu!"], m_portakal, [0.4, 0.4, 0.6, 0.2], sfx=[(0, "pop"), (3, "ding")], tail=1.8, name="portakal"),
    Scene(["Bu bir üzüm.", "Üzüm küçük küçük tanelerden oluşur.", "Üzüm mordur.", "Bak, kuş da üzümü çok sever!"], m_uzum, [0.4, 0.5, 0.4, 0.2], sfx=[(0, "pop"), (3, "boing")], tail=1.2, name="uzum"),
    Scene(["Bu bir karpuz.", "Karpuzun dışı yeşil, içi kırmızıdır.", "İçinde siyah çekirdekler var.", "Karpuz yazın yenir. Çok sulu!"], m_karpuz, [0.4, 0.5, 0.5, 0.2], sfx=[(0, "pop"), (1, "boing")], tail=1.4, name="karpuz"),
    Scene(["Şimdi sıra sizde!", "Hangisi sarı?", "Muz sarı!"], q_sari, [0.4, 2.8, 0.2], sfx=[(2, "ding")], name="q_sari"),
    Scene(["Peki, hangisi turuncu?", "Portakal turuncu!"], q_turuncu, [2.8, 0.2], sfx=[(1, "ding")], name="q_turuncu"),
    Scene(["Şimdi çilekleri sayalım!", "Haydi, birlikte!", "Bir,", "iki,", "üç,", "dört!", "Dört tane çilek var!"], m_say, [0.3, 0.3, 0.3, 0.3, 0.3, 0.5, 0.2], sfx=[(2, "pop"), (3, "pop"), (4, "pop"), (5, "ding")], tail=1.0, name="say"),
    Scene(["Haydi, meyveleri sepete koyalım!", "Muz!", "Çilek!", "Portakal!", "Üzüm!", "Karpuz!", "Sepet meyve doldu!"], m_sepet, [0.5, 0.9, 0.9, 0.9, 0.9, 0.9, 0.2], sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "ding")], tail=1.0, name="sepet"),
    Scene(["Şimdi meyve şarkısı zamanı!", "Muz sarı, muz sarı.", "Çilek kırmızı, çilek kırmızı.", "Portakal turuncu, portakal turuncu.", "Üzüm mor, üzüm mor.", "Karpuz yeşil, karpuz yeşil."], m_sarki, [0.6, 0.6, 0.6, 0.6, 0.6, 0.4], sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop")], tail=1.0, name="sarki"),
    Scene(["Aferin size! Bugün beş meyve öğrendik.", "Muz, çilek, portakal, üzüm ve karpuz!", "Hoşça kalın, yine görüşürüz!"], m_outro, [0.4, 0.3, 0.2], name="outro"),
]

def cover_meyve(f):
    c = f.c
    vgrad(f, [(0, "#BDEBFF"), (1, "#F6FCFF")], 0, 560)
    sun(c, 1150, 330, 52, 1.0)
    hill(f, 520, 16, 0.006, 1.0, "#7AD56B"); hill(f, 640, 12, 0.009, 3.0, "#58BE55")
    banana(c, 200, 470, 1.6, -0.2)
    strawberry(c, 410, 470, 1.6)
    orange(c, 610, 480, 1.6, 0)
    grapes(c, 810, 440, 1.25, "#8B3FD9", 0)
    watermelon_slice(c, 690, 650, 1.0)
    bunny(f, 1100, 705, 1.35, 1.0, wave=1, mouth=0.5, look=-10)

COVERS = {"20261224_u3_meyveler": cover_meyve}

EPISODES = [
    ("20261224_u3_meyveler", MEYVE, 1280, 720, 20261224 + 13),
]
