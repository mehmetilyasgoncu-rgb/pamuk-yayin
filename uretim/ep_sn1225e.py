"""25 Aralik - Short: Bu golge kimin? (720x1280)"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
from kit import balloon
from ep_sn1225a import havuc

def kelebek(c, t):
    fl = 0.9 + 0.1 * math.sin(t * 7)
    c.save(); c.scale(6.0, 6.0)
    for sx in (-1, 1):
        ball(c, sx * 19 * fl, -9, 19 * fl, 16, "#FF6FB0")
        ball(c, sx * 14 * fl, 11, 13 * fl, 11, "#FFB0D4")
    ell(c, 0, 0, 4, 18, INK)
    curve(c, [(0, -15), (-2, -25), (-7, -29), (-10, -29)], INK, 2)
    curve(c, [(0, -15), (2, -25), (7, -29), (10, -29)], INK, 2)
    c.restore()

VW, VH = 720, 1280
def bg(x):
    c, t = x.c, x.t
    lin(c, 0, 0, 0, VH, [(0, "#7CC6FF"), (0.7, "#E2F5FF")]); c.rectangle(0, 0, VW, VH); c.fill()
    for i, (cx, cy, s) in enumerate(((120, 330, .9), (560, 250, .7), (380, 420, .55))):
        kit.cloud(c, (cx + t * 12 * (1 + i * .3)) % (VW + 260) - 130, cy, s)
    c.new_path(); c.move_to(0, VH)
    for px in range(0, VW + 20, 20): c.line_to(px, 1030 + 22 * math.sin(px * 0.012 + 1))
    c.line_to(VW, VH); c.close_path(); lin(c, 0, 1000, 0, VH, [(0, "#8FDD6E"), (1, "#3FA443")]); c.fill()
    flowers(c, t, ((60, 1200, "#FF6B8B"), (660, 1190, "#FFD93B"), (600, 1250, "#C084FC"), (150, 1255, "#FFFFFF")), 1.2)

def reveal(x, drawfn, k):
    """k=0 golge, k=1 renkli"""
    c = x.c
    c.push_group(); drawfn(); pat = c.pop_group()
    if k > 0:
        c.save(); c.set_source(pat); c.paint_with_alpha(k); c.restore()
    if k < 1:
        c.save(); c.set_source_rgba(0.17, 0.13, 0.30, 1 - k); c.mask(pat); c.restore()

def round_scene(lines, name, drawfn, color, wipe, first=False):
    def fn(x):
        c, t = x.c, x.t
        bg(x)
        ans = x.at(1)
        k = seg(t, ans, ans + 0.35)
        card(c, 360, 600, 300, pop(t, 0.15, 0.4), "#FFF8E8", "#2EC27E" if k > 0 else "#FFB800")
        bounce = 1 + 0.08 * math.sin(min(math.pi, max(0, (t - ans) * 7)))
        c.save(); c.translate(360, 600); c.scale(bounce, bounce); reveal(x, lambda: drawfn(x), k); c.restore()
        plate_text(c, name if k > 0 else "Bu gölge kimin?", 360, 185, 60 if k == 0 else 84, color if k > 0 else "#5B3FA8", pop(t, ans if k > 0 else 0.3))
        if k == 0 and t > x.end(0):
            for i in range(3):
                ell(c, 310 + i * 50, 960, 16, 16, "#5B3FA8" if int((t - x.end(0)) / 0.55) >= i else "#FFFFFF")
        if k == 0:
            for i in range(3):
                text(c, "?", 130 + i * 230, 320 + 14 * math.sin(t * 4 + i), 70, "#FFB800", "#FFFFFF", 7)
        confetti(c, t - ans, 360, 450, seed=len(name))
        if name != "Pamuk!":
            pamuk(c, 150, 1215, 0.72, t, "laugh" if k > 0 else "think", "up" if k > 0 else "cheek", x.m, hop(t, ans, 50, 0.45, 2)[0])
        else:
            fishbowl(x.f, 160, 1140, 80, t)
        if name != "Kaplumbağa!":
            tospik(c, 540, 1205, 0.78, t, 0, flip=True)
        else:
            fishbowl(x.f, 560, 1140, 80, t)
    return scene(lines, fn, gaps=[1.8, 0.3], lead=0.35 if not first else 0.2, tail=0.7, sfx=[(1, "chime")], wipe=wipe, trans=not first)

s1 = round_scene(["Bu gölge kimin? Tahmin et!", "Havuç!"], "Havuç!", lambda x: havuc(x.c, 0, 15, 2.1, x.t), "#E86F0C", "#FFB04A", True)
s2 = round_scene(["Peki bu kimin gölgesi?", "Kaplumbağa!"], "Kaplumbağa!", lambda x: tospik(x.c, 0, 130, 1.75, x.t, 0), "#1F9E72", "#4FC3F7")
s3 = round_scene(["Bu uçan şey ne olabilir?", "Kelebek!"], "Kelebek!", lambda x: kelebek(x.c, x.t), "#D6337C", "#C084FC")
s4 = round_scene(["Son gölge! Uzun kulakları var.", "Pamuk! Yani ben!"], "Pamuk!", lambda x: pamuk(x.c, 0, 225, 1.4, x.t, "laugh", "wave", 0, shade=False), "#D6337C", "#FF8FB1")

SCENES = [s1, s2, s3, s4]
EPISODES = [("20261225_s1_golge", SCENES, VW, VH, 14)]
