"""Sihirli Kelimeler (nezaket) icin ic mekan arka planlari ve nesneler (27 Aralik, A2). Ozgun, yumusak cizimler."""
import math, random
from sinema import *
import kit

# ------------------------------------------------------------------ odalar
def _checker(cc, y0, c1, c2, tw=110, th=36):
    lin(cc, 0, y0, 0, H, [(0, c1), (1, mixc(c1, "#000000", .08))]); cc.rectangle(0, y0, W, H - y0); cc.fill()
    r_ = 0; yy = y0
    while yy < H:
        for k in range(-1, int(W / tw) + 2):
            if (k + r_) % 2 == 0:
                rrect(cc, k * tw + (tw / 2 if r_ % 2 else 0) * 0, yy, tw, th, 0, c2, .55)
        yy += th; r_ += 1

def oda(c, kind, t=0.0, sun_k=None):
    """kind: mutfak | oyun | salon. sun_k (0..1): mutfak penceresinde dogan gunes"""
    if kind == "mutfak":
        def b(cc):
            lin(cc, 0, 0, 0, 560, [(0, "#FFF1D6"), (1, "#FFDFA6")]); cc.rectangle(0, 0, W, 560); cc.fill()
            for r_ in range(3):
                for k in range(0, 22):
                    tx = k * 64 - (32 if r_ % 2 else 0)
                    rrect(cc, tx + 2, 330 + r_ * 38, 60, 34, 6, "#FFFFFF", .85, "#D9E7F2", 2)
            for cx_ in (30, 950):
                rrect(cc, cx_, 26, 300, 230, 18, "#F7C98B", 1, "#D9A15B", 5)
                col(cc, "#D9A15B"); cc.set_line_width(4); cc.new_path(); cc.move_to(cx_ + 150, 32); cc.line_to(cx_ + 150, 250); cc.stroke()
                ell(cc, cx_ + 130, 150, 9, 9, "#B87C3C"); ell(cc, cx_ + 170, 150, 9, 9, "#B87C3C")
            rrect(cc, 392, 52, 496, 260, 20, "#FFFFFF", 1, "#E8D2B0", 6)
            lin(cc, 0, 72, 0, 292, [(0, "#8FD3FF"), (1, "#E6F7FF")]); cc.rectangle(412, 72, 456, 220); cc.fill()
            cc.save(); cc.rectangle(412, 72, 456, 220); cc.clip()
            ell(cc, 540, 330, 330, 90, "#9BE475"); ell(cc, 800, 340, 300, 100, "#7AD56B"); cc.restore()
            for sx in (-1, 1):
                cx_ = 640 + sx * 262
                cc.new_path(); cc.move_to(cx_ - 34, 46); cc.curve_to(cx_ - 40, 140, cx_ - 20, 230, cx_ - 40 * sx, 330)
                cc.line_to(cx_ + 34, 330); cc.curve_to(cx_ + 24, 230, cx_ + 40, 140, cx_ + 34, 46); cc.close_path()
                col(cc, "#FF9FBF"); cc.fill_preserve(); col(cc, "#E0709A"); cc.set_line_width(3); cc.stroke()
            rrect(cc, -10, 436, W + 20, 26, 8, "#C98B4E", 1, "#A66A32", 3)
            lin(cc, 0, 462, 0, 560, [(0, "#F7B877"), (1, "#E89E5A")]); cc.rectangle(0, 462, W, 98); cc.fill()
            for k in range(0, 8):
                bx = 20 + k * 160
                rrect(cc, bx, 474, 148, 78, 12, "#F9C48E", 1, "#D58A48", 3); ell(cc, bx + 74, 500, 8, 8, "#B87C3C")
            _checker(cc, 560, "#FFFFFF", "#FFC9DD")
        layer(c, "n27_mutfak", b)
        if sun_k is not None:
            c.save(); c.rectangle(412, 72, 456, 220); c.clip()
            sy = lerp(300, 150, ease_out(sun_k))
            g = cairo.RadialGradient(640, sy, 20, 640, sy, 160); g.add_color_stop_rgba(0, 1, .95, .6, .8); g.add_color_stop_rgba(1, 1, .95, .6, 0)
            c.set_source(g); c.arc(640, sy, 160, 0, 6.29); c.fill()
            kit.sun(c, 640, sy, 44, t)
            ell(c, 626, sy - 6, 4, 5, "#B96A10"); ell(c, 654, sy - 6, 4, 5, "#B96A10")
            curve(c, [(626, sy + 10), (634, sy + 20), (646, sy + 20), (654, sy + 10)], "#B96A10", 3.5)
            c.restore()
        rrect(c, 636, 72, 8, 220, 0, "#FFFFFF"); rrect(c, 412, 178, 456, 8, 0, "#FFFFFF")
    elif kind == "oyun":
        def b(cc):
            lin(cc, 0, 0, 0, 560, [(0, "#BFE0FF"), (1, "#E6F3FF")]); cc.rectangle(0, 0, W, 560); cc.fill()
            rng = random.Random(2)
            for i in range(36):
                poly(cc, kit.star_pts(rng.random() * W, rng.random() * 400, 8 + rng.random() * 10, rng.random() * 3), ("#FFFFFF", "#FFE680", "#FFC2DA")[i % 3], .8)
            rrect(cc, -10, 420, W + 20, 150, 0, "#9CCBF5"); rrect(cc, -10, 410, W + 20, 18, 0, "#FFFFFF")
            for k in range(0, 14):
                rrect(cc, k * 100 + 14, 440, 72, 100, 10, "#B5D8F8", 1, "#8FBDE8", 3)
            # kemer pencere (sag)
            cc.new_path(); cc.move_to(900, 400); cc.line_to(900, 150); cc.arc(1030, 150, 130, math.pi, 2 * math.pi); cc.line_to(1160, 400); cc.close_path()
            col(cc, "#FFFFFF"); cc.fill_preserve(); col(cc, "#E8D2B0"); cc.set_line_width(7); cc.stroke()
            cc.new_path(); cc.move_to(916, 400); cc.line_to(916, 150); cc.arc(1030, 150, 114, math.pi, 2 * math.pi); cc.line_to(1144, 400); cc.close_path()
            lin(cc, 0, 36, 0, 400, [(0, "#8FD3FF"), (1, "#E6F7FF")]); cc.fill_preserve(); cc.clip()
            ell(cc, 1000, 420, 150, 60, "#9BE475"); ell(cc, 1100, 430, 120, 60, "#7AD56B")
            ell(cc, 1030, 150, 30, 30, "#FFE066"); cc.reset_clip()
            # raf (sol)
            rrect(cc, 40, 230, 300, 300, 14, "#F6D6A8", 1, "#D9A15B", 5)
            rrect(cc, 40, 372, 300, 16, 0, "#D9A15B"); rrect(cc, 40, 516, 300, 14, 0, "#D9A15B")
            for i, (bx, by, w_, h_, cl) in enumerate(((60, 330, 50, 42, "#FF6B8B"), (116, 318, 50, 54, "#2E9BFF"), (172, 336, 50, 36, "#FFD93B"), (230, 322, 50, 50, "#2EC27E"), (60, 472, 58, 44, "#9B5DE5"), (130, 486, 48, 30, "#FF9F1C"))):
                rrect(cc, bx, by, w_, h_, 8, cl, 1, mixc(cl, "#000000", .2), 3)
            ell(cc, 270, 488, 28, 28, "#FF4D6D"); ell(cc, 262, 480, 8, 6, "#FFFFFF", .5)
            # zemin
            lin(cc, 0, 560, 0, H, [(0, "#F2C894"), (1, "#DDA264")]); cc.rectangle(0, 560, W, H - 560); cc.fill()
            for k in range(0, 14):
                col(cc, "#C98B4E", .35); cc.set_line_width(3); cc.new_path(); cc.move_to(k * 100, 560); cc.line_to(k * 100 - 40, H); cc.stroke()
            ell(cc, 640, 664, 500, 78, "#FF9CC0"); ell(cc, 640, 664, 440, 66, "#FFE680"); ell(cc, 640, 664, 380, 54, "#9BE475"); ell(cc, 640, 664, 300, 40, "#8FD0FF")
        layer(c, "n27_oyun", b)
    else:   # salon
        def b(cc):
            lin(cc, 0, 0, 0, 570, [(0, "#EEDFFF"), (1, "#FFEEF8")]); cc.rectangle(0, 0, W, 570); cc.fill()
            for k in range(0, 14):
                rrect(cc, k * 100 + 12, 380, 76, 160, 10, "#E4CFFA", 1, "#CDB0F0", 3)
            rrect(cc, -10, 366, W + 20, 16, 0, "#FFFFFF")
            for (fx, fy, fw, fh, cl) in ((80, 70, 200, 150, "#FFD1E3"), (330, 110, 130, 130, "#C9F0D8"), (560, 60, 210, 130, "#CFE8FF")):
                rrect(cc, fx, fy, fw, fh, 10, "#FFFFFF", 1, "#B98B5A", 8)
                rrect(cc, fx + 14, fy + 14, fw - 28, fh - 28, 6, cl)
                ell(cc, fx + fw * .5, fy + fh * .55, fw * .2, fh * .2, mixc(cl, "#FFFFFF", .5)); ell(cc, fx + fw * .28, fy + fh * .35, fw * .09, fh * .09, "#FFE066")
            # kanepe
            rrect(cc, 800, 250, 440, 190, 50, "#7AD1C0", 1, "#4DAF9E", 4)
            rrect(cc, 780, 380, 480, 120, 34, "#5CBFAE", 1, "#3F9F8E", 4)
            rrect(cc, 760, 340, 60, 190, 28, "#5CBFAE", 1, "#3F9F8E", 4); rrect(cc, 1220, 340, 60, 190, 28, "#5CBFAE", 1, "#3F9F8E", 4)
            ell(cc, 880, 350, 58, 54, "#FFD93B", 1, "#E0B010", 3); ell(cc, 1160, 352, 58, 54, "#FF9CC0", 1, "#E06A9A", 3)
            # lamba ve bitki
            rrect(cc, 706, 220, 10, 300, 4, "#8A5A32"); poly(cc, [(660, 220), (762, 220), (736, 160), (686, 160)], "#FFE9A8", 1, "#E0B85A", 3)
            ell(cc, 711, 530, 40, 10, "#8A5A32")
            rrect(cc, 440, 440, 90, 100, 14, "#E8553D", 1, "#B83A28", 3)
            for ang, ln in ((-.9, 120), (-.4, 150), (.1, 160), (.6, 140), (1.0, 110)):
                c_ = 485; yy = 440
                cc.save(); cc.translate(c_, yy); cc.rotate(ang)
                cc.new_path(); cc.move_to(0, 0); cc.curve_to(-26, -ln * .4, -20, -ln * .8, 0, -ln); cc.curve_to(26, -ln * .8, 30, -ln * .4, 0, 0)
                col(cc, "#4FC15A"); cc.fill(); cc.restore()
            _checker(cc, 570, "#F3D6A6", "#E6B97A", 140, 30)
            ell(cc, 640, 690, 520, 60, "#FFB3CE"); ell(cc, 640, 690, 440, 48, "#FFF2B8")
        layer(c, "n27_salon", b)


def masa(c, ytop=540, cloth="#FFE3EC", stripe="#FFB3CE", th=64):
    """tum genislikte masa: ust yuz (th yuksek bant) + on yuz; karakterlerin alt govdesini ortmek icin sonradan cizilir.
    Esyalar ytop + th/2 civarina konur."""
    rrect(c, -20, ytop, W + 40, th, 22, "#E8B77A", 1, "#B98B5A", 4)
    rrect(c, 0, ytop + 6, W, 10, 5, "#F6D6A8", .8)
    rrect(c, -10, ytop + th - 6, W + 20, H - ytop, 0, cloth)
    for k in range(0, 14):
        rrect(c, k * 100 + 20, ytop + th + 4, 60, H, 0, stripe, .55)
    c.new_path(); c.move_to(-10, ytop + th - 6)
    for k in range(0, 33):
        c.line_to(k * 40 + 20, ytop + th + 14 if k % 2 else ytop + th - 6)
    c.line_to(W + 10, ytop + th - 6); c.close_path(); col(c, mixc(cloth, "#000000", .08)); c.fill()


# ------------------------------------------------------------------ nesneler
def top(c, x, y, r, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    for i, cl in enumerate(["#FF4D6D", "#FFD93B", "#2E9BFF", "#2EC27E", "#FF9F1C", "#9B5DE5"]):
        c.new_path(); c.move_to(0, 0); c.arc(0, 0, r, i * math.pi / 3, (i + 1) * math.pi / 3); c.close_path(); col(c, cl); c.fill()
    ell(c, 0, 0, r * .13, r * .13, "#FFFFFF")
    c.restore()
    g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .05, x, y, r * 1.1)
    g.add_color_stop_rgba(0, 1, 1, 1, .45); g.add_color_stop_rgba(.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, .2, .1, .4, .25)
    c.set_source(g); c.new_sub_path(); c.arc(x, y, r, 0, 6.29); c.fill()


BLK = [("#FF6B8B", 130, 64), ("#2E9BFF", 112, 64), ("#FFD93B", 124, 64), ("#2EC27E", 100, 64), ("#9B5DE5", 84, 64)]
SCAT = [(-250, -20, -.5), (150, -30, .45), (-120, -6, .25), (260, -22, -.35), (30, -14, .9)]

def bloklar(c, x, y, s=1.0, n=5, fall=0.0, t=0.0):
    """(x,y)=kulenin taban ortasi; n blok ustuste; fall 0..1 devrilme"""
    c.save(); c.translate(x, y); c.scale(s, s)
    yy = 0.0
    for i in range(n):
        cl, w_, h_ = BLK[i]
        px, py, rot = 0.0, -yy - h_ / 2, 0.0
        if fall > 0:
            k = ease_out(clamp(fall * 1.15 - i * .05))
            sx_, sy_, sr_ = SCAT[i]
            px = lerp(0, sx_, k); py = lerp(py, -h_ / 2 + sy_ * 0, k) - 90 * math.sin(clamp(k) * math.pi) * (1 - .2 * i); rot = sr_ * k
        c.save(); c.translate(px, py); c.rotate(rot)
        rrect(c, -w_ / 2, -h_ / 2, w_, h_, 12, cl, 1, mixc(cl, "#000000", .22), 4)
        rrect(c, -w_ / 2 + 8, -h_ / 2 + 7, w_ - 16, 12, 6, "#FFFFFF", .35)
        ell(c, 0, 6, 9, 9, "#FFFFFF", .5)
        c.restore()
        yy += h_ - 4
    c.restore()


def balon_yazi(c, s, x, y, size=54, color="#E0457B", k=1.0, icon=None, tail=(0, 90)):
    """konusma balonu: (x,y)=kutu merkezi; tail=(dx,dy) kuyrugun ucu (merkeze gore); icon(c, cx, cy) sol ikon"""
    if k <= 0.03:
        return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    tw = c.text_extents(s)[4]; iw = 84 if icon else 0
    bw = tw + iw + 64; bh = size * 1.5
    tx_, ty_ = tail
    bx0 = max(-bw / 2 + 70, min(bw / 2 - 70, tx_))
    poly(c, [(bx0 - 22, bh / 2 - 6), (bx0 + 22, bh / 2 - 6), (tx_, ty_)], "#FFFFFF", 1, color, 6)
    rrect(c, -bw / 2 + 5, -bh / 2 + 9, bw, bh, bh / 2, "#000000", .12)
    rrect(c, -bw / 2, -bh / 2, bw, bh, bh / 2, "#FFFFFF", 1, color, 7)
    poly(c, [(bx0 - 19, bh / 2 - 8), (bx0 + 19, bh / 2 - 8), (bx0 + 14, bh / 2 + 5), (bx0 - 14, bh / 2 + 5)], "#FFFFFF")
    if icon:
        icon(c, -bw / 2 + 56, 0)
    text(c, s, iw / 2 + 4, size * .35, size, color)
    c.restore()


def ikon(c, key, cx, cy, r=60, t=0.0):
    """sihirli kelime simgeleri: gunaydin=gunes, lutfen=degnek, tesekkur=kalp, ozur=cicek, afiyet=kurabiye"""
    if key == "gunaydin":
        kit.sun(c, cx, cy, r * .52, t)
        ell(c, cx - r * .17, cy - r * .08, r * .06, r * .08, "#B96A10"); ell(c, cx + r * .17, cy - r * .08, r * .06, r * .08, "#B96A10")
        curve(c, [(cx - r * .17, cy + r * .12), (cx - r * .08, cy + r * .26), (cx + r * .08, cy + r * .26), (cx + r * .17, cy + r * .12)], "#B96A10", 3.5)
    elif key == "lutfen":
        c.save(); c.translate(cx, cy); c.rotate(-.7)
        rrect(c, -r * .07, -r * .1, r * .14, r * .95, r * .06, "#7A55C8", 1, "#4B2E96", 2)
        rrect(c, -r * .07, r * .45, r * .14, r * .16, 0, "#FFFFFF", .9)
        c.restore()
        px, py = cx + r * .38, cy - r * .38
        poly(c, kit.star_pts(px, py, r * .5, math.sin(t * 2) * .2), "#FFD93B", 1, "#E0A010", 3)
        for i in range(3):
            twinkle(c, t, px + math.cos(i * 2.1 + t) * r * .72, py + math.sin(i * 2.1 + t) * r * .72, r * .16, "#FFF3A0", i)
    elif key == "tesekkur":
        kit.heart(c, cx, cy + r * .08, r / 120.0, "#FF6B8B")
    elif key == "ozur":
        for k in range(6):
            a = k * math.pi / 3 + .2
            ball(c, cx + math.cos(a) * r * .34, cy + math.sin(a) * r * .34, r * .26, r * .26, "#FF9CC0")
        ball(c, cx, cy, r * .22, r * .22, "#FFD93B")
    else:   # afiyet
        kit.cookie(c, cx, cy, r / 130.0)


def perde(c, k=1.0):
    """sahne perdeleri (yanlarda)"""
    for sx in (-1, 1):
        x0 = 0 if sx < 0 else W
        c.new_path(); c.move_to(x0, 0); c.line_to(x0 - sx * (220 * k), 0)
        c.curve_to(x0 - sx * (170 * k), 220, x0 - sx * (260 * k), 460, x0 - sx * (200 * k), H); c.line_to(x0, H); c.close_path()
        g = cairo.LinearGradient(x0, 0, x0 - sx * 240, 0); g.add_color_stop_rgb(0, *rgb("#A8173F")); g.add_color_stop_rgb(1, *rgb("#E04A78"))
        c.set_source(g); c.fill()
        for i in range(5):
            col(c, "#7A0F2C", .25); c.set_line_width(5); c.new_path(); c.move_to(x0 - sx * (30 + i * 42), 0)
            c.curve_to(x0 - sx * (30 + i * 42 - 10), 240, x0 - sx * (30 + i * 42 + 16), 460, x0 - sx * (30 + i * 40), H); c.stroke()
