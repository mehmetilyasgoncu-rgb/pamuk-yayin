"""26 Aralik - Short: Kac tane? Deniz hayvanlarini sayalim (720x1280)"""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ep_sn1226d import subm, weed

VW, VH = 720, 1280
def bg(x):
    c, t = x.c, x.t
    def b(cc):
        lin(cc, 0, 0, 0, VH, [(0, "#74DBFF"), (1, "#1668B0")]); cc.rectangle(0, 0, VW, VH); cc.fill()
        cc.new_path(); cc.move_to(0, VH)
        for px in range(0, VW + 20, 20): cc.line_to(px, 1130 + 14 * math.sin(px * 0.012 + 1))
        cc.line_to(VW, VH); cc.close_path(); lin(cc, 0, 1100, 0, VH, [(0, "#EBCB8D"), (1, "#C79A55")]); cc.fill()
    layer(c, "z26_sbg", b, VW, VH)
    for i in range(4):
        px = 80 + i * 190 + 30 * math.sin(t * .4 + i)
        poly(c, [(px - 30, 0), (px + 40, 0), (px + 170, 1100), (px - 120, 1100)], "#FFFFFF", .07 + .03 * math.sin(t * .8 + i))
    for i, (wx, wh, wc) in enumerate(((40, 160, "#2EAD6B"), (110, 110, "#3DC27A"), (640, 150, "#2EAD6B"), (690, 120, "#4FD18A"))):
        weed(c, t, wx, 1170 - (i % 2) * 10, wh, wc, i)
    for i in range(14):
        u = (t * (0.05 + (i % 4) * 0.02) + i * 0.137) % 1
        ell(c, (i * 131) % VW + 12 * math.sin(t * 2 + i), VH + 20 - u * (VH + 40), 4 + (i % 4) * 2, 4 + (i % 4) * 2, "#FFFFFF", .35)

def count_scene(lines, title, items, draw_one, color, wipe, first=False):
    n = len(items)
    def fn(x):
        c, t = x.c, x.t
        bg(x)
        plate_text(c, title, 360, 200, 70, color, pop(t, 0.25))
        for i, (px, py) in enumerate(items):
            k = pop(t, 0.1 + i * 0.12, 0.45)
            if k > 0.03:
                c.save(); c.translate(px, py); c.scale(k, k); draw_one(c, t, i, x); c.restore()
            st = x.at(1 + i)
            if t >= st:
                kk = pop(t, st, 0.35)
                plate_text(c, str(i + 1), px, py - 165, 70, color, kk)
                if st <= t < st + 0.7: twinkle(c, t, px + 80, py - 100, 24, "#FFF3A0", i)
        fin = x.at(n + 1)
        if t >= fin:
            plate_text(c, str(n), 360, 1050, 150, color, pop(t, fin, 0.45))
            confetti(c, t - fin, 360, 900, seed=n * 7)
        subm(c, x.f, 150, 1205, 0.42, t, "happy", x.m)
        kit.fish(x.f, 560 + 20 * math.sin(t * 1.3), 1190 + 8 * math.sin(t * 2.2), 0.55, "#2E9BFF", t, True, "#7FD4FF")
    return scene(lines, fn, gaps=[0.55] + [0.5] * n + [0.4], lead=0.2 if first else 0.35, tail=0.9, sfx=[(1 + i, "pop") for i in range(n)] + [(n + 1, "chime")], wipe=wipe, trans=not first)

def one_star(c, t, i, x): deniz_yildizi(c, 0, 0, 1.05, t, 0.0, (i - 1) * 0.2)
def one_crab(c, t, i, x): yengec(c, 0, 60, 0.92, t, 0.0, abs(math.sin(t * 4 + i)))

s1 = count_scene(["Kaç deniz yıldızı var? Birlikte sayalım!", "Bir.", "İki.", "Üç.", "Üç deniz yıldızı!"], "Kaç yıldız?", [(190, 600), (530, 600), (360, 830)], one_star, "#C0592B", "#FFB04A", True)
s2 = count_scene(["Peki kaç yengeç var? Say bakalım!", "Bir.", "İki.", "Üç.", "Dört.", "Dört yengeç!"], "Kaç yengeç?", [(190, 590), (530, 590), (190, 840), (530, 840)], one_crab, "#D63F2A", "#FF7A5C")

SCENES = [s1, s2]
EPISODES = [("20261226_s1_say", SCENES, VW, VH, 17)]
