"""27 Aralik - 'Zit Anlamlar 2' bolumu icin ikonlar ve nesneler (sinema.py ustune)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit

# ------------------------------------------------------------------ ikonlar: (cx, cy) merkez, r ~ yaricap
def ic_sicak(c, cx, cy, r, t=0.0):
    ell(c, cx, cy + 0.72 * r, 0.78 * r, 0.12 * r, "#FFFFFF", 1, "#D5D9EA", 3)
    ell(c, cx + 0.62 * r, cy + 0.2 * r, 0.27 * r, 0.3 * r, "#00000000", 0, "#B53A25", max(3, r * 0.1))
    rrect(c, cx - 0.55 * r, cy - 0.15 * r, 1.1 * r, 0.82 * r, 0.3 * r, "#E8553D", 1, "#B53A25", 3)
    ell(c, cx, cy - 0.15 * r, 0.55 * r, 0.11 * r, "#A0522D", 1, "#B53A25", 3)
    ell(c, cx - 0.28 * r, cy + 0.25 * r, 0.1 * r, 0.22 * r, "#FFFFFF", 0.35)
    for i in range(3):
        u = (t * 0.6 + i / 3) % 1
        x0 = cx + (i - 1) * 0.3 * r
        curve(c, [(x0, cy - 0.3 * r - u * 0.3 * r), (x0 - 0.18 * r, cy - 0.55 * r - u * 0.3 * r), (x0 + 0.18 * r, cy - 0.8 * r - u * 0.3 * r), (x0, cy - 1.05 * r - u * 0.3 * r)], "#D9A99C", max(3, r * 0.08), 0.85 * math.sin(u * math.pi))

def ic_soguk(c, cx, cy, r, t=0.0):
    poly(c, [(cx - 0.4 * r, cy + 0.02 * r), (cx + 0.4 * r, cy + 0.02 * r), (cx, cy + 0.98 * r)], "#E8B36A", 1, "#B98340", 3)
    col(c, "#C99552", 0.8); c.set_line_width(max(2, r * 0.04))
    for k in (-0.2, 0.0, 0.2):
        c.new_path(); c.move_to(cx + k * r, cy + 0.1 * r); c.line_to(cx + k * r * 0.1, cy + 0.85 * r); c.stroke()
    ball(c, cx, cy - 0.12 * r, 0.46 * r, 0.4 * r, "#FF9CC0", None, None, "#D9729C", 3)
    ball(c, cx, cy - 0.52 * r, 0.36 * r, 0.32 * r, "#FFFFFF", None, "#DDE6F5", "#C3D0E6", 3)
    ell(c, cx + 0.04 * r, cy - 0.86 * r, 0.1 * r, 0.1 * r, "#E8283C", 1, "#9E1B2A", 2)

def ic_acik(c, cx, cy, r, t=0.0):
    rrect(c, cx - 0.55 * r, cy - 0.9 * r, 1.1 * r, 1.8 * r, 0.08 * r, "#8A5524")
    rrect(c, cx - 0.47 * r, cy - 0.82 * r, 0.94 * r, 1.72 * r, 0.04 * r, "#FFF0B8")
    ell(c, cx + 0.2 * r, cy + 0.45 * r, 0.3 * r, 0.1 * r, "#FFE27A", 0.7)
    poly(c, [(cx - 0.47 * r, cy - 0.82 * r), (cx - 0.02 * r, cy - 0.7 * r), (cx - 0.02 * r, cy + 0.72 * r), (cx - 0.47 * r, cy + 0.9 * r)], "#B9783F", 1, "#7A4A1E", 3)
    ell(c, cx - 0.1 * r, cy + 0.1 * r, 0.05 * r, 0.05 * r, "#FFD23F")

def ic_kapali(c, cx, cy, r, t=0.0):
    rrect(c, cx - 0.55 * r, cy - 0.9 * r, 1.1 * r, 1.8 * r, 0.08 * r, "#8A5524")
    rrect(c, cx - 0.47 * r, cy - 0.82 * r, 0.94 * r, 1.72 * r, 0.05 * r, "#B9783F", 1, "#7A4A1E", 3)
    for py, ph in ((-0.72, 0.7), (0.1, 0.7)):
        rrect(c, cx - 0.36 * r, cy + py * r, 0.72 * r, ph * r, 0.06 * r, "#A56A33", 1, "#7A4A1E", 2)
    ell(c, cx + 0.3 * r, cy + 0.05 * r, 0.07 * r, 0.07 * r, "#FFD23F", 1, "#B8860B", 2)

def ic_dolu(c, cx, cy, r, t=0.0):
    s = r / 80
    kit.juice_glass(c, cx, cy + 62 * s, s, 1.0, "#FF9F1C", t)

def ic_bos(c, cx, cy, r, t=0.0):
    s = r / 80
    kit.juice_glass(c, cx, cy + 62 * s, s, 0.0, "#FF9F1C", t)

def ic_islak(c, cx, cy, r, t=0.0):
    kit.cloud_c(c, cx - 0.1 * r, cy - 0.35 * r, r / 105, "#8EA2B8", 1.0)
    for i, dx in enumerate((-0.5, -0.05, 0.4)):
        u = (t * 0.9 + i * 0.33) % 1
        kit.raindrop(c, cx + dx * r, cy + 0.25 * r + u * 0.6 * r, r / 50, "#3C8DE8", 1 - u * 0.5)

def ic_kuru(c, cx, cy, r, t=0.0):
    kit.sun(c, cx, cy, 0.5 * r, t)
    for sx in (-1, 1):
        ell(c, cx + sx * 0.18 * r, cy - 0.06 * r, 0.05 * r, 0.07 * r, "#7A4B22")
    curve(c, [(cx - 0.22 * r, cy + 0.12 * r), (cx - 0.1 * r, cy + 0.28 * r), (cx + 0.1 * r, cy + 0.28 * r), (cx + 0.22 * r, cy + 0.12 * r)], "#B96A10", max(2, r * 0.05))

ICON = {
    "sicak": ("Sıcak", "#E8553D", ic_sicak), "soguk": ("Soğuk", "#2E9BFF", ic_soguk),
    "acik": ("Açık", "#2EC27E", ic_acik), "kapali": ("Kapalı", "#9B5DE5", ic_kapali),
    "dolu": ("Dolu", "#FF9F1C", ic_dolu), "bos": ("Boş", "#7A8CA8", ic_bos),
    "islak": ("Islak", "#3C8DE8", ic_islak), "kuru": ("Kuru", "#E0A800", ic_kuru),
}
PAIRS = [("sicak", "soguk"), ("acik", "kapali"), ("dolu", "bos"), ("islak", "kuru")]

def icon_card(c, key, cx, cy, r, t=0.0, k=1.0, ring=None, label=True):
    """yuvarlak kart + ikon + yazi"""
    if k < 0.03:
        return False
    nm, cl, fn = ICON[key]
    card(c, cx, cy, r, k, "#FFF8E8", ring or cl)
    c.save(); c.translate(cx, cy); c.scale(k, k)
    fn(c, 0, -0.1 * r if label else 0, r * 0.5, t)
    if label:
        text(c, nm, 0, r * 0.68, r * 0.26, cl)
    c.restore()
    return True

# ------------------------------------------------------------------ sahne esyalari
def curtain_panel(c, x0, x1, t=0.0, color="#C7B3F5"):
    """ust-alt dolu 'perde' paneli: x0..x1, kenarda dalga, ortada '?'"""
    if x1 - x0 < 4:
        return
    c.save(); c.rectangle(x0, 0, x1 - x0, H); c.clip()
    lin(c, x0, 0, x1, 0, [(0, mixc(color, "#FFFFFF", 0.25)), (1, color)]); c.rectangle(x0, 0, x1 - x0, H); c.fill()
    col(c, "#FFFFFF", 0.25); c.set_line_width(6)
    for k in range(6):
        xx = x0 + (k + 0.5) * (x1 - x0) / 6
        c.new_path(); c.move_to(xx, 0); c.curve_to(xx - 18, H * 0.3, xx + 18, H * 0.6, xx, H); c.stroke()
    text(c, "?", (x0 + x1) / 2, 420, 340, "#FFFFFF", None, 0, "c", 0.55)
    c.restore()
    rrect(c, x0 - 10, 0, 14, H, 6, "#FFFFFF")
    ell(c, x0 - 3, H * 0.5, 22, 22, "#FFD93B", 1, "#FFFFFF", 5)

def chest(c, x, y, u, t=0.0, s=1.0):
    """sandik: (x,y)= alt orta; u=0 kapali, 1 acik"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 130, 16, "#000000", 0.16)
    rrect(c, -105, -118, 210, 118, 14, "#B9783F", 1, "#6F4723", 5)
    for bx in (-70, 55):
        rrect(c, bx, -118, 16, 118, 3, "#D9B15A", 1, "#8A6A22", 3)
    rrect(c, -105, -78, 210, 14, 3, "#D9B15A", 1, "#8A6A22", 3)
    if u > 0.03:
        ell(c, 0, -118, 98, 18 * min(1, u * 1.4), "#FFE27A", 1, "#D9B15A", 3)
        for i in range(7):
            v = (t * 0.8 + i * 0.37) % 1
            kk = min(1, u * 1.3)
            poly(c, kit.star_pts(-70 + i * 23 + 8 * math.sin(t * 3 + i), -126 - v * 120 * kk, 12 * (1 - v) * kk + 2, t * 2 + i, 5, 0.5), "#FFE27A", math.sin(v * math.pi) * kk)
    ly = -118 - 62 * u
    lh = 62 - 36 * u
    rrect(c, -105, ly - (lh - 62), 210, lh + 0, 22, "#C98550", 1, "#6F4723", 5)
    rrect(c, -105 + 4, ly - (lh - 62) + lh * 0.45, 202, 12, 3, "#D9B15A", 1, "#8A6A22", 3)
    ell(c, 0, -112 - 62 * u * 0.3, 14, 14, "#FFD23F", 1, "#8A6A22", 3)
    c.restore()

def door_leaf(c, x, y, w, h, a):
    """kapi: (x,y)= sol-ust (mentese solda); a=0 kapali .. 1.25 rad acik; icinde bahce gorunur"""
    rrect(c, x - 16, y - 16, w + 32, h + 16, 8, "#8A5524")
    c.save(); c.rectangle(x, y, w, h); c.clip()
    lin(c, 0, y, 0, y + h, [(0, "#9AD8FF"), (0.7, "#DFF4FF"), (0.7, "#9BE475"), (1, "#5BBF4A")]); c.rectangle(x, y, w, h); c.fill()
    kit.cloud(c, x + w * 0.55, y + h * 0.22, 0.5)
    c.restore()
    cw = w * math.cos(a)
    poly(c, [(x, y), (x + cw, y + 34 * math.sin(a)), (x + cw, y + h - 34 * math.sin(a)), (x, y + h)], "#B9783F", 1, "#7A4A1E", 4)
    d = 34 * math.sin(a)
    def P(u, v): return (x + cw * u, y + d * u + v * (h - 2 * d * u))
    for v0, v1 in ((0.07, 0.45), (0.54, 0.93)):
        poly(c, [P(0.14, v0), P(0.86, v0), P(0.86, v1), P(0.14, v1)], "#A56A33", 1, "#7A4A1E", 3)
    kx, ky = P(0.85, 0.52)
    ell(c, kx, ky, 10, 10, "#FFD23F", 1, "#B8860B", 3)

def shirt(c, x, y, s, color, wet=0.0, t=0.0):
    """askidaki tisort: (x,y) = ust orta (ip)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 4 * math.sin(t * 2 + x * 0.01) * (1 - wet)
    pts = [(-30, 6), (-12, 0), (12, 0), (30, 6), (60, 34), (46, 56), (32, 44), (32, 120), (-32, 120), (-32, 44), (-46, 56), (-60, 34)]
    pts = [(px + sw * (py / 120), py) for px, py in pts]
    poly(c, pts, mixc(color, "#2E5FA0", 0.32 * wet), 1, mixc(color, "#000000", 0.25), 3)
    if wet > 0.3:
        for i in range(3):
            u = (t * 0.9 + i * 0.37) % 1
            kit.raindrop(c, -20 + i * 20, 125 + u * 60, 0.55, "#4DA3FF", (1 - u) * wet)
    c.restore()

def pants(c, x, y, s, color, wet=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 4 * math.sin(t * 2 + x * 0.013) * (1 - wet)
    pts = [(-34, 0), (34, 0), (38, 40), (36, 140), (6, 140), (0, 50), (-6, 140), (-36, 140), (-38, 40)]
    pts = [(px + sw * (py / 140), py) for px, py in pts]
    poly(c, pts, mixc(color, "#2E5FA0", 0.32 * wet), 1, mixc(color, "#000000", 0.25), 3)
    if wet > 0.3:
        for i in range(2):
            u = (t * 0.9 + i * 0.5) % 1
            kit.raindrop(c, -20 + i * 40, 146 + u * 60, 0.55, "#4DA3FF", (1 - u) * wet)
    c.restore()

def sock(c, x, y, s, color, wet=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 3 * math.sin(t * 2 + x * 0.02) * (1 - wet)
    pts = [(-16, 0), (16, 0), (16, 60), (40, 84), (36, 104), (-14, 104), (-16, 60)]
    pts = [(px + sw * (py / 100), py) for px, py in pts]
    poly(c, pts, mixc(color, "#2E5FA0", 0.32 * wet), 1, mixc(color, "#000000", 0.25), 3)
    rrect(c, -16 + sw * 0.05, 0, 32, 14, 3, "#FFFFFF", 0.9)
    if wet > 0.3:
        u = (t * 0.9 + x * 0.01) % 1
        kit.raindrop(c, 0, 110 + u * 50, 0.5, "#4DA3FF", (1 - u) * wet)
    c.restore()

def seesaw_base(c, cx, cy):
    poly(c, [(cx - 54, cy + 90), (cx + 54, cy + 90), (cx, cy)], "#8A5A2B", 1, "#5A3A1A", 4)
    ell(c, cx, cy + 92, 90, 12, "#000000", 0.18)
