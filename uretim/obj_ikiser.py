"""29 Aralik - Ikiser Ikiser Sayalim: nesneler (kelebek, bisiklet, ordek, balon, nilufer, merdiven) ve arka planlar.
Baska dosyalari degistirmez."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
import cairocffi as cairo
from ortak import *

RB = ["#FF4D6D", "#FF9F1C", "#F5C400", "#2EC27E", "#2E9BFF", "#9B5DE5"]
NUMW = {2: "iki", 4: "dört", 6: "altı", 8: "sekiz", 10: "on"}
BAL = {"k": "#E8283C", "m": "#2E8BFF", "s": "#FFC928"}


# ------------------------------------------------------------------ yardimcilar
def wt(x, i, words, tail=0.94):
    """i. cumlenin kelime baslangic zamanlari (harf sayisina gore kaba dagilim)"""
    wts = [len(w) + 1.6 for w in words]; tot = sum(wts); acc = 0.0; out = []
    d = x.cues.lens[i]
    for w in wts:
        out.append(x.at(i) + 0.05 + d * tail * acc / tot); acc += w
    return out


def rozet(c, x, y, n, k=1.0, color="#E0457B", r=34, size=46):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 3, 6, r, r, "#000000", 0.2); ell(c, 0, 0, r, r, color, 1, "#FFFFFF", 5)
    sz = size if len(str(n)) == 1 else size * 0.78
    text(c, str(n), 0, sz * 0.37, sz, "#FFFFFF"); c.restore()


def halka(c, x, y, rx, ry, t, k=1.0, color="#FFB800", lw=6):
    """donen kesikli vurgu halkasi"""
    if k <= 0.03: return
    pulse = 1 + 0.05 * math.sin(t * 8)
    c.save(); c.translate(x, y); c.scale(k * pulse, k * pulse)
    ell(c, 0, 0, rx * 1.1, ry * 1.1, "#FFF3A0", 0.13)
    c.save(); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 6.2832); c.restore()
    col(c, color, 0.95); c.set_line_width(lw); c.set_dash([14, 9], t * 22); c.stroke(); c.set_dash([])
    c.restore()


def cift(c, x, y, r, k=1.0, color="#FF6B8B"):
    """iki nokta ve kapsul (bir cift)"""
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -2.5 * r, -1.45 * r, 5 * r, 2.9 * r, 1.45 * r, "#FFFFFF", 0.92, color, 3)
    for sx in (-1, 1):
        ball(c, sx * 1.12 * r, 0, r, r, color)
        ell(c, sx * 1.12 * r - r * 0.3, -r * 0.35, r * 0.28, r * 0.17, "#FFFFFF", 0.7)
    c.restore()


def hayalet(c, x, y, r, t, k=1.0, color="#7A55C8"):
    """? isaretli kesikli daire"""
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 0, 0, r, r, "#FFFFFF", 0.35)
    c.set_dash([12, 9]); c.set_line_width(6); col(c, color, 0.95)
    c.new_sub_path(); c.arc(0, 0, r, t * 0.4, t * 0.4 + 6.283); c.stroke(); c.set_dash([])
    text(c, "?", 0, r * 0.42 + 5 * math.sin(t * 5), r * 1.15, color)
    c.restore()


# ------------------------------------------------------------------ kelebek
def kelebek(c, x, y, s=1.0, t=0.0, c1="#FF8FC0", c2="#FFD1E6", flap=False, k=1.0, glow=0.0):
    """iki kanatli kelebek; her yanda tek buyuk kanat (iki lob birlesik)"""
    if k <= 0.03: return
    fl = (0.62 + 0.38 * abs(math.sin(t * 7 + x * 0.02))) if flap else 1.0
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    if glow > 0.02: ell(c, 0, 0, 130, 100, "#FFF3A0", 0.45 * glow)
    for sx in (-1, 1):
        c.save(); c.scale(sx * fl, 1)
        ball(c, 40, -24, 42, 35, c1); ball(c, 31, 24, 29, 25, c1)
        ball(c, 31, 26, 20, 17, c2); ball(c, 42, -26, 26, 21, c2)
        ell(c, 44, -26, 10, 8, "#FFFFFF", 0.85); ell(c, 32, 28, 7, 6, "#FFFFFF", 0.8)
        c.restore()
    ell(c, 0, 2, 8, 36, INK); ell(c, 0, -38, 11, 11, INK)
    ell(c, -3.5, -40, 2.6, 3, "#FFFFFF"); ell(c, 3.5, -40, 2.6, 3, "#FFFFFF")
    curve(c, [(-3, -46), (-8, -60), (-14, -66), (-18, -66)], INK, 3); curve(c, [(3, -46), (8, -60), (14, -66), (18, -66)], INK, 3)
    ell(c, -18, -66, 3.5, 3.5, INK); ell(c, 18, -66, 3.5, 3.5, INK)
    c.restore()


# ------------------------------------------------------------------ bisiklet
def bisiklet(c, x, y, s=1.0, t=0.0, color="#FF4D6D", k=1.0, roll=0.0, glow=0.0):
    """ayaklar (x,y); iki tekerlek. roll>0: tekerlekler doner"""
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    shadow(c, 0, 0, 125, 0.2)
    wr = 44
    A, B = (-62, -wr), (62, -wr); P = (0, -wr); S = (-24, -104); Hd = (40, -100)
    for wx, wy in (A, B):
        if glow > 0.02: ell(c, wx, wy, wr * 1.35, wr * 1.35, "#FFF3A0", 0.5 * glow)
        col(c, "#3A2E4F"); c.set_line_width(9); c.new_sub_path(); c.arc(wx, wy, wr, 0, 6.2832); c.stroke()
        col(c, "#FFFFFF", 0.9); c.set_line_width(2.5)
        for i in range(8):
            a = t * roll * 3 + i * math.pi / 4
            c.move_to(wx, wy); c.line_to(wx + math.cos(a) * (wr - 5), wy + math.sin(a) * (wr - 5)); c.stroke()
        ell(c, wx, wy, 8, 8, color)
    col(c, color); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(*A); c.line_to(*P); c.line_to(*S); c.line_to(*A); c.stroke()
    c.new_path(); c.move_to(*S); c.line_to(*Hd); c.line_to(*P); c.stroke()
    c.new_path(); c.move_to(*Hd); c.line_to(*B); c.stroke()
    c.new_path(); c.move_to(*Hd); c.line_to(34, -128); c.line_to(58, -132); c.stroke()
    rrect(c, -46, -122, 44, 13, 6, "#3A2E4F")
    col(c, "#3A2E4F"); c.set_line_width(6); c.new_path(); c.move_to(-24, -104); c.line_to(-24, -112); c.stroke()
    ell(c, 60, -135, 9, 6, "#FFE066")
    c.restore()


# ------------------------------------------------------------------ ordek
def ordek(c, x, y, s=1.0, t=0.0, k=1.0, flip=False, mouth=0.0, ayak=True, glow=0.0, body="#FFD84A", ph=0.0):
    """ayaklar (x,y); ayak=False: suda yuzer (alt yarisi su altinda)"""
    if k <= 0.03: return
    bob = math.sin(t * 3 + ph) * (2.5 if not ayak else 1.2)
    c.save(); c.translate(x, y); c.scale((-s if flip else s) * k, s * k)
    if glow > 0.02: ell(c, 0, -50, 82, 70, "#FFF3A0", 0.45 * glow)
    if ayak:
        shadow(c, 0, 0, 70, 0.2)
        for fx in (-14, 18):
            rrect(c, fx - 3.5, -30, 7, 26, 3, "#FF9F1C")
            ell(c, fx + 5, -5, 17, 7, "#FF9F1C", 1, "#E37B0C", 2)
    dk = mixc(body, "#FF9F1C", 0.28)
    poly(c, [(-40, -62 + bob), (-68, -82 + bob), (-48, -42 + bob)], dk)
    ball(c, 0, -52 + bob, 47, 38, body)
    ball(c, -8, -50 + bob, 25, 16, dk)
    ball(c, 30, -94 + bob, 28, 27, body)
    ell(c, 44, -84 + bob, 8, 5, "#FF9DBA", 0.55)
    op = clamp(mouth)
    poly(c, [(50, -96 + bob), (76, -90 + bob - 4 * op), (50, -86 + bob)], "#FF9F1C", 1, "#E37B0C", 2)
    if op > 0.2: poly(c, [(50, -86 + bob), (72, -86 + bob + 6 * op), (50, -82 + bob + 4 * op)], "#E37B0C")
    ell(c, 38, -102 + bob, 4.8, 5.8, INK); ell(c, 39.5, -104 + bob, 1.8, 2, "#FFFFFF")
    if not ayak:
        c.restore(); return
    c.restore()


def su_halka(c, x, y, rx, t, ph=0.0, a=0.5):
    """ordegin etrafinda su halkalari"""
    for j in range(2):
        u = (t * 0.6 + ph + j * 0.5) % 1
        c.save(); c.translate(x, y); c.scale(1, 0.28); c.new_sub_path(); c.arc(0, 0, rx * (0.7 + 0.6 * u), 0, 6.2832); c.restore()
        col(c, "#FFFFFF", a * (1 - u)); c.set_line_width(3); c.stroke()


# ------------------------------------------------------------------ balon
def balon2(c, x, y, r, color, t=0.0, k=1.0, string=True, sway=1.0, glow=0.0):
    if k <= 0.03: return
    c.save(); c.translate(x, y + 5 * math.sin(t * 1.8 + x * 0.013) * sway); c.rotate(math.sin(t * 1.5 + x * 0.02) * 0.04 * sway); c.scale(k, k)
    if glow > 0.02: ell(c, 0, 0, r * 1.7, r * 1.8, "#FFF3A0", 0.5 * glow)
    if string:
        col(c, "#6D6A86"); c.set_line_width(3); c.new_path(); c.move_to(0, r * 1.3)
        c.curve_to(-14, r * 1.3 + 40, 14, r * 1.3 + 80, 0, r * 1.3 + 130); c.stroke()
    ball(c, 0, 0, r, r * 1.22, color)
    poly(c, [(0, r * 1.2), (-9, r * 1.4), (9, r * 1.4)], mixc(color, "#000000", 0.2))
    ell(c, -r * 0.36, -r * 0.46, r * 0.17, r * 0.3, "#FFFFFF", 0.55)
    c.restore()


# ------------------------------------------------------------------ nilufer
def nilufer(c, x, y, r, t=0.0, k=1.0, color="#4FC27A", num=None, ncol="#FFFFFF", glow=0.0, flower=False):
    if k <= 0.03: return
    c.save(); c.translate(x, y + 2 * math.sin(t * 1.7 + x * 0.02)); c.scale(k, k)
    ell(c, 4, 10, r * 1.04, r * 0.4, "#1C6F98", 0.30)
    if glow > 0.02: ell(c, 0, 0, r * 1.5, r * 0.8, "#FFF3A0", 0.55 * glow)
    ell(c, 0, 0, r, r * 0.42, color, 1, mixc(color, "#000000", 0.25), 3)
    ell(c, -r * 0.18, -r * 0.1, r * 0.6, r * 0.2, mixc(color, "#FFFFFF", 0.25), 0.8)
    if flower:
        for a in range(5):
            ang = a * 1.2566
            ell(c, r * 0.55 + math.cos(ang) * 10, -r * 0.1 + math.sin(ang) * 6, 9, 6, "#FF9DBA")
        ell(c, r * 0.55, -r * 0.1, 6, 4, "#FFE066")
    if num is not None:
        text(c, str(num), 0, r * 0.17, r * 0.78, ncol, "#1F7A52", 3)
    c.restore()


# ------------------------------------------------------------------ merdiven
def merdiven(c, x0, ybase, sw, sh, n, t, dim=None, glow=None, nums=None, numcol=None):
    """n basamakli gokkusagi merdiveni. basamak i: x=[x0+(i-1)sw, x0+i*sw], ust = ybase - i*sh
    dim: {i: 0..1} soluk (atlanan), glow: {i: 0..1} parlak, nums: {i: k} rozet"""
    for i in range(1, n + 1):
        xx = x0 + (i - 1) * sw; top = ybase - i * sh; cl = RB[(i - 1) % 6]
        rrect(c, xx, top, sw + 1, ybase - top + 6, 8, mixc(cl, "#000000", 0.16))
        rrect(c, xx - 2, top - 12, sw + 4, 22, 10, mixc(cl, "#FFFFFF", 0.28), 1, "#FFFFFF", 2.5)
        d = (dim or {}).get(i, 0.0)
        if d > 0.02:
            rrect(c, xx - 2, top - 12, sw + 4, ybase - top + 18, 10, "#FFFFFF", 0.38 * d)
        g = (glow or {}).get(i, 0.0)
        if g > 0.02:
            ell(c, xx + sw / 2, top - 8, sw * 0.8, 26, "#FFF3A0", 0.7 * g)
        if nums and nums.get(i, 0) > 0.03:
            k = nums[i]
            rozet(c, xx + sw / 2, top + 32, i, k, "#E0457B", 26, 34)


# ------------------------------------------------------------------ arka planlar
def bg_bulut(cc):
    """leylak-seftali gokyuzu, soluk tepeler, ustte bulut yigini"""
    lin(cc, 0, 0, 0, H, [(0, "#A99BFF"), (0.5, "#FFC2E2"), (1, "#FFEBD0")]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(29)
    for i in range(26):
        ell(cc, r.random() * W, r.random() * 300, 1.5 + r.random() * 2.5, 1.5 + r.random() * 2.5, "#FFFFFF", 0.55)
    g = cairo.RadialGradient(1090, 130, 20, 1090, 130, 260)
    g.add_color_stop_rgba(0, 1, 0.97, 0.78, 0.9); g.add_color_stop_rgba(1, 1, 0.97, 0.78, 0)
    cc.set_source(g); cc.arc(1090, 130, 260, 0, 6.29); cc.fill()
    for bx, by, bs, a in ((180, 120, 1.1, 0.7), (520, 70, 0.8, 0.6), (760, 190, 0.9, 0.55)):
        kit.cloud(cc, bx, by, bs, a)
    for base, amp, fr, ph, c1, c2 in ((520, 40, 0.006, 0.7, "#D9C8FF", "#C8B3F5"), (600, 30, 0.008, 2.1, "#F6C6E8", "#EAA9D6")):
        cc.new_path(); cc.move_to(-10, H + 10)
        for px in range(-10, W + 30, 14):
            cc.line_to(px, base + amp * math.sin(px * fr + ph) + amp * 0.3 * math.sin(px * fr * 2.2 + ph))
        cc.line_to(W + 10, H + 10); cc.close_path(); lin(cc, 0, base - amp, 0, H, [(0, c1), (1, c2)]); cc.fill()
    # alt bulut zemini
    for bx in range(-40, W + 120, 150):
        ell(cc, bx, 672, 110, 52, "#FFFFFF", 0.95); ell(cc, bx + 70, 690, 100, 44, "#FFF4FA", 0.95)
    rrect(cc, 0, 690, W, 40, 0, "#FFF4FA")


WORLD = 3840


def bg_park(cc):
    """uc panelli genis park: sol gol kenari, orta yol, sag cicek tarlasi"""
    n = WORLD
    lin(cc, 0, 0, 0, 470, [(0, "#7CC4FF"), (1, "#E6F6FF")]); cc.rectangle(0, 0, n, 470); cc.fill()
    r = random.Random(11)
    for i in range(9):
        kit.cloud(cc, 150 + i * 440 + r.random() * 120, 80 + r.random() * 130, 0.7 + r.random() * 0.5, 0.9)
    for base, amp, fr, ph, c1, c2 in ((410, 36, 0.0032, 0.4, "#BFE8B3", "#9ED79B"), (470, 22, 0.0045, 2.0, "#9FE07A", "#6CC95D")):
        cc.new_path(); cc.move_to(-10, H + 10)
        for px in range(-10, n + 30, 16):
            cc.line_to(px, base + amp * math.sin(px * fr + ph) + amp * 0.3 * math.sin(px * fr * 2.1 + ph))
        cc.line_to(n + 10, H + 10); cc.close_path(); lin(cc, 0, base - amp, 0, H, [(0, c1), (1, c2)]); cc.fill()
    # zemin
    lin(cc, 0, 560, 0, H, [(0, "#79D057"), (1, "#4CAE46")]); cc.rectangle(0, 560, n, H - 560); cc.fill()
    # panel 1: gol
    ell(cc, 640, 640, 470, 60, "#7FD3F7"); ell(cc, 640, 638, 440, 50, "#A5E4FF")
    for rx, ry in ((420, 635), (880, 650), (700, 625)):
        ell(cc, rx, ry, 30, 10, "#4FC27A")
    for rx in (130, 1150):
        for j in range(4):
            curve(cc, [(rx + j * 14, 650), (rx + j * 14 - 6, 600), (rx + j * 14 + 8, 570), (rx + j * 14, 540)], "#2F9A41", 6)
            ell(cc, rx + j * 14, 540, 7, 18, "#8A5A2B")
    # panel 2: yol ve cit
    rrect(cc, 1280 + 120, 610, 1040, 70, 30, "#F1D9A7"); rrect(cc, 1280 + 140, 618, 1000, 22, 11, "#FFF0CC", 0.7)
    for fx in range(1280 + 40, 2560 - 30, 70):
        rrect(cc, fx, 470, 24, 110, 8, "#FFFFFF"); poly(cc, [(fx, 472), (fx + 12, 452), (fx + 24, 472)], "#FFFFFF")
    rrect(cc, 1280 + 20, 506, 1240, 16, 7, "#FFFFFF"); rrect(cc, 1280 + 20, 546, 1240, 16, 7, "#FFFFFF")
    # panel 3: cicek tarlasi
    r2 = random.Random(5)
    for i in range(34):
        fx = 2560 + 40 + i * 36 + r2.random() * 10; fy = 600 + r2.random() * 100
        pc = ("#FF6B8B", "#FFD93B", "#FFFFFF", "#C084FC", "#FF9F43")[i % 5]
        curve(cc, [(fx, fy), (fx, fy - 12), (fx + 2, fy - 24), (fx, fy - 34)], "#2F9A41", 4)
        for a in range(5):
            ang = a * 1.2566
            ell(cc, fx + math.cos(ang) * 8, fy - 36 + math.sin(ang) * 8, 7, 7, pc)
        ell(cc, fx, fy - 36, 5, 5, "#FFC928")
    # agaclar
    for tx, ts in ((60, 1.0), (1240, 0.9), (1380, 0.8), (2480, 0.9), (2640, 1.0), (3760, 1.0)):
        rrect(cc, tx - 14 * ts, 440, 28 * ts, 130 * ts, 8, "#9A6234")
        ball(cc, tx, 420, 70 * ts, 62 * ts, "#4FB54B"); ball(cc, tx - 42 * ts, 450, 44 * ts, 38 * ts, "#5CC257"); ball(cc, tx + 44 * ts, 452, 46 * ts, 40 * ts, "#47A944")


def bg_gol(cc):
    """gol: ust gokyuzu ve tepeler, orta su, alt kiyi"""
    lin(cc, 0, 0, 0, 420, [(0, "#8DD3FF"), (0.8, "#F0FAFF"), (1, "#F0FAFF")]); cc.rectangle(0, 0, W, 420); cc.fill()
    for bx, by, bs in ((140, 90, 0.9), (700, 60, 0.7), (1100, 130, 1.0)):
        kit.cloud(cc, bx, by, bs, 0.92)
    for base, amp, fr, ph, c1, c2 in ((330, 34, 0.0052, 0.9, "#B9E6B0", "#9AD79B"), (368, 20, 0.007, 3.0, "#8FDD6E", "#62C457")):
        cc.new_path(); cc.move_to(-10, 420)
        for px in range(-10, W + 30, 14):
            cc.line_to(px, base + amp * math.sin(px * fr + ph))
        cc.line_to(W + 10, 420); cc.close_path(); lin(cc, 0, base - amp, 0, 420, [(0, c1), (1, c2)]); cc.fill()
    lin(cc, 0, 372, 0, 660, [(0, "#79D6F5"), (1, "#2C8FD6")]); cc.rectangle(0, 372, W, 288); cc.fill()
    r = random.Random(8)
    for i in range(26):
        ell(cc, r.random() * W, 400 + r.random() * 240, 22 + r.random() * 46, 3 + r.random() * 3, "#FFFFFF", 0.22)
    # kiyi
    cc.new_path(); cc.move_to(-10, H + 10); cc.line_to(-10, 652)
    for px in range(-10, W + 30, 14):
        cc.line_to(px, 650 + 8 * math.sin(px * 0.011 + 1.0))
    cc.line_to(W + 10, H + 10); cc.close_path(); lin(cc, 0, 640, 0, H, [(0, "#7BDC5C"), (1, "#3FA443")]); cc.fill()
    for rx in (60, 1220):
        for j in range(3):
            curve(cc, [(rx + j * 14, 656), (rx + j * 14 - 6, 610), (rx + j * 14 + 8, 585), (rx + j * 14, 560)], "#2F9A41", 6)
            ell(cc, rx + j * 14, 560, 6, 16, "#8A5A2B")


def bg_bahce(cc):
    """sicak sari-yesil bahce: cit, buyuk gunes isigi, cicek yatagi"""
    lin(cc, 0, 0, 0, 470, [(0, "#FFD27D"), (0.55, "#FFF0C2"), (1, "#E7F7D0")]); cc.rectangle(0, 0, W, 470); cc.fill()
    g = cairo.RadialGradient(200, 110, 20, 200, 110, 300)
    g.add_color_stop_rgba(0, 1, 1, 0.8, 0.9); g.add_color_stop_rgba(1, 1, 1, 0.8, 0)
    cc.set_source(g); cc.arc(200, 110, 300, 0, 6.29); cc.fill()
    for bx, by, bs in ((620, 90, 0.8), (1040, 150, 1.0)):
        kit.cloud(cc, bx, by, bs, 0.85)
    cc.new_path(); cc.move_to(-10, H + 10)
    for px in range(-10, W + 30, 14):
        cc.line_to(px, 440 + 24 * math.sin(px * 0.005 + 1.4) + 8 * math.sin(px * 0.013))
    cc.line_to(W + 10, H + 10); cc.close_path(); lin(cc, 0, 410, 0, H, [(0, "#A8E07A"), (1, "#5DBB4C")]); cc.fill()
    for fx in range(-10, W + 40, 68):
        rrect(cc, fx, 400, 24, 118, 8, "#FFFFFF", 0.95); poly(cc, [(fx, 402), (fx + 12, 382), (fx + 24, 402)], "#FFFFFF", 0.95)
    rrect(cc, -10, 436, W + 20, 16, 7, "#FFFFFF", 0.95); rrect(cc, -10, 478, W + 20, 16, 7, "#FFFFFF", 0.95)
    lin(cc, 0, 520, 0, H, [(0, "#79C95A"), (1, "#3C9A3B")]); cc.rectangle(0, 520, W, H - 520); cc.fill()
    r = random.Random(14)
    for i in range(40):
        fx = r.random() * W; fy = 540 + r.random() * 170
        pc = ("#FF6B8B", "#FFD93B", "#FFFFFF", "#C084FC", "#FF9F43")[i % 5]
        curve(cc, [(fx, fy), (fx, fy - 10), (fx + 2, fy - 20), (fx, fy - 28)], "#2F9A41", 4)
        for a in range(5):
            ang = a * 1.2566
            ell(cc, fx + math.cos(ang) * 7, fy - 30 + math.sin(ang) * 7, 6, 6, pc)
        ell(cc, fx, fy - 30, 4.5, 4.5, "#FFC928")


def bg_pastel(cc, c1="#EBDFFF", c2="#FFE1F0"):
    lin(cc, 0, 0, 0, H, [(0, c1), (1, c2)]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(3)
    for i in range(18):
        ell(cc, r.random() * W, r.random() * H, 6 + r.random() * 12, 6 + r.random() * 12, "#FFFFFF", 0.35)


def bg_gokkusagi(cc):
    """turkuaz-leylak gokyuzu, buyuk gokkusagi, yumusak tepe"""
    lin(cc, 0, 0, 0, H, [(0, "#5EC8FF"), (0.7, "#CFE9FF"), (1, "#F1E3FF")]); cc.rectangle(0, 0, W, H); cc.fill()
    for i, cl in enumerate(RB):
        rad = 560 - i * 34
        cc.new_path(); cc.arc(640, 700, rad, math.pi, 2 * math.pi); col(cc, cl, 0.85); cc.set_line_width(36); cc.stroke()
    for bx, by, bs in ((120, 560, 1.2), (1140, 560, 1.2), (330, 150, 0.8), (980, 120, 0.9)):
        kit.cloud(cc, bx, by, bs, 0.95)
    cc.new_path(); cc.move_to(-10, H + 10)
    for px in range(-10, W + 30, 14):
        cc.line_to(px, 690 + 14 * math.sin(px * 0.007 + 0.5))
    cc.line_to(W + 10, H + 10); cc.close_path(); lin(cc, 0, 670, 0, H, [(0, "#B6EE96"), (1, "#7BD36C")]); cc.fill()
