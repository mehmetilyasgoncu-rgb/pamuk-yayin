import math, os, subprocess, hashlib, wave, random, json
import numpy as np
import cairocffi as cairo

FONT = "DejaVu Sans"
FPS = 30

# ---------- helpers ----------
def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def lerp(a, b, t):
    return a + (b - a) * t

def ease_out(t):
    t = clamp(t); return 1 - (1 - t) ** 3

def ease_io(t):
    t = clamp(t); return t * t * (3 - 2 * t)

def back(t, s=1.9):
    t = clamp(t) - 1
    return t * t * ((s + 1) * t + s) + 1

def seg(t, a, b):
    """0..1 progress of t between a and b"""
    return clamp((t - a) / max(1e-6, (b - a)))

def col(c, h, a=1.0):
    h = h.lstrip('#')
    if len(h) == 8:
        a *= int(h[6:8], 16) / 255
    c.set_source_rgba(*rgb(h[:6]), a)

class Frame:
    def __init__(s, W, H):
        s.W, s.H = W, H
        s.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        s.c = cairo.Context(s.surf)

    def bytes(s):
        s.surf.flush()
        return bytes(s.surf.get_data())

# ---------- primitives ----------
def ell(c, x, y, rx, ry, color, a=1.0, line=None, lw=4):
    c.save(); c.translate(x, y); c.scale(max(rx, 0.01), max(ry, 0.01))
    c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    col(c, color, a)
    if line:
        c.fill_preserve(); col(c, line); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def rrect(c, x, y, w, h, r, color, a=1.0, line=None, lw=4):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()
    col(c, color, a)
    if line:
        c.fill_preserve(); col(c, line); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def poly(c, pts, color, a=1.0, line=None, lw=4):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); col(c, color, a)
    if line:
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.fill_preserve(); col(c, line); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def star_pts(x, y, r, rot=0, n=5, inner=0.45):
    pts = []
    for i in range(n * 2):
        rr = r if i % 2 == 0 else r * inner
        ang = rot - math.pi / 2 + i * math.pi / n
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    return pts

def star(c, x, y, r, color, rot=0, line=None, lw=4):
    poly(c, star_pts(x, y, r, rot), color, 1.0, line, lw)

def text(c, s, x, y, size, color="#FFFFFF", outline=None, ow=0, align="c", a=1.0):
    if size < 2:
        return
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    w = c.text_extents(s)[4]
    x0 = x - w / 2 if align == "c" else (x if align == "l" else x - w)
    c.move_to(x0, y)
    if outline and ow:
        c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND)
        col(c, outline, a); c.set_line_width(ow * 2); c.stroke_preserve()
        col(c, color, a); c.fill()
    else:
        col(c, color, a); c.show_text(s)

def vgrad(f, stops, y0=0, y1=None):
    c = f.c; y1 = f.H if y1 is None else y1
    g = cairo.LinearGradient(0, y0, 0, y1)
    for o, h in stops:
        g.add_color_stop_rgb(o, *rgb(h))
    c.set_source(g); c.rectangle(0, y0, f.W, y1 - y0); c.fill()

def rgrad_ell(c, x, y, rx, ry, c1, c2):
    c.save(); c.translate(x, y); c.scale(rx, ry)
    g = cairo.RadialGradient(-0.3, -0.3, 0.05, 0, 0, 1)
    g.add_color_stop_rgb(0, *rgb(c1)); g.add_color_stop_rgb(1, *rgb(c2))
    c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source(g); c.fill(); c.restore()

# ---------- scenery ----------
def cloud(c, x, y, s=1.0, a=0.95):
    for dx, dy, r in ((-50, 6, 34), (-12, -12, 44), (32, -2, 38), (66, 10, 28)):
        ell(c, x + dx * s, y + dy * s, r * s, r * s * 0.85, "#FFFFFF", a)
    rrect(c, x - 78 * s, y + 6 * s, 170 * s, 30 * s, 15 * s, "#FFFFFF", a)

def clouds(f, t, n=3, y0=110, speed=14, s=1.0):
    for i in range(n):
        x = (i * (f.W / n) + t * speed * (1 + i * 0.3) + 80) % (f.W + 300) - 150
        cloud(f.c, x, y0 + (i % 2) * 70 + i * 12, s * (0.9 + 0.15 * i))

def hill(f, base, amp, freq, phase, color):
    c = f.c; c.new_path(); c.move_to(0, f.H)
    for x in range(0, f.W + 24, 24):
        c.line_to(x, base + amp * math.sin(x * freq + phase))
    c.line_to(f.W, f.H); c.close_path(); col(c, color); c.fill()

def sun(c, x, y, r, t=0, color="#FFD93B", ray="#FFE680"):
    for i in range(12):
        ang = t * 0.5 + i * math.pi / 6
        c.save(); c.translate(x, y); c.rotate(ang)
        rrect(c, r * 1.25, -r * 0.1, r * 0.55, r * 0.2, r * 0.1, ray)
        c.restore()
    rgrad_ell(c, x, y, r, r, "#FFF4A8", color)

def flower(c, x, y, s, petal, t=0):
    sw = math.sin(t * 2 + x * 0.05) * 3 * s
    col(c, "#3FA34D"); c.set_line_width(5 * s); c.move_to(x, y); c.line_to(x + sw, y - 38 * s); c.stroke()
    for i in range(5):
        a = i * 2 * math.pi / 5
        ell(c, x + sw + math.cos(a) * 11 * s, y - 38 * s + math.sin(a) * 11 * s, 9 * s, 9 * s, petal)
    ell(c, x + sw, y - 38 * s, 7 * s, 7 * s, "#FFD93B")

def meadow(f, t, sky=("#7EC8FF", "#D4F0FF"), g1="#7AD56B", g2="#58BE55", flowers=True, horizon=0.62):
    vgrad(f, [(0, sky[0]), (1, sky[1])], 0, f.H * horizon + 40)
    hill(f, f.H * horizon, 18, 0.006, 1.0, g1)
    hill(f, f.H * (horizon + 0.12), 14, 0.009, 3.0, g2)
    if flowers:
        for i, (fx, fy, pc) in enumerate(((0.08, 0.8, "#FF6B8B"), (0.2, 0.9, "#FFFFFF"), (0.78, 0.84, "#FF9F43"),
                                          (0.9, 0.93, "#C084FC"), (0.64, 0.95, "#FF6B8B"), (0.34, 0.97, "#FFD93B"))):
            flower(f.c, f.W * fx, f.H * fy, f.H / 720 * 1.1, pc, t)

def bubbles(f, t, n=14, seed=3):
    rng = random.Random(seed)
    for i in range(n):
        x = rng.random() * f.W; sp = 25 + rng.random() * 40; r = 5 + rng.random() * 12
        y = f.H + 30 - ((t * sp + rng.random() * f.H) % (f.H + 60))
        x += math.sin(t * 1.5 + i) * 10
        ell(f.c, x, y, r, r, "#FFFFFF", 0.25, "#FFFFFF", 2)

def sparkles(f, t, cx, cy, r, n=8, color="#FFE066", size=14, seed=1):
    rng = random.Random(seed)
    for i in range(n):
        ang = rng.random() * 6.28; rad = r * (0.5 + 0.5 * rng.random())
        ph = (t * 1.2 + rng.random()) % 1.0
        sz = size * math.sin(ph * math.pi)
        if sz > 0.5:
            star(f.c, cx + math.cos(ang) * rad, cy + math.sin(ang) * rad, sz, color, t * 2)

# ---------- characters & objects ----------
def bunny(f, x, y, s=1.0, t=0.0, hop=0.0, wave=0.0, mouth=0.0, happy=True, body="#FFFFFF", look=0.0, hold=None, closed=False):
    """feet at (x,y); about 300*s tall"""
    c = f.c; c.save(); c.translate(x, y); c.scale(s, s)
    out = "#E3E3EE"
    ell(c, 0, -2, 74 * (1 - min(0.4, hop / s / 300)), 13, "#000000", 0.14)
    c.translate(0, -hop / s)
    for sx in (-1, 1):  # ears
        c.save(); c.translate(sx * 28, -205)
        c.rotate(sx * (0.14 + 0.07 * math.sin(t * 3 + sx) + (0.3 if hop > 0 else 0) * -sx * 0.0))
        ell(c, 0, -52, 21, 66, body, 1, out, 3); ell(c, 0, -46, 10, 48, "#FFB6C8")
        c.restore()
    ell(c, 0, -72, 64, 74, body, 1, out, 3)
    ell(c, 0, -62, 40, 48, "#FFF3F6")
    # arms
    ell(c, -58, -85, 14, 30, body, 1, out, 3)
    c.save(); c.translate(56, -112); c.rotate(-0.5 - wave * (0.5 + 0.5 * math.sin(t * 9)))
    ell(c, 0, 18, 14, 32, body, 1, out, 3); c.restore()
    if hold is not None:
        hold(c)
    ell(c, -32, -8, 32, 16, body, 1, out, 3); ell(c, 32, -8, 32, 16, body, 1, out, 3)
    ell(c, -32, -8, 17, 8, "#FFD1DC"); ell(c, 32, -8, 17, 8, "#FFD1DC")
    ell(c, 0, -172, 62, 54, body, 1, out, 3)
    ell(c, -37, -156, 12, 8, "#FFB0C3", 0.85); ell(c, 37, -156, 12, 8, "#FFB0C3", 0.85)
    blink = closed or (t % 3.3) < 0.13
    for sx in (-1, 1):
        ex = sx * 23 + look
        if blink:
            col(c, "#2B2B3A"); c.set_line_width(4); c.arc(ex, -176, 8, 0.2, math.pi - 0.2); c.stroke()
        else:
            ell(c, ex, -178, 9, 11, "#2B2B3A"); ell(c, ex + 3, -182, 3.2, 3.2, "#FFFFFF")
    ell(c, look * 0.5, -160, 8, 5.5, "#FF7FA3")
    col(c, "#2B2B3A"); c.set_line_width(3)
    if mouth > 0.05:
        ell(c, look * 0.5, -140, 14 + 4 * mouth, 4 + 13 * mouth, "#C23B5A", 1, "#2B2B3A", 3)
        ell(c, look * 0.5, -134 + 6 * mouth, 8, 4 * mouth, "#FF8FA8")
    else:
        c.move_to(look * 0.5, -154); c.line_to(look * 0.5, -149)
        c.arc(look * 0.5 - 8, -149, 8, 0, 1.9 if happy else 1.2); c.stroke()
        c.arc(look * 0.5 + 8, -149, 8, math.pi - 1.9 if happy else math.pi - 1.2, math.pi); c.stroke()
    c.restore()

def fish(f, x, y, s, color, t, flip=False, fin="#FFFFFF", mouth=0.0):
    c = f.c; c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    w = math.sin(t * 7) * 14
    poly(c, [(-52, 0), (-112, -38 + w), (-100, 0 + w * 0.5), (-112, 38 + w)], fin, 0.95, "#00000022", 2)
    poly(c, [(-18, -40), (10, -72 + w * 0.3), (30, -38)], fin, 0.95)
    ell(c, 0, 0, 72, 46, color, 1, "#00000026", 3)
    ell(c, 6, 14, 52, 24, "#FFFFFF", 0.35)
    ell(c, -22, -4, 8, 30, "#FFFFFF", 0.22)
    ell(c, 34, -12, 14, 14, "#FFFFFF"); ell(c, 37, -12, 7, 7, "#2B2B3A"); ell(c, 39, -15, 2.6, 2.6, "#FFFFFF")
    col(c, "#2B2B3A"); c.set_line_width(3.5)
    if mouth > 0.05:
        ell(c, 56, 12, 8, 4 + 6 * mouth, "#C23B5A")
    else:
        c.arc(48, 6, 14, 0.35, 1.5); c.stroke()
    ell(c, 24, 16, 8, 5, "#FF9DB5", 0.7)
    c.restore()

def apple(c, x, y, s, color="#E8283C", t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, -40)
    c.curve_to(22, -62, 74, -52, 68, 8); c.curve_to(63, 58, 22, 74, 0, 62)
    c.curve_to(-22, 74, -63, 58, -68, 8); c.curve_to(-74, -52, -22, -62, 0, -40); c.close_path()
    g = cairo.RadialGradient(-22, -10, 6, 0, 6, 78)
    g.add_color_stop_rgb(0, *rgb("#FF7A7A")); g.add_color_stop_rgb(1, *rgb(color))
    c.set_source(g); c.fill_preserve(); col(c, "#00000030"); c.set_line_width(3); c.stroke()
    ell(c, -34, -14, 10, 20, "#FFFFFF", 0.4)
    col(c, "#6B4423"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, -40); c.curve_to(2, -60, 8, -70, 14, -78); c.stroke()
    c.save(); c.translate(30, -66); c.rotate(-0.35); ell(c, 0, 0, 28, 12, "#4CAF50", 1, "#2E8A3E", 3); c.restore()
    c.restore()

def balloon(c, x, y, s, color, t=0, string=True, slen=1.0):
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 2 + x * 0.01) * 0.06); c.scale(s, s)
    if string:
        col(c, "#8A8A99"); c.set_line_width(3); c.move_to(0, 70); c.curve_to(-14 * slen, 70 + 40 * slen, 14 * slen, 70 + 70 * slen, 0, 70 + 120 * slen); c.stroke()
    rgrad_ell(c, 0, 0, 54, 68, "#FFFFFF", color)
    ell(c, 0, 0, 54, 68, "#00000000", 0)
    poly(c, [(0, 66), (-9, 82), (9, 82)], color)
    ell(c, -20, -26, 10, 18, "#FFFFFF", 0.45)
    c.restore()

def leaf(c, x, y, s, color="#2EAD4B", rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.move_to(-70, 0); c.curve_to(-30, -80, 40, -80, 80, 0); c.curve_to(40, 80, -30, 80, -70, 0); c.close_path()
    col(c, color); c.fill_preserve(); col(c, "#1F8A3A"); c.set_line_width(5); c.stroke()
    col(c, "#1F8A3A"); c.set_line_width(5); c.move_to(-70, 0); c.line_to(70, 0); c.stroke()
    c.set_line_width(3)
    for k in (-35, 0, 35):
        c.move_to(k, 0); c.line_to(k + 22, -26); c.move_to(k, 0); c.line_to(k + 22, 26)
    c.stroke(); c.restore()

def carrot(c, x, y, s, rot=0, bite=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for dx, r in ((-14, -0.35), (0, 0), (14, 0.35)):
        c.save(); c.translate(dx, -78); c.rotate(r); ell(c, 0, -22, 10, 28, "#3FB950", 1, "#2C8F3C", 3); c.restore()
    poly(c, [(-34, -80), (34, -80), (0, 120 * (1 - bite * 0.45))], "#FF8A1F", 1, "#E26A00", 4)
    col(c, "#E26A00"); c.set_line_width(3)
    for yy in (-40, -5, 30):
        c.move_to(-14, yy); c.line_to(2, yy + 3); c.stroke()
    c.restore()

def tree(c, x, y, s, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -18, -90, 36, 96, 8, "#8D5A32")
    for dx, dy, r in ((0, -170, 72), (-52, -120, 54), (52, -120, 54)):
        ell(c, dx + math.sin(t * 1.4) * 2, dy, r, r * 0.9, "#3FAE57", 1, "#2E8A43", 3)
    c.restore()

def house(c, x, y, s, wall="#FFC76B", roof="#E8553D", t=0, door="#8D5A32"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -190, 220, 190, 6, wall, 1, "#00000022", 3)
    poly(c, [(-135, -190), (135, -190), (0, -310)], roof, 1, "#00000022", 3)
    rrect(c, -30, -110, 60, 110, 8, door)
    ell(c, 16, -55, 5, 5, "#FFD93B")
    for sx in (-72, 72):
        rrect(c, sx - 24, -150, 48, 48, 6, "#BFE9FF", 1, "#FFFFFF", 5)
        col(c, "#FFFFFF"); c.set_line_width(4); c.move_to(sx, -150); c.line_to(sx, -102); c.move_to(sx - 24, -126); c.line_to(sx + 24, -126); c.stroke()
    c.restore()

def bird(f, x, y, s, color, t, flap=True, flip=False):
    c = f.c; c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    w = math.sin(t * 14) * 0.6 if flap else 0.0
    ell(c, 0, 0, 40, 30, color, 1, "#00000022", 3)
    ell(c, 24, -22, 22, 20, color, 1, "#00000022", 3)
    poly(c, [(40, -22), (62, -16), (40, -10)], "#FF9F1C")
    ell(c, 30, -26, 5, 5.5, "#2B2B3A"); ell(c, 31.5, -28, 1.8, 1.8, "#FFFFFF")
    poly(c, [(-36, 0), (-70, -6), (-66, 12)], "#00000033")
    c.save(); c.translate(-4, -8); c.rotate(-0.8 - w)
    ell(c, -16, 0, 34, 14, "#FFFFFF", 0.55, "#00000022", 2); c.restore()
    c.restore()

# ---------- audio ----------
SR = 22050

def synth_pop(dur=0.18, f0=520):
    n = int(dur * SR); t = np.arange(n) / SR
    fr = f0 * (1 + 1.8 * np.exp(-t * 28))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    return (np.sin(ph) * np.exp(-t * 22) * 0.5).astype(np.float32)

def synth_ding(dur=0.7):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 988 * t) * 0.5 + np.sin(2 * np.pi * 1318 * t) * 0.35
    return (s * np.exp(-t * 5) * 0.45).astype(np.float32)

def synth_boing(dur=0.3):
    n = int(dur * SR); t = np.arange(n) / SR
    fr = 260 + 140 * np.sin(2 * np.pi * 9 * t)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    return (np.sin(ph) * np.exp(-t * 9) * 0.4).astype(np.float32)

SFX = {"pop": synth_pop, "ding": synth_ding, "boing": synth_boing}

AMBIENT_VOL = 0.55

def synth_ambient(kind, dur, seed=1):
    """sakin arka plan sesleri (uyku videolari icin): rain, waves, wind, crickets"""
    from scipy.signal import butter, sosfilt
    n = int(dur * SR); rng = np.random.default_rng(seed); tt = np.arange(n) / SR
    def nz(lo, hi, order=2):
        x = rng.standard_normal(n).astype(np.float32)
        if lo is None:
            sos = butter(order, hi, btype="low", fs=SR, output="sos")
        else:
            sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos")
        return sosfilt(sos, x).astype(np.float32)
    if kind == "rain":
        y = nz(1400, 7500) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * tt + rng.random() * 6))
        y += nz(300, 900) * 0.25
        out = y / (np.sqrt(np.mean(y ** 2)) + 1e-6) * 0.045
    elif kind == "waves":
        env = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 9.0 + rng.random() * 6)) ** 2
        y = nz(None, 700) * env
        out = y / (np.sqrt(np.mean(y ** 2)) + 1e-6) * 0.05
    elif kind == "wind":
        env = 0.4 + 0.6 * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 13.0 + rng.random() * 6))
        y = nz(None, 420) * env
        out = y / (np.sqrt(np.mean(y ** 2)) + 1e-6) * 0.04
    elif kind == "crickets":
        out = np.zeros(n, np.float32)
        t0 = 0.0
        while t0 < dur - 0.3:
            for k in range(3):
                i0 = int((t0 + k * 0.085) * SR); L = int(0.05 * SR)
                if i0 + L < n:
                    tl = np.arange(L) / SR
                    out[i0:i0 + L] += (np.sin(2 * np.pi * 4300 * tl) * np.sin(np.pi * tl / 0.05) * 0.018).astype(np.float32)
            t0 += 0.55 + rng.random() * 0.6 + (1.8 if rng.random() < 0.25 else 0)
    else:
        raise ValueError(kind)
    f = int(min(1.5, dur / 3) * SR)
    out[:f] *= np.linspace(0, 1, f); out[-f:] *= np.linspace(1, 0, f)
    return out.astype(np.float32)

RHYTHM = False    # True: sarki/tekerleme videolarinda davul (kick, pop, hat) ekler (ep dosyasinda kit.RHYTHM = True)
PERC_VOL = 0.55

def rhythm_track(total, bpm):
    from scipy.signal import butter, sosfilt
    n = int(total * SR); out = np.zeros(n, np.float32); beat = 60.0 / bpm
    rng = np.random.default_rng(3)
    L = int(0.22 * SR); tl = np.arange(L) / SR
    kick = (np.sin(2 * np.pi * np.cumsum(46 + 95 * np.exp(-tl * 30)) / SR) * np.exp(-tl * 14) * 0.9).astype(np.float32)
    hat_n = rng.standard_normal(int(0.06 * SR)).astype(np.float32)
    hat = sosfilt(butter(2, 6500, btype="high", fs=SR, output="sos"), hat_n).astype(np.float32) * np.exp(-np.arange(len(hat_n)) / SR * 70) * 0.12
    snare_n = rng.standard_normal(int(0.12 * SR)).astype(np.float32)
    snare = sosfilt(butter(2, [1500, 5500], btype="band", fs=SR, output="sos"), snare_n).astype(np.float32) * np.exp(-np.arange(len(snare_n)) / SR * 30) * 0.30
    k = 0; tt = 0.0
    while tt < total - 0.3:
        i0 = int(tt * SR)
        if k % 2 == 0:
            out[i0:i0 + L] += kick[:max(0, n - i0)][:L] if False else kick[:min(L, n - i0)]
        else:
            m = min(len(snare), n - i0); out[i0:i0 + m] += snare[:m]
        h0 = int((tt + beat / 2) * SR); m = min(len(hat), max(0, n - h0))
        if m > 0: out[h0:h0 + m] += hat[:m]
        tt += beat; k += 1
    return out

MUSIC_BPM = 96   # konusmasiz/uyku videolari icin ep dosyasinda kit.MUSIC_BPM = 54 gibi yavaslatilabilir
MUSIC_MEL = 0.75  # melodi nota olasiligi (azaltinca daha sakin)

def music_bed(dur, seed, root=261.63, bpm=None):
    bpm = bpm or MUSIC_BPM
    rng = random.Random(seed); n = int(dur * SR); out = np.zeros(n, np.float32)
    beat = 60.0 / bpm; scale = [0, 2, 4, 7, 9, 12, 14]
    chords = [(0, 4, 7), (-3, 0, 4), (5, 9, 12), (-5, -1, 2)]
    idx = 3; k = 0; tt = 0.0
    while tt < dur:
        ch = chords[(int(tt / (beat * 4))) % 4]
        # pad on bar start
        if abs(tt % (beat * 4)) < 1e-6 or k == 0:
            for semi in ch:
                fq = root * 2 ** (semi / 12) / 2
                i0 = int(tt * SR); L = int(beat * 4 * SR)
                tl = np.arange(min(L, n - i0)) / SR
                env = np.minimum(1, tl / 0.3) * np.exp(-tl * 0.5)
                out[i0:i0 + len(tl)] += (np.sin(2 * np.pi * fq * tl) * env * 0.05).astype(np.float32)
        # melody
        if rng.random() < MUSIC_MEL:
            idx = max(0, min(len(scale) - 1, idx + rng.choice([-2, -1, -1, 0, 1, 1, 2])))
            fq = root * 2 ** (scale[idx] / 12)
            i0 = int(tt * SR); L = int(beat * 0.9 * SR)
            tl = np.arange(min(L, n - i0)) / SR
            if len(tl) > 0:
                env = np.minimum(1, tl / 0.01) * np.exp(-tl * 5)
                tri = (2 / np.pi) * np.arcsin(np.sin(2 * np.pi * fq * tl))
                out[i0:i0 + len(tl)] += (tri * env * 0.10).astype(np.float32)
        tt += beat / 2; k += 1
    return out

# ---------- TTS ----------
_tts = None
_yz = None
# Ses: "yazgi:female-01" = yazgı-tts-1 (Apache-2.0, 24 kHz, kullanıcının seçtiği neşeli kadın sesi).
# Ağırlıklar YAZGI_ROOT klasöründe olmalı (config.json, model.pt, codec.pt, voices/*.npz).
# Eski Piper sesleri ("fettah", "fahrettin") kullanıcı tarafından REDDEDİLDİ; sessizce geri dönme, ağırlık yoksa hata ver.
VOICE = "yazgi:female-01"
YAZGI_ROOT = os.environ.get("YAZGI_ROOT", "/home/claude/yz_model")

def _yazgi_say(tx, voice, seed=7):
    global _yz
    if _yz is None:
        if not os.path.exists(os.path.join(YAZGI_ROOT, "model.pt")):
            raise RuntimeError("yazgi ses modeli yok: %s/model.pt bulunamadi (GOREV.md 'Ses' bolumune bak)" % YAZGI_ROOT)
        from yazgi_tts import YazgiTTS
        _yz = YazgiTTS(YAZGI_ROOT)
    from scipy.signal import resample_poly
    a = np.asarray(_yz.say(tx, voice=voice, seed=seed), np.float32)
    return resample_poly(a, 147, 160).astype(np.float32)   # 24000 -> 22050 (SR)

def tts_lines(texts, cache="/home/claude/work/tts_cache", speed=0.92, pitch=1.0):
    global _tts
    os.makedirs(cache, exist_ok=True)
    res = {}
    for tx in texts:
        key = hashlib.md5((VOICE + tx + str(speed) + str(pitch)).encode()).hexdigest()
        p = os.path.join(cache, key + ".npy")
        if os.path.exists(p):
            res[tx] = np.load(p); continue
        if VOICE.startswith("yazgi:"):
            s = _yazgi_say(tx, VOICE.split(":", 1)[1])
        else:
            if _tts is None:
                import sherpa_onnx
                M = f"/home/claude/tts/vits-piper-tr_TR-{VOICE}-medium"
                cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
                    vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=f"{M}/tr_TR-{VOICE}-medium.onnx",
                                                               tokens=f"{M}/tokens.txt", data_dir=f"{M}/espeak-ng-data"),
                    num_threads=2))
                _tts = sherpa_onnx.OfflineTts(cfg)
            a = _tts.generate(tx, sid=0, speed=speed)
            s = np.array(a.samples, np.float32)
            if a.sample_rate != SR:
                raise RuntimeError("unexpected sample rate %d" % a.sample_rate)
        s = s / max(1e-6, np.abs(s).max()) * 0.9
        f = int(0.01 * SR); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
        np.save(p, s); res[tx] = s
    return res

# ---------- scenes ----------
class Scene:
    def __init__(self, lines, draw, gaps=None, lead=0.5, tail=0.7, sfx=None, min_dur=0.0, name="", ambient=None):
        self.ambient = ambient   # "rain" | "waves" | "crickets" | "wind" | liste; uyku videolarinda arka plan sesi
        self.lines, self.draw, self.lead, self.tail = lines, draw, lead, tail
        self.gaps = gaps if gaps is not None else [0.35] * len(lines)
        self.sfx = sfx or []   # (cue_index or float seconds, name)
        self.min_dur, self.name = min_dur, name

class Cues(list):
    lens = []

def build_timeline(scenes, voice):
    t0 = 0.0; out = []
    for sc in scenes:
        cues = Cues(); cues.lens = []; t = sc.lead
        for ln, gp in zip(sc.lines, sc.gaps):
            cues.append(t); cues.lens.append(len(voice[ln]) / SR); t += len(voice[ln]) / SR + gp
        dur = max(sc.min_dur, t + sc.tail)
        out.append((t0, dur, cues)); t0 += dur
    return out, t0

_G = {}
def _render_scene(args):
    try:
        return _render_scene_ic(args)
    except Exception as e:
        raise RuntimeError('sahne %d: %r' % (args[0], e))

def _render_scene_ic(args):
    idx, path, W, H = args
    scenes, tl = _G["scenes"], _G["tl"]
    sc = scenes[idx]; _, dur, cues = tl[idx]
    n = int(round(dur * FPS)); f = Frame(W, H)
    tmp = path + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-pix_fmt", "yuv420p", "-g", "30", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(n):
        f.c.identity_matrix(); f.c.set_operator(cairo.OPERATOR_SOURCE); f.c.set_source_rgba(0, 0, 0, 1); f.c.paint()
        f.c.set_operator(cairo.OPERATOR_OVER)
        sc.draw(f, i / FPS, dur, cues)
        p.stdin.write(f.bytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError("ffmpeg failed scene %d" % idx)
    os.replace(tmp, path)
    return idx

def still(scenes, voice, idx, t, path, W, H):
    tl, _ = build_timeline(scenes, voice)
    f = Frame(W, H); _, dur, cues = tl[idx]
    f.c.set_source_rgba(0, 0, 0, 1); f.c.paint()
    scenes[idx].draw(f, t, dur, cues)
    f.surf.write_to_png(path)

def srt_time(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def build(name, scenes, W, H, seed, outdir="/home/claude/work/out", music_vol=0.5, procs=2, skip_render=False):
    import multiprocessing as mp
    os.makedirs(outdir, exist_ok=True); sd = f"{outdir}/{name}_scenes"; os.makedirs(sd, exist_ok=True)
    texts = sorted({ln for sc in scenes for ln in sc.lines})
    voice = tts_lines(texts)
    tl, total = build_timeline(scenes, voice)
    _G["scenes"], _G["tl"] = scenes, tl
    paths = [f"{sd}/s{i:02d}.mp4" for i in range(len(scenes))]
    if not skip_render:
        ctx = mp.get_context("fork")
        with ctx.Pool(procs) as pool:
            for r in pool.imap_unordered(_render_scene, [(i, p, W, H) for i, p in enumerate(paths)]):
                pass
    with open(f"{sd}/list.txt", "w") as fh:
        for p in paths:
            fh.write(f"file '{p}'\n")
    vid = f"{outdir}/{name}_video.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{sd}/list.txt",
                           "-c", "copy", vid + ".tmp.mp4"]); os.replace(vid + ".tmp.mp4", vid)
    # audio
    n = int(total * SR) + SR
    mix = np.zeros(n, np.float32)
    mix += music_bed(total + 1, seed, root=[261.63, 293.66, 246.94, 277.18, 329.63, 233.08][seed % 6])[:n] * music_vol
    srt = []; k = 1
    for sc, (t0, dur, cues) in zip(scenes, tl):
        for ln, cu in zip(sc.lines, cues):
            s = voice[ln]; i0 = int((t0 + cu) * SR); mix[i0:i0 + len(s)] += s * 0.95
            srt.append(f"{k}\n{srt_time(t0 + cu)} --> {srt_time(t0 + cu + len(s) / SR)}\n{ln}\n"); k += 1
        amb = getattr(sc, "ambient", None)
        if amb:
            for kk, kind in enumerate([amb] if isinstance(amb, str) else list(amb)):
                a = synth_ambient(kind, dur + 1.0, seed=seed * 7 + kk + int(t0))
                i0 = int(t0 * SR); a = a[:max(0, n - i0)]
                mix[i0:i0 + len(a)] += a * AMBIENT_VOL
        for when, nm in sc.sfx:
            tm = cues[when] if isinstance(when, int) else when
            fx = SFX[nm](); i0 = int((t0 + tm) * SR); mix[i0:i0 + len(fx)] += fx[:max(0, n - i0)] * 0.8
    if RHYTHM:
        mix += rhythm_track(total + 1, MUSIC_BPM)[:n] * PERC_VOL
    pk = np.abs(mix).max()
    if pk > 0.95:
        mix *= 0.95 / pk
    wav = f"{outdir}/{name}_audio.wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    final = f"{outdir}/{name}.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest",
                           "-movflags", "+faststart", final + ".tmp.mp4"]); os.replace(final + ".tmp.mp4", final)
    with open(f"{outdir}/{name}.srt", "w") as fh:
        fh.write("\n".join(srt))
    return final, total


def mouth(t, cues):
    for c0, l in zip(cues, cues.lens):
        if c0 <= t < c0 + l:
            return 0.45 + 0.4 * abs(math.sin(t * 15))
    return 0.0

def mixc(a, b, k):
    ra, rb = rgb(a[:7]), rgb(b[:7])
    return '#%02x%02x%02x' % tuple(int(255 * (x * (1 - k) + y * k)) for x, y in zip(ra, rb))

def rainbow_text(c, s, x, y, size, colors, outline="#FFFFFF", ow=8):
    if size < 2:
        return
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    total = c.text_extents(s)[4]; x0 = x - total / 2; k = 0
    for i, ch in enumerate(s):
        adv = c.text_extents(s[:i])[4]
        if ch == " ":
            continue
        text(c, ch, x0 + adv, y, size, colors[k % len(colors)], outline, ow, align="l"); k += 1


# ---------- yeni nesneler (2026-12-18): kalp, uzum, kurabiye, kutuk, semsiye, kar tanesi, damla, kardan adam, kedi, gri bulut ----------
def cloud_c(c, x, y, s=1.0, color="#FFFFFF", a=0.95):
    for dx, dy, r in ((-50, 6, 34), (-12, -12, 44), (32, -2, 38), (66, 10, 28)):
        ell(c, x + dx * s, y + dy * s, r * s, r * s * 0.85, color, a)
    rrect(c, x - 78 * s, y + 6 * s, 170 * s, 30 * s, 15 * s, color, a)

def heart(c, x, y, s=1.0, color="#FF6B8B", t=0):
    if s <= 0.02:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, 46)
    c.curve_to(-96, -14, -62, -84, 0, -36)
    c.curve_to(62, -84, 96, -14, 0, 46); c.close_path()
    col(c, color); c.fill_preserve(); col(c, "#00000030"); c.set_line_width(3); c.stroke()
    ell(c, -34, -36, 11, 16, "#FFFFFF", 0.45)
    c.restore()

def grapes(c, x, y, s=1.0, color="#8B3FD9", t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    col(c, "#6B4423"); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, -66); c.curve_to(2, -86, 8, -98, 16, -106); c.stroke()
    c.save(); c.translate(40, -100); c.rotate(-0.4); ell(c, 0, 0, 30, 13, "#4CAF50", 1, "#2E8A3E", 3); c.restore()
    for r, n in enumerate((4, 3, 2, 1)):
        for i in range(n):
            gx = (i - (n - 1) / 2) * 46; gy = -48 + r * 40
            ell(c, gx, gy, 25, 25, mixc(color, "#FFFFFF", 0.14 * ((i + r) % 2)), 1, "#00000030", 3)
            ell(c, gx - 8, gy - 9, 6, 8, "#FFFFFF", 0.5)
    c.restore()

def cookie(c, x, y, s=1.0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 80, 80, "#B07A45", 1, "#7A4E24", 4)
    ell(c, -8, -8, 62, 62, "#C58F55", 0.6)
    for cx_, cy_, r in ((-30, -28, 10), (14, -42, 9), (40, -6, 10), (-44, 14, 9), (2, 10, 11), (-8, 48, 9), (34, 36, 10)):
        ell(c, cx_, cy_, r, r * 0.85, "#4A2A12", 1)
    c.restore()

def logw(c, x, y, s=1.0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -20, 140, 105, 14, "#8B5A2B", 1, "#5A3A1A", 4)
    col(c, "#6B4423"); c.set_line_width(4)
    for lx in (-42, -10, 22, 50):
        c.move_to(lx, 0); c.line_to(lx + 4, 72)
    c.stroke()
    ell(c, 0, -20, 70, 30, "#C58F55", 1, "#5A3A1A", 4)
    for rx in (52, 36, 20, 7):
        ell(c, 0, -20, rx, rx * 0.43, "#00000000", 0, "#8B5A2B", 3)
    c.restore()

def umbrella(c, x, y, s=1.0, color="#E8283C", rot=0.0, pole=140, t=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    col(c, "#6B4423"); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, -10); c.line_to(0, pole); c.arc(-16, pole, 16, 0, math.pi); c.stroke()
    c.new_path(); c.move_to(-120, 0); c.arc(0, 0, 120, math.pi, 2 * math.pi)
    for i in range(4):
        c.arc(120 - 30 - 60 * i, 0, 30, 0, math.pi)
    c.close_path()
    col(c, color); c.fill_preserve(); col(c, "#00000030"); c.set_line_width(4); c.stroke()
    col(c, "#FFFFFF", 0.4); c.set_line_width(4)
    c.new_path(); c.move_to(0, -118); c.line_to(0, 0)
    for ex in (-60, 60):
        c.move_to(0, -118); c.curve_to(ex * 0.9, -90, ex, -40, ex, 0)
    c.stroke()
    c.restore()

def snowflake(c, x, y, r, rot=0.0, color="#FFFFFF", lw=None):
    c.save(); c.translate(x, y); c.rotate(rot)
    col(c, color); c.set_line_width(lw or max(2.0, r * 0.14)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        c.save(); c.rotate(i * math.pi / 3)
        c.move_to(0, 0); c.line_to(0, -r)
        c.move_to(0, -r * 0.55); c.line_to(-r * 0.25, -r * 0.8)
        c.move_to(0, -r * 0.55); c.line_to(r * 0.25, -r * 0.8)
        c.stroke(); c.restore()
    c.restore()

def raindrop(c, x, y, s=1.0, color="#4DA3FF", a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, -26); c.curve_to(6, -10, 14, 0, 14, 8); c.arc(0, 8, 14, 0, math.pi); c.curve_to(-14, 0, -6, -10, 0, -26); c.close_path()
    col(c, color, a); c.fill(); ell(c, -5, 6, 3.5, 5.5, "#FFFFFF", 0.6 * a); c.restore()

def snowman(c, x, y, s=1.0, t=0, scarf="#E8283C"):
    c.save(); c.translate(x, y); c.scale(s, s)
    col(c, "#8B5A2B"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-46, -140); c.line_to(-100, -176); c.move_to(46, -140); c.line_to(100, -170 + math.sin(t * 3) * 6); c.stroke()
    ell(c, 0, -52, 70, 66, "#FFFFFF", 1, "#B7CBE0", 4)
    ell(c, 0, -142, 52, 50, "#FFFFFF", 1, "#B7CBE0", 4)
    ell(c, 0, -216, 40, 38, "#FFFFFF", 1, "#B7CBE0", 4)
    for by in (-150, -128, -106): ell(c, 0, by, 6, 6, "#2B2B3A")
    for sx in (-1, 1): ell(c, sx * 14, -224, 4.5, 5.5, "#2B2B3A")
    poly(c, [(0, -216), (36, -210), (0, -205)], "#FF8A1F")
    col(c, "#2B2B3A"); c.set_line_width(3); c.arc(0, -204, 14, 0.4, math.pi - 0.4); c.stroke()
    rrect(c, -48, -190, 96, 20, 10, scarf); rrect(c, 20, -182, 22, 54, 8, scarf)
    rrect(c, -26, -278, 52, 38, 4, "#3B3B4F"); rrect(c, -40, -248, 80, 10, 4, "#3B3B4F")
    c.restore()

def cat(f, x, y, s=1.0, t=0.0, color="#FFAA3C", mouth=0.0, closed=False):
    c = f.c; c.save(); c.translate(x, y); c.scale(s, s)
    out = "#00000026"; dark = mixc(color, "#000000", 0.22)
    ell(c, 0, -2, 70, 12, "#000000", 0.14)
    col(c, color); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(48, -40); c.curve_to(112, -34 + math.sin(t * 4) * 8, 124, -110, 88, -132 + math.sin(t * 4) * 10); c.stroke()
    ell(c, 0, -52, 58, 52, color, 1, out, 3)
    ell(c, 0, -40, 32, 34, mixc(color, "#FFFFFF", 0.65))
    for sx in (-1, 1):
        ell(c, sx * 28, -8, 24, 14, color, 1, out, 3)
    for sx in (-1, 1):
        poly(c, [(sx * 18, -182), (sx * 68, -158), (sx * 56, -236)], color, 1, out, 3)
        poly(c, [(sx * 28, -186), (sx * 58, -170), (sx * 52, -216)], "#FFB6C8")
    ell(c, 0, -142, 64, 54, color, 1, out, 3)
    col(c, dark); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-14, 0, 14):
        c.move_to(dx, -194); c.line_to(dx * 0.8, -176)
    c.stroke()
    ell(c, 0, -122, 30, 20, mixc(color, "#FFFFFF", 0.7))
    for sx in (-1, 1): ell(c, sx * 42, -126, 11, 7, "#FF9DB5", 0.8)
    blink = closed or (t % 3.1) < 0.13
    for sx in (-1, 1):
        ex = sx * 25
        if blink:
            col(c, "#2B2B3A"); c.set_line_width(4); c.arc(ex, -150, 9, 0.2, math.pi - 0.2); c.stroke()
        else:
            ell(c, ex, -150, 10, 12, "#2B2B3A"); ell(c, ex + 3, -154, 3.4, 3.4, "#FFFFFF")
    poly(c, [(-8, -134), (8, -134), (0, -124)], "#FF7FA3")
    col(c, "#2B2B3A"); c.set_line_width(3)
    if mouth > 0.05:
        ell(c, 0, -109, 12 + 3 * mouth, 4 + 11 * mouth, "#C23B5A", 1, "#2B2B3A", 3)
    else:
        c.move_to(0, -124); c.line_to(0, -118)
        c.arc(-9, -118, 9, 0, 1.9); c.stroke()
        c.arc(9, -118, 9, math.pi - 1.9, math.pi); c.stroke()
    col(c, "#2B2B3A", 0.5); c.set_line_width(2.5)
    for sx in (-1, 1):
        for k, (dy, ey) in enumerate(((-128, -140), (-122, -122), (-116, -104))):
            c.move_to(sx * 44, dy); c.line_to(sx * 96, ey)
    c.stroke()
    c.restore()


# ---------- yeni nesneler (2026-12-24 c): muz (soyulabilir), cilek, portakal, karpuz, meyve suyu bardagi, sepet, tabak ----------
def banana(c, x, y, s=1.0, rot=0.0, peel=0.0, t=0):
    """yarim ay muz; peel 0..1: sapin ucundan kabuk acilir"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def body():
        c.new_path(); c.move_to(-70, -36)
        c.curve_to(-60, 64, 50, 90, 90, -18)
        c.curve_to(96, -22, 98, -30, 92, -34)
        c.curve_to(52, 20, -20, 30, -52, -44)
        c.close_path()
    body()
    if peel > 0.02:
        col(c, "#FFF3C9"); c.fill_preserve(); col(c, "#D9B84A"); c.set_line_width(4); c.stroke()
        # kabuk dilimleri (yaprak gibi) sap ucundan acilir
        for k, a0 in enumerate((-0.2, 0.55, 1.3)):
            c.save(); c.translate(-60, -36); c.rotate(lerp(0.55, 1.9 + 0.5 * k, ease_io(peel)))
            ell(c, 40, 0, 46, 14, "#FFE14D", 1, "#C99A00", 3)
            c.restore()
    else:
        g = cairo.LinearGradient(0, -40, 0, 70)
        g.add_color_stop_rgb(0, *rgb("#FFEB7A")); g.add_color_stop_rgb(1, *rgb("#FFD21F"))
        c.set_source(g); c.fill_preserve(); col(c, "#C99A00"); c.set_line_width(4); c.stroke()
        col(c, "#FFFFFF", 0.5); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(-44, 6); c.curve_to(-20, 44, 24, 54, 58, 28); c.stroke()
        col(c, "#C99A00", 0.55); c.set_line_width(3)
        c.new_path(); c.move_to(-38, -14); c.curve_to(-10, 20, 30, 28, 70, 0); c.stroke()
        # sap ve uc
        col(c, "#7A5A1E"); c.set_line_width(14); c.new_path(); c.move_to(-66, -36); c.line_to(-78, -54); c.stroke()
        ell(c, 92, -26, 7, 6, "#6B4A1A")
    c.restore()

def strawberry(c, x, y, s=1.0, t=0, crown=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, -44)
    c.curve_to(58, -62, 82, -4, 44, 38); c.curve_to(26, 60, 10, 74, 0, 74)
    c.curve_to(-10, 74, -26, 60, -44, 38); c.curve_to(-82, -4, -58, -62, 0, -44); c.close_path()
    g = cairo.RadialGradient(-22, -16, 6, 0, 10, 92)
    g.add_color_stop_rgb(0, *rgb("#FF8794")); g.add_color_stop_rgb(1, *rgb("#E8203C"))
    c.set_source(g); c.fill_preserve(); col(c, "#00000030"); c.set_line_width(3); c.stroke()
    ell(c, -34, -16, 9, 18, "#FFFFFF", 0.38)
    for sx, sy in ((-30, -18), (0, -24), (30, -18), (-40, 10), (-14, 2), (14, 2), (40, 10), (-26, 32), (0, 26), (26, 32), (-10, 52), (10, 52)):
        ell(c, sx, sy, 4, 6.5, "#FFE9A0", 1)
    if crown:
        for ang in (-1.15, -0.6, 0, 0.6, 1.15):
            c.save(); c.translate(0, -44); c.rotate(ang); ell(c, 0, -13, 10, 24, "#3FB950", 1, "#2C8F3C", 2.5); c.restore()
        col(c, "#2C8F3C"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(0, -44); c.line_to(2, -66); c.stroke()
    c.restore()

def orange(c, x, y, s=1.0, t=0, leafy=True, sx=1.0, sy=1.0):
    c.save(); c.translate(x, y); c.scale(s * sx, s * sy)
    rgrad_ell(c, 0, 0, 64, 62, "#FFD08A", "#FF8A1F")
    ell(c, 0, 0, 64, 62, "#00000000", 0, "#D86E00", 3)
    for dx, dy in ((-30, -10), (10, -30), (34, 8), (-12, 24), (24, 36), (-40, 22), (0, 0)):
        ell(c, dx, dy, 2.6, 2.2, "#D86E00", 0.4)
    ell(c, -26, -26, 9, 15, "#FFFFFF", 0.42)
    if leafy:
        ell(c, 0, -62, 6, 6, "#6B4423")
        c.save(); c.translate(16, -66); c.rotate(-0.4); ell(c, 0, 0, 28, 12, "#4CAF50", 1, "#2E8A3E", 3); c.restore()
    c.restore()

def watermelon_slice(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for r, color, ln in ((100, "#2E9E4A", "#1F7A36"), (90, "#E8F5D0", None), (80, "#FF5A66", None)):
        c.new_path(); c.arc(0, -30, r, 0, math.pi); c.close_path()
        col(c, color); c.fill_preserve() if ln else c.fill()
        if ln:
            col(c, ln); c.set_line_width(4); c.stroke()
    ell(c, -40, 0, 22, 8, "#FFFFFF", 0.22)
    for sx_, sy_ in ((-48, 6), (-20, 34), (10, 10), (30, 30), (55, 8), (-8, 38), (-52, -14), (36, -8)):
        c.save(); c.translate(sx_, sy_); c.rotate(0.3); ell(c, 0, 0, 5, 9, "#2B2B3A"); c.restore()
    c.restore()

def watermelon_whole(c, x, y, s=1.0, sx=1.0, sy=1.0):
    c.save(); c.translate(x, y); c.scale(s * sx, s * sy)
    rgrad_ell(c, 0, 0, 108, 88, "#6FD07F", "#2E9E4A")
    c.save(); c.new_path(); c.save(); c.scale(108, 88); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
    col(c, "#1F7A36", 0.55); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-72, -36, 0, 36, 72):
        c.new_path(); c.move_to(dx * 0.8, -88); c.curve_to(dx * 1.5, -30, dx * 1.5, 30, dx * 0.8, 88); c.stroke()
    c.restore()
    ell(c, 0, 0, 108, 88, "#00000000", 0, "#1F7A36", 3)
    ell(c, -44, -36, 18, 9, "#FFFFFF", 0.4)
    c.restore()

def juice_glass(c, x, y, s=1.0, fill=0.0, color="#FF9F1C", t=0):
    """(x,y) = camin tabani ortasi; yukseklik ~100*s"""
    c.save(); c.translate(x, y); c.scale(s, s)
    col(c, "#E8283C"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(14, -60); c.line_to(36, -132); c.stroke()
    def gl():
        c.new_path(); c.move_to(-46, -100); c.line_to(46, -100); c.line_to(36, -8)
        c.curve_to(36, 4, -36, 4, -36, -8); c.close_path()
    c.save(); gl(); c.clip()
    top = -100 + (1 - clamp(fill)) * 96
    g = cairo.LinearGradient(0, top, 0, 0)
    g.add_color_stop_rgb(0, *rgb("#FFC24D")); g.add_color_stop_rgb(1, *rgb(color))
    c.set_source(g); c.rectangle(-60, top, 120, 110); c.fill()
    col(c, "#FFFFFF", 0.35); c.rectangle(-60, top, 120, 4); c.fill()
    c.restore()
    gl(); col(c, "#BFE3FF", 0.22); c.fill_preserve(); col(c, "#FFFFFF", 0.85); c.set_line_width(4); c.stroke()
    col(c, "#FFFFFF", 0.7); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(-34, -86); c.line_to(-28, -30); c.stroke()
    c.restore()

def basket_back(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    col(c, "#9A6430"); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(-112, -66); c.curve_to(-120, -190, 120, -190, 112, -66); c.stroke()
    ell(c, 0, -70, 128, 24, "#6B4220")
    c.restore()

def basket_front(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-130, -70); c.line_to(130, -70); c.line_to(100, -8)
    c.curve_to(96, 4, -96, 4, -100, -8); c.close_path()
    col(c, "#D9A15B"); c.fill_preserve(); col(c, "#9A6430"); c.set_line_width(4); c.stroke()
    c.save(); c.new_path(); c.move_to(-130, -70); c.line_to(130, -70); c.line_to(100, -8); c.curve_to(96, 4, -96, 4, -100, -8); c.close_path(); c.clip()
    col(c, "#B87C3C", 0.7); c.set_line_width(4)
    for yy in (-52, -34, -16):
        c.new_path(); c.move_to(-140, yy); c.line_to(140, yy); c.stroke()
    for xx in range(-120, 130, 30):
        c.new_path(); c.move_to(xx, -70); c.line_to(xx * 0.78, 0); c.stroke()
    c.restore()
    rrect(c, -136, -82, 272, 20, 10, "#C28A4E", 1, "#9A6430", 4)
    c.restore()

def plate(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 8, 190, 46, "#000000", 0.12)
    ell(c, 0, 0, 190, 46, "#FFFFFF", 1, "#DADFF0", 4)
    ell(c, 0, 2, 140, 30, "#F1F4FF", 1, "#E2E7F5", 3)
    c.restore()

def orange_half(c, x, y, s=1.0, rot=0.0):
    """ortadan kesilmis portakal (kesit yuzu)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ell(c, 0, 0, 66, 64, "#FF9F2E", 1, "#D86E00", 3)
    ell(c, 0, 0, 58, 56, "#FFF1D0")
    ell(c, 0, 0, 50, 48, "#FFB13B")
    col(c, "#FFF1D0"); c.set_line_width(4)
    for i in range(8):
        a = i * math.pi / 4
        c.new_path(); c.move_to(0, 0); c.line_to(math.cos(a) * 50, math.sin(a) * 48); c.stroke()
    ell(c, 0, 0, 6, 6, "#FFF1D0")
    ell(c, -20, -22, 8, 12, "#FFFFFF", 0.35)
    c.restore()
