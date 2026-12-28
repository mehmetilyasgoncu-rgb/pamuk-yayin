"""28 Aralik - Geri Donusum (Copleri Ayiralim): geri donusum kutulari, cop nesneleri, panorama, istasyon, tasima bandi.
Baska dosyalari degistirmez; ortak/sinema/kit uzerine kurulur."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from obj_gunler import fit, bg_room, window

KEYS = ["kagit", "plastik", "cam", "organik"]
BCOL = {"kagit": "#2E7BE8", "plastik": "#F7C21B", "cam": "#2EB872", "organik": "#8A5A32"}
BTXT = {"kagit": "#1F5FC4", "plastik": "#A67800", "cam": "#1E8F57", "organik": "#6A4020"}
BNAME = {"kagit": "KAĞIT", "plastik": "PLASTİK", "cam": "CAM", "organik": "ORGANİK"}
BX = [300, 560, 820, 1080]      # istasyondaki dort kutunun x konumlari

def isik(c, x, y, rx, ry, color="#FFF3A0", a=0.5):
    """yumusak isik halesi (radyal gradyan)"""
    r_, g_, b_ = rgb(color)
    c.save(); c.translate(x, y); c.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, r_, g_, b_, a); g.add_color_stop_rgba(1, r_, g_, b_, 0)
    c.set_source(g); c.new_sub_path(); c.arc(0, 0, 1, 0, 6.2832); c.fill(); c.restore()

# ------------------------------------------------------------------ geri donusum oklari
def emblem(c, cx, cy, r, color, rot=0.0, lw=None):
    lw = lw or r * 0.30
    col(c, color); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        a0 = rot + k * 2.0944 + 0.25; a1 = a0 + 1.35
        c.new_path(); c.arc(cx, cy, r, a0, a1); c.stroke()
        ex, ey = cx + r * math.cos(a1), cy + r * math.sin(a1)
        tx, ty = -math.sin(a1), math.cos(a1); nx, ny = math.cos(a1), math.sin(a1)
        hw = lw * 1.15
        poly(c, [(ex + tx * lw * 1.5, ey + ty * lw * 1.5), (ex + nx * hw, ey + ny * hw), (ex - nx * hw, ey - ny * hw)], color)

# ------------------------------------------------------------------ kutu
def kutu(c, cx, cy, s=1.0, kind="kagit", open_k=0.0, hl=0.0, t=0.0, bounce=0.0, squash=0.0, part="all", label=True):
    """(cx,cy) = taban ortasi; govde ~190x230 (s=1). part: back (kapak+ic) | front (govde) | all"""
    cl = BCOL[kind]; dk = mixc(cl, "#1A1030", 0.30); lt = mixc(cl, "#FFFFFF", 0.38)
    c.save(); c.translate(cx, cy - bounce); c.scale(s * (1 - squash * 0.5), s * (1 + squash))
    if part in ("back", "all"):
        shadow(c, 0, 4, 125, 0.24)
        if hl > 0.02:
            isik(c, 0, -125, 190, 210, "#FFF3A0", 0.75 * hl)
        if open_k > 0.02:
            ell(c, 0, -226, 92, 4 + 16 * open_k, "#2B2440")
        lh = 34; ly = -262
        if open_k > 0.02:
            # kapak sag mentese etrafinda yukari acilir
            c.save(); c.translate(100, -246); c.rotate(open_k * 1.75)
            rrect(c, -204, -17, 204, 34, 14, mixc(cl, "#1A1030", 0.30), 1, dk, 4)
            rrect(c, -190, -8, 176, 12, 6, mixc(cl, "#1A1030", 0.5), 0.6)
            c.restore()
            ell(c, 100, -246, 9, 9, "#3D3750")
        else:
            rrect(c, -104, ly, 208, lh, 14, mixc(cl, "#000000", 0.10), 1, dk, 4)
            rrect(c, -86, ly + 6, 120, 8, 4, "#FFFFFF", 0.35)
            rrect(c, -22, ly - 12, 44, 14, 7, dk)
    if part in ("front", "all"):
        for sx in (-1, 1):
            ell(c, sx * 62, -12, 19, 19, "#3D3750"); ell(c, sx * 62, -12, 8, 8, "#9A93AE")
        c.new_path(); c.move_to(-96, -226); c.line_to(96, -226); c.line_to(80, -16); c.curve_to(78, -4, 70, -2, 60, -2)
        c.line_to(-60, -2); c.curve_to(-70, -2, -78, -4, -80, -16); c.close_path()
        lin(c, -96, 0, 96, 0, [(0, lt), (0.35, cl), (1, dk)]); c.fill_preserve()
        col(c, dk); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        rrect(c, -102, -240, 204, 24, 11, mixc(cl, "#000000", 0.14), 1, dk, 4)
        rrect(c, -84, -234, 90, 7, 3, "#FFFFFF", 0.35)
        for k in range(1, 4):                                 # kabartma cizgiler
            rrect(c, -70 + k * 4, -200 + k * 4 - 2, 140 - k * 8, 3, 1.5, dk, 0.25)
        if label:
            ell(c, 0, -150, 48, 48, "#FFFFFF", 1, dk, 4)
            emblem(c, 0, -150, 27, cl, rot=t * 0.6)
            rrect(c, -74, -92, 148, 44, 14, "#FFFFFF", 1, dk, 3)
            nm = BNAME[kind]; sz = fit(c, nm, 30, 128)
            text(c, nm, 0, -60, sz, BTXT[kind])
    c.restore()

# ------------------------------------------------------------------ cop nesneleri (merkez x,y; ~100 px)
def _xf(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)

def gazete(c, x, y, s=1.0, rot=0.0):
    _xf(c, x, y, s, rot)
    rrect(c, -56, -38, 120, 92, 8, "#00000026")
    rrect(c, -62, -46, 120, 92, 8, "#F7F3E8", 1, "#B8B09A", 3)
    rrect(c, -52, -37, 100, 16, 3, "#3A3350")
    rrect(c, -52, -14, 44, 34, 3, "#9DB8D6"); ell(c, -36, -2, 7, 7, "#FFE27A")
    poly(c, [(-52, 20), (-40, 4), (-30, 14), (-20, 2), (-8, 20)], "#7DBF8E")
    for i in range(4): rrect(c, 0, -14 + i * 9, 48, 5, 2, "#8B849C")
    for i in range(2): rrect(c, -52, 26 + i * 8, 100, 4, 2, "#B1AAC2")
    c.restore()

def kagit_topu(c, x, y, s=1.0, rot=0.0):
    _xf(c, x, y, s, rot)
    ball(c, 0, 0, 40, 38, "#FFFFFF", "#FFFFFF", "#D9D4E6", "#C8C2D8", 3)
    for pts, a in (([(-30, -10), (-10, -30), (2, -6)], 0.9), ([(6, -30), (30, -6), (14, 8)], 0.8), ([(-24, 12), (-4, 4), (4, 30)], 0.85),
                   ([(14, 14), (30, 4), (26, 24)], 0.7)):
        poly(c, pts, "#E3DEF0", a)
    curve(c, [(-30, -6), (-14, -2), (-2, 6), (6, 22)], "#B9B2CE", 2.5, 0.9)
    curve(c, [(4, -34), (8, -16), (22, -8), (34, -2)], "#B9B2CE", 2.5, 0.9)
    ell(c, -14, -18, 9, 5, "#FFFFFF", 0.9)
    c.restore()

def defter(c, x, y, s=1.0, rot=0.0):
    _xf(c, x, y, s, rot)
    rrect(c, -36, -50, 80, 104, 8, "#00000024")
    rrect(c, -42, -56, 80, 104, 8, "#FF8FB1", 1, "#D9608A", 3)
    rrect(c, -22, -38, 52, 42, 6, "#FFFFFF")
    for k in range(3): rrect(c, -16, -30 + k * 11, 40 - (k % 2) * 10, 4, 2, "#C9C3D8")
    star(c, -2, 28, 10, "#FFD43B", 0)
    for i in range(6): ell(c, -42, -44 + i * 17, 6, 5, "#F1EEF6", 1, "#9A93AE", 2)
    c.restore()

def sise(c, x, y, s=1.0, rot=0.0, cl="#8FD6FF", cap="#FF6B6B"):
    _xf(c, x, y, s, rot)
    rrect(c, -24, -24, 48, 90, 18, cl, 0.88, "#4BA8E0", 3)
    rrect(c, -11, -48, 22, 30, 6, cl, 0.9, "#4BA8E0", 3)
    rrect(c, -14, -61, 28, 14, 4, cap, 1, mixc(cap, "#000000", 0.2), 2)
    rrect(c, -24, 8, 48, 28, 3, "#FFFFFF", 0.95)
    curve(c, [(-20, 22), (-10, 14), (0, 30), (20, 20)], "#2E8BFF", 3)
    curve(c, [(-16, -20), (-16, -8), (-16, 30), (-16, 52)], "#FFFFFF", 4, 0.7)
    c.restore()

def yogurt(c, x, y, s=1.0, rot=0.0):
    _xf(c, x, y, s, rot)
    poly(c, [(-38, -28), (38, -28), (28, 42), (-28, 42)], "#FFFFFF", 1, "#B9C5D6", 3)
    poly(c, [(-35, -8), (35, -8), (31, 22), (-31, 22)], "#FF8FB1")
    kit.heart(c, 0, 8, 0.22, "#FFFFFF")
    rrect(c, -43, -40, 86, 16, 7, "#7FB4F0", 1, "#4B86C8", 3)
    curve(c, [(-26, -20), (-22, 0), (-20, 20), (-18, 36)], "#FFFFFF", 3, 0.6)
    c.restore()

def kavanoz(c, x, y, s=1.0, rot=0.0):
    _xf(c, x, y, s, rot)
    rrect(c, -38, -32, 76, 86, 22, "#CFF5E4", 0.85, "#6CC7A2", 4)
    rrect(c, -30, -46, 60, 20, 6, "#CFF5E4", 0.9, "#6CC7A2", 3)
    rrect(c, -34, -64, 68, 24, 7, "#F0B341", 1, "#C98516", 3)
    curve(c, [(-26, -14), (-26, 6), (-26, 26), (-24, 42)], "#FFFFFF", 6, 0.8)
    ell(c, 14, 10, 10, 6, "#FFFFFF", 0.4)
    twinkle(c, 0.4, 20, -8, 9, "#FFFFFF")
    c.restore()

def cam_sise(c, x, y, s=1.0, rot=0.0):
    _xf(c, x, y, s, rot)
    rrect(c, -26, -12, 52, 78, 20, "#2E9E6B", 0.95, "#1F7A50", 3)
    rrect(c, -10, -62, 20, 58, 8, "#2E9E6B", 0.95, "#1F7A50", 3)
    rrect(c, -13, -70, 26, 12, 4, "#E8C27A", 1, "#B58A3A", 2)
    rrect(c, -26, 16, 52, 30, 2, "#FFF3C9"); ell(c, 0, 31, 8, 8, "#FF8A5B")
    curve(c, [(-17, -2), (-17, 10), (-17, 40), (-17, 58)], "#FFFFFF", 5, 0.6)
    c.restore()

def muz_kabugu(c, x, y, s=1.0, rot=0.0):
    _xf(c, x, y, s, rot)
    for ang, ln in ((-1.0, 62), (1.0, 62), (0.0, 74)):
        c.save(); c.translate(0, 22); c.rotate(ang)
        c.new_path(); c.move_to(0, 0); c.curve_to(-24, -ln * 0.4, -20, -ln * 0.85, 0, -ln); c.curve_to(20, -ln * 0.85, 24, -ln * 0.4, 0, 0); c.close_path()
        col(c, "#FFE14D"); c.fill_preserve(); col(c, "#C99A00"); c.set_line_width(3); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        curve(c, [(0, -8), (0, -ln * 0.4), (0, -ln * 0.7), (0, -ln + 8)], "#F2B705", 3, 0.8)
        ell(c, 0, -ln + 5, 5, 4, "#6B4A1A")
        c.restore()
    ell(c, 0, 22, 15, 10, "#F2B705", 1, "#C99A00", 3)
    for dx, dy in ((-8, -30), (10, -50), (-4, -58), (14, -22), (-14, -44)):
        ell(c, dx, dy, 2.5, 2.5, "#8A5A32", 0.8)
    c.restore()

def elma_cop(c, x, y, s=1.0, rot=0.0):
    _xf(c, x, y, s, rot)
    rrect(c, -17, -34, 34, 68, 12, "#FFF3C9", 1, "#D9C27A", 3)
    for dy in (-6, 6): ell(c, 0, dy, 4, 6, "#6B4A1A")
    ball(c, 0, -34, 33, 22, "#E8283C", "#FF7A86", "#B01E2E")
    ball(c, 0, 34, 31, 21, "#E8283C", "#FF7A86", "#B01E2E")
    rrect(c, -3, -66, 7, 18, 3, "#7A4E24")
    c.restore()

ITEM = {"gazete": gazete, "topu": kagit_topu, "defter": defter, "sise": sise, "yogurt": yogurt,
        "kavanoz": kavanoz, "camsise": cam_sise, "muz": muz_kabugu, "elma": elma_cop}
ITEM_KIND = {"gazete": "kagit", "topu": "kagit", "defter": "kagit", "sise": "plastik", "yogurt": "plastik",
             "kavanoz": "cam", "camsise": "cam", "muz": "organik", "elma": "organik"}

def esya(c, key, x, y, s=1.0, rot=0.0):
    ITEM[key](c, x, y, s, rot)

# ------------------------------------------------------------------ torba / tabela
def torba(c, x, y, s=1.0, fill=0.0, bounce=0.0):
    """cop torbasi, (x,y) = taban"""
    c.save(); c.translate(x, y - bounce); c.scale(s, s)
    shadow(c, 0, 2, 74, 0.2)
    ball(c, 0, -52, 56 + 7 * fill, 60 + 9 * fill, "#9CB5AE", "#CFE0DB", "#6E8B83", "#5F7C74", 3)
    rrect(c, -22, -118, 44, 34, 12, "#8AA59D", 1, "#5F7C74", 3)
    rrect(c, -30, -100, 60, 12, 6, "#E8C27A", 1, "#B58A3A", 2)
    ell(c, 0, -52, 36, 36, "#FFFFFF", 0.18)
    emblem(c, 0, -52, 17, "#FFFFFF", 0.3)
    c.restore()

def dikkat(c, x, y, s=1.0, k=1.0):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    poly(c, [(0, -50), (50, 36), (-50, 36)], "#FFD43B", 1, "#E8A800", 7)
    rrect(c, -5, -22, 10, 34, 5, "#3A2E4F"); ell(c, 0, 22, 6, 6, "#3A2E4F")
    c.restore()

def sayi_balon(c, n, x, y, r=34, color="#E0457B", k=1.0):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 0, 0, r, r, color, 1, "#FFFFFF", 6); text(c, str(n), 0, r * 0.38, r * 1.2, "#FFFFFF", "#00000030", 3)
    c.restore()

# ------------------------------------------------------------------ arka planlar
def pano_far(cc):
    """1800x720 uzak katman: gokyuzu, tepeler, uzak agaclar"""
    lin(cc, 0, 0, 0, H, [(0, "#63B8FF"), (0.62, "#DFF4FF"), (1, "#F4FBFF")]); cc.rectangle(0, 0, 1800, H); cc.fill()
    ball(cc, 1250, 120, 56, 56, "#FFD43B", "#FFF7B8", "#FFB224")
    isik(cc, 1250, 120, 190, 190, "#FFF3A0", 0.6)
    for base, amp, fr, ph, top, bot in ((410, 52, 0.0042, 0.6, "#BFE8B0", "#9AD79B"), (462, 34, 0.0059, 2.2, "#A6E08F", "#7FCB77")):
        cc.new_path(); cc.move_to(-10, H + 10)
        for xx in range(-10, 1830, 12):
            cc.line_to(xx, base + amp * math.sin(xx * fr + ph) + amp * 0.35 * math.sin(xx * fr * 2.3 + ph * 2))
        cc.line_to(1810, H + 10); cc.close_path(); lin(cc, 0, base - amp, 0, H, [(0, top), (1, bot)]); cc.fill()
    r = random.Random(2)
    for i in range(22):
        xx = r.random() * 1800; ell(cc, xx, 462 + r.random() * 18, 26 + r.random() * 18, 24, "#6FBF6A", 0.75)

def _bench(cc, x, y):
    rrect(cc, x - 74, y - 56, 148, 14, 5, "#B07A45", 1, "#7A4E24", 3)
    rrect(cc, x - 74, y - 34, 148, 14, 5, "#B07A45", 1, "#7A4E24", 3)
    for sx in (-1, 1): rrect(cc, x + sx * 60 - 6, y - 56, 12, 56, 4, "#7A4E24")

def _lamppost(cc, x, y):
    rrect(cc, x - 6, y - 210, 12, 210, 5, "#5C5775"); ell(cc, x, y - 224, 24, 24, "#FFF3A0", 1, "#C9B25A", 4)
    ell(cc, x, y - 224, 52, 52, "#FFF3A0", 0.25)

def pano_near(cc):
    """2560x720: park/mahalle yakin katmani. Karakterler y~690 kaldirimda durur."""
    lin(cc, 0, 470, 0, H, [(0, "#8EDB6A"), (1, "#4DAF4A")]); cc.rectangle(0, 470, 2560, 250); cc.fill()
    r = random.Random(11)
    for i in range(70):
        xx = r.random() * 2560; yy = 490 + r.random() * 100
        for dx, h in ((-6, 12), (0, 17), (6, 11)):
            curve(cc, [(xx + dx * 0.4, yy), (xx + dx * 0.6, yy - h * 0.5), (xx + dx, yy - h * 0.8), (xx + dx * 1.3, yy - h)], "#2F9A41", 3, 0.7)
    for hx, wall, roof in ((210, "#FFC76B", "#E8553D"), (830, "#BFE9FF", "#7A55C8"), (1520, "#FFD6E7", "#2EB872"), (2200, "#FFF3A0", "#2E7BE8")):
        kit.house(cc, hx, 565, 0.62, wall, roof, 0)
    for tx, ts in ((520, 0.85), (1170, 0.95), (1840, 0.9), (2430, 0.85), (60, 0.8)):
        kit.tree(cc, tx, 590, ts, 0)
    rrect(cc, 0, 602, 2560, 118, 0, "#EADBB8"); rrect(cc, 0, 596, 2560, 14, 6, "#D6C49A")
    col(cc, "#D9C79C"); cc.set_line_width(3)
    for k in range(0, 2560, 110):
        cc.new_path(); cc.move_to(k, 612); cc.line_to(k - 40, 720); cc.stroke()
    _bench(cc, 1010, 598); _bench(cc, 1960, 598)
    _lamppost(cc, 1360, 600); _lamppost(cc, 2060, 600); _lamppost(cc, 360, 600)
    for fx in range(1650, 1830, 30):                                # beyaz cit
        rrect(cc, fx, 548, 14, 54, 5, "#FFFFFF", 1, "#D6D0E8", 2)
    rrect(cc, 1640, 566, 200, 8, 3, "#FFFFFF", 1, "#D6D0E8", 2)
    flowers(cc, 0.0, ((120, 640, "#FF6B8B"), (640, 650, "#FFFFFF"), (1250, 642, "#C084FC"), (1700, 648, "#FFD93B"),
                      (2320, 640, "#FF9F43"), (2500, 650, "#FF6B8B")))

def istasyon_bg(cc):
    lin(cc, 0, 0, 0, 560, [(0, "#FFF6E2"), (1, "#FFE9C2")]); cc.rectangle(0, 0, W, 560); cc.fill()
    lin(cc, 0, 560, 0, H, [(0, "#A9C0DE"), (1, "#7F9CC4")]); cc.rectangle(0, 560, W, 160); cc.fill()
    rrect(cc, 0, 548, W, 16, 5, "#8FA9CC")
    col(cc, "#00000014"); cc.set_line_width(3)
    for i in range(1, 6):
        cc.new_path(); cc.move_to(0, 560 + i * 27); cc.line_to(W, 560 + i * 27); cc.stroke()
    for k, kind in enumerate(KEYS):
        rrect(cc, BX[k] - 122, 150, 244, 408, 22, BCOL[kind], 0.15)
        rrect(cc, BX[k] - 122, 150, 244, 408, 22, "#FFFFFF", 0, BCOL[kind], 4)
    col(cc, "#C9B88A"); cc.set_line_width(4)
    for xx in (330, 950):
        cc.new_path(); cc.move_to(xx, 0); cc.line_to(xx, 44); cc.stroke()
    rrect(cc, 250, 34, 780, 90, 28, "#2EB872", 1, "#FFFFFF", 8)
    sz = fit(cc, "GERİ DÖNÜŞÜM İSTASYONU", 44, 700)
    text(cc, "GERİ DÖNÜŞÜM İSTASYONU", 640, 92, sz, "#FFFFFF", "#1E8F57", 3)

def plaj_bg(cc):
    lin(cc, 0, 0, 0, 340, [(0, "#4FB4FF"), (1, "#CFEFFF")]); cc.rectangle(0, 0, W, 340); cc.fill()
    lin(cc, 0, 330, 0, 500, [(0, "#52C7FF"), (1, "#1F9BE0")]); cc.rectangle(0, 330, W, 170); cc.fill()
    col(cc, "#FFFFFF", 0.5); cc.set_line_width(4); cc.set_line_cap(cairo.LINE_CAP_ROUND)
    r = random.Random(4)
    for i in range(18):
        xx = r.random() * W; yy = 350 + r.random() * 130
        cc.new_path(); cc.move_to(xx, yy); cc.curve_to(xx + 14, yy - 8, xx + 30, yy - 8, xx + 44, yy); cc.stroke()
    lin(cc, 0, 490, 0, H, [(0, "#FFE9B0"), (1, "#F2CC80")]); cc.rectangle(0, 490, W, 230); cc.fill()
    cc.new_path(); cc.move_to(0, 492)
    for xx in range(0, W + 20, 20): cc.line_to(xx, 492 + 8 * math.sin(xx * 0.03))
    cc.line_to(W, 520); cc.line_to(0, 520); cc.close_path(); col(cc, "#FFFFFF", 0.8); cc.fill()
    r = random.Random(9)
    for i in range(40):
        ell(cc, r.random() * W, 540 + r.random() * 170, 4 + r.random() * 5, 3, "#E0B76A", 0.6)

def senlik_bg(cc):
    lin(cc, 0, 0, 0, 480, [(0, "#7C5CD6"), (0.7, "#E58BC8"), (1, "#FFC8A8")]); cc.rectangle(0, 0, W, 480); cc.fill()
    r = random.Random(6)
    for i in range(28):
        ell(cc, r.random() * W, r.random() * 380, 2 + r.random() * 3, 2 + r.random() * 3, "#FFFFFF", 0.7)
    lin(cc, 0, 470, 0, H, [(0, "#5ED1B0"), (1, "#2EA58C")]); cc.rectangle(0, 470, W, 250); cc.fill()
    rrect(cc, 80, 560, W - 160, 150, 26, "#FFE9B0", 1, "#E0B76A", 5)         # podyum
    colors = ["#FF4D6D", "#FFC928", "#2E9BFF", "#2EC27E", "#9B5DE5", "#FF9F1C"]
    for row, (y0, amp) in enumerate(((60, 38), (150, 30))):
        pts = [(xx, y0 + amp * math.sin((xx / W) * math.pi * (3 if row == 0 else 4) + row)) for xx in range(-20, W + 40, 10)]
        col(cc, "#7A5C3A"); cc.set_line_width(4); cc.new_path(); cc.move_to(*pts[0])
        for p in pts[1:]: cc.line_to(*p)
        cc.stroke()
        for i in range(0, len(pts) - 2, 4):
            px, py = pts[i]
            poly(cc, [(px - 20, py), (px + 20, py), (px, py + 46)], colors[(i // 4 + row * 2) % 6], 1, "#FFFFFF", 3)
    for i in range(14):
        xx = 60 + i * 90
        ell(cc, xx, 250 + 14 * math.sin(i * 1.3), 9, 9, "#FFF3A0", 1)
        ell(cc, xx, 250 + 14 * math.sin(i * 1.3), 22, 22, "#FFF3A0", 0.25)

def tas_bg(cc):
    """tasima bandi fabrikasi: acik gri-mavi duvar, yer, pencere"""
    lin(cc, 0, 0, 0, 600, [(0, "#DDEBFA"), (1, "#EEF5FF")]); cc.rectangle(0, 0, W, 600); cc.fill()
    lin(cc, 0, 600, 0, H, [(0, "#B9C6DC"), (1, "#97A8C6")]); cc.rectangle(0, 600, W, 120); cc.fill()
    rrect(cc, 0, 590, W, 14, 4, "#8FA0BE")
    window(cc, 90, 70, 240, 180); window(cc, 960, 70, 240, 180)
    for k, kind in enumerate(KEYS):
        rrect(cc, 440 + k * 100, 80, 70, 70, 14, BCOL[kind], 1, "#FFFFFF", 5)
        emblem(cc, 475 + k * 100, 115, 18, "#FFFFFF")
    col(cc, "#00000012"); cc.set_line_width(3)
    for i in range(1, 5):
        cc.new_path(); cc.move_to(0, 600 + i * 24); cc.line_to(W, 600 + i * 24); cc.stroke()

def konveyor(c, x0, x1, y, t, v=140):
    """y = bant ust yuzu; hareketli seritler"""
    for lx in (x0 + 50, (x0 + x1) / 2, x1 - 50):
        rrect(c, lx - 12, y + 34, 24, 690 - y - 34, 6, "#8F89A8", 1, "#6E6888", 3)
    rrect(c, x0 - 6, y + 28, x1 - x0 + 12, 16, 7, "#7F7A99")
    rrect(c, x0, y, x1 - x0, 34, 17, "#4A4560", 1, "#37324A", 3)
    off = (t * v) % 64
    c.save(); c.rectangle(x0 + 14, y, x1 - x0 - 28, 34); c.clip()
    xx = x0 - 64 + off
    while xx < x1:
        rrect(c, xx, y + 10, 30, 10, 5, "#6E688C"); xx += 64
    c.restore()
    for rx in (x0 + 4, x1 - 4):
        ell(c, rx, y + 17, 22, 22, "#8F89A8", 1, "#4A4560", 4)
        a = t * v / 22.0
        col(c, "#4A4560"); c.set_line_width(4)
        c.new_path(); c.move_to(rx + 14 * math.cos(a), y + 17 + 14 * math.sin(a)); c.line_to(rx - 14 * math.cos(a), y + 17 - 14 * math.sin(a)); c.stroke()
