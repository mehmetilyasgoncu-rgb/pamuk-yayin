"""30 Aralik - Short "Sicak mi Soguk mu?" (720x1280): dondurma, corba, kar topu, gunes, buz kupu, cay, kar adami, ekmek,
buhar, ufleme, termometre, sicak/soguk arka plan ve parcaciklar. Her nesne (x, y) merkezli, s=1.0 icin ~300-380 px boyunda."""
import math, random
import cairocffi as cairo
from sinema import *
import kit
from kit import col, mixc

VW, VH = 720, 1280
DARK = "#3A2E4F"
HOT, COLD = "#FF5A3C", "#2E9BFF"


# ------------------------------------------------------------------ yardimcilar
def yuz(c, x, y, t, s=1.0, ph=0.0, blush=True, mouth=0.0):
    """sevimli basit yuz; (x,y) iki goz arasi merkez"""
    blink = ((t + ph) % 3.4) < 0.12
    for sx in (-1, 1):
        ex = x + sx * 17 * s
        if blink:
            curve(c, [(ex - 7 * s, y), (ex - 4 * s, y + 6 * s), (ex + 4 * s, y + 6 * s), (ex + 7 * s, y)], DARK, 3.2 * s)
        else:
            ell(c, ex, y, 7.5 * s, 9.5 * s, DARK); ell(c, ex + 2.6 * s, y - 3.4 * s, 3 * s, 3.2 * s, "#FFFFFF")
        if blush:
            ell(c, x + sx * 36 * s, y + 15 * s, 9 * s, 5.5 * s, "#FF9DBA", 0.6)
    if mouth > 0.05:
        ell(c, x, y + 20 * s, (7 + 4 * mouth) * s, (4 + 9 * mouth) * s, "#8E2F52")
    else:
        curve(c, [(x - 10 * s, y + 12 * s), (x - 6 * s, y + 21 * s), (x + 6 * s, y + 21 * s), (x + 10 * s, y + 12 * s)], DARK, 3.4 * s)


def buhar(c, x, y, t, h=170, n=3, gap=46, w=20, a=0.9, wd=13):
    """yukari yukselen dalgali buhar telleri (x,y = taban)"""
    for i in range(n):
        ph = i * 1.9
        steps = 22
        pts = []
        for j in range(steps + 1):
            u = j / steps
            pts.append((x + (i - (n - 1) / 2) * gap + math.sin(t * 2.3 + u * 5.5 + ph) * w * (0.25 + u), y - u * h, u))
        for (x0, y0, u0), (x1, y1, u1) in zip(pts[:-1], pts[1:]):
            al = a * math.sin(min(1, u0 * 1.15) * math.pi * 0.5) * (1 - u0) ** 0.7 if u0 > 0.02 else 0.0
            if al < 0.02:
                continue
            ww = wd * (1 - 0.45 * u0)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            col(c, "#C9C2E8", al * 0.55); c.set_line_width(ww + 6); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
            col(c, "#FFFFFF", al); c.set_line_width(ww); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()


def sogukluk(c, x, y, t, r=170, n=6, k=1.0):
    """nesnenin cevresinde donan mavi parilti + kar taneleri"""
    if k < 0.03:
        return
    g = cairo.RadialGradient(x, y, r * 0.2, x, y, r * 1.1)
    g.add_color_stop_rgba(0, 0.55, 0.82, 1.0, 0.45 * k); g.add_color_stop_rgba(1, 0.55, 0.82, 1.0, 0)
    c.set_source(g); c.arc(x, y, r * 1.1, 0, 6.29); c.fill()
    for i in range(n):
        a = t * 0.7 + i * 6.283 / n
        rr = r * (0.95 + 0.08 * math.sin(t * 2 + i))
        kit.snowflake(c, x + math.cos(a) * rr, y + math.sin(a) * rr * 0.8, 14 + 4 * (i % 2), t * 0.6 + i, "#8FD0FF", 3)


def sicaklik(c, x, y, t, r=170, n=6, k=1.0):
    """nesnenin cevresinde sicak turuncu parilti + yukselen parlak noktalar"""
    if k < 0.03:
        return
    g = cairo.RadialGradient(x, y, r * 0.2, x, y, r * 1.1)
    g.add_color_stop_rgba(0, 1.0, 0.70, 0.30, 0.42 * k); g.add_color_stop_rgba(1, 1.0, 0.70, 0.30, 0)
    c.set_source(g); c.arc(x, y, r * 1.1, 0, 6.29); c.fill()
    for i in range(n):
        u = (t * 0.45 + i / n) % 1
        px = x + math.cos(i * 2.4) * r * 0.8 + math.sin(t * 2 + i) * 10
        ell(c, px, y + r * 0.8 - u * r * 1.5, 6 + 3 * (i % 2), 6 + 3 * (i % 2), "#FFB84D", 0.9 * (1 - u) * k)


# ------------------------------------------------------------------ nesneler (merkez x,y)
def dondurma(c, x, y, s=1.0, t=0.0, mouth=0.0, aura=1.0):
    sogukluk(c, x, y, t, 190 * s, 6, aura)
    c.save(); c.translate(x, y + 6 * s); c.scale(s, s)
    sway = math.sin(t * 2.0) * 0.025
    c.rotate(sway)
    shadow(c, 0, 196, 80, 0.2)
    # kornet
    poly(c, [(-64, 36), (64, 36), (0, 196)], "#E8B26A", 1, "#C98A3F", 4)
    c.save(); c.new_path(); c.move_to(-64, 36); c.line_to(64, 36); c.line_to(0, 196); c.close_path(); c.clip()
    col(c, "#C98A3F", 0.6); c.set_line_width(5)
    for k in range(-5, 6):
        c.move_to(k * 24 - 80, 20); c.line_to(k * 24 + 40, 210); c.move_to(k * 24 + 80, 20); c.line_to(k * 24 - 40, 210)
    c.stroke(); c.restore()
    # alt top (pembe) + eriyen etek
    for dx, r in ((-62, 20), (-31, 22), (0, 24), (31, 22), (62, 20)):
        ball(c, dx, 40, r, r * 0.95, "#FF8FB8")
    ball(c, 0, 0, 86, 70, "#FF8FB8", "#FFC4DA", "#E76A97")
    yuz(c, 0, 4, t, 1.15, 0.0, True, mouth)
    # ust top (krema)
    ball(c, 0, -74, 66, 56, "#FFF1C9", "#FFFFFF", "#F0D79A")
    for dx, r in ((-48, 16), (-18, 18), (16, 17), (46, 15)):
        ball(c, dx, -36, r, r * 0.9, "#FFF1C9")
    # kiraz
    c.save(); col(c, "#6B8E3A"); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(2, -138); c.curve_to(6, -164, 20, -176, 34, -180); c.stroke(); c.restore()
    ball(c, 0, -128, 22, 22, "#E8283C", "#FF8A98", "#B01228")
    c.restore()


def corba(c, x, y, s=1.0, t=0.0, mouth=0.0, aura=1.0, steam=True):
    sicaklik(c, x, y, t, 190 * s, 6, aura)
    c.save(); c.translate(x, y + 30 * s); c.scale(s, s)
    shadow(c, 0, 118, 150, 0.2)
    # kulplar
    for sx in (-1, 1):
        ball(c, sx * 134, 4, 22, 17, "#FF8A4C", line="#C85A25", lw=3)
    # kase govdesi
    c.new_path(); c.move_to(-126, -6); c.curve_to(-126, 82, -78, 124, 0, 124); c.curve_to(78, 124, 126, 82, 126, -6); c.close_path()
    lin(c, -126, 0, 126, 0, [(0, "#FFA766"), (0.45, "#FF8A4C"), (1, "#E26A30")]); c.fill_preserve()
    col(c, "#C85A25"); c.set_line_width(4); c.stroke()
    c.save(); c.new_path(); c.move_to(-126, -6); c.curve_to(-126, 82, -78, 124, 0, 124); c.curve_to(78, 124, 126, 82, 126, -6); c.close_path(); c.clip()
    rrect(c, -140, 16, 280, 16, 8, "#FFFFFF", 0.55)
    c.restore()
    ell(c, 0, 126, 62, 12, "#C85A25")
    # agiz / corba yuzeyi
    ell(c, 0, -6, 128, 34, "#FFC9A0", 1, "#C85A25", 4)
    ell(c, 0, -3, 112, 27, "#F0902A")
    for ox, oy, cc, rr in ((-52, -8, "#FF6B3A", 9), (-14, 4, "#6BCB5B", 7), (30, -10, "#FF6B3A", 9), (58, 2, "#6BCB5B", 7), (6, -14, "#FFD93B", 7), (-70, 4, "#6BCB5B", 6)):
        ell(c, ox + math.sin(t * 1.5 + ox) * 2, oy, rr, rr * 0.7, cc, 0.95)
    yuz(c, 0, 58, t, 1.1, 0.7, True, mouth)
    c.restore()
    if steam:
        buhar(c, x, y + 20 * s, t, 190 * s, 3, 48 * s, 22 * s)


def kar_topu(c, x, y, s=1.0, t=0.0, mouth=0.0, aura=1.0):
    sogukluk(c, x, y, t, 190 * s, 6, aura)
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 128, 110, 0.2)
    ball(c, 0, 0, 130, 124, "#FFFFFF", "#FFFFFF", "#B9D3F2", "#C4D8F0", 4)
    for ang, rr in ((0.6, 90), (2.3, 96), (4.0, 88), (5.3, 100)):
        kit.snowflake(c, math.cos(ang) * rr, math.sin(ang) * rr * 0.9, 12, ang * 2, "#BFD6F2", 2.5)
    yuz(c, 0, -6, t, 1.35, 0.3, True, mouth)
    c.restore()


def gunes(c, x, y, s=1.0, t=0.0, mouth=0.0, aura=1.0):
    sicaklik(c, x, y, t, 200 * s, 7, aura)
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(12):
        c.save(); c.rotate(t * 0.6 + i * math.pi / 6)
        rrect(c, 124, -12, 54 + 8 * math.sin(t * 3 + i), 24, 12, "#FFC928")
        c.restore()
    ball(c, 0, 0, 112, 112, "#FFD43B", "#FFF3A0", "#FFA81F", "#FFB224", 4)
    yuz(c, 0, -8, t, 1.35, 1.1, True, mouth)
    c.restore()


def buz_kupu(c, x, y, s=1.0, t=0.0, mouth=0.0, aura=1.0):
    sogukluk(c, x, y, t, 180 * s, 6, aura)
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, 0, 128, 110, 0.18)
    c.rotate(-0.07 + 0.03 * math.sin(t * 1.6))
    rrect(c, -118, -118, 236, 236, 48, "#BDE8FF", 1, "#7FC4F0", 5)
    rrect(c, -104, -104, 208, 208, 38, "#DDF4FF", 0.75)
    rrect(c, -92, -94, 70, 14, 7, "#FFFFFF", 0.9)
    rrect(c, -98, -72, 14, 46, 7, "#FFFFFF", 0.7)
    for ox, oy in ((70, 70), (62, 40)):
        ell(c, ox, oy, 6, 6, "#FFFFFF", 0.7)
    yuz(c, 0, -4, t, 1.25, 1.9, True, mouth)
    c.restore()


def cay(c, x, y, s=1.0, t=0.0, mouth=0.0, aura=1.0, steam=True):
    sicaklik(c, x, y, t, 190 * s, 6, aura)
    c.save(); c.translate(x, y + 20 * s); c.scale(s, s)
    shadow(c, 0, 128, 150, 0.2)
    # tabak
    ell(c, 0, 118, 150, 28, "#FFFFFF", 1, "#E0457B", 5)
    ell(c, 0, 114, 112, 16, "#FFE3EE")
    # bardak (ince belli)
    gl = lambda cc: (cc.new_path(), cc.move_to(-72, -104), cc.curve_to(-72, -30, -44, -6, -46, 28), cc.curve_to(-48, 70, -64, 96, -62, 112),
                     cc.line_to(62, 112), cc.curve_to(64, 96, 48, 70, 46, 28), cc.curve_to(44, -6, 72, -30, 72, -104), cc.close_path())
    gl(c); col(c, "#FFFFFF", 0.55); c.fill_preserve(); col(c, "#9ED6F5"); c.set_line_width(5); c.stroke()
    c.save(); gl(c); c.clip()
    lin(c, 0, -80, 0, 112, [(0, "#E58A3A"), (1, "#B8501E")]); c.rectangle(-90, -80, 180, 200); c.fill()
    ell(c, 0, -80, 72, 12, "#F2A759")
    rrect(c, -56, -70, 14, 120, 7, "#FFFFFF", 0.45)
    c.restore()
    ell(c, 0, -104, 72, 11, "#FFFFFF", 0.0, "#9ED6F5", 4)
    yuz(c, 0, 22, t, 1.0, 0.4, True, mouth)
    # kasik
    col(c, "#C9CCD6"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(70, 112); c.line_to(128, 98); c.stroke()
    ell(c, 134, 96, 14, 8, "#D9DCE6", 1, "#A9ADBB", 2)
    c.restore()
    if steam:
        buhar(c, x, y - 70 * s, t, 150 * s, 2, 50 * s, 18 * s)


def kar_adami(c, x, y, s=1.0, t=0.0, mouth=0.0, aura=1.0):
    sogukluk(c, x, y, t, 200 * s, 6, aura)
    c.save(); c.translate(x, y + 10 * s); c.scale(s, s)
    shadow(c, 0, 150, 110, 0.2)
    # kollar
    col(c, "#8B5A2B"); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = math.sin(t * 2.2) * 10
    c.new_path(); c.move_to(-76, 42); c.line_to(-132, 12 - sw); c.move_to(-112, 20 - sw * 0.7); c.line_to(-132, -4 - sw); c.stroke()
    c.new_path(); c.move_to(76, 42); c.line_to(132, 12 + sw); c.move_to(112, 20 + sw * 0.7); c.line_to(132, -4 + sw); c.stroke()
    ball(c, 0, 82, 96, 82, "#FFFFFF", "#FFFFFF", "#BFD6F2", "#C4D8F0", 3)
    ball(c, 0, -34, 74, 68, "#FFFFFF", "#FFFFFF", "#BFD6F2", "#C4D8F0", 3)
    # sapka
    rrect(c, -50, -140, 100, 62, 10, "#3B3B4F"); rrect(c, -72, -90, 144, 18, 9, "#3B3B4F"); rrect(c, -50, -100, 100, 12, 4, "#E8283C")
    # atki
    rrect(c, -62, 14, 124, 26, 13, "#2E9BFF"); rrect(c, 22, 24, 28, 62, 10, "#2E9BFF"); rrect(c, 22, 60, 28, 8, 3, "#FFFFFF", 0.6)
    # yuz
    for sx in (-1, 1):
        ell(c, sx * 24, -48, 8, 10, DARK); ell(c, sx * 24 + 2.5, -52, 3, 3.2, "#FFFFFF")
        ell(c, sx * 44, -22, 10, 6, "#FF9DBA", 0.6)
    poly(c, [(0, -38), (40, -28), (0, -22)], "#FF8A1F", 1, "#E06A00", 2)
    if mouth > 0.05:
        ell(c, 0, -2, 12, 4 + 8 * mouth, "#8E2F52")
    else:
        curve(c, [(-16, -6), (-8, 6), (8, 6), (16, -6)], DARK, 3.4)
    for yy in (68, 94, 120):
        ell(c, 0, yy, 7, 7, DARK)
    c.restore()


def ekmek(c, x, y, s=1.0, t=0.0, mouth=0.0, aura=1.0, steam=True):
    sicaklik(c, x, y, t, 190 * s, 6, aura)
    c.save(); c.translate(x, y + 40 * s); c.scale(s, s)
    shadow(c, 0, 80, 150, 0.2)
    ball(c, 0, 0, 150, 80, "#E39B3F", "#F7C36B", "#C37522", "#B86A1E", 4)
    c.save(); c.new_path(); c.save(); c.translate(0, 0); c.scale(150, 80); c.arc(0, 0, 1, 0, 6.29); c.restore(); c.clip()
    col(c, "#B86A1E", 0.8); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        c.move_to(k * 62 - 22, -50); c.line_to(k * 62 + 16, -18)
    c.stroke(); c.restore()
    ell(c, -40, -42, 54, 14, "#FFE0A0", 0.55)
    yuz(c, 0, 26, t, 1.1, 1.3, True, mouth)
    c.restore()
    if steam:
        buhar(c, x, y - 30 * s, t, 150 * s, 3, 54 * s, 20 * s)


# ------------------------------------------------------------------ termometre
def termometre(c, x, y, h, level, t=0.0, k=1.0):
    """(x,y)=tup tabani (balonun merkezi), yukari h yuksekliginde. level 0 (mavi)..1 (kirmizi)"""
    if k < 0.03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    cl = mixc(COLD, HOT, level)
    tw_ = 44
    rrect(c, x - tw_ / 2 + 6, y - h + 8, tw_, h + 6, 22, "#000000", 0.13)
    rrect(c, x - tw_ / 2, y - h, tw_, h + 10, 22, "#FFFFFF", 1, "#B9B2D0", 5)
    ell(c, x, y + 14, 36, 36, "#FFFFFF", 1, "#B9B2D0", 5)
    ell(c, x, y + 14, 28, 28, cl)
    top = y - h + 30
    lv = lerp(y - 4, top, 0.12 + 0.88 * level)
    rrect(c, x - 11, lv, 22, y - lv + 6, 11, cl)
    ell(c, x - 9, y + 6, 8, 11, "#FFFFFF", 0.5)
    for i in range(5):
        yy = y - 30 - i * (h - 80) / 4
        rrect(c, x + tw_ / 2 + 6, yy - 2, 18 if i % 2 == 0 else 11, 4, 2, "#B9B2D0")
    c.restore()


# ------------------------------------------------------------------ arka plan ve parcaciklar
def sicak_bg(c, t, tint=None, tk=0.0):
    """oda arka plani; tint: 'sicak' | 'soguk' ile tk (0..1) kadar renk yikamasi + parcaciklar"""
    def draw(cc):
        lin(cc, 0, 0, 0, 1180, [(0, "#E4DCFF"), (1, "#FFF3DF")]); cc.rectangle(0, 0, VW, VH); cc.fill()
        rng = random.Random(30)
        for i in range(30):
            ell(cc, rng.random() * VW, rng.random() * 1150, 12 + rng.random() * 34, 12 + rng.random() * 34, "#FFFFFF", 0.26)
        lin(cc, 0, 1170, 0, VH, [(0, "#F2C98A"), (1, "#D9A460")]); cc.rectangle(0, 1170, VW, VH - 1170); cc.fill()
        for i in range(-1, 12):
            col(cc, "#BF8A4A", .35); cc.set_line_width(4)
            cc.move_to(i * 70 + (i % 2) * 20, 1190); cc.line_to(i * 70 - 12 + (i % 2) * 20, VH); cc.stroke()
        rrect(cc, -10, 1160, VW + 20, 22, 11, "#FFFFFF", .85)
    layer(c, "sc_bg", draw, w=VW, h=VH)
    for i in range(7):
        x = (i * 131 + t * (9 + i * 2)) % (VW + 120) - 60
        y = 90 + i * 160 + 14 * math.sin(t * .8 + i)
        r = 10 + (i % 3) * 7
        ell(c, x, y, r, r, "#FFFFFF", .38)
    if tint and tk > 0.02:
        if tint == "soguk":
            g = cairo.LinearGradient(0, 0, 0, VH); g.add_color_stop_rgba(0, 0.45, 0.72, 1.0, 0.55 * tk); g.add_color_stop_rgba(1, 0.75, 0.9, 1.0, 0.30 * tk)
            c.set_source(g); c.rectangle(0, 0, VW, VH); c.fill()
            rng = random.Random(8)
            for i in range(26):
                x = (rng.random() * VW + math.sin(t * 1.2 + i) * 22) % VW
                y = (rng.random() * VH + t * (50 + rng.random() * 50)) % (VH + 40) - 20
                ell(c, x, y, 4 + rng.random() * 4, 4 + rng.random() * 4, "#FFFFFF", 0.9 * tk)
        else:
            g = cairo.LinearGradient(0, 0, 0, VH); g.add_color_stop_rgba(0, 1.0, 0.62, 0.30, 0.42 * tk); g.add_color_stop_rgba(1, 1.0, 0.82, 0.45, 0.28 * tk)
            c.set_source(g); c.rectangle(0, 0, VW, VH); c.fill()
            rng = random.Random(9)
            for i in range(22):
                x = (rng.random() * VW + math.sin(t * 1.5 + i) * 16) % VW
                u = (rng.random() + t * (0.06 + 0.05 * rng.random())) % 1
                ell(c, x, VH * (1 - u), 5 + rng.random() * 5, 5 + rng.random() * 5, "#FFD27A", 0.85 * tk * (1 - u * 0.5))


def ufle(c, x, y, t, t0, n=4, dx=1.0):
    """agizdan cikan ufleme puflari (t0'dan sonra)"""
    if t < t0:
        return
    for i in range(n):
        u = ((t - t0) * 1.1 + i / n) % 1
        ell(c, x + dx * (20 + u * 120), y - u * 36 + 6 * math.sin(t * 6 + i), 10 + 14 * u, 8 + 10 * u, "#FFFFFF", 0.85 * (1 - u), "#C9D6F5", 2)


def etiket(c, s, x, y, size, color, k, maxw=520):
    """kayan yazi levhasi; genislik maxw'u asmaz"""
    if k < 0.03:
        return
    c.save(); c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]; c.restore()
    if w > maxw:
        size = size * maxw / w
    plate_text(c, s, x, y, size, color, k)
