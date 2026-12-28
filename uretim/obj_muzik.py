"""28 Aralik - A: Muzik Aletleri. Sahne/kulis/orkestra arka planlari, aletler (davul, tef, fluft, ksilofon, gitar),
Dikenli (ozgun kirpi karakteri) ve sentezlenmis enstruman sesleri. Hepsi ozgun cizim ve sentez; telifli melodi yok."""
import math, random
import numpy as np
from sinema import *
import kit

SR = kit.SR

# ------------------------------------------------------------------ yardimcilar
def hgrad(c, x0, x1, stops):
    g = cairo.LinearGradient(x0, 0, x1, 0)
    for o, h in stops:
        g.add_color_stop_rgb(o, *rgb(h))
    c.set_source(g)

def hitk(t, times, tau=0.09):
    """son vurustan beri 1 -> 0 sonen deger"""
    k = 0.0
    for h in times:
        if t >= h:
            k = max(k, math.exp(-(t - h) / tau))
    return k

def swing(t, times, pre=0.11, post=0.2):
    """cubuk/tokmak asagi inme miktari (vurustan hemen once tepe)"""
    u = 0.0
    for h in times:
        d = t - h
        if -pre <= d <= 0: u = max(u, 1 + d / pre)
        elif 0 < d < post: u = max(u, 1 - d / post)
    return u

def nota(c, x, y, size, color, a=1.0, ch="\u266a"):
    text(c, ch, x, y, size, color, "#FFFFFF", 3, a=a)

def nota_yagmuru(c, t, t0, t1, x0, y0, n=5, rise=170, spread=90, size=44, seed=1):
    """t0..t1 arasi yukari suzulen notalar"""
    if t < t0 or t > t1 + 1.2: return
    cols = ("#FF4D6D", "#FF9F1C", "#2EC27E", "#2E9BFF", "#9B5DE5")
    for i in range(n):
        ph = (t - t0) * 0.7 + i / n
        q = ph % 1.0
        if t > t1 and q + (t - t1) * 0.7 > 1.0: continue
        a = min(1, q * 5) * (1 - q)
        nota(c, x0 + spread * math.sin(i * 2.3 + q * 3), y0 - rise * q, size * (0.8 + 0.4 * ((i * 7) % 3) / 2), cols[i % 5], a, "\u266a\u266b"[i % 2])

# ------------------------------------------------------------------ sahne temalari
THEMES = {
    "kirmizi": dict(wall=("#3A1F5E", "#6A3BA0"), curtain=("#7E1226", "#E04A5C"), floor=("#C98A4B", "#8A5428"), gold="#FFD35A"),
    "yesil":   dict(wall=("#0F4054", "#2A8F8A"), curtain=("#13644A", "#4BD39A"), floor=("#C8A06A", "#86602F"), gold="#FFE27A"),
    "mor":     dict(wall=("#241A5C", "#5F48C4"), curtain=("#4A2090", "#B08CFF"), floor=("#B98A5E", "#7C5230"), gold="#FFE27A"),
    "turuncu": dict(wall=("#6E2814", "#E27A3E"), curtain=("#B73A08", "#FFA24A"), floor=("#D9A066", "#94622F"), gold="#FFF1A8"),
    "mavi":    dict(wall=("#0C1D52", "#2E64CC"), curtain=("#1A45C4", "#70AEFF"), floor=("#BE9060", "#7E5530"), gold="#FFE27A"),
}
FLOOR_Y = 548
CB = 664   # perde alt kenari (altinda sahne zemini gorunur)

def _salon_base(th):
    def b(cc):
        lin(cc, 0, 0, 0, FLOOR_Y, [(0, th["wall"][0]), (1, th["wall"][1])]); cc.rectangle(0, 0, W, FLOOR_Y + 2); cc.fill()
        # arka duvar: alti n kemer + yildizlar
        rng = random.Random(4)
        for i in range(34):
            star(cc, rng.random() * W, 60 + rng.random() * 380, 5 + rng.random() * 9, "#FFFFFF", rng.random(), None, 0)
        cc.new_path(); cc.arc(W / 2, FLOOR_Y + 10, 400, math.pi, 2 * math.pi)
        col(cc, th["gold"], 0.55); cc.set_line_width(10); cc.stroke()
        cc.new_path(); cc.arc(W / 2, FLOOR_Y + 10, 350, math.pi, 2 * math.pi)
        col(cc, "#FFFFFF", 0.10); cc.set_line_width(40); cc.stroke()
        # zemin
        lin(cc, 0, FLOOR_Y, 0, H, [(0, th["floor"][0]), (1, th["floor"][1])]); cc.rectangle(0, FLOOR_Y, W, H - FLOOR_Y); cc.fill()
        for i in range(9):
            yy = FLOOR_Y + 8 + i * i * 2.6 + i * 6
            if yy > H: break
            col(cc, "#5A3418", 0.28); cc.set_line_width(2 + i * 0.3); cc.new_path(); cc.move_to(0, yy); cc.line_to(W, yy); cc.stroke()
        col(cc, "#FFFFFF", 0.12); cc.rectangle(0, FLOOR_Y, W, 8); cc.fill()
    return b

def _curtains(c, th, k, t):
    """k: 0 kapali, 1 tamamen acik"""
    e = ease_io(k)
    w = lerp(W / 2 + 10, 168, e)
    for side in (-1, 1):
        x_out = 0 if side < 0 else W
        x_in = w if side < 0 else W - w
        x_mid = x_in + side * 58 * e
        c.new_path(); c.move_to(x_out, 0); c.line_to(x_in, 0)
        c.curve_to(x_in, 200, x_mid, 290, x_mid, 410)
        c.curve_to(x_mid, 540, x_in, 600, x_in, CB); c.line_to(x_out, CB); c.close_path()
        xa, xb = (x_out, x_in) if side < 0 else (x_in, x_out)
        g = cairo.LinearGradient(xa, 0, xb, 0)
        nf = 8
        for i in range(nf + 1):
            sh = 0.5 + 0.5 * math.cos(i * math.pi * 1.0)
            g.add_color_stop_rgb(i / nf, *rgb(mixc(th["curtain"][0], th["curtain"][1], 0.15 + 0.7 * sh)))
        c.set_source(g); c.fill_preserve(); col(c, "#000000", 0.25); c.set_line_width(3); c.stroke()
        # alt saçak
        rrect(c, min(x_out, x_in), CB - 10, abs(x_in - x_out), 10, 3, th["gold"], 1, "#C99A1C", 2)
        # altin ip + puskul
        yy = 410
        ell(c, x_mid, yy, 16, 16, th["gold"], 1, "#C99A1C", 3)
        for j in range(-2, 3):
            rrect(c, x_mid + j * 6 - 2, yy + 8, 4, 40 + (2 - abs(j)) * 4, 2, th["gold"], 1, "#C99A1C", 1.5)
    # drape ust
    c.new_path(); c.move_to(0, 0); c.line_to(W, 0); c.line_to(W, 62)
    n = 14; sw = W / n
    for i in range(n):
        x1 = W - i * sw; x0 = x1 - sw
        c.curve_to(x1 - sw * 0.1, 62 + 62, x0 + sw * 0.1, 62 + 62, x0, 62)
    c.close_path()
    g = cairo.LinearGradient(0, 0, 0, 126); g.add_color_stop_rgb(0, *rgb(th["curtain"][0])); g.add_color_stop_rgb(1, *rgb(mixc(th["curtain"][0], th["curtain"][1], 0.5)))
    c.set_source(g); c.fill_preserve(); col(c, th["gold"]); c.set_line_width(5); c.stroke()
    for i in range(n):
        ell(c, i * sw + sw / 2, 118, 6, 6, th["gold"])

def salon(c, t, theme="kirmizi", k=1.0, spots=(310, 970), disco=False, footlights=True):
    th = THEMES[theme]
    layer(c, "mz_salon_" + theme, _salon_base(th))
    # spot isik konileri
    for i, sx in enumerate(spots):
        if disco:
            hue = (t * 0.35 + i * 0.3) % 1.0
            r_, g_, b_ = _hsv(hue)
            cl = '#%02x%02x%02x' % (int(r_ * 255), int(g_ * 255), int(b_ * 255))
            sx = sx + 160 * math.sin(t * 1.3 + i * 2.1)
        else:
            cl = "#FFF4B8"
        poly(c, [(sx - 14, 0), (sx + 14, 0), (sx + 175, FLOOR_Y + 90), (sx - 175, FLOOR_Y + 90)], cl, 0.13)
        ell(c, sx, FLOOR_Y + 70, 190, 36, cl, 0.24)
    _curtains(c, th, k, t)
    if footlights:
        for i in range(21):
            xx = 30 + i * 61
            a = 0.65 + 0.3 * math.sin(t * 3 + i)
            ell(c, xx, H - 12, 15, 15, "#FFE27A", a * 0.35)
            ell(c, xx, H - 12, 7, 7, "#FFF6C8", a)

def _hsv(h, s=0.55, v=1.0):
    import colorsys
    return colorsys.hsv_to_rgb(h, s, v)

def kulis(c, t):
    def b(cc):
        lin(cc, 0, 0, 0, 560, [(0, "#F2D9AE"), (1, "#E2B97E")]); cc.rectangle(0, 0, W, 560); cc.fill()
        for r_ in range(9):
            for kx in range(-1, 22):
                bx = kx * 66 + (33 if r_ % 2 else 0)
                rrect(cc, bx + 2, r_ * 31 + 4, 62, 27, 5, "#E9C48E", 0.55, "#D3A468", 1.5)
        lin(cc, 0, 560, 0, H, [(0, "#9C7449"), (1, "#6E4D2D")]); cc.rectangle(0, 560, W, H - 560); cc.fill()
        for i in range(14):
            col(cc, "#4A301A", 0.3); cc.set_line_width(2); cc.new_path(); cc.move_to(i * 100 + 20, 560); cc.line_to(i * 100 - 60 + 20 * (i - 6) * 0.3, H); cc.stroke()
        # raf
        rrect(cc, 150, 392, 980, 24, 8, "#9A6B3C", 1, "#6C4421", 3)
        for bx in (200, 640, 1060):
            poly(cc, [(bx, 416), (bx + 40, 416), (bx, 470)], "#7B5230")
        # makyaj aynasi (sol) ve portmanto (sag)
        rrect(cc, 24, 180, 124, 190, 22, "#FFFFFF", 1, "#E5B94E", 6)
        lin(cc, 0, 196, 0, 356, [(0, "#9ED8FF"), (1, "#E7F7FF")]); cc.rectangle(40, 196, 92, 160); cc.fill()
        for i in range(8):
            ell(cc, 24 + 12 + (i % 2) * 100, 196 + (i // 2) * 52 + 10, 9, 9, "#FFF3B0", 1, "#E5B94E", 2)
        rrect(cc, 1160, 80, 8, 460, 4, "#8A6A45")
        rrect(cc, 1150, 120, 100, 10, 5, "#8A6A45")
        for i, cl in enumerate(("#FF6B8B", "#4DA3FF", "#FFD93B")):
            rrect(cc, 1160 - 4 + i * 30, 130, 26, 150 - i * 12, 7, cl, 1, mixc(cl, "#000000", .25), 2)
    layer(c, "mz_kulis", b)
    # lamba
    for lx in (330, 760):
        rrect(c, lx - 2, 0, 4, 60, 2, "#8A6A45")
        poly(c, [(lx - 30, 110), (lx + 30, 110), (lx + 16, 62), (lx - 16, 62)], "#FFD66B", 1, "#D9A63A", 3)
        g = cairo.RadialGradient(lx, 120, 6, lx, 160, 190)
        g.add_color_stop_rgba(0, 1, .95, .6, .55); g.add_color_stop_rgba(1, 1, .95, .6, 0)
        c.set_source(g); c.arc(lx, 160, 190, 0, 6.29); c.fill()
    sp = 0.5 + 0.5 * math.sin(t * 3)
    twinkle(c, t, 92, 250, 20 + 5 * sp, "#FFFFFF", 0.4)

def orkestra(c, t):
    def b(cc):
        lin(cc, 0, 0, 0, H, [(0, "#0F1F46"), (1, "#27498A")]); cc.rectangle(0, 0, W, H); cc.fill()
        rng = random.Random(9)
        for i in range(26):
            star(cc, rng.random() * W, 20 + rng.random() * 260, 3 + rng.random() * 5, "#FFFFFF", rng.random(), None, 0)
        # arka sira sandalye silueti
        for i in range(12):
            sx = 60 + i * 105
            rrect(cc, sx - 22, 400, 44, 60, 12, "#1A2F66"); rrect(cc, sx - 26, 450, 52, 24, 8, "#1A2F66")
        lin(cc, 0, 520, 0, H, [(0, "#2C4C95"), (1, "#1A3070")]); cc.rectangle(0, 520, W, H - 520); cc.fill()
        # nota sehpalari
        for sx, sy, ss in ((90, 640, 1.0), (260, 600, 0.8), (1010, 600, 0.8), (1190, 640, 1.0)):
            rrect(cc, sx - 3 * ss, sy - 150 * ss, 6 * ss, 150 * ss, 3, "#C9A25E")
            poly(cc, [(sx - 52 * ss, sy - 150 * ss), (sx + 52 * ss, sy - 150 * ss), (sx + 40 * ss, sy - 205 * ss), (sx - 40 * ss, sy - 205 * ss)], "#FFFFFF", 1, "#C9A25E", 3)
            for j in range(4):
                col(cc, "#7A6AA8", 0.7); cc.set_line_width(2); cc.new_path(); cc.move_to(sx - 30 * ss, sy - (160 + j * 10) * ss); cc.line_to(sx + 30 * ss, sy - (160 + j * 10) * ss); cc.stroke()
            ell(cc, sx, sy + 2, 36 * ss, 9 * ss, "#0C1838", 0.5)
    layer(c, "mz_orkestra", b)
    # isik ipi
    c.new_path()
    for i in range(0, W + 40, 20):
        yy = 36 + 30 * math.sin(i / W * math.pi)
        (c.move_to if i == 0 else c.line_to)(i, yy)
    col(c, "#C9A25E", 0.8); c.set_line_width(3); c.stroke()
    for i in range(0, W + 40, 90):
        yy = 36 + 30 * math.sin(i / W * math.pi)
        a = 0.6 + 0.4 * math.sin(t * 3 + i * 0.05)
        ell(c, i, yy + 12, 22, 22, "#FFE27A", 0.22 * a); ell(c, i, yy + 12, 10, 12, "#FFF1A8", a)

# ------------------------------------------------------------------ aletler
def davul(c, x, y, s=1.0, hit=0.0, t=0.0, shell=("#C8243E", "#FF6F7E")):
    """x,y: taban merkezi. rx=118*s"""
    rx, ry, h = 118 * s, 34 * s, 112 * s
    ytop = y - h
    shadow(c, x, y + 6 * s, rx * 1.05, 0.25)
    # govde
    c.new_path(); c.rectangle(x - rx, ytop, 2 * rx, h - ry)
    c.save(); c.translate(x, y - ry); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, math.pi); c.restore()
    hgrad(c, x - rx, x + rx, [(0, shell[0]), (0.35, shell[1]), (0.7, mixc(shell[0], shell[1], 0.4)), (1, shell[0])])
    c.fill_preserve(); col(c, mixc(shell[0], "#000000", 0.35)); c.set_line_width(4 * s); c.stroke()
    # ip zikzak
    pts = []
    for i in range(10):
        u = -1 + i * 2 / 9; px = x + u * rx * 0.97
        if i % 2 == 0: py = ytop + ry * math.sqrt(max(0, 1 - u * u)) + 10 * s
        else: py = (y - ry) + ry * math.sqrt(max(0, 1 - u * u)) - 8 * s
        pts.append((px, py))
    col(c, "#FFF6DA", 0.95); c.set_line_width(5 * s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()
    # alt cember
    c.new_path(); c.save(); c.translate(x, y - ry); c.scale(rx, ry); c.arc(0, 0, 1, 0, math.pi); c.restore()
    col(c, "#FFC93B"); c.set_line_width(8 * s); c.stroke()
    # ust deri
    sk = mixc("#FFF3D6", "#E9C98A", min(1, hit) * 0.8)
    ell(c, x, ytop, rx, ry, sk, 1, "#FFC93B", 8 * s)
    ell(c, x, ytop, rx * 0.8, ry * 0.8, mixc(sk, "#FFFFFF", 0.35), 0.65)
    if hit > 0.04:
        for j in range(2):
            q = clamp((1 - hit) * 0.9 + j * 0.25)
            c.save(); c.translate(x, ytop); c.scale(rx * (0.2 + 0.75 * q), ry * (0.2 + 0.75 * q)); c.new_sub_path(); c.arc(0, 0, 1, 0, 6.29); c.restore()
            col(c, "#C98A3C", 0.7 * hit * (1 - q)); c.set_line_width(4); c.stroke()

def sopa(c, px, py, ang, L=120.0, w=10.0, tip="#FF9F1C"):
    dx, dy = math.cos(ang), math.sin(ang)
    p0 = (px - dx * 34, py - dy * 34); p1 = (px + dx * L, py + dy * L)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    col(c, "#7A4B22"); c.set_line_width(w + 4); c.new_path(); c.move_to(*p0); c.line_to(*p1); c.stroke()
    col(c, "#EFC27F"); c.set_line_width(w); c.new_path(); c.move_to(*p0); c.line_to(*p1); c.stroke()
    ell(c, p1[0], p1[1], w * 0.95, w * 0.95, tip, 1, "#7A4B22", 3)

def paw(c, x, y, r=13):
    ell(c, x, y, r, r * 0.92, "#FFFFFF", 1, "#D8D3EA", 3)

def tef(c, x, y, r=60, rot=0.0, shake=0.0, t=0.0):
    c.save(); c.translate(x, y); c.rotate(rot + 0.10 * shake * math.sin(t * 34))
    ell(c, 0, 0, r, r, "#B96F33", 1, "#6F3E16", 4)
    ell(c, 0, 0, r * 0.78, r * 0.78, "#FFF0CC", 1, "#E4C98E", 3)
    for i in range(6):
        a = i * math.pi / 3 + 0.2
        ell(c, math.cos(a) * r * 0.45, math.sin(a) * r * 0.45, r * 0.07, r * 0.07, ("#FF4D6D", "#2E9BFF", "#FFC93B")[i % 3], 0.9)
    star(c, 0, 0, r * 0.22, "#FF9F1C", 0.3, "#E67A00", 2)
    for i in range(5):
        a = i * 2 * math.pi / 5 - 1.2
        cx_, cy_ = math.cos(a) * r * 0.9, math.sin(a) * r * 0.9
        c.save(); c.translate(cx_, cy_); c.rotate(a + math.pi / 2)
        rrect(c, -r * 0.16, -r * 0.07, r * 0.32, r * 0.14, r * 0.05, "#4A2A12")
        for sx in (-1, 1):
            dj = shake * 3.5 * math.sin(t * 38 + i * 1.7 + sx)
            ell(c, sx * r * 0.14 + dj, 0, r * 0.12, r * 0.12, "#FFD93B", 1, "#C99A1C", 2)
        c.restore()
    c.restore()

def tup(c, p0, p1, w, c_main, c_dark, cap=cairo.LINE_CAP_ROUND):
    c.set_line_cap(cap)
    col(c, c_dark); c.set_line_width(w + 5); c.new_path(); c.move_to(*p0); c.line_to(*p1); c.stroke()
    col(c, c_main); c.set_line_width(w); c.new_path(); c.move_to(*p0); c.line_to(*p1); c.stroke()
    # parlak serit
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    col(c, "#FFFFFF", 0.45); c.set_line_width(w * 0.22); c.new_path()
    c.move_to(p0[0] + nx * w * 0.22, p0[1] + ny * w * 0.22); c.line_to(p1[0] + nx * w * 0.22, p1[1] + ny * w * 0.22); c.stroke()

def flut(c, p0, p1, w=17):
    """blok flut: p0 agiz ucu, p1 alt uc"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    tup(c, p0, p1, w, "#4FC3F7", "#1C6FA8")
    tup(c, p0, (p0[0] + ux * 20, p0[1] + uy * 20), w * 1.18, "#FFD93B", "#B8860B")
    tup(c, (p1[0] - ux * 16, p1[1] - uy * 16), p1, w * 1.18, "#FFD93B", "#B8860B")
    for i in range(5):
        q = 0.30 + i * 0.13 + (0.05 if i > 2 else 0)
        ell(c, p0[0] + dx * q, p0[1] + dy * q, w * 0.26, w * 0.26, "#12456E")

BAR_COL = ["#FF4D6D", "#FF9F1C", "#FFD60A", "#5FD068", "#2EC5C5", "#2E9BFF", "#7A5CFF", "#E056FD"]
def ksilofon_x(x, s, i):
    return x + (i - 3.5) * 78 * s

def ksilofon(c, x, y, s=1.0, active=None, glow=(), t=0.0):
    """x,y: orta; 8 renkli tus, soldan saga kisalir (alcak -> yuksek)"""
    x0, x1 = ksilofon_x(x, s, 0) - 50 * s, ksilofon_x(x, s, 7) + 50 * s
    shadow(c, x, y + 130 * s, (x1 - x0) / 2, 0.22)
    # ayaklar
    for fx in (x0 + 24 * s, x1 - 24 * s):
        rrect(c, fx - 9 * s, y + 40 * s, 18 * s, 100 * s, 6 * s, "#8A5A2C", 1, "#5E3A1C", 2)
    for ry_ in (-50, 50):
        rrect(c, x0, y + ry_ * s - 8 * s, x1 - x0, 16 * s, 8 * s, "#B97C3D", 1, "#6F4420", 3)
    for i in range(8):
        ln = (250 - i * 17) * s; bw = 62 * s; bx = ksilofon_x(x, s, i)
        dy = 7 * s * (1 if active == i else 0)
        g = i in glow
        if g or active == i:
            ell(c, bx, y + dy, bw * 0.95, ln * 0.62, "#FFF6B0", 0.35 + 0.15 * math.sin(t * 12))
        rrect(c, bx - bw / 2, y - ln / 2 + dy, bw, ln, 14 * s, BAR_COL[i], 1, mixc(BAR_COL[i], "#000000", 0.3), 3)
        rrect(c, bx - bw * 0.36, y - ln / 2 + 10 * s + dy, bw * 0.16, ln - 20 * s, 5 * s, "#FFFFFF", 0.38)
        for ry_ in (-50, 50):
            ell(c, bx, y + ry_ * s + dy, 5 * s, 5 * s, "#FFF6DA", 1, "#7A4B22", 1.5)
        if active == i:
            twinkle(c, t, bx + 22 * s, y - ln / 2 - 10 * s, 18 * s, "#FFFFFF", i)

def tokmak(c, p0, p1, head="#FF4D6D"):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    col(c, "#6B4220"); c.set_line_width(9); c.new_path(); c.move_to(*p0); c.line_to(*p1); c.stroke()
    col(c, "#E7B876"); c.set_line_width(5); c.new_path(); c.move_to(*p0); c.line_to(*p1); c.stroke()
    ell(c, p1[0], p1[1], 14, 14, head, 1, mixc(head, "#000000", .35), 3)
    ell(c, p1[0] - 4, p1[1] - 4, 4, 4, "#FFFFFF", 0.7)

def gitar(c, cx, cy, ang=-0.55, s=1.0, vib=0.0, t=0.0):
    """govde merkezi (cx,cy); sap ang yonunde"""
    c.save(); c.translate(cx, cy); c.rotate(ang); c.scale(s, s)
    # sap
    rrect(c, 40, -13, 190, 26, 6, "#6B3F1D", 1, "#3E2310", 3)
    for i in range(1, 7):
        col(c, "#E8D9B0"); c.set_line_width(2.5); c.new_path(); c.move_to(40 + i * 28, -13); c.line_to(40 + i * 28, 13); c.stroke()
    rrect(c, 222, -19, 56, 38, 10, "#4A2A12", 1, "#2A170A", 3)
    for i in range(3):
        for sy in (-1, 1):
            ell(c, 232 + i * 16, sy * 24, 6, 6, "#FFD93B", 1, "#B8860B", 1.5)
    # govde (iki lob)
    ball(c, -10, 0, 62, 56, "#E58A2E", "#FFC878", "#B35C14", "#7A3E0C", 4)
    ball(c, 52, 0, 38, 34, "#E58A2E", "#FFC878", "#B35C14", "#7A3E0C", 4)
    ball(c, 8, 0, 56, 50, "#E58A2E", "#FFC878", "#B35C14", None)
    ell(c, 12, 0, 21, 21, "#3A1E0A", 1, "#7A3E0C", 3)
    rrect(c, -38, -9, 14, 18, 4, "#5A3416")
    # teller
    for i in range(6):
        yy = -8 + i * 3.2 + vib * math.sin(t * 60 + i) * 1.4
        col(c, "#F5F0E0", 0.95); c.set_line_width(1.6); c.new_path(); c.move_to(-30, yy * 0.9); c.line_to(250, yy * 0.45 + 0); c.stroke()
    c.restore()

# ------------------------------------------------------------------ Dikenli (kirpi)
def kirpi(c, x, y, s=1.0, t=0.0, mouth=0.0, mood="happy", hold=None, hands=None, lift=0.0, sq=0.0, tilt=0.0, hat=None):
    c.save(); c.translate(x, y)
    shadow(c, 0, 0, 82 * s, 0.22)
    c.translate(0, -lift); c.scale(s * (1 + sq), s * (1 - sq + 0.01 * math.sin(t * 2.2))); c.rotate(tilt)
    # sirt dikenleri
    R = 96; pts = []; N = 30
    for i in range(N + 1):
        a = math.pi - 0.28 + i * (math.pi + 0.56) / N
        r_ = R + (22 if i % 2 == 0 else 2)
        pts.append((r_ * math.cos(a), -88 + r_ * 0.95 * math.sin(a)))
    pts += [(78, -30), (-78, -30)]
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()
    g = cairo.LinearGradient(0, -200, 0, -30); g.add_color_stop_rgb(0, *rgb("#9A6B4B")); g.add_color_stop_rgb(1, *rgb("#5E3F2D"))
    c.set_source(g); c.fill_preserve(); col(c, "#3F2A1E"); c.set_line_width(3); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for i in range(1, N, 2):
        px, py = pts[i]; ell(c, px * 0.985, py * 0.985 + 1, 3.5, 3.5, "#C9976E", 0.9)
    # ayaklar
    for sx in (-1, 1):
        ball(c, sx * 34, -10, 25, 14, "#E9B98A", None, None, "#B8895E", 3)
    # govde
    ball(c, 0, -66, 70, 62, "#F6D3AE", "#FFF0DC", "#E7B98A", "#C99A6C", 3)
    ball(c, 0, -56, 40, 40, "#FFEBD2", "#FFFFFF", "#FAD9B4")
    # yuz
    ball(c, 0, -100, 52, 44, "#FFE8CF", "#FFFFFF", "#F4CFA8", "#D9A978", 3)
    for sx in (-1, 1):
        ball(c, sx * 50, -136, 18, 18, "#E9B98A", None, None, "#B8895E", 3)
        ell(c, sx * 50, -135, 9, 9, "#FFB3C6")
    blink = (t + 0.9) % 3.6 < 0.12
    for sx in (-1, 1):
        ex, ey = sx * 22, -104
        if blink or mood == "sleep":
            curve(c, [(ex - 9, ey), (ex - 4, ey + 7), (ex + 4, ey + 7), (ex + 9, ey)], INK, 3.5)
        else:
            ell(c, ex, ey, 11, 13, "#FFFFFF"); ell(c, ex + 1.5, ey + 1, 7.5, 9.5, INK); ell(c, ex + 4, ey - 3, 3, 3.4, "#FFFFFF")
        ell(c, sx * 36, -86, 10, 6, "#FF9DBA", 0.65)
    ball(c, 0, -88, 12, 9, "#4A3036", "#7A5560", "#2E1C20")
    if mouth > 0.05:
        ell(c, 0, -73 + 5 * mouth, 9 + 4 * mouth, 3 + 10 * mouth, "#8E2F52")
    else:
        curve(c, [(0, -80), (-2, -68), (-14, -68), (-18, -75)], INK, 3.2); curve(c, [(0, -80), (2, -68), (14, -68), (18, -75)], INK, 3.2)
    if hat: hat(c)
    if hold is not None: hold(c)
    hl, hr = hands if hands else ((-62, -34), (62, -34))
    for sx, (hx, hy) in ((-1, hl), (1, hr)):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        col(c, "#C99A6C"); c.set_line_width(23); c.new_path(); c.move_to(sx * 50, -62); c.line_to(hx, hy); c.stroke()
        col(c, "#F6D3AE"); c.set_line_width(18); c.new_path(); c.move_to(sx * 50, -62); c.line_to(hx, hy); c.stroke()
        ell(c, hx, hy, 12, 11, "#F6D3AE", 1, "#C99A6C", 3)
    c.restore()

# ------------------------------------------------------------------ ses sentezi (ozgun, basit)
_rng = np.random.default_rng(11)
def _noise(n):
    return _rng.uniform(-1, 1, n).astype(np.float32)

def s_tom(f0=140, dur=0.55, amp=0.7):
    n = int(dur * SR); t = np.arange(n) / SR
    fr = f0 * (1 + 1.1 * np.exp(-t * 30)); ph = 2 * np.pi * np.cumsum(fr) / SR
    s = np.sin(ph) * np.exp(-t * 8) * 0.9 + _noise(n) * np.exp(-t * 60) * 0.25
    s = s * np.minimum(1, t / 0.002)
    return (s * amp).astype(np.float32)

def s_tef(dur=0.42, amp=0.7):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n, np.float32)
    for k in range(7):
        i0 = int(k * 0.045 * SR); m = n - i0
        tt = np.arange(m) / SR
        nz = np.diff(_noise(m + 1)) * 0.5
        jing = sum(np.sin(2 * np.pi * f * tt + k) for f in (3100, 4300, 5200, 6100)) * 0.22
        s[i0:] += ((nz * 0.8 + jing) * np.exp(-tt * (38 + k * 4))).astype(np.float32)
    s *= np.minimum(1, t / 0.003) * np.exp(-t * 3.5)
    return (s * amp).astype(np.float32)

def s_flut(f, dur=0.5, amp=0.30):
    n = int(dur * SR); t = np.arange(n) / SR
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.3 * t) * np.minimum(1, t / 0.2)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    s = np.sin(ph) + 0.28 * np.sin(2 * ph) + 0.07 * np.sin(3 * ph)
    br = np.convolve(_noise(n), np.ones(8) / 8, mode="same") * 0.05
    env = np.minimum(1, t / 0.06) * np.minimum(1, np.maximum(0, (dur - t)) / 0.09)
    return ((s + br) * env * amp).astype(np.float32)

def s_xylo(f, dur=0.95, amp=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * t) * np.exp(-t * 5.2) + 0.40 * np.sin(2 * np.pi * f * 3.97 * t) * np.exp(-t * 17)
         + 0.16 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 38))
    s = s * np.minimum(1, t / 0.0025)
    return (s * amp).astype(np.float32)

def s_gitar(f, dur=1.5, amp=0.38):
    n = int(dur * SR); N = max(2, int(SR / f))
    buf = np.convolve(_rng.uniform(-1, 1, N + 2), np.ones(3) / 3, mode="same")[:N].astype(np.float64)
    out = np.zeros(n, np.float64)
    for i in range(n):
        j = i % N; out[i] = buf[j]; buf[j] = 0.4975 * (buf[j] + buf[(j + 1) % N])
    out *= np.minimum(1, np.arange(n) / SR / 0.003) * np.minimum(1, np.maximum(0, (dur - np.arange(n) / SR)) / 0.15)
    out = out / max(1e-6, np.abs(out).max())
    return (out * amp).astype(np.float32)

def mixparts(parts):
    end = max(o + len(a) / SR for o, a in parts)
    out = np.zeros(int((end + 0.1) * SR), np.float32)
    for o, a in parts:
        i0 = int(o * SR); out[i0:i0 + len(a)] += a
    return out

# frekanslar
F = dict(C5=523.25, D5=587.33, E5=659.25, F5=698.46, G5=783.99, A5=880.0, B5=987.77, C6=1046.5, D6=1174.66)
SCALE = [F["C5"], F["D5"], F["E5"], F["F5"], F["G5"], F["A5"], F["B5"], F["C6"]]

# desen tanimlari: (zaman_ofseti, veri) -- hem ses hem gorsel kullanir
DAVUL_YAVAS = [0.0, 0.95, 1.9]
DAVUL_HIZLI = [i * 0.17 for i in range(8)]
Q_DAVUL = [0.0, 0.55, 1.1, 1.38, 1.66]
Q_TEF = [0.0, 0.7, 1.4]
TEF_DEMO = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5]
FLUT_DEMO = [(0.0, 784.0, .38), (0.42, 880.0, .38), (0.84, 988.0, .38), (1.26, 1175.0, .95), (2.3, 988.0, .38), (2.72, 880.0, .8)]
Q_FLUT = [(0.0, 880.0, .4), (0.45, 988.0, .4), (0.9, 1175.0, .7), (1.65, 988.0, .4), (2.1, 880.0, .8)]
XYLO_LOW = [(0.0, 0), (0.55, 1), (1.1, 2)]
XYLO_HIGH = [(0.0, 5), (0.55, 6), (1.1, 7)]
XYLO_SCALE = [(i * 0.42, i) for i in range(8)]
GITAR_DEMO = [(0.0, 130.8), (0.07, 196.0), (0.14, 261.6), (0.21, 329.6), (0.28, 392.0),
              (1.3, 196.0), (1.62, 261.6), (1.94, 329.6), (2.26, 392.0), (2.58, 523.25)]
KONSER_DAVUL = [0.0, 0.3, 0.6, 0.75, 0.9, 1.2]

def b_davul(offs, f0=140): return mixparts([(o, s_tom(f0)) for o in offs])
def b_tef(offs): return mixparts([(o, s_tef()) for o in offs])
def b_flut(notes): return mixparts([(o, s_flut(f, d)) for o, f, d in notes])
def b_xylo(notes): return mixparts([(o, s_xylo(SCALE[i])) for o, i in notes])
def b_gitar(notes): return mixparts([(o, s_gitar(f)) for o, f in notes])

_LEN = {}
def llen(line):
    v = _LEN.get(line)
    if v is None:
        v = len(kit.tts_lines([line])[line]) / SR; _LEN[line] = v
    return v

def reg(name, line, builder, extra=0.3):
    """konusma bittikten sonra extra sn sonra calan efekt (cumle basina bagli)"""
    def f():
        a = builder()
        return np.concatenate([np.zeros(int((llen(line) + extra) * SR), np.float32), a]).astype(np.float32)
    kit.SFX[name] = f

def reg0(name, builder):
    kit.SFX[name] = builder

def t0(x, i, extra=0.3):
    """i. cumlenin bittigi an + extra: desenin gorsel baslangici"""
    return x.at(i) + x.cues.lens[i] + extra
