"""Bahce bocekleri ve bahce nesneleri (27 Aralik, A1 'Bahcedeki Bocekler'). Ozgun, yumusak, sevimli cizimler."""
import math, random
from sinema import *
from hayvan import _eyes, _cheeks, _mouth, _blink, _clip_ell
import kit

DARK = "#2B2338"


def _oeye(c, x, y, r, look=0.0, blink=False):
    """koyu yuz uzerinde beyaz gozler"""
    if blink:
        curve(c, [(x - r, y), (x - r * .5, y + r * .7), (x + r * .5, y + r * .7), (x + r, y)], "#FFFFFF", 3.2); return
    ell(c, x, y, r, r * 1.1, "#FFFFFF")
    ell(c, x + look * r * .3, y + r * .1, r * .58, r * .7, INK)
    ell(c, x + look * r * .3 + r * .2, y - r * .15, r * .2, r * .22, "#FFFFFF")


# ------------------------------------------------------------------ KELEBEK
def kelebek(c, x, y, s=1.0, t=0.0, color="#FF8FC0", dot="#FFFFFF", flap=1.0, mouth=0.0, rot=0.0, ph=0.0):
    """(x,y)=govde merkezi; flap 0=acik durur, 1=kanat cirpar"""
    fl = 1.0 - 0.62 * flap * (0.5 + 0.5 * math.sin(t * 10 + ph))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    light = mixc(color, "#FFFFFF", 0.38); deep = mixc(color, "#6A2A8A", 0.28)
    for sx in (-1, 1):
        c.save(); c.scale(sx, 1)
        c.save(); c.translate(46 * fl, 40); c.rotate(-0.35 * fl)
        ball(c, 0, 0, 36 * fl + 3, 30, light, "#FFFFFF", deep); ell(c, 4 * fl, 2, 9 * fl + 1, 9, dot, .9); c.restore()
        c.save(); c.translate(52 * fl, -30); c.rotate(0.5 * fl)
        ball(c, 0, 0, 52 * fl + 3, 42, color, light, deep)
        ell(c, 12 * fl, -6, 12 * fl + 1, 12, dot, .9); ell(c, -22 * fl, 10, 6 * fl + 1, 6, dot, .8); c.restore()
        c.restore()
    ball(c, 0, 6, 11, 44, "#7A4E8E", "#A87BC0", "#503062")
    for k in range(3):
        ell(c, 0, -14 + k * 18, 11, 3.2, "#C9A3DD", .7)
    ball(c, 0, -46, 22, 21, "#FFE2C0", "#FFF3E2", "#F2C99A")
    _eyes(c, 0, -48, 9, 6, _blink(t, ph)); _cheeks(c, 0, -40, 14, 5.5); _mouth(c, 0, -37, 6, mouth)
    for sx in (-1, 1):
        curve(c, [(sx * 8, -62), (sx * 14, -78), (sx * 22, -90), (sx * 30, -92)], "#503062", 3)
        ell(c, sx * 31, -93, 4.5, 4.5, "#FFC83D")
    c.restore()


# ------------------------------------------------------------------ UGUR BOCEGI
SPOTS = [(-34, -6), (34, -6), (-44, 26), (44, 26), (-22, 46), (22, 46), (0, 12)]

def ugur(c, x, y, s=1.0, t=0.0, mouth=0.0, nspots=7, spot_k=None, walk=None, rot=0.0, flap=0.0):
    """ustten gorunus, basi yukari; (x,y)=govde merkezi. spot_k: her benek icin 0..1 olcek"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for sx in (-1, 1):
        for i, ly in enumerate((-8, 20, 46)):
            dx = math.sin((walk or 0) + i * 2.1 + (0 if sx < 0 else math.pi)) * 6 if walk is not None else 0
            curve(c, [(sx * 56, ly), (sx * 70 + dx, ly - 2), (sx * 80 + dx, ly + 4), (sx * 88 + dx, ly + 14)], DARK, 6)
    if flap > 0:   # ust kabuklar acilir, alttan ince kanat gorunur
        o = flap
        ball(c, 0, 24, 54, 52, "#E9F4FF", "#FFFFFF", "#BCD9F2")
        for sx in (-1, 1):
            c.save(); c.translate(sx * 8, -26); c.rotate(sx * 0.9 * o)
            ball(c, sx * 36, 40, 38, 58, "#E8283C", "#FF7B87", "#B01A2E"); c.restore()
    else:
        ball(c, 0, 18, 72, 66, "#E8283C", "#FF7B87", "#B01A2E")
        curve(c, [(0, -44), (0, -10), (0, 40), (0, 84)], DARK, 4)
        for i, (px, py) in enumerate(SPOTS):
            k = spot_k[i] if spot_k else (1.0 if i < nspots else 0.0)
            if k > 0.03:
                ell(c, px, py, 11 * k, 11 * k, DARK); ell(c, px - 3 * k, py - 3 * k, 3 * k, 3 * k, "#FFFFFF", .35)
        ell(c, -34, -14, 7, 16, "#FFFFFF", .30)
    for sx in (-1, 1):
        curve(c, [(sx * 12, -80), (sx * 18, -98), (sx * 26, -108), (sx * 36, -110)], DARK, 3.5)
        ell(c, sx * 37, -111, 4.5, 4.5, DARK)
    ball(c, 0, -62, 36, 28, DARK, "#4A3F66", "#1C1628")
    blink = _blink(t, 1.1)
    _oeye(c, -14, -66, 8.5, 0, blink); _oeye(c, 14, -66, 8.5, 0, blink)
    ell(c, -26, -52, 6, 3.6, "#FF8FB0", .55); ell(c, 26, -52, 6, 3.6, "#FF8FB0", .55)
    if mouth > 0.08:
        ell(c, 0, -50, 6, 3 + 5 * mouth, "#FF8FB0")
    else:
        curve(c, [(-7, -52), (-3, -47), (3, -47), (7, -52)], "#FFC9D6", 3)
    c.restore()


# ------------------------------------------------------------------ ARI
def ari(c, x, y, s=1.0, t=0.0, mouth=0.0, flip=False, buzz=1.0, rot=0.0, ph=0.0):
    """yandan gorunus, sag'a bakar; (x,y)=govde merkezi"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    for k, (wx, wr) in enumerate(((-14, -0.45), (6, -0.1))):
        a = wr + 0.38 * math.sin(t * 38 + k * 1.7 + ph) * buzz
        c.save(); c.translate(wx, -36); c.rotate(a)
        ball(c, 0, -34, 22, 44, "#D6F1FF", "#FFFFFF", "#9FD3F2"); c.restore()
    # kuyruk ucu ve govde
    ball(c, -78, 6, 11, 9, "#3A2E2E")
    ball(c, -8, 0, 66, 48, "#FFD23B", "#FFF08A", "#F2A915")
    _clip_ell(c, -8, 0, 66, 48)
    for bx in (-44, -14, 16):
        rrect(c, bx, -56, 17, 112, 0, "#3A2E2E")
    c.restore()
    ell(c, -30, -22, 14, 7, "#FFFFFF", .30)
    for lx in (-30, -4, 22):
        curve(c, [(lx, 40), (lx - 2, 52), (lx + 2, 60), (lx - 2, 64)], "#3A2E2E", 4)
    ball(c, 54, -6, 34, 32, "#FFC94A", "#FFE88A", "#F0A21C")
    _eyes(c, 56, -10, 11, 7.5, _blink(t, ph + .5)); _cheeks(c, 56, 4, 22, 8); _mouth(c, 58, 7, 9, mouth)
    for sx in (0, 1):
        curve(c, [(46 + sx * 20, -34), (48 + sx * 26, -54), (56 + sx * 30, -66), (68 + sx * 30, -68)], "#3A2E2E", 3.5)
        ell(c, 69 + sx * 30, -68, 4.5, 4.5, "#3A2E2E")
    c.restore()


# ------------------------------------------------------------------ KARINCA
def karinca(c, x, y, s=1.0, t=0.0, mouth=0.0, flip=False, walk=None, carry=None, ph=0.0):
    """yandan gorunus, sag'a bakar; (x,y)=yere basis. carry(c): basin ustunde tasinan sey (yerel koordinat)"""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    shadow(c, 0, 0, 78, .18)
    body = "#8A3F2E"; hi = "#C06A50"; dk = "#5E2A1E"
    # bacaklar (arkadakiler once)
    for i, lx in enumerate((-30, -4, 22)):
        for k in (0, 1):
            p = (walk or 0) + i * 2.1 + k * math.pi
            dx = math.sin(p) * 10 if walk is not None else (k - .5) * 8
            up = max(0, math.cos(p)) * 7 if walk is not None else 0
            hx = lx + (k - .5) * 6
            curve(c, [(hx, -42), (hx + 10 + dx * .4, -62), (hx + 16 + dx, -26 - up), (hx + 14 + dx, -2 - up)], dk if k == 0 else body, 5)
    ball(c, -58, -50, 40, 33, body, hi, dk)
    ball(c, -12, -54, 26, 22, body, hi, dk)
    ball(c, 36, -62, 31, 29, body, hi, dk)
    ell(c, -66, -64, 14, 7, "#FFFFFF", .22)
    for sx in (0, 1):
        curve(c, [(40 + sx * 10, -88), (42 + sx * 18, -110), (50 + sx * 24, -124), (62 + sx * 24, -126)], dk, 3.5)
        ell(c, 63 + sx * 24, -126, 4.5, 4.5, dk)
    bl = _blink(t, ph + 2.0)
    _oeye(c, 28, -68, 8.5, .4, bl); _oeye(c, 50, -68, 8.5, .4, bl)
    ell(c, 24, -52, 6, 3.6, "#FF9CB8", .6); ell(c, 54, -52, 6, 3.6, "#FF9CB8", .6)
    if mouth > .08:
        ell(c, 40, -50, 7, 3 + 5 * mouth, "#FF8FB0")
    else:
        curve(c, [(33, -53), (37, -47), (45, -47), (49, -53)], "#FFC9D6", 3)
    if carry:
        carry(c)
    c.restore()


# ------------------------------------------------------------------ SALYANGOZ
def salyangoz(c, x, y, s=1.0, t=0.0, mouth=0.0, flip=False, move=1.0, shell="#F2A354"):
    """yandan gorunus, sag'a bakar; (x,y)=yere basis"""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    skin = "#EBDC98"; sk2 = "#C9B66A"
    sw = math.sin(t * 2.0) * 3 * move
    ball(c, -8, -16, 138, 19, skin, "#FFF3C0", sk2)
    ball(c, -118, -12, 24, 10, sk2)
    ball(c, 84, -42 + sw * .3, 38, 32, skin, "#FFF3C0", sk2)
    ball(c, 100, -72 + sw, 32, 40, skin, "#FFF3C0", sk2)
    # kabuk
    cx, cy = -34, -84
    ball(c, cx, cy, 68, 66, shell, mixc(shell, "#FFFFFF", .55), "#C4722F")
    pts = []
    for i in range(0, 120):
        th = i / 119 * 4.3 * math.pi; r = 4 + th * (54 / (4.3 * math.pi))
        pts.append((cx + math.cos(th - .6) * r, cy + math.sin(th - .6) * r * .97))
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    col(c, "#B8651F", .9); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    ell(c, cx - 26, cy - 34, 12, 8, "#FFFFFF", .45)
    # goz sapi
    for k, dx in enumerate((92, 114)):
        a = sw * .6 * (1 if k else -1)
        curve(c, [(dx, -98 + sw), (dx + 2, -118), (dx + 6 + a, -134), (dx + 8 + a, -146)], skin, 6)
        _oeye(c, dx + 9 + a, -152, 10.5, .3, _blink(t, k * .3 + .8))
        ell(c, dx + 9 + a, -152, 10.5, 11.5, "#FFFFFF", 0);
    ell(c, 112, -62 + sw, 9, 5.5, "#FF9CB8", .6)
    _mouth(c, 108, -56 + sw, 9, mouth)
    c.restore()


# ------------------------------------------------------------------ nesneler
def buyutec(c, x, y, r=80, rot=0.7, k=1.0, glass_a=.28):
    """lens merkezi (x,y); sap yerel +y yonunde (rot ile dondurulur)"""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    rrect(c, -9, r - 8, 18, r * 1.15, 9, "#9A6430", 1, "#5E3A1C", 3)
    ell(c, 0, 0, r, r, "#D8F1FF", glass_a)
    col(c, "#F2B632"); c.set_line_width(max(8, r * .16)); c.new_sub_path(); c.arc(0, 0, r, 0, 6.29); c.stroke()
    col(c, "#B9801A", .55); c.set_line_width(2.5); c.new_sub_path(); c.arc(0, 0, r + r * .08, 0, 6.29); c.stroke()
    col(c, "#FFFFFF", .75); c.set_line_width(max(4, r * .07)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.arc(0, 0, r * .72, 3.5, 4.4); c.stroke()
    c.restore()


def yaprak(c, x, y, L, Wd, rot=0.0, c1="#86D95C", c2="#3FA34A", vein="#2E8A3E"):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.new_path(); c.move_to(0, 0); c.curve_to(L * .25, -Wd * 1.05, L * .75, -Wd * .85, L, 0)
    c.curve_to(L * .75, Wd * .85, L * .25, Wd * 1.05, 0, 0); c.close_path()
    g = cairo.LinearGradient(0, -Wd, 0, Wd); g.add_color_stop_rgb(0, *rgb(c1)); g.add_color_stop_rgb(1, *rgb(c2))
    c.set_source(g); c.fill_preserve(); col(c, vein, .45); c.set_line_width(3); c.stroke()
    curve(c, [(0, 0), (L * .3, -3), (L * .7, 3), (L, 0)], vein, max(3, Wd * .06), .65)
    for k in range(1, 6):
        u = k / 6.4; px = L * u
        for sg in (-1, 1):
            curve(c, [(px, 0), (px + L * .05, sg * Wd * .25), (px + L * .1, sg * Wd * .45 * (1 - u * .6)), (px + L * .16, sg * Wd * .6 * (1 - u * .7))], vein, 2.5, .38)
    c.restore()


def damla(c, x, y, r, a=.85):
    ell(c, x, y, r, r * 1.05, "#CFEFFF", a * .55, "#FFFFFF", 2)
    ell(c, x - r * .3, y - r * .3, r * .3, r * .24, "#FFFFFF", a)


def cicek_buyuk(c, x, y, r, petal="#FF7BAC", centre="#FFC928", t=0.0, n=8, stem=0, ph=0.0):
    """buyuk cicek; (x,y)=merkez; stem>0 ise asagi dogru sap"""
    sw = math.sin(t * 1.4 + ph) * 4
    if stem:
        curve(c, [(x, y), (x - 8, y + stem * .3), (x + 10 + sw, y + stem * .7), (x + sw, y + stem)], "#3FA34A", max(8, r * .16))
        yaprak(c, x + 4 + sw * .5, y + stem * .62, r * 1.1, r * .32, 0.5, "#86D95C", "#3FA34A")
    for k in range(n):
        a = k * 2 * math.pi / n + sw * .01
        c.save(); c.translate(x, y); c.rotate(a)
        ball(c, r * .62, 0, r * .46, r * .27, petal, mixc(petal, "#FFFFFF", .5), mixc(petal, "#8A2A5A", .22)); c.restore()
    ball(c, x, y, r * .36, r * .36, centre, "#FFF3A0", "#E0A010")
    for k in range(7):
        a = k * 2.4; ell(c, x + math.cos(a) * r * .18, y + math.sin(a) * r * .18 * (k % 3 + 1) / 2, r * .03, r * .03, "#C98A10", .8)


def petek(c, x, y, r, rows=3, cols=4, honey=None, a=1.0):
    """altigen bal peteği; honey: dolu hucre sayisi (None=hepsi bos)"""
    n = 0
    for i in range(rows):
        for j in range(cols):
            cx = x + j * r * 1.75 + (r * .875 if i % 2 else 0); cy = y + i * r * 1.52
            pts = [(cx + math.cos(math.pi / 6 + k * math.pi / 3) * r, cy + math.sin(math.pi / 6 + k * math.pi / 3) * r) for k in range(6)]
            full = honey is not None and n < honey
            poly(c, pts, "#FFB817" if full else "#F5D58A", a, "#C98A10", 4)
            if full:
                ell(c, cx - r * .25, cy - r * .3, r * .28, r * .16, "#FFE08A", .8)
            n += 1


def bal_kavanozu(c, x, y, s=1.0, fill=1.0, t=0.0):
    """(x,y)=taban ortasi; yukseklik ~150*s"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 2, 70, 12, "#000000", .12)
    rrect(c, -60, -140, 120, 140, 32, "#FFFFFF", .55, "#B9D9EE", 4)
    top = -128 + (1 - clamp(fill)) * 112
    c.save()
    rrect(c, -56, top, 112, -top - 4, 26, "#FFB817", 1)
    ell(c, 0, top + 2, 52, 7, "#FFD35A")
    c.restore()
    rrect(c, -50, -162, 100, 28, 10, "#E8553D", 1, "#B83A28", 3)
    rrect(c, -44, -96, 88, 50, 12, "#FFF6DA", 1, "#D9B45A", 3)
    ell(c, 0, -71, 8, 8, "#FFB817")
    c.restore()


def kovan(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 100, 14, "#000000", .13)
    for i, (w, yy, cc) in enumerate(((84, -34, "#E7A93A"), (92, -72, "#F6C75A"), (84, -110, "#E7A93A"), (70, -146, "#F6C75A"), (50, -176, "#E7A93A"))):
        rrect(c, -w, yy - 18, w * 2, 40, 18, cc, 1, "#A8701C", 4)
    ell(c, 0, -34, 22, 16, "#4A2E14"); rrect(c, -20, -34, 40, 6, 3, "#FFE08A", .0)
    ell(c, 0, -190, 18, 10, "#8A5A22")
    c.restore()


def yuva(c, x, y, s=1.0):
    """karinca yuvasi: toprak tepecigi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 130, 14, "#000000", .13)
    c.new_path(); c.move_to(-130, 0); c.curve_to(-100, -60, -50, -100, 0, -100); c.curve_to(50, -100, 100, -60, 130, 0); c.close_path()
    g = cairo.LinearGradient(0, -100, 0, 0); g.add_color_stop_rgb(0, *rgb("#C58F55")); g.add_color_stop_rgb(1, *rgb("#8A5A2E"))
    c.set_source(g); c.fill_preserve(); col(c, "#6A4220", .7); c.set_line_width(4); c.stroke()
    ell(c, 0, -26, 26, 22, "#4A2E14")
    for px, py, r in ((-70, -22, 7), (62, -30, 6), (-30, -66, 5), (40, -64, 7), (90, -12, 5)):
        ell(c, px, py, r, r * .8, "#A87040")
    c.restore()


def kirinti(c, x, y, s=1.0, rot=0.0):
    """kurabiye kirintisi (karincalarin tasidigi)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.move_to(-46, 10); c.curve_to(-50, -30, -10, -44, 24, -34); c.curve_to(52, -28, 56, 8, 40, 20); c.curve_to(10, 30, -30, 30, -46, 10); c.close_path()
    col(c, "#C58F55"); c.fill_preserve(); col(c, "#7A4E24"); c.set_line_width(3.5); c.stroke()
    for cx_, cy_ in ((-18, -8), (14, -16), (24, 6), (-4, 10)):
        ell(c, cx_, cy_, 5, 4.2, "#4A2A12")
    c.restore()


def yaprak_parca(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.move_to(-50, 0); c.curve_to(-26, -34, 22, -34, 50, 0); c.curve_to(22, 24, -26, 24, -50, 0); c.close_path()
    col(c, "#5CC85A"); c.fill_preserve(); col(c, "#2E8A3E"); c.set_line_width(3); c.stroke()
    curve(c, [(-46, 0), (-16, -2), (16, 2), (46, 0)], "#2E8A3E", 3, .7)
    c.restore()
