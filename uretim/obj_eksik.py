"""29 Aralik - Short "Eksik parca hangisi?": kelebek kanadi + araba tekerlegi yap-boz resimleri (720x1280).
Oda zemini, yap-boz cerceve, numarali secenek kartlari. Resimler yerel koordinatta (PW x PH) cizilir."""
import math, random
import cairocffi as cairo
from sinema import *
import kit
from kit import col, mixc

VW, VH = 720, 1280
PW, PH = 580, 524                       # resim alani (yerel)
BX, BY, BW, BH = 52, 150, 616, 560      # cerceve (canvas)
PX, PY = 70, 168                        # resim sol-ust (canvas)

# ust, alt, zemin1, zemin2, vurgu
THEMES = {
    "m": ("#BFEFE0", "#FFF6DE", "#F2C98A", "#D9A460", "#2FB48F"),
    "p": ("#FFD3E3", "#FFF1E6", "#EBC59A", "#CF9C6A", "#E0457B"),
    "l": ("#D4C8FF", "#F5EFFF", "#F0D090", "#D6B066", "#7A5BD0"),
}
DARK = "#3A2E4F"


def tw(c, s, size):
    c.save(); c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]; c.restore(); return w


def fit_plate(c, s, x, y, size, k, color, maxw=560):
    w = tw(c, s, size)
    if w > maxw:
        size = size * maxw / w
    plate_text(c, s, x, y, size, color, k)


def rr_path(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


# ------------------------------------------------------------------ oda arka plani
def room_bg(c, t, th):
    top, bot, f1, f2, acc = THEMES[th]
    def draw(cc):
        lin(cc, 0, 0, 0, 1180, [(0, top), (1, bot)]); cc.rectangle(0, 0, VW, VH); cc.fill()
        rng = random.Random(11 + ord(th))
        for i in range(30):
            x, y, r = rng.random() * VW, rng.random() * 1150, 12 + rng.random() * 34
            ell(cc, x, y, r, r, "#FFFFFF", 0.26)
        lin(cc, 0, 1170, 0, VH, [(0, f1), (1, f2)]); cc.rectangle(0, 1170, VW, VH - 1170); cc.fill()
        for i in range(-1, 12):
            col(cc, mixc(f2, "#000000", .12), .35); cc.set_line_width(4)
            cc.move_to(i * 70 + (i % 2) * 20, 1190); cc.line_to(i * 70 - 12 + (i % 2) * 20, VH); cc.stroke()
        rrect(cc, -10, 1160, VW + 20, 22, 11, "#FFFFFF", .85)
    layer(c, "y29bg" + th, draw, w=VW, h=VH)
    for i in range(7):
        x = (i * 131 + t * (9 + i * 2)) % (VW + 120) - 60
        y = 90 + i * 160 + 14 * math.sin(t * .8 + i)
        r = 10 + (i % 3) * 7
        ell(c, x, y, r, r, "#FFFFFF", .38)


def board(c, th, picfn):
    """yap-boz cercevesi + kirpilmis resim (canvas koordinati)"""
    acc = THEMES[th][4]
    rrect(c, BX + 8, BY + 14, BW, BH, 46, "#000000", .14)
    for kx, ky in ((BX + BW / 2, BY + 2), (BX + 2, BY + BH / 2), (BX + BW - 2, BY + BH / 2), (BX + BW / 2, BY + BH - 2)):
        ball(c, kx, ky, 24, 24, acc, line="#FFFFFF", lw=6)
    rrect(c, BX, BY, BW, BH, 46, acc, 1, "#FFFFFF", 8)
    c.save(); rr_path(c, PX, PY, PW, PH, 30); c.clip()
    c.translate(PX, PY); picfn(c); c.restore()


def mini_frame(c, y0, s, th, picfn, hl, k):
    acc = THEMES[th][4]
    if k < 0.03:
        return
    w, h = PW * s, PH * s; x0 = 360 - w / 2; cy = y0 + h / 2 + 14
    c.save(); c.translate(360, cy); c.scale(k, k); c.translate(-360, -cy)
    rrect(c, x0 - 14 + 6, y0 + 10, w + 28, h + 28, 36, "#000000", .14)
    rrect(c, x0 - 14, y0, w + 28, h + 28, 36, acc, 1, "#FFE27A" if hl else "#FFFFFF", 8 if hl else 6)
    c.save(); rr_path(c, x0, y0 + 14, w, h, 24); c.clip()
    c.translate(x0, y0 + 14); c.scale(s, s); picfn(c); c.restore()
    c.restore()


# ------------------------------------------------------------------ kelebek kanadi
WING_C = (100, -8)   # kanat agirlik merkezi (kok noktasina gore)
KINDS = {  # taban, acik, kenar, buyuk benek, benek ici
    "pembe": ("#FF6FB0", "#FFC2DE", "#C23E86", "#FFE27A", "#FF9F1C"),
    "mavi": ("#3F95FF", "#B3DAFF", "#2468C2", "#FFFFFF", "#2468C2"),
}


def wing_path(c):
    c.new_path(); c.move_to(0, -10)
    c.curve_to(30, -190, 210, -200, 205, -95)
    c.curve_to(200, -40, 150, -10, 120, 10)
    c.curve_to(190, 30, 175, 150, 90, 145)
    c.curve_to(40, 140, 10, 90, 0, 50)
    c.close_path()


def wing(c, x, y, s=1.0, kind="pembe", flip=False, fl=1.0):
    """(x,y) = kanat koku (govde kenari); flip = sol kanat"""
    base, light, edge, spot, spot2 = KINDS[kind]
    c.save(); c.translate(x, y)
    if s * max(fl, .15) < 0.03:
        c.restore(); return
    c.scale((-1 if flip else 1) * s * max(fl, .15), s)
    wing_path(c)
    g = cairo.RadialGradient(70, -80, 10, 100, -20, 190)
    g.add_color_stop_rgb(0, *rgb(light)); g.add_color_stop_rgb(1, *rgb(base))
    c.set_source(g); c.fill_preserve()
    c.save(); c.clip()
    for x2, y2 in ((190, -120), (200, -60), (150, 70)):
        curve(c, [(0, 20), (60, -20), (x2 * .6, y2 * .6), (x2, y2)], edge, 4, .35)
    ell(c, 118, -86, 38, 38, spot); ell(c, 118, -86, 19, 19, spot2)
    for dx, dy, r in ((96, 80, 14), (138, 96, 10), (58, 112, 9)):
        ell(c, dx, dy, r, r, "#FFFFFF", .95)
    c.restore()
    wing_path(c); col(c, edge); c.set_line_width(6); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.restore()


def hole_mark(c, t, qy=0):
    """yol gosteren bos yuva: yari saydam dolgu + yuruyen kesik cizgi + '?'"""
    col(c, "#FFFFFF", .55); c.fill_preserve()
    col(c, "#7A5BD0"); c.set_line_width(6); c.set_dash([16, 12], -t * 24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.set_dash([])


def hole_wing(c, x, y, t):
    c.save(); c.translate(x, y); wing_path(c); hole_mark(c, t)
    k = 1 + .08 * math.sin(t * 5)
    c.translate(WING_C[0], WING_C[1] + 42); c.scale(k, k)
    text(c, "?", 0, 0, 120, "#7A5BD0", "#FFFFFF", 6)
    c.restore()


def pic_kelebek(c, t, filled, ta):
    lin(c, 0, 0, 0, PH, [(0, "#A9E0FF"), (1, "#F1FBFF")]); c.rectangle(0, 0, PW, PH); c.fill()
    kit.sun(c, 70, 72, 32, t)
    for i, (cx, cy, s) in enumerate(((430, 70, .8), (200, 170, .55))):
        kit.cloud(c, (cx + t * 9 * (1 + i * .3)) % (PW + 240) - 120, cy, s, .9)
    c.new_path(); c.move_to(0, PH)
    for x in range(0, PW + 20, 20):
        c.line_to(x, 440 + 20 * math.sin(x * .012 + 1))
    c.line_to(PW, PH); c.close_path(); lin(c, 0, 400, 0, PH, [(0, "#8EDB74"), (1, "#4FB45A")]); c.fill()
    flowers(c, t, ((60, 500, "#FF6B8B"), (165, 512, "#FFFFFF"), (425, 506, "#FFD93B"), (528, 498, "#C084FC")), 1.1)
    cx, cy = 290.0, 250.0
    fl = 1.0
    if filled and ta > 0.35:
        fl = 0.86 + 0.14 * math.sin((ta - .35) * 9); cy += 8 * math.sin((ta - .35) * 2.6)
    wing(c, cx, cy, 1.0, "pembe", True, fl)
    if filled:
        wing(c, cx, cy, 1.0, "pembe", False, fl)
    else:
        hole_wing(c, cx, cy, t)
    # govde, bas, duyargalar
    ball(c, cx, cy + 4, 15, 84, "#5B3FA8")
    for i in range(4):
        ell(c, cx, cy - 40 + i * 28, 13, 3.5, "#7C5BD8", .8)
    ball(c, cx, cy - 98, 23, 23, "#5B3FA8")
    for sx in (-1, 1):
        ell(c, cx + sx * 9, cy - 102, 6.5, 8, "#FFFFFF"); ell(c, cx + sx * 9 + 1, cy - 101, 3.4, 4.6, DARK)
        curve(c, [(cx + sx * 6, cy - 120), (cx + sx * 12, cy - 140), (cx + sx * 24, cy - 150), (cx + sx * 34, cy - 148)], "#5B3FA8", 4)
        ell(c, cx + sx * 36, cy - 148, 7, 7, "#FF6FB0")
    curve(c, [(cx - 8, cy - 90), (cx - 4, cy - 83), (cx + 4, cy - 83), (cx + 8, cy - 90)], "#FFB0D0", 3.5)
    if filled and ta > .3:
        for j in range(5):
            a = ta * 2 + j * 1.256
            twinkle(c, t, cx + 100 + math.cos(a) * 130, cy - 10 + math.sin(a) * 110, 17, ph=j)


# ------------------------------------------------------------------ araba + tekerlek
def wheel(c, x, y, r, rot=0.0):
    if r < 3:
        return
    shadow(c, x, y + r - 2, r * 1.1, .25)
    ell(c, x, y, r, r, "#3D3A55")
    ell(c, x, y, r * .66, r * .66, "#D6DBEA")
    ell(c, x, y, r * .27, r * .27, "#8F98B8")
    for i in range(5):
        a = rot + i * 2 * math.pi / 5
        ell(c, x + math.cos(a) * r * .46, y + math.sin(a) * r * .46, r * .07, r * .07, "#6B7396")
    c.save(); c.new_path(); c.arc(x, y, r * .86, 3.6, 4.5); col(c, "#FFFFFF", .5); c.set_line_width(max(2, r * .07)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()


CAR_RW = (170.0, 392.0)    # arka tekerlek (eksik)
CAR_FW = (410.0, 392.0)
CAR_R = 52.0


def pic_araba(c, t, filled, ta):
    lin(c, 0, 0, 0, PH, [(0, "#8ED3FF"), (1, "#E9F8FF")]); c.rectangle(0, 0, PW, PH); c.fill()
    for i, (cx, cy, s) in enumerate(((120, 80, .8), (420, 140, .6))):
        kit.cloud(c, (cx + t * 10 * (1 + i * .3)) % (PW + 240) - 120, cy, s, .9)
    for base, amp, fr, ph, c1, c2 in ((330, 26, .011, .6, "#BFEBB0", "#A4DE96"), (385, 20, .016, 2.2, "#9BDC7C", "#6FC95E")):
        c.new_path(); c.move_to(0, PH)
        for x in range(0, PW + 20, 20):
            c.line_to(x, base + amp * math.sin(x * fr + ph))
        c.line_to(PW, PH); c.close_path(); lin(c, 0, base - 30, 0, 460, [(0, c1), (1, c2)]); c.fill()
    # yol
    rrect(c, -20, 412, PW + 40, 150, 0, "#7A7F98")
    rrect(c, -20, 404, PW + 40, 14, 0, "#FFFFFF", .85)
    sp = 0.0
    if filled and ta > 0:
        sp = 300 * ta
    for i in range(-1, 8):
        rrect(c, (i * 120 - sp) % (PW + 160) - 80, 492, 70, 14, 7, "#FFE27A")
    # araba
    dy = 2 * math.sin(t * 3)
    rot = 0.0
    if filled and ta > 0:
        dy = -abs(math.sin(ta * 6.5)) * 14 * max(0.0, 1 - ta / 2.2) - 3 * abs(math.sin(ta * 9)) * min(1, ta)
        rot = ta * 9
    c.save(); c.translate(0, dy)
    # kulaklar (Pamuk camdan bakar; kulaklar cati ustunde)
    for ex in (300, 344):
        ball(c, ex, 160 + 3 * math.sin(t * 3 + ex), 15, 52, "#FFFFFF", dark="#DCD5EF")
        ell(c, ex, 164, 7, 36, "#FFB3CB")
    rrect(c, 160, 190, 230, 120, 46, "#FF5A5F", 1, "#C93C45", 5)
    rrect(c, 90, 266, 400, 118, 46, "#FF5A5F", 1, "#C93C45", 5)
    rrect(c, 120, 276, 340, 18, 9, "#FFFFFF", .28)
    rrect(c, 182, 208, 84, 70, 22, "#CFEBFF"); rrect(c, 282, 208, 90, 70, 22, "#CFEBFF")
    curve(c, [(194, 262), (200, 230), (212, 222), (226, 218)], "#FFFFFF", 5, .8)
    # Pamuk'un yuzu camda
    ball(c, 328, 262, 31, 27, "#FFFFFF", dark="#E6E0F5")
    for sx in (-1, 1):
        ell(c, 328 + sx * 12, 258, 4.5, 6, DARK); ell(c, 328 + sx * 12 + 1.4, 256, 1.6, 2, "#FFFFFF")
        ell(c, 328 + sx * 20, 270, 6, 4, "#FF9DBA", .6)
    ell(c, 328, 265, 4.5, 3.4, "#FF6F9C")
    curve(c, [(328, 268), (326, 275), (320, 276), (317, 272)], DARK, 2.4); curve(c, [(328, 268), (330, 275), (336, 276), (339, 272)], DARK, 2.4)
    rrect(c, 104, 334, 376, 14, 7, "#FFD84D")
    ell(c, 486, 318, 12, 18, "#FFE27A"); ell(c, 486, 318, 6, 10, "#FFFFFF", .8)
    rrect(c, 90, 304, 12, 28, 5, "#FF9F1C")
    curve(c, [(430, 352), (445, 366), (470, 366), (484, 352)], "#8E2A33", 4)
    rrect(c, 84, 362, 412, 20, 10, "#E0434A")
    # tekerlek yuvalari
    c.save(); rr_path(c, 90, 266, 400, 118, 46); c.clip()
    ell(c, CAR_RW[0], CAR_RW[1], 62, 62, "#9E2A33"); ell(c, CAR_FW[0], CAR_FW[1], 62, 62, "#9E2A33")
    c.restore()
    wheel(c, CAR_FW[0], CAR_FW[1], CAR_R, rot)
    if filled:
        wheel(c, CAR_RW[0], CAR_RW[1], CAR_R, rot)
    else:
        c.save(); c.new_path(); c.arc(CAR_RW[0], CAR_RW[1], CAR_R, 0, 2 * math.pi); hole_mark(c, t)
        k = 1 + .08 * math.sin(t * 5); c.translate(CAR_RW[0], CAR_RW[1] + 24); c.scale(k, k)
        text(c, "?", 0, 0, 74, "#7A5BD0", "#FFFFFF", 5)
        c.restore()
    c.restore()
    if filled and ta > .3:
        for j in range(5):
            a = ta * 2 + j * 1.256
            twinkle(c, t, CAR_RW[0] + math.cos(a) * 90, CAR_RW[1] - 60 + math.sin(a) * 70, 16, ph=j)


# ------------------------------------------------------------------ secenek parcalari (kart merkezi = 0,0)
def pc_wing(kind):
    def f(c, t):
        s = 0.48
        wing(c, -WING_C[0] * s, -WING_C[1] * s, s, kind)
    return f


def pc_tri(c, t):
    c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    poly(c, [(0, -58), (62, 46), (-62, 46)], "#FFB02E", 1, "#C77C00", 6)
    ell(c, 0, 12, 10, 10, "#FFFFFF", .9)
    c.restore()


def pc_star(c, t):
    c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    star(c, 0, 2, 62, "#FFD93B", 0, "#E0A800", 6)
    ell(c, -14, -8, 6, 6, "#FFFFFF", .8)
    c.restore()


def pc_box(c, t):
    rrect(c, -48, -48, 96, 96, 20, "#8E6BFF", 1, "#5B3FC9", 6)
    rrect(c, -36, -38, 50, 12, 6, "#FFFFFF", .5)
    rrect(c, -48, -6, 96, 12, 0, "#6A4AE0", .6)


def pc_wheel(c, t):
    wheel(c, 0, 0, 62, 0.4)


def check(c, color="#2EC27E"):
    col(c, color); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(-34, 2); c.line_to(-10, 28); c.line_to(36, -28); c.stroke()


def option_card(c, t, cx, cy, k, state, acc, piece, num, zoom=1.0, lift=0.0):
    """state: idle | good | dim | gone"""
    if k < 0.03:
        return
    c.save(); c.translate(cx, cy - lift); z = k * zoom; c.scale(z, z)
    ring = {"idle": "#FFB800", "good": "#2EC27E", "dim": "#CFC8E0", "gone": "#2EC27E"}[state]
    rrect(c, -78, -74, 168, 168, 40, "#000000", .14)
    rrect(c, -84, -84, 168, 168, 40, "#E8E5F0" if state == "dim" else "#FFF8E8", 1, ring, 7)
    if state == "gone":
        check(c)
    else:
        piece(c, t)
        if state == "dim":
            rrect(c, -84, -84, 168, 168, 40, "#E8E5F0", .55)
    ell(c, 0, 84, 28, 28, acc if state != "dim" else "#B9B2D0", 1, "#FFFFFF", 5)
    text(c, str(num), 0, 98, 40, "#FFFFFF")
    c.restore()


# ------------------------------------------------------------------ yap-boz parcasi (acilis)
def puzzle_piece(c, x, y, s, color, t, ph=0.0, rot=0.0):
    if s < 0.03:
        return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    edge = "#FFFFFF"
    for dx, dy in ((0, -62), (62, 0), (0, 62), (-62, 0)):
        ball(c, dx, dy, 24, 24, color, line=edge, lw=6)
    rrect(c, -62, -62, 124, 124, 26, color, 1, edge, 6)
    rrect(c, -44, -48, 54, 12, 6, "#FFFFFF", .45)
    blink = ((t + ph) % 3.1) < .12
    for sx in (-1, 1):
        if blink:
            curve(c, [(sx * 20 - 8, -4), (sx * 20 - 4, 4), (sx * 20 + 4, 4), (sx * 20 + 8, -4)], DARK, 3.5)
        else:
            ell(c, sx * 20, -4, 8, 9.5, DARK); ell(c, sx * 20 + 2.5, -7.5, 3, 3.2, "#FFFFFF")
        ell(c, sx * 36, 14, 8, 5, "#FFFFFF", .45)
    curve(c, [(-14, 12), (-8, 24), (8, 24), (14, 12)], DARK, 4)
    c.restore()
