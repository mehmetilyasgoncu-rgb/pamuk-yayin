"""30 Aralik - Tohumdan Cicege: toprak kesiti arka plani, tohum, kok, govde/yaprak/cicek buyumesi, solucan, karinca, sulama kabi, ikonlar.
Baska dosyalari degistirmez. Butun nesneler 'dunya' koordinatlarinda (1280x720) cizilir: toprak yuzeyi GY, bitki x = PX, tohum derinligi SEEDY."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
import cairocffi as cairo
import sinema
from ortak import *

RB = ["#FF4D6D", "#FF9F1C", "#F5C400", "#2EC27E", "#2E9BFF", "#9B5DE5"]
GY = 340          # toprak yuzeyi
PX = 820          # bitkinin x'i
SEEDY = 500       # tohum derinligi
LFULL = 410       # tam boy govde uzunlugu (tohumdan)
GREEN, GREEN_D, GREEN_L = "#3FB04F", "#23803A", "#8BE07A"
ROOT, ROOT_D = "#FBF0D2", "#C9A66B"
SOIL_TOP, SOIL_BOT = "#A9764A", "#5A3820"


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


def bg_pastel(cc, c1="#EBDFFF", c2="#FFE1F0"):
    lin(cc, 0, 0, 0, H, [(0, c1), (1, c2)]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(3)
    for i in range(18):
        ell(cc, r.random() * W, r.random() * H, 6 + r.random() * 12, 6 + r.random() * 12, "#FFFFFF", 0.35)


def vis(t, t0, t1=None, d=0.4):
    k = pop(t, t0, d)
    if t1 is not None and t > t1:
        k *= max(0.0, 1 - (t - t1) / 0.3)
    return k


def ttl(c, s, x, y, size, color, k, bg="#FFFFFF"):
    """ekran koordinatinda baslik levhasi (kamera/donusumden bagimsiz)"""
    c.save(); c.identity_matrix(); plate_text(c, s, x, y, size, color, k, bg); c.restore()


# ------------------------------------------------------------------ gokyuzu / zemin
def sky_state(ph):
    """ph: gun fazi (0=gun dogumu, .25 ogle, .5 aksam, .75 gece yarisi). (gece_k, gunes_xy|None, ay_xy|None)"""
    ph = ph % 1.0
    sh = math.sin(2 * math.pi * ph)
    night = clamp(0.5 - sh * 1.8, 0.0, 1.0)
    def arc(u): return (130 + 1020 * u, 300 - 215 * math.sin(math.pi * u))
    return night, (arc(ph / 0.5) if ph < 0.5 else None), (arc((ph - 0.5) / 0.5) if ph >= 0.5 else None)


def _hills(cc):
    sinema._hill(cc, GY - 74, 40, 0.0062, 0.7, "#BFE9B3", "#A5DC9E")
    sinema._hill(cc, GY - 30, 24, 0.0050, 2.9, "#9EE07B", "#7BD06A")


def sky(c, ph=0.3, t=0.0, clouds=True):
    night, sun_xy, moon_xy = sky_state(ph)
    top = mixc("#63B8FF", "#1B1F55", night); bot = mixc("#DFF4FF", "#4A4C92", night)
    dusk = clamp(1 - abs(night - 0.5) * 3.2, 0, 1)
    bot = mixc(bot, "#FFB07A", dusk * 0.6)
    lin(c, 0, 0, 0, GY + 20, [(0, top), (1, bot)]); c.rectangle(0, 0, W, GY + 40); c.fill()
    if night > 0.3:
        r = random.Random(11)
        for i in range(28):
            sx, sy = r.random() * W, r.random() * (GY - 90)
            a = clamp((night - 0.3) * 1.6) * (0.45 + 0.55 * math.sin(t * 3 + i))
            ell(c, sx, sy, 2.6, 2.6, "#FFFFFF", max(0.0, a))
    if sun_xy:
        sx, sy = sun_xy
        g = cairo.RadialGradient(sx, sy, 20, sx, sy, 150)
        g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.6); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
        c.set_source(g); c.new_path(); c.arc(sx, sy, 150, 0, 6.29); c.fill()
        for i in range(12):
            c.save(); c.translate(sx, sy); c.rotate(t * 0.25 + i * math.pi / 6)
            rrect(c, 52, -5, 26 + 6 * math.sin(t * 3 + i), 10, 5, "#FFE27A"); c.restore()
        ball(c, sx, sy, 46, 46, "#FFD43B", "#FFF7B8", "#FFB224")
        for ex in (-14, 14):
            curve(c, [(sx + ex - 6, sy - 6), (sx + ex - 3, sy - 13), (sx + ex + 3, sy - 13), (sx + ex + 6, sy - 6)], "#B96A10", 3.4)
        curve(c, [(sx - 14, sy + 11), (sx - 6, sy + 22), (sx + 6, sy + 22), (sx + 14, sy + 11)], "#B96A10", 3.4)
    if moon_xy:
        mx, my = moon_xy
        ell(c, mx, my, 74, 74, "#FFF3B0", 0.14)
        ball(c, mx, my, 40, 40, "#FFF6C9", "#FFFFFF", "#F0DE96")
        ell(c, mx + 17, my - 9, 34, 34, mixc(top, bot, clamp(my / GY)), 1)
    if clouds:
        for i, (cy, s, v) in enumerate(((100, 1.0, 11), (190, 0.62, 7), (60, 0.7, 9))):
            xx = (i * 430 + 90 + t * v) % (W + 340) - 170
            kit.cloud(c, xx, cy, s, 0.92 - 0.55 * night)
    layer(c, "tohum_hills", _hills)
    if night > 0.02:
        col(c, "#101850", 0.5 * night); c.rectangle(0, 0, W, GY + 40); c.fill()


def _ground(cc):
    lin(cc, 0, GY, 0, H, [(0, SOIL_TOP), (0.5, "#7C5232"), (1, SOIL_BOT)])
    cc.new_path(); cc.move_to(-5, GY + 4)
    for xx in range(-5, W + 20, 16):
        cc.line_to(xx, GY + 3 + 3 * math.sin(xx * 0.05))
    cc.line_to(W + 5, H + 5); cc.line_to(-5, H + 5); cc.close_path(); cc.fill()
    r = random.Random(5)
    for i in range(150):
        px_, py_ = r.random() * W, GY + 26 + r.random() * (H - GY - 30)
        rr = 2 + r.random() * 6; dark = r.random() < 0.5
        ell(cc, px_, py_, rr * 1.3, rr, "#4A2C18" if dark else "#D3A675", 0.28 if dark else 0.36)
    for i in range(16):
        px_, py_ = r.random() * W, GY + 50 + r.random() * (H - GY - 70)
        rr = 9 + r.random() * 12
        ball(cc, px_, py_, rr * 1.2, rr, "#B8A58F", "#DCCBB6", "#8C7A66")
    # toprak katmani cizgileri
    for k_, yy in enumerate((GY + 120, GY + 250)):
        cc.new_path(); cc.move_to(0, yy)
        for xx in range(0, W + 30, 20):
            cc.line_to(xx, yy + 8 * math.sin(xx * 0.01 + k_ * 2))
        col(cc, "#3E2412", 0.16); cc.set_line_width(5); cc.stroke()
    # cim seridi
    cc.new_path(); cc.move_to(-5, GY - 6)
    for xx in range(-5, W + 20, 14):
        cc.line_to(xx, GY - 8 + 4 * math.sin(xx * 0.07))
    cc.line_to(W + 5, GY + 16); cc.line_to(-5, GY + 16); cc.close_path()
    lin(cc, 0, GY - 8, 0, GY + 16, [(0, "#7BE05A"), (1, "#3FA443")]); cc.fill()
    sinema._tufts(cc, 7, GY - 4, GY + 4, 90, "#2F8F3A")


def ground(c):
    layer(c, "tohum_ground", _ground)


def grass_front(c, x, t, n=9):
    """govde dibinin onune kucuk cim demetleri"""
    for i in range(n):
        dx = (i - (n - 1) / 2) * 11 + (5 if i % 2 else -3)
        h = 20 + 10 * ((i * 7) % 3); sw = 3 * math.sin(t * 1.8 + i)
        curve(c, [(x + dx, GY + 12), (x + dx * 1.1, GY - h * 0.4), (x + dx * 1.2 + sw, GY - h * 0.8), (x + dx * 1.5 + sw * 1.4, GY - h)],
              GREEN_D if i % 2 else "#4FC25A", 4.2)


def world(c, t=0.0, ph=0.3, clouds=True):
    sky(c, ph, t, clouds); ground(c)


# ------------------------------------------------------------------ tohum
def tohum(c, x, y, s=1.0, t=0.0, rot=0.0, mood="happy", crack=0.0, glow=0.0, k=1.0, col1="#F59A3E", stripe="#FFE9B8"):
    """sevimli cizgili tohum. mood: happy|sleep|wow. crack 0..1: catlak"""
    if s * k < 0.02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    if glow > 0.02:
        ell(c, 0, 0, 96, 104, "#FFF3A0", 0.30 * glow); ell(c, 0, 0, 74, 82, "#FFFFFF", 0.22 * glow)
    def egg():
        c.new_path(); c.move_to(0, -58); c.curve_to(10, -50, 38, -14, 36, 16); c.curve_to(34, 44, 14, 56, 0, 56)
        c.curve_to(-14, 56, -34, 44, -36, 16); c.curve_to(-38, -14, -10, -50, 0, -58); c.close_path()
    egg()
    g = cairo.RadialGradient(-12, -16, 4, -4, 0, 70)
    g.add_color_stop_rgb(0, *rgb(mixc(col1, "#FFFFFF", 0.45))); g.add_color_stop_rgb(0.55, *rgb(col1)); g.add_color_stop_rgb(1, *rgb(mixc(col1, "#6A2A0A", 0.45)))
    c.set_source(g); c.fill_preserve(); col(c, mixc(col1, "#4A1A00", 0.55)); c.set_line_width(4); c.stroke()
    c.save(); egg(); c.clip()
    for dx in (-24, 0, 24):
        c.new_path(); c.move_to(dx * 0.35, -58); c.curve_to(dx * 1.3, -26, dx * 1.5, 22, dx * 0.5, 58)
        col(c, stripe, 0.55); c.set_line_width(7); c.stroke()
    c.restore()
    ell(c, -15, -26, 6, 14, "#FFFFFF", 0.55)
    ey = 8
    for sx in (-1, 1):
        ex = sx * 13
        if mood == "sleep":
            curve(c, [(ex - 7, ey), (ex - 3, ey + 6), (ex + 3, ey + 6), (ex + 7, ey)], "#5A2A10", 3)
        else:
            rr = 10 if mood == "wow" else 8
            ell(c, ex, ey, rr, rr + 2, "#FFFFFF"); ell(c, ex + 1, ey + 1, rr * 0.62, rr * 0.75, "#3A2410"); ell(c, ex + 3, ey - 2, 2.4, 2.6, "#FFFFFF")
        ell(c, sx * 24, ey + 13, 7, 4.5, "#FF8FA8", 0.7)
    if mood == "wow":
        ell(c, 0, ey + 22, 5.5, 7.5, "#7A2A30")
    elif mood == "sleep":
        curve(c, [(-5, ey + 19), (-2, ey + 22), (2, ey + 22), (5, ey + 19)], "#5A2A10", 2.6)
    else:
        curve(c, [(-8, ey + 17), (-4, ey + 24), (4, ey + 24), (8, ey + 17)], "#5A2A10", 3)
    if crack > 0.02:
        pts = [(0, -58), (-7, -42), (6, -28), (-8, -12), (5, 2), (-6, 16), (4, 30), (-3, 44), (0, 56)]
        n = max(2, int(len(pts) * clamp(crack)) + 1)
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:n]: c.line_to(*p)
        col(c, "#3A1A06", 0.9); c.set_line_width(3.6); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.restore()


def zzz(c, x, y, t, s=1.0, color="#FFFFFF"):
    for i in range(3):
        u = (t * 0.55 + i / 3) % 1
        text(c, "z", x + 14 * i * s + 8 * math.sin(u * 6), y - 54 * u * s - 8 * i, (20 + 10 * i) * s * (0.6 + 0.4 * math.sin(u * math.pi)), color, "#5B3FA8", 2.5, a=math.sin(u * math.pi))


# ------------------------------------------------------------------ kok
def _tube(c, pts, w0, w1, color, line=None, ow=3):
    n = len(pts) - 1
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if line:
        for i in range(n):
            w = lerp(w0, w1, i / max(1, n - 1)); col(c, line); c.set_line_width(w + ow * 2)
            c.new_path(); c.move_to(*pts[i]); c.line_to(*pts[i + 1]); c.stroke()
    for i in range(n):
        w = lerp(w0, w1, i / max(1, n - 1)); col(c, color); c.set_line_width(w)
        c.new_path(); c.move_to(*pts[i]); c.line_to(*pts[i + 1]); c.stroke()


_LAT = [(0.22, -1, 100, 0.9), (0.34, 1, 112, 0.8), (0.50, -1, 88, 0.7), (0.62, 1, 96, 0.75), (0.78, -1, 64, 0.6), (0.88, 1, 60, 0.6)]


def _rootx(L, depth_frac=0.0):
    return 8 * math.sin(depth_frac * 3.1)


def kok_pts(x, k, y0=SEEDY + 22, depth=170):
    kk = clamp(k); L = depth * ease_out(kk); n = 14
    return [(x + _rootx(L, i / n), y0 + L * i / n) for i in range(n + 1)], L


def kok(c, x, k, t=0.0, y0=SEEDY + 22, depth=170):
    """k 0..1: ana kok asagi, yan kokler sonra"""
    if k <= 0.02: return
    pts, L = kok_pts(x, k, y0, depth)
    _tube(c, pts, 11, 4, ROOT, ROOT_D)
    for j, (fr, side, ln, bend) in enumerate(_LAT):
        lk = clamp((k - 0.28 - 0.09 * j) / 0.45)
        if lk <= 0.02: continue
        ay = y0 + L * fr; ax = x + _rootx(L, fr)
        m = 9; lp = []
        for i in range(m + 1):
            u = i / m * lk
            lp.append((ax + side * ln * u * 0.9, ay + ln * u * 0.5 + bend * 26 * math.sin(u * 2.4)))
        _tube(c, lp, 7, 2.5, ROOT, ROOT_D, 2.5)
        if lk > 0.6:
            for (px_, py_) in lp[-4:-1]:
                for a in (-1, 1):
                    col(c, ROOT_D, 0.85); c.set_line_width(2)
                    c.new_path(); c.move_to(px_, py_); c.line_to(px_ + a * 7, py_ + 9); c.stroke()


# ------------------------------------------------------------------ govde / yaprak / cicek
def stem_x(h, t, x=PX):
    return x + 6 * math.sin(h * 0.017) + 5 * clamp((h - 150) / 250) * math.sin(t * 1.6 + h * 0.006)


def stem_pts(L, t, x=PX):
    n = max(2, int(L / 12)); pts = []
    for i in range(n + 1):
        h = L * i / n
        pts.append((stem_x(h, t, x), SEEDY - h))
    return pts


LEAFLEN = 104
LEAF_Y = [GY - 56 - 54 * i for i in range(6)]


def leaf_ang(i):
    return -0.55 if i % 2 == 0 else math.pi + 0.55


def leaf2(c, x, y, ang, ln, k, color=GREEN, t=0.0, ph=0.0):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.rotate(ang + 0.05 * math.sin(t * 1.8 + ph)); sc = ln * k / 100.0; c.scale(sc, sc)
    c.new_path(); c.move_to(0, 0); c.curve_to(25, -36, 70, -40, 100, 0); c.curve_to(70, 36, 25, 32, 0, 0); c.close_path()
    lin(c, 0, -34, 0, 34, [(0, mixc(color, "#FFFFFF", 0.35)), (0.5, color), (1, mixc(color, "#0A3A18", 0.28))])
    c.fill_preserve(); col(c, GREEN_D); c.set_line_width(3.4); c.stroke()
    col(c, mixc(color, "#FFFFFF", 0.5), 0.9); c.set_line_width(2.6); c.new_path(); c.move_to(6, 0); c.line_to(90, 0); c.stroke()
    c.restore()


def leaf_tip(L, t, i, ln=104, x=PX):
    h = SEEDY - LEAF_Y[i]; ax, ay = stem_x(h, t, x), LEAF_Y[i]; a = leaf_ang(i)
    return ax + ln * math.cos(a), ay + ln * math.sin(a)


def cot(c, x, y, k, t=0.0):
    """filiz ucundaki iki yuvarlak yaprak"""
    if k <= 0.03: return
    for s_ in (-1, 1):
        c.save(); c.translate(x, y); c.rotate(s_ * (0.7 + 0.06 * math.sin(t * 2 + s_)))
        ball(c, s_ * 0 + 0, -18 * k, 13 * k, 24 * k, "#7BD36C", "#C6F5B0", "#3FA24A", GREEN_D, 2.5)
        c.restore()


def bitki(c, x, t, L, nleaf=0.0, cotk=0.0, tip=True):
    """govde (toprak altinda soluk, ustunde yesil) + yapraklar. L: tohumdan uzunluk. Cicek baslari ayri."""
    if L < 3: return None
    pts = stem_pts(L, t, x)
    wd = 8 + 5 * clamp(L / LFULL)
    # alt (solgun) ve ust (yesil) parcalar
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for outline in (True, False):
        for i in range(len(pts) - 1):
            ym = (pts[i][1] + pts[i + 1][1]) / 2; under = ym > GY + 2
            if outline:
                col(c, "#C9B56A" if under else GREEN_D); c.set_line_width(wd + 5)
            else:
                col(c, "#F6EDB8" if under else GREEN); c.set_line_width(wd)
            c.new_path(); c.move_to(*pts[i]); c.line_to(*pts[i + 1]); c.stroke()
    col(c, GREEN_L, 0.7); c.set_line_width(2.4)
    for i in range(len(pts) - 1):
        if (pts[i][1] + pts[i + 1][1]) / 2 < GY - 4:
            c.new_path(); c.move_to(pts[i][0] - wd * 0.2, pts[i][1]); c.line_to(pts[i + 1][0] - wd * 0.2, pts[i + 1][1]); c.stroke()
    for i in range(6):
        h = SEEDY - LEAF_Y[i]
        reach = clamp((L - h) / 40)
        lk = ease_out(clamp(nleaf - i)) * reach
        if lk > 0.03:
            leaf2(c, stem_x(h, t, x), LEAF_Y[i], leaf_ang(i), LEAFLEN, lk, GREEN, t, i)
    top = pts[-1]
    if cotk > 0.03 and top[1] < GY - 10:
        cot(c, top[0], top[1], cotk, t)
    return top


def tomurcuk(c, x, y, k, t=0.0, petcol="#FF6BA8"):
    if k <= 0.03: return
    ball(c, x, y - 8 * k, 20 * k, 30 * k, "#58C451", "#B8F09A", "#2E8F3A", GREEN_D, 2.5)
    ball(c, x, y - 26 * k, 12 * k, 17 * k, petcol, mixc(petcol, "#FFFFFF", 0.5), mixc(petcol, "#7A1A4A", 0.2))


def petal_xy(x, y, r, i, n, rot=0.0, f=1.22):
    a = rot + i * 2 * math.pi / n - math.pi / 2
    return x + math.cos(a) * r * f, y + math.sin(a) * r * f


def cicek(c, x, y, r, pk, petcol="#FF6BA8", t=0.0, face=0.0, rot=0.0):
    """pk: tac yapragi buyume listesi (her biri 0..1); r: toplam yaricap; face 0..1: yuz"""
    n = len(pk)
    for i, k in enumerate(pk):
        if k <= 0.03: continue
        a = rot + i * 2 * math.pi / n - math.pi / 2; kk = back(clamp(k))
        c.save(); c.translate(x, y); c.rotate(a); c.translate(r * 0.62 * kk, 0)
        ball(c, 0, 0, r * 0.5 * kk, r * 0.34 * kk, petcol, mixc(petcol, "#FFFFFF", 0.5), mixc(petcol, "#7A1A4A", 0.22), mixc(petcol, "#8A2A5A", 0.5), 3)
        c.restore()
    m = max(pk) if pk else 0
    cr = r * 0.4 * ease_out(clamp(m * 2.5))
    if cr > 1:
        ball(c, x, y, cr, cr, "#FFC928", "#FFF0A0", "#E09A10", "#B8780A", 3)
        if face > 0.05:
            for sx in (-1, 1):
                ell(c, x + sx * cr * 0.36, y - cr * 0.12, cr * 0.13 * face, cr * 0.16 * face, "#3A2410")
            curve(c, [(x - cr * 0.34, y + cr * 0.18), (x - cr * 0.18, y + cr * 0.46), (x + cr * 0.18, y + cr * 0.46), (x + cr * 0.34, y + cr * 0.18)], "#8A3F12", 3 * face)
            for sx in (-1, 1):
                ell(c, x + sx * cr * 0.62, y + cr * 0.22, cr * 0.15, cr * 0.1, "#FF8FA8", 0.7 * face)


def kel(c, x, y, s, t, color="#FF8FC0", still=0.0, ph=0.0):
    """kelebek (yerde kanat yavas)"""
    fl = 0.35 + 0.65 * abs(math.sin(t * (11 - 8.5 * still) + ph))
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 0.9 + ph) * 0.3 * (1 - still)); c.scale(s, s)
    for sx in (-1, 1):
        ball(c, sx * 17 * fl, -8, 18 * fl, 15, color)
        ball(c, sx * 12 * fl, 10, 12 * fl, 10, mixc(color, "#FFFFFF", 0.35))
        ell(c, sx * 17 * fl, -8, 5 * fl, 4, "#FFFFFF", 0.7)
    ell(c, 0, 0, 4, 17, INK)
    curve(c, [(0, -14), (-2, -24), (-7, -28), (-10, -28)], INK, 2)
    curve(c, [(0, -14), (2, -24), (7, -28), (10, -28)], INK, 2)
    c.restore()


# ------------------------------------------------------------------ solucan / karinca / sulama kabi
def solucan(c, x, y, s=1.0, t=0.0, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    n = 8; segs = []
    for i in range(n):
        segs.append((-i * 19.0, 7 * math.sin(t * 3.2 - i * 0.9), 15 - i * 0.6))
    for i in reversed(range(n)):
        px_, py_, r = segs[i]
        ball(c, px_, py_, r, r * 0.94, "#FFB3C6" if i % 2 else "#FF9DB5", "#FFE0E8", "#E07A98", "#C9587A", 2)
    px_, py_, r = segs[0]
    for ex in (-1, 7):
        ell(c, px_ + ex + 6, py_ - 5, 5.2, 6.2, "#FFFFFF"); ell(c, px_ + ex + 7.4, py_ - 4.5, 2.8, 3.4, "#3A2410")
    curve(c, [(px_ + 1, py_ + 5), (px_ + 5, py_ + 10), (px_ + 11, py_ + 10), (px_ + 14, py_ + 5)], "#8E2F52", 2.4)
    ell(c, px_ + 14, py_ + 3, 4, 2.6, "#FF7C9E", 0.7)
    c.restore()


def karinca(c, x, y, s=1.0, t=0.0, flip=False, carry=True):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    ink = "#4A2A22"
    for i, lx in enumerate((-6, 4, 14)):
        for sd in (-1, 1):
            ph = t * 9 + i * 2.1 + (0 if sd < 0 else math.pi)
            fx = lx + 10 * math.sin(ph); fy = 12 + 3 * max(0, math.cos(ph))
            col(c, ink); c.set_line_width(3); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.move_to(lx, 4); c.line_to(lx + sd * 4 + (fx - lx) * 0.5, 8 + 2 * i); c.line_to(fx, fy); c.stroke()
    ball(c, -26, 2, 19, 15, "#7A4A3A", "#B07A62", "#4A2A22", ink, 2.5)
    ball(c, 0, 0, 12, 11, "#8A5444", "#C08A72", "#4A2A22", ink, 2.5)
    ball(c, 24, -3, 14, 13, "#8A5444", "#C08A72", "#4A2A22", ink, 2.5)
    curve(c, [(30, -13), (34, -26), (42, -30), (46, -30)], ink, 2.4); curve(c, [(24, -14), (24, -28), (28, -34), (32, -36)], ink, 2.4)
    ell(c, 29, -5, 5, 5.8, "#FFFFFF"); ell(c, 30.4, -4.6, 2.8, 3.2, "#3A2410")
    curve(c, [(26, 3), (30, 7), (35, 7), (38, 3)], "#2A1410", 2)
    if carry:
        ell(c, 8, -26, 12, 8, "#FFF6E0", 1, "#D6C29A", 2)
    c.restore()


def sulama(c, x, y, s=1.0, tilt=0.0, t=0.0):
    """sulama kabi; (x,y)=govde merkezi, tilt>0: sag tarafa egilir. Musluk ucunun dunya konumunu dondurur"""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    col(c, "#1E73C0"); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.arc(-46, -2, 34, math.pi * 0.5, math.pi * 1.5); c.stroke()
    c.new_path(); c.move_to(-34, -38); c.curve_to(-20, -78, 20, -78, 34, -38); c.stroke()
    poly(c, [(40, 14), (50, 30), (122, -30), (110, -46)], "#2E8FE0", 1, "#1E73C0", 4)
    c.save(); c.translate(118, -40); c.rotate(-0.85)
    ball(c, 0, 0, 12, 22, "#2E8FE0", "#8FD0FF", "#1E73C0", "#1E73C0", 3)
    for dy in (-12, -4, 4, 12):
        ell(c, 8, dy, 2.2, 2.2, "#0E4A8A")
    c.restore()
    rrect(c, -52, -40, 104, 82, 20, "#3DA5F5", 1, "#1E73C0", 4)
    rrect(c, -40, -30, 26, 62, 10, "#9ADBFF", 0.55)
    ell(c, 6, 2, 17, 17, "#FFFFFF", 0.85); kit.raindrop(c, 6, 8, 0.5, "#3DA5F5")
    c.restore()
    return x + s * (math.cos(tilt) * 126 + math.sin(tilt) * 46), y + s * (math.sin(tilt) * 126 - math.cos(tilt) * 46)


# ------------------------------------------------------------------ ikonlar (kartlar icin; (0,0) merkez, r kart yaricapi)
def ic_su(c, x, y, r):
    kit.raindrop(c, x, y + r * 0.1, r / 26.0 * 0.85, "#3DA5F5")
    kit.raindrop(c, x - r * 0.46, y + r * 0.28, r / 26.0 * 0.38, "#7CC4FF"); kit.raindrop(c, x + r * 0.46, y + r * 0.3, r / 26.0 * 0.38, "#7CC4FF")


def ic_gunes(c, x, y, r):
    for i in range(10):
        c.save(); c.translate(x, y); c.rotate(i * math.pi / 5)
        rrect(c, r * 0.5, -r * 0.045, r * 0.28, r * 0.09, r * 0.045, "#FFB224"); c.restore()
    ball(c, x, y, r * 0.42, r * 0.42, "#FFD43B", "#FFF7B8", "#FFB224")
    for ex in (-1, 1):
        ell(c, x + ex * r * 0.15, y - r * 0.05, r * 0.045, r * 0.06, "#7A4A10")
    curve(c, [(x - r * 0.16, y + r * 0.1), (x - r * 0.06, y + r * 0.2), (x + r * 0.06, y + r * 0.2), (x + r * 0.16, y + r * 0.1)], "#B96A10", 3)


def ic_sapka(c, x, y, r):
    ball(c, x, y + r * 0.18, r * 0.74, r * 0.2, "#F4D58D", "#FFF0C0", "#D9AE5A", "#B98A3A", 3)
    ball(c, x, y - r * 0.08, r * 0.38, r * 0.34, "#F4D58D", "#FFF0C0", "#D9AE5A", "#B98A3A", 3)
    rrect(c, x - r * 0.37, y + r * 0.02, r * 0.74, r * 0.11, r * 0.05, "#E8283C")
    ball(c, x + r * 0.26, y + r * 0.08, r * 0.1, r * 0.1, "#FF8FB1")


def ic_kok(c, x, y, r):
    ell(c, x, y + r * 0.55, r * 0.78, r * 0.2, "#7C5232", 1)
    pts = [(x + 4 * math.sin(i), y - r * 0.5 + i * r * 0.115) for i in range(9)]
    _tube(c, pts, 12, 5, ROOT, ROOT_D)
    for sd, ln in ((-1, 0.55), (1, 0.5), (-1, 0.34), (1, 0.32)):
        j = 3 if ln > 0.4 else 5
        lp = [(pts[j][0] + sd * ln * r * u, pts[j][1] + ln * r * u * 0.55) for u in (0, 0.3, 0.6, 1.0)]
        _tube(c, lp, 7, 3, ROOT, ROOT_D, 2.5)


def ic_yaprak(c, x, y, r):
    leaf2(c, x - r * 0.52, y + r * 0.2, -0.5, r * 1.15, 1.0)


def ic_tac(c, x, y, r):
    c.save(); c.translate(x, y); c.rotate(-0.4)
    ball(c, 0, 0, r * 0.38, r * 0.62, "#FF6BA8", "#FFC2DC", "#D94A86", "#B03A6A", 3); c.restore()


def ic_stage(c, i, x, y, r):
    """sira kartlari: 0 tohum, 1 filiz, 2 fidan, 3 cicek"""
    ell(c, x, y + r * 0.5, r * 0.8, r * 0.2, "#8A5A34")
    ell(c, x, y + r * 0.46, r * 0.62, r * 0.14, "#6B4424", 0.9)
    gy = y + r * 0.45
    if i == 0:
        tohum(c, x, y + r * 0.1, r / 125.0, 0, mood="happy")
    else:
        hh = (0.35, 0.78, 0.95)[i - 1] * r
        pts = [(x + 2 * math.sin(k * 0.8), gy - hh * k / 8) for k in range(9)]
        _tube(c, pts, 7, 6, GREEN, GREEN_D)
        if i == 1:
            for sd in (-1, 1): leaf2(c, x, gy - hh, -0.5 if sd > 0 else math.pi + 0.5, r * 0.42, 1.0, "#7BD36C")
        if i >= 2:
            for j in range(2):
                for sd in (-1, 1):
                    leaf2(c, x, gy - hh * (0.35 + 0.28 * j), -0.5 if sd > 0 else math.pi + 0.5, r * 0.5, 1.0)
        if i == 3:
            cicek(c, x, gy - hh - r * 0.05, r * 0.42, [1.0] * 5, "#FF6BA8", 0, 1.0)


def etiket(c, s, x, y, tx, ty, k, color="#5B3FA8", size=38):
    """parca etiketi: levha (x,y) + (tx,ty) noktasina cizgi"""
    if k <= 0.03: return
    col(c, color, k); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(x, y); c.line_to(tx, ty); c.stroke()
    ell(c, tx, ty, 9 * k, 9 * k, "#FFFFFF", 1, color, 4)
    plate_text(c, s, x, y, size, color, k)


def quiz2(x, qi, ai, n, cxs, cy, r, draw_fn, goods, title, tcolor):
    """n kartli soru, birden cok dogru cevap olabilir"""
    c, t = x.c, x.t
    ans = t > x.at(ai)
    for i in range(n):
        k = pop(t, x.at(qi) - 0.2 + i * 0.14)
        hl = ans and i in goods
        cx = cxs[i]; yy = cy - (18 * abs(math.sin(t * 6 + i)) if hl else 0)
        rr = r * (1.1 if hl else 1.0)
        if card(c, cx, yy, rr, k, "#E7E4EF" if ans and not hl else "#FFF7E8", "#2EC27E" if hl else "#FFB800"):
            c.save(); c.translate(cx, yy); c.scale(k, k)
            draw_fn(i, 0, 0, rr, hl)
            c.restore()
        if hl:
            for j in range(5):
                a = t * 1.5 + j * 1.256 + i
                twinkle(c, t, cx + math.cos(a) * (rr + 40), yy + math.sin(a) * (rr + 36), 20, ph=j)
    ttxt = title[1] if (isinstance(title, tuple) and ans) else (title[0] if isinstance(title, tuple) else title)
    plate_text(c, ttxt, W / 2, 118, 62, tcolor, pop(t, x.at(qi) - 0.2))
    if ans:
        for g in goods: confetti(c, t - x.at(ai), cxs[g], cy - 60, 40, seed=50 + qi + g)
    if not ans and t > x.end(qi): dots(c, t, x.end(qi), W / 2, 640, tcolor)


def _rr(c, x0, y0, w, h, r=22):
    c.new_path()
    c.arc(x0 + w - r, y0 + r, r, -math.pi / 2, 0); c.arc(x0 + w - r, y0 + h - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y0 + h - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()


def mini(c, x0, y0, w, stage, t, glow=0.0):
    """kesit penceresi (sol-ust x0,y0; genislik w; yukseklik doner). stage 0 tohum uyuyor, 1 yagmur+kok, 2 fidan, 3 cicek"""
    sc = w / 340.0; h = 532 * sc
    c.save(); _rr(c, x0, y0, w, h); c.clip()
    c.translate(x0, y0); c.scale(sc, sc); c.translate(-(PX - 170), -(GY - 312))
    ph = {0: 0.88, 1: 0.30, 2: 0.36, 3: 0.37}[stage]
    world(c, t, ph, clouds=(stage != 0))
    if stage == 0:
        tohum(c, PX, SEEDY, 0.95, t, mood="sleep", glow=0.0)
        zzz(c, PX + 36, SEEDY - 40, t, 1.4)
    elif stage == 1:
        kit.cloud(c, PX - 20, GY - 150, 1.5, 0.97)
        for j in range(9):
            u = (t * 0.9 + j / 9) % 1
            kit.raindrop(c, PX - 100 + 26 * j, GY - 110 + u * 400, 0.62, "#3DA5F5", 1 - 0.7 * u)
        tohum(c, PX, SEEDY, 0.95, t, mood="wow", crack=1.0, glow=0.4 + 0.3 * math.sin(t * 4))
        kok(c, PX, 0.45, t)
    elif stage == 2:
        bitki(c, PX, t, 300, 3.0, 1.0)
        kok(c, PX, 0.85, t); grass_front(c, PX, t)
    else:
        top = bitki(c, PX, t, 380, 4.0, 0.0)
        kok(c, PX, 1.0, t)
        cicek(c, top[0], top[1], 56, [1.0] * 5, "#FF6BA8", t, 1.0)
        grass_front(c, PX, t)
    c.restore()
    c.save(); _rr(c, x0, y0, w, h)
    col(c, "#FFC928" if glow > 0.05 else "#FFFFFF"); c.set_line_width(8 + 4 * glow); c.stroke(); c.restore()
    return h
