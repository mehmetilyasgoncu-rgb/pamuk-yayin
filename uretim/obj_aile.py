"""30 Aralik - Ailemiz: Pamuk'un tavsan ailesi (anne, baba, nine, dede, bebek) ve aile albumu / yemek odasi / bahce nesneleri.
Baska dosyalari degistirmez. Karakterler ozgun; pamuk() ile ayni yumusak yuvarlak stil."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
import cairocffi as cairo
from ortak import *
import sinema
import kit

RB = ["#FF4D6D", "#FF9F1C", "#F5C400", "#2EC27E", "#2E9BFF", "#9B5DE5"]
NAME = {"anne": "Anne", "baba": "Baba", "nine": "Nine", "dede": "Dede", "bebek": "Bebek", "pamuk": "Pamuk"}
WCOL = {"anne": "#FF5E92", "baba": "#3F7BE0", "nine": "#9B5DE5", "dede": "#3E9A4A", "bebek": "#16AFCB", "pamuk": "#FF8A00"}

PROF = {
    "anne": dict(fur="#FFE8D8", dark="#F6CFB8", ln="#E8C0A6", ear_in="#FFB0C6", cloth="#FF7DA8", size=1.0, bw=1.0, ear=1.0),
    "baba": dict(fur="#DCE8FB", dark="#BCCDEA", ln="#AEBFDD", ear_in="#FFB8CC", cloth="#4C7DE0", size=1.1, bw=1.12, ear=1.0),
    "nine": dict(fur="#F2E9FB", dark="#D9CAEE", ln="#C7B7E1", ear_in="#F6B4D6", cloth="#A877DD", size=0.9, bw=1.0, ear=0.92),
    "dede": dict(fur="#ECE7DA", dark="#D2CAB4", ln="#C0B79E", ear_in="#F2B8B8", cloth="#5E9A55", size=0.96, bw=1.05, ear=0.96, flop=0.62),
    "bebek": dict(fur="#FFF5D6", dark="#F4E2A8", ln="#E9D49A", ear_in="#FFB8CC", cloth="#6CCFE8", size=0.52, bw=1.0, ear=0.72, head=1.22),
}
# her kisinin goreli boyu (s=1.0 iken): pamuk() cocuk boyunda
REL = {"anne": 1.0, "baba": 1.1, "nine": 0.9, "dede": 0.96, "bebek": 0.52, "pamuk": 0.72}


def tw(c, s, size):
    c.save(); c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]; c.restore(); return w


def fit_plate(c, s, x, y, size, k, color, maxw=560, bg="#FFFFFF"):
    w = tw(c, s, size)
    if w > maxw:
        size = size * maxw / w
    plate_text(c, s, x, y, size, color, k, bg)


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
    if k <= 0.03: return
    pulse = 1 + 0.05 * math.sin(t * 8)
    c.save(); c.translate(x, y); c.scale(k * pulse, k * pulse)
    ell(c, 0, 0, rx * 1.1, ry * 1.1, "#FFF3A0", 0.13)
    c.save(); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 6.2832); c.restore()
    col(c, color, 0.95); c.set_line_width(lw); c.set_dash([14, 9], t * 22); c.stroke(); c.set_dash([])
    c.restore()


def rpath(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def _bow(c, x, y, s, color, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for sx in (-1, 1):
        c.save(); c.rotate(sx * 0.42); ball(c, sx * 20, 0, 21, 14, color, mixc(color, "#FFFFFF", 0.4), mixc(color, "#7A1E4A", 0.25), mixc(color, "#7A1E4A", 0.35), 2.5); c.restore()
    ball(c, 0, 0, 9, 9, mixc(color, "#FFFFFF", 0.1), mixc(color, "#FFFFFF", 0.5), mixc(color, "#7A1E4A", 0.3), mixc(color, "#7A1E4A", 0.35), 2.5)
    c.restore()


# ------------------------------------------------------------------ aile uyeleri
def aile(c, who, x, y, s=1.0, t=0.0, mood="happy", arms="down", mouth=0.0, lift=0.0, squash=0.0,
         walk=None, look=(0, 0), tilt=0.0, shade=True, ph=0.0, paci=True):
    """ayaklar (x,y). Boy ~ 366*s*boyut. arms: down|wave|up|hold|point_r|point_l|cheek|belly|eyes"""
    p = PROF[who]; S = s * p["size"]; bw = p["bw"]; hs = p.get("head", 1.0)
    F, D, LNc, cl = p["fur"], p["dark"], p["ln"], p["cloth"]
    tt = t + ph
    c.save(); c.translate(x, y)
    if shade:
        sinema.shadow(c, 0, 0, 92 * S * bw * (1 - min(0.45, lift / 300)), 0.22)
    breathe = 0.012 * math.sin(tt * 2.4)
    c.translate(0, -lift); c.scale(S * (1 + squash), S * (1 - squash + breathe)); c.rotate(tilt)
    bob = 0.0 if walk is None else abs(math.sin(walk)) * 10
    c.translate(0, -bob)
    ball(c, -62 * bw, -52, 24, 24, F, dark=D, line=LNc)                      # kuyruk
    droop = {"sad": 0.95, "sleepy": 0.55, "sleep": 0.8}.get(mood, 0.0)
    eb = -184 - 48 * hs; el = p["ear"]
    for sx in (-1, 1):                                                        # kulaklar
        c.save(); c.translate(sx * 32 * hs, eb)
        ang = sx * (0.12 + 0.05 * math.sin(tt * 2.2 + sx * 1.3) + droop) + (0.04 * math.sin(walk) if walk else 0)
        if sx < 0: ang -= p.get("flop", 0.0)
        if mood == "surprise": ang = sx * 0.02
        c.rotate(ang)
        ball(c, 0, -60 * el, 23, 74 * el, F, dark=D, line=LNc)
        ball(c, 0, -54 * el, 11.5, 54 * el, p["ear_in"], mixc(p["ear_in"], "#FFFFFF", 0.4), mixc(p["ear_in"], "#C04070", 0.2))
        c.restore()
    for sx in (-1, 1):                                                        # ayaklar
        dx = 0; up = 0
        if walk is not None:
            phs = walk + (0 if sx < 0 else math.pi); dx = math.sin(phs) * 16; up = max(0, math.cos(phs)) * 18
        ball(c, sx * 36 * bw + dx, -10 - up + bob, 36, 19, F, dark=D, line=LNc)
        ell(c, sx * 38 * bw + dx, -8 - up + bob, 17, 9, "#FFC6D8")
    # govde
    ball(c, 0, -84, 66 * bw, 76, F, dark=D, line=LNc)
    c.save(); c.new_path(); c.save(); c.translate(0, -84); c.scale(66 * bw, 76); c.arc(0, 0, 1, 0, 6.29); c.restore(); c.clip()
    if who == "anne":                                                         # elbise
        col(c, cl); c.rectangle(-90, -104, 180, 110); c.fill()
        col(c, mixc(cl, "#FFFFFF", 0.35)); c.rectangle(-90, -104, 180, 10); c.fill()
        for i in range(-3, 4):
            ell(c, i * 22, -14, 14, 10, mixc(cl, "#FFFFFF", 0.55))
        for dx_, dy_ in ((-34, -66), (10, -78), (36, -54), (-12, -44), (30, -24), (-40, -28)):
            ell(c, dx_, dy_, 5.5, 5.5, "#FFFFFF", 0.85)
        col(c, "#FFFFFF"); c.rectangle(-90, -66, 0, 0); c.fill()
    elif who == "baba":                                                       # gomlek
        col(c, cl); c.rectangle(-100, -134, 200, 160); c.fill()
        col(c, mixc(cl, "#FFFFFF", 0.25)); c.rectangle(-8, -134, 16, 160); c.fill()
        for by in (-100, -72, -44):
            ell(c, 0, by, 5.5, 5.5, "#FFFFFF")
        for sx in (-1, 1):
            poly(c, [(sx * 6, -134), (sx * 34, -134), (sx * 8, -112)], "#FFFFFF", 1, mixc(cl, "#000000", 0.2), 2)
        col(c, mixc(cl, "#000000", 0.12)); c.rectangle(-100, -34, 200, 10); c.fill()
    elif who == "nine":                                                       # hirka
        col(c, cl); c.rectangle(-100, -134, 200, 160); c.fill()
        col(c, "#FFF6FC"); c.rectangle(-17, -134, 34, 160); c.fill()
        col(c, mixc(cl, "#000000", 0.18)); c.set_line_width(3)
        c.move_to(-17, -134); c.line_to(-17, 20); c.move_to(17, -134); c.line_to(17, 20); c.stroke()
        for by in (-96, -66, -36):
            ell(c, 0, by, 5.5, 5.5, "#FFC928", 1, "#C98F10", 1.5)
        ell(c, -42, -100, 10, 10, "#FF7FB0", 1, "#FFFFFF", 2.5); ell(c, -42, -100, 3.5, 3.5, "#FFE066")
    elif who == "dede":                                                       # yelek
        col(c, "#FFF6E0"); c.rectangle(-100, -134, 200, 160); c.fill()
        col(c, cl); c.rectangle(-100, -134, 200, 160); c.fill()
        poly(c, [(-26, -136), (26, -136), (0, -90)], "#FFF6E0", 1, mixc(cl, "#000000", 0.2), 2.5)
        for by in (-78, -52, -26):
            ell(c, 0, by, 5, 5, "#E8C46A", 1, "#9A7A20", 1.5)
        col(c, mixc(cl, "#000000", 0.15)); c.set_line_width(3); c.move_to(0, -90); c.line_to(0, 20); c.stroke()
    else:                                                                     # bebek tulumu
        col(c, cl); c.rectangle(-90, -130, 180, 150); c.fill()
        col(c, mixc(cl, "#FFFFFF", 0.4)); c.rectangle(-90, -130, 180, 12); c.fill()
        kit.star(c, 0, -74, 24, "#FFE066", 0.1, "#FFFFFF", 3)
    c.restore()
    # kollar
    def arm(sx, ang, ln=40):
        c.save(); c.translate(sx * 52 * bw, -122); c.rotate(ang)
        ball(c, 0, ln * 0.55, 17, ln * 0.78, F, dark=D, line=LNc)
        ball(c, 0, ln * 0.2, 18.5, ln * 0.34, cl, mixc(cl, "#FFFFFF", 0.35), mixc(cl, "#000000", 0.15))
        c.restore()
    sw = math.sin(walk) * 0.5 if walk is not None else 0.05 * math.sin(tt * 2.4)
    L = {"down": (0.30 + sw, -0.30 + sw), "up": (2.55 + 0.15 * math.sin(tt * 8), -2.55 - 0.15 * math.sin(tt * 8)),
         "wave": (0.30, -2.45 + 0.35 * math.sin(tt * 9)), "hold": (-0.75, 0.75), "point_r": (0.30, -1.55),
         "point_l": (1.55, -0.30), "cheek": (-2.35, 2.35), "belly": (-0.95, 0.95), "eyes": (-2.65, 2.65)}
    back_arms = arms not in ("hold", "cheek", "belly", "eyes")
    la, ra = L[arms]
    if back_arms:
        arm(-1, la); arm(1, ra)
    if who == "baba":                                                          # papyon
        for sx in (-1, 1):
            c.save(); c.translate(0, -126); c.rotate(sx * 0.3)
            ball(c, sx * 17, 0, 18, 12, "#E8283C", "#FF7A88", "#A8142A", "#7A0E1E", 2); c.restore()
        ball(c, 0, -126, 8, 8, "#C81E34", "#FF7A88", "#7A0E1E")
    # bas
    c.save(); c.translate(0, -184); c.scale(hs, hs)
    c.rotate({"sad": 0.0, "think": 0.12}.get(mood, 0.025 * math.sin(tt * 1.3)))
    ball(c, 0, 0, 76, 66, F, dark=D, line=LNc)
    if who == "bebek":
        curve(c, [(-4, -64), (-10, -84), (8, -92), (14, -78)], mixc(F, "#B8862A", 0.55), 5)
        curve(c, [(4, -64), (10, -80), (22, -80), (22, -70)], mixc(F, "#B8862A", 0.55), 4)
    elif who == "baba":
        for dx, dy, r in ((-14, -62, 13), (4, -70, 16), (20, -62, 12)):
            ball(c, dx, dy, r, r, "#6B4A36", "#A07858", "#4A3020")
    else:
        for dx, dy, r in ((-10, -62, 13), (6, -68, 15), (18, -60, 11)):
            ball(c, dx, dy, r, r, F, dark=D)
    if who == "nine":                                                          # topuz
        ball(c, 0, -76, 25, 21, "#FFFFFF", "#FFFFFF", "#D8CCEE", LNc, 2.5)
        ell(c, 14, -80, 6, 6, "#FF8FB1", 1, "#FFFFFF", 2)
    if who == "anne":                                                          # fiyonk
        _bow(c, -50, -52, 1.0, "#FF5E92", -0.3)
    for sx in (-1, 1):
        ell(c, sx * 49, 20, 17, 11, "#FF9DBA", 0.6)
    blink = (tt + 0.4) % 3.4 < 0.12
    lx, ly = look
    if mood == "think": lx, ly = 4, -5
    if mood == "sad": ly = 3
    for sx in (-1, 1):
        sinema._eye(c, sx * 28, -6, mood, blink, lx, ly)
    if who == "nine":                                                          # gozluk
        for sx in (-1, 1):
            c.new_path(); c.arc(sx * 28, -6, 22, 0, 6.29); col(c, "#FFFFFF", 0.22); c.fill_preserve()
            col(c, "#7A4FA0"); c.set_line_width(3.6); c.stroke()
            curve(c, [(sx * 49, -8), (sx * 58, -10), (sx * 66, -12), (sx * 74, -10)], "#7A4FA0", 3)
        curve(c, [(-7, -9), (-3, -13), (3, -13), (7, -9)], "#7A4FA0", 3.4)
    if who == "dede":                                                          # kalin kaslar
        for sx in (-1, 1):
            curve(c, [(sx * 44, -26), (sx * 36, -33), (sx * 24, -33), (sx * 14, -27)], "#BDB6A0", 7.5)
    elif mood == "sad":
        for sx in (-1, 1): curve(c, [(sx * 42, -24), (sx * 34, -28), (sx * 24, -33), (sx * 16, -36)], sinema.INK, 4)
    elif mood == "surprise":
        for sx in (-1, 1): curve(c, [(sx * 42, -34), (sx * 34, -42), (sx * 22, -42), (sx * 16, -36)], sinema.INK, 4)
    ball(c, 0, 13, 10, 7, "#FF6F9C", "#FFB0C8", "#E4517F")
    pac = (who == "bebek" and paci and mouth < 0.05)
    my = 6 if who == "dede" else 0
    if pac:
        ell(c, 0, 33, 19, 13, "#FF8FB1", 1, "#FFFFFF", 3); ell(c, 0, 33, 8, 6, "#FFFFFF", 0.9)
        ell(c, 0, 48, 9, 9, "#FF8FB1", 0.0, "#FF8FB1", 4)
    elif mouth > 0.05 or mood == "surprise" or mood == "laugh":
        op = mouth if mood != "surprise" else max(0.55, mouth)
        if mood == "laugh": op = max(0.75, mouth)
        rx, ry = 13 + 5 * op, 4 + 15 * op
        ell(c, 0, 26 + my + ry * 0.5, rx, ry, "#8E2F52")
        ell(c, 0, 26 + my + ry * 0.95, rx * 0.62, ry * 0.45, "#FF7C9E")
        if op > 0.3 and who != "bebek": rrect(c, -7, 26 + my + ry * 0.5 - ry, 14, 8, 3, "#FFFFFF")
    elif mood in ("sad", "angry"):
        curve(c, [(-14, 37 + my), (-7, 27 + my), (7, 27 + my), (14, 37 + my)], sinema.INK, 4)
    else:
        curve(c, [(0, 20 + my), (-2, 36 + my), (-16, 36 + my), (-20, 26 + my)], sinema.INK, 4)
        curve(c, [(0, 20 + my), (2, 36 + my), (16, 36 + my), (20, 26 + my)], sinema.INK, 4)
    if who == "dede":                                                          # biyik
        for sx in (-1, 1):
            c.save(); c.translate(sx * 15, 24); c.rotate(-sx * 0.28)
            ell(c, 0, 0, 21, 10, "#F8F5EE", 1, "#CFC8B2", 2.5); c.restore()
    if who != "bebek":
        for sx in (-1, 1):
            for dy, ey in ((14, 8), (22, 24)):
                curve(c, [(sx * 46, dy), (sx * 62, dy), (sx * 76, ey), (sx * 88, ey)], "#A79FC4", 2.2, 0.8)
    if mood == "sad":
        k = (tt * 0.8) % 1
        kit.raindrop(c, -38, 14 + 42 * k, 0.55, "#6FC0FF", 1 - k * 0.5)
    c.restore()
    if who == "dede":                                                          # baston
        curve(c, [(72 * bw, 4), (72 * bw, -60), (72 * bw, -98), (72 * bw, -112)], "#9A6A3A", 9)
        curve(c, [(72 * bw, -112), (72 * bw, -134), (52 * bw, -140), (46 * bw, -120)], "#9A6A3A", 9)
    if not back_arms:
        arm(-1, la, 42); arm(1, ra, 42)
    c.restore()


def kisi(c, who, x, y, s=1.0, t=0.0, mood="happy", arms="down", mouth=0.0, lift=0.0, squash=0.0, walk=None, look=(0, 0), tilt=0.0, shade=True, ph=0.0):
    """tek giris noktasi: 'pamuk' dahil; s=1.0 anne boyu. Hepsi ayni goreli olcekte."""
    if who == "pamuk":
        sinema.pamuk(c, x, y, s * REL["pamuk"] * 1.0, t, mood, arms, mouth, lift, squash, walk, look, None, tilt, shade)
    else:
        aile(c, who, x, y, s, t, mood, arms, mouth, lift, squash, walk, look, tilt, shade, ph)


def boy(who, s):
    """ayaktan kulak ucuna yaklasik piksel boyu"""
    if who == "pamuk": return 366 * s * REL["pamuk"]
    return (366 if who != "bebek" else 335) * s * PROF[who]["size"]


# ------------------------------------------------------------------ fotograf cercevesi ve arka planlar
def bg_sticker(c, kind, w, h, t):
    """foto ici arka plan (koordinat: sol ust 0,0)"""
    if kind == "anne":
        lin(c, 0, 0, 0, h, [(0, "#FFD9E8"), (1, "#FFF3F8")]); c.rectangle(0, 0, w, h); c.fill()
        for i, (hx, hy, hs_) in enumerate(((60, 80, 0.42), (w - 62, 120, 0.34), (w - 100, h * 0.62, 0.3), (84, h * 0.6, 0.26))):
            kit.heart(c, hx, hy + 5 * math.sin(t * 2 + i), hs_, mixc("#FF8FB1", "#FFFFFF", 0.35))
        rrect(c, 0, h - 54, w, 54, 0, "#FFC2D8")
    elif kind == "baba":
        lin(c, 0, 0, 0, h, [(0, "#A9D8FF"), (1, "#E6F5FF")]); c.rectangle(0, 0, w, h); c.fill()
        kit.cloud(c, 90, 70, 0.55, 0.95); kit.cloud(c, w - 80, 100, 0.45, 0.9)
        c.new_path(); c.move_to(-5, h)
        for px in range(-5, int(w) + 15, 10):
            c.line_to(px, h - 70 + 14 * math.sin(px * 0.02 + 0.6))
        c.line_to(w + 5, h); c.close_path(); lin(c, 0, h - 90, 0, h, [(0, "#9BE475"), (1, "#5CBF55")]); c.fill()
        bx, by = w - 70, h - 62                                              # plaj topu
        ell(c, bx, by, 34, 34, "#FFFFFF", 1, "#E0E0F0", 2)
        for k in range(3):
            c.new_path(); c.move_to(bx, by); c.arc(bx, by, 34, -1.57 + k * 2.09, -1.57 + k * 2.09 + 1.05); c.close_path()
            col(c, ("#FF4D6D", "#2E9BFF", "#FFC928")[k]); c.fill()
    elif kind == "nine":
        lin(c, 0, 0, 0, h, [(0, "#EBDFFF"), (1, "#FFF1FA")]); c.rectangle(0, 0, w, h); c.fill()
        rrect(c, 0, h - 120, w, 120, 0, "#D9C2F2")
        rrect(c, 24, h - 150, w - 48, 34, 10, "#F7E3C2", 1, "#C9A56A", 3)       # tezgah
        ell(c, w - 98, h - 156, 56, 12, "#FFFFFF", 1, "#D9CFEA", 3)             # tabak
        for i, dx in enumerate((-30, 6, 38)):
            kit.cookie(c, w - 98 + dx, h - 170 - (6 if i == 1 else 0), 0.20)
        ell(c, 70, h - 176, 24, 24, "#FF8FB1", 1, "#FFFFFF", 3)                 # yun yumagi
        curve(c, [(52, h - 186), (70, h - 200), (88, h - 186), (86, h - 168)], "#FFFFFF", 2.5, 0.8)
        curve(c, [(50, h - 170), (70, h - 160), (90, h - 172), (60, h - 188)], "#FFFFFF", 2.5, 0.8)
    elif kind == "dede":
        lin(c, 0, 0, 0, h, [(0, "#FFE9C7"), (1, "#FFF6E6")]); c.rectangle(0, 0, w, h); c.fill()
        rrect(c, 18, 26, w - 36, h * 0.52, 8, "#C9965A", 1, "#8A5E2C", 3)       # kitaplik
        for r_ in range(2):
            by0 = 26 + 12 + r_ * (h * 0.26)
            xx = 32
            cols_ = ["#FF6B8B", "#2E9BFF", "#2EC27E", "#FFC928", "#9B5DE5", "#FF9F1C"]
            for j in range(9):
                bwid = 20 + (j * 7) % 11; bh = 62 - (j * 5) % 14
                rrect(c, xx, by0 + (66 - bh), bwid, bh, 4, cols_[(j + r_) % 6], 1, "#00000022", 1.5); xx += bwid + 4
                if xx > w - 56: break
            rrect(c, 20, by0 + 68, w - 40, 7, 3, "#8A5E2C")
        rrect(c, 0, h - 52, w, 52, 0, "#E6C28F")
    elif kind == "bebek":
        lin(c, 0, 0, 0, h, [(0, "#FFF2B8"), (1, "#FFFBE6")]); c.rectangle(0, 0, w, h); c.fill()
        curve(c, [(w / 2, 0), (w / 2, 36), (w / 2, 50), (w / 2, 60)], "#C9B27A", 3)
        for i, (dx, dy, cl_) in enumerate(((-70, 90, "#FF7FA8"), (0, 120, "#7FD3F7"), (70, 90, "#9BE475"))):
            curve(c, [(w / 2, 56), (w / 2 + dx * 0.5, 70), (w / 2 + dx, 80), (w / 2 + dx, dy - 20)], "#C9B27A", 2.5)
            kit.star(c, w / 2 + dx, dy + 3 * math.sin(t * 2 + i), 20, cl_, t * 0.5 + i, "#FFFFFF", 3)
        rrect(c, 0, h - 54, w, 54, 0, "#FFE18A")
        for i, (bx, cl_) in enumerate(((34, "#FF7FA8"), (86, "#7FD3F7"), (w - 100, "#9BE475"))):
            rrect(c, bx, h - 82 + (0 if i != 1 else -4), 44, 44, 6, cl_, 1, "#FFFFFF", 3)
    else:  # pamuk
        lin(c, 0, 0, 0, h, [(0, "#BFEAFF"), (1, "#EAFBFF")]); c.rectangle(0, 0, w, h); c.fill()
        kit.cloud(c, w - 90, 80, 0.5, 0.95)
        c.new_path(); c.move_to(-5, h)
        for px in range(-5, int(w) + 15, 10):
            c.line_to(px, h - 64 + 12 * math.sin(px * 0.025 + 1.2))
        c.line_to(w + 5, h); c.close_path(); lin(c, 0, h - 80, 0, h, [(0, "#A6EC83"), (1, "#5CC055")]); c.fill()
        sinema.flowers(c, t, ((46, h - 30, "#FF6B8B"), (w - 50, h - 24, "#FFFFFF"), (w - 120, h - 34, "#C084FC"), (110, h - 22, "#FFD93B")), 0.9)
        sinema.butterfly(c, t, 90, 120, "#FF8FC0", 0.3, 20, 14, 0.8)


def foto(c, cx, cy, w, h, who, t, k=1.0, mouth=0.0, mood="happy", arms="down", s=None, lift=0.0, sq=0.0, glow=0.0, frame="#C99A56"):
    """cerceveli portre; (cx,cy)=merkez; k=pop olcegi"""
    if k <= 0.03: return
    c.save(); c.translate(cx, cy); c.scale(k, k)
    if glow > 0.02:
        ell(c, 0, 0, w * 0.66, h * 0.66, "#FFF3A0", 0.38 * glow)
    rrect(c, -w / 2 - 11, -h / 2 - 3, w + 26, h + 26, 22, "#000000", 0.16)
    rrect(c, -w / 2 - 15, -h / 2 - 15, w + 30, h + 30, 22, frame, 1, mixc(frame, "#000000", 0.4), 4)
    rrect(c, -w / 2 - 9, -h / 2 - 9, w + 18, h + 18, 16, mixc(frame, "#FFFFFF", 0.35))
    c.save(); c.new_path(); rpath(c, -w / 2, -h / 2, w, h, 10); c.clip()
    c.save(); c.translate(-w / 2, -h / 2); bg_sticker(c, who, w, h, t); c.restore()
    if s is None:
        s = (h * 0.8) / (366.0 * REL[who])
    kisi(c, who, 0, h / 2 - 22 - lift * 0, s, t, mood, arms, mouth, lift, sq, None, (0, 0), 0.0, False)
    c.restore()
    c.restore()


def soru_notu(c, cx, cy, size, k=1.0, rot=0.08, color="#FFE066", t=0.0):
    """sari yapiskan not: ortasinda '?'"""
    if k <= 0.03: return
    c.save(); c.translate(cx, cy); c.rotate(rot + 0.03 * math.sin(t * 3)); c.scale(k, k)
    rrect(c, -size / 2 + 6, -size / 2 + 10, size, size, 14, "#000000", 0.18)
    rrect(c, -size / 2, -size / 2, size, size, 14, color, 1, mixc(color, "#B88A00", 0.5), 4)
    poly(c, [(size / 2 - 40, size / 2), (size / 2, size / 2 - 40), (size / 2, size / 2)], mixc(color, "#B88A00", 0.25))
    text(c, "?", 0, size * 0.28, size * 0.9, "#E0457B", "#FFFFFF", 6)
    c.restore()


def etiket(c, cx, cy, s_, k, color, size=44, w=None):
    """isim seridi"""
    if k <= 0.03: return
    ww = w or (tw(c, s_, size) + 70)
    c.save(); c.translate(cx, cy); c.scale(k, k)
    rrect(c, -ww / 2 + 4, -size * 0.7 + 8, ww, size * 1.3, size * 0.5, "#000000", 0.16)
    rrect(c, -ww / 2, -size * 0.7, ww, size * 1.3, size * 0.5, color, 1, "#FFFFFF", 5)
    text(c, s_, 0, size * 0.3, size, "#FFFFFF")
    c.restore()


# ------------------------------------------------------------------ albüm
def bg_masa(cc):
    """sicak ahsap masa ustu, yumusak isik"""
    lin(cc, 0, 0, 0, H, [(0, "#FFE9D2"), (0.45, "#FFD9B8"), (1, "#F3BE8E")]); cc.rectangle(0, 0, W, H); cc.fill()
    for i in range(7):
        yy = 90 + i * 100
        col(cc, "#C98E56", 0.12); cc.rectangle(0, yy, W, 5); cc.fill()
    r = random.Random(11)
    for i in range(24):
        ell(cc, r.random() * W, r.random() * H, 5 + r.random() * 10, 5 + r.random() * 10, "#FFFFFF", 0.22)


def kitap_acik(c, cx, cy, w, h, k=1.0, cover="#E0457B"):
    """acik albüm: (cx,cy) merkez; sol/sag sayfa. Sayfalarin merkezleri: cx -/+ w/4"""
    if k <= 0.03: return
    c.save(); c.translate(cx, cy); c.scale(k, k)
    rrect(c, -w / 2 - 6, -h / 2 + 8, w + 28, h + 14, 26, "#000000", 0.18)
    rrect(c, -w / 2 - 20, -h / 2 - 16, w + 40, h + 36, 26, cover, 1, mixc(cover, "#000000", 0.35), 5)
    rrect(c, -w / 2 - 4, -h / 2 - 2, w / 2 + 2, h + 4, 12, "#FFF8EA", 1, "#E8D9B8", 3)
    rrect(c, 2, -h / 2 - 2, w / 2 + 2, h + 4, 12, "#FFF8EA", 1, "#E8D9B8", 3)
    lin(c, -26, 0, 26, 0, [(0, "#E8D2A8"), (0.5, "#D2B785"), (1, "#E8D2A8")]); c.rectangle(-22, -h / 2 - 2, 44, h + 4); c.fill()
    for i in range(6):
        col(c, "#C9B58A", 0.5); c.rectangle(-w / 2 + 14, -h / 2 + 30 + i * 74, 3, 4); c.fill()
    c.restore()


def sayfa_cevir(c, cx, cy, w, h, u, cover="#E0457B"):
    """sag sayfa merkezde (spine) etrafinda donerek sola gecer; u 0..1"""
    if u <= 0.001 or u >= 0.999: return
    a = math.cos(u * math.pi)                 # 1 -> -1
    c.save(); c.translate(cx, cy)
    x0 = 0.0; wid = (w / 2) * abs(a)
    xs = x0 if a >= 0 else x0 - wid
    side_col = "#FFF8EA" if a >= 0 else "#FFEFD2"
    rrect(c, xs, -h / 2 - 2, wid, h + 4, 8, side_col, 1, "#E2D2AE", 2.5)
    col(c, "#000000", 0.10 * (1 - abs(a))); c.rectangle(xs, -h / 2 - 2, wid, h + 4); c.fill()
    c.restore()


def album_kapak(c, cx, cy, w, h, k, t, title="Ailemiz"):
    if k <= 0.03: return
    c.save(); c.translate(cx, cy); c.scale(k, k)
    rrect(c, -w / 2 + 8, -h / 2 + 12, w, h, 28, "#000000", 0.2)
    rrect(c, -w / 2, -h / 2, w, h, 28, "#E0457B", 1, "#9E2656", 6)
    rrect(c, -w / 2 + 22, -h / 2 + 22, w - 44, h - 44, 18, "#FF7DA8", 0.55, "#FFFFFF", 4)
    rrect(c, -w / 2 + 6, -h / 2, 40, h, 14, "#B72F63")
    text(c, title, 20, -h * 0.06, 96, "#FFFFFF", "#9E2656", 7)
    kit.heart(c, 20, h * 0.2, 0.9 + 0.06 * math.sin(t * 5), "#FFE066")
    c.restore()


# ------------------------------------------------------------------ arka planlar: yemek odasi, salon, bahce
def bg_yemek(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFE4C4"), (1, "#FFD2A6")]); cc.rectangle(0, 0, W, H); cc.fill()
    col(cc, "#FFC99A", 0.55)
    for i in range(0, W, 64):
        cc.rectangle(i, 0, 28, 470); cc.fill()
    rrect(cc, 0, 440, W, 50, 0, "#F5E6CC")
    lin(cc, 0, 470, 0, H, [(0, "#D49A5E"), (1, "#B9783E")]); cc.rectangle(0, 470, W, H - 470); cc.fill()
    for i in range(9):
        col(cc, "#9A6330", 0.25); cc.rectangle(0, 480 + i * 30, W, 3); cc.fill()
    rrect(cc, 450, 70, 380, 250, 18, "#8CD3FF", 1, "#FFFFFF", 12)                      # pencere
    ell(cc, 640, 360, 190, 45, "#B9E889", 1)
    kit.cloud(cc, 560, 150, 0.6, 0.95); kit.cloud(cc, 740, 210, 0.5, 0.9)
    col(cc, "#FFFFFF"); cc.set_line_width(8); cc.move_to(640, 70); cc.line_to(640, 320); cc.move_to(450, 195); cc.line_to(830, 195); cc.stroke()
    for sx in (-1, 1):                                                                  # perde
        cx0 = 640 + sx * 215
        cc.new_path(); cc.move_to(cx0 - sx * 20, 58); cc.curve_to(cx0 + sx * 70, 140, cx0 - sx * 10, 240, cx0 + sx * 40, 345)
        cc.line_to(cx0 - sx * 100, 345); cc.curve_to(cx0 - sx * 70, 230, cx0 - sx * 120, 130, cx0 - sx * 100, 58); cc.close_path()
        col(cc, "#FF9FB8"); cc.fill()
    for (fx, fy, fw, fh, cl_) in ((70, 110, 170, 130, "#FFD36B"), (1040, 100, 170, 130, "#B6E3A0")):  # tablolar
        rrect(cc, fx, fy, fw, fh, 10, "#C99A56", 1, "#8A5E2C", 4)
        rrect(cc, fx + 12, fy + 12, fw - 24, fh - 24, 6, cl_)
        kit.heart(cc, fx + fw / 2, fy + fh / 2 + 4, 0.5, "#FF6B8B")



def masa_on(c, t, yy=498, items=None):
    """masa ortusu ve uzerindeki kaseler; karakterlerden SONRA cizilir"""
    rrect(c, 24, yy - 6, 1232, 40, 20, "#FFF4DA", 1, "#E3C58E", 4)
    lin(c, 0, yy + 20, 0, H, [(0, "#FFFFFF"), (1, "#FFE6EE")]); c.rectangle(24, yy + 20, 1232, H - yy - 20); c.fill()
    col(c, "#FF9FB8", 0.55)
    for i in range(0, 1232, 56):
        c.rectangle(24 + i, yy + 22, 28, H); c.fill()
    for i in range(0, H - yy, 56):
        col(c, "#FF9FB8", 0.4); c.rectangle(24, yy + 22 + i, 1232, 28); c.fill()
    for sx in (24, 1256 - 6):
        rrect(c, sx, yy - 6, 6, H, 3, "#E3C58E")


def kase(c, x, y, t, steam=True, color="#FFB347", scale=1.0, ph=0.0):
    c.save(); c.translate(x, y); c.scale(scale, scale)
    ell(c, 0, 0, 56, 15, "#FFFFFF", 1, "#D9CFEA", 3)
    ell(c, 0, -4, 44, 11, "#E8E0F5")
    ell(c, 0, -5, 40, 9, color)
    if steam:
        for i, dx in enumerate((-16, 4, 22)):
            u = (t * 0.6 + i * 0.33 + ph) % 1
            curve(c, [(dx, -14), (dx - 8, -30 - 30 * u), (dx + 8, -44 - 40 * u), (dx, -58 - 50 * u)], "#FFFFFF", 4, 0.75 * (1 - u))
    c.restore()


def bebek_sandalye(c, x, y, s=1.0):
    """mama sandalyesi arkalik (bebegin arkasinda); y = oturak"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -62, -150, 124, 160, 24, "#FFD166", 1, "#C99A2A", 4)
    rrect(c, -54, -140, 108, 80, 18, "#FFE59A")
    for sx in (-1, 1):
        rrect(c, sx * 56 - 6, 0, 12, 120, 6, "#C99A2A")
    c.restore()


def bg_salon(cc):
    lin(cc, 0, 0, 0, 470, [(0, "#E7F1FF"), (1, "#F8F2FF")]); cc.rectangle(0, 0, W, 470); cc.fill()
    r = random.Random(5)
    for i in range(26):
        ell(cc, r.random() * W, r.random() * 440, 14 + r.random() * 20, 14 + r.random() * 20, "#FFFFFF", 0.35)
    lin(cc, 0, 470, 0, H, [(0, "#F4D8A8"), (1, "#E3B77A")]); cc.rectangle(0, 470, W, H - 470); cc.fill()
    for i in range(8):
        col(cc, "#B88650", 0.2); cc.rectangle(0, 485 + i * 32, W, 3); cc.fill()
    rrect(cc, 0, 456, W, 20, 0, "#FFFFFF")


def bg_bahce(cc):
    lin(cc, 0, 0, 0, 430, [(0, "#6FC4FF"), (1, "#E8F7FF")]); cc.rectangle(0, 0, W, 430); cc.fill()
    kit.cloud(cc, 200, 110, 0.9, 0.95); kit.cloud(cc, 980, 80, 0.75, 0.9)
    cc.new_path(); cc.move_to(-10, H + 10)
    for px in range(-10, W + 30, 12):
        cc.line_to(px, 400 + 24 * math.sin(px * 0.006 + 0.6))
    cc.line_to(W + 10, H + 10); cc.close_path(); lin(cc, 0, 380, 0, H, [(0, "#A6E87E"), (1, "#5CBF55")]); cc.fill()
    kit.house(cc, 640, 430, 1.05, "#FFD08A", "#E8553D")
    kit.tree(cc, 150, 470, 1.0) if hasattr(kit, "tree") else None
    kit.tree(cc, 1130, 470, 1.0) if hasattr(kit, "tree") else None
    rng = random.Random(8)
    for i in range(22):
        sinema._tufts(cc, 20 + i, 500, 710, 1, "#2F8F3A")



FOTO_S = {"anne": 0.80, "baba": 0.72, "nine": 0.90, "dede": 0.86, "bebek": 1.5, "pamuk": 1.08}


def fincan(c, x, y, s, t, k=1.0, ph=0.0):
    """buharli cay bardagi"""
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    ell(c, 0, 26, 42, 11, "#FFFFFF", 1, "#D9CFEA", 3)
    rrect(c, -30, -22, 60, 46, 14, "#FFFFFF", 1, "#D9CFEA", 3)
    ell(c, 0, -22, 30, 8, "#C8741F", 1, "#D9CFEA", 3)
    c.new_path(); c.arc(32, 0, 15, -1.2, 1.2); col(c, "#D9CFEA"); c.set_line_width(7); c.stroke()
    for i, dx in enumerate((-10, 6)):
        u = (t * 0.7 + i * 0.5 + ph) % 1
        curve(c, [(dx, -30), (dx - 7, -44 - 20 * u), (dx + 7, -58 - 24 * u), (dx, -72 - 30 * u)], "#FFFFFF", 4, 0.8 * (1 - u))
    c.restore()


def grup_foto(c, cx, cy, w, h, order, xs, s, t, k=1.0, mouth_pamuk=0.0, st=None, ghost=None, skip=(), bgkind="pamuk"):
    """genis aile fotografi. order: kisiler (soldan saga), xs: merkezden x kaymalari, st: {kisi: dict(lift, sq, arms, mood)},
    ghost: (kisi, x_kaymasi, olcek) kesikli bos yer"""
    if k <= 0.03: return
    st = st or {}
    c.save(); c.translate(cx, cy); c.scale(k, k)
    rrect(c, -w / 2 - 9, -h / 2 + 2, w + 28, h + 24, 24, "#000000", 0.16)
    rrect(c, -w / 2 - 16, -h / 2 - 16, w + 32, h + 32, 24, "#C99A56", 1, "#6A431A", 4)
    rrect(c, -w / 2 - 9, -h / 2 - 9, w + 18, h + 18, 17, "#E5BD7E")
    c.save(); c.new_path(); rpath(c, -w / 2, -h / 2, w, h, 10); c.clip()
    c.save(); c.translate(-w / 2, -h / 2); bg_sticker(c, bgkind, w, h, t); c.restore()
    fy = h / 2 - 18
    if ghost is not None:
        gw, gx, gs = ghost
        gh = 366 * REL[gw] * gs * 0.9
        c.save(); c.translate(gx, fy - gh / 2)
        c.new_path(); rpath(c, -60 * gs, -gh / 2 - 8, 120 * gs, gh + 16, 26); col(c, "#FFFFFF", 0.35); c.fill_preserve()
        col(c, "#7A55C8"); c.set_line_width(5); c.set_dash([14, 10], t * 14); c.stroke(); c.set_dash([])
        text(c, "?", 0, 26, 86, "#7A55C8", "#FFFFFF", 5)
        c.restore()
    for who, dx in zip(order, xs):
        if who in skip: continue
        d = st.get(who, {})
        kisi(c, who, dx, fy, s, t, d.get("mood", "happy"), d.get("arms", "down"), mouth_pamuk if who == "pamuk" else d.get("mouth", 0.0),
             d.get("lift", 0.0), d.get("sq", 0.0), None, (0, 0), 0.0, True, ph=xs.index(dx) * 0.7)
    c.restore()
    c.restore()


def bg_pastel(cc, c1="#EBDFFF", c2="#FFE1F0", seed=3):
    lin(cc, 0, 0, 0, H, [(0, c1), (1, c2)]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(seed)
    for i in range(20):
        ell(cc, r.random() * W, r.random() * H, 6 + r.random() * 14, 6 + r.random() * 14, "#FFFFFF", 0.38)
