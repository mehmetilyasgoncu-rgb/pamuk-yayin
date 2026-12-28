"""28 Aralik - Sevimli Dinozorlar (yumurta, uzun boyunlu, Triseratops, Stegozor, Tiranozor, ucan surungen)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from senaryo3 import DINO as L

def eye(c, x, y, r, t, ph=0.0, look=0.0):
    if (t + ph) % 3.6 < 0.13:
        curve(c, [(x - r, y), (x - r * .5, y + r * .7), (x + r * .5, y + r * .7), (x + r, y)], INK, r * .35); return
    ell(c, x, y, r * 1.2, r * 1.3, "#FFFFFF")
    ell(c, x + look * r * .3 + r * .1, y + r * .05, r * .8, r * .95, INK)
    ell(c, x + look * r * .3 + r * .38, y - r * .3, r * .32, r * .34, "#FFFFFF")

def smile(c, x, y, r, mouth=0.0):
    if mouth > 0.08:
        ell(c, x, y + r * .25, r * .7, r * (.2 + .6 * mouth), "#8E2F52")
    else:
        curve(c, [(x - r, y), (x - r * .5, y + r * .75), (x + r * .5, y + r * .75), (x + r, y)], INK, r * .18)

def cheek(c, x, y, r): ell(c, x, y, r, r * .65, "#FF7FA0", .55)

def blob(c, pts, color, line=None, lw=5):
    """pts: [baslangic, (c1,c2,p), ...]"""
    c.new_path(); c.move_to(*pts[0])
    for a, b, p in pts[1:]:
        c.curve_to(*a, *b, *p)
    c.close_path(); col(c, color)
    if line:
        c.fill_preserve(); col(c, line); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def legs(c, xs, color, dark, t, walk, h=70, w=52, y=0):
    for i, lx in enumerate(xs):
        dx = math.sin(walk + i * 1.7) * 10 if walk is not None else 0
        rrect(c, lx - w / 2 + dx, y - h, w, h, w * .42, color, 1, dark, 5)
        for k in (-1, 0, 1):
            ell(c, lx + dx + k * w * .27, y - 7, w * .1, 7, "#FFF6E0")

# ---------------- dinozorlar: hepsi (x,y)=ayak hizasi orta, saga bakar
def longneck(c, x, y, s, t, mouth=0.0, flip=False, walk=None, color="#6FCB7A", head=(0, 0)):
    dark = mixc(color, "#10406A", .32); light = mixc(color, "#FFFFFF", .35)
    c.save(); c.translate(x, y); shadow(c, 0, 0, 180 * s, 0.22); c.scale(-s if flip else s, s)
    sw = math.sin(t * 2) * 10
    blob(c, [(-90, -130), ((-180, -150), (-230, -90 + sw), (-300, -60 + sw)), ((-230, -40 + sw), (-160, -50), (-90, -70))], color, dark)
    legs(c, (-70, 75), mixc(color, "#10406A", .15), dark, t, walk, 80, 54)
    hx, hy = 225 + head[0] + 6 * math.sin(t * 1.5), -385 + head[1] + 5 * math.sin(t * 2.1)
    blob(c, [(55, -175), ((150, -215), (130, -340), (hx - 30, hy - 18)), ((hx, hy), (hx + 10, hy + 10), (hx + 10, hy + 30)), ((200, -300), (220, -150), (100, -80))], color, dark)
    ball(c, 0, -118, 130, 88, color, light, mixc(color, "#10406A", .2), dark, 5)
    ell(c, 10, -88, 80, 42, "#D9F5C8", .9)
    for sx, sy, r in ((-60, -160, 20), (-10, -178, 15), (38, -165, 18)):
        ell(c, sx, sy, r, r * .8, mixc(color, "#FFE680", .5), .85)
    legs(c, (-35, 45), color, dark, t, None if walk is None else walk + 2, 66, 52)
    ball(c, hx + 20, hy, 62, 48, color, light, mixc(color, "#10406A", .2), dark, 5)
    eye(c, hx + 26, hy - 14, 11, t)
    cheek(c, hx + 16, hy + 14, 14)
    smile(c, hx + 55, hy + 8, 18, mouth)
    ell(c, hx + 72, hy - 8, 4, 5, dark)
    c.restore()

def trike(c, x, y, s, t, mouth=0.0, flip=False, walk=None, horns=(1, 1, 1), color="#FFA24C"):
    dark = mixc(color, "#6A2A10", .35); light = mixc(color, "#FFFFFF", .35)
    c.save(); c.translate(x, y); shadow(c, 0, 0, 190 * s, 0.22); c.scale(-s if flip else s, s)
    blob(c, [(-110, -150), ((-170, -140), (-200, -100), (-235, -90 + 8 * math.sin(t * 2))), ((-190, -70), (-150, -70), (-100, -70))], color, dark)
    legs(c, (-85, 55), mixc(color, "#6A2A10", .15), dark, t, walk, 78, 58)
    ball(c, -15, -125, 140, 92, color, light, mixc(color, "#6A2A10", .2), dark, 5)
    legs(c, (-45, 30), color, dark, t, None if walk is None else walk + 2, 62, 56)
    hx, hy = 125, -160 + 4 * math.sin(t * 2)
    # yaka
    for k in range(9):
        a = math.pi * (0.62 + k * 0.105)
        ell(c, hx - 5 + math.cos(a) * 108, hy - 20 + math.sin(a) * 108, 20, 20, "#FFD27A", 1, dark, 4)
    ball(c, hx - 5, hy - 20, 108, 108, "#FFB96B", "#FFD9A8", "#E8823A", dark, 5)
    ell(c, hx - 5, hy - 24, 72, 72, "#FF8FA8", .45)
    ball(c, hx + 20, hy + 12, 82, 72, color, light, mixc(color, "#6A2A10", .2), dark, 5)
    def horn(bx, by, ang, ln, w, k):
        if k <= 0.02: return
        c.save(); c.translate(bx, by); c.rotate(ang); c.scale(k, k)
        blob(c, [(-w, 0), ((-w * .6, -ln * .6), (-w * .1, -ln), (w * .25, -ln)), ((w * .5, -ln * .6), (w * .9, -ln * .2), (w, 0))], "#FFF3D6", "#C9A46A", 4)
        c.restore()
    horn(hx - 8, hy - 48, -0.25, 74, 18, horns[0])
    horn(hx + 52, hy - 48, 0.3, 82, 19, horns[1])
    horn(hx + 92, hy + 4, 0.85, 46, 14, horns[2])
    eye(c, hx + 6, hy - 6, 12, t, 1.0); eye(c, hx + 56, hy - 6, 12, t, 1.0)
    cheek(c, hx - 16, hy + 26, 16)
    smile(c, hx + 58, hy + 38, 24, mouth)
    c.restore()

def stego(c, x, y, s, t, mouth=0.0, flip=False, walk=None, color="#8E7BE8", plate="#FF7FA8"):
    dark = mixc(color, "#1A1050", .35); light = mixc(color, "#FFFFFF", .35)
    c.save(); c.translate(x, y); shadow(c, 0, 0, 200 * s, 0.22); c.scale(-s if flip else s, s)
    sw = 8 * math.sin(t * 2)
    blob(c, [(-100, -150), ((-190, -140), (-230, -80 + sw), (-285, -75 + sw)), ((-220, -40 + sw), (-150, -55), (-90, -65))], color, dark)
    for dx, ang in ((-260, -0.7), (-232, -0.2)):
        c.save(); c.translate(dx, -78 + sw * .8); c.rotate(ang); poly(c, [(-11, 0), (0, -46), (11, 0)], "#FFF3D6", 1, "#C9A46A", 4); c.restore()
    legs(c, (-80, 72), mixc(color, "#1A1050", .15), dark, t, walk, 74, 54)
    for i, (px, py, sz) in enumerate(((-105, -168, 34), (-55, -205, 46), (10, -220, 54), (75, -200, 44), (120, -165, 30))):
        b = 1 + 0.05 * math.sin(t * 3 + i)
        c.save(); c.translate(px, py); c.rotate((px) / 300); c.scale(b, b)
        blob(c, [(-sz * .8, 14), ((-sz * .9, -sz * .5), (-sz * .2, -sz * .9), (0, -sz * 1.15)), ((sz * .2, -sz * .9), (sz * .9, -sz * .5), (sz * .8, 14))], plate, mixc(plate, "#50103A", .35), 5)
        c.restore()
    ball(c, 0, -115, 145, 95, color, light, mixc(color, "#1A1050", .2), dark, 5)
    ell(c, 15, -78, 90, 40, "#E6DEFF", .85)
    for sx_, sy_, r in ((-55, -140, 17), (0, -160, 13), (55, -135, 15)):
        ell(c, sx_, sy_, r, r * .8, "#B7A8FF", .9)
    legs(c, (-40, 42), color, dark, t, None if walk is None else walk + 2, 60, 52)
    hx, hy = 165, -112 + 4 * math.sin(t * 2.2)
    ball(c, hx, hy, 64, 54, color, light, mixc(color, "#1A1050", .2), dark, 5)
    eye(c, hx + 10, hy - 14, 12, t, 2.0)
    cheek(c, hx - 4, hy + 16, 14)
    smile(c, hx + 36, hy + 10, 18, mouth)
    c.restore()

def trex(c, x, y, s, t, mouth=0.0, flip=False, roar=0.0, color="#4FBFA8"):
    dark = mixc(color, "#0A3040", .38); light = mixc(color, "#FFFFFF", .35)
    c.save(); c.translate(x, y); shadow(c, 0, 0, 170 * s, 0.22); c.scale(-s if flip else s, s)
    sw = 10 * math.sin(t * 2.4)
    blob(c, [(-50, -170), ((-140, -160), (-190, -90 + sw), (-275, -70 + sw)), ((-200, -40 + sw), (-110, -50), (-30, -70))], color, dark)
    legs(c, (-30,), mixc(color, "#0A3040", .15), dark, t, None, 100, 66)
    ball(c, 0, -165, 96, 112, color, light, mixc(color, "#0A3040", .2), dark, 5)
    ell(c, 30, -145, 52, 78, "#FFF0C2", .95)
    for k in range(4):
        curve(c, [(-8, -185 + k * 30), (14, -178 + k * 30), (44, -178 + k * 30), (70, -188 + k * 30)], "#E8CE8E", 4)
    legs(c, (40,), color, dark, t, None, 92, 70)
    hx, hy = 62, -300 + 4 * math.sin(t * 2) - 14 * roar
    op = max(mouth, roar)
    # alt cene
    blob(c, [(hx - 20, hy + 30), ((hx + 40, hy + 40), (hx + 100, hy + 30), (hx + 132, hy + 32 + 34 * op)), ((hx + 120, hy + 75 + 34 * op), (hx + 20, hy + 90), (hx - 30, hy + 60))], mixc(color, "#FFFFFF", .15), dark)
    if op > 0.08:
        blob(c, [(hx, hy + 36), ((hx + 40, hy + 40), (hx + 90, hy + 34), (hx + 124, hy + 34 + 30 * op)), ((hx + 90, hy + 46 + 30 * op), (hx + 20, hy + 56), (hx, hy + 36))], "#8E2F52")
    ball(c, hx + 25, hy - 8, 106, 66, color, light, mixc(color, "#0A3040", .2), dark, 5)
    for k in range(5):
        tx = hx + 46 + k * 19
        poly(c, [(tx, hy + 40 - k * 2), (tx + 8, hy + 60 - k * 2), (tx + 16, hy + 39 - k * 2)], "#FFFFFF", 1, "#D8D0C0", 2)
    eye(c, hx + 12, hy - 30, 15, t, 0.5)
    cheek(c, hx - 16, hy + 2, 18)
    ell(c, hx + 108, hy - 24, 5, 6, dark)
    # kucuk kollar
    wig = math.sin(t * 7) * 0.25
    for ax, ay, colr in ((66, -196, color), (38, -188, mixc(color, "#FFFFFF", .12))):
        c.save(); c.translate(ax, ay); c.rotate(0.5 + wig)
        rrect(c, -8, -10, 50, 22, 11, colr, 1, dark, 4)
        ell(c, 46, 0, 9, 9, colr, 1, dark, 3)
        c.restore()
    c.restore()

def ptero(c, x, y, s, t, mouth=0.0, flip=False, color="#FF8A6A"):
    dark = mixc(color, "#5A1030", .35); light = mixc(color, "#FFFFFF", .35)
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    fl = math.sin(t * 4.2)
    for sx in (-1, 1):
        ty = -70 - 90 * fl
        blob(c, [(sx * 30, -20), ((sx * 110, -90 - 60 * fl), (sx * 200, ty - 20), (sx * 290, ty)), ((sx * 230, ty + 40), (sx * 190, -10 - 40 * fl), (sx * 160, 10 - 30 * fl)), ((sx * 120, 0 - 20 * fl), (sx * 80, 40), (sx * 30, 30))], "#FFB59A", dark)
    ball(c, 0, 10, 58, 66, color, light, mixc(color, "#5A1030", .2), dark, 5)
    ell(c, 0, 30, 32, 36, "#FFF0D0")
    for sx in (-1, 1): rrect(c, sx * 24 - 8, 66, 16, 36, 8, color, 1, dark, 4)
    hy = -72 + 4 * math.sin(t * 4.2 + 1)
    blob(c, [(-20, hy - 34), ((-70, hy - 80), (-100, hy - 90), (-125, hy - 92)), ((-90, hy - 55), (-60, hy - 20), (-40, hy - 6))], "#FFD27A", dark)
    ball(c, 0, hy, 54, 48, color, light, mixc(color, "#5A1030", .2), dark, 5)
    blob(c, [(30, hy - 6), ((80, hy - 4), (110, hy + 8), (138, hy + 16)), ((100, hy + 28 + 16 * mouth), (60, hy + 34), (26, hy + 24))], "#FFD27A", "#C98A2A", 4)
    curve(c, [(34, hy + 10), (60, hy + 16), (90, hy + 18), (130, hy + 17)], "#C98A2A", 4)
    eye(c, 8, hy - 12, 13, t, 1.7)
    cheek(c, -18, hy + 14, 13)
    c.restore()

def baby(c, x, y, s, t, mouth=0.0, color="#8FD96A"):
    dark = mixc(color, "#1A5030", .35); light = mixc(color, "#FFFFFF", .35)
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1): ell(c, sx * 34, -8, 26, 15, color, 1, dark, 4)
    ball(c, 0, -55, 55, 58, color, light, mixc(color, "#1A5030", .2), dark, 5)
    ell(c, 0, -40, 30, 34, "#F4FFD8")
    for dx in (-24, 0, 24): poly(c, [(dx - 13, -182), (dx, -208 + abs(dx) * .3), (dx + 13, -182)], "#FFB347", 1, "#C97A1A", 4)
    ball(c, 0, -138, 70, 58, color, light, mixc(color, "#1A5030", .2), dark, 5)
    eye(c, -24, -146, 13, t); eye(c, 24, -146, 13, t)
    for sx in (-1, 1): cheek(c, sx * 46, -122, 14)
    smile(c, 0, -122, 20, mouth)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 48, -68); c.rotate(sx * (-0.5 + 0.4 * math.sin(t * 6))); ell(c, sx * 8, 0, 22, 12, color, 1, dark, 4); c.restore()
    c.restore()

def egg_shell(c, x, y, s, part, rot=0.0, cracks=0.0):
    """part: 'full' | 'bottom' | 'top'"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def outline():
        c.new_path(); c.move_to(0, -250); c.curve_to(80, -250, 120, -140, 120, -90); c.curve_to(120, -20, 66, 0, 0, 0)
        c.curve_to(-66, 0, -120, -20, -120, -90); c.curve_to(-120, -140, -80, -250, 0, -250); c.close_path()
    zig = [(-130, -135), (-85, -110), (-55, -150), (-20, -112), (15, -152), (50, -112), (82, -148), (130, -118)]
    if part != "full":
        c.new_path(); c.move_to(*zig[0])
        for p in zig[1:]: c.line_to(*p)
        yy = 40 if part == "bottom" else -290
        c.line_to(130, yy); c.line_to(-130, yy); c.close_path(); c.clip()
    outline(); g = cairo.RadialGradient(-40, -170, 10, 0, -120, 190)
    g.add_color_stop_rgb(0, *rgb("#FFFDF2")); g.add_color_stop_rgb(1, *rgb("#F1DDB4")); c.set_source(g); c.fill_preserve(); col(c, "#C9A46A"); c.set_line_width(6); c.stroke()
    for px, py, r in ((-60, -70, 22), (40, -200, 18), (55, -55, 26), (-35, -190, 14), (5, -40, 12)):
        ell(c, px, py, r, r * .85, "#8FD96A", .85)
    if part != "full":
        col(c, "#C9A46A"); c.set_line_width(7); c.move_to(*zig[0])
        for p in zig[1:]: c.line_to(*p)
        c.stroke()
    elif cracks > 0.02:
        n = 1 + int(cracks * 6.99)
        col(c, "#8A6A3A"); c.set_line_width(5); c.move_to(*zig[1])
        for p in zig[2:1 + n]: c.line_to(*p)
        c.stroke()
    c.restore()

# ---------------- arka planlar
def jungle(key, sky0, sky1, g1, g2, volcano=True, seed=3):
    def fn(cc):
        lin(cc, 0, 0, 0, 520, [(0, sky0), (1, sky1)]); cc.rectangle(0, 0, W, H); cc.fill()
        for cx, cy, s in ((190, 110, 1.0), (700, 70, .7), (1000, 180, .8)):
            kit.cloud(cc, cx, cy, s, 0.92)
        if volcano:
            poly(cc, [(820, 470), (990, 190), (1060, 190), (1240, 470)], "#B98A9A")
            poly(cc, [(958, 242), (990, 190), (1060, 190), (1096, 246), (1064, 232), (1040, 262), (1010, 232), (988, 256)], "#FF9A5A")
            for px, py, r in ((1030, 150, 28), (1064, 110, 36), (1030, 74, 30)):
                ell(cc, px, py, r, r * .85, "#FFFFFF", .75)
        for bx, by, r in ((60, 540, 190), (380, 560, 170), (760, 580, 200), (1180, 560, 180)):
            ell(cc, bx, by, r, r * .75, "#9ADB8A")
        rrect(cc, 0, 520, W, 220, 0, g1)
        lin(cc, 0, 600, 0, H, [(0, g1), (1, g2)]); cc.rectangle(0, 560, W, 160); cc.fill()
        rng = random.Random(seed)
        for i in range(60):
            px, py = rng.random() * W, 545 + rng.random() * 170
            for dx, h in ((-8, 16), (0, 24), (8, 15)):
                curve(cc, [(px, py), (px + dx * .4, py - h * .5), (px + dx * .8, py - h * .8), (px + dx, py - h)], "#3E9A3E", 3)
    return lambda c: layer(c, key, fn)

bg_a = jungle("dn_a", "#8ED6FF", "#FFF3D6", "#86D35E", "#4FA840")
bg_b = jungle("dn_b", "#FFC58F", "#FFF0CC", "#9CCF55", "#5F9F38", True, 5)
bg_c = jungle("dn_c", "#79C6FF", "#E4F6FF", "#7ED65A", "#46AE47", False, 9)

def fern(c, x, y, s, t, colr="#2F9A41"):
    sw = math.sin(t * 1.4 + x) * 6
    for dx, dy in ((-110, -50), (-70, -120), (0, -150), (70, -120), (110, -50)):
        ex, ey = x + dx * s + sw, y + dy * s
        curve(c, [(x, y), (x + dx * s * .2, y + dy * s * .9), (x + dx * s * .7, y + dy * s * 1.15), (ex, ey)], colr, 10 * s)
        for k in (0.35, 0.55, 0.75):
            px = x + dx * s * k + sw * k; py = y + dy * s * (k + .2)
            ell(c, px, py, 18 * s, 8 * s, mixc(colr, "#FFFFFF", .2))

def name_plate(x, s, colr, i=0):
    plate_text(x.c, s, W / 2, 92, 70, colr, pop(x.t, x.at(i) + 0.15))

def pam(x, px=150, s=0.8, mood="happy", arms="down", **kw):
    pamuk(x.c, px, 705, s, x.t, mood, arms, x.m, look=(4, -2), **kw)

s0 = title_scene("Sevimli Dinozorlar", "Pamuk ve Maviş", L[0], "yaz", "#22B573",
                 extra=lambda x: baby(x.c, 1160, 690, 0.8 * min(1.0, max(0.02, pop(x.t, 2.0))), x.t))

# 1) yumurta
def f1(x):
    c, t = x.c, x.t
    bg_b(c)
    fern(c, 260, 640, 1.0, t); fern(c, 1050, 650, 1.1, t)
    hatch = x.at(2) - 0.15
    cr = seg(t, x.at(1), x.end(1) + 0.3)
    shadow(c, 660, 640, 150, 0.25)
    if t < hatch:
        wob = 0.02 * math.sin(t * 2)
        if t > x.at(1): wob = 0.11 * math.sin(t * 17) * (0.4 + 0.6 * abs(math.sin(t * 2.6)))
        egg_shell(c, 660, 640, 1.2, "full", wob, cr)
    else:
        u = seg(t, hatch, hatch + 0.9)
        baby(c, 660, 590 - 60 * math.sin(min(1, u) * math.pi) - 20 * ease_out(u), 1.1, t, x.m if t > x.at(2) + 1.8 else 0)
        egg_shell(c, 660, 640, 1.2, "bottom")
        px, py = lerp(660, 930, u), lerp(640, 660, u) - 320 * u * (1 - u)
        egg_shell(c, px, py + 100 * u, 1.2 * lerp(1, .75, u), "top", 2.4 * u)
        confetti(c, t - hatch, 660, 330, seed=12)
    if x.at(1) <= t < hatch: plate_text(c, "Çıt çıt!", 930, 280 + 6 * math.sin(t * 9), 58, "#C9782A", pop(t, x.at(1) + 0.2))
    if t > x.at(2) + 1.9: plate_text(c, "Merhaba!", 930, 300, 58, "#22A85A", pop(t, x.at(2) + 1.9))
    pam(x, 190, 0.85, "surprise" if t < x.at(2) else "laugh", "cheek" if x.at(1) < t < x.at(2) + 1 else "down")
s1 = scene(L[1], f1, gaps=[0.7, 0.9, 0.6], tail=2.6, sfx=[(0, "pop"), (1, "boing"), (2, "chime")], wipe="#FFB347")

# 2) uzun boyunlu
def tree2(c, x, y, t):
    rrect(c, x - 30, y - 330, 60, 330, 24, "#9A6A42", 1, "#6E4626", 5)
    for dx, dy, r in ((-80, -350, 80), (0, -420, 100), (80, -350, 78), (0, -330, 80)):
        ball(c, x + dx, y + dy + 3 * math.sin(t * 2 + dx), r, r * .85, "#4FB54B")

def f2(x):
    c, t = x.c, x.t
    bg_a(c)
    k = ease_io(seg(t, x.at(1) - 0.3, x.at(1) + 1.6))
    eat = seg(t, x.at(2), x.at(2) + 0.8)
    tree2(c, 1130, 650, t)
    chew = abs(math.sin(t * 9)) * 0.5 if eat >= 1 else x.m * .4
    lx = lerp(430, 620, ease_out(seg(t, 0, 2.2)))
    longneck(c, lx, 660, 1.05, t, chew, False, t * 7 if t < 2.2 else None, head=(lerp(-30, 85, max(k * .6, eat)), lerp(70, 10, max(k, eat))))
    if eat >= 1:
        kit.leaf(c, lx + 405 + 4 * math.sin(t * 9), 262, 0.7, "#2EAD4B", 0.6)
        plate_text(c, "Ham, ham!", 470, 220, 56, "#2E9A45", pop(t, x.at(2) + 1.0))
    fern(c, 90, 700, .8, t)
    pam(x, 170, 0.8, "surprise" if x.at(1) < t < x.at(2) else "happy", "point_r" if t < x.at(2) else "down")
    name_plate(x, "Uzun Boyunlu Dinozor", "#22A85A")
s2 = scene(L[2], f2, gaps=[0.7, 0.8, 0.7], tail=2.4, sfx=[(0, "pop"), (1, "ding"), (2, "chime")], wipe="#2EC27E")

# 3) triseratops
def f3(x):
    c, t = x.c, x.t
    bg_b(c)
    lx = lerp(-260, 650, ease_out(seg(t, 0, 2.4)))
    d = x.cues.lens[2]
    marks = [x.at(2) + d * f for f in (0.45, 0.65, 0.83)]
    hz = [1 + 0.35 * math.sin(math.pi * seg(t, m, m + 0.5)) for m in marks]
    fern(c, 1150, 660, 1.0, t)
    trike(c, lx, 665, 1.45, t, x.m * 0.3, False, t * 8 if t < 2.4 else None, hz)
    S = 1.45; hx, hy = lx + 125 * S, 665 - 160 * S
    pos = [(hx - 30 * S, hy - 140 * S), (hx + 88 * S, hy - 146 * S), (hx + 150 * S, hy - 40 * S)]
    for i, (m, (px, py)) in enumerate(zip(marks, pos)):
        k = pop(t, m, 0.4)
        if k > 0.03:
            card(c, px, py, 42, k, "#FFF8E8", "#FF7A1A"); text(c, str(i + 1), px, py + 17, 52 * min(1, k), "#C2540A")
    pam(x, 150, 0.8, "happy", "up" if t > marks[-1] else "down")
    name_plate(x, "Triseratops", "#E8700C")
s3 = scene(L[3], f3, gaps=[0.7, 0.8, 0.7], tail=2.6, sfx=[(0, "pop"), (1, "ding"), (2, "chime")], wipe="#FF8A3D")

# 4) stegozor
def f4(x):
    c, t = x.c, x.t
    bg_c(c)
    lx = lerp(330, 660, seg(t, 0, x.dur))
    fern(c, 1180, 650, .9, t); fern(c, 80, 660, .8, t)
    walking = t > x.at(2) - 0.4
    stego(c, lx, 655, 1.3, t, x.m * 0.2, False, t * 3.2 if walking else None)
    if x.at(1) < t < x.at(2):
        for i, (px, py) in enumerate(((-105, -200), (-55, -250), (10, -272), (75, -244), (120, -195))):
            twinkle(c, t, lx + px * 1.3, 655 + py * 1.3 - 20, 22, "#FFD93B", i)
    if walking:
        tospik(c, lx - 320, 700, 0.72, t, 0, walk=t * 4)
        plate_text(c, "Yavaş yavaş...", 970, 230, 52, "#6A55C8", pop(t, x.at(2) + 0.2))
    pam(x, 1180, 0.7, "happy", "point_l" if x.at(1) < t < x.at(2) else "down")
    name_plate(x, "Stegozor", "#6A55C8")
s4 = scene(L[4], f4, gaps=[0.7, 0.8, 0.7], tail=2.6, sfx=[(0, "pop"), (1, "ding")], wipe="#8E7BE8")

# 5) tiranozor
def f5(x):
    c, t = x.c, x.t
    bg_a(c)
    d = x.cues.lens[1]
    r0 = x.at(1) + d * 0.55
    roar = math.sin(math.pi * seg(t, r0, r0 + 1.6)) if t > r0 else 0.0
    shake = 4 * math.sin(t * 40) if roar > 0.3 else 0
    fern(c, 1120, 660, 1.0, t)
    trex(c, 600 + shake, 665, 1.3, t, x.m * 0.25, False, roar)
    if roar > 0.05:
        for j in range(3):
            col(c, "#FF7A3A", 0.8 * roar); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.arc(820, 300, 60 + j * 48 + 14 * math.sin(t * 12), -0.55, 0.55); c.stroke()
        plate_text(c, "Raaar!", 1050, 220, 84, "#E8432A", min(1.0, roar * 2))
    happy = t > x.at(2)
    if happy:
        for i in range(6):
            u = ((t - x.at(2)) * 0.45 + i / 6) % 1
            kit.heart(c, 860 + 90 * math.sin(i * 2.1) + 14 * math.sin(t * 2 + i), 520 - u * 330, 0.3 * math.sin(u * math.pi) ** 0.5 + 0.02, ("#FF6B8B", "#FF9F1C", "#B07CFF")[i % 3])
    pam(x, 180, 0.85, "surprise" if r0 < t < x.at(2) else ("laugh" if happy else "happy"), "cheek" if r0 < t < x.at(2) else ("wave" if happy else "down"))
    name_plate(x, "Tiranozor", "#12907A")
s5 = scene(L[5], f5, gaps=[0.7, 1.0, 0.6], tail=2.6, sfx=[(0, "pop"), (2, "chime")], wipe="#4FBFA8")

# 6) ucan surungen
def sky_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#4FB0FF"), (1, "#DDF3FF")]); cc.rectangle(0, 0, W, H); cc.fill()
    for bx, by, r in ((150, 760, 230), (520, 800, 220), (930, 770, 250), (1230, 790, 200)):
        ell(cc, bx, by, r, r * .75, "#7FCF62")

def f6(x):
    c, t = x.c, x.t
    layer(c, "dn_sky", sky_bg)
    for i in range(4):
        kit.cloud(c, (i * 380 + 100 - t * 40) % (W + 300) - 150, 130 + (i * 97) % 300, 0.9, 0.9)
    k = ease_out(seg(t, 0.2, x.at(1) + 1.2))
    px = lerp(1500, 680, k) + 60 * math.sin(t * 0.8) * k
    py = lerp(180, 350, k) + 36 * math.sin(t * 1.6)
    ptero(c, px, py, 1.3, t, x.m * 0.3, True)
    pam(x, 180, 0.8, "surprise" if t < x.at(1) else "laugh", "point_r" if t < x.at(1) else "wave")
    if t > x.at(1): name_plate(x, "Uçan Sürüngen", "#E8553A", 1)
s6 = scene(L[6], f6, gaps=[1.0, 0.6], tail=3.2, sfx=[(0, "pop"), (1, "ding")], wipe="#FF8A6A")

# 7) quiz
def qz_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#E6FFD9"), (1, "#FFF2C2")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(33)
    for i in range(30):
        poly(cc, kit.star_pts(rng.random() * W, rng.random() * H, 10 + rng.random() * 14, rng.random() * 3, 5, 0.5), ("#FFFFFF", "#FFD93B", "#B9F2A0")[i % 3], 0.6)

ICON = {"long": lambda c, cx, cy, t: longneck(c, cx - 2, cy + 98, 0.4, t),
        "trike": lambda c, cx, cy, t: trike(c, cx - 4, cy + 72, 0.54, t),
        "stego": lambda c, cx, cy, t: stego(c, cx + 12, cy + 66, 0.47, t),
        "trex": lambda c, cx, cy, t: trex(c, cx - 2, cy + 98, 0.5, t)}

def f7(x):
    c, t = x.c, x.t
    layer(c, "dn_qz", qz_bg)
    second = t >= x.at(2) - 0.2
    qi, ai = (2, 3) if second else (0, 1)
    keys = ["trike", "stego", "trex"] if second else ["trex", "long", "stego"]
    good = 0 if second else 1
    def icon(i, cx, cy, r, hl):
        ICON[keys[i]](c, cx, cy, t)
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 395, 150, icon, good, None, "Üç boynuzlu hangisi?" if second else "Uzun boyunlu hangisi?", "#12805A", 0)
    pamuk(c, 1195, 708, 0.55, t, "laugh" if t > x.at(ai) else "think", "up" if t > x.at(ai) else "down", x.m)
s7 = scene(L[7], f7, gaps=[3.0, 1.0, 3.0, 0.6], tail=1.8, sfx=[(0, "pop"), (1, "chime"), (2, "pop"), (3, "chime")], wipe="#B9F2A0")

# 8) veda
def f8(x):
    c, t = x.c, x.t
    bg_b(c)
    camera(c, 1.0 + 0.06 * ease_io(seg(t, 0, x.dur)), W / 2, H * 0.6)
    longneck(c, 250, 610, 0.72, t, 0)
    trike(c, 1010, 610, 0.75, t, 0, True)
    stego(c, 850, 700, 0.55, t, 0, True)
    baby(c, 420, 705, 0.7, t)
    ptero(c, 870 + 120 * math.sin(t * 0.7), 230 + 24 * math.sin(t * 1.5), 0.55, t, 0, True)
    lift, sq = hop(t, x.at(1), 60, 0.55, 3)
    pamuk(c, 630, 690, 1.0, t, "laugh", "wave", x.m, lift, sq)
    plate_text(c, "Görüşürüz!", W / 2, 110, 76, "#22A85A", pop(t, x.at(1)))
    for i in range(7):
        kit.heart(c, 250 + i * 130, 190 + 26 * math.sin(t * 2 + i), 0.35 * pop(t, x.at(1) + i * 0.12) + 0.001, ("#FF6B8B", "#FF9F1C", "#2EC27E", "#2E9BFF")[i % 4])
s8 = scene(L[8], f8, gaps=[0.7, 0.6], tail=2.6, sfx=[(1, "chime")], wipe="#FF8FB1")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
NAME = "20261228_dinozorlar"
EPISODES = [(NAME, SCENES, 1280, 720, 83)]

def cover(f):
    c = f.c
    bg_a(c)
    longneck(c, 190, 690, 1.05, 1.0, 0.2)
    trike(c, 1060, 700, 1.05, 1.0, 0.0, True)
    trex(c, 610, 705, 1.05, 1.0, 0.1, False, 0.55)
    pamuk(c, 415, 712, 0.75, 1.0, "laugh", "up", 0.6)
    baby(c, 835, 712, 0.75, 1.0, 0.3)
COVERS = {NAME: cover}
