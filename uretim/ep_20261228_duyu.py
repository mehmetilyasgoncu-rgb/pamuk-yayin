"""28 Aralik - Bes Duyumuz (gorme, duyma, koklama, tatma, dokunma; bulmaca; sarki)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from senaryo3 import DUYU as L

SKIN, SKINL = "#FFC9A3", "#E89A72"
CL = ["#2E9BFF", "#FF8A3D", "#22B573", "#FF4D7D", "#9B5DE5"]
ADI = ["Görme", "Duyma", "Koklama", "Tatma", "Dokunma"]

def i_eye(c, x, y, r, t=0, blink=False):
    c.save(); c.translate(x, y)
    if blink:
        curve(c, [(-r, 0), (-r * .5, r * .6), (r * .5, r * .6), (r, 0)], INK, r * .13)
        for a in (-0.6, -0.2, 0.2, 0.6):
            curve(c, [(a * r, r * .42), (a * r * 1.1, r * .52), (a * r * 1.15, r * .6), (a * r * 1.2, r * .68)], INK, r * .09)
    else:
        def shape():
            c.new_path(); c.move_to(-r, 0); c.curve_to(-r * .5, -r * .75, r * .5, -r * .75, r, 0); c.curve_to(r * .5, r * .75, -r * .5, r * .75, -r, 0); c.close_path()
        shape(); col(c, "#FFFFFF"); c.fill()
        c.save(); shape(); c.clip()
        lx = 0.1 * r * math.sin(t * 1.4)
        ball(c, lx, 0, r * .46, r * .46, "#2E9BFF", "#8FD3FF", "#1B5FB0")
        ell(c, lx, 0, r * .22, r * .22, INK); ell(c, lx + r * .14, -r * .14, r * .11, r * .11, "#FFFFFF")
        c.restore()
        shape(); col(c, INK); c.set_line_width(r * .1); c.stroke()
        for a in (-0.55, 0.0, 0.55):
            yy = -r * (.55 - .15 * a * a)
            curve(c, [(a * r, yy), (a * r * 1.1, yy - r * .12), (a * r * 1.18, yy - r * .2), (a * r * 1.25, yy - r * .28)], INK, r * .09)
    c.restore()

def i_ear(c, x, y, r, t=0):
    c.save(); c.translate(x, y)
    c.new_path(); c.move_to(-r * .5, -r * .2)
    c.curve_to(-r * .6, -r * 1.05, r * .7, -r * 1.1, r * .62, -r * .25)
    c.curve_to(r * .58, r * .2, r * .2, r * .25, r * .16, r * .55)
    c.curve_to(r * .1, r * 1.05, -r * .5, r * .95, -r * .42, r * .5)
    c.curve_to(-r * .38, r * .25, -r * .46, r * .1, -r * .5, -r * .2); c.close_path()
    col(c, SKIN); c.fill_preserve(); col(c, SKINL); c.set_line_width(r * .08); c.stroke()
    curve(c, [(-r * .22, -r * .2), (-r * .3, -r * .75), (r * .45, -r * .75), (r * .35, -r * .2)], SKINL, r * .11)
    curve(c, [(r * .35, -r * .2), (r * .25, r * .1), (-r * .1, r * .05), (-r * .12, r * .35)], SKINL, r * .11)
    c.restore()

def i_nose(c, x, y, r, t=0):
    c.save(); c.translate(x, y)
    c.new_path(); c.move_to(-r * .18, -r * .85)
    c.curve_to(-r * .15, -r * .2, -r * .75, r * .05, -r * .68, r * .45)
    c.curve_to(-r * .6, r * .8, -r * .2, r * .6, 0, r * .72)
    c.curve_to(r * .2, r * .6, r * .6, r * .8, r * .68, r * .45)
    c.curve_to(r * .75, r * .05, r * .15, -r * .2, r * .18, -r * .85)
    col(c, SKIN); c.fill_preserve(); col(c, SKINL); c.set_line_width(r * .08); c.stroke()
    for sx in (-1, 1): ell(c, sx * r * .32, r * .48, r * .15, r * .09, "#B5694A")
    ell(c, -r * .05, r * .12, r * .14, r * .18, "#FFFFFF", .45)
    c.restore()

def i_mouth(c, x, y, r, t=0):
    c.save(); c.translate(x, y)
    c.new_path(); c.move_to(-r * .9, -r * .25); c.curve_to(-r * .4, -r * .5, r * .4, -r * .5, r * .9, -r * .25)
    c.curve_to(r * .6, r * .65, -r * .6, r * .65, -r * .9, -r * .25); c.close_path()
    col(c, "#8E2F52"); c.fill_preserve(); col(c, "#E4517F"); c.set_line_width(r * .14); c.stroke()
    rrect(c, -r * .45, -r * .36, r * .9, r * .18, r * .06, "#FFFFFF")
    wob = r * .05 * math.sin(t * 6)
    rrect(c, -r * .34, r * .0 + wob, r * .68, r * .78, r * .32, "#FF7C9E", 1, "#E4517F", r * .06)
    curve(c, [(0, r * .15 + wob), (0, r * .3 + wob), (0, r * .4 + wob), (0, r * .55 + wob)], "#E4517F", r * .06)
    c.restore()

def i_hand(c, x, y, r, t=0):
    c.save(); c.translate(x, y); c.rotate(0.06 * math.sin(t * 2))
    def parts(grow, colr):
        rrect(c, -r * .46 - grow, -r * .12 - grow, r * .92 + 2 * grow, r * .92 + 2 * grow, r * .34, colr)
        for i, h in enumerate((0.55, 0.75, 0.78, 0.62)):
            rrect(c, -r * .46 + i * r * .235 - grow, -r * .12 - h * r - grow, r * .215 + 2 * grow, h * r + r * .35, r * .105 + grow, colr)
        c.save(); c.translate(-r * .38, r * .35); c.rotate(-0.95); rrect(c, -r * .125 - grow, -r * .66 - grow, r * .25 + 2 * grow, r * .72 + 2 * grow, r * .125, colr); c.restore()
    parts(r * .06, SKINL); parts(0, SKIN)
    c.restore()

ICONS = [i_eye, i_ear, i_nose, i_mouth, i_hand]

def badge(c, t, x, y, i, k, r=82, label=True):
    if k <= 0.03: return
    card(c, x, y, r, k, "#FFF8E8", CL[i])
    ICONS[i](c, x, y, r * .62 * k, t)
    if label: plate_text(c, ADI[i], x, y + r + 58, 34, CL[i], min(1.0, k))

def num_title(x, i):
    c = x.c
    plate_text(c, ADI[i], W / 2, 96, 70, CL[i], pop(x.t, x.at(0) + 0.1))

def rowbg(key, top, bot, seed):
    def fn(cc):
        lin(cc, 0, 0, 0, H, [(0, top), (1, bot)]); cc.rectangle(0, 0, W, H); cc.fill()
        rng = random.Random(seed)
        for i in range(30):
            r_ = 8 + rng.random() * 22
            ell(cc, rng.random() * W, rng.random() * 600, r_, r_, "#FFFFFF", .4)
    return fn

s0 = title_scene("Beş Duyumuz", "Pamuk ve Maviş", L[0], "bahar", "#9B5DE5",
                 extra=lambda x: [badge(x.c, x.t, 450 + i * 0, 0, i, 0) for i in ()])

# ---- goz
def rainbow(c, cx, cy, R, k):
    if k <= 0.02: return
    for j, colr in enumerate(("#FF4D6D", "#FF9F1C", "#FFD60A", "#2EC27E", "#2E9BFF", "#9B5DE5")):
        col(c, colr); c.set_line_width(22); c.new_path(); c.arc(cx, cy, R - j * 21, math.pi, math.pi + math.pi * clamp(k)); c.stroke()

def f1(x):
    c, t = x.c, x.t
    outdoor(c, t, "bahar", sun_xy=(1130, 110), ground=480)
    rainbow(c, 640, 500, 420, seg(t, x.at(2), x.at(2) + 1.6))
    flowers(c, t, ((880, 650, "#FF6B8B"), (970, 690, "#C084FC"), (1060, 650, "#FF9F43"), (1150, 695, "#FFFFFF"), (1230, 660, "#FF6B8B")), 1.2)
    butterfly(c, t, 930, 330, "#FF8FC0", 0.4, 120, 40)
    blinking = t > x.at(3) + 0.3 and int((t - x.at(3)) * 2.6) % 2 == 1
    badge(c, t, 180, 300, 0, pop(t, x.at(0) + 0.2), 112, False) if False else None
    k = pop(t, x.at(0) + 0.2)
    if k > 0.03:
        card(c, 205, 270, 130, k, "#FFF8E8", CL[0]); i_eye(c, 205, 270, 96 * k, t, blinking)
    pamuk(c, 560, 700, 1.15, t, "calm" if blinking else "happy", "cheek" if t > x.at(3) else "down", x.m)
    num_title(x, 0)
s1 = scene(L[1], f1, gaps=[0.6, 0.6, 0.7, 0.5], tail=2.4, sfx=[(0, "pop"), (2, "chime"), (3, "pop")], wipe="#2E9BFF")

# ---- kulak
def note(c, x, y, s, colr, a=1.0):
    ell(c, x, y, 15 * s, 11 * s, colr, a)
    rrect(c, x + 9 * s, y - 52 * s, 6 * s, 52 * s, 3, colr, a)
    curve(c, [(x + 14 * s, y - 52 * s), (x + 34 * s, y - 42 * s), (x + 34 * s, y - 28 * s), (x + 30 * s, y - 18 * s)], colr, 6 * s, a)

def bell(c, x, y, s, swing):
    c.save(); c.translate(x, y); c.rotate(swing); c.scale(s, s)
    ball(c, 0, 118, 18, 18, "#B9791C")
    c.new_path(); c.move_to(-70, 100); c.curve_to(-46, 80, -54, 0, 0, 0); c.curve_to(54, 0, 46, 80, 70, 100); c.close_path()
    col(c, "#FFC928"); c.fill_preserve(); col(c, "#C98A12"); c.set_line_width(6); c.stroke()
    rrect(c, -78, 94, 156, 20, 10, "#FFD95C", 1, "#C98A12", 4)
    ell(c, 0, -6, 14, 14, "#C98A12"); ell(c, -22, 40, 10, 24, "#FFFFFF", .5)
    c.restore()

def ear_scene_bg(cc):
    rowbg("e", "#FFE9C9", "#FFD3E2", 5)(cc)
    rrect(cc, 0, 620, W, 100, 0, "#8FD46F")
    rrect(cc, 830, 395, 460, 26, 13, "#9A6A42")
    for dx, dy, r in ((1230, 330, 70), (1190, 380, 50), (1270, 390, 60)):
        ball(cc, dx, dy, r, r, "#5FC55A")

def f2(x):
    c, t = x.c, x.t
    layer(c, "du_ear", ear_scene_bg)
    k = pop(t, x.at(0) + 0.2)
    if k > 0.03:
        card(c, 190, 280, 120, k, "#FFF8E8", CL[1]); i_ear(c, 190, 280, 86 * k, t)
    chirp = x.at(2) <= t < x.end(2) + 0.6
    ring = x.at(3) <= t < x.end(3) + 0.9
    kit.bird(x.f, 920, 362 - (8 * abs(math.sin(t * 9)) if chirp else 0), 1.25, "#2E9BFF", t, flap=chirp, flip=True)
    if t >= x.at(3) - 0.5:
        sw = 0.35 * math.sin(t * 11) if ring else 0.03 * math.sin(t * 2)
        bell(c, 1090, 420, 1.0 * min(1, pop(t, x.at(3) - 0.5)) + 0.001, sw)
    for src, active, colr in (((860, 300), chirp, "#2E9BFF"), ((1030, 500), ring, "#FF8A3D")):
        if active:
            for j in range(4):
                u = (t * 0.7 + j / 4) % 1
                note(c, src[0] - 260 * u, src[1] - 60 * u + 26 * math.sin(u * 9 + j), 1.0, colr, 1 - u * 0.8)
    if chirp: plate_text(c, "Cik cik!", 930, 190, 56, "#2E9BFF", pop(t, x.at(2) + 0.6))
    if ring: plate_text(c, "Din don!", 1090, 640, 56, "#E8900C", pop(t, x.at(3) + 0.6))
    pamuk(c, 520, 700, 1.15, t, "laugh" if ring else "happy", "cheek" if chirp or ring else "down", x.m, look=(4, -2))
    num_title(x, 1)
s2 = scene(L[2], f2, gaps=[0.6, 0.6, 0.8, 1.0], tail=2.6, sfx=[(0, "pop"), (2, "ding"), (3, "chime")], wipe="#FF8A3D")

# ---- burun
def bigflower(c, x, y, s, t):
    sw = math.sin(t * 1.6) * 6
    curve(c, [(x, y + 260 * s), (x - 16, y + 180 * s), (x + sw, y + 90 * s), (x + sw, y)], "#2F9A41", 20 * s)
    for sx in (-1, 1):
        c.save(); c.translate(x + sx * 50 * s, y + 170 * s); c.rotate(sx * -0.5); ell(c, 0, 0, 56 * s, 24 * s, "#46B356"); c.restore()
    for k in range(8):
        a = k * math.pi / 4 + t * 0.15
        ball(c, x + sw + math.cos(a) * 68 * s, y + math.sin(a) * 68 * s, 44 * s, 44 * s, "#FF7FB0")
    ball(c, x + sw, y, 50 * s, 50 * s, "#FFD43B", "#FFF3A0", "#F2A91C")
    for sx in (-1, 1):
        curve(c, [(x + sw + sx * 26 * s, y - 8), (x + sw + sx * 20 * s, y - 18), (x + sw + sx * 12 * s, y - 18), (x + sw + sx * 6 * s, y - 8)], "#8A5A10", 4)
    curve(c, [(x + sw - 18 * s, y + 14), (x + sw - 8 * s, y + 28), (x + sw + 8 * s, y + 28), (x + sw + 18 * s, y + 14)], "#8A5A10", 4)

def f3(x):
    c, t = x.c, x.t
    outdoor(c, t, "gun", sun_xy=(1150, 100), ground=500)
    k = pop(t, x.at(0) + 0.2)
    if k > 0.03:
        card(c, 190, 260, 120, k, "#FFF8E8", CL[2]); i_nose(c, 190, 260, 86 * k, t)
    bigflower(c, 930, 400, 1.15, t)
    sniff = t >= x.at(3)
    if t >= x.at(2) - 0.3:
        for j in range(3):
            pts = []
            u0 = t * 0.45 + j / 3
            for i in range(4):
                u = (u0 % 1) * 0.55 + i * 0.15
                pts.append((lerp(870, 590, u), lerp(360, 500, u) - 90 * math.sin(u * math.pi) + 24 * math.sin(u * 14 + j * 2) + (j - 1) * 30))
            curve(c, pts, "#FF9CC8", 9, 0.85 * math.sin((u0 % 1) * math.pi))
    breath = 0.035 * max(0, math.sin((t - x.at(3)) * 2.4)) if sniff else 0
    pamuk(c, 560, 700, 1.15, t, "calm" if sniff else "happy", "belly" if sniff else "down", x.m, 0, -breath, tilt=0.05 if t > x.at(2) else 0)
    num_title(x, 2)
s3 = scene(L[3], f3, gaps=[0.6, 0.8, 0.8, 0.8], tail=2.8, sfx=[(0, "pop"), (2, "chime")], wipe="#22B573")

# ---- dil
def lemon(c, x, y, s, t):
    ell(c, x, y, 74 * s, 56 * s, "#FFE234", 1, "#D9B310", 5)
    ell(c, x - 74 * s, y, 14 * s, 10 * s, "#FFE234"); ell(c, x + 74 * s, y, 14 * s, 10 * s, "#FFE234")
    ell(c, x - 24 * s, y - 24 * s, 20 * s, 11 * s, "#FFFFFF", .55)
    kit.leaf(c, x + 34 * s, y - 62 * s, 0.45 * s, "#2EAD4B", -0.4)

def kitchen_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFF3C4"), (1, "#FFE59A")]); cc.rectangle(0, 0, W, H); cc.fill()
    for px in range(0, W, 80):
        for py in range(0, 480, 80):
            if (px // 80 + py // 80) % 2 == 0: rrect(cc, px, py, 80, 80, 0, "#FFEDA8", 0.8)
    rrect(cc, 0, 600, W, 120, 0, "#E8C9A0")
    rrect(cc, 330, 470, 620, 34, 14, "#C98F54", 1, "#8A5A2B", 4)
    for lx in (370, 880):
        rrect(cc, lx, 500, 34, 150, 8, "#B97E45")

def f4(x):
    c, t = x.c, x.t
    layer(c, "du_kit", kitchen_bg)
    k = pop(t, x.at(0) + 0.2)
    if k > 0.03:
        card(c, 190, 250, 120, k, "#FFF8E8", CL[3]); i_mouth(c, 190, 250, 92 * k, t)
    Ln = x.cues.lens[2]
    ks = pop(t, x.at(2) - 0.1); kl = pop(t, x.at(2) + Ln * 0.45)
    sour = t >= x.at(3) + x.cues.lens[3] * 0.45
    if ks > 0.03: kit.strawberry(c, 520, 420, 1.35 * ks, t)
    if kl > 0.03: lemon(c, 760, 425, 1.0 * kl, t)
    if t > x.at(2): plate_text(c, "Tatlı", 520, 290, 48, "#E8283C", ks)
    if t > x.at(2) + Ln * 0.45: plate_text(c, "Ekşi", 760, 290, 48, "#C79A00", kl)
    pamuk(c, 170, 705, 0.85, t, "laugh" if t > x.at(2) else "happy", "down", x.m, look=(4, 0))
    shake = 7 * math.sin(t * 38) if sour and t < x.end(3) + 1.6 else 0
    tospik(c, 1110 + shake, 690, 1.45, t, 0.9 if sour and shake else 0, mood="sleep" if sour else "happy", flip=True)
    if sour:
        plate_text(c, "Iyy, ekşi!", 1090, 340, 58, "#7A9A10", pop(t, x.at(3) + x.cues.lens[3] * 0.45))
    num_title(x, 3)
s4 = scene(L[4], f4, gaps=[0.6, 0.7, 0.8, 0.8], tail=2.4, sfx=[(0, "pop"), (2, "ding"), (3, "boing")], wipe="#FF4D7D")

# ---- el
def stone(c, x, y, s):
    c.new_path(); c.move_to(x - 80 * s, y + 40 * s); c.curve_to(x - 90 * s, y - 20 * s, x - 40 * s, y - 62 * s, x + 6 * s, y - 56 * s)
    c.curve_to(x + 60 * s, y - 60 * s, x + 92 * s, y - 6 * s, x + 76 * s, y + 40 * s); c.close_path()
    col(c, "#A9AFC0"); c.fill_preserve(); col(c, "#747A8E"); c.set_line_width(5); c.stroke()
    ell(c, x - 30 * s, y - 22 * s, 20 * s, 10 * s, "#FFFFFF", .4)

def fluff(c, x, y, s, t):
    b = 1 + 0.04 * math.sin(t * 4)
    for dx, dy, r in ((-52, 8, 36), (-22, -24, 44), (30, -20, 42), (56, 14, 32), (0, 10, 48)):
        ball(c, x + dx * s, y + dy * s, r * s * b, r * s * b, "#FFFFFF", "#FFFFFF", "#D9D2EE")

def f5(x):
    c, t = x.c, x.t
    layer(c, "du_hand", rowbg("h", "#EAE0FF", "#D5F0FF", 9))
    num_title(x, 4)
    k = pop(t, x.at(0) + 0.2)
    if k > 0.03:
        card(c, 640, 285, 120, k, "#FFF8E8", CL[4]); i_hand(c, 640, 292, 78 * k, t)
    a, b = x.at(2), x.at(3)
    La, Lb = x.cues.lens[2], x.cues.lens[3]
    if t >= a - 0.2 and t < b - 0.3:
        k1, k2 = pop(t, a), pop(t, a + La * 0.55)
        if k1 > 0.03: fluff(c, 270, 430, 1.3 * k1, t); plate_text(c, "Yumuşak", 270, 580, 52, "#9B5DE5", k1)
        if k2 > 0.03: stone(c, 1010, 430, 1.2 * k2); plate_text(c, "Sert", 1010, 580, 52, "#5F6680", k2)
    if t >= b - 0.3:
        k1, k2 = pop(t, b), pop(t, b + Lb * 0.5)
        if k1 > 0.03:
            kit.snowman(c, 270, 500, 0.8 * k1, t); plate_text(c, "Soğuk", 270, 580, 52, "#2E9BFF", k1)
            for i in range(10):
                kit.snowflake(c, 130 + i * 31, 200 + ((t * 70 + i * 53) % 190), 9, t + i, "#FFFFFF")
        if k2 > 0.03:
            kit.sun(c, 1010, 420, 80 * k2, t); plate_text(c, "Sıcak", 1010, 580, 52, "#E8700C", k2)
    pamuk(c, 640, 712, 0.82, t, "laugh" if t > b else "happy", "up" if t > b else "hold", x.m)
s5 = scene(L[5], f5, gaps=[0.6, 0.7, 0.8, 0.8], tail=2.4, sfx=[(0, "pop"), (2, "ding"), (3, "chime")], wipe="#9B5DE5")

# ---- bulmaca
def qz_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFF6C9"), (1, "#FFE0F0")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(33)
    for i in range(30):
        poly(cc, kit.star_pts(rng.random() * W, rng.random() * H, 10 + rng.random() * 14, rng.random() * 3, 5, 0.5), ("#FFFFFF", "#FFD93B", "#FFB3D1")[i % 3], 0.6)

def f6(x):
    c, t = x.c, x.t
    layer(c, "du_qz", qz_bg)
    if t < x.at(1) - 0.3:
        plate_text(c, "Bulmaca Zamanı!", W / 2, 340, 100, "#7A55C8", pop(t, 0.4))
        pamuk(c, 640, 712, 0.8, t, "laugh", "up", x.m); return
    second = t >= x.at(3) - 0.2
    qi, ai = (3, 4) if second else (1, 2)
    keys = [2, 4, 0] if second else [0, 1, 2]
    good = 0 if second else 1
    def icon(i, cx, cy, r, hl):
        ICONS[keys[i]](c, cx, cy + 6, r * .6, t)
    quiz_cards(x, qi, ai, 3, [280, 610, 940], 385, 135, icon, good, None, "Çiçeği neyle koklarız?" if second else "Müziği neyle duyarız?", "#7A55C8", 0)
    if not second:
        for k in range(3):
            u = (t * 0.6 + k / 3) % 1
            note(c, 90 + k * 40, 330 - 140 * u, 0.9, "#FF8A3D", 1 - u)
    else:
        kit.flower(c, 80, 330, 2.2, "#FF7FB0", t)
    pamuk(c, 1180, 708, 0.6, t, "laugh" if t > x.at(ai) else "think", "up" if t > x.at(ai) else "down", x.m)
s6 = scene(L[6], f6, gaps=[0.6, 2.8, 0.9, 2.8, 0.6], tail=1.8, sfx=[(1, "pop"), (2, "chime"), (3, "pop"), (4, "chime")], wipe="#FFB3D1")

# ---- sarki
def st_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#2B1B5C"), (1, "#8A45B0")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(2)
    for i in range(70):
        ell(cc, rng.random() * W, rng.random() * 500, 2.5, 2.5, "#FFFFFF", 0.7)
    lin(cc, 0, 600, 0, H, [(0, "#B5763A"), (1, "#7E4E24")]); cc.rectangle(0, 600, W, 120); cc.fill()

def f7(x):
    c, t = x.c, x.t
    layer(c, "du_st", st_bg)
    for i in range(6):
        a = t * 0.7 + i * 1.05
        poly(c, [(640, -20), (640 + math.cos(a) * 800 - 40, 640), (640 + math.cos(a) * 800 + 40, 640)], ("#FFE066", "#7FD6FF", "#FF9CC0", "#B9F2A0")[i % 4], 0.10)
    cur = []
    for li, ids, frac in ((0, [0], 0.0), (0, [1], 0.5), (1, [2], 0.0), (1, [3], 0.5), (2, [4], 0.0)):
        if t >= x.at(li) + x.cues.lens[li] * frac: cur = ids
    if t > x.end(2) + 0.2: cur = [0, 1, 2, 3, 4]
    for i in range(5):
        on = i in cur
        px = 160 + i * 240; py = 210 - (30 * abs(math.sin(t * 6)) if on else 0)
        k = pop(t, 0.2 + 0.1 * i)
        if k > 0.03: badge(c, t, px, py, i, k * (1.14 if on else 0.9), 82, on)
    lift = abs(math.sin(t * 5)) * 40
    pamuk(c, 640, 708, 0.98, t, "laugh", "up" if t > x.at(2) else "wave", x.m, lift, 0, tilt=0.06 * math.sin(t * 5))
    tospik(c, 1010, 700, 0.8, t, 0, flip=True)
    fishbowl(x.f, 270, 600, 66, t)
s7 = scene(L[7], f7, gaps=[0.8, 0.8, 0.8], tail=2.8, sfx=[(0, "boing"), (1, "boing"), (2, "chime")], wipe="#C084FC")

s8 = outro_scene(L[8], "bahar")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
NAME = "20261228_bes_duyu"
EPISODES = [(NAME, SCENES, 1280, 720, 82)]

def cover(f):
    c = f.c
    layer(c, "du_hand", rowbg("h", "#EAE0FF", "#D5F0FF", 9))
    for i in range(5):
        badge(c, 1.0, 140 + i * 250, 350, i, 1.0, 100, False)
    pamuk(c, 640, 722, 0.8, 1.0, "laugh", "up", 0.6)
    tospik(c, 1080, 705, 1.0, 1.0, 0.3, flip=True)
    fishbowl(f, 190, 610, 80, 1.0)
COVERS = {NAME: cover}
