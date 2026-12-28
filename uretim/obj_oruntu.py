"""28 Aralik - Oruntuler ve Siralama: boncuk, blok, ayicik, saksi cicegi, kaydirak, flama ve arka planlar (baska dosyalari degistirmez)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
import cairocffi as cairo
from ortak import *

BC = {"kirmizi": "#E8283C", "mavi": "#2E8BFF", "sari": "#FFC928", "yesil": "#2EC27E", "mor": "#9B5DE5"}
SHC = {"star": "#FFC928", "circle": "#E8283C", "square": "#2E8BFF", "triangle": "#2EC27E"}
BEAR = {  # boy: (tuy, bow, olcek)
    0: ("#E8B67A", "#2E8BFF", 0.5),
    1: ("#C98A4B", "#FFC928", 0.75),
    2: ("#9A6234", "#E8283C", 1.0),
}

# ------------------------------------------------------------------ yardimcilar
def wt(x, i, words, tail=0.94):
    """i. cumlenin kelime baslangic zamanlari (harf sayisina gore kaba dagilim)"""
    wts = [len(w) + 1.6 for w in words]; tot = sum(wts); acc = 0.0; out = []
    d = x.cues.lens[i]
    for w in wts:
        out.append(x.at(i) + 0.05 + d * tail * acc / tot); acc += w
    return out

def dashed(c, on=14, off=10):
    c.set_dash([on, off])

def undashed(c):
    c.set_dash([])

# ------------------------------------------------------------------ boncuk
def bead(c, x, y, r, color, k=1.0, glow=0.0):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    if glow > 0.02: ell(c, 0, 0, r * 1.7, r * 1.7, "#FFF3A0", 0.5 * glow)
    ell(c, 5, 9, r * 0.98, r * 0.98, "#000000", 0.20)
    ball(c, 0, 0, r, r * 0.96, color)
    ell(c, -r * 0.34, -r * 0.40, r * 0.30, r * 0.18, "#FFFFFF", 0.75)
    ell(c, r * 0.30, r * 0.46, r * 0.16, r * 0.07, "#FFFFFF", 0.25)
    c.restore()

def ghost_bead(c, x, y, r, t, k=1.0, color="#FFFFFF"):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 0, 0, r, r, "#FFFFFF", 0.22)
    dashed(c, 12, 9); c.set_line_width(5); col(c, color, 0.95)
    c.new_sub_path(); c.arc(0, 0, r, t * 0.4, t * 0.4 + 6.283); c.stroke(); undashed(c)
    text(c, "?", 0, r * 0.42 + 5 * math.sin(t * 5), r * 1.15, color)
    c.restore()

def qslot(c, x, y, w, h, t, k=1.0, color="#7A55C8"):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -w / 2, -h / 2, w, h, 22, "#FFFFFF", 0.35)
    dashed(c, 16, 11); rrect(c, -w / 2, -h / 2, w, h, 22, "#FFFFFF", 0.0, color, 6); undashed(c)
    text(c, "?", 0, h * 0.24 + 5 * math.sin(t * 5), h * 0.66, color)
    c.restore()

def rope(c, x0, x1, y0, sag, color="#7A5230", lw=6):
    col(c, color); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    n = 36; c.new_path()
    for i in range(n + 1):
        u = i / n; xx = x0 + (x1 - x0) * u; yy = y0 + sag * 4 * u * (1 - u)
        (c.move_to if i == 0 else c.line_to)(xx, yy)
    c.stroke()

def rope_y(x, x0, x1, y0, sag):
    u = (x - x0) / (x1 - x0)
    return y0 + sag * 4 * u * (1 - u)

# ------------------------------------------------------------------ bloklar (yildiz, daire, kare, ucgen)
def block(c, x, y, r, kind, k=1.0, lit=0.0):
    if k <= 0.03: return
    col_ = SHC[kind]; dk = mixc(col_, "#000000", 0.30)
    c.save(); c.translate(x, y); c.scale(k, k)
    if lit > 0.02: ell(c, 0, 0, r * 1.6, r * 1.6, "#FFF3A0", 0.5 * lit)
    ell(c, 4, r * 0.95, r * 0.9, r * 0.17, "#000000", 0.16)
    if kind == "star":
        star(c, 0, 8, r * 1.18, dk, 0.0); star(c, 0, 0, r * 1.18, col_, 0.0, "#FFFFFF", 4)
        ell(c, -r * 0.22, -r * 0.30, r * 0.18, r * 0.11, "#FFFFFF", 0.6)
    elif kind == "circle":
        ell(c, 0, 8, r, r, dk); ball(c, 0, 0, r, r, col_, line="#FFFFFF", lw=4)
        ell(c, -r * 0.38, -r * 0.42, r * 0.26, r * 0.15, "#FFFFFF", 0.65)
    elif kind == "square":
        rrect(c, -r, -r + 9, 2 * r, 2 * r, 20, dk); rrect(c, -r, -r, 2 * r, 2 * r, 20, col_, 1, "#FFFFFF", 4)
        ell(c, -r * 0.45, -r * 0.55, r * 0.26, r * 0.13, "#FFFFFF", 0.55)
    else:
        pts = [(-r * 1.1, r * 0.85), (r * 1.1, r * 0.85), (0, -r * 1.05)]
        poly(c, [(px, py + 9) for px, py in pts], dk); poly(c, pts, col_, 1, "#FFFFFF", 4)
        ell(c, -r * 0.2, -r * 0.1, r * 0.17, r * 0.10, "#FFFFFF", 0.55)
    c.restore()

# ------------------------------------------------------------------ ayicik
def bear(c, x, y, s, t=0.0, size=1, k=1.0, lift=0.0, ph=0.0, mood="happy", shadow_on=True):
    """ayaklar (x,y); boy ~ 256*s. size: 0 kucuk, 1 orta, 2 buyuk (renk + papyon)"""
    if k <= 0.03: return
    fur, bow, _ = BEAR[size]; dk = mixc(fur, "#3A2010", 0.35); belly = mixc(fur, "#FFF3D6", 0.62)
    c.save(); c.translate(x, y)
    if shadow_on: shadow(c, 0, 0, 80 * s * k * (1 - min(0.4, lift / 300)), 0.22)
    c.translate(0, -lift); c.scale(s * k, s * k * (1 + 0.012 * math.sin(t * 2.4 + ph)))
    for sx in (-1, 1):
        ball(c, sx * 34, -15, 30, 20, fur, line=dk, lw=3)
        ell(c, sx * 34, -13, 15, 9, belly)
    ball(c, 0, -88, 66, 76, fur, line=dk, lw=3)
    ball(c, 0, -80, 41, 52, belly)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 64, -104); c.rotate(sx * (0.5 + 0.15 * math.sin(t * 2 + ph + sx)))
        ball(c, 0, 0, 19, 34, fur, line=dk, lw=3); ball(c, 0, 26, 12, 10, belly); c.restore()
    for sx in (-1, 1):
        ball(c, sx * 46, -233, 25, 25, fur, line=dk, lw=3); ball(c, sx * 46, -232, 13, 13, "#FFB3CB")
    ball(c, 0, -185, 63, 57, fur, line=dk, lw=3)
    ball(c, 0, -170, 29, 23, belly)
    ell(c, 0, -179, 9.5, 6.5, "#4A2E1B"); ell(c, -3, -181, 3, 1.8, "#FFFFFF", 0.6)
    blink = (t + ph + 0.4) % 3.4 < 0.12
    for sx in (-1, 1):
        if blink: curve(c, [(sx * 24 - 7, -196), (sx * 24 - 3, -192), (sx * 24 + 3, -192), (sx * 24 + 7, -196)], "#3A2E4F", 3)
        else:
            ell(c, sx * 24, -198, 7, 9.5, "#3A2E4F"); ell(c, sx * 24 - 2, -201, 2.6, 3.2, "#FFFFFF")
        ell(c, sx * 40, -176, 10, 6.5, "#FF9DBA", 0.6)
    if mood == "laugh":
        ell(c, 0, -161, 9, 7, "#8E2F52")
    else:
        curve(c, [(0, -172), (0, -166), (-6, -160), (-13, -163)], "#4A2E1B", 3); curve(c, [(0, -172), (0, -166), (6, -160), (13, -163)], "#4A2E1B", 3)
    # papyon
    poly(c, [(0, -131), (-26, -146), (-26, -116)], bow, 1, "#FFFFFF", 2.5); poly(c, [(0, -131), (26, -146), (26, -116)], bow, 1, "#FFFFFF", 2.5)
    ell(c, 0, -131, 8, 8, mixc(bow, "#000000", 0.2))
    c.restore()

# ------------------------------------------------------------------ saksi cicegi
def potflower(c, x, y, h, petal, t=0.0, k=1.0, ph=0.0, lit=0.0):
    """saksinin tabani (x,y); govde yuksekligi h"""
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    shadow(c, 0, 4, 66, 0.22)
    sw = math.sin(t * 1.6 + ph) * 3 + 0
    top = -84 - h
    curve(c, [(0, -80), (sw * 0.3, -80 - h * 0.35), (sw * 0.8, -80 - h * 0.7), (sw, top)], "#2F9A41", 8)
    for fr, sgn in ((0.32, -1), (0.55, 1)):
        c.save(); c.translate(sw * fr, -80 - h * fr); c.rotate(sgn * 0.7)
        ell(c, sgn * 22, 0, 24, 9, "#46B356", 1, "#2F8F3A", 2); c.restore()
    rh = 26 + h * 0.085
    if lit > 0.02: ell(c, sw, top, rh * 2.3, rh * 2.3, "#FFF3A0", 0.45 * lit)
    for i in range(6):
        a = i * 2 * math.pi / 6 + 0.3
        ball(c, sw + math.cos(a) * rh * 0.82, top + math.sin(a) * rh * 0.82, rh * 0.62, rh * 0.62, petal)
    ball(c, sw, top, rh * 0.52, rh * 0.52, "#FFD93B", line="#E8A800", lw=2)
    poly(c, [(-36, -84), (36, -84), (27, 0), (-27, 0)], "#D9744A", 1, "#B85A34", 3)
    rrect(c, -42, -102, 84, 24, 9, "#E8845A", 1, "#B85A34", 3)
    ell(c, -14, -50, 6, 16, "#FFFFFF", 0.22)
    c.restore()

# ------------------------------------------------------------------ kaydirak
SL_P = [(100, -250), (190, -250), (270, -70), (350, -26)]
def sl_pos(u, x, y, s):
    """kaydirak yuzeyinde u in [0,1] noktasi (dunya)"""
    p0, p1, p2, p3 = SL_P; v = 1 - u
    bx = v**3 * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u**3 * p3[0]
    by = v**3 * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u**3 * p3[1]
    return x + bx * s, y + by * s

def kaydirak(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for px in (-8, 92):
        rrect(c, px - 7, -262, 14, 262, 6, "#3B82F6", 1, "#2563EB", 2)
    ra, rb = ((-132, 0), (-32, -250)), ((-84, 0), (16, -250))
    for (a, b) in (ra, rb):
        curve(c, [a, a, b, b], "#2563EB", 10)
    for j in range(1, 7):
        v = j / 7
        p = (lerp(ra[0][0], ra[1][0], v), lerp(ra[0][1], ra[1][1], v)); q = (lerp(rb[0][0], rb[1][0], v), lerp(rb[0][1], rb[1][1], v))
        curve(c, [p, p, q, q], "#FFC928", 8)
    rrect(c, -34, -272, 144, 22, 9, "#FFC928", 1, "#E8A800", 3)
    # roof
    poly(c, [(-44, -390), (124, -390), (60, -440), (20, -440)], "#E8283C", 1, "#B01D2C", 3)
    for px in (-30, 108):
        rrect(c, px - 4, -392, 8, 124, 3, "#E8A800")
    c.new_path(); c.move_to(100, -250); c.curve_to(190, -250, 270, -70, 350, -26); c.line_to(350, -4); c.curve_to(270, -48, 190, -228, 100, -228); c.close_path()
    col(c, "#FF9F1C"); c.fill_preserve(); col(c, "#C46A00"); c.set_line_width(3); c.stroke()
    curve(c, [(100, -252), (190, -252), (270, -72), (350, -28)], "#FFD38A", 5)
    ell(c, 354, -8, 22, 7, "#000000", 0.14)
    c.restore()

# ------------------------------------------------------------------ flama
def flag(c, x, y, w, h, color, k=1.0, t=0.0, ph=0.0, lit=0.0):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.rotate(0.07 * math.sin(t * 2.2 + ph)); c.scale(k * (1 + 0.1 * lit), k * (1 + 0.1 * lit))
    if lit > 0.02: poly(c, [(-w * 0.8, -6), (w * 0.8, -6), (0, h * 1.25)], "#FFF3A0", 0.45 * lit)
    poly(c, [(-w / 2, 0), (w / 2, 0), (0, h)], color, 1, "#FFFFFF", 4)
    ell(c, -w * 0.14, h * 0.2, w * 0.10, h * 0.05, "#FFFFFF", 0.45)
    c.restore()

# ------------------------------------------------------------------ arka planlar
def _dots(cc, seed, n, ymax, cols, rmin, rmax, a):
    r = random.Random(seed)
    for i in range(n):
        rr = rmin + r.random() * (rmax - rmin)
        ell(cc, r.random() * W, r.random() * ymax, rr, rr, cols[i % len(cols)], a)

def bg_masa(cc):
    lin(cc, 0, 0, 0, H, [(0, "#E6B37A"), (1, "#C98E52")]); cc.rectangle(0, 0, W, H); cc.fill()
    for i in range(1, 6):
        rrect(cc, 0, i * 120 - 2, W, 4, 0, "#9C6A38", 0.45)
    r = random.Random(3)
    for i in range(80):
        ell(cc, r.random() * W, r.random() * H, 30 + r.random() * 80, 1.4, "#8B5A2B", 0.12)
    rrect(cc, 74, 168, 1132, 300, 34, "#00000030")
    rrect(cc, 66, 160, 1132, 300, 34, "#FFF4DC", 1, "#E8B86A", 6)
    dashed(cc, 16, 11); rrect(cc, 86, 180, 1092, 260, 24, "#FFFFFF", 0.0, "#E8B86A", 3); undashed(cc)
    for (bx, by, cl) in ((900, 590, ("#E8283C", "#FFC928")), (1030, 612, ("#2E8BFF", "#9B5DE5")), (1160, 586, ("#2EC27E", "#FF8FB1"))):
        ell(cc, bx + 5, by + 8, 62, 56, "#000000", 0.18)
        ell(cc, bx, by, 62, 56, "#FFF4DC", 1, "#D9A066", 6); ell(cc, bx, by, 48, 42, "#B77A44")
        rr = random.Random(int(bx))
        for j in range(16):
            a = rr.random() * 6.283; d = rr.random() * 36
            ell(cc, bx + math.cos(a) * d, by + math.sin(a) * d * 0.85, 9, 9, cl[j % 2])
    # makara
    rrect(cc, 560, 590, 90, 24, 8, "#E8B86A", 1, "#B77A44", 3); rrect(cc, 578, 540, 54, 60, 10, "#FF8FB1", 1, "#D9608C", 3); rrect(cc, 560, 520, 90, 22, 8, "#E8B86A", 1, "#B77A44", 3)

def bg_pastel(cc, c1="#EBDFFF", c2="#FFE1F0"):
    lin(cc, 0, 0, 0, H, [(0, c1), (1, c2)]); cc.rectangle(0, 0, W, H); cc.fill()
    _dots(cc, 5, 26, 640, ["#FFFFFF", "#FFFFFF", mixc(c1, "#FFFFFF", 0.5)], 24, 74, 0.35)
    rrect(cc, 0, 650, W, 80, 0, mixc(c2, "#7A55C8", 0.22)); rrect(cc, 0, 644, W, 14, 6, mixc(c2, "#7A55C8", 0.12))

def bg_teal(cc):
    lin(cc, 0, 0, 0, H, [(0, "#0E3F52"), (1, "#1B7F8C")]); cc.rectangle(0, 0, W, H); cc.fill()
    _dots(cc, 9, 40, 600, ["#7FE0E0", "#FFF3A0", "#FF8FB1", "#FFFFFF"], 12, 52, 0.12)
    lin(cc, 0, 560, 0, H, [(0, "#2F6E86"), (1, "#1C4A5E")]); cc.rectangle(0, 560, W, 160); cc.fill()
    rrect(cc, 0, 552, W, 14, 6, "#6FB7C8", 0.7)

def bg_raf(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFF1C9"), (1, "#FFDFA0")]); cc.rectangle(0, 0, W, H); cc.fill()
    for i in range(0, W, 80):
        rrect(cc, i, 0, 36, 650, 0, "#FFFFFF", 0.22)
    rrect(cc, 0, 650, W, 80, 0, "#E0A46C"); rrect(cc, 0, 644, W, 12, 4, "#C98E52")
    rrect(cc, 70, 398, 1140, 30, 10, "#00000025")
    rrect(cc, 60, 372, 1160, 30, 10, "#B9733B", 1, "#8E5A2E", 3); rrect(cc, 60, 362, 1160, 16, 8, "#D9A066")
    for bx in (150, 1130):
        poly(cc, [(bx - 30, 402), (bx + 30, 402), (bx - 30, 470)], "#9A5A2C", 1, "#7A4620", 3)

def bg_sera(cc):
    lin(cc, 0, 0, 0, H, [(0, "#D2F6DD"), (1, "#9FDFA8")]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(14)
    for i in range(9):
        bx = r.random() * W
        ell(cc, bx, 520, 70 + r.random() * 60, 120 + r.random() * 80, "#4FB35A", 0.28)
    for xx in range(0, W + 1, 160): rrect(cc, xx - 3, 0, 6, 560, 0, "#FFFFFF", 0.4)
    for yy in (120, 250, 380): rrect(cc, 0, yy - 3, W, 6, 0, "#FFFFFF", 0.35)
    poly(cc, [(180, 0), (330, 0), (700, 600), (540, 600)], "#FFFFFF", 0.10); poly(cc, [(760, 0), (860, 0), (1100, 600), (990, 600)], "#FFFFFF", 0.09)
    rrect(cc, 0, 600, W, 28, 0, "#C98E52"); rrect(cc, 0, 596, W, 10, 4, "#E0B27A"); rrect(cc, 0, 628, W, 100, 0, "#8E5A2E")
    for i in range(0, W, 120): rrect(cc, i + 20, 640, 80, 5, 2, "#6E4220", 0.6)

def bg_oda(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFD3E6"), (1, "#FFEFF6")]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(21)
    for i in range(34):
        hx, hy = r.random() * W, r.random() * 560
        kit.heart(cc, hx, hy, 0.22 + r.random() * 0.12, ("#FFB3CF", "#FF9CC0", "#FFFFFF")[i % 3], 0)
    rrect(cc, 0, 590, W, 140, 0, "#E8B58A"); rrect(cc, 0, 584, W, 12, 4, "#C98E52")
    ell(cc, 640, 648, 600, 62, "#9B7BFF", 0.40); ell(cc, 640, 648, 520, 48, "#B9A2FF", 0.40)
    rrect(cc, 500, 60, 280, 14, 5, "#C98E52", 0.0)
