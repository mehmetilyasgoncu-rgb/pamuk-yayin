"""29 Aralik - Ne Giyelim? giysi cizimleri, gardirop, pencere/hava, oda arka plani, Pamuk'a giydirme (baska dosyalari degistirmez)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
import cairocffi as cairo
from ortak import *

RED, BLUE, YEL, GRN, PINK, PURP, ORG = "#E8283C", "#2E8BFF", "#FFC928", "#2EC27E", "#FF8FB1", "#9B5DE5", "#FF9F1C"
LN = "#D8D3EA"


def rr_path(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def _begin(c, x, y, s, rot, k, flip=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k * (-1 if flip else 1), s * k)


# =============================================================== giysiler (merkez 0,0; s=1 icin ~150 px)
def mont(c, x, y, s=1.0, color=RED, rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k)
    dk = mixc(color, "#2A0A30", 0.30)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 64, -46); c.rotate(sx * 0.42)
        rrect(c, -21, -6, 42, 112, 21, color)
        for j in range(3): rrect(c, -21, 14 + j * 28, 42, 5, 2.5, dk, 0.32)
        rrect(c, -22, 90, 44, 20, 10, dk)
        c.restore()
    rr_path(c, -64, -76, 128, 152, 32); col(c, color); c.fill()
    c.save(); rr_path(c, -64, -76, 128, 152, 32); c.clip()
    for yy in (-40, -8, 24, 56): rrect(c, -70, yy, 140, 5, 2.5, dk, 0.32)
    rrect(c, -54, -70, 14, 110, 7, "#FFFFFF", 0.28)
    c.restore()
    rrect(c, -42, -92, 84, 34, 17, dk); rrect(c, -28, -86, 56, 22, 11, mixc(dk, "#FFFFFF", 0.25))
    rrect(c, -3.5, -60, 7, 134, 3.5, "#FFE680"); ell(c, 0, -42, 8, 11, "#FFD43B")
    for sx in (-1, 1): rrect(c, sx * 38 - 14, 24, 28, 6, 3, dk, 0.5)
    c.restore()


def yagmurluk(c, x, y, s=1.0, color="#FFD43B", rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k)
    dk = mixc(color, "#7A4A00", 0.28)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 64, -46); c.rotate(sx * 0.42)
        rrect(c, -21, -6, 42, 112, 21, color); rrect(c, -22, 90, 44, 20, 10, dk)
        c.restore()
    rr_path(c, -64, -76, 128, 152, 30); col(c, color); c.fill()
    c.save(); rr_path(c, -64, -76, 128, 152, 30); c.clip()
    rrect(c, -54, -70, 14, 120, 7, "#FFFFFF", 0.35)
    for sx in (-1, 1): rrect(c, sx * 36 - 24, 14, 48, 34, 10, dk, 0.35)
    c.restore()
    ball(c, 0, -80, 52, 26, mixc(color, "#FF9A1F", .45))
    ball(c, 0, -76, 32, 14, mixc(color, "#FFFFFF", .35))
    for by in (-44, -10, 24): ell(c, 0, by, 8, 8, "#E8283C"); ell(c, -2, by - 2, 3, 3, "#FFFFFF", .6)
    c.restore()


def bere(c, x, y, s=1.0, color=PINK, rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k)
    lt = mixc(color, "#FFFFFF", 0.55); band = mixc(color, "#FFFFFF", 0.18)
    ball(c, 0, -8, 62, 56, color)
    for i in (-1, 0, 1): curve(c, [(i * 18, -60), (i * 26, -38), (i * 30, -16), (i * 31, 4)], lt, 5, 0.55)
    rrect(c, -66, 0, 132, 32, 16, band)
    for i in range(-5, 6): rrect(c, i * 11 - 2, 5, 4, 22, 2, lt, 0.6)
    ball(c, 0, -68, 17, 17, "#FFFFFF")
    for a in range(8): ell(c, math.cos(a * .785) * 13, -68 + math.sin(a * .785) * 13, 5, 5, "#FFFFFF")
    c.restore()


def atki(c, x, y, s=1.0, color=BLUE, c2=YEL, rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k)
    rr_path(c, 24, -2, 36, 92, 12); col(c, color); c.fill()
    c.save(); rr_path(c, 24, -2, 36, 92, 12); c.clip()
    for j in range(4): rrect(c, 20, 10 + j * 22, 44, 9, 0, c2)
    c.restore()
    for j in range(4): rrect(c, 28 + j * 9, 88, 5, 14, 2.5, c2 if j % 2 else color)
    rr_path(c, -80, -22, 160, 42, 21); col(c, color); c.fill()
    c.save(); rr_path(c, -80, -22, 160, 42, 21); c.clip()
    for j in range(8): rrect(c, -90 + j * 26, -26, 11, 50, 0, c2)
    rrect(c, -70, -18, 130, 8, 4, "#FFFFFF", 0.3)
    c.restore()
    c.restore()


def eldiven(c, x, y, s=1.0, color=RED, flip=False, rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k, flip)
    dk = mixc(color, "#2A0A30", 0.28); lt = mixc(color, "#FFFFFF", 0.5)
    c.save(); c.translate(-30, 6); c.rotate(0.5); ball(c, 0, 0, 14, 23, color); c.restore()
    ball(c, 0, -2, 33, 42, color)
    star(c, 0, -2, 13, lt, 0)
    rrect(c, -28, 32, 56, 28, 12, dk)
    for i in range(-3, 4): rrect(c, i * 8 - 2, 36, 4, 20, 2, mixc(dk, "#FFFFFF", .3), 0.8)
    c.restore()


def cizme(c, x, y, s=1.0, color=BLUE, flip=False, dots=False, rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k, flip)
    dk = mixc(color, "#10103A", 0.35); lt = mixc(color, "#FFFFFF", 0.45)
    rr_path(c, -30, -70, 60, 96, 22); col(c, color); c.fill()
    rr_path(c, -30, 2, 106, 44, 22); col(c, color); c.fill()
    rrect(c, -22, -56, 10, 56, 5, "#FFFFFF", 0.3)
    rrect(c, -34, 38, 114, 14, 7, dk)
    rrect(c, -34, -76, 68, 20, 10, lt)
    if dots:
        for dx, dy in ((0, -34), (-8, -6), (14, -16), (34, 20), (52, 18), (20, 20)):
            ell(c, dx, dy, 5, 5, lt, 0.9)
    c.restore()


def tisort(c, x, y, s=1.0, color=ORG, rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k)
    dk = mixc(color, "#2A0A30", 0.25)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 60, -40); c.rotate(sx * 0.75)
        rrect(c, -22, -12, 44, 52, 14, color); rrect(c, -22, 30, 44, 8, 3, dk, .35)
        c.restore()
    rrect(c, -54, -66, 108, 130, 20, color)
    rrect(c, -44, -58, 10, 96, 5, "#FFFFFF", 0.3)
    ell(c, 0, -66, 28, 13, dk); ell(c, 0, -64, 22, 8, mixc(dk, "#FFFFFF", .35))
    star(c, 0, -8, 24, "#FFFFFF", 0.0); star(c, 0, -8, 15, "#FFD43B", 0.0)
    c.restore()


def sort_(c, x, y, s=1.0, color="#27C2C2", rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k)
    dk = mixc(color, "#102A40", 0.3); lt = mixc(color, "#FFFFFF", 0.45)
    rrect(c, -62, -34, 60, 80, 20, color); rrect(c, 2, -34, 60, 80, 20, color)
    rrect(c, -62, -50, 124, 32, 14, color)
    rrect(c, -64, -58, 128, 24, 12, dk)
    rrect(c, -62, 34, 60, 12, 6, lt, 0.8); rrect(c, 2, 34, 60, 12, 6, lt, 0.8)
    for sx in (-1, 1): ell(c, sx * 30, -4, 12, 12, lt, 0.8)
    rrect(c, -4, -56, 8, 40, 4, "#FFE680")
    c.restore()


def sapka(c, x, y, s=1.0, color="#F7DC96", rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k)
    dk = mixc(color, "#8A5A10", 0.25)
    ell(c, 0, 12, 98, 26, dk)
    ell(c, 0, 8, 98, 24, color)
    ball(c, 0, -14, 56, 46, color)
    c.save(); c.new_sub_path(); c.arc(0, -14, 56, 0, 6.29); c.clip()
    for i in range(-5, 6): rrect(c, i * 12 - 1, -62, 2.5, 90, 1, dk, 0.35)
    c.restore()
    rrect(c, -56, -8, 112, 18, 6, "#E8283C")
    ell(c, 56, 0, 14, 12, "#E8283C"); ell(c, 70, -6, 12, 10, "#E8283C")
    for dx in (-34, 0, 34): ell(c, dx, 1, 4, 4, "#FFFFFF", 0.8)
    c.restore()


def gozluk(c, x, y, s=1.0, color="#FF6B8B", rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k)
    for sx in (-1, 1):
        rr_path(c, sx * 40 - 33, -26, 66, 52, 24); col(c, "#2B2860"); c.fill_preserve(); col(c, color); c.set_line_width(9); c.stroke()
        ell(c, sx * 40 - 12, -10, 11, 6, "#FFFFFF", 0.55)
    rrect(c, -9, -8, 18, 8, 4, color)
    rrect(c, -96, -20, 26, 8, 4, color); rrect(c, 70, -20, 26, 8, 4, color)
    c.restore()


def sandalet(c, x, y, s=1.0, color="#FF8FB1", flip=False, rot=0.0, k=1.0):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k, flip)
    dk = mixc(color, "#4A1030", 0.3)
    rr_path(c, -30, -50, 62, 120, 30); col(c, "#F4C98A"); c.fill()
    rrect(c, -30, -10, 62, 14, 7, color); rrect(c, -30, 22, 62, 14, 7, color)
    ell(c, 1, -36, 11, 11, "#FFFFFF"); ell(c, 1, -36, 6, 6, "#FF6B8B")
    ell(c, 0, 60, 22, 8, dk, 0.2)
    c.restore()


def corap(c, x, y, s=1.0, color=PINK, c2="#FFFFFF", pat="cizgi", flip=False, rot=0.0, k=1.0, c3=None):
    if k <= 0.03: return
    _begin(c, x, y, s, rot, k, flip)
    lt = mixc(color, "#FFFFFF", 0.5); tr = c3 or mixc(color, "#4A2A8A", 0.45)
    rr_path(c, -28, -78, 56, 100, 22); col(c, color); c.fill()
    rr_path(c, -28, -14, 96, 50, 24); col(c, color); c.fill()
    # desen: iki parca birlikte kirpilir
    c.save(); c.new_path(); rr_path(c, -28, -78, 56, 100, 22); rr_path(c, -28, -14, 96, 50, 24); c.clip()
    if pat == "cizgi":
        for j in range(6): rrect(c, -40, -64 + j * 18, 120, 8, 0, c2, 0.95)
    elif pat == "nokta":
        for dx, dy in ((-10, -56), (12, -40), (-10, -24), (12, -8), (36, 4), (58, 12), (20, 22), (-12, 16)):
            ell(c, dx, dy, 6.5, 6.5, c2, 0.95)
    elif pat == "kalp":
        heart(c, 0, -36, 0.17, c2); heart(c, 40, 12, 0.13, c2)
    c.restore()
    rrect(c, -32, -84, 64, 22, 11, tr)
    ell(c, 56, 12, 17, 15, tr)
    ell(c, -14, 20, 17, 15, tr)
    c.restore()


def semsiye(c, x, y, s=1.0, color=RED, rot=0.0, k=1.0):
    if k <= 0.03: return
    kit.umbrella(c, x, y + 6 * s, s * k * 0.62, color, rot, 130)


ITEM = {  # ad -> (fonksiyon, varsayilan renk kwargs, Pamuk-yerel hedef (x,y), ucus olcegi)
    "mont": (mont, {}, (0, -70), 0.8),
    "yagmurluk": (yagmurluk, {}, (0, -70), 0.8),
    "bere": (bere, {}, (0, -262), 0.75),
    "atki": (atki, {}, (0, -122), 0.7),
    "eldiven": (eldiven, {}, (0, -90), 0.7),
    "cizme": (cizme, {}, (0, -24), 0.7),
    "lastik": (cizme, {"color": "#1E9BE8", "dots": True}, (0, -24), 0.7),
    "tisort": (tisort, {}, (0, -80), 0.8),
    "sort": (sort_, {}, (0, -34), 0.8),
    "sapka": (sapka, {}, (0, -270), 0.7),
    "gozluk": (gozluk, {}, (0, -190), 0.8),
    "sandalet": (sandalet, {}, (0, -10), 0.7),
    "semsiye": (semsiye, {}, (60, -200), 0.9),
}


def icon(c, name, x, y, s=1.0, k=1.0, rot=0.0, **kw):
    if s * k < 0.02 or k <= 0.03: return
    fn, base, _, _ = ITEM[name]
    a = dict(base); a.update(kw)
    fn(c, x, y, s, rot=rot, k=k, **a)


# =============================================================== Pamuk'a giydirme
_ARMS = {"down": lambda t: (0.30 + 0.05 * math.sin(t * 2.4), -0.30 + 0.05 * math.sin(t * 2.4)),
         "up": lambda t: (2.55 + 0.15 * math.sin(t * 8), -2.55 - 0.15 * math.sin(t * 8)),
         "wave": lambda t: (0.30, -2.45 + 0.35 * math.sin(t * 9)),
         "point_r": lambda t: (0.30, -1.55), "point_l": lambda t: (1.55, -0.30)}


def _ears(c, t, mood):
    droop = {"sad": 0.95, "sleepy": 0.55, "sleep": 0.8}.get(mood, 0.0)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 32, -232)
        ang = sx * (0.12 + 0.05 * math.sin(t * 2.2 + sx * 1.3) + droop)
        if mood == "surprise": ang = sx * 0.02
        c.rotate(ang)
        ball(c, 0, -60, 23, 74, "#FFFFFF", dark="#DCD5EF", line=LN)
        ball(c, 0, -54, 11.5, 54, "#FFB3CB", "#FFD6E4", "#F58FB0")
        c.restore()


def outfit(items, t=0.0, arms="down", mood="happy", cols=None):
    """items: {ad: k}. Pamuk'un hold kancasi (Pamuk yerel koordinati, ayaklar 0,0). cols: {ad: renk}"""
    cols = cols or {}
    K = lambda n: items.get(n, 0.0)
    C = lambda n, d: cols.get(n, d)

    def hook(c):
        la, ra = _ARMS[arms](t)
        # ---- govde giysileri
        for nm in ("mont", "yagmurluk"):
            k = K(nm)
            if k <= 0.03: continue
            base = C(nm, RED if nm == "mont" else "#FFD43B"); dk = mixc(base, "#2A0A30", 0.30)
            c.save(); c.translate(0, -68); c.scale(k, k); c.translate(0, 68)
            for sx, ang in ((-1, la), (1, ra)):
                c.save(); c.translate(sx * 52, -122); c.rotate(ang)
                rrect(c, -23, -14, 46, 74, 23, base)
                if nm == "mont":
                    for j in range(2): rrect(c, -23, 8 + j * 22, 46, 4, 2, dk, .32)
                rrect(c, -24, 46, 48, 14, 7, dk)
                c.restore()
            rr_path(c, -70, -126, 140, 116, 44); col(c, base); c.fill()
            c.save(); rr_path(c, -70, -126, 140, 116, 44); c.clip()
            if nm == "mont":
                for yy in (-98, -70, -42, -14): rrect(c, -76, yy, 152, 5, 2.5, dk, 0.32)
            else:
                for sx in (-1, 1): rrect(c, sx * 36 - 22, -48, 44, 30, 9, dk, 0.35)
            rrect(c, -58, -116, 12, 90, 6, "#FFFFFF", 0.3)
            c.restore()
            if nm == "mont":
                rrect(c, -3, -122, 6, 108, 3, "#FFE680"); ell(c, 0, -104, 7, 10, "#FFD43B")
            else:
                for by in (-92, -62, -32): ell(c, 0, by, 7, 7, "#E8283C"); ell(c, -2, by - 2, 2.5, 2.5, "#FFFFFF", .6)
            ball(c, 0, -121, 52, 14, dk if nm == 'mont' else mixc(base, '#FF9A1F', .4))
            c.restore()
        k = K("tisort")
        if k > 0.03:
            base = C("tisort", ORG); dk = mixc(base, "#2A0A30", 0.25)
            c.save(); c.translate(0, -84); c.scale(k, k); c.translate(0, 84)
            for sx, ang in ((-1, la), (1, ra)):
                c.save(); c.translate(sx * 52, -122); c.rotate(ang)
                rrect(c, -22, -14, 44, 42, 14, base); rrect(c, -22, 20, 44, 7, 3, dk, .35)
                c.restore()
            rr_path(c, -69, -126, 138, 86, 34); col(c, base); c.fill()
            rrect(c, -54, -116, 10, 56, 5, "#FFFFFF", .3)
            ell(c, 0, -122, 30, 11, mixc(base, '#FFFFFF', .35)); ell(c, 0, -121, 22, 7, '#FFFFFF')
            star(c, 0, -80, 22, "#FFFFFF", 0); star(c, 0, -80, 14, "#FFD43B", 0)
            c.restore()
        k = K("sort")
        if k > 0.03:
            base = C("sort", "#27C2C2"); dk = mixc(base, "#102A40", .3); lt = mixc(base, "#FFFFFF", .45)
            c.save(); c.translate(0, -40); c.scale(k, k); c.translate(0, 40)
            rrect(c, -64, -62, 62, 56, 22, base); rrect(c, 2, -62, 62, 56, 22, base)
            rrect(c, -64, -70, 128, 26, 12, dk)
            rrect(c, -64, -14, 62, 10, 5, lt, .85); rrect(c, 2, -14, 62, 10, 5, lt, .85)
            rrect(c, -3, -66, 6, 30, 3, "#FFE680")
            c.restore()
        # ---- ayakkabilar
        for nm in ("cizme", "lastik"):
            k = K(nm)
            if k <= 0.03: continue
            base = C(nm, BLUE if nm == "cizme" else "#1E9BE8"); dk = mixc(base, "#10103A", .35); lt = mixc(base, "#FFFFFF", .45)
            for sx in (-1, 1):
                c.save(); c.translate(sx * 37, -12); c.scale(k, k)
                rr_path(c, -22, -44, 44, 52, 16); col(c, base); c.fill()
                ell(c, 0, 4, 40, 22, base)
                rrect(c, -26, -50, 52, 15, 7, lt)
                ell(c, 0, 18, 40, 7, dk)
                if nm == "lastik":
                    for dx, dy in ((-8, -28), (8, -16), (-6, -6)): ell(c, dx, dy, 4, 4, lt)
                c.restore()
        k = K("sandalet")
        if k > 0.03:
            base = C("sandalet", PINK)
            for sx in (-1, 1):
                c.save(); c.translate(sx * 37, -6); c.scale(k, k)
                ell(c, 0, 5, 42, 13, "#F4C98A")
                rrect(c, -24, -12, 48, 9, 4, base); rrect(c, -4, -16, 8, 20, 4, base)
                ell(c, 0, -10, 6, 6, "#FFFFFF")
                c.restore()
        # ---- boyun
        k = K("atki")
        if k > 0.03:
            b1, b2 = C("atki", BLUE), YEL
            c.save(); c.translate(0, -120); c.scale(k, k); c.translate(0, 120)
            rr_path(c, 16, -112, 30, 66, 11); col(c, b1); c.fill()
            c.save(); rr_path(c, 16, -112, 30, 66, 11); c.clip()
            for j in range(3): rrect(c, 12, -104 + j * 20, 40, 8, 0, b2)
            c.restore()
            for j in range(4): rrect(c, 19 + j * 7, -48, 4, 12, 2, b2 if j % 2 else b1)
            rr_path(c, -60, -134, 120, 30, 15); col(c, b1); c.fill()
            c.save(); rr_path(c, -60, -134, 120, 30, 15); c.clip()
            for j in range(9): rrect(c, -66 + j * 16, -138, 8, 38, 0, b2)
            rrect(c, -50, -131, 80, 6, 3, "#FFFFFF", .3)
            c.restore()
            c.restore()
        # ---- eldiven (el uclari)
        k = K("eldiven")
        if k > 0.03:
            base = C("eldiven", RED); dk = mixc(base, "#2A0A30", .28); lt = mixc(base, "#FFFFFF", .5)
            for sx, ang in ((-1, la), (1, ra)):
                c.save(); c.translate(sx * 52, -122); c.rotate(ang); c.translate(0, 44); c.scale(k * sx, k)
                ball(c, 0, 4, 19, 22, base); c.save(); c.translate(-17, 2); c.rotate(.5); ball(c, 0, 0, 8, 13, base); c.restore()
                rrect(c, -20, -12, 40, 14, 6, dk)
                c.restore()
        # ---- bas: kulaklar ustte olmak uzere sapka/bere
        k = K("bere")
        if k > 0.03:
            base = C("bere", PINK); lt = mixc(base, "#FFFFFF", .55); band = mixc(base, "#FFFFFF", .18)
            c.save(); c.translate(0, -226); c.scale(k, k)
            ball(c, 0, -22, 64, 46, base)
            for i in (-1, 0, 1): curve(c, [(i * 20, -62), (i * 28, -44), (i * 31, -28), (i * 32, -14)], lt, 5, .55)
            rrect(c, -68, -18, 136, 30, 15, band)
            for i in range(-5, 6): rrect(c, i * 11.5 - 2, -13, 4, 20, 2, lt, .6)
            ball(c, 0, -76, 16, 16, "#FFFFFF")
            c.restore()
        k = K("sapka")
        if k > 0.03:
            base = C("sapka", "#F7DC96"); dk = mixc(base, "#8A5A10", .25)
            c.save(); c.translate(0, -238); c.scale(k, k)
            ell(c, 0, 8, 104, 24, dk); ell(c, 0, 4, 104, 22, base)
            ball(c, 0, -22, 54, 42, base)
            rrect(c, -54, -18, 108, 16, 6, "#E8283C")
            ell(c, 54, -10, 13, 11, "#E8283C")
            c.restore()
        # ---- yuz
        k = K("gozluk")
        if k > 0.03:
            fc = C("gozluk", "#FF6B8B")
            c.save(); c.translate(0, -190); c.scale(k, k)
            for sx in (-1, 1):
                rr_path(c, sx * 28 - 27, -21, 54, 42, 20); col(c, "#2B2860"); c.fill_preserve(); col(c, fc); c.set_line_width(7); c.stroke()
                ell(c, sx * 28 - 10, -8, 9, 5, "#FFFFFF", .55)
            rrect(c, -7, -7, 14, 7, 3.5, fc)
            rrect(c, -72, -18, 22, 7, 3.5, fc); rrect(c, 50, -18, 22, 7, 3.5, fc)
            c.restore()
        k = K("semsiye")
        if k > 0.03:
            hx, hy = 52 + 46 * math.sin(-ra) * -1, -122 + 46 * math.cos(ra)
            hx, hy = 52 - 46 * math.sin(ra), -122 + 46 * math.cos(ra)
            c.save(); c.translate(hx, hy); c.rotate(-0.17); c.scale(k, k)
            kit.umbrella(c, 0, -230, 1.05, C("semsiye", "#E8283C"), 0, 230)
            c.restore()
            ell(c, hx, hy, 10, 10, "#FFFFFF")
    return hook


def hand_tip(sx, arms, t):
    la, ra = _ARMS[arms](t)
    ang = la if sx < 0 else ra
    return sx * 52 - 46 * math.sin(ang), -122 + 46 * math.cos(ang)


# =============================================================== kucuk sahip arkadaslar
def tospik_bere(color=PINK):
    def hat(c, x, y):
        lt = mixc(color, "#FFFFFF", .5)
        ball(c, x, y + 2, 42, 32, color)
        rrect(c, x - 46, y + 2, 92, 18, 9, mixc(color, "#FFFFFF", .18))
        for i in range(-3, 4): rrect(c, x + i * 12 - 2, y + 5, 4, 12, 2, lt, .6)
        ball(c, x, y - 30, 11, 11, "#FFFFFF")
    return hat


def tospik_sapka(c, x, y):
    ell(c, x, y + 14, 66, 16, "#C79A45"); ell(c, x, y + 11, 66, 15, "#F7DC96"); ball(c, x, y - 2, 36, 28, "#F7DC96")
    rrect(c, x - 36, y - 2, 72, 11, 5, "#E8283C")


def tospik_atki(c, x, y):  # kafa ustunde degil; kullanilmaz
    pass


# =============================================================== oda, gardirop, pencere
def _dots2(cc, seed, n, y1, cols, r0, r1, a):
    r = random.Random(seed)
    for _ in range(n):
        ell(cc, r.random() * W, r.random() * y1, r0 + r.random() * (r1 - r0), 0, cols[0], 0)
        x_, y_ = r.random() * W, r.random() * y1
        rr = r0 + r.random() * (r1 - r0)
        ell(cc, x_, y_, rr, rr, cols[_ % len(cols)], a)


def oda(cc, wall=("#E6D5FF", "#F6EBFF"), floor=("#E8B58A", "#C98E52"), motif="nokta", seed=4, rug="#B9A2FF"):
    lin(cc, 0, 0, 0, 610, [(0, wall[0]), (1, wall[1])]); cc.rectangle(0, 0, W, 610); cc.fill()
    if motif == "nokta":
        _dots2(cc, seed, 46, 560, ["#FFFFFF", mixc(wall[0], "#FFFFFF", .5)], 10, 30, .45)
    elif motif == "cizgi":
        for i in range(0, W, 90): rrect(cc, i, 0, 44, 610, 0, "#FFFFFF", .30)
    elif motif == "yildiz":
        r = random.Random(seed)
        for i in range(30): star(cc, r.random() * W, r.random() * 560, 8 + r.random() * 12, "#FFFFFF", r.random() * 3)
    lin(cc, 0, 600, 0, H, [(0, floor[0]), (1, floor[1])]); cc.rectangle(0, 600, W, H - 600); cc.fill()
    for i in range(0, W, 140): rrect(cc, i + 18, 612, 3, 120, 0, mixc(floor[1], "#000000", .2), .35)
    for j, yy in enumerate((640, 676)): rrect(cc, 0, yy, W, 3, 0, mixc(floor[1], "#000000", .2), .3)
    rrect(cc, 0, 590, W, 22, 0, "#FFFFFF"); rrect(cc, 0, 608, W, 5, 0, "#000000", .10)
    ell(cc, 640, 676, 470, 42, rug, .55); ell(cc, 640, 676, 410, 32, mixc(rug, "#FFFFFF", .35), .55)


def _garment(c, x, y, color, kind=0):
    col(c, "#B8B0C8"); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(x, y); c.curve_to(x, y - 8, x + 7, y - 9, x + 7, y - 14); c.stroke()
    c.new_path(); c.move_to(x, y); c.line_to(x - 20, y + 10); c.line_to(x + 20, y + 10); c.line_to(x, y); c.stroke()
    dk = mixc(color, "#2A0A30", .25)
    if kind == 0:   # kazak
        rrect(c, x - 22, y + 8, 44, 62, 10, color); rrect(c, x - 34, y + 10, 16, 50, 8, color); rrect(c, x + 18, y + 10, 16, 50, 8, color)
        rrect(c, x - 22, y + 60, 44, 10, 5, dk, .5)
    elif kind == 1: # elbise
        poly(c, [(x - 14, y + 8), (x + 14, y + 8), (x + 30, y + 76), (x - 30, y + 76)], color)
        rrect(c, x - 14, y + 8, 28, 10, 5, dk, .5)
    else:           # gomlek
        rrect(c, x - 24, y + 8, 48, 58, 8, color); rrect(c, x - 30, y + 8, 14, 30, 7, color); rrect(c, x + 16, y + 8, 14, 30, 7, color)
        rrect(c, x - 2, y + 8, 4, 58, 2, "#FFFFFF", .5)


def gardirop(c, x, y, s=1.0, open_k=1.0, t=0.0, wood="#D79A5E"):
    """(x,y) = tabanin ortasi; s=1: 300 genis, 540 yuksek"""
    c.save(); c.translate(x, y); c.scale(s, s)
    dk = mixc(wood, "#4A2A10", .28); lt = mixc(wood, "#FFFFFF", .30)
    ell(c, 0, 4, 190, 16, "#000000", .16)
    rrect(c, -150, -520, 300, 520, 14, dk)
    # ic
    if open_k > 0.02:
        rrect(c, -134, -504, 268, 484, 8, "#FFF1D6")
        lin(c, 0, -504, 0, -20, [(0, "#FFF8E6"), (1, "#FFE2B0")]); rr_path(c, -134, -504, 268, 484, 8); c.fill()
        rrect(c, -126, -462, 252, 8, 4, "#B8B0C8")
        cl = [RED, BLUE, YEL, GRN, PURP, ORG, PINK]
        for i in range(7):
            sw = math.sin(t * 1.3 + i) * 1.5 * open_k
            _garment(c, -96 + i * 32 + sw, -454, cl[i], i % 3)
        rrect(c, -134, -326, 268, 12, 4, dk)
        for i, (cx_, cc_) in enumerate(((-94, "#FF8FB1"), (-40, "#8FD6FF"), (14, "#FFD43B"), (68, "#9AE6A0"))):
            for j in range(3): rrect(c, cx_ - 22, -344 - j * 14, 44, 14, 5, mixc(cc_, "#FFFFFF", .25 * (j % 2)), 1)
        rrect(c, -134, -196, 268, 12, 4, dk)
        for i, cc_ in enumerate(("#E8B86A", "#E8A06A", "#E8B86A")):
            rrect(c, -122 + i * 86, -258, 76, 62, 12, cc_); rrect(c, -122 + i * 86, -258, 76, 14, 7, mixc(cc_, "#FFFFFF", .3))
        rrect(c, -126, -184, 120, 84, 10, lt, 1); rrect(c, 6, -184, 120, 84, 10, lt, 1)
        ell(c, -66, -142, 9, 9, dk); ell(c, 66, -142, 9, 9, dk)
        rrect(c, -126, -90, 252, 70, 10, "#F2D8A8")
        for i in range(4): rrect(c, -110 + i * 62, -78, 50, 40, 8, "#FFFFFF", .55)
    # kapaklar
    a = ease_io(open_k) * 1.38   # 0 kapali .. 1.38 rad acik
    ca = math.cos(a)
    for sx in (-1, 1):
        hx = sx * 134
        wdt = 134 * ca
        fx = hx - sx * wdt
        bump = 26 * (1 - ca)
        poly(c, [(hx, -504), (fx, -504 - bump), (fx, -20 + bump), (hx, -20)], mixc(wood, "#FFFFFF", .10 + .12 * (1 - ca)), 1)
        inw = wdt - 30
        if inw > 8:
            mid = (hx + fx) / 2
            rrect(c, mid - inw / 2, -470, inw, 190, 10, lt, 1)
            rrect(c, mid - inw / 2, -250, inw, 200, 10, lt, 1)
        ell(c, fx - sx * min(16, wdt * .12), -250, 7 * (0.5 + 0.5 * ca), 12, "#FFE680")
    rrect(c, -162, -540, 324, 30, 12, dk); rrect(c, -162, -540, 324, 10, 5, lt, .5)
    rrect(c, -150, -24, 300, 24, 6, dk)
    c.restore()


def pencere_hava(c, kind, w, h, t):
    """pencere camina (0,0,w,h) hava durumu cizer"""
    c.save(); rr_path(c, 0, 0, w, h, 4); c.clip()
    if kind == "kar":
        lin(c, 0, 0, 0, h, [(0, "#9FBFEA"), (1, "#E6F0FF")]); c.rectangle(0, 0, w, h); c.fill()
        for i, (cx_, cy_, sc) in enumerate(((.25, .18, .55), (.7, .30, .45))): kit.cloud(c, cx_ * w + 10 * math.sin(t * .4 + i), cy_ * h, sc * w / 300, .9)
        ell(c, w * .3, h * 1.05, w * .62, h * .30, "#FFFFFF"); ell(c, w * .85, h * 1.0, w * .55, h * .28, "#F2F8FF")
        # cam
        tx, ty, ts = w * .70, h * .74, w / 320
        poly(c, [(tx, ty - 90 * ts), (tx - 34 * ts, ty - 30 * ts), (tx + 34 * ts, ty - 30 * ts)], "#3F9F6B")
        poly(c, [(tx, ty - 62 * ts), (tx - 44 * ts, ty + 6 * ts), (tx + 44 * ts, ty + 6 * ts)], "#47AD78")
        ell(c, tx, ty - 80 * ts, 14 * ts, 6 * ts, "#FFFFFF"); ell(c, tx - 20 * ts, ty - 20 * ts, 20 * ts, 7 * ts, "#FFFFFF"); ell(c, tx + 20 * ts, ty - 20 * ts, 18 * ts, 6 * ts, "#FFFFFF")
        rrect(c, tx - 5 * ts, ty + 6 * ts, 10 * ts, 20 * ts, 3, "#8B5A2B")
        rr = random.Random(7)
        for i in range(34):
            x0 = rr.random() * w; v = 38 + rr.random() * 40; y = (rr.random() * (h + 30) + t * v) % (h + 30) - 15
            sz = 2.6 + rr.random() * 3.4
            ell(c, x0 + math.sin(t * 1.4 + i) * 12, y, sz, sz, "#FFFFFF", .95)
    elif kind == "gunes":
        lin(c, 0, 0, 0, h, [(0, "#4FB0FF"), (1, "#CFF0FF")]); c.rectangle(0, 0, w, h); c.fill()
        kit.sun(c, w * .70, h * .30, w * .105, t)
        ex = w * .70
        for sx in (-1, 1): ell(c, ex + sx * w * .035, h * .28, w * .012, w * .016, "#B96A10")
        curve(c, [(ex - w * .04, h * .335), (ex - w * .02, h * .37), (ex + w * .02, h * .37), (ex + w * .04, h * .335)], "#B96A10", 3)
        kit.cloud(c, (t * 9) % (w + 160) - 80, h * .2, w / 400, .95)
        ell(c, w * .25, h * 1.04, w * .72, h * .36, "#82D25A"); ell(c, w * .90, h * 1.0, w * .6, h * .30, "#63BE4B")
        for i, (fx_, pc) in enumerate(((.15, "#FF6B8B"), (.45, "#FFD93B"), (.82, "#FFFFFF"))):
            kit.flower(c, w * fx_, h * (.86 + .04 * (i % 2)), w / 360, pc, t)
    else:  # yagmur
        lin(c, 0, 0, 0, h, [(0, "#6F7F9E"), (1, "#B3C2D8")]); c.rectangle(0, 0, w, h); c.fill()
        ell(c, w * .3, h * 1.05, w * .75, h * .30, "#5DAE7A"); ell(c, w * .9, h * 1.0, w * .6, h * .28, "#4F9C6C")
        for i, (cx_, cy_, sc) in enumerate(((.28, .16, .62), (.72, .26, .56))):
            kit.cloud_c(c, cx_ * w + 8 * math.sin(t * .5 + i), cy_ * h, sc * w / 300, "#7C8498", .98)
        rr = random.Random(11)
        col(c, "#DDF0FF", .95); c.set_line_width(max(2.5, w / 110)); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(30):
            x0 = rr.random() * (w + 40) - 20; v = 330 + rr.random() * 120; y = (rr.random() * (h + 40) + t * v) % (h + 40) - 20
            c.new_path(); c.move_to(x0, y); c.line_to(x0 - 6, y + 22); c.stroke()
        for i in range(3):
            k_ = (t * .9 + i / 3) % 1
            ell(c, w * (.25 + .25 * i), h * .93, w * .05 * (.3 + k_), w * .012 * (.3 + k_), "#DDF0FF", 1 - k_)
    c.restore()


def pencere(c, x, y, w, h, kind, t, curtain="#FF8FB1", tie=True, kind2=None, mix=0.0):
    ell(c, x + w / 2, y + h + 8, w * .65, 10, "#000000", .10)
    rrect(c, x - 16, y - 16, w + 32, h + 32, 16, "#FFFFFF")
    c.save(); c.translate(x, y); pencere_hava(c, kind, w, h, t)
    if kind2 and mix > 0.01:
        c.push_group(); pencere_hava(c, kind2, w, h, t); c.pop_group_to_source(); c.paint_with_alpha(min(1.0, mix))
    c.restore()
    rrect(c, x + w / 2 - 5, y, 10, h, 0, "#FFFFFF"); rrect(c, x, y + h * .46, w, 10, 0, "#FFFFFF")
    rrect(c, x - 30, y + h + 12, w + 60, 20, 10, "#FFFFFF"); rrect(c, x - 30, y + h + 30, w + 60, 6, 3, "#000000", .10)
    # perdeler
    dk = mixc(curtain, "#4A1030", .2)
    cs = min(1.0, w / 300.0) * .72
    for sx in (-1, 1):
        px = x - 16 if sx < 0 else x + w + 16
        c.save()
        c.new_path(); c.move_to(px, y - 30)
        c.curve_to(px + sx * 30 * cs / .72 * .8, y - 20, px + sx * 66 * cs, y + h * .3, px + sx * 36 * cs, y + h * .55)
        c.curve_to(px + sx * 54 * cs, y + h * .75, px + sx * 24 * cs, y + h * .95, px + sx * 4, y + h + 4)
        c.line_to(px - sx * 30 * cs, y + h + 4); c.curve_to(px - sx * 36 * cs, y + h * .5, px - sx * 30 * cs, y, px - sx * 26 * cs, y - 30); c.close_path()
        col(c, curtain); c.fill()
        for j in range(3):
            curve(c, [(px - sx * (4 + j * 8) * cs / .72 * .8, y - 20), (px - sx * (1 + j * 6) * cs, y + h * .3), (px - sx * (3 + j * 6) * cs, y + h * .6), (px - sx * (5 + j * 5) * cs, y + h)], dk, 3, .30)
        c.restore()
    rrect(c, x - 70, y - 40, w + 140, 14, 7, "#C98E52")
    for sx in (-1, 1): ell(c, x + (w + 100 if sx > 0 else -100) + (0 if sx > 0 else 0), y - 33, 11, 11, "#E8B86A")


def sandalye_taburesi(c, x, y, w=120):
    rrect(c, x - w / 2, y, w, 16, 8, "#E8B86A"); rrect(c, x - w / 2 + 12, y + 14, 12, 56, 4, "#C98E52"); rrect(c, x + w / 2 - 24, y + 14, 12, 56, 4, "#C98E52")


def hava_ikon(c, kind, r, t=0.0):
    """kart icinde hava durumu simgesi (r: kart yaricapi)"""
    if kind == "kar":
        ell(c, 0, 0, r * .74, r * .74, "#BFD9FF")
        kit.snowflake(c, 0, 0, r * .52, t * 0.4, "#FFFFFF", r * .09)
    elif kind == "gunes":
        ell(c, 0, 0, r * .74, r * .74, "#BDE6FF")
        kit.sun(c, 0, 0, r * .30, t)
    else:
        ell(c, 0, 0, r * .74, r * .74, "#9FB0CC")
        kit.cloud_c(c, -r * .02, -r * .12, r / 150, "#FFFFFF", 1)
        for i, dx in enumerate((-.3, 0, .3)):
            k_ = (t * 1.2 + i * .33) % 1
            kit.raindrop(c, r * dx, r * (.28 + .22 * k_), r / 70, "#2E8BFF", 1 - k_ * .5)


# =============================================================== balkon (camasir ipi)
def balkon(cc):
    lin(cc, 0, 0, 0, 520, [(0, "#8FD3FF"), (1, "#FFF3DC")]); cc.rectangle(0, 0, W, 520); cc.fill()
    r = random.Random(5)
    for i in range(16):
        bx = i * 86 - 20; hh = 70 + r.random() * 90
        c1 = ("#FFC6D9", "#FFE0A6", "#C9E6FF", "#D7F2B8", "#E4D1FF")[i % 5]
        rrect(cc, bx, 480 - hh, 70, hh + 60, 4, c1)
        poly(cc, [(bx - 6, 480 - hh), (bx + 35, 480 - hh - 34), (bx + 76, 480 - hh)], mixc(c1, "#C0504D", .35))
        for wy in range(0, int(hh) - 30, 36):
            rrect(cc, bx + 12, 480 - hh + 18 + wy, 18, 18, 4, "#FFFFFF", .8); rrect(cc, bx + 40, 480 - hh + 18 + wy, 18, 18, 4, "#FFFFFF", .8)
    for i in range(3): ell(cc, 160 + i * 460, 120 + 20 * (i % 2), 90, 26, "#FFFFFF", .8)
    lin(cc, 0, 520, 0, H, [(0, "#FFE7B8"), (1, "#F1C88A")]); cc.rectangle(0, 520, W, H - 520); cc.fill()
    # korkuluk
    rrect(cc, 0, 470, W, 18, 0, "#FFFFFF"); rrect(cc, 0, 560, W, 18, 0, "#FFFFFF")
    for i in range(0, W, 46): rrect(cc, i + 12, 478, 14, 90, 7, "#FFFFFF", .95)
    rrect(cc, 0, 584, W, 8, 0, "#000000", .10)
    for i in range(0, W, 160): rrect(cc, i + 20, 600, 3, 130, 0, "#B98A52", .35)
    # direkler
    for px in (46, 1234):
        rrect(cc, px - 10, 130, 20, 450, 10, "#C98E52"); rrect(cc, px - 10, 130, 7, 450, 3, "#FFFFFF", .3); ell(cc, px, 130, 15, 15, "#E8B86A")


def mandal(c, x, y, s=1.0, k=1.0):
    """camasir mandali"""
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    rrect(c, -9, -4, 18, 40, 6, "#FFB04A"); rrect(c, -9, -4, 7, 40, 3, "#FFFFFF", .3); ell(c, 0, 4, 3.5, 3.5, "#C97A1A")
    c.restore()


def panel_hava(c, x, y, w, h, kind, t, lit=1.0):
    """sarki sahnesi icin cercevesiz hava paneli"""
    ell(c, x + w / 2, y + h + 12, w * .55, 9, "#000000", .10)
    rrect(c, x - 10, y - 10, w + 20, h + 20, 22, "#FFFFFF")
    c.save(); c.translate(x, y); c.save(); rr_path(c, 0, 0, w, h, 14); c.clip(); pencere_hava(c, kind, w, h, t); c.restore()
    if lit < 0.99:
        rr_path(c, 0, 0, w, h, 14); col(c, "#2A1B4A", .55 * (1 - lit)); c.fill()
    c.restore()
