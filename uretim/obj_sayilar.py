"""27 Aralik - Sayilar 11-20: onluk cerceve, sayi kartlari, gol sahnesi (baska dosyalari degistirmez)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *

NW = {10: "On", 11: "On bir", 12: "On iki", 13: "On üç", 14: "On dört", 15: "On beş", 16: "On altı", 17: "On yedi", 18: "On sekiz", 19: "On dokuz", 20: "Yirmi"}
RB = ["#FF4D6D", "#FF9F1C", "#F5C400", "#2EC27E", "#2E9BFF", "#9B5DE5"]
BCOL = ["#FF4D6D", "#2E9BFF", "#FFC928", "#2EC27E", "#FF8FB1", "#FF9F1C", "#9B5DE5"]

def bg_pano(cc):
    lin(cc, 0, 0, 0, H, [(0, "#1D5B72"), (1, "#2C8C8E")]); cc.rectangle(0, 0, W, H); cc.fill()
    poly(cc, [(0, 0), (520, 0), (220, H), (0, H)], "#FFFFFF", 0.04)
    poly(cc, [(900, 0), (1280, 0), (1280, H), (1000, H)], "#FFFFFF", 0.035)
    r = random.Random(4)
    for i in range(44):
        ell(cc, r.random() * W, r.random() * 610, 3 + r.random() * 6, 3 + r.random() * 6, "#FFFFFF", 0.10)
    rrect(cc, 0, 648, W, 80, 0, "#C9965A"); rrect(cc, 0, 638, W, 18, 6, "#E0B27A")
    for i, cl in enumerate(("#FFFFFF", "#FFE066", "#FF9CC0")):
        rrect(cc, 1010 + i * 36, 626, 26, 12, 5, cl)

def bg_gol(cc):
    lin(cc, 0, 0, 0, 400, [(0, "#9BDCFF"), (1, "#EAF8FF")]); cc.rectangle(0, 0, W, 400); cc.fill()
    for k, (bx, bs) in enumerate(((120, 1.3), (460, 0.9), (800, 1.2), (1130, 1.0))):
        ell(cc, bx, 372, 150 * bs, 52 * bs, "#7DD36B"); ell(cc, bx + 60 * bs, 378, 120 * bs, 40 * bs, "#6BC85C")
    lin(cc, 0, 372, 0, H, [(0, "#79D6F5"), (1, "#2C8FD6")]); cc.rectangle(0, 372, W, H - 372); cc.fill()
    r = random.Random(7)
    for i in range(30):
        ell(cc, r.random() * W, 400 + r.random() * 300, 24 + r.random() * 50, 3 + r.random() * 3, "#FFFFFF", 0.22)
    ell(cc, 120, 372, 6, 6, "#00000000", 0)
    for sx, sy in ((90, 140), (1140, 110)):
        kit.cloud(cc, sx, sy, 0.9, 0.9)

def bg_sahne2(cc):
    lin(cc, 0, 0, 0, H, [(0, "#2B1F7A"), (1, "#C45BC0")]); cc.rectangle(0, 0, W, H); cc.fill()
    lin(cc, 0, 610, 0, H, [(0, "#7B52C9"), (1, "#4F3598")]); cc.rectangle(0, 610, W, 110); cc.fill()
    rrect(cc, 0, 600, W, 14, 5, "#C9A5FF")
    r = random.Random(12)
    for i in range(50):
        ell(cc, r.random() * W, r.random() * 560, 1.5 + r.random() * 2.5, 1.5 + r.random() * 2.5, "#FFFFFF", 0.5)

# ------------------------------------------------------------------ onluk cerceve
def it_star(c, i, cell, t):
    star(c, 0, 1, cell * 0.43, "#FFD43B", 0.0, "#E8A800", 3); ell(c, -cell * 0.1, -cell * 0.12, cell * 0.07, cell * 0.05, "#FFFFFF", 0.7)

def it_apple(c, i, cell, t): apple(c, 0, 4, cell * 0.0056, "#E8283C", t)
def it_balloon(c, i, cell, t): balloon(c, 0, -2, cell * 0.0047, BCOL[i % 7], 0, False)
def it_cookie(c, i, cell, t): cookie(c, 0, 0, cell * 0.0049, t)
def it_straw(c, i, cell, t): strawberry(c, 0, 2, cell * 0.0043, t)

def tenframe(c, t, cx, cy, cell, times, draw_item, ring="#FFFFFF"):
    """2 satir x 5 sutun. times[i] = i. hucrenin dolma zamani (None: bos). (cx,cy)=cerceve merkezi."""
    w = 5 * cell; h = 2 * cell
    rrect(c, cx - w / 2 - 9, cy - h / 2 - 9, w + 18, h + 18, 20, "#FFFFFF", 0.10, ring, 5)
    for i in range(10):
        r_, c_ = divmod(i, 5)
        x0 = cx - w / 2 + c_ * cell; y0 = cy - h / 2 + r_ * cell
        rrect(c, x0 + 3, y0 + 3, cell - 6, cell - 6, 11, "#FFFFFF", 0.10, ring, 2.5)
        ti = times[i]
        if ti is not None:
            k = pop(t, ti, 0.4)
            if k > 0.03:
                c.save(); c.translate(x0 + cell / 2, y0 + cell / 2); c.scale(k, k); draw_item(c, i, cell, t); c.restore()

def num_tile(c, cx, cy, w, h, n, color, k=1.0, lit=0.0, word=True):
    if k <= 0.03: return
    c.save(); c.translate(cx, cy); c.scale(k * (1 + 0.08 * lit), k * (1 + 0.08 * lit))
    if lit > 0.02: ell(c, 0, 0, w * 0.78, h * 0.78, "#FFF3A0", 0.5 * lit)
    rrect(c, -w / 2 + 5, -h / 2 + 8, w, h, 22, "#000000", 0.18)
    rrect(c, -w / 2, -h / 2, w, h, 22, color, 1, "#FFFFFF", 6)
    ell(c, -w * 0.2, -h * 0.34, w * 0.2, h * 0.07, "#FFFFFF", 0.25)
    text(c, str(n), 0, h * (0.12 if word else 0.22), h * (0.5 if word else 0.62), "#FFFFFF", "#00000030", 3)
    if word:
        text(c, NW[n], 0, h * 0.38, h * 0.17, "#FFFFFF")
    c.restore()

def stone(c, cx, cy, n, k=1.0, lit=0.0):
    if k <= 0.03: return
    c.save(); c.translate(cx, cy); c.scale(k * (1 + 0.1 * lit), k * (1 + 0.1 * lit))
    ell(c, 0, 12, 92, 30, "#1F6FA8", 0.35)
    kit.rgrad_ell(c, 0, 0, 84, 34, "#E9E4F5" if lit < 0.5 else "#FFF3A0", "#A29BC0")
    text(c, str(n), 0, 14, 44, "#5B3FA8" if lit < 0.5 else "#E0457B")
    c.restore()
