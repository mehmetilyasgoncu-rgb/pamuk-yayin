"""Gelismis animasyon katmani (kit.py ustune): kamera, gecisler, golgeli karakterler,
duygular, gercek ses zarfindan agiz hareketi, canli arka planlar, daha zengin muzik."""
import math, random
import numpy as np
import cairocffi as cairo
import kit
from kit import (ell, rrect, poly, star, text, rainbow_text, rgb, col, mixc, clamp, lerp, ease_io, ease_out, back, seg)

W, H = 1280, 720
INK = "#3A2E4F"

# ------------------------------------------------------------------ temel
def lin(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, h in stops:
        g.add_color_stop_rgb(o, *rgb(h))
    c.set_source(g)

def ball(c, x, y, rx, ry, base, light=None, dark=None, line=None, lw=3):
    """hacimli elips: ust-soldan isik"""
    light = light or mixc(base, "#FFFFFF", 0.45); dark = dark or mixc(base, "#4A2A6A", 0.16)
    c.save(); c.translate(x, y); c.scale(max(rx, .1), max(ry, .1))
    g = cairo.RadialGradient(-0.35, -0.45, 0.05, -0.05, -0.05, 1.25)
    g.add_color_stop_rgb(0, *rgb(light)); g.add_color_stop_rgb(0.55, *rgb(base)); g.add_color_stop_rgb(1, *rgb(dark))
    c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    rx, ry = max(rx, .1), max(ry, .1)
    g.set_matrix(cairo.Matrix(1 / rx, 0, 0, 1 / ry, -x / rx, -y / ry))
    c.set_source(g)
    if line:
        c.fill_preserve(); col(c, line); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def shadow(c, x, y, rx, a=0.18):
    c.save(); c.translate(x, y); c.scale(rx, rx * 0.18)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 0.1, 0.05, 0.2, a * 1.3); g.add_color_stop_rgba(0.7, 0.1, 0.05, 0.2, a); g.add_color_stop_rgba(1, 0.1, 0.05, 0.2, 0)
    c.set_source(g); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()

def curve(c, pts, color, lw, a=1.0):
    col(c, color, a); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(*pts[0]); c.curve_to(*pts[1], *pts[2], *pts[3]); c.stroke()

_layers = {}
def layer(c, key, drawfn, w=W, h=H, dx=0, dy=0):
    """degismeyen katman bir kez cizilir, sonra kopyalanir"""
    s = _layers.get(key)
    if s is None:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); drawfn(cairo.Context(s)); _layers[key] = s
    c.save(); c.set_source_surface(s, dx, dy); c.paint(); c.restore()

def camera(c, z, fx=W / 2, fy=H / 2):
    """z>=1 yakinlastirma, (fx,fy) odak; kenar acilmaz"""
    z = max(1.0, z)
    fx = clamp(fx, W / (2 * z), W - W / (2 * z)); fy = clamp(fy, H / (2 * z), H - H / (2 * z))
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-fx, -fy)

# ------------------------------------------------------------------ arka planlar
def _sky(c, top, bot, y1=H):
    lin(c, 0, 0, 0, y1, [(0, top), (1, bot)]); c.rectangle(0, 0, W, H); c.fill()

def _hill(c, base, amp, freq, ph, top, bot):
    c.new_path(); c.move_to(-10, H + 10)
    for x in range(-10, W + 30, 12):
        c.line_to(x, base + amp * math.sin(x * freq + ph) + amp * 0.35 * math.sin(x * freq * 2.3 + ph * 2))
    c.line_to(W + 10, H + 10); c.close_path()
    lin(c, 0, base - amp, 0, H, [(0, top), (1, bot)]); c.fill()

def _tufts(c, seed, y0, y1, n, color):
    rng = random.Random(seed)
    for _ in range(n):
        x = rng.random() * W; y = y0 + rng.random() * (y1 - y0); s = 0.6 + rng.random() * 0.8
        for dx, h in ((-7, 14), (0, 20), (7, 13)):
            curve(c, [(x + dx * s * 0.4, y), (x + dx * s * 0.6, y - h * s * 0.5), (x + dx * s, y - h * s * 0.8), (x + dx * s * 1.3, y - h * s)], color, 3 * s, 0.7)

def _bush(c, x, y, s, color):
    for dx, dy, r in ((-42, 0, 34), (0, -18, 46), (44, 2, 32)):
        ball(c, x + dx * s, y + dy * s, r * s, r * s * 0.85, color)

PAL = {
    "gun":   dict(sky=("#63B8FF", "#DFF4FF"), far=("#B9E6B0", "#9AD79B"), mid=("#8FDD6E", "#62C457"), near=("#6FCF52", "#3FA443"), bush="#4FB54B", tuft="#2F8F3A"),
    "sabah": dict(sky=("#FFB38A", "#FFF0CF"), far=("#D9DDA0", "#BBD295"), mid=("#A6DC6E", "#72C159"), near=("#80CC55", "#48A244"), bush="#5CB248", tuft="#3A8C3A"),
    "guz":   dict(sky=("#8CC3EE", "#FFF0D8"), far=("#F3C97E", "#E5B06A"), mid=("#E9B24C", "#CF8B38"), near=("#D89A3C", "#B06C2C"), bush="#D9702E", tuft="#94551F"),
    "kis":   dict(sky=("#8FB6E8", "#EAF3FF"), far=("#E6F0FC", "#CBDDF3"), mid=("#F4F9FF", "#D6E5F8"), near=("#FFFFFF", "#DDEAFB"), bush="#E3EEFB", tuft="#B5CBE6"),
    "bahar": dict(sky=("#79C6FF", "#F4F9FF"), far=("#C7ECB4", "#A8DFA2"), mid=("#9BE475", "#6BCB5B"), near=("#7ED65A", "#46AE47"), bush="#62C255", tuft="#34963C"),
    "yaz":   dict(sky=("#2FA0FF", "#CBEFFF"), far=("#B4E58E", "#8FD377"), mid=("#86DA55", "#55BB41"), near=("#66C83E", "#379A33"), bush="#3FA83A", tuft="#277F2C"),
    "gece":  dict(sky=("#1B1F55", "#4A4C92"), far=("#3B5C7E", "#2F4A6C"), mid=("#346B62", "#244E50"), near=("#2D5F4D", "#1C3F3A"), bush="#2A5A4A", tuft="#173A33"),
}

def outdoor(c, t, pal="gun", sun_xy=(1120, 120), clouds=True, ground=470, key=""):
    p = PAL[pal]
    layer(c, "sky" + pal, lambda cc: _sky(cc, *p["sky"], y1=ground + 40))
    if sun_xy and pal != "gece":
        sx, sy = sun_xy
        g = cairo.RadialGradient(sx, sy, 30, sx, sy, 210)
        g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.65); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
        c.set_source(g); c.arc(sx, sy, 210, 0, 6.29); c.fill()
        for i in range(12):
            c.save(); c.translate(sx, sy); c.rotate(t * 0.25 + i * math.pi / 6)
            rrect(c, 70, -6, 34 + 8 * math.sin(t * 3 + i), 12, 6, "#FFE27A"); c.restore()
        ball(c, sx, sy, 60, 60, "#FFD43B", "#FFF7B8", "#FFB224")
        for ex in (-18, 18):
            curve(c, [(sx + ex - 8, sy - 8), (sx + ex - 4, sy - 17), (sx + ex + 4, sy - 17), (sx + ex + 8, sy - 8)], "#B96A10", 4)
        curve(c, [(sx - 18, sy + 14), (sx - 8, sy + 28), (sx + 8, sy + 28), (sx + 18, sy + 14)], "#B96A10", 4)
    if clouds:
        for i, (cy, s, v) in enumerate(((110, 1.0, 11), (200, 0.65, 7), (70, 0.75, 9), (165, 0.5, 5))):
            x = (i * 390 + 150 + t * v) % (W + 340) - 170
            kit.cloud(c, x, cy, s, 0.92)
    def far(cc):
        _hill(cc, ground - 70, 46, 0.0065, 0.6, *p["far"])
    def mid(cc):
        _hill(cc, ground, 26, 0.0052, 2.6, *p["mid"])
        for bx, bs in ((60, 0.9), (1230, 1.1), (980, 0.55), (330, 0.5)):
            _bush(cc, bx, ground + 22, bs, p["bush"])
        _hill(cc, ground + 92, 16, 0.0085, 4.4, *p["near"])
        _tufts(cc, 7, ground + 120, H - 8, 46, p["tuft"])
    layer(c, "far" + pal + str(ground), far)
    layer(c, "mid" + pal + str(ground), mid)

def flowers(c, t, pts, s=1.0):
    for i, (x, y, pc) in enumerate(pts):
        sw = math.sin(t * 2 + i * 1.7) * 4
        curve(c, [(x, y), (x, y - 14 * s), (x + sw * 0.5, y - 26 * s), (x + sw, y - 38 * s)], "#2F9A41", 5 * s)
        ell(c, x - 10 * s, y - 14 * s, 11 * s, 5 * s, "#46B356")
        for k in range(5):
            a = k * 2 * math.pi / 5 + sw * 0.03
            ball(c, x + sw + math.cos(a) * 11 * s, y - 40 * s + math.sin(a) * 11 * s, 10 * s, 10 * s, pc)
        ball(c, x + sw, y - 40 * s, 7.5 * s, 7.5 * s, "#FFC928")

def butterfly(c, t, cx, cy, color, ph=0.0, rx=150, ry=50, s=1.0):
    x = cx + math.sin(t * 0.55 + ph) * rx + math.sin(t * 1.7 + ph) * 24
    y = cy + math.cos(t * 0.8 + ph) * ry + math.sin(t * 2.9 + ph) * 10
    fl = 0.35 + 0.65 * abs(math.sin(t * 11 + ph))
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 0.9 + ph) * 0.35); c.scale(s, s)
    for sx in (-1, 1):
        ball(c, sx * 17 * fl, -8, 18 * fl, 15, color)
        ball(c, sx * 12 * fl, 10, 12 * fl, 10, mixc(color, "#FFFFFF", 0.35))
    ell(c, 0, 0, 4, 17, INK)
    curve(c, [(0, -14), (-2, -24), (-7, -28), (-10, -28)], INK, 2)
    curve(c, [(0, -14), (2, -24), (7, -28), (10, -28)], INK, 2)
    c.restore()

def falling(c, t, kind, n=40, seed=5):
    rng = random.Random(seed)
    for i in range(n):
        x0 = rng.random() * (W + 100) - 50; v = 45 + rng.random() * 55; y = (rng.random() * (H + 60) + t * v) % (H + 60) - 30
        x = x0 + math.sin(t * 1.3 + i) * 26; s = 0.6 + rng.random() * 0.8
        if kind == "kar":
            ell(c, x, y, 6 * s, 6 * s, "#FFFFFF", 0.92)
        elif kind == "yaprak":
            cl = ("#E8702A", "#D9432F", "#F2A93B", "#B5622B")[i % 4]
            c.save(); c.translate(x, y); c.rotate(t * 1.6 * (1 if i % 2 else -1) + i)
            c.new_path(); c.move_to(-15 * s, 0); c.curve_to(-6 * s, -12 * s, 8 * s, -10 * s, 16 * s, 0); c.curve_to(8 * s, 10 * s, -6 * s, 12 * s, -15 * s, 0)
            col(c, cl); c.fill(); curve(c, [(-15 * s, 0), (-5 * s, 0), (5 * s, 0), (12 * s, 0)], "#7A3A14", 1.6); c.restore()
        else:  # tac yapragi
            c.save(); c.translate(x, y); c.rotate(t * 2 + i); ell(c, 0, 0, 9 * s, 6 * s, ("#FFC2D9", "#FFFFFF", "#FF9CC0")[i % 3], 0.95); c.restore()

def confetti(c, t0, cx=W / 2, cy=250, n=60, seed=3):
    if t0 <= 0 or t0 > 2.6:
        return
    rng = random.Random(seed)
    for i in range(n):
        a = rng.random() * 6.283; v = 180 + rng.random() * 330
        x = cx + math.cos(a) * v * t0 * math.exp(-t0 * 0.5); y = cy + math.sin(a) * v * t0 * math.exp(-t0 * 0.7) - 120 * t0 + 260 * t0 * t0
        c.save(); c.translate(x, y); c.rotate(t0 * 8 + i)
        cl = ("#FF4D6D", "#FF9F1C", "#FFD60A", "#2EC27E", "#2E9BFF", "#9B5DE5")[i % 6]
        al = clamp(2.6 - t0)
        rrect(c, -7, -4, 14, 8 * abs(math.cos(t0 * 7 + i)) + 2, 2, cl, al); c.restore()

def twinkle(c, t, x, y, r=16, color="#FFF3A0", ph=0.0):
    k = 0.5 + 0.5 * math.sin(t * 5 + ph)
    poly(c, kit.star_pts(x, y, r * (0.45 + 0.55 * k), t * 0.8 + ph, 4, 0.28), color, 0.95)

def pop(t, start, d=0.5):
    return 0.0 if t < start else back(seg(t, start, start + d))

def hop(t, start, h=70, d=0.55, n=1):
    """(yukseklik, ezilme) — n kez ziplama"""
    if t < start or t > start + d * n:
        return 0.0, 0.0
    p = ((t - start) % d) / d
    y = 4 * h * p * (1 - p)
    sq = 0.14 * max(0, 1 - p / 0.14) + 0.14 * max(0, (p - 0.86) / 0.14) - 0.06 * math.sin(p * math.pi)
    return y, sq

# ------------------------------------------------------------------ Pamuk
def _eye(c, x, y, mood, blink, lookx, looky, s=1.0):
    if mood in ("laugh",):
        curve(c, [(x - 12, y + 3), (x - 6, y - 10), (x + 6, y - 10), (x + 12, y + 3)], INK, 5); return
    if mood in ("sleep", "calm") or blink:
        curve(c, [(x - 11, y - 1), (x - 5, y + 8), (x + 5, y + 8), (x + 11, y - 1)], INK, 4.5); return
    ry = 17 if mood == "surprise" else 14; rx = 12 if mood == "surprise" else 11.5
    ell(c, x, y, rx + 3.5, ry + 3.5, "#FFFFFF")
    ell(c, x + lookx, y + looky, rx, ry, INK)
    ell(c, x + lookx + 3.8, y + looky - 5.5, 4.6, 5, "#FFFFFF")
    ell(c, x + lookx - 3.6, y + looky + 5.5, 2.2, 2.2, "#FFFFFF", 0.9)
    if mood == "sleepy":
        c.save(); c.rectangle(x - 18, y - 24, 36, 23); col(c, "#FFFFFF"); c.fill(); c.restore()
        curve(c, [(x - 15, y - 1), (x - 6, y + 1), (x + 6, y + 1), (x + 15, y - 1)], INK, 4)

def pamuk(c, x, y, s=1.0, t=0.0, mood="happy", arms="down", mouth=0.0, lift=0.0, squash=0.0,
          walk=None, look=(0, 0), hold=None, tilt=0.0, shade=True, scarf=None, shirt=None):
    """ayaklar (x,y); boy ~ 330*s. arms: down|wave|up|hold|point_r|point_l|cheek|belly"""
    W_, LN = "#FFFFFF", "#D8D3EA"
    c.save(); c.translate(x, y)
    if shade:
        shadow(c, 0, 0, 92 * s * (1 - min(0.45, lift / 300)), 0.22)
    breathe = 0.012 * math.sin(t * 2.4)
    c.translate(0, -lift); c.scale(s * (1 + squash), s * (1 - squash + breathe)); c.rotate(tilt)
    bob = 0.0 if walk is None else abs(math.sin(walk)) * 10
    c.translate(0, -bob)
    # kuyruk
    ball(c, -62, -52, 24, 24, "#FFFFFF", dark="#E2DBF2", line=LN)
    # kulaklar
    droop = {"sad": 0.95, "sleepy": 0.55, "sleep": 0.8}.get(mood, 0.0)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 32, -232)
        ang = sx * (0.12 + 0.05 * math.sin(t * 2.2 + sx * 1.3) + droop) + (0.04 * math.sin(walk) if walk else 0)
        if mood == "surprise": ang = sx * 0.02
        c.rotate(ang)
        ball(c, 0, -60, 23, 74, W_, dark="#DCD5EF", line=LN)
        ball(c, 0, -54, 11.5, 54, "#FFB3CB", "#FFD6E4", "#F58FB0")
        c.restore()
    # ayaklar
    for sx in (-1, 1):
        dx = 0; up = 0
        if walk is not None:
            ph = walk + (0 if sx < 0 else math.pi); dx = math.sin(ph) * 16; up = max(0, math.cos(ph)) * 18
        ball(c, sx * 36 + dx, -10 - up + bob, 36, 19, W_, dark="#DAD3EE", line=LN)
        ell(c, sx * 38 + dx, -8 - up + bob, 17, 9, "#FFC6D8")
    # govde
    ball(c, 0, -84, 66, 76, W_, dark="#DED7F0", line=LN)
    if shirt:
        c.save(); ell(c, 0, -84, 65, 75, "#000000", 0); c.new_path(); c.save(); c.translate(0, -84); c.scale(65, 75); c.arc(0, 0, 1, 0, 6.29); c.restore(); c.clip()
        col(c, shirt); c.rectangle(-70, -112, 140, 84); c.fill(); col(c, "#FFFFFF", 0.5); c.rectangle(-70, -76, 140, 9); c.fill(); c.restore()
    else:
        ball(c, 0, -70, 40, 46, "#FFF2F6", "#FFFFFF", "#FFE0EA")
    # kollar
    def arm(sx, ang, ln=40):
        c.save(); c.translate(sx * 52, -122); c.rotate(ang)
        ball(c, 0, ln * 0.55, 17, ln * 0.78, W_, dark="#D6CEEB", line=LN)
        c.restore()
    sw = math.sin(walk) * 0.5 if walk is not None else 0.05 * math.sin(t * 2.4)
    L = {"down": (0.30 + sw, -0.30 + sw), "up": (2.55 + 0.15 * math.sin(t * 8), -2.55 - 0.15 * math.sin(t * 8)),
         "wave": (0.30, -2.45 + 0.35 * math.sin(t * 9)), "hold": (-0.75, 0.75), "point_r": (0.30, -1.55),
         "point_l": (1.55, -0.30), "cheek": (-2.35, 2.35), "belly": (-0.95, 0.95), "eyes": (-2.65, 2.65)}
    back_arms = arms not in ("hold", "cheek", "belly", "eyes")
    la, ra = L[arms]
    if back_arms:
        arm(-1, la); arm(1, ra)
    if shirt:
        rrect(c, -44, -128, 88, 16, 8, mixc(shirt, "#000000", 0.12))
    if scarf:
        rrect(c, -48, -136, 96, 22, 11, scarf); rrect(c, 16, -126, 24, 52, 9, mixc(scarf, "#000000", 0.1))
    # bas
    c.save(); c.translate(0, -184)
    c.rotate({"sad": 0.0, "think": 0.12}.get(mood, 0.025 * math.sin(t * 1.3)))
    ball(c, 0, 0, 76, 66, W_, dark="#E0DAF2", line=LN)
    for dx, dy, r in ((-10, -62, 13), (6, -68, 15), (18, -60, 11)):
        ball(c, dx, dy, r, r, W_, dark="#E4DFF4")
    for sx in (-1, 1):
        ell(c, sx * 49, 20, 17, 11, "#FF9DBA", 0.6)
    blink = (t + 0.4) % 3.4 < 0.12
    lx, ly = look
    if mood == "think": lx, ly = 4, -5
    if mood == "sad": ly = 3
    for sx in (-1, 1):
        _eye(c, sx * 28, -6, mood, blink, lx, ly)
    # kaslar
    if mood == "sad":
        for sx in (-1, 1): curve(c, [(sx * 42, -24), (sx * 34, -28), (sx * 24, -33), (sx * 16, -36)], INK, 4)
    elif mood == "surprise":
        for sx in (-1, 1): curve(c, [(sx * 42, -34), (sx * 34, -42), (sx * 22, -42), (sx * 16, -36)], INK, 4)
    elif mood == "angry":
        for sx in (-1, 1): curve(c, [(sx * 44, -34), (sx * 34, -30), (sx * 24, -26), (sx * 14, -20)], INK, 5)
    elif mood == "think":
        curve(c, [(-42, -32), (-34, -34), (-24, -34), (-16, -30)], INK, 4); curve(c, [(16, -36), (24, -44), (34, -44), (42, -36)], INK, 4)
    # burun ve agiz
    ball(c, 0, 13, 10, 7, "#FF6F9C", "#FFB0C8", "#E4517F")
    if mouth > 0.05 or mood == "surprise" or mood == "laugh":
        op = mouth if mood != "surprise" else max(0.55, mouth)
        if mood == "laugh": op = max(0.75, mouth)
        rx, ry = 13 + 5 * op, 4 + 15 * op
        ell(c, 0, 26 + ry * 0.5, rx, ry, "#8E2F52")
        ell(c, 0, 26 + ry * 0.95, rx * 0.62, ry * 0.45, "#FF7C9E")
        if op > 0.3: rrect(c, -7, 26 + ry * 0.5 - ry, 14, 8, 3, "#FFFFFF")
    elif mood in ("sad", "angry"):
        curve(c, [(-14, 37), (-7, 27), (7, 27), (14, 37)], INK, 4)
    elif mood == "sleepy" or mood == "sleep":
        ell(c, 0, 31, 5, 6, "#8E2F52")
    else:
        curve(c, [(0, 20), (-2, 36), (-16, 36), (-20, 26)], INK, 4); curve(c, [(0, 20), (2, 36), (16, 36), (20, 26)], INK, 4)
    for sx in (-1, 1):
        for dy, ey in ((14, 8), (22, 24)):
            curve(c, [(sx * 46, dy), (sx * 62, dy), (sx * 76, ey), (sx * 88, ey)], "#A79FC4", 2.2, 0.8)
    if mood == "sad":
        k = (t * 0.8) % 1
        kit.raindrop(c, -38, 14 + 42 * k, 0.55, "#6FC0FF", 1 - k * 0.5)
    c.restore()
    if hold is not None:
        hold(c)
    if not back_arms:
        arm(-1, la, 42); arm(1, ra, 42)
    c.restore()

# ------------------------------------------------------------------ Tospik (kaplumbaga)
def tospik(c, x, y, s=1.0, t=0.0, mouth=0.0, mood="happy", flip=False, walk=None, shell="#3FAE8C", hat=None):
    """ayaklar (x,y); ~170*s yuksek, saga bakar"""
    c.save(); c.translate(x, y); shadow(c, 0, 0, 115 * s, 0.2); c.scale(-s if flip else s, s)
    skin = "#B7E36A"; ln = "#7BA63C"
    for i, lx in enumerate((-70, -20, 30, 68)):
        dx = math.sin(walk + i * 1.6) * 8 if walk is not None else 0
        ball(c, lx + dx, -16, 22, 22, skin, line=ln)
    ball(c, -108, -38, 20, 12, skin, line=ln)
    c.new_path(); c.move_to(-105, -34); c.curve_to(-108, -160, 80, -170, 82, -34); c.close_path()
    g = cairo.RadialGradient(-35, -115, 8, -10, -70, 130)
    g.add_color_stop_rgb(0, *rgb(mixc(shell, "#FFFFFF", 0.4))); g.add_color_stop_rgb(1, *rgb(mixc(shell, "#103040", 0.2)))
    c.set_source(g); c.fill_preserve(); col(c, mixc(shell, "#000000", 0.3)); c.set_line_width(4); c.stroke()
    for px, py, r in ((-12, -102, 25), (-62, -72, 18), (40, -72, 19)):
        ball(c, px, py, r, r * 0.85, mixc(shell, "#FFE680", 0.35))
    rrect(c, -108, -44, 196, 20, 10, "#F3D27A", 1, "#C99A3C", 3)
    hy = -92 + 3 * math.sin(t * 2.1)
    ball(c, 102, hy, 46, 44, skin, line=ln)
    ell(c, 122, hy + 14, 11, 7, "#FF9DBA", 0.7)
    blink = (t + 1.3) % 3.7 < 0.12
    for ex in (92, 120):
        if blink or mood == "sleep": curve(c, [(ex - 8, hy - 10), (ex - 3, hy - 3), (ex + 3, hy - 3), (ex + 8, hy - 10)], INK, 3.5)
        else:
            ell(c, ex, hy - 11, 9.5, 12, "#FFFFFF"); ell(c, ex + 1.5, hy - 10, 6.5, 8.5, INK); ell(c, ex + 3.5, hy - 14, 2.6, 2.8, "#FFFFFF")
    if mouth > 0.05:
        ell(c, 108, hy + 16 + 3 * mouth, 10, 3 + 9 * mouth, "#8E2F52")
    else:
        curve(c, [(94, hy + 12), (101, hy + 22), (114, hy + 22), (121, hy + 10)], INK, 3.5)
    if hat: hat(c, 102, hy - 42)
    c.restore()

# ------------------------------------------------------------------ Mavis (akvaryum kavanozu)
def fishbowl(f, x, y, r=70, t=0.0, stand=True):
    """(x,y)=kavanoz merkezi"""
    c = f.c
    if stand:
        shadow(c, x, y + r * 0.98, r * 0.95, 0.22)
    ell(c, x, y, r, r, "#CDEEFF", 0.55)
    c.save(); c.new_sub_path(); c.arc(x, y, r - 4, 0, 6.29); c.clip()
    lin(c, x, y - r * 0.55, x, y + r, [(0, "#8FDBFF"), (1, "#3C9FE8")]); c.rectangle(x - r, y - r * 0.55, 2 * r, 2 * r); c.fill()
    ell(c, x - r * 0.4, y + r * 0.85, r * 0.3, r * 0.16, "#F3D27A"); ell(c, x + r * 0.2, y + r * 0.9, r * 0.45, r * 0.18, "#E9C266")
    sx = math.sin(t * 0.9)
    kit.fish(f, x + sx * r * 0.2, y + r * 0.14 + math.sin(t * 2.2) * r * 0.08, r / 135, "#2E9BFF", t, flip=math.cos(t * 0.9) < 0, fin="#7FD4FF")
    for i in range(4):
        k = (t * 0.5 + i * 0.27) % 1
        ell(c, x + r * 0.45 + 5 * math.sin(t * 3 + i), y + r * 0.6 - k * r, 4 + i % 2 * 2, 4 + i % 2 * 2, "#FFFFFF", 0.7 * (1 - k))
    c.restore()
    col(c, "#FFFFFF", 0.95); c.set_line_width(5); c.new_sub_path(); c.arc(x, y, r, 0, 6.29); c.stroke()
    rrect(c, x - r * 0.55, y - r - 9, r * 1.1, 18, 9, "#FFFFFF", 0.95, "#9CCBEA", 3)
    curve(c, [(x - r * 0.72, y - r * 0.1), (x - r * 0.72, y - r * 0.45), (x - r * 0.5, y - r * 0.68), (x - r * 0.2, y - r * 0.76)], "#FFFFFF", 8, 0.8)

# ------------------------------------------------------------------ yazi / kart / gecis
def plate_text(c, s, x, y, size, color="#5B3FA8", k=1.0, bg="#FFFFFF"):
    if k <= 0.02: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]
    rrect(c, -w / 2 - 34, -size * 0.98 + 8, w + 68, size * 1.34, size * 0.55, "#000000", 0.14)
    rrect(c, -w / 2 - 34, -size * 0.98, w + 68, size * 1.34, size * 0.55, bg, 1, color, 6)
    text(c, s, 0, size * 0.02, size, color)
    c.restore()

def card(c, x, y, r, k=1.0, color="#FFFFFF", ring="#FFB800"):
    if k <= 0.02: return False
    ell(c, x + 6, y + 10, r * k, r * k, "#000000", 0.16)
    ball(c, x, y, r * k, r * k, color, "#FFFFFF", mixc(color, "#6A4AA0", 0.1), ring, 8 * k)
    return True

def iris(c, k, color="#FF8FB1", cx=None, cy=None):
    """k=1 tamamen acik, k=0 tamamen kapali; kare boyutunu tuvalden alir (yatay ve dikey)"""
    if k >= 0.999: return
    c.save(); c.identity_matrix()
    x1, y1, x2, y2 = c.clip_extents(); w, h = x2 - x1, y2 - y1
    cx = w / 2 if cx is None else cx; cy = h / 2 if cy is None else cy
    R = math.hypot(w, h) * 0.62
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(0, 0, w, h)
    r = max(0.0, R * ease_io(k))
    if r > 0.5:
        c.new_sub_path(); c.arc(cx, cy, r, 0, 6.29)
    col(c, color); c.fill()
    if r > 0.5:
        c.arc(cx, cy, r + 9, 0, 6.29); col(c, "#FFFFFF", 0.9); c.set_line_width(14); c.stroke()
    c.restore()

# ------------------------------------------------------------------ sahne sarici (agiz = ses zarfi)
_env = {}
def _envelope(line):
    e = _env.get(line)
    if e is None:
        a = kit.tts_lines([line])[line]; hop_ = kit.SR // 30
        rms = np.array([np.sqrt(np.mean(a[i:i + hop_] ** 2)) for i in range(0, len(a), hop_)])
        e = np.clip(rms / max(1e-6, np.percentile(rms, 92)), 0, 1); _env[line] = e
    return e

class Ctx:
    def __init__(s, f, t, dur, cues, lines):
        s.f, s.c, s.t, s.dur, s.cues, s.lines = f, f.c, t, dur, cues, lines
    def at(s, i, off=0.0):
        """i. cumlenin baslangic zamani (+off)"""
        return s.cues[min(i, len(s.cues) - 1)] + off
    def end(s, i):
        return s.cues[i] + s.cues.lens[i]
    def since(s, i, off=0.0):
        return s.t - s.at(i, off)
    @property
    def m(s):
        for i, (c0, l) in enumerate(zip(s.cues, s.cues.lens)):
            if c0 <= s.t < c0 + l:
                e = _envelope(s.lines[i]); j = int((s.t - c0) * 30)
                return float(e[min(j, len(e) - 1)]) * 0.9
        return 0.0

def scene(lines, fn, gaps=None, lead=0.6, tail=0.8, sfx=None, min_dur=0.0, wipe="#FF8FB1", trans=True):
    for ln in lines: pass
    def draw(f, t, dur, cues):
        x = Ctx(f, t, dur, cues, lines)
        x.c.save(); fn(x); x.c.restore()
        if trans:
            k = min(seg(t, 0, 0.45), 1 - seg(t, dur - 0.42, dur - 0.02))
            iris(x.c, k, wipe)
    s = [("0.02", None)]
    return kit.Scene(lines, draw, gaps, lead, tail, sfx or [], min_dur)

def title_scene(title, sub_line, lines, pal="gun", accent="#5B3FA8", extra=None, sun_xy=(1120, 120)):
    """acilis: harfler ziplayarak gelir, Pamuk ve Tospik el sallar"""
    def fn(x):
        c, t = x.c, x.t
        camera(c, 1.10 - 0.10 * ease_io(seg(t, 0, 3.0)), W / 2, H * 0.62)
        outdoor(c, t, pal, sun_xy=sun_xy)
        flowers(c, t, ((90, 660, "#FF6B8B"), (200, 700, "#FFFFFF"), (1080, 665, "#C084FC"), (1190, 705, "#FF9F43")))
        butterfly(c, t, 250, 330, "#FF8FC0", 0.3); butterfly(c, t, 1010, 360, "#7FB8FF", 2.4)
        lift, sq = hop(t, 0.9, 80, 0.6, 2)
        pamuk(c, 300, 660, 1.0, t, "happy", "wave", x.m, lift, sq)
        fishbowl(x.f, 650, 600, 74, t)
        walk_in = 1 - ease_out(seg(t, 0.2, 2.2))
        tospik(c, 1000 + 420 * walk_in, 662, 1.0, t, 0.0, flip=True, walk=t * 9 if walk_in > 0.01 else None)
        cols = ["#FF4D6D", "#FF9F1C", "#F5B800", "#22B573", "#2E8BFF", "#9B5DE5"]
        size = 92
        c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        while c.text_extents(title)[4] > 1150:
            size -= 4; c.set_font_size(size)
        total = c.text_extents(title)[4]; x0 = W / 2 - total / 2; n = 0
        for i, ch in enumerate(title):
            if ch == " ": continue
            adv = c.text_extents(title[:i])[4]; cw = c.text_extents(ch)[4]
            k = pop(t, 0.35 + i * 0.06, 0.5)
            if k > 0.02:
                c.save(); c.translate(x0 + adv + cw / 2, 165 + 7 * math.sin(t * 4 + i * 0.6)); c.scale(k, k)
                text(c, ch, 0, 4, size, "#2A1B4A", a=0.18)
                text(c, ch, 0, 0, size, cols[n % 6], "#FFFFFF", 12); c.restore()
            n += 1
        plate_text(c, sub_line, W / 2, 268, 40, accent, pop(t, 1.6, 0.5))
        if extra: extra(x)
    return scene(lines, fn, lead=1.3, tail=0.8, sfx=[(0.35, "pop"), (0.6, "pop"), (0.85, "pop"), (1.6, "ding")])

def outro_scene(lines, pal="gun", night=False):
    def fn(x):
        c, t = x.c, x.t
        camera(c, 1.0 + 0.08 * ease_io(seg(t, 0, x.dur)), W / 2, H * 0.6)
        outdoor(c, t, pal)
        flowers(c, t, ((110, 670, "#FF6B8B"), (260, 705, "#FFD93B"), (1040, 680, "#FFFFFF"), (1180, 700, "#C084FC")))
        butterfly(c, t, 640, 250, "#FFB443", 1.0, 320)
        lift, sq = hop(t, x.at(1) if len(x.cues) > 1 else 1.0, 60, 0.55, 3)
        pamuk(c, 520, 655, 1.15, t, "happy", "wave", x.m, lift, sq)
        tospik(c, 870, 660, 1.05, t, 0.0, flip=True)
        fishbowl(x.f, 310, 600, 68, t)
        for i in range(7):
            kit.heart(c, 250 + i * 130, 190 + 26 * math.sin(t * 2 + i), 0.45 * pop(t, 0.5 + i * 0.12), ("#FF6B8B", "#FF9F1C", "#2EC27E", "#2E9BFF")[i % 4])
        c.identity_matrix(); plate_text(c, "Görüşürüz!", W / 2, 120, 76, "#E0457B", pop(t, 0.4))
    return scene(lines, fn, lead=0.6, tail=2.2, sfx=[(0.4, "ding")])

# ------------------------------------------------------------------ muzik: bas + akor + zil melodisi (ozgun, tekrar eden motif)
def music_bed(dur, seed, root=261.63, bpm=None):
    SR = kit.SR; bpm = bpm or kit.MUSIC_BPM
    rng = random.Random(seed); n = int(dur * SR); out = np.zeros(n + SR * 3, np.float32)
    beat = 60.0 / bpm
    def note(freq, at, ln, amp, kind):
        i0 = int(at * SR)
        if i0 >= n: return
        tl = np.arange(int(ln * SR)) / SR
        if kind == "bell":
            s = (np.sin(2 * np.pi * freq * tl) + 0.35 * np.sin(2 * np.pi * freq * 2.0 * tl) * np.exp(-tl * 9)
                 + 0.12 * np.sin(2 * np.pi * freq * 4.02 * tl) * np.exp(-tl * 14)) * np.exp(-tl * 6) * np.minimum(1, tl / 0.006)
        elif kind == "bass":
            s = (np.sin(2 * np.pi * freq * tl) + 0.2 * np.sin(4 * np.pi * freq * tl)) * np.exp(-tl * 3.2) * np.minimum(1, tl / 0.012)
        elif kind == "pluck":
            s = (2 / np.pi) * np.arcsin(np.sin(2 * np.pi * freq * tl)) * np.exp(-tl * 9) * np.minimum(1, tl / 0.004)
        else:  # tik
            s = np.random.default_rng(int(at * 1000) + seed).uniform(-1, 1, len(tl)) * np.exp(-tl * 90)
        s *= np.minimum(1, (ln - tl) / 0.02)
        out[i0:i0 + len(tl)] += (s * amp).astype(np.float32)
    hz = lambda semi: root * 2 ** (semi / 12)
    prog_a = [(0, 4, 7), (-5, -1, 2), (-3, 0, 4), (-7, -3, 0)]
    prog_b = [(-7, -3, 0), (-5, -1, 2), (-8, -5, -1), (-3, 0, 4)]
    penta = [0, 2, 4, 7, 9, 12, 14, 16]
    def motif(chord):
        m, idx = [], rng.choice([2, 3, 4])
        for k in range(8):
            if k in (0, 4):
                tones = [p for p in penta if p % 12 in [c % 12 for c in chord]] or penta
                v = min(tones, key=lambda p: abs(p - penta[idx])); idx = penta.index(v); m.append(v)
            elif rng.random() < 0.55:
                idx = int(clamp(idx + rng.choice([-2, -1, 1, 1, 2]), 0, len(penta) - 1)); m.append(penta[idx])
            else:
                m.append(None)
        return m
    ma = [motif(ch) for ch in prog_a]; mb = [motif(ch) for ch in prog_b]
    bar = 0; t = 0.0
    while t < dur:
        sec = (bar // 4) % 4; use_b = sec == 2
        prog, mel = (prog_b, mb) if use_b else (prog_a, ma)
        ch = prog[bar % 4]
        for b in range(4):
            tb = t + b * beat
            if b in (0, 2): note(hz(ch[0] if b == 0 else ch[2]) / 4, tb, beat * 1.3, 0.11, "bass")
            else:
                for j, semi in enumerate(ch): note(hz(semi), tb + j * 0.012, beat * 0.6, 0.028, "pluck")
            note(0, tb + beat / 2, 0.05, 0.018, "tik")
        for k, v in enumerate(mel[bar % 4]):
            if v is not None and kit.MUSIC_MEL > 0:
                note(hz(v) * (1 if sec != 3 else 2), t + k * beat / 2, beat * 1.1, 0.075 if sec != 3 else 0.05, "bell")
        t += 4 * beat; bar += 1
    fo = int(2.5 * SR); out[max(0, n - fo):n] *= np.linspace(1, 0, min(fo, n))
    return out[:n]

kit.music_bed = music_bed
kit.MUSIC_BPM = 100

def _whoosh(dur=0.45):
    n = int(dur * kit.SR); t = np.arange(n) / kit.SR
    x = np.random.default_rng(1).uniform(-1, 1, n).astype(np.float32)
    k = np.ones(24) / 24; x = np.convolve(x, k, mode="same")
    return (x * np.sin(np.pi * t / dur) ** 2 * 0.55).astype(np.float32)

def _chime(dur=1.2):
    n = int(dur * kit.SR); t = np.arange(n) / kit.SR; s = np.zeros(n)
    for i, fq in enumerate((784, 988, 1175, 1568)):
        tt = np.clip(t - i * 0.09, 0, None); s += np.sin(2 * np.pi * fq * tt) * np.exp(-tt * 5) * (t >= i * 0.09)
    return (s * 0.2).astype(np.float32)

def _splash(dur=0.6):
    n = int(dur * kit.SR); t = np.arange(n) / kit.SR
    x = np.random.default_rng(2).uniform(-1, 1, n)
    x = np.convolve(x, np.ones(6) / 6, mode="same")
    return (x * np.exp(-t * 7) * np.minimum(1, t / 0.02) * 0.5).astype(np.float32)

kit.SFX.update({"whoosh": _whoosh, "chime": _chime, "splash": _splash})
