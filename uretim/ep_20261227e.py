"""27 Aralik - uzun video 5: Yeni Sekiller (dikdortgen, oval, kalp, yarim daire) - sekil avi (oda oda), bulmaca, quiz, sarki."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
from obj_sekiller import *

def tagk(x, i, key, size=64):
    tag(x, i, SHNAME[key], SHCOL[key], size, 82)

def corner_card(c, x, key, i):
    """sag ustte kucuk sekil karti"""
    k = pop(x.t, x.at(i) + 0.4)
    if k < 0.03: return
    c.save(); c.identity_matrix()
    card(c, 1170, 100, 62, k, "#FFF8E8", SHCOL[key])
    shape_fill(c, key, 1170, 100, 35 * k, None, "#FFFFFF", 4)
    c.restore()

# ------------------------------------------------------------ 0) acilis
s0 = title_scene("Yeni Şekiller", "Pamuk ve Maviş",
                 ["Merhaba! Ben Pamuk.", "Bugün yeni şekiller öğreneceğiz.", "Evimizde gizli şekilleri bulacağız!"], "bahar", "#E0457B")

# ------------------------------------------------------------ 1) tanitim
def sk_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#EFE6FF"), (1, "#FFE6F3")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(21)
    for i in range(30):
        r_ = 6 + rng.random() * 20
        ell(cc, rng.random() * W, rng.random() * 600, r_, r_, ("#FFFFFF", "#FFD9EC", "#D6E8FF", "#FFF2B8")[i % 4], .55)
    lin(cc, 0, 620, 0, H, [(0, "#D9C2F5"), (1, "#B79BE8")]); cc.rectangle(0, 620, W, 100); cc.fill()
    rrect(cc, 0, 612, W, 12, 6, "#F3E8FF")

def drift(c, t, n=9):
    for i in range(n):
        px = (i * 150 + t * 18) % (W + 160) - 80; py = 90 + (i * 83) % 420 + 16 * math.sin(t * 0.9 + i)
        shape_fill(c, SHKEYS[i % 4], px, py, 30, "#FFFFFF", None, 0, t * 0.3 + i, 0.35, False)

L1 = ["Bugün dört yeni şekil öğreneceğiz.", "Dikdörtgen, oval, kalp ve yarım daire.", "Haydi, evimizde şekil avına çıkalım!"]
def f1(x):
    c, t = x.c, x.t
    layer(c, "z27_sk_bg", sk_bg); drift(c, t)
    for i, key in enumerate(SHKEYS):
        cx = 215 + i * 283; cy = 275 + 6 * math.sin(t * 2 + i)
        kc = pop(t, 0.5 + 0.12 * i, 0.5)
        ks = pop(t, x.at(1) + x.cues.lens[1] * (0.05 + 0.24 * i), 0.5)
        if card(c, cx, cy, 112, kc, "#FFF8E8", SHCOL[key] if ks > 0.03 else "#CFC6E8"):
            if ks > 0.03:
                shape_fill(c, key, cx, cy, 70 * ks, None, "#FFFFFF", 5, 0.08 * math.sin(t * 2 + i))
                plate_text(c, SHNAME[key], cx, cy + 172, 38, SHCOL[key], ks)
            else:
                text(c, "?", cx, cy + 28, 90 * kc, "#CFC6E8")
    plate_text(c, "Şekil Avı", W / 2, 96, 72, "#7A55C8", pop(t, 0.3))
    lift, sq = hop(t, x.at(2) + 0.5, 50, 0.5, 2)
    pamuk(c, 100, 705, 0.5, t, "happy", "wave" if t < x.at(1) else "up" if t > x.at(2) else "down", x.m, lift, sq)
    tospik(c, 1170, 705, 0.55, t, 0, flip=True)
s1 = scene(L1, f1, gaps=[0.6, 0.8, 0.5], tail=1.2, sfx=[(1, "pop")], wipe="#C084FC")

# ------------------------------------------------------------ 2) dikdortgen: oturma odasi
DX, DY, DW, DH = 180, 190, 230, 380
WX, WY, WW, WH = 760, 175, 220, 210
def r1_bg(cc): bg_room(cc, "#FFE9CF", "#FFD9B0", "#C98F54", "#9C6A36")
L2 = ["Önce dikdörtgeni bulalım.", "Bak, kapı bir dikdörtgen!", "Dikdörtgenin dört köşesi var. İki kenarı uzun, iki kenarı kısa.", "Kitap da dikdörtgen. Pencere de dikdörtgen!"]
def f2(x):
    c, t = x.c, x.t
    kz = ease_io(seg(t, x.at(1) - 0.2, x.at(1) + 1.0)) * (1 - ease_io(seg(t, x.at(3) - 0.3, x.at(3) + 0.9)))
    camera(c, 1 + 0.15 * kz, lerp(640, DX + DW / 2 + 80, kz), lerp(360, 370, kz))
    layer(c, "z27_r1", r1_bg)
    door(c, DX, DY, DW, DH); window(c, WX, WY, WW, WH); bookshelf(c, 1040, 230, 190, 330)
    pt = x.at(1) <= t < x.end(1) + 0.6
    pamuk(c, 620, 690, 0.95, t, "happy", "point_l" if pt else "down", x.m, look=(-4, 0) if pt else (0, 0))
    march(c, rect_b(DX - 8, DY - 8, DW + 16, DH + 8), SHCOL["dikdortgen"], t, pop(t, x.at(1) + 0.3, 0.4))
    L = x.cues.lens[2]
    for j, (px, py) in enumerate(((DX, DY), (DX + DW, DY), (DX + DW, DY + DH), (DX, DY + DH))):
        glow_dot(c, t, px, py, 15, "#FFD93B", pop(t, x.at(2) + L * (0.05 + 0.08 * j), 0.3), j)
    a_long = seg(t, x.at(2) + L * 0.50, x.at(2) + L * 0.55) * (1 - seg(t, x.at(2) + L * 0.74, x.at(2) + L * 0.78))
    a_short = seg(t, x.at(2) + L * 0.78, x.at(2) + L * 0.83) * (1 - seg(t, x.at(2) + L * 1.0, x.at(2) + L * 1.05))
    if a_long > 0.03:
        for ex in (DX - 8, DX + DW + 8):
            col(c, "#FF8A3D", a_long * (0.6 + 0.4 * math.sin(t * 9))); c.set_line_width(14); c.new_path(); c.move_to(ex, DY); c.line_to(ex, DY + DH); c.stroke()
    if a_short > 0.03:
        for ey in (DY - 8, DY + DH):
            col(c, "#2E9BFF", a_short * (0.6 + 0.4 * math.sin(t * 9))); c.set_line_width(14); c.new_path(); c.move_to(DX, ey); c.line_to(DX + DW, ey); c.stroke()
    march(c, rect_b(1048, 246, 32, 92, 4), SHCOL["dikdortgen"], t, pop(t, x.at(3) + 0.25, 0.4), 6)
    march(c, rect_b(WX - 16, WY - 16, WW + 32, WH + 32), SHCOL["dikdortgen"], t, pop(t, x.at(3) + x.cues.lens[3] * 0.55, 0.4))
    tagk(x, 0, "dikdortgen"); corner_card(c, x, "dikdortgen", 0)
s2 = scene(L2, f2, gaps=[0.7, 0.8, 0.9, 0.5], tail=1.6, sfx=[(0, "pop"), (1, "ding"), (3, "chime")], wipe="#2E9BFF")

# ------------------------------------------------------------ 3) oval: banyo
MXC, MYC, MRX, MRY = 440, 330, 120, 140
def r2_bg(cc): bg_tiles(cc, "#D6F4F2", "#FFFFFF", 560, "#8ED0D0")
L3 = ["Şimdi oval şekli arayalım.", "Banyodaki aynaya bak. Ayna bir oval!", "Oval, uzun ve yumuşak bir şekildir. Tıpkı yumurta gibi.", "Yumurta da oval. Sabun da oval!"]
def f3(x):
    c, t = x.c, x.t
    kz = ease_io(seg(t, x.at(1) - 0.2, x.at(1) + 1.0)) * (1 - ease_io(seg(t, x.at(3) - 0.3, x.at(3) + 0.9)))
    camera(c, 1 + 0.15 * kz, lerp(640, MXC + 60, kz), lerp(360, 370, kz))
    layer(c, "z27_r2", r2_bg)
    rrect(c, 250, 490, 380, 30, 10, "#FFFFFF", 1, "#BFD4DA", 4); rrect(c, 280, 520, 320, 130, 8, "#F6E7C8", 1, "#C9B07A", 4)
    ell(c, 440, 490, 80, 12, "#CFE8EE", 1, "#9CC2CC", 3)
    mirror(c, MXC, MYC, MRX, MRY, t)
    rrect(c, 790, 330, 360, 18, 6, "#C98F54", 1, "#8A5A2B", 3)
    ke = pop(t, x.at(3) + 0.15, 0.5); ks = pop(t, x.at(3) + x.cues.lens[3] * 0.5, 0.5)
    if ke > 0.03: egg(c, 880, 330 - 34 * ke, ke)
    if ks > 0.03: soap(c, 1020, 330 - 26 * ks, ks, t)
    pt = x.at(1) <= t < x.end(1) + 0.6
    pamuk(c, 700, 690, 0.95, t, "happy", "point_l" if pt else "down", x.m, look=(-4, 0) if pt else (0, 0))
    march(c, ell_b(MXC, MYC, MRX + 30, MRY + 30), SHCOL["oval"], t, pop(t, x.at(1) + 0.3, 0.4))
    march(c, ell_b(880, 296, 38, 48), SHCOL["oval"], t, ke if t > x.at(3) + 0.5 else 0, 6)
    march(c, ell_b(1020, 306, 56, 38), SHCOL["oval"], t, ks if t > x.at(3) + x.cues.lens[3] * 0.5 + 0.5 else 0, 6)
    tagk(x, 0, "oval"); corner_card(c, x, "oval", 0)
s3 = scene(L3, f3, gaps=[0.7, 0.8, 0.9, 0.5], tail=1.6, sfx=[(0, "pop"), (1, "ding"), (3, "chime")], wipe="#FF8A3D")

# ------------------------------------------------------------ 4) kalp: yatak odasi
HX, HY, HR = 225, 408, 80
def r3_bg(cc): bg_stars_wall(cc, "#FFD9EC", "#FFC2DD")
L4 = ["Sıra kalpte!", "Yatağımdaki yastığa bak. Yastık bir kalp!", "Kalbin üstünde iki yuvarlak, altında sivri bir uç var.", "Kalp, sevgi demek. Sana kalp gönderiyorum!"]
def f4(x):
    c, t = x.c, x.t
    kz = ease_io(seg(t, x.at(1) - 0.2, x.at(1) + 1.0)) * (1 - ease_io(seg(t, x.at(3) - 0.3, x.at(3) + 0.9)))
    camera(c, 1 + 0.2 * kz, lerp(640, HX + 170, kz), lerp(360, 380, kz))
    layer(c, "z27_r3", r3_bg)
    window(c, 990, 110, 200, 220, ("#9AD8FF", "#F4F9FF"), "#C9A6F0")
    bed(c, 100, 470, 620)
    pillow_heart(c, HX, HY + 0, HR)
    pt = x.at(1) <= t < x.end(1) + 0.6
    pamuk(c, 880, 690, 0.95, t, "laugh" if t > x.at(3) + 1.0 else "happy", "point_l" if pt else ("cheek" if t > x.at(3) else "down"), x.m, look=(-4, 0) if pt else (0, 0))
    march(c, shape_b("kalp", HX, HY, HR + 16), SHCOL["kalp"], t, pop(t, x.at(1) + 0.3, 0.4))
    L = x.cues.lens[2]
    for j, sg in enumerate((-1, 1)):
        glow_dot(c, t, HX + sg * HR * 0.5, HY - HR * 0.45, 17, "#FFD93B", pop(t, x.at(2) + L * (0.18 + 0.12 * j), 0.3), j)
    glow_dot(c, t, HX, HY + HR * 0.82, 17, "#6FE0FF", pop(t, x.at(2) + L * 0.62, 0.3), 3)
    if t > x.at(3) + 0.6:
        for i in range(7):
            u = ((t - x.at(3) - 0.6) * 0.45 + i / 7) % 1
            kit.heart(c, 880 + (i - 3) * 46 + 14 * math.sin(t * 2 + i), 520 - u * 380, (0.22 + 0.1 * (i % 3)) * math.sin(u * math.pi) ** 0.5, ("#FF6B8B", "#FF9F1C", "#B07CFF", "#FF4D7D")[i % 4])
    tagk(x, 0, "kalp"); corner_card(c, x, "kalp", 0)
s4 = scene(L4, f4, gaps=[0.6, 0.8, 0.9, 0.5], tail=1.8, sfx=[(0, "pop"), (1, "ding"), (3, "chime")], wipe="#FF4D7D")

# ------------------------------------------------------------ 5) yarim daire: mutfak
def r4_bg(cc):
    bg_room(cc, "#FFF3C4", "#FFE59A", "#E8C9A0", "#C9A070", plank=False)
    for px in range(0, W, 70):
        for py in range(0, 530, 70):
            if (px // 70 + py // 70) % 2 == 0: rrect(cc, px, py, 70, 70, 0, "#FFE9A0", 0.6)
L5 = ["Son olarak yarım daireyi bulalım.", "Karpuz dilimine bak. Bir yarım daire!", "Bir pizzayı ortadan keselim. İki tane yarım daire oldu!", "Gökkuşağı da yarım daireye benzer."]
def f5(x):
    c, t = x.c, x.t
    layer(c, "z27_r4", r4_bg)
    kr = pop(t, x.at(3) + 0.2, 0.7)
    window(c, 540, 130, 250, 190, ("#8FD0FF", "#EAF6FF"), "#FF9CC0", kr, t)
    table(c, 100, 470, 860)
    rrect(c, 190, 245, 240, 232, 30, "#C98F54", 1, "#8A5A2B", 4)
    cut = ease_io(seg(t, x.at(2) + 0.5, x.at(2) + 1.8))
    pizza(c, 310, 360, 88, cut)
    kit.plate(c, 770, 462, 0.9); kit.watermelon_slice(c, 770, 412, 0.8)
    pt = x.at(1) <= t < x.end(1) + 0.6
    pamuk(c, 1090, 700, 0.95, t, "happy", "point_l" if pt else "down", x.m, look=(-4, 0) if pt else (0, 0))
    def bowl(cc):
        cc.new_path(); cc.arc(770, 388, 90, 0, math.pi); cc.close_path()
    march(c, bowl, "#FFC400", t, pop(t, x.at(1) + 0.3, 0.4))
    tagk(x, 0, "yarim"); corner_card(c, x, "yarim", 0)
s5 = scene(L5, f5, gaps=[0.7, 0.8, 0.9, 0.5], tail=1.8, sfx=[(0, "pop"), (1, "ding"), (2, "boing"), (3, "chime")], wipe="#2EC27E")

# ------------------------------------------------------------ 6) bulmaca
def pz_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFF0C8"), (1, "#FFD9A0")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(8)
    for i in range(34):
        r_ = 8 + rng.random() * 18
        ell(cc, rng.random() * W, rng.random() * H, r_, r_, ("#FFFFFF", "#FFE0B8", "#FFC9D9")[i % 3], .5)
    rrect(cc, 100, 120, 1080, 330, 36, "#8FD1FF", 1, "#FFFFFF", 10)
    rrect(cc, 120, 140, 1040, 290, 28, "#A8DDFF")
    rrect(cc, 150, 505, 980, 170, 30, "#E8B87A", 1, "#B98450", 6)
HOLE = {"kalp": (260, 290), "dikdortgen": (500, 290), "yarim": (780, 290), "oval": (1020, 290)}
TRAY = {"yarim": (330, 594), "oval": (560, 594), "dikdortgen": (780, 594), "kalp": (990, 594)}
PZ = ["dikdortgen", "oval", "kalp", "yarim"]
L6 = ["Şimdi bir bulmaca oynayalım.", "Her şekil kendi boşluğuna gidecek.", "Dikdörtgen, buraya!", "Oval, buraya!", "Kalp, buraya!", "Yarım daire, buraya!", "Hepsi yerine oturdu. Aferin sana!"]
PR = 64
def f6(x):
    c, t = x.c, x.t
    layer(c, "z27_pz", pz_bg)
    plate_text(c, "Şekil Bulmacası", W / 2, 84, 56, "#7A55C8", pop(t, 0.3))
    for key in PZ:
        i = 2 + PZ.index(key)
        hx, hy = HOLE[key]; t0 = x.at(i) + 0.5; t1 = t0 + 0.9
        done = t >= t1
        hole(c, key, hx, hy, PR + 6, 0.0)
    for key in PZ:
        i = 2 + PZ.index(key)
        hx, hy = HOLE[key]; tx, ty = TRAY[key]; t0 = x.at(i) + 0.5; t1 = t0 + 0.9
        k = pop(t, 0.2 + 0.1 * PZ.index(key), 0.5)
        u = seg(t, t0, t1)
        if t < t0:
            if k > 0.03:
                bob = 5 * math.sin(t * 3 + i) if t > x.at(i) - 0.1 else 0
                shape_fill(c, key, tx, ty + bob, PR * k)
        elif t < t1:
            px, py = fly(u, (tx, ty), (hx, hy), 120)
            shape_fill(c, key, px, py, PR * (1 + 0.15 * math.sin(u * math.pi)), None, "#FFFFFF", 6, 0.35 * math.sin(u * math.pi * 2))
        else:
            d = t - t1; bump = 1 + 0.12 * math.sin(d * 14) * math.exp(-d * 5)
            shape_fill(c, key, hx, hy, PR * bump)
            if d < 0.9:
                for j in range(4):
                    a = j * 1.57 + d * 4
                    twinkle(c, t, hx + math.cos(a) * (PR + 34), hy + math.sin(a) * (PR + 30), 18, "#FFD93B", j)
    if t > x.at(6): confetti(c, t - x.at(6), 640, 300, seed=61)
    pamuk(c, 70, 710, 0.55, t, "laugh" if t > x.at(6) else "happy", "up" if t > x.at(6) else "down", x.m)
    tospik(c, 1210, 712, 0.55, t, 0, flip=True)
s6 = scene(L6, f6, gaps=[0.6, 0.8, 1.2, 1.2, 1.2, 1.4, 0.5], tail=1.6, sfx=[(2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "chime")], wipe="#8FD1FF")

# ------------------------------------------------------------ 7) quiz
def qz_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFF6C9"), (1, "#FFE0F0")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(33)
    for i in range(26):
        poly(cc, kit.star_pts(rng.random() * W, rng.random() * 560, 10 + rng.random() * 12, rng.random() * 3, 5, 0.5), ("#FFFFFF", "#FFD93B", "#FFB3D1")[i % 3], 0.6)
    lin(cc, 0, 600, 0, H, [(0, "#E7D2FF"), (1, "#C3A4F2")]); cc.rectangle(0, 600, W, 120); cc.fill()
L7 = ["Soru zamanı! Hangisi kalp?", "Evet! Bu bir kalp.", "Peki hangisi dikdörtgen?", "Doğru! Bu bir dikdörtgen.", "Hangisi yarım daire?", "Aferin! Bu bir yarım daire."]
QR = [(0, 1, ["oval", "kalp", "yarim"], 1, "Hangisi kalp?"), (2, 3, ["kalp", "oval", "dikdortgen"], 2, "Hangisi dikdörtgen?"), (4, 5, ["dikdortgen", "yarim", "oval"], 1, "Hangisi yarım daire?")]
def f7(x):
    c, t = x.c, x.t
    layer(c, "z27_qz", qz_bg)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QR[g]
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 385, 140, lambda i, cx, cy, r, hl: shape_fill(c, keys[i], cx, cy, 96, None, "#FFFFFF", 6), good, None, ttl, "#7A55C8", 0)
    pamuk(c, 1195, 708, 0.55, t, "happy", "up" if t > x.at(ai) else "down", x.m)
s7 = scene(L7, f7, gaps=[0.6, 2.4, 0.8, 2.4, 0.8, 2.4], tail=1.4, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#FFB3D1")

# ------------------------------------------------------------ 8) sarki
def st_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#2B1B5C"), (1, "#8A45B0")]); cc.rectangle(0, 0, W, H); cc.fill()
    lin(cc, 0, 590, 0, H, [(0, "#B5763A"), (1, "#7E4E24")]); cc.rectangle(0, 590, W, 130); cc.fill()
    col(cc, "#6A4020", 0.5); cc.set_line_width(3)
    for px in range(0, W + 100, 110): cc.move_to(px, 590); cc.line_to(px - 40, H)
    cc.stroke()
    for sg in (0, 1):
        cc.save()
        if sg: cc.translate(W, 0); cc.scale(-1, 1)
        cc.new_path(); cc.move_to(0, 0); cc.line_to(210, 0); cc.curve_to(150, 200, 250, 400, 170, 600); cc.line_to(0, 600); cc.close_path()
        lin(cc, 0, 0, 210, 0, [(0, "#9E1F3F"), (0.5, "#D63B5C"), (1, "#9E1F3F")]); cc.fill()
        col(cc, "#7A1530", 0.5); cc.set_line_width(4)
        for fx in (40, 90, 140):
            cc.new_path(); cc.move_to(fx, 0); cc.curve_to(fx - 14, 200, fx + 20, 400, fx - 6, 600); cc.stroke()
        cc.restore()
L8 = ["Haydi şekil şarkısını söyleyelim!", "Dikdörtgen, dikdörtgen, kapı gibi, kapı gibi!", "Oval, oval, ayna gibi, ayna gibi!", "Kalp, kalp, yastık gibi, yastık gibi!", "Yarım daire, yarım daire, karpuz gibi, karpuz gibi!"]
LYR = ["", "Dikdörtgen: kapı gibi!", "Oval: ayna gibi!", "Kalp: yastık gibi!", "Yarım daire: karpuz gibi!"]
DPOS = {"dikdortgen": (400, 470), "oval": (240, 470), "kalp": (880, 470), "yarim": (1040, 470)}
def f8(x):
    c, t = x.c, x.t
    layer(c, "z27_st", st_bg)
    for i in range(6):
        a = t * 0.7 + i * 1.05
        poly(c, [(640, -20), (640 + math.cos(a) * 800 - 40, 640), (640 + math.cos(a) * 800 + 40, 640)], ("#FFE066", "#7FD6FF", "#FF9CC0", "#B9F2A0")[i % 4], 0.10)
    cur = 0
    for j in range(1, 5):
        if t >= x.at(j): cur = j
    for key in SHKEYS:
        j = 1 + SHKEYS.index(key); on = cur == j
        px, py = DPOS[key]
        bob = abs(math.sin((t - x.at(j)) * 5)) * 60 if on else 4 * math.sin(t * 2 + j)
        shape_fill(c, key, px, py - bob, 74 * (1.25 if on else 1.0), None, "#FFFFFF", 6, 0.18 * math.sin(t * 6) if on else 0)
        ell(c, px, 590, 70, 12, "#000000", 0.2)
    if cur:
        plate_text(c, LYR[cur], W / 2, 120, 54, SHCOL[SHKEYS[cur - 1]], pop(t, x.at(cur), 0.4))
    arms = {0: "wave", 1: "point_l", 2: "point_l", 3: "up", 4: "up"}[cur]
    lift, sq = hop(t, x.at(cur) + 0.2, 50, 0.45, 4) if cur else (0, 0)
    pamuk(c, 640, 700, 1.1, t, "laugh" if cur else "happy", arms, x.m, lift, sq, tilt=0.06 * math.sin(t * 5))
    if cur:
        for k in range(3):
            u = (t * 0.7 + k / 3) % 1
            text(c, "♪♫"[k % 2], 560 + k * 80, 330 - 130 * u, 50, "#FFE066", "#7A4B22", 3, a=1 - u)
s8 = scene(L8, f8, gaps=[1.0, 0.8, 0.8, 0.8, 0.9], tail=2.4, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing")], wipe="#C084FC")

s9 = outro_scene(["Şekilleri bulmak çok eğlenceli.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "yaz")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
EPISODES = [("20261227_u5_yeni_sekiller", SCENES, 1280, 720, 75)]

def cover(f):
    c = f.c; x = _X(f)
    lin(c, 0, 0, 0, H, [(0, "#EFE6FF"), (1, "#FFD9EC")]); c.rectangle(0, 0, W, H); c.fill()
    rng = random.Random(5)
    for i in range(26):
        r_ = 8 + rng.random() * 22
        ell(c, rng.random() * W, 250 + rng.random() * 470, r_, r_, ("#FFFFFF", "#FFD9EC", "#D6E8FF", "#FFF2B8")[i % 4], .55)
    pamuk(c, 250, 728, 1.3, 1.0, "laugh", "up", 0.6)
    for i, key in enumerate(SHKEYS):
        px, py = (520 + i * 200, 450)
        card(c, px, py, 88, 1.0, "#FFF8E8", SHCOL[key]); shape_fill(c, key, px, py, 54, None, "#FFFFFF", 5)
        plate_text(c, SHNAME[key], px, py + 138, 26, SHCOL[key], 1.0)
COVERS = {"20261227_u5_yeni_sekiller": cover}
