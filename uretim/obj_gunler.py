"""27 Aralik - Haftanin Gunleri: gun kartlari, ikonlar, sahne nesneleri (baska dosyalari degistirmez)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *

DAYS = [("Pazartesi", "#FF5C6C"), ("Salı", "#FF9F1C"), ("Çarşamba", "#E8A800"), ("Perşembe", "#22B573"),
        ("Cuma", "#2E9BFF"), ("Cumartesi", "#9B5DE5"), ("Pazar", "#FF6FB5")]
RB = ["#FF4D6D", "#FF9F1C", "#F5C400", "#2EC27E", "#2E9BFF", "#9B5DE5"]

def fit(c, s, size, maxw):
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]
    return size if w <= maxw else size * maxw / w

def _rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

# ------------------------------------------------------------------ gun karti
def day_card(c, cx, cy, w, h, i, k=1.0, lit=0.0, dim=False, number=True, wob=0.0):
    """number=True: ust bantta sira numarasi + alt kisimda gun adi; False: tum kart renkli, ortada ad"""
    if k <= 0.03: return
    nm, cl = DAYS[i]
    grey = "#C9C3D8"
    c.save(); c.translate(cx, cy); c.rotate(wob); c.scale(k * (1 + 0.07 * lit), k * (1 + 0.07 * lit))
    if lit > 0.02:
        ell(c, 0, 0, w * 0.78, h * 0.78, "#FFF3A0", 0.55 * lit)
    rrect(c, -w / 2 + 5, -h / 2 + 9, w, h, 20, "#000000", 0.16)
    if number:
        rrect(c, -w / 2, -h / 2, w, h, 20, "#F1EEF6" if dim else "#FFFFFF", 1, grey if dim else cl, 6)
        c.save(); _rr(c, -w / 2, -h / 2, w, h, 20); c.clip()
        col(c, grey if dim else cl); c.rectangle(-w / 2, -h / 2, w, h * 0.5); c.fill(); c.restore()
        text(c, str(i + 1), 0, -h / 2 + h * 0.25 + h * 0.16, h * 0.46, "#FFFFFF", "#00000028", 3)
        sz = fit(c, nm, h * 0.2, w - 22)
        text(c, nm, 0, h / 2 - h * 0.17, sz, "#9A93AE" if dim else cl)
    else:
        rrect(c, -w / 2, -h / 2, w, h, 22, grey if dim else cl, 1, "#FFFFFF", 7)
        ell(c, -w * 0.22, -h * 0.3, w * 0.2, h * 0.1, "#FFFFFF", 0.22)
        sz = fit(c, nm, h * 0.3, w - 30)
        text(c, nm, 0, h * 0.11, sz, "#FFFFFF", "#00000030", 3)
    c.restore()

def daytag(x, i):
    """ust orta: gun adi plakasi + sira rozeti"""
    c, t = x.c, x.t
    nm, cl = DAYS[i]
    k = pop(t, x.at(0) + 0.05, 0.5)
    if k < 0.03: return
    c.save(); c.identity_matrix()
    cxm = W / 2 + 56
    plate_text(c, nm, cxm, 112, 78, cl, k)
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(78)
    wd = c.text_extents(nm)[4]
    bx = cxm - wd / 2 - 34 - 62
    c.save(); c.translate(bx, 90); c.scale(k, k)
    ell(c, 0, 0, 50, 50, cl, 1, "#FFFFFF", 9); text(c, str(i + 1), 0, 21, 62, "#FFFFFF", "#00000030", 3)
    c.restore(); c.restore()

# ------------------------------------------------------------------ ikonlar
def beach_ball(c, x, y, r, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.save(); c.new_path(); c.arc(0, 0, r, 0, 6.2832); c.clip()
    cols = ["#FF4D6D", "#FFFFFF", "#FFC928", "#FFFFFF", "#2E9BFF", "#FFFFFF"]
    for k in range(6):
        c.new_path(); c.move_to(0, 0); c.arc(0, 0, r * 1.2, k * math.pi / 3, (k + 1) * math.pi / 3); c.close_path()
        col(c, cols[k]); c.fill()
    c.restore()
    ell(c, 0, 0, r, r, "#00000000", 0, "#3A2E4F", 4)
    ell(c, 0, 0, r * 0.13, r * 0.13, "#FFFFFF", 1, "#3A2E4F", 3)
    ell(c, -r * 0.4, -r * 0.46, r * 0.14, r * 0.08, "#FFFFFF", 0.55)
    c.restore()

def book_open(c, cx, cy, s=1.0, tilt=0.0):
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(s, s)
    poly(c, [(-104, -56), (0, -44), (104, -56), (104, 68), (0, 58), (-104, 68)], "#7A55C8", 1, "#5B3FA8", 4)
    poly(c, [(-94, -48), (0, -38), (0, 52), (-94, 60)], "#FFFFFF", 1, "#CFC4EE", 3)
    poly(c, [(94, -48), (0, -38), (0, 52), (94, 60)], "#FFF8E6", 1, "#CFC4EE", 3)
    ell(c, -48, -6, 22, 22, "#FFD43B"); poly(c, [(-90, 32), (-48, 4), (-6, 34), (-6, 46), (-90, 52)], "#8FDD6E")
    for k in range(4):
        rrect(c, 16, -24 + k * 17, 64 - (k % 2) * 14, 6, 3, "#C9C3D8")
    c.restore()

def drum(c, cx, cy, s=1.0, hit=0.0):
    """(cx,cy) = davulun taban ortasi"""
    c.save(); c.translate(cx, cy); c.scale(s * (1 + 0.05 * hit), s * (1 - 0.07 * hit))
    rrect(c, -110, -118, 220, 118, 18, "#E8553D", 1, "#B83A25", 5)
    col(c, "#FFE9B0"); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(-104, -100)
    for i in range(1, 12):
        c.line_to(-110 + i * 20, -100 if i % 2 == 0 else -22)
    c.stroke()
    ell(c, 0, -118, 110, 30, "#FFF3D6", 1, "#C9A56B", 5)
    ell(c, -30, -122, 34, 8, "#FFFFFF", 0.5)
    c.restore()

def stick(c, x, y, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -5, -110, 10, 110, 5, "#C98F4E", 1, "#8A5A28", 2); ell(c, 0, 0, 9, 9, "#FFE9B0", 1, "#C9A56B", 2)
    c.restore()

def watering_can(c, cx, cy, s=1.0, tilt=0.0):
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(s, s)
    col(c, "#1F86B8"); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.arc(-56, 2, 38, 0.5 * math.pi, 1.5 * math.pi); c.stroke()
    poly(c, [(40, -2), (46, 28), (120, -52), (106, -66)], "#3FB5E8", 1, "#1F86B8", 4)
    rrect(c, -62, -44, 112, 96, 18, "#3FB5E8", 1, "#1F86B8", 5)
    ell(c, 114, -58, 16, 22, "#7FD4FF", 1, "#1F86B8", 4)
    ell(c, -30, -16, 12, 22, "#FFFFFF", 0.4)
    c.restore()

def can_rose(cx, cy, s, tilt):
    lx, ly = 122, -58
    return cx + s * (lx * math.cos(tilt) - ly * math.sin(tilt)), cy + s * (lx * math.sin(tilt) + ly * math.cos(tilt))

def jar(c, x, y, color, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -22, -44, 44, 44, 9, "#FFFFFF", 0.9, "#CFC4EE", 3); rrect(c, -18, -30, 36, 26, 7, color)
    rrect(c, -24, -52, 48, 12, 5, "#FFFFFF", 1, "#CFC4EE", 3)
    c.restore()

# ------------------------------------------------------------------ arka planlar ve esyalar (layer ile bir kez cizilir)
def bg_room(cc, wall, floor, yf=560):
    lin(cc, 0, 0, 0, yf, [(0, wall[0]), (1, wall[1])]); cc.rectangle(0, 0, W, yf); cc.fill()
    lin(cc, 0, yf, 0, H, [(0, floor[0]), (1, floor[1])]); cc.rectangle(0, yf, W, H - yf); cc.fill()
    rrect(cc, 0, yf - 14, W, 16, 5, mixc(floor[0], "#FFFFFF", 0.35))
    col(cc, "#00000012"); cc.set_line_width(3)
    for i in range(1, 7):
        cc.new_path(); cc.move_to(0, yf + i * (H - yf) / 7); cc.line_to(W, yf + i * (H - yf) / 7); cc.stroke()

def window(cc, x, y, w, h, sky=("#8FD3FF", "#E6F6FF"), frame="#FFFFFF"):
    rrect(cc, x - 10, y - 10, w + 20, h + 20, 14, frame, 1, "#CFC4EE", 4)
    lin(cc, 0, y, 0, y + h, [(0, sky[0]), (1, sky[1])]); cc.rectangle(x, y, w, h); cc.fill()
    ell(cc, x + w * 0.3, y + h * 0.35, w * 0.16, h * 0.1, "#FFFFFF", 0.9); ell(cc, x + w * 0.42, y + h * 0.4, w * 0.12, h * 0.08, "#FFFFFF", 0.9)
    col(cc, frame); cc.set_line_width(8); cc.new_path(); cc.move_to(x + w / 2, y); cc.line_to(x + w / 2, y + h); cc.move_to(x, y + h / 2); cc.line_to(x + w, y + h / 2); cc.stroke()

def bookshelf(cc, x, y, w, h, seed=3):
    rrect(cc, x, y, w, h, 10, "#B07A45", 1, "#7A4E24", 5)
    rrect(cc, x + 12, y + 12, w - 24, h - 24, 6, "#8A5A32")
    rows = 3; rh = (h - 24) / rows; r = random.Random(seed)
    cols_ = ["#FF6B8B", "#FFC928", "#2E9BFF", "#2EC27E", "#9B5DE5", "#FF9F1C", "#5BD1C7"]
    for k in range(rows):
        yy = y + 12 + (k + 1) * rh
        bx = x + 22
        while bx < x + w - 50:
            bw = 20 + r.random() * 16; bh = rh * (0.55 + r.random() * 0.35)
            rrect(cc, bx, yy - bh - 4, bw, bh, 4, cols_[r.randrange(7)], 1, "#00000020", 2)
            bx += bw + 3
        rrect(cc, x + 12, yy - 6, w - 24, 10, 3, "#B07A45")

def bg_atolye(cc):
    bg_room(cc, ("#FFF1C9", "#FFE5A8"), ("#E9B77A", "#C99458"), 560)
    window(cc, 150, 120, 220, 220)
    r = random.Random(5)
    for i in range(14):
        ell(cc, r.random() * W, 580 + r.random() * 130, 6 + r.random() * 12, 4 + r.random() * 6, RB[i % 6], 0.55)
    for k, cl in enumerate(RB): rrect(cc, 960 + k * 40, 150, 28, 28, 6, cl)
    rrect(cc, 940, 192, 270, 14, 6, "#B07A45")

def bg_kutuphane(cc):
    bg_room(cc, ("#D6F0F0", "#BFE6E4"), ("#C98F6A", "#A56E4D"), 580)
    bookshelf(cc, 70, 90, 520, 400, 4); bookshelf(cc, 700, 120, 500, 360, 9)
    rrect(cc, 590, 520, 110, 70, 18, "#FF8A5B", 1, "#C95A30", 4)
    ell(cc, 640, 640, 380, 54, "#7A55C8", 0.25)

def bg_sahne(cc):
    lin(cc, 0, 0, 0, H, [(0, "#3A2E8F"), (1, "#C45BC0")]); cc.rectangle(0, 0, W, H); cc.fill()
    lin(cc, 0, 600, 0, H, [(0, "#8E5BD6"), (1, "#5B3FA8")]); cc.rectangle(0, 600, W, 120); cc.fill()
    rrect(cc, 0, 590, W, 14, 5, "#C9A5FF")
    for sx in (0, 1):
        x0 = 0 if sx == 0 else W - 150
        rrect(cc, x0, 0, 150, 610, 4, "#C63A52")
        col(cc, "#8E2038", 0.7); cc.set_line_width(8)
        for k in range(1, 5):
            xx = x0 + k * 30
            cc.new_path(); cc.move_to(xx, 0); cc.curve_to(xx + (8 if sx == 0 else -8), 300, xx - 6, 450, xx, 610); cc.stroke()
    rrect(cc, 0, 0, W, 56, 4, "#C63A52")
    for k in range(10):
        ell(cc, 160 + k * 110, 58, 56, 28, "#E0455F")

def bg_salon(cc):
    bg_room(cc, ("#FFE4D0", "#FFD2C2"), ("#D9A07A", "#B97E58"), 580)
    window(cc, 940, 110, 210, 250, ("#FFB88A", "#FFE9C4"))
    for k, (fx, fy, fw, fh, fc) in enumerate(((120, 120, 150, 120, "#BFE9FF"), (300, 90, 110, 140, "#FFF2B8"), (470, 130, 140, 110, "#D6F5D0"))):
        rrect(cc, fx, fy, fw, fh, 8, "#FFFFFF", 1, "#B07A45", 6); rrect(cc, fx + 10, fy + 10, fw - 20, fh - 20, 4, fc)
        ell(cc, fx + fw / 2, fy + fh / 2, fw * 0.16, fw * 0.16, ("#FF8FB1", "#FFB347", "#7ED65A")[k])

def sofa(cc, x, y, w=620):
    """(x,y)=taban ortasi"""
    rrect(cc, x - w / 2, y - 230, w, 190, 46, "#7A55C8", 1, "#5B3FA8", 5)
    for sx in (-1, 1): rrect(cc, x + sx * (w / 2 - 55) - 55, y - 140, 110, 120, 38, "#8E6AE0", 1, "#5B3FA8", 5)
    rrect(cc, x - w / 2 + 70, y - 108, w - 140, 80, 28, "#9B7BEA", 1, "#5B3FA8", 5)
    for sx in (-1, 1): rrect(cc, x + sx * (w / 2 - 70) - 18, y - 30, 36, 30, 8, "#5B3FA8")
    ell(cc, x - 130, y - 150, 52, 44, "#FFC928", 1, "#C9A12A", 4); ell(cc, x + 150, y - 150, 52, 44, "#FF8FB1", 1, "#C95A80", 4)

def lamp(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 40, 9, "#00000030"); rrect(c, -5, -240, 10, 240, 4, "#7A4E24")
    ell(c, 0, -250, 120, 100, "#FFE9A0", 0.20 + 0.03 * math.sin(t * 3))
    poly(c, [(-48, -230), (48, -230), (30, -300), (-30, -300)], "#FF9F1C", 1, "#C95A30", 4)
    c.restore()

def easel(c, x, y, s=1.0, prog=1.0, t=0.0):
    """(x,y) = ayaklarin zemin ortasi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    col(c, "#B07A45"); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ax in (-120, 120, 0):
        c.new_path(); c.move_to(ax * 0.15, -330); c.line_to(ax, 0); c.stroke()
    rrect(c, -150, -340, 300, 230, 12, "#FFFFFF", 1, "#8A5A28", 8)
    c.save(); _rr(c, -142, -332, 284, 214, 8); c.clip()
    col(c, "#DFF3FF"); c.rectangle(-150, -340, 300, 230); c.fill()
    ell(c, -10, -112, 200, 46, "#8FDD6E")
    for i, cl in enumerate(RB):
        p = seg(prog, i * 0.11, i * 0.11 + 0.36)
        if p > 0.02:
            col(c, cl); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_BUTT)
            c.new_path(); c.arc(0, -126, 108 - i * 11, math.pi, math.pi + math.pi * p); c.stroke()
    k = seg(prog, 0.78, 1.0)
    if k > 0.03: ell(c, 100, -292, 24 * k, 24 * k, "#FFD43B", 1, "#FFB224", 3)
    c.restore()
    c.restore()

def blanket(c):
    pts = [(420, 560), (860, 560), (980, 690), (300, 690)]
    c.save(); c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); c.clip()
    col(c, "#FFFFFF"); c.paint()
    for i in range(0, 8, 2):
        x0t = 420 + i * 55; x1t = x0t + 55; x0b = 300 + i * 85; x1b = x0b + 85
        poly(c, [(x0t, 560), (x1t, 560), (x1b, 690), (x0b, 690)], "#FF6B6B", 0.55)
    for j in range(0, 6, 2):
        y0 = 560 + j * 26; y1 = y0 + 26
        c.rectangle(280, y0, 720, 26); col(c, "#FF6B6B", 0.45); c.fill()
    c.restore()
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); col(c, "#D94A4A"); c.set_line_width(4); c.stroke()

def ic_resim(c, cx, cy, r):
    c.save(); c.translate(cx, cy); c.scale(r / 100, r / 100)
    ell(c, 0, 8, 90, 68, "#F7D9A6", 1, "#B07A45", 5); ell(c, 40, 36, 17, 14, "#FFFFFF", 1, "#B07A45", 4)
    for x_, y_, cl in ((-52, -8, "#FF4D6D"), (-20, -38, "#FFC928"), (22, -40, "#2EC27E"), (58, -12, "#2E9BFF"), (-46, 32, "#9B5DE5")):
        ell(c, x_, y_, 15, 13, cl)
    c.save(); c.translate(48, -40); c.rotate(0.7)
    rrect(c, -7, -90, 14, 92, 6, "#C98F4E", 1, "#8A5A28", 3); rrect(c, -8, 0, 16, 20, 3, "#C9CED9"); ell(c, 0, 34, 9, 18, "#FF4D6D")
    c.restore(); c.restore()

def ic_top(c, cx, cy, r): beach_ball(c, cx, cy, r * 0.88, 0.3)
def ic_kitap(c, cx, cy, r): book_open(c, cx, cy, r / 110)
def ic_davul(c, cx, cy, r):
    drum(c, cx, cy + r * 0.55, r / 130); stick(c, cx - r * 0.55, cy - r * 0.05, -0.5); stick(c, cx + r * 0.55, cy - r * 0.05, 0.5)
def ic_sulama(c, cx, cy, r): watering_can(c, cx - r * 0.12, cy + r * 0.05, r / 115, 0.22)
def ic_sepet(c, cx, cy, r):
    s = r / 150; kit.basket_back(c, cx, cy + r * 0.5, s); apple(c, cx - r * 0.22, cy - r * 0.02, r / 230); strawberry(c, cx + r * 0.26, cy + r * 0.02, r / 210)
    kit.basket_front(c, cx, cy + r * 0.5, s)
def ic_ev(c, cx, cy, r):
    house(c, cx, cy + r * 0.62, r * 1.5 / 310); heart(c, cx, cy - r * 0.15, r / 220, "#FF6B8B")
ICONS = [ic_resim, ic_top, ic_kitap, ic_davul, ic_sulama, ic_sepet, ic_ev]

def board(cc, x, y, w, h):
    rrect(cc, x - w / 2 - 20, y - h / 2 - 20, w + 40, h + 40, 32, "#B07A45", 1, "#7A4E24", 7)
    rrect(cc, x - w / 2, y - h / 2, w, h, 20, "#FFF3D6", 1, "#E2C58F", 4)
    for k in range(7):
        pass
