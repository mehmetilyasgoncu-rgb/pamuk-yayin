"""26 Aralik ortak yardimcilar (sinema.py ustune)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
from hayvan import *
import kit
from kit import banana, balloon, bird, strawberry, orange, apple, carrot, heart, cat, grapes, cookie, umbrella, leaf, house, tree

def tag(x, i, s, color, size=82, y=112):
    c = x.c; c.save(); c.identity_matrix()
    plate_text(c, s, W / 2, y, size, color, pop(x.t, x.at(i) + 0.05))
    c.restore()

def fly(k, p0, p1, h=220):
    k = clamp(k); e = ease_io(k)
    return lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - h * 4 * k * (1 - k)

class _X:  # kapak icin sahte baglam
    def __init__(s, f, t=1.0): s.f, s.c, s.t = f, f.c, t

def dots(c, t, t0, cx, cy, color="#5B3FA8", n=3, step=0.6):
    """dusunme noktalari: t0'dan sonra sirayla dolar"""
    if t < t0: return
    for i in range(n):
        ell(c, cx - (n - 1) * 25 + i * 50, cy, 15, 15, color if int((t - t0) / step) >= i else "#FFFFFF")

def quiz_cards(x, qi, ai, n, cx_list, cy, r, draw_fn, good, colors, title, tcolor, show_from):
    """n kartli soru: draw_fn(i, cx, cy, r, active)"""
    c, t = x.c, x.t
    ans = t > x.at(ai)
    for i in range(n):
        k = pop(t, x.at(qi) - 0.2 + i * 0.14)
        hl = ans and i == good
        cx = cx_list[i]; yy = cy - (18 * abs(math.sin(t * 6)) if hl else 0)
        rr = r * (1.1 if hl else 1.0)
        if card(c, cx, yy, rr, k, "#E7E4EF" if ans and not hl else "#FFF7E8", "#2EC27E" if hl else "#FFB800"):
            c.save(); c.translate(cx, yy); c.scale(k, k)
            draw_fn(i, 0, 0, rr, hl)
            c.restore()
        if hl:
            for j in range(5):
                a = t * 1.5 + j * 1.256
                twinkle(c, t, cx + math.cos(a) * (rr + 40), yy + math.sin(a) * (rr + 36), 20, ph=j)
    plate_text(c, title, W / 2, 118, 62, tcolor, pop(t, x.at(qi) - 0.2))
    if ans: confetti(c, t - x.at(ai), cx_list[good], cy - 60, seed=50 + qi)
    if not ans and t > x.end(qi): dots(c, t, x.end(qi), W / 2, 640, tcolor)
