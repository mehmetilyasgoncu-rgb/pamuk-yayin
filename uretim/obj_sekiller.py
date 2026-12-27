"""27 Aralik - 'Yeni Sekiller' bolumu icin sekil ve oda nesneleri (sinema.py ustune)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit

SHCOL = {"dikdortgen": "#2E9BFF", "oval": "#FF8A3D", "kalp": "#FF4D7D", "yarim": "#2EC27E"}
SHNAME = {"dikdortgen": "Dikdörtgen", "oval": "Oval", "kalp": "Kalp", "yarim": "Yarım daire"}
SHKEYS = ["dikdortgen", "oval", "kalp", "yarim"]

# ------------------------------------------------------------------ sekil yolu
def shape_path(c, kind, r, rot=0.0):
    """(0,0) merkezli sekil yolu; r ~ yaricap. Yol cihaz uzayinda kalir (restore sonrasi da)."""
    c.save(); c.rotate(rot); c.new_path()
    if kind == "dikdortgen":
        w, h, rd = r * 1.7, r * 1.1, r * 0.12
        x0, y0 = -w / 2, -h / 2
        c.new_sub_path()
        c.arc(x0 + w - rd, y0 + rd, rd, -math.pi / 2, 0)
        c.arc(x0 + w - rd, y0 + h - rd, rd, 0, math.pi / 2)
        c.arc(x0 + rd, y0 + h - rd, rd, math.pi / 2, math.pi)
        c.arc(x0 + rd, y0 + rd, rd, math.pi, 1.5 * math.pi)
        c.close_path()
    elif kind == "oval":
        c.save(); c.scale(r * 0.72, r * 1.02); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    elif kind == "kalp":
        s = r / 60.0
        c.move_to(0, 49 * s)
        c.curve_to(-96 * s, -11 * s, -62 * s, -81 * s, 0, -33 * s)
        c.curve_to(62 * s, -81 * s, 96 * s, -11 * s, 0, 49 * s)
        c.close_path()
    else:  # yarim daire (duz kenar altta)
        c.new_sub_path(); c.arc(0, r * 0.5, r, math.pi, 2 * math.pi); c.close_path()
    c.restore()

def shape_fill(c, kind, x, y, r, color=None, line="#FFFFFF", lw=6, rot=0.0, a=1.0, shine=True):
    color = color or SHCOL[kind]
    c.save(); c.translate(x, y); shape_path(c, kind, r, rot); c.restore()
    col(c, color, a)
    if line:
        c.fill_preserve(); col(c, line, a); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    else:
        c.fill()
    if shine and a > 0.5 and r > 8:
        ell(c, x - r * 0.3, y - r * 0.36 + (r * 0.1 if kind == "kalp" else 0), r * 0.16, r * 0.085, "#FFFFFF", 0.4 * a)

def hole(c, kind, x, y, r, glow=0.0):
    """bulmaca bosluğu: koyu siluet + kesikli kenar"""
    c.save(); c.translate(x, y); shape_path(c, kind, r); c.restore()
    col(c, "#3A2E4F", 0.30); c.fill_preserve()
    col(c, "#FFFFFF", 0.95); c.set_line_width(5 + 4 * glow); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_dash([14, 10]); c.stroke(); c.set_dash([])

# ------------------------------------------------------------------ vurgu (yuruyen kesik cizgi)
def march(c, build, color, t, k=1.0, lw=9):
    if k < 0.03:
        return
    build(c)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    col(c, color, 0.30 * min(1, k)); c.set_line_width(lw + 12); c.stroke_preserve()
    col(c, color, min(1, k)); c.set_line_width(lw); c.set_dash([22, 14], -t * 40); c.stroke(); c.set_dash([])

def rect_b(x, y, w, h, rd=8):
    def b(c):
        c.new_path(); c.new_sub_path()
        c.arc(x + w - rd, y + rd, rd, -math.pi / 2, 0); c.arc(x + w - rd, y + h - rd, rd, 0, math.pi / 2)
        c.arc(x + rd, y + h - rd, rd, math.pi / 2, math.pi); c.arc(x + rd, y + rd, rd, math.pi, 1.5 * math.pi); c.close_path()
    return b

def ell_b(x, y, rx, ry):
    def b(c):
        c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    return b

def shape_b(kind, x, y, r):
    def b(c):
        c.save(); c.translate(x, y); shape_path(c, kind, r); c.restore()
    return b

def glow_dot(c, t, x, y, r=16, color="#FFD93B", k=1.0, ph=0.0):
    if k < 0.03:
        return
    p = 0.5 + 0.5 * math.sin(t * 7 + ph)
    ell(c, x, y, (r + 8 * p) * k, (r + 8 * p) * k, color, 0.35)
    ell(c, x, y, r * 0.7 * k, r * 0.7 * k, color, 1, "#FFFFFF", 3)

# ------------------------------------------------------------------ oda esyalari
def door(c, x, y, w, h, color="#B9783F"):
    rrect(c, x - 14, y - 14, w + 28, h + 14, 6, "#8A5524")
    rrect(c, x, y, w, h, 4, color, 1, "#7A4A1E", 4)
    for px, py, pw, ph in ((0.14, 0.06, 0.72, 0.38), (0.14, 0.52, 0.72, 0.4)):
        rrect(c, x + w * px, y + h * py, w * pw, h * ph, 6, mixc(color, "#000000", 0.1), 1, "#7A4A1E", 3)
    ell(c, x + w * 0.85, y + h * 0.52, 11, 11, "#FFD23F", 1, "#B8860B", 3)
    ell(c, x + w * 0.85 - 3, y + h * 0.52 - 3, 3, 3, "#FFFFFF", 0.8)

def window(c, x, y, w, h, sky=("#7EC8FF", "#DFF4FF"), curtain="#FF9CC0", rainbow=0.0, t=0.0):
    rrect(c, x - 12, y - 12, w + 24, h + 24, 8, "#FFFFFF", 1, "#D9CDBE", 4)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    lin(c, 0, y, 0, y + h, [(0, sky[0]), (1, sky[1])]); c.rectangle(x, y, w, h); c.fill()
    kit.cloud(c, x + w * 0.3, y + h * 0.3, 0.5)
    ell(c, x + w * 0.5, y + h + 40, w * 0.8, 80, "#8FDD6E")
    if rainbow > 0.03:
        rainbow_arc(c, x + w * 0.5, y + h * 0.9, w * 0.42 * rainbow, 11 * rainbow, 0.95)
    c.restore()
    col(c, "#FFFFFF"); c.set_line_width(7); c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.move_to(x, y + h / 2); c.line_to(x + w, y + h / 2); c.stroke()
    if curtain:
        rrect(c, x - 22, y - 14, w * 0.2, h + 40, 10, curtain, 1, mixc(curtain, "#000000", 0.2), 3)
        rrect(c, x + w * 0.8 + 22, y - 14, w * 0.2, h + 40, 10, curtain, 1, mixc(curtain, "#000000", 0.2), 3)

def rainbow_arc(c, x, y, r, lw, a=1.0):
    for i, cl in enumerate(("#FF4D6D", "#FF9F1C", "#F5C400", "#2EC27E", "#2E9BFF", "#9B5DE5")):
        col(c, cl, a); c.set_line_width(lw + 1); c.set_line_cap(cairo.LINE_CAP_BUTT)
        c.new_path(); c.arc(x, y, max(1, r - i * lw), math.pi, 2 * math.pi); c.stroke()

def book(c, x, y, w, h, color):
    rrect(c, x, y, w, h, 3, color, 1, mixc(color, "#000000", 0.25), 3)
    rrect(c, x + w * 0.12, y + h * 0.1, w * 0.76, h * 0.12, 2, "#FFFFFF", 0.7)
    rrect(c, x + w * 0.12, y + h * 0.78, w * 0.76, h * 0.07, 2, "#FFFFFF", 0.5)

def bookshelf(c, x, y, w, h):
    rrect(c, x, y, w, h, 8, "#A8723A", 1, "#7A4E24", 4)
    rows = 3; rh = (h - 20) / rows
    cols = ["#E8553D", "#2E9BFF", "#F5C400", "#2EC27E", "#9B5DE5", "#FF8FB1", "#FF9F1C"]
    for r_ in range(rows):
        yy = y + 10 + r_ * rh
        rrect(c, x + 8, yy + 4, w - 16, rh - 8, 3, "#8A5A2B")
        bx = x + 14; i = r_ * 3
        while bx < x + w - 40:
            bw = 20 + (i * 7) % 14; bh = rh - 22 - (i * 5) % 14
            book(c, bx, yy + rh - 10 - bh, bw, bh, cols[i % len(cols)]); bx += bw + 3; i += 1

def egg(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 2, 34, 28, 8, "#000000", 0.12)
    ball(c, 0, 0, 26, 34, "#FFF1D6", "#FFFFFF", "#E5C99A", "#D9B97F", 3)
    c.restore()

def soap(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 2, 20, 42, 8, "#000000", 0.12)
    ball(c, 0, 0, 42, 26, "#FF9CC0", "#FFD0E3", "#E56A9B", "#C94F82", 3)
    for i, (bx, by, br) in enumerate(((-30, -34, 9), (-14, -50, 6), (26, -40, 8))):
        ell(c, bx, by - 6 * abs(math.sin(t * 2 + i)), br, br, "#FFFFFF", 0.65, "#BFE3FF", 2)
    c.restore()

def mirror(c, x, y, rx, ry, t=0.0):
    ell(c, x, y + 10, rx + 24, ry + 24, "#000000", 0.12)
    ell(c, x, y, rx + 20, ry + 20, "#E8B84A", 1, "#B58A22", 4)
    c.save()
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
    lin(c, x - rx, y - ry, x + rx, y + ry, [(0, "#EAFBFF"), (1, "#A9DCF2")]); c.rectangle(x - rx, y - ry, 2 * rx, 2 * ry); c.fill()
    k = ((t * 0.28) % 1.8) - 0.4
    ox = x - rx + k * rx * 2.2
    poly(c, [(ox - 30, y + ry), (ox + 4, y + ry), (ox + 80, y - ry), (ox + 46, y - ry)], "#FFFFFF", 0.55)
    poly(c, [(ox + 14, y + ry), (ox + 26, y + ry), (ox + 102, y - ry), (ox + 90, y - ry)], "#FFFFFF", 0.35)
    c.restore()

def pillow_heart(c, x, y, r, color="#FF5C8A"):
    c.save(); c.translate(x, y + 10); shape_path(c, "kalp", r); c.restore()
    col(c, "#000000", 0.14); c.fill()
    shape_fill(c, "kalp", x, y, r, color, mixc(color, "#000000", 0.2), 5)
    c.save(); c.translate(x, y); shape_path(c, "kalp", r * 0.82); c.restore()
    col(c, "#FFFFFF", 0.55); c.set_line_width(3); c.set_dash([9, 8]); c.stroke(); c.set_dash([])

def bed(c, x, y, w):
    """(x,y)= yatagin sol-ust kosesi; genislik w; yukseklik ~ 150"""
    rrect(c, x - 26, y - 150, 34, 280, 12, "#9B6B3C", 1, "#6F4723", 4)
    rrect(c, x, y + 36, w, 22, 6, "#9B6B3C", 1, "#6F4723", 4)
    rrect(c, x + 6, y + 58, 22, 70, 5, "#6F4723"); rrect(c, x + w - 30, y + 58, 22, 70, 5, "#6F4723")
    rrect(c, x, y - 4, w, 54, 18, "#FFFFFF", 1, "#DCD3E8", 4)
    rrect(c, x + w * 0.38, y - 2, w * 0.62, 56, 16, "#9B7BEA", 1, "#6F55B8", 4)
    for i in range(4):
        rrect(c, x + w * 0.38 + 30 + i * (w * 0.62 - 30) / 4, y + 4, 12, 40, 5, "#B79CF5", 0.9)

def pizza(c, x, y, r, cut=0.0):
    """cut 0..1: iki yarim daireye ayrilir"""
    for side in (-1, 1):
        c.save(); c.translate(x + side * cut * r * 0.2, y)
        c.rectangle(0 if side > 0 else -r * 1.3, -r * 1.3, r * 1.3, r * 2.6); c.clip()
        ell(c, 0, 0, r, r, "#F2B24C", 1, "#C98320", 4)
        ell(c, 0, 0, r * 0.86, r * 0.86, "#E8553D")
        ell(c, 0, 0, r * 0.78, r * 0.78, "#FFD966")
        for px, py in ((-0.42, -0.3), (0.38, -0.42), (0.12, 0.08), (-0.38, 0.36), (0.46, 0.3), (0.0, -0.66), (-0.1, 0.66)):
            ell(c, px * r, py * r, r * 0.13, r * 0.13, "#C9382D", 1, "#9E241C", 2)
        c.restore()
    if cut > 0.05:
        col(c, "#FFFFFF", 0.8 * (1 - cut)); c.set_line_width(4); c.set_dash([10, 8])
        c.new_path(); c.move_to(x, y - r * 1.1); c.line_to(x, y + r * 1.1); c.stroke(); c.set_dash([])

def table(c, x, y, w):
    """(x,y)= masa ustunun sol-ust"""
    rrect(c, x, y, w, 26, 10, "#C98F54", 1, "#8A5A2B", 4)
    rrect(c, x + 40, y + 26, 24, 130, 6, "#A8713A"); rrect(c, x + w - 64, y + 26, 24, 130, 6, "#A8713A")

# ------------------------------------------------------------------ arka planlar (layer onbellekli)
def bg_room(cc, top, bot, floor1, floor2, fy=570, plank=True):
    lin(cc, 0, 0, 0, fy, [(0, top), (1, bot)]); cc.rectangle(0, 0, W, fy); cc.fill()
    lin(cc, 0, fy, 0, H, [(0, floor1), (1, floor2)]); cc.rectangle(0, fy, W, H - fy); cc.fill()
    rrect(cc, 0, fy - 14, W, 22, 0, "#FFFFFF", 0.9)
    if plank:
        col(cc, mixc(floor2, "#000000", 0.2), 0.35); cc.set_line_width(3)
        for px in range(0, W + 160, 160):
            cc.move_to(px, fy + 8); cc.line_to(px - 60, H)
        cc.stroke()

def bg_tiles(cc, base, line, fy=560, floor="#8ED0D0"):
    cc.rectangle(0, 0, W, H); col(cc, base); cc.fill()
    col(cc, line, 0.9); cc.set_line_width(3)
    for px in range(0, W + 1, 80):
        cc.move_to(px, 0); cc.line_to(px, fy)
    for py in range(0, fy + 1, 80):
        cc.move_to(0, py); cc.line_to(W, py)
    cc.stroke()
    lin(cc, 0, fy, 0, H, [(0, floor), (1, mixc(floor, "#000000", 0.18))]); cc.rectangle(0, fy, W, H - fy); cc.fill()
    rrect(cc, 0, fy - 10, W, 18, 0, "#FFFFFF", 0.8)

def bg_stars_wall(cc, c1, c2, fy=580):
    lin(cc, 0, 0, 0, fy, [(0, c1), (1, c2)]); cc.rectangle(0, 0, W, fy); cc.fill()
    r = random.Random(4)
    for i in range(46):
        poly(cc, kit.star_pts(r.random() * W, r.random() * (fy - 40), 9 + r.random() * 9, r.random() * 3, 5, 0.5), "#FFFFFF", 0.55)
    lin(cc, 0, fy, 0, H, [(0, "#C9A6F0"), (1, "#9C7BD6")]); cc.rectangle(0, fy, W, H - fy); cc.fill()
    ell(cc, 600, 650, 520, 48, "#FFFFFF", 0.22)
    rrect(cc, 0, fy - 14, W, 22, 0, "#FFFFFF", 0.85)
