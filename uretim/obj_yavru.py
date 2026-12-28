"""28 Aralik - Short "Bu yavru kimin?": anne-yavru ciftleri (tavuk-civciv, inek-buzagi, koyun-kuzu).
Hepsi on cepheden, yumusak sekilli, koyu kontur yok. Ayak hizasi (x, y), s=1 boy: civciv ~170, tavuk ~300, inek ~350, buzagi ~250, koyun ~300, kuzu ~230."""
import math
import cairocffi as cairo
from sinema import *
import kit
from kit import col, mixc

ORG = "#FF9F1C"


def tw(c, s, size):
    c.save(); c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]; c.restore(); return w


def fit_plate(c, s, x, y, size, k, color, maxw=560):
    """plate_text, ama yazi genisligi maxw'yi gecmez"""
    w = tw(c, s, size)
    if w > maxw:
        size = size * maxw / w
    plate_text(c, s, x, y, size, color, k)


def _eye(c, x, y, r, t, ph=0.0):
    if ((t + ph) % 3.7) < 0.12:
        curve(c, [(x - r, y), (x - r * .5, y + r * .7), (x + r * .5, y + r * .7), (x + r, y)], INK, 3.5); return
    ell(c, x, y, r, r * 1.12, INK)
    ell(c, x + r * .32, y - r * .38, r * .38, r * .42, "#FFFFFF")
    ell(c, x - r * .3, y + r * .4, r * .18, r * .18, "#FFFFFF", .9)


def _cheeks(c, x, y, gap, r=11, a=.55):
    ell(c, x - gap, y, r, r * .66, "#FF8FB1", a); ell(c, x + gap, y, r, r * .66, "#FF8FB1", a)


def _smile(c, x, y, w, mo, color="#8E2F52"):
    if mo > .05:
        ell(c, x, y + 4 + 3 * mo, w * .42, 3 + 11 * mo, color)
    else:
        curve(c, [(x - w / 2, y), (x - w / 4, y + w * .26), (x + w / 4, y + w * .26), (x + w / 2, y)], color, 3.5)


def _legs_bird(c, dxs, top):
    for dx in dxs:
        curve(c, [(dx, top), (dx, top * .6), (dx, top * .25), (dx, -3)], ORG, 8)
        for k in (-1, 0, 1):
            curve(c, [(dx, -3), (dx + k * 9, -1), (dx + k * 13, 2), (dx + k * 17, 3)], ORG, 5.5)


# ------------------------------------------------------------------ civciv
def civciv(c, x, y, s=1.0, t=0.0, mo=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 2, 76, .22)
    _legs_bird(c, (-22, 22), -42)
    fl = 0.14 * math.sin(t * 6.0)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 76, -90); c.rotate(sx * (0.38 + fl)); ball(c, 0, 0, 22, 38, "#FFC928", "#FFE680", "#E5A900"); c.restore()
    ball(c, 0, -90, 84, 78, "#FFDD3C", "#FFF6B0", "#F0B400")
    ell(c, 0, -66, 50, 36, "#FFF3B0", .75)
    for a_, h_ in ((-1, 22), (0, 32), (1, 22)):
        curve(c, [(a_ * 12, -160), (a_ * 20, -172), (a_ * 24, -(166 + h_)), (a_ * 34, -(172 + h_))], "#F2B600", 6)
    _eye(c, -28, -108, 10.5, t); _eye(c, 28, -108, 10.5, t, .4)
    _cheeks(c, 0, -90, 52, 12)
    if mo > .05:
        poly(c, [(-14, -98), (14, -98), (0, -84)], ORG)
        ell(c, 0, -84, 11, 4 + 7 * mo, "#B8403A")
        poly(c, [(-10, -82 + 6 * mo), (10, -82 + 6 * mo), (0, -72 + 8 * mo)], "#FFB347")
    else:
        poly(c, [(-14, -98), (14, -98), (0, -80)], ORG)
    c.restore()


# ------------------------------------------------------------------ tavuk
def tavuk(c, x, y, s=1.0, t=0.0, mo=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 2, 128, .22)
    _legs_bird(c, (-34, 34), -62)
    # kuyruk tuyleri (arkada)
    for k in (-2, -1, 0, 1, 2):
        c.save(); c.translate(k * 38, -214 + abs(k) * 12); c.rotate(k * 0.22)
        ball(c, 0, 0, 24, 48, ("#FFE8C8", "#FFD6A0", "#F7C58A", "#FFD6A0", "#FFE8C8")[k + 2]); c.restore()
    ball(c, 0, -122, 114, 102, "#FFF6E8", "#FFFFFF", "#EAD7BC")
    for sx in (-1, 1):
        c.save(); c.translate(sx * 100, -118); c.rotate(sx * 0.22 + 0.04 * math.sin(t * 3)); ball(c, 0, 0, 30, 64, "#F7E2C2", "#FFF2DE", "#E0C39A"); c.restore()
    for (dx, dy) in ((-34, -90), (0, -78), (34, -90), (-18, -50), (18, -50)):
        curve(c, [(dx - 14, dy), (dx - 6, dy + 10), (dx + 6, dy + 10), (dx + 14, dy)], "#EAD2B0", 4)
    ball(c, 0, -234, 62, 57, "#FFF6E8", "#FFFFFF", "#EAD7BC")
    for dx, r_, dy in ((-22, 18, 0), (0, 24, -8), (22, 18, 0)):
        ball(c, dx, -288 + dy, r_, r_, "#FF4D5E", "#FF8A96", "#D92E43")
    ball(c, 0, -196, 12, 20, "#FF4D5E", "#FF8A96", "#D92E43")
    _eye(c, -25, -246, 10.5, t, .2); _eye(c, 25, -246, 10.5, t, .6)
    _cheeks(c, 0, -226, 46, 12)
    if mo > .05:
        poly(c, [(-17, -234), (17, -234), (0, -220)], ORG)
        ell(c, 0, -220, 13, 4 + 8 * mo, "#B8403A")
        poly(c, [(-12, -218 + 6 * mo), (12, -218 + 6 * mo), (0, -206 + 8 * mo)], "#FFB347")
    else:
        poly(c, [(-17, -234), (17, -234), (0, -212)], ORG)
    c.restore()


# ------------------------------------------------------------------ inek / buzagi (ortak govde)
def _bovine(c, x, y, s, t, mo, big):
    """big=True inek, False buzagi"""
    k = 1.0 if big else 0.72
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 2, 150 * k, .22)
    # kuyruk
    sw = math.sin(t * 3) * 9
    curve(c, [(110 * k, -150 * k), (150 * k, -120 * k), (146 * k + sw, -84 * k), (140 * k + sw, -58 * k)], "#D8D3E4", 8 * k)
    ell(c, 140 * k + sw, -50 * k, 11 * k, 18 * k, "#4A4452")
    # bacaklar
    for dx in (-52 * k, 52 * k):
        rrect(c, dx - 24 * k, -76 * k, 48 * k, 76 * k, 18 * k, "#FFFFFF")
        rrect(c, dx - 24 * k, -22 * k, 48 * k, 22 * k, 10 * k, "#8E7A98")
    ball(c, 0, -138 * k, 130 * k, 114 * k, "#FFFFFF", "#FFFFFF", "#E6E0F0")
    pc = "#4A4452" if big else "#7A5238"
    ell(c, -70 * k, -166 * k, 40 * k, 50 * k, pc, .96); ell(c, 70 * k, -112 * k, 34 * k, 40 * k, pc, .96); ell(c, -22 * k, -86 * k, 26 * k, 20 * k, pc, .96)
    hy = -268 * k if big else -262 * k
    hr = 86 * k if big else 96 * k          # buzagi: orantili buyuk kafa
    hh = 78 * k if big else 86 * k
    for sx in (-1, 1):
        c.save(); c.translate(sx * (hr + 6 * k), hy - 20 * k); c.rotate(sx * 0.45)
        ball(c, 0, 0, 38 * k, 19 * k, "#FFFFFF", "#FFFFFF", "#E6E0F0"); ell(c, 0, 0, 24 * k, 10 * k, "#FFB6C8"); c.restore()
    if big:
        for sx in (-1, 1):
            c.save(); c.translate(sx * 46, hy - 70); c.rotate(sx * 0.3); ball(c, 0, 0, 14, 28, "#F7E3B0", "#FFF6D8", "#D9BE80"); c.restore()
    else:
        for sx in (-1, 1):
            ball(c, sx * 38 * k, hy - 74 * k, 11, 12, "#F7E3B0", "#FFF6D8", "#D9BE80")
    ball(c, 0, hy, hr, hh, "#FFFFFF", "#FFFFFF", "#E6E0F0")
    ell(c, -hr * .66, hy - hh * .66, 24 * k, 22 * k, pc, .96)
    ey = hy - hh * .1; eg = 33 * k if big else 36 * k
    er = 11.5 if big else 13.5
    _eye(c, -eg, ey, er, t, .1); _eye(c, eg, ey, er, t, .5)
    my = hy + hh * .36
    ball(c, 0, my, 56 * k, 38 * k, "#FFB6C8", "#FFD6E0", "#F08FAA")
    ell(c, -18 * k, my - 6 * k, 7 * k, 9 * k, "#C86B86"); ell(c, 18 * k, my - 6 * k, 7 * k, 9 * k, "#C86B86")
    _smile(c, 0, my + 14 * k, 34 * k, mo, "#A8324F")
    _cheeks(c, 0, hy + hh * .12, hr * .78, 12 * k, .5)
    c.restore()


def inek(c, x, y, s=1.0, t=0.0, mo=0.0):
    _bovine(c, x, y, s, t, mo, True)


def buzagi(c, x, y, s=1.0, t=0.0, mo=0.0):
    _bovine(c, x, y, s, t, mo, False)


# ------------------------------------------------------------------ koyun / kuzu
WOOL, WOOL_L, WOOL_D = "#FFF8EE", "#FFFFFF", "#EADCC8"
FACE, FACE_L, FACE_D = "#F4CBB2", "#FFE6D6", "#DDA98E"


def _ovine(c, x, y, s, t, mo, big):
    k = 1.0 if big else 0.76
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 2, 130 * k, .22)
    for dx in (-40 * k, 40 * k):
        rrect(c, dx - 14 * k, -66 * k, 28 * k, 66 * k, 11 * k, "#8A6F7E")
        rrect(c, dx - 14 * k, -16 * k, 28 * k, 16 * k, 8 * k, "#6E5666")
    puffs = [(-96, -112, 50), (96, -112, 50), (-72, -176, 52), (72, -176, 52), (0, -196, 58), (-78, -58, 46), (78, -58, 46), (0, -66, 58)]
    for dx, dy, r_ in puffs:
        ball(c, dx * k, dy * k, r_ * k, r_ * k, WOOL, WOOL_L, WOOL_D)
    ball(c, 0, -122 * k, 104 * k, 92 * k, WOOL, WOOL_L, WOOL_D)
    hy = -208 * k if big else -204 * k
    hw, hh = 54 * k, 60 * k
    if not big:
        hw, hh = 60 * k, 62 * k
    for sx in (-1, 1):
        c.save(); c.translate(sx * (hw + 8 * k), hy + 2 * k); c.rotate(sx * 0.62)
        ball(c, 0, 0, 30 * k, 15 * k, FACE, FACE_L, FACE_D); ell(c, 0, 0, 18 * k, 7 * k, "#FFB6C8"); c.restore()
    ball(c, 0, hy, hw, hh, FACE, FACE_L, FACE_D)
    for dx, dy, r_ in ((-26, -52, 24), (0, -64, 28), (26, -52, 24)):
        ball(c, dx * k, hy + dy * k, r_ * k, r_ * k, WOOL, WOOL_L, WOOL_D)
    er = 10 if big else 12
    _eye(c, -21 * k, hy - 8 * k, er, t, .3); _eye(c, 21 * k, hy - 8 * k, er, t, .8)
    ell(c, 0, hy + 14 * k, 9 * k, 6.5 * k, "#B56A77")
    _smile(c, 0, hy + 24 * k, 26 * k, mo, "#A8324F")
    _cheeks(c, 0, hy + 14 * k, 38 * k, 10 * k, .6)
    c.restore()


def koyun(c, x, y, s=1.0, t=0.0, mo=0.0):
    _ovine(c, x, y, s, t, mo, True)


def kuzu(c, x, y, s=1.0, t=0.0, mo=0.0):
    _ovine(c, x, y, s, t, mo, False)


ADULT = {"tavuk": tavuk, "inek": inek, "koyun": koyun}
BABY = {"civciv": civciv, "buzagi": buzagi, "kuzu": kuzu}
NAME = {"tavuk": "Tavuk", "inek": "İnek", "koyun": "Koyun", "civciv": "Civciv", "buzagi": "Buzağı", "kuzu": "Kuzu"}
# karta sigdirma: (olcek, ayak kaymasi) r=145 kart icin
BABY_FIT = {"civciv": (1.12, 92), "buzagi": (0.78, 112), "kuzu": (0.86, 108)}
ADULT_H = {"tavuk": 300, "inek": 350, "koyun": 300}
BABY_H = {"civciv": 175, "buzagi": 270, "kuzu": 250}
