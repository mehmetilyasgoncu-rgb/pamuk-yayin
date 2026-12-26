"""Ozgun hayvan cizimleri (kara + deniz) - 26 Aralik. (x,y)=ayak/taban (deniz hayvanlarinda govde merkezi), s=olcek."""
import math
from sinema import *

def _blink(t, ph=0.0):
    return (t + ph) % 3.6 < 0.12

def _eyes(c, x, y, gap, r=9, blink=False, sparkle=True):
    for sx in (-1, 1):
        if blink:
            curve(c, [(x + sx * gap - r, y), (x + sx * gap - r * .5, y + r * .9), (x + sx * gap + r * .5, y + r * .9), (x + sx * gap + r, y)], INK, 3.5)
        else:
            ell(c, x + sx * gap, y, r, r * 1.15, INK)
            if sparkle:
                ell(c, x + sx * gap + r * .32, y - r * .42, r * .38, r * .42, "#FFFFFF")
                ell(c, x + sx * gap - r * .3, y + r * .45, r * .18, r * .18, "#FFFFFF", .9)

def _cheeks(c, x, y, gap, r=11):
    for sx in (-1, 1):
        ell(c, x + sx * gap, y, r, r * .7, "#FF8FB0", .5)

def _mouth(c, x, y, w, mouth):
    if mouth > 0.05:
        ell(c, x, y + 3 + mouth * 6, w * .62, 3 + 12 * mouth, "#8E2F52")
        ell(c, x, y + 3 + mouth * 11, w * .36, 2 + 5 * mouth, "#FF7C9E")
    else:
        curve(c, [(x - w, y), (x - w * .6, y + 9), (x - w * .2, y + 9), (x, y + 1)], INK, 3.2)
        curve(c, [(x, y + 1), (x + w * .2, y + 9), (x + w * .6, y + 9), (x + w, y)], INK, 3.2)

def _clip_ell(c, x, y, rx, ry):
    c.save(); c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 6.29); c.restore(); c.clip()

def bez(p, u):
    a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; cc = 3 * (1 - u) * u * u; d = u ** 3
    return (a * p[0][0] + b * p[1][0] + cc * p[2][0] + d * p[3][0], a * p[0][1] + b * p[1][1] + cc * p[2][1] + d * p[3][1])

# ------------------------------------------------------------------ KARA
def aslan(c, x, y, s=1.0, t=0.0, mouth=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 0, 112, .22)
    sw = math.sin(t * 2.2) * 14
    curve(c, [(66, -58), (128, -56 + sw * .3), (152, -118 + sw), (130, -160 + sw)], "#E9A640", 10)
    ball(c, 128, -166 + sw, 17, 21, "#B5651F")
    ball(c, 0, -92, 82, 84, "#F2B24A")
    ball(c, 0, -76, 46, 56, "#FFE2A8", "#FFF4DC", "#FFD58A")
    for sx in (-1, 1):
        ball(c, sx * 42, -20, 31, 21, "#F6C46A")
        for k in (-1, 0, 1): curve(c, [(sx * 42 + k * 10, -12), (sx * 42 + k * 10, -8), (sx * 42 + k * 10, -6), (sx * 42 + k * 10, -4)], "#C9923A", 2.5)
    n = 14
    for i in range(n):
        a = i * 2 * math.pi / n + 0.18 * math.sin(t * 1.6 + i)
        ball(c, math.cos(a) * 88, -222 + math.sin(a) * 82, 37, 37, "#B9691F" if i % 2 else "#D08A33")
    for sx in (-1, 1):
        ball(c, sx * 62, -284, 23, 23, "#F6C15A"); ell(c, sx * 62, -282, 11, 11, "#FFB3CB")
    ball(c, 0, -216, 78, 72, "#F8C461")
    ell(c, 0, -194, 38, 28, "#FFEBC2")
    ball(c, 0, -207, 12, 8, "#7A3F2A", "#B07050", "#5A2A1A")
    curve(c, [(0, -200), (0, -196), (0, -194), (0, -192)], INK, 3)
    _mouth(c, 0, -190, 14, mouth)
    _eyes(c, 0, -232, 28, 9, _blink(t, .7))
    _cheeks(c, 0, -206, 52, 12)
    for sx in (-1, 1):
        for k in range(3): ell(c, sx * (18 + k * 6), -196 + k * 3, 1.8, 1.8, "#B88A55")
    c.restore()

def fil(c, x, y, s=1.0, t=0.0, mouth=0.0, trunk=0.0):
    """trunk 0: asagi sarkar, 1: yukari (trompet)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 0, 130, .22)
    skin = "#A3B8DA"
    fl = 1 + 0.05 * math.sin(t * 2.4)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 66, -226); c.scale(fl, 1); c.rotate(sx * 0.08)
        ball(c, sx * 40, 0, 64, 78, "#B6C8E6"); ball(c, sx * 40, 4, 42, 58, "#F7C3D4", "#FFE2EA", "#EBA6BC")
        c.restore()
    ball(c, 0, -100, 100, 92, skin)
    for sx in (-1, 1):
        ball(c, sx * 58, -32, 37, 36, "#9CB1D4")
        for k in (-1, 0, 1): ell(c, sx * 58 + k * 14, -9, 6, 5, "#F6F1E6")
    curve(c, [(-96, -90), (-120, -70), (-124, -50), (-112, -30)], "#8CA3C8", 8)
    ball(c, 0, -226, 76, 70, "#AEC2E2")
    p0 = [(0, -204), (6, -150), (-8, -100), (16, -62)]
    p1 = [(0, -204), (62, -190), (112, -250), (118, -330)]
    k = ease_io(clamp(trunk))
    pts = [(lerp(a[0], b[0], k), lerp(a[1], b[1], k)) for a, b in zip(p0, p1)]
    pts[3] = (pts[3][0] + (math.sin(t * 2.6) * 6 if trunk < 0.5 else 0), pts[3][1])
    curve(c, pts, "#9DB2D6", 48)
    curve(c, [(a - 8, b - 4) for a, b in pts], "#B9CBE8", 14, .8)
    for u in (.35, .5, .65):
        px, py = bez(pts, u); curve(c, [(px - 22, py), (px - 8, py + 4), (px + 8, py + 4), (px + 22, py)], "#8499BF", 2.5, .8)
    px, py = pts[3]
    ell(c, px, py + 4, 13, 8, "#7F94BA")
    for sx in (-1, 1):
        c.save(); c.translate(sx * 38, -180); c.rotate(sx * -0.5); ell(c, 0, 0, 8, 26, "#FFF8E6", 1, "#E3D7B5", 2); c.restore()
    _eyes(c, 0, -244, 32, 9, _blink(t, 1.1))
    _cheeks(c, 0, -216, 56, 12)
    if mouth > 0.05:
        ell(c, 0, -186, 15, 4 + 10 * mouth, "#8E2F52")
    c.restore()

def zurafa(c, x, y, s=1.0, t=0.0, mouth=0.0, neck=1.0):
    """neck 0.5..1.0 boyun uzunlugu"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 0, 110, .22)
    skin = "#FFD04D"; spot = "#C27A2A"
    for sx in (-1, 1):
        rrect(c, sx * 44 - 17, -124, 34, 124, 15, "#F6C23C")
        rrect(c, sx * 44 - 19, -18, 38, 18, 8, "#7A4B22")
    ball(c, 0, -156, 98, 72, skin)
    for (sx_, sy_, r) in ((-54, -170, 14), (-20, -138, 11), (30, -178, 15), (60, -140, 12), (4, -190, 10)):
        ell(c, sx_, sy_, r, r * .85, spot)
    nl = 300 * neck; sway = math.sin(t * 1.3) * 10 * neck
    p = [(0, -176), (sway * .3, -176 - nl * .33), (sway * .7, -176 - nl * .66), (sway, -176 - nl)]
    curve(c, p, skin, 82)
    for u, dx, r in ((.12, -16, 12), (.3, 14, 13), (.47, -12, 11), (.64, 15, 12), (.8, -10, 10)):
        px, py = bez(p, u); ell(c, px + dx, py, r, r * .82, spot)
    hx, hy = sway, -176 - nl - 22
    for sx in (-1, 1):
        c.save(); c.translate(hx + sx * 60, hy + 4); c.rotate(sx * 0.7); ball(c, 0, 0, 32, 14, "#F6C23C"); ell(c, 0, 0, 20, 7, "#FFB3CB"); c.restore()
        curve(c, [(hx + sx * 22, hy - 36), (hx + sx * 24, hy - 50), (hx + sx * 24, hy - 60), (hx + sx * 24, hy - 70)], "#B5651F", 7)
        ball(c, hx + sx * 24, hy - 74, 10, 10, "#8A4A18")
    ball(c, hx, hy, 62, 52, "#FFD658")
    ell(c, hx, hy + 22, 44, 30, "#FFEDB0")
    for sx in (-1, 1): ell(c, hx + sx * 13, hy + 14, 3.5, 5, "#B07A3A")
    _mouth(c, hx, hy + 28, 11, mouth)
    _eyes(c, hx, hy - 8, 24, 8, _blink(t, 2.0))
    _cheeks(c, hx, hy + 12, 40, 9)
    for (sx_, sy_) in ((-30, -26), (28, -22)): ell(c, hx + sx_, hy + sy_, 5, 4, spot)
    c.restore()

def maymun(c, x, y, s=1.0, t=0.0, mouth=0.0, arms="down", hold=None):
    """arms: down | up | belly | hold (muz tutar: hold(c) cizici)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 0, 90, .2)
    fur = "#A9703E"; face = "#F6D6A8"
    sw = math.sin(t * 2.6) * 16
    curve(c, [(48, -50), (120, -30 + sw * .4), (150, -100 + sw), (112, -150 + sw)], fur, 12)
    ball(c, 0, -92, 62, 72, fur)
    ball(c, 0, -84, 40, 50, face)
    for sx in (-1, 1):
        ball(c, sx * 38, -14, 32, 18, fur); ell(c, sx * 38, -10, 18, 9, face)
    def arm(sx, ang, ln=46):
        c.save(); c.translate(sx * 56, -128); c.rotate(ang)
        ball(c, 0, ln * .55, 18, ln * .8, fur); ball(c, 0, ln * 1.25, 15, 15, face)
        c.restore()
    A = {"down": (0.22, -0.22), "up": (2.7, -2.7), "belly": (-0.85, 0.85), "hold": (-0.9, 0.5)}[arms]
    arm(-1, A[0]); arm(1, A[1])
    for sx in (-1, 1):
        ball(c, sx * 72, -192, 25, 25, fur); ell(c, sx * 72, -191, 14, 14, face)
    ball(c, 0, -186, 70, 62, fur)
    ell(c, -23, -196, 27, 23, face); ell(c, 23, -196, 27, 23, face)
    ell(c, 0, -174, 46, 38, face)
    ell(c, 0, -182, 8, 5, "#8A5A30"); ell(c, -5, -184, 2, 2, "#5A3A1A"); ell(c, 5, -184, 2, 2, "#5A3A1A")
    _mouth(c, 0, -166, 15, mouth)
    _eyes(c, 0, -200, 23, 8, _blink(t, .4))
    _cheeks(c, 0, -176, 44, 10)
    if hold: hold(c)
    c.restore()

def penguen(c, x, y, s=1.0, t=0.0, mouth=0.0, flap=0.0, lean=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 0, 80, .2)
    c.rotate(lean)
    black = "#2E3A59"
    for sx in (-1, 1):
        ball(c, sx * 28, -8, 30, 12, "#FF9F2E", "#FFC773", "#E57F12")
    ball(c, 0, -108, 78, 106, black, "#566489", "#1C2540")
    ball(c, 0, -96, 52, 84, "#FFFFFF", "#FFFFFF", "#E5ECFA")
    for sx in (-1, 1):
        c.save(); c.translate(sx * 74, -138); c.rotate(-sx * (0.22 + 0.9 * flap + 0.06 * math.sin(t * 3)))
        ball(c, 0, 40, 17, 54, black, "#566489", "#1C2540"); c.restore()
    ball(c, 0, -192, 58, 52, black, "#566489", "#1C2540")
    ell(c, -22, -186, 25, 26, "#FFFFFF"); ell(c, 22, -186, 25, 26, "#FFFFFF")
    poly(c, [(-13, -180), (13, -180), (0, -156 + 6 * mouth)], "#FF9F2E", 1, "#E57F12", 2)
    if mouth > 0.05: ell(c, 0, -170, 8, 3 + 8 * mouth, "#8E2F52")
    _eyes(c, 0, -198, 22, 8, _blink(t, 1.7))
    _cheeks(c, 0, -178, 38, 9)
    c.restore()

# ------------------------------------------------------------------ DENIZ
def balina(c, x, y, s=1.0, t=0.0, mouth=0.0, spout=0.0, flip=False):
    """(x,y)=govde merkezi, saga bakar"""
    c.save(); c.translate(x, y + math.sin(t * 1.5) * 9); c.scale(-s if flip else s, s)
    blue = "#5B9BEB"
    sw = math.sin(t * 2.2) * 0.16
    c.save(); c.translate(-200, 10); c.rotate(-0.55 + sw)
    ball(c, 0, -50, 36, 90, "#4A86DC")
    for sx in (-1, 1):
        c.save(); c.translate(sx * 8, -140); c.rotate(sx * 0.7); ball(c, sx * 30, 0, 44, 20, "#4A86DC"); c.restore()
    c.restore()
    ball(c, 0, 0, 236, 132, blue, "#9CC6FF", "#3E75C8")
    _clip_ell(c, 0, 0, 236, 132)
    ell(c, 20, 96, 230, 62, "#D9EDFF"); c.restore()
    c.save(); c.translate(40, 74); c.rotate(0.9 + 0.1 * math.sin(t * 2)); ball(c, 0, 16, 22, 46, "#4A86DC"); c.restore()
    if spout > 0.02:
        for i in range(16):
            u = (t * 0.8 + i / 16) % 1
            ang = (i % 5 - 2) * 0.35
            px = 70 + math.sin(ang) * 120 * u; py = -128 - 210 * spout * math.sin(u * math.pi * 0.9) + 40 * u * u
            ell(c, px, py, 8 * (1 - u * .4), 10 * (1 - u * .4), "#BFE6FF", .9 * (1 - u * .5))
    if _blink(t, .9):
        curve(c, [(138, -22), (144, -12), (156, -12), (162, -22)], INK, 4)
    else:
        ell(c, 150, -22, 12, 14, INK); ell(c, 154, -27, 5, 5, "#FFFFFF")
    ell(c, 130, 8, 16, 10, "#FF8FB0", .5)
    if mouth > 0.05:
        ell(c, 176, 40, 36, 6 + 16 * mouth, "#8E2F52")
    else:
        curve(c, [(110, 38), (150, 62), (190, 62), (226, 30)], INK, 4)
    c.restore()

def ahtapot(c, x, y, s=1.0, t=0.0, mouth=0.0, wave=0.0):
    """(x,y)=bas merkezi, kollar asagi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p1 = "#C46BD8"; p2 = "#E3A2EE"
    for i in range(8):
        a = -1 + i * 2 / 7
        ph = t * 2.3 + i * 0.85
        w = 1.0 if not (i in (0, 7) and wave > 0) else 1.0
        pts = [(a * 40, 40), (a * 86 + math.sin(ph) * 16, 100), (a * 120 - math.sin(ph) * 20, 160), (a * 150 + math.sin(ph + 1) * 22, 205)]
        if wave > 0 and i == 7:
            pts = [(56, 30), (110, -10), (150 - 10 * math.sin(t * 8), -80), (140 + 26 * math.sin(t * 8), -150)]
        curve(c, pts, p1, 27)
        for u in (.3, .5, .7, .88):
            px, py = bez(pts, u); ell(c, px, py, 5, 5, p2, .95)
    ball(c, 0, 0, 90, 96, p1, "#E9B2F3", "#A24DB8")
    for (sx_, sy_, r) in ((-44, -58, 8), (-26, -76, 6), (46, -52, 7), (30, -72, 5)):
        ell(c, sx_, sy_, r, r, "#D68FE8")
    _eyes(c, 0, 8, 32, 12, _blink(t, 2.2))
    _cheeks(c, 0, 36, 56, 12)
    _mouth(c, 0, 38, 13, mouth)
    c.restore()

def yengec(c, x, y, s=1.0, t=0.0, mouth=0.0, snap=0.0):
    """(x,y)=taban merkezi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 0, 130, .2)
    red = "#F2563C"; dk = "#D63F2A"
    for sx in (-1, 1):
        for i in range(3):
            ph = math.sin(t * 5 + i * 1.3 + (0 if sx < 0 else 2)) * 6
            curve(c, [(sx * 70, -38 - i * 6), (sx * (110 + i * 8), -46 - i * 8 + ph), (sx * (140 + i * 10), -20 + ph), (sx * (150 + i * 12), -2)], dk, 10)
    for sx in (-1, 1):
        sn = (0.18 + 0.45 * snap) * (1 if snap < .5 else 1)
        ph = math.sin(t * 2.4 + sx) * 0.1
        curve(c, [(sx * 74, -62), (sx * 112, -78), (sx * 130, -112), (sx * 134, -138 + ph * 20)], red, 17)
        cx_, cy_ = sx * 134, -152 + ph * 20
        for sg in (-1, 1):
            c.save(); c.translate(cx_, cy_); c.rotate(sg * sn + sx * 0.15); ball(c, 0, -14, 17, 30, red, "#FF9A86", dk); ell(c, 0, -34, 6, 7, mixc(red, "#FFFFFF", .3)); c.restore()
    ball(c, 0, -58, 104, 62, red, "#FF9A86", dk)
    ell(c, 0, -44, 70, 30, "#FF8C73", .5)
    for sx in (-1, 1):
        rrect(c, sx * 30 - 4, -126, 8, 46, 4, red)
        ell(c, sx * 30, -130, 15, 15, "#FFFFFF"); ell(c, sx * 30 + 1, -129, 8.5, 9.5, INK); ell(c, sx * 30 + 4, -133, 3, 3, "#FFFFFF")
    _cheeks(c, 0, -52, 62, 11)
    _mouth(c, 0, -58, 14, mouth)
    c.restore()

def deniz_yildizi(c, x, y, s=1.0, t=0.0, mouth=0.0, rot=0.0, color="#FF9B3D"):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot + 0.05 * math.sin(t * 1.6))
    pts = kit.star_pts(0, 0, 112, -math.pi / 2, 5, 0.5)
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); col(c, color); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(26); c.stroke()
    pts2 = kit.star_pts(-4, -6, 82, -math.pi / 2, 5, 0.5)
    c.new_path(); c.move_to(*pts2[0])
    for p in pts2[1:]: c.line_to(*p)
    c.close_path(); col(c, mixc(color, "#FFFFFF", .3), .55); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(18); c.stroke()
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        for u in (.45, .65, .82):
            ell(c, math.cos(a) * 110 * u, math.sin(a) * 110 * u, 4.5, 4.5, "#FFE08A")
    c.save(); c.rotate(-(rot + 0.05 * math.sin(t * 1.6)))
    _eyes(c, 0, -4, 17, 7.5, _blink(t, 1.4))
    _cheeks(c, 0, 14, 28, 7)
    _mouth(c, 0, 12, 9, mouth)
    c.restore(); c.restore()

def anasi(c, x, y, s=1.0, t=0.0, mouth=0.0, color="#F59CE0"):
    """(x,y)=kubbe merkezi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    pl = 1 + 0.06 * math.sin(t * 3)
    g = cairo.RadialGradient(0, 0, 20, 0, 0, 190)
    g.add_color_stop_rgba(0, 1, .75, .95, .45); g.add_color_stop_rgba(1, 1, .75, .95, 0)
    c.set_source(g); c.arc(0, 0, 190, 0, 6.29); c.fill()
    for i in range(7):
        a = -1 + i * 2 / 6; ph = t * 2.2 + i
        pts = [(a * 62, 30), (a * 70 + math.sin(ph) * 14, 90), (a * 62 - math.sin(ph) * 16, 150), (a * 68 + math.sin(ph + 1) * 14, 210)]
        curve(c, pts, mixc(color, "#FFFFFF", .25), 13 if i % 2 else 9, .75)
    c.save(); c.scale(1 / pl, pl)
    c.new_path(); c.move_to(-102, 36); c.curve_to(-110, -90, -50, -112, 0, -112); c.curve_to(50, -112, 110, -90, 102, 36)
    c.curve_to(60, 52, -60, 52, -102, 36); c.close_path()
    lin(c, 0, -112, 0, 52, [(0, mixc(color, "#FFFFFF", .5)), (1, color)]); c.fill_preserve(); col(c, mixc(color, "#B04A9A", .3), .9); c.set_line_width(4); c.stroke()
    for sx_, sy_, r in ((-46, -70, 11), (-20, -86, 8), (52, -62, 10), (30, -88, 6)):
        ell(c, sx_, sy_, r, r, "#FFFFFF", .55)
    c.restore()
    _eyes(c, 0, -26, 30, 10, _blink(t, 3.0))
    _cheeks(c, 0, -4, 52, 10)
    _mouth(c, 0, 0, 12, mouth)
    c.restore()
