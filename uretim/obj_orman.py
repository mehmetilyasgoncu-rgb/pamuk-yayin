"""27 Aralik - "Ormanda Uyku Vakti" icin nesneler (gece ormani): agaclar, mantar, atesbocegi, kurbaga, ordek,
baykus, sincap, fener, yorgan. Yumusak yuvarlak sekiller, koyu kontur yok. sinema.py ustune kuruludur."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit
from kit import col, clamp, lerp, ease_io, seg, mixc


# ------------------------------------------------------------------ genel
def fade(f, t, dur, k_in=2.5, k_out=3.5):
    """yumusak karartma (iris/beyaz flas yok)"""
    a = max(1 - t / k_in, 1 - (dur - t) / k_out, 0)
    if a > 0:
        c = f.c; c.save(); c.identity_matrix(); c.rectangle(0, 0, f.W, f.H)
        col(c, "#05061A", ease_io(clamp(a))); c.fill(); c.restore()

def glow(c, x, y, r, color="#FFD27A", a=0.35):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgb(color), a); g.add_color_stop_rgba(1, *rgb(color), 0)
    c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 6.29); c.fill()

def ring(c, x, y, rx, ry, color, a=0.3, lw=2.5):
    c.save(); c.translate(x, y); c.scale(max(rx, 0.1), max(ry, 0.1)); c.new_path(); c.arc(0, 0, 1, 0, 6.29); c.restore()
    col(c, color, a); c.set_line_width(lw); c.stroke()

def hill_band(c, base, amp, freq, ph, top, bot, y1=720, step=14):
    c.new_path(); c.move_to(-10, y1 + 10)
    for x in range(-10, 1300, step):
        c.line_to(x, base + amp * math.sin(x * freq + ph) + amp * 0.35 * math.sin(x * freq * 2.3 + ph * 2))
    c.line_to(1290, y1 + 10); c.close_path()
    lin(c, 0, base - amp, 0, y1, [(0, top), (1, bot)]); c.fill()

def stars(c, t, seed=1, n=90, y1=420, a=1.0, x0=0, x1=1280):
    r = random.Random(seed)
    for i in range(n):
        x = x0 + r.random() * (x1 - x0); y = r.random() * y1; s = 1.1 + r.random() * 2.2
        tw = 0.35 + 0.45 * (0.5 + 0.5 * math.sin(t * (0.4 + r.random() * 0.9) + i))
        big = r.random() < 0.07
        ell(c, x, y, s, s, "#FFFFFF", tw * a)
        if big:
            star(c, x, y, s * 3.4, "#FFF1B8", t * 0.08)

def shooting(c, t, every=31.0, off=0.0, y0=60):
    q = ((t + off) % every) / 1.9
    if q < 1:
        k = int((t + off) / every)
        x = 160 + q * 540 + (k % 3) * 170; y = y0 + q * 150 + (k % 2) * 40
        curve(c, [(x - 100, y - 28), (x - 66, y - 18), (x - 33, y - 9), (x, y)], "#FFF6C8", 4, math.sin(q * math.pi) * 0.9)
        ell(c, x, y, 5, 5, "#FFFFFF", math.sin(q * math.pi))

def moon(c, x, y, r=70, a=1.0):
    glow(c, x, y, r * 3.2, "#CFE0FF", 0.16 * a)
    glow(c, x, y, r * 1.9, "#FFF3C2", 0.22 * a)
    ball(c, x, y, r, r, "#FFF3C2", "#FFFCE6", "#EBD893")
    for dx, dy, rr in ((-0.3, -0.22, 0.17), (0.32, 0.22, 0.13), (-0.06, 0.42, 0.1), (0.1, -0.4, 0.08)):
        ell(c, x + dx * r, y + dy * r, rr * r, rr * r, "#E6D79A", 0.55 * a)

def mist(c, t, y, amp=14, a=0.10, color="#9DB4E8", seed=3, speed=6.0, n=6):
    r = random.Random(seed)
    for i in range(n):
        x = ((r.random() * 1500 + t * speed * (0.6 + r.random() * 0.8)) % 1700) - 210
        ell(c, x, y + (r.random() * 2 - 1) * amp + math.sin(t * 0.2 + i) * 5, 220 + r.random() * 170, 18 + r.random() * 16, color, a * (0.6 + 0.4 * r.random()))

def zzz(c, x, y, t, t0, size=48):
    for i in range(3):
        ph = t - t0 - i * 1.1
        if ph > 0:
            q = (ph % 3.6) / 3.6
            text(c, "Z", x + q * 36 + i * 26, y - q * 100 - i * 24, size * (0.7 + 0.3 * i), "#FFFFFF", "#6B7BD9", 4, a=clamp(1 - q) * clamp(ph * 2))

def title_card(c, t, t0, t1, l1, l2, x, y1_, y2_, s1=84, s2=52):
    if t < t0 or t > t1 + 1.6:
        return
    a = ease_io(min(clamp((t - t0) / 1.6), clamp((t1 + 1.6 - t) / 1.6)))
    text(c, l1, x, y1_, s1, "#FFE9A8", "#1B1F5E", 7, a=a)
    text(c, l2, x, y2_, s2, "#FFFFFF", "#1B1F5E", 5, a=a)

def leaf_fall(c, t, n=5, seed=4, x0=0, x1=1280, speed=18.0, colors=("#6FB86F", "#8FCF7A", "#4F9E73")):
    r = random.Random(seed)
    for i in range(n):
        x = x0 + r.random() * (x1 - x0); ph = r.random() * 100; sp = speed * (0.7 + 0.6 * r.random())
        y = ((t * sp + ph * 9) % 820) - 60
        xx = x + math.sin(t * 0.6 + i * 1.9) * 40
        c.save(); c.translate(xx, y); c.rotate(math.sin(t * 0.8 + i) * 0.9 + i)
        ell(c, 0, 0, 11, 6, colors[i % len(colors)], 0.75); curve(c, [(-9, 0), (-3, 0), (3, 0), (9, 0)], "#2E6E4E", 1.5, 0.6)
        c.restore()


# ------------------------------------------------------------------ agaclar, mantar, kamis
def pine(c, x, y, s, color="#183054", t=0.0, ph=0.0, sway=1.0, light="#8FA8E8"):
    sw = math.sin(t * 0.5 + ph) * 4 * sway
    rrect(c, x - 9 * s, y - 60 * s, 18 * s, 64 * s, 5 * s, mixc(color, "#000000", 0.25))
    for k in range(4):
        yb = y - (50 + k * 62) * s; w = (118 - k * 24) * s; h = (112 - k * 8) * s
        ox = sw * (k + 1) / 4
        poly(c, [(x - w + ox * 0.6, yb), (x + ox, yb - h), (x + w + ox * 0.6, yb)], color)
        ell(c, x + ox * 0.6, yb, w, 12 * s, color)
        poly(c, [(x - w + ox * 0.6, yb), (x + ox, yb - h), (x + ox, yb)], light, 0.10)

def roundtree(c, x, y, s, color="#1E3F5E", t=0.0, ph=0.0, trunk="#2A2A4A"):
    sw = math.sin(t * 0.45 + ph) * 5
    rrect(c, x - 13 * s, y - 150 * s, 26 * s, 152 * s, 9 * s, trunk)
    for dx, dy, r in ((0, -210, 95), (-70, -165, 70), (72, -170, 72), (10, -270, 70)):
        ball(c, x + (dx + sw * (-dy / 270)) * s, y + dy * s, r * s, r * s * 0.9, color)

def mushroom(c, x, y, s, t=0.0, ph=0.0, cap="#F0708F", glow_k=0.6):
    g = glow_k * (0.75 + 0.25 * math.sin(t * 0.9 + ph))
    glow(c, x, y - 36 * s, 78 * s, cap, 0.22 * g)
    ball(c, x, y - 26 * s, 13 * s, 28 * s, "#FFF3E0")
    c.save(); c.rectangle(x - 60 * s, y - 130 * s, 120 * s, (y - 44 * s) - (y - 130 * s)); c.clip()
    ball(c, x, y - 52 * s, 40 * s, 32 * s, cap)
    c.restore()
    ell(c, x, y - 46 * s, 38 * s, 7 * s, mixc(cap, "#FFFFFF", 0.55))
    for dx, dy, r in ((-16, -62, 6), (6, -72, 7), (20, -58, 5), (-2, -56, 4)):
        ell(c, x + dx * s, y + dy * s, r * s, r * s * 0.8, "#FFF6E8", 0.92)

def reeds(c, x, y, s, t, ph=0.0, n=5):
    for i in range(n):
        h = (150 + (i * 37 % 70)) * s; sw = math.sin(t * 0.5 + ph + i) * 8 * s; dx = (i - n / 2) * 18 * s
        curve(c, [(x + dx, y), (x + dx + sw * .2, y - h * .4), (x + dx + sw * .6, y - h * .75), (x + dx + sw, y - h)], "#2C6E5A", 5 * s)
        if i % 2 == 0:
            ell(c, x + dx + sw, y - h - 8 * s, 6 * s, 18 * s, "#7A5A4A")

def lilypad(c, x, y, s, t=0.0, ph=0.0, bud=None):
    bob = math.sin(t * 0.6 + ph) * 1.5
    ell(c, x, y + bob, 62 * s, 20 * s, "#2E8F6B"); ell(c, x - 6 * s, y + bob - 3 * s, 54 * s, 15 * s, "#46B586")
    poly(c, [(x, y + bob), (x + 62 * s, y + bob - 10 * s), (x + 62 * s, y + bob + 6 * s)], "#0F2A4A", 0.9)
    if bud:
        for k in (-1, 0, 1):
            ell(c, x - 16 * s + k * 9 * s, y + bob - 20 * s, 8 * s, 18 * s, bud)
        ell(c, x - 16 * s, y + bob - 24 * s, 7 * s, 16 * s, mixc(bud, "#FFFFFF", 0.4))


# ------------------------------------------------------------------ atesbocegi
def firefly(c, x, y, g, s=1.0):
    glow(c, x, y, 26 * s, "#FFF27A", 0.20 * g)
    ell(c, x, y, 5 * s, 5 * s, "#FFFBC8", 0.35 + 0.6 * g)

def fireflies(c, t, n, seed, x0, x1, y0, y1, s=1.0, speed=1.0):
    r = random.Random(seed)
    for i in range(n):
        bx = x0 + r.random() * (x1 - x0); by = y0 + r.random() * (y1 - y0); ph = r.random() * 20; sp = 0.25 + r.random() * 0.35
        x = bx + math.sin(t * sp * speed + ph) * 55 + math.sin(t * 0.13 + ph) * 40
        y = by + math.sin(t * sp * 1.3 * speed + ph * 1.7) * 28
        g = 0.5 + 0.5 * math.sin(t * (0.7 + r.random() * 0.8) + ph)
        firefly(c, x, y, g, s)


# ------------------------------------------------------------------ hayvanlar
def frog(c, x, y, s, t):
    """uyuyan kurbaga, nilufer yapragi uzerinde (ayaklar x,y)"""
    br = 1 + 0.03 * math.sin(t * 1.3)
    c.save(); c.translate(x, y); c.scale(s, s * br)
    ell(c, 0, 0, 70, 12, "#0F2A4A", 0.25)
    ell(c, -48, -12, 24, 12, "#6BC864"); ell(c, 48, -12, 24, 12, "#6BC864")
    ball(c, 0, -34, 52, 38, "#79D46F", "#B8F2A0", "#4FA652")
    ell(c, 0, -26, 32, 22, "#CFF5B0", 0.9)
    ball(c, -26, -6, 14, 10, "#79D46F"); ball(c, 26, -6, 14, 10, "#79D46F")
    for sx in (-1, 1):
        ball(c, sx * 24, -66, 17, 16, "#79D46F", "#B8F2A0", "#4FA652")
        curve(c, [(sx * 24 - 10, -64), (sx * 24 - 5, -57), (sx * 24 + 5, -57), (sx * 24 + 10, -64)], "#2F5A38", 3.2)
        ell(c, sx * 38, -40, 9, 6, "#FF9DBA", 0.6)
    curve(c, [(-12, -42), (-5, -35), (5, -35), (12, -42)], "#2F5A38", 3)
    c.restore()

def duck(c, x, y, s, t, flip=False):
    """uyuyan ordek: bas govdeye gomulu, suda hafif sallanir"""
    bob = math.sin(t * 0.7) * 3
    c.save(); c.translate(x, y + bob); c.scale(-s if flip else s, s)
    ell(c, 0, 4, 95, 12, "#BFD8FF", 0.18)
    poly(c, [(-56, -34), (-92, -50), (-62, -16)], "#FFD24D")
    ball(c, 0, -26, 64, 38, "#FFE27A", "#FFF6C0", "#E8C050")
    ball(c, -8, -30, 38, 22, "#FFD24D", "#FFE9A0", "#E0B23E")
    ball(c, 36, -56, 26, 24, "#FFE27A", "#FFF6C0", "#E8C050")
    ell(c, 62, -50, 15, 8, "#FF9F43")
    curve(c, [(33, -58), (38, -52), (46, -52), (50, -58)], "#7A4A2A", 3)
    ell(c, 48, -42, 7, 4.5, "#FF9DBA", 0.6)
    c.restore()

def owl(c, x, y, s, t, sleep=0.0):
    """dalda duran baykus (ayaklar x,y). sleep 0..1: goz kapanma"""
    br = 1 + 0.015 * math.sin(t * 1.1)
    c.save(); c.translate(x, y); c.scale(s, s * br); c.rotate(math.sin(t * 0.4) * 0.012)
    for sx in (-1, 1):
        ell(c, sx * 18, -4, 14, 7, "#F2A65A")
    ball(c, 0, -62, 56, 68, "#9A7B5E", "#C4A582", "#6E543D")
    ball(c, 0, -48, 36, 48, "#EBD8B8", "#FFF2DA", "#CBB590")
    for k, yy in enumerate((-70, -52, -34, -16)):
        for dx in (-20, 0, 20) if k % 2 == 0 else (-10, 10):
            curve(c, [(dx - 8, yy), (dx - 4, yy + 7), (dx + 4, yy + 7), (dx + 8, yy)], "#C9AE88", 2.6, 0.75)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 50, -64); c.rotate(sx * 0.12)
        ball(c, 0, 0, 15, 44, "#7C5F46", "#A68868", "#5A4330"); c.restore()
    for sx in (-1, 1):
        poly(c, [(sx * 46, -148), (sx * 40, -184), (sx * 20, -158)], "#8A6C50")
    ball(c, 0, -130, 54, 46, "#9A7B5E", "#C4A582", "#6E543D")
    ell(c, 0, -126, 44, 35, "#F2E4C8")
    op = 1 - clamp(sleep)
    for sx in (-1, 1):
        ex, ey = sx * 21, -128
        ball(c, ex, ey, 19, 19, "#FFF8E6", "#FFFFFF", "#EAD9B8")
        ell(c, ex + 1, ey + 2, 9, 9 * max(op, 0.05), "#2B2340")
        if op > 0.4:
            ell(c, ex + 4, ey - 2 * op, 3, 3 * op, "#FFFFFF")
        c.save(); c.new_path(); c.arc(ex, ey, 19.5, 0, 6.29); c.clip()
        col(c, "#A68868"); c.rectangle(ex - 22, ey - 22, 44, 3 + 38 * clamp(sleep)); c.fill(); c.restore()
        if sleep > 0.55:
            curve(c, [(ex - 12, ey - 19 + 38 * sleep - 3), (ex - 5, ey - 19 + 38 * sleep + 3), (ex + 5, ey - 19 + 38 * sleep + 3), (ex + 12, ey - 19 + 38 * sleep - 3)], "#4A3A2A", 2.6, clamp((sleep - 0.55) * 4))
    poly(c, [(-6, -116), (6, -116), (0, -101)], "#FFB347")
    for sx in (-1, 1):
        ell(c, sx * 38, -108, 8, 5, "#FF9DBA", 0.5)
    c.restore()

def squirrel(c, x, y, s, t):
    """kivrilip uyuyan sincap (zemin x,y)"""
    br = 1 + 0.025 * math.sin(t * 1.2)
    c.save(); c.translate(x, y); c.scale(s, s * br)
    ball(c, 36, -76, 44, 66, "#D9944F", "#FFD2A0", "#A66530")
    ball(c, 40, -72, 26, 46, "#F0B777", "#FFE0BC", "#D9944F")
    ball(c, 0, -34, 58, 38, "#C9803F", "#EBA566", "#9A5C2A")
    ell(c, 4, -20, 34, 18, "#F6DDB8", 0.95)
    ball(c, -48, -42, 31, 27, "#C9803F", "#EBA566", "#9A5C2A")
    for dx in (-60, -38):
        ball(c, dx, -68, 9, 13, "#C9803F"); ell(c, dx, -66, 4.5, 7.5, "#FFB3C0")
    curve(c, [(-62, -46), (-57, -40), (-48, -40), (-44, -46)], "#4A2A1A", 3)
    ell(c, -73, -38, 5, 4, "#7A3A3A"); ell(c, -64, -32, 7, 4.5, "#FF9DBA", 0.6)
    ball(c, -20, -8, 20, 12, "#C9803F"); ball(c, 8, -4, 22, 12, "#D9944F")
    ball(c, 30, -34, 38, 30, "#E5A560", "#FFD2A0", "#BE7A3C")
    c.restore()


# ------------------------------------------------------------------ fener, yorgan
def lantern(c, x, y, s, t, k=1.0):
    """yerde duran fener; k = isik siddeti 0..1"""
    fl = 0.9 + 0.1 * math.sin(t * 3.1) * math.sin(t * 1.7)
    kk = k * fl
    glow(c, x, y - 52 * s, 190 * s, "#FFD27A", 0.30 * kk)
    glow(c, x, y - 52 * s, 80 * s, "#FFE9A8", 0.35 * kk)
    rrect(c, x - 26 * s, y - 14 * s, 52 * s, 14 * s, 5 * s, "#6A5A7E")
    rrect(c, x - 22 * s, y - 90 * s, 44 * s, 78 * s, 8 * s, mixc("#FFE9A8", "#4A3A5E", 0.55 * (1 - kk)))
    ell(c, x, y - 46 * s, 10 * s * (0.5 + 0.5 * kk), 22 * s * (0.5 + 0.5 * kk), "#FFB02E", 0.9)
    ell(c, x, y - 40 * s, 5 * s, 13 * s, "#FFF3B0", 0.9 * kk)
    for dx in (-22, 0, 22):
        rrect(c, x + dx * s - 2 * s, y - 90 * s, 4 * s, 78 * s, 2 * s, "#6A5A7E")
    rrect(c, x - 28 * s, y - 100 * s, 56 * s, 12 * s, 6 * s, "#6A5A7E")
    curve(c, [(x - 20 * s, y - 100 * s), (x - 16 * s, y - 128 * s), (x + 16 * s, y - 128 * s), (x + 20 * s, y - 100 * s)], "#6A5A7E", 4 * s)

def quilt(c, x, y, w, h, t=0.0, cols=("#FF9FB8", "#9FD4FF", "#FFE08A", "#B8F0B0", "#D6B8FF"), nx=7, ny=3, seed=3):
    """tepeden ucgen perspektifli degil, hafif egimli yamali yorgan (sol ust x,y)"""
    r = random.Random(seed)
    c.save()
    c.new_path(); c.move_to(x + 20, y)
    c.line_to(x + w - 8, y + 6); c.curve_to(x + w + 10, y + h * 0.4, x + w + 10, y + h * 0.7, x + w - 14, y + h)
    c.line_to(x + 8, y + h - 4); c.curve_to(x - 12, y + h * 0.7, x - 12, y + h * 0.3, x + 20, y); c.close_path()
    c.clip()
    cw, ch = w / nx, h / ny
    for i in range(nx):
        for j in range(ny):
            cc_ = cols[(i + j * 2 + r.randrange(0, 2)) % len(cols)]
            col(c, cc_); c.rectangle(x + i * cw - 1, y + j * ch - 1, cw + 2, ch + 2); c.fill()
            col(c, "#FFFFFF", 0.22); c.rectangle(x + i * cw, y + j * ch, cw, ch * 0.25); c.fill()
            col(c, "#FFFFFF", 0.55); c.set_line_width(2.2); c.set_dash([6, 5])
            c.rectangle(x + i * cw + 5, y + j * ch + 5, cw - 10, ch - 10); c.stroke(); c.set_dash([])
    g = cairo.LinearGradient(x, y, x, y + h)
    g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0.16, 0.16, 0.38, 0.33)
    c.set_source(g); c.rectangle(x - 20, y, w + 40, h); c.fill()
    c.restore()
