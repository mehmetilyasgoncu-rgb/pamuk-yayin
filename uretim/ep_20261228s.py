"""28 Aralik - Short: Bu yavru kimin? (720x1280) civciv-tavuk, buzagi-inek, kuzu-koyun eslestirme quizi + kisa tekerleme.
Dikey dizilim: ustte yavru karti, altinda 3 satirlik secenek kartlari; dogru cevapta yavru anneye ucar."""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit
from obj_yavru import *
from ortak import dots, fly

VW, VH = 720, 1280
THEMES = {
    "a": ("#FFE2A6", "#FFF6DC", "#A6E27F", "#63C565"),
    "b": ("#9BD8FF", "#E6F6FF", "#9BDD7A", "#58BC5A"),
    "c": ("#FFC6DF", "#FFEFF6", "#B3E589", "#6CC866"),
    "d": ("#C9B8FF", "#F1ECFF", "#A9E18A", "#62C265"),
}


def bg(x, th):
    c, t = x.c, x.t
    top, bot, g1, g2 = THEMES[th]
    def draw(cc):
        lin(cc, 0, 0, 0, VH, [(0, top), (0.6, bot)]); cc.rectangle(0, 0, VW, VH); cc.fill()
        for base, amp, fr, ph, c1, c2 in ((900, 36, .008, 1.0, mixc(g1, "#FFFFFF", .35), g1), (990, 28, .011, 2.4, g1, g2)):
            cc.new_path(); cc.move_to(0, VH)
            for px in range(0, VW + 20, 20):
                cc.line_to(px, base + amp * math.sin(px * fr + ph))
            cc.line_to(VW, VH); cc.close_path(); lin(cc, 0, base - 60, 0, VH, [(0, c1), (1, c2)]); cc.fill()
        # cit
        for fx in range(-10, VW + 40, 62):
            rrect(cc, fx, 1030, 22, 100, 8, "#FFFFFF", .9)
        rrect(cc, -10, 1050, VW + 20, 16, 7, "#FFFFFF", .9); rrect(cc, -10, 1090, VW + 20, 16, 7, "#FFFFFF", .9)
    layer(c, "y28_bg_" + th, draw, w=VW, h=VH)
    for i, (cx, cy, s) in enumerate(((120, 250, .9), (560, 180, .7), (380, 420, .5))):
        kit.cloud(c, (cx + t * 11 * (1 + i * .3)) % (VW + 260) - 130, cy, s, .85)
    flowers(c, t, ((50, 1255, "#FF6B8B"), (680, 1250, "#FFD93B"), (610, 1268, "#C084FC")), 1.1)


def card_baby(c, key, kc, t, r, lift=0.0):
    """kartin icinde yavru (c, merkeze cevrilmis degil; cagiran translate yapar)"""
    sc, off = BABY_FIT[key]
    k = r / 145.0
    BABY[key](c, 0, off * k - lift, sc * k, t, 0)


ROWS = (535, 696, 857); RH = 146


def make_round(baby, opts, good, lines, th, first=False, wipe="#FF8FB1"):
    bname, aname = NAME[baby], NAME[opts[good]]
    def fn(x):
        c, t = x.c, x.t
        bg(x, th)
        oa, aa = x.at(1), x.at(2)
        ans = t >= aa
        L1 = x.cues.lens[1]
        # ---- baslik
        if not ans:
            fit_plate(c, "Bu yavru kimin?", 360, 112, 64, pop(t, 0.15), "#5B3FA8")
        else:
            fit_plate(c, f"{bname} ♥ {aname}", 360, 112, 64, pop(t, aa), "#1F9E5A")
        # ---- yavru karti
        kk = seg(t, aa + 0.55, aa + 1.35)
        kc = pop(t, 0.1, 0.45)
        if card(c, 360, 335, 140, kc, "#FFF8E8", "#2EC27E" if ans else "#FFB800"):
            c.save(); c.translate(360, 335)
            if kc > 0.03: c.scale(kc, kc)
            if kk < 0.01:
                lift = (abs(math.sin((t - 0.5) * 3.2)) * 9) if not ans else hop(t, aa, 46, 0.55, 1)[0]
                card_baby(c, baby, kc, t, 140, lift)
            else:
                kit.heart(c, 0, 0, 0.42 + 0.04 * math.sin(t * 6), "#FF6B8B")
            c.restore()
        if not ans and t > x.end(1):
            dots(c, t, x.end(1), 360, 506, "#5B3FA8", 3, 0.3)
        # ---- secenek satirlari
        for i, key in enumerate(opts):
            y0 = ROWS[i]; cyr = y0 + RH / 2
            k = pop(t, oa + L1 * (0.0, 0.34, 0.68)[i] - 0.05, 0.4)
            if k < 0.03: continue
            hl = ans and i == good; dim = ans and i != good
            c.save(); c.translate(360, cyr)
            z = k * (1.04 + 0.01 * math.sin(t * 8) if hl else 1.0)
            c.scale(z, z); c.translate(-360, -cyr)
            rrect(c, 66, y0 + 9, 600, RH, 42, "#000000", .13)
            rrect(c, 60, y0, 600, RH, 42, "#E9E6F1" if dim else "#FFF8E8", 1, "#2EC27E" if hl else ("#CFC8E0" if dim else "#FFB800"), 7)
            s_ = (RH - 26) / ADULT_H[key]
            ADULT[key](c, 170, y0 + RH - 10, s_, t, 0)
            if dim:
                rrect(c, 60, y0, 600, RH, 42, "#E9E6F1", .55)
            text(c, NAME[key], 290, cyr + 22, 64, "#1F9E5A" if hl else ("#A9A3BD" if dim else "#5B3FA8"), align="l")
            c.restore()
        # ---- yavru anneye ucar
        if kk >= 0.01:
            y0 = ROWS[good]
            p0 = (360, 335 + BABY_FIT[baby][1] * 140 / 145); p1 = (590, y0 + RH - 12)
            fx, fy = fly(kk, p0, p1, 150)
            s_land = 104 / BABY_H[baby]
            sc = lerp(BABY_FIT[baby][0], s_land, ease_io(kk))
            bob = 0.0 if kk < 1 else abs(math.sin((t - aa - 1.35) * 5)) * 7 * max(0, 1 - (t - aa - 1.35) / 1.5)
            BABY[baby](c, fx, fy - bob, sc, t, 0)
            if kk >= 1:
                kit.heart(c, 590, y0 + 4 - 6 * math.sin(t * 5), 0.2 * pop(t, aa + 1.35, 0.4), "#FF6B8B")
        if ans:
            confetti(c, t - aa, 360, 330, seed={"civciv": 11, "buzagi": 22, "kuzu": 33}[baby])
        # ---- Pamuk
        if not ans:
            pamuk(c, 140, 1240, 0.62, t, "think", "cheek", x.m, 0, 0)
        else:
            h_, sq_ = hop(t, aa + 0.1, 40, 0.5, 2)
            pamuk(c, 140, 1240, 0.62, t, "laugh", "up", x.m, h_, sq_)
    return scene(lines, fn, gaps=[0.2, 0.9, 0.2], lead=0.2, tail=0.65, sfx=[(2, "chime")], wipe=wipe, trans=not first)


# ---------------------------------------------------------------- 1) acilis
def intro(x):
    c, t = x.c, x.t
    bg(x, "a")
    fit_plate(c, "Bu yavru kimin?", 360, 190, 76, pop(t, 0.12), "#5B3FA8", 500)
    for i, key in enumerate(("civciv", "buzagi", "kuzu")):
        cx = 150 + i * 210; t0 = 0.25 + i * 0.4
        kc = pop(t, t0, 0.45)
        if card(c, cx, 470, 95, kc, "#FFF8E8", "#FFB800"):
            c.save(); c.translate(cx, 470)
            if kc > 0.03: c.scale(kc, kc)
            sc, off = BABY_FIT[key]; kk = 95 / 145.0
            BABY[key](c, 0, off * kk - abs(math.sin(t * 3 + i)) * 5, sc * kk, t, 0)
            c.restore()
        q = pop(t, t0 + 0.35, 0.4)
        if q > 0.03:
            text(c, "?", cx, 650 + 8 * math.sin(t * 4 + i), 110 * q, "#FFB800", "#FFFFFF", 7)
    e_ = x.end(0) - 0.7
    h_, sq_ = hop(t, e_, 36, 0.5, 1)
    pamuk(c, 360, 1215, 1.1, t, "happy", "wave" if t < e_ else "up", x.m, h_, sq_)
    if 0 < t - e_ < 2.4: confetti(c, t - e_, 360, 700, 36, seed=8)


s0 = scene(["Merhaba! Bu yavrular kimin?"], intro, gaps=[0.3], lead=0.2, tail=0.5, sfx=[(0, "pop")], trans=False)

s1 = make_round("civciv", ["tavuk", "inek", "koyun"], 0,
                ["Bu civciv kimin?", "Tavuk mu, inek mi, koyun mu?", "Evet! Annesi tavuk!"], "b", wipe="#4FC3F7")
s2 = make_round("buzagi", ["koyun", "tavuk", "inek"], 2,
                ["Peki bu buzağı kimin?", "Koyun mu, tavuk mu, inek mi?", "Doğru! Annesi inek!"], "c", wipe="#FF8FB1")
s3 = make_round("kuzu", ["inek", "koyun", "tavuk"], 1,
                ["Son soru! Bu kuzu kimin?", "İnek mi, koyun mu, tavuk mu?", "Bravo! Annesi koyun!"], "d", wipe="#C084FC")


# ---------------------------------------------------------------- 5) tekerleme
FAM = (("tavuk", "civciv"), ("inek", "buzagi"), ("koyun", "kuzu"))
RY = (190, 400, 610); RH2 = 190


def outro(x):
    c, t = x.c, x.t
    bg(x, "a")
    fit_plate(c, "Anne ♥ Yavru", 360, 112, 66, pop(t, 0.1), "#1F9E5A")
    last = x.at(3)
    for i, (m_, b_) in enumerate(FAM):
        y0 = RY[i]; cyr = y0 + RH2 / 2
        k = pop(t, 0.2 + i * 0.15, 0.4)
        if k < 0.03: continue
        act = x.at(i) <= t < x.at(i + 1) if i < 3 else False
        allact = t >= last
        hl = act or allact
        h_, sq_ = hop(t, x.at(i), 26, 0.5, 1) if i < 3 else (0, 0)
        c.save(); c.translate(360, cyr); c.scale(k, k); c.translate(-360, -cyr)
        rrect(c, 66, y0 + 9, 600, RH2, 46, "#000000", .13)
        rrect(c, 60, y0, 600, RH2, 46, "#FFF8E8", 1, "#2EC27E" if hl else "#FFB800", 7)
        ADULT[m_](c, 170, y0 + RH2 - 12 - h_, (RH2 - 30) / ADULT_H[m_], t, (0.45 + 0.4 * abs(math.sin(t * 13)) if act else 0))
        BABY[b_](c, 555, y0 + RH2 - 12 - h_ * 0.8, 120 / BABY_H[b_] * 1.0, t, 0)
        kit.heart(c, 362, cyr - 8 + 5 * math.sin(t * 4 + i), (0.34 + 0.06 * (1 if hl else 0)) * (1 + 0.08 * math.sin(t * 7)), "#FF6B8B")
        c.restore()
        if hl:
            for j in range(3):
                a_ = t * 1.4 + j * 2.1 + i
                twinkle(c, t, 360 + math.cos(a_) * 150, cyr - 70 + math.sin(a_ * 1.3) * 12, 16, ph=j + i)
    if t >= last:
        confetti(c, t - last, 360, 520, 70, seed=44)
    h_, sq_ = hop(t, last + 0.1, 40, 0.5, 2)
    pamuk(c, 360, 1240, 1.0, t, "laugh" if t >= last else "happy", "wave" if t >= last else "down", x.m, h_, sq_)


s4 = scene(["Tavuk, civcivini çok sever.", "İnek, buzağısını çok sever.", "Koyun, kuzusunu çok sever.", "Her anne yavrusunu sever!"],
           outro, gaps=[0.2, 0.2, 0.2, 0.3], lead=0.25, tail=0.9, sfx=[(3, "chime")], wipe="#FF8FB1")

SCENES = [s0, s1, s2, s3, s4]
EPISODES = [("20261228_s1_yavru", SCENES, VW, VH, 281205)]
