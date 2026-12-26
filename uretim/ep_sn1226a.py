"""26 Aralik - uzun video 1: Hayvanat Bahcesi (aslan, fil, zurafa, maymun, penguen)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
import sinema as SN

AH = {"aslan": 345, "fil": 305, "zurafa": 585, "maymun": 270, "penguen": 255}
AF = {"aslan": aslan, "fil": fil, "zurafa": zurafa, "maymun": maymun, "penguen": penguen}
NAMES = [("aslan", "Aslan", "#D9801F"), ("fil", "Fil", "#4F74B0"), ("zurafa", "Zürafa", "#B98010"), ("maymun", "Maymun", "#8A5A2E"), ("penguen", "Penguen", "#2E3A59")]
MEADOW = ((90, 668, "#FF6B8B"), (175, 702, "#FFFFFF"), (1110, 672, "#C084FC"), (1200, 704, "#FFD93B"))

def icon(c, key, cx, cy, r, t, **kw):
    s = 1.38 * r / AH[key]
    AF[key](c, cx, cy + 0.68 * r, s, t, **kw)

def acacia(c, x, y, s=1.0):
    rrect(c, x - 9 * s, y - 160 * s, 18 * s, 160 * s, 7 * s, "#8A5A32")
    for dx, dy, rx, ry in ((-86, -176, 92, 30), (14, -198, 112, 36), (88, -168, 82, 28)):
        ball(c, x + dx * s, y + dy * s, rx * s, ry * s, "#5FAE45", "#8CD66B", "#3F8A34")

def savana(x):
    c, t = x.c, x.t
    outdoor(c, t, "guz", sun_xy=(1100, 125), ground=470)
    layer(c, "z26_aca", lambda cc: (acacia(cc, 130, 520, .9), acacia(cc, 560, 490, .5)))

def jungle(x):
    c, t = x.c, x.t
    def bg(cc):
        lin(cc, 0, 0, 0, H, [(0, "#2F8F4C"), (0.55, "#8DDC84"), (1, "#4E9E3C")]); cc.rectangle(0, 0, W, H); cc.fill()
        for tx in (70, 330, 960, 1210):
            rrect(cc, tx - 28, 0, 56, H, 20, "#7A5230", 0.5)
        rng = random.Random(4)
        for i in range(22):
            kit.leaf(cc, rng.random() * W, rng.random() * 300, 1.3 + rng.random() * 1.1, ("#2F8E4A", "#3AA85A", "#52C06A")[i % 3], rng.random() * 6.28)
        cc.new_path(); cc.move_to(0, H)
        for px in range(0, W + 20, 20): cc.line_to(px, 600 + 18 * math.sin(px * 0.01 + 1))
        cc.line_to(W, H); cc.close_path(); lin(cc, 0, 580, 0, H, [(0, "#6FC24F"), (1, "#3B8A3A")]); cc.fill()
    layer(c, "z26_jungle", bg)

def pond(c, t, cx, cy, rx, ry):
    ell(c, cx, cy, rx, ry, "#5BBDF2"); ell(c, cx - rx * .2, cy - ry * .25, rx * .6, ry * .35, "#9BDCFF", .6)
    ell(c, cx + rx * .55, cy + 4, 18, 7, "#4FB85B")

def tallTree(c, t, x, y):
    rrect(c, x - 22, y - 480, 44, 480, 14, "#8A5A32")
    for dx, dy, r in ((-60, -470, 82), (30, -500, 96), (-110, -430, 66), (100, -440, 76), (0, -420, 80)):
        ball(c, x + dx + 3 * math.sin(t * 1.4 + dx), y + dy, r, r * .8, "#4FB54B", "#8CDD72", "#2F8A3A")

# --------------------------------------------------------------- sahneler
L0 = ["Merhaba! Ben Pamuk.", "Bugün hayvanat bahçesine gidiyoruz!", "Hazır mısın? Haydi gidelim!"]
s0 = title_scene("Hayvanat Bahçesi", "Pamuk ve Maviş", L0, "yaz", "#C0592B", sun_xy=None)

L1 = ["Bugün beş hayvan göreceğiz.", "Aslan, fil, zürafa, maymun ve penguen.", "Haydi, hayvanat bahçesine girelim!"]
def f1(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), W / 2, 420)
    outdoor(c, t, "yaz", ground=500)
    flowers(c, t, MEADOW)
    for px in (120, 1160): rrect(c, px - 14, 330, 28, 260, 10, "#8A5A32")
    rrect(c, 50, 100, 1180, 280, 30, "#F2C879", 1, "#B98040", 6)
    plate_text(c, "Bugünün hayvanları", W / 2, 152, 44, "#8A4B12", pop(t, 0.3))
    ts = [x.at(1) + x.cues.lens[1] * f for f in (0.02, 0.2, 0.4, 0.62, 0.82)]
    for i, (key, nm, cl) in enumerate(NAMES):
        k = pop(t, ts[i], 0.45); cx = 175 + i * 232
        act = ts[i] <= t < ts[i] + 0.9
        if card(c, cx, 250 - (14 * abs(math.sin((t - ts[i]) * 7)) if act else 0), 76, k, "#FFF8E8", cl if t >= ts[i] else "#FFB800"):
            c.save(); c.translate(cx, 250); c.scale(k, k); icon(c, key, 0, 0, 76, t); c.restore()
            plate_text(c, nm, cx, 352, 28, cl, k)
    go = seg(t, x.at(2) + 0.5, x.dur)
    pamuk(c, 330 + 1200 * go, 690, 0.9, t, "happy", "wave" if go == 0 else "down", x.m, walk=t * 10 if go > 0 else None)
    tospik(c, 960 + 1000 * go, 690, 0.85, t, 0, flip=True, walk=t * 9 if go > 0 else None)
s1 = scene(L1, f1, gaps=[0.6, 0.7, 0.6], tail=1.0, sfx=[(1, "pop"), (2, "chime")], wipe="#7ED65A")

# 2) aslan
L2 = ["İşte aslan! Aslan ormanların kralıdır.", "Yelesi gür ve sarıdır. Aslan çok güçlüdür.", "Aslan böyle kükrer. Aaarr!", "Sen de benimle kükre. Aaarr!"]
def f2(x):
    c, t = x.c, x.t
    rA = x.at(2) + x.cues.lens[2] * 0.5; rB = x.at(3) + x.cues.lens[3] * 0.5
    roaring = (rA < t < x.end(2) + 0.4) or (rB < t < x.end(3) + 0.4)
    z = 1 + 0.22 * ease_io(seg(t, x.at(1), x.at(2))) - 0.22 * ease_io(seg(t, x.end(2) + 0.6, x.at(3)))
    camera(c, z, 800 + (math.sin(t * 55) * 5 if roaring else 0), 440)
    savana(x)
    lm = x.m if roaring else 0.0
    aslan(c, 880, 655, 1.3, t, lm)
    if roaring:
        for i in range(3):
            u = (t * 1.7 + i / 3) % 1
            c.save(); col(c, "#FFFFFF", 0.75 * (1 - u)); c.set_line_width(9); c.new_path(); c.arc(882, 412, 90 + 320 * u, 0, 6.29); c.stroke(); c.restore()
    pamuk(c, 330, 660, 1.0, t, "surprise" if roaring else "happy", "cheek" if roaring else "point_r", 0.0 if roaring else x.m,
          tilt=-0.07 if roaring else 0.0, look=(4, 0))
    tag(x, 0, "Aslan", "#D9801F")
s2 = scene(L2, f2, gaps=[0.6, 0.6, 0.9, 0.5], tail=1.6, sfx=[(0, "pop")], wipe="#FFB04A")

# 3) fil
L3 = ["Bu kocaman hayvan bir fil!", "Fil çok büyüktür ve çok ağırdır.", "Uzun hortumuyla su içer, kendine duş yapar.", "Fil böyle ses çıkarır. Tuuut!"]
def f3(x):
    c, t = x.c, x.t
    outdoor(c, t, "yaz", sun_xy=(250, 120), ground=470)
    pond(c, t, 930, 672, 380, 46)
    tr = ease_io(seg(t, x.at(2) + 0.6, x.at(2) + 1.4)) * (1 - ease_io(seg(t, x.end(3) + 0.3, x.end(3) + 1.1)))
    trumpet = x.at(3) + x.cues.lens[3] * 0.5 < t < x.end(3) + 0.3
    fil(c, 910, 655, 1.35, t, 0.0, tr)
    tip = (910 + 118 * 1.35, 655 - 330 * 1.35)
    spraying = x.at(2) + 1.4 < t < x.at(3) + 0.2
    if spraying:
        for j in range(28):
            k = (t * 1.2 + j / 28) % 1
            px, py = fly(k, tip, (440 + 70 * math.sin(j * 2.3), 560 + 40 * math.cos(j * 1.7)), 200)
            ell(c, px, py, 7, 9, "#9BDCFF", 0.9)
    if trumpet:
        for i in range(3):
            u = (t * 1.7 + i / 3) % 1
            c.save(); col(c, "#FFFFFF", 0.7 * (1 - u)); c.set_line_width(8); c.new_path(); c.arc(tip[0], tip[1], 40 + 200 * u, 0, 6.29); c.stroke(); c.restore()
    wet = x.at(2) + 2.0 < t < x.end(3)
    pamuk(c, 330, 660, 1.0, t, "laugh" if wet else "happy", "up" if wet else "point_r", x.m, hop(t, x.at(2) + 2.0, 40, 0.5, 3)[0] if wet else 0)
    tag(x, 0, "Fil", "#4F74B0")
s3 = scene(L3, f3, gaps=[0.6, 0.6, 1.4, 0.5], tail=1.8, sfx=[(0, "pop"), (2, "splash")], wipe="#4FC3F7")

# 4) zurafa
L4 = ["Bakın, bu zürafa! Zürafa çok uzundur.", "Boynu o kadar uzun ki, yüksek ağaçların yapraklarını yer.", "Haydi biz de yukarı bakalım. Yukarı, yukarı, yukarı!", "Merhaba zürafa!"]
def f4(x):
    c, t = x.c, x.t
    kq = ease_io(seg(t, x.at(2), x.end(2) + 0.2)) * (1 - ease_io(seg(t, x.at(3), x.at(3) + 1.0)))
    camera(c, 1 + 0.4 * kq, lerp(640, 900, kq), lerp(480, 260, kq))
    outdoor(c, t, "gun", sun_xy=(200, 120), ground=470)
    tallTree(c, t, 1210, 660)
    nk = 0.55 + 0.45 * ease_io(seg(t, x.at(0) + 0.8, x.end(0) + 0.8))
    zurafa(c, 990, 660, 0.95, t, 0.0, nk)
    if x.at(1) + 1.2 < t < x.end(1) + 1.5:
        for i in range(4):
            u = ((t - x.at(1)) * 0.45 + i / 4) % 1
            kit.leaf(c, 1100 + i * 18 + 10 * math.sin(t * 3 + i), 280 + u * 300, 0.4, "#4DBB52", t * 2 + i)
    pamuk(c, 330, 660, 1.0, t, "surprise" if x.at(2) < t < x.end(2) else "happy", "point_r", x.m,
          look=(0, -7) if x.at(2) < t < x.end(2) else (3, 0), tilt=-0.05 if x.at(2) < t < x.end(2) else 0.0)
    tag(x, 0, "Zürafa", "#B98010")
s4 = scene(L4, f4, gaps=[0.6, 0.7, 0.7, 0.4], tail=1.8, sfx=[(0, "pop"), (3, "chime")], wipe="#FFD93B")

# 5) maymun
L5 = ["Şimdi ormana geldik. Orada bir maymun var!", "Maymun ağaçlara tırmanır ve dallarda sallanır.", "Maymunlar muzu çok sever. Bu muz senin olsun!", "Maymun böyle güler. İi i i i!"]
def f5(x):
    c, t = x.c, x.t
    jungle(x)
    ax_, ay_, L = 880, -20, 380; ms = 1.15; Lp = L + 245 * ms
    land0 = x.at(2) + 0.2; land1 = land0 + 0.7
    def pend(tt): return 0.5 * math.sin(tt * 1.6)
    th = pend(t) if t < land0 else pend(land0) * (0.5 + 0.5 * math.cos(min(1, (t - land0) / 2.0) * math.pi))
    c.save(); c.translate(ax_, ay_); c.rotate(th)
    curve(c, [(0, 0), (0, L * .33), (0, L * .66), (0, L)], "#3E7B2E", 10)
    if t < land0:
        maymun(c, 0, Lp, ms, t, 0.0, "up")
    c.restore()
    if t >= land0:
        th0 = pend(land0); p0 = (ax_ - Lp * math.sin(th0), ay_ + Lp * math.cos(th0))
        k = seg(t, land0, land1)
        mx, my = fly(k, p0, (930, 650), 120)
        eat = seg(t, x.at(3) - 1.0, x.at(3) + 2.0)
        if k < 1:
            maymun(c, mx, my, ms, t, 0.0, "up")
        else:
            def hb(cc):
                if eat < 1: banana(cc, 18, -150, 0.5, 0.5, min(1, eat * 1.0) * 0.8, t)
            laugh = x.m if t > x.at(3) else 0.0
            h_, sq = hop(t, x.at(3) + 0.3, 24, 0.5, 4)
            maymun(c, mx, my - h_, ms, t, laugh, "hold" if eat < 1 else "belly", hb)
    bt = seg(t, x.at(2) + 1.0, x.at(2) + 1.8)
    pamuk(c, 330, 660, 1.0, t, "happy", "point_r" if t > x.at(2) else "wave" if t < x.at(0) + 2 else "down", x.m, look=(4, -3))
    if 0 < bt < 1:
        bx, by = fly(bt, (400, 480), (930, 500), 200)
        banana(c, bx, by, 0.62, bt * 6, 0.0, t)
    elif bt == 0 and x.at(2) < t < x.at(2) + 1.0:
        banana(c, 400, 480, 0.62, 0, 0.0, t)
    tag(x, 0, "Maymun", "#8A5A2E")
s5 = scene(L5, f5, gaps=[0.6, 0.7, 0.6, 0.5], tail=2.0, sfx=[(0, "whoosh"), (2, "boing")], wipe="#52C06A")

# 6) penguen
L6 = ["Brr, hava çok soğuk! Burada bir penguen var.", "Penguen bir kuştur ama uçamaz. Yüzmeyi çok sever.", "Karnının üstünde buzda kayar. Vıııın! Kaydı!"]
def f6(x):
    c, t = x.c, x.t
    outdoor(c, t, "kis", sun_xy=(1120, 110), ground=470)
    def wat(cc):
        lin(cc, 0, 560, 0, H, [(0, "#8FDBFF"), (1, "#3C9FE8")]); cc.new_path(); cc.move_to(820, H)
        for px in range(820, W + 20, 20): cc.line_to(px, 570 + 6 * math.sin(px * .05))
        cc.line_to(W, H); cc.close_path(); cc.fill()
    layer(c, "z26_su", wat)
    for i in range(6): ell(c, 860 + i * 80 + 8 * math.sin(t * 2 + i), 600 + (i % 2) * 40, 26, 5, "#FFFFFF", .5)
    tS = x.at(2) + 1.3
    k1 = seg(t, tS, tS + 0.9); k2 = seg(t, tS + 0.9, tS + 1.6)
    flap = 0.2 + 0.6 * abs(math.sin(t * 5)) if x.at(1) < t < x.end(1) else 0.0
    if k2 <= 0:
        px_ = lerp(560, 830, ease_io(k1)); py_ = 650
        sl = 0 < k1 < 1
        penguen(c, px_, py_, 1.2, t, 0.0, 1.0 if sl else flap, 0.35 if sl else 0.0)
        if sl:
            for i in range(8): ell(c, px_ - 50 - i * 14, 662 - (i % 3) * 8, 9, 7, "#FFFFFF", .8 * (1 - i / 9))
    elif k2 < 1:
        px_ = lerp(830, 1010, k2); py_ = 650 - 130 * math.sin(k2 * math.pi)
        penguen(c, px_, py_, 1.2, t, 0.0, 1.0, 0.5 * (k2 - 0.5))
    else:
        c.save(); c.rectangle(0, 0, W, 640); c.clip()
        penguen(c, 1010, 718 + 6 * math.sin(t * 2), 1.2, t, 0.0, 0.5 + 0.3 * math.sin(t * 5), 0.0)
        c.restore()
    if t > tS + 1.6:
        u = t - tS - 1.6
        for i in range(14):
            a_ = -math.pi * (0.15 + 0.7 * i / 14); v = 150 + (i % 4) * 40
            if u < 0.9: ell(c, 1010 + math.cos(a_) * v * u, 640 + math.sin(a_) * v * u + 500 * u * u, 7, 9, "#BFE6FF", clamp(1 - u * 1.1))
        for r_ in range(2):
            rr_ = (u * 90 + r_ * 40) % 110
            c.save(); col(c, "#FFFFFF", 0.7 * (1 - rr_ / 110)); c.set_line_width(4); c.new_path(); c.save(); c.translate(1010, 642); c.scale(1, .22); c.arc(0, 0, 40 + rr_, 0, 6.29); c.restore(); c.stroke(); c.restore()
    pamuk(c, 300, 660, 1.0, t, "surprise" if t < x.at(1) else "happy", "belly" if t < x.at(1) + 1 else "point_r", x.m, scarf="#E8404F",
          tilt=0.03 * math.sin(t * 30) if t < x.at(1) else 0.0)
    tag(x, 0, "Penguen", "#2E3A59")
s6 = scene(L6, f6, gaps=[0.6, 0.6, 0.6], tail=2.4, sfx=[(0, "whoosh"), (2, "splash")], wipe="#8FDBFF")

# 7) soru zamani
L7 = ["Soru zamanı! Hangi hayvanın boynu çok uzun?", "Evet! Zürafanın boynu çok uzun.", "Peki hangisi kükrer?", "Doğru! Aslan kükrer.", "Hortumu olan hayvan hangisi?", "Aferin! Hortumu olan hayvan fil."]
QR = [(0, 1, ["fil", "zurafa", "aslan"], 1, "Boynu uzun?"), (2, 3, ["maymun", "aslan", "penguen"], 1, "Kim kükrer?"), (4, 5, ["penguen", "maymun", "fil"], 2, "Hortumu kimde?")]
def f7(x):
    c, t = x.c, x.t
    outdoor(c, t, "sabah", ground=540)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QR[g]
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 372, 150, lambda i, cx, cy, r, hl: icon(c, keys[i], cx, cy, r - 8, t), good, None, ttl, "#C0592B", 0)
    pamuk(c, 120, 700, 0.5, t, "happy", "up" if t > x.at(ai) else "down", x.m)
s7 = scene(L7, f7, gaps=[0.6, 2.4, 0.8, 2.4, 0.8, 2.4], tail=1.4, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#FF8FB1")

# 8) say
L8 = ["Şimdi say bakalım! Kaç hayvan gördük?", "Bir.", "İki.", "Üç.", "Dört.", "Beş.", "Beş hayvan gördük. Harikasın!"]
def f8(x):
    c, t = x.c, x.t
    outdoor(c, t, "gun", ground=520)
    for i, (key, nm, cl) in enumerate(NAMES):
        cx = 160 + i * 240; on = t >= x.at(i + 1); act = x.at(i + 1) <= t < x.at(i + 1) + 1.2
        cy = 350 - (26 * abs(math.sin((t - x.at(i + 1)) * 5)) if act else 0)
        if card(c, cx, cy, 108 * (1.12 if act else 1), 1.0, ring=cl if on else "#FFB800"):
            icon(c, key, cx, cy, 100 * (1.12 if act else 1), t)
        if on:
            plate_text(c, str(i + 1), cx, 548, 70, cl, pop(t, x.at(i + 1), 0.35))
    plate_text(c, "Hayvanlar", W / 2, 125, 66, "#C0592B", pop(t, 0.5))
    lift, sq = hop(t, x.at(6), 60, 0.5, 3)
    pamuk(c, 90, 710, 0.52, t, "happy", "up" if t > x.at(6) else "down", x.m, lift, sq)
    tospik(c, 1200, 712, 0.55, t, 0, flip=True)
    confetti(c, t - x.at(6), 640, 250, seed=61)
s8 = scene(L8, f8, gaps=[1.0, 1.1, 1.1, 1.1, 1.1, 1.0, 0.5], tail=1.6, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "chime")], wipe="#7ED65A")

# 9) sarki
L9 = ["Haydi hayvanlar şarkısı söyleyelim!", "Aslan kükrer, aaarr aaarr aaarr!", "Fil trompet çalar, tuuut tuuut tuuut!", "Zürafa uzar, yukarı yukarı yukarı!", "Maymun güler, ii ii ii ii!", "Penguen kayar, vıın vıın vıın!"]
def f9(x):
    c, t = x.c, x.t
    def stage(cc):
        lin(cc, 0, 0, 0, H, [(0, "#4B2E8F"), (1, "#C084FC")]); cc.rectangle(0, 0, W, H); cc.fill()
        for i in range(0, W, 64):
            poly(cc, [(i, 0), (i + 64, 0), (i + 32, 46)], ("#FF4D6D", "#FFD60A", "#2EC27E", "#2E9BFF")[(i // 64) % 4])
        lin(cc, 0, 560, 0, H, [(0, "#E8B070"), (1, "#B97F45")]); cc.rectangle(0, 560, W, 160); cc.fill()
        for i in range(0, W, 120): rrect(cc, i, 560, 4, 160, 2, "#8F5E2E", .5)
    layer(c, "z26_stage", stage)
    for i, sxp in enumerate((260, 520, 780, 1040)):
        a = 0.06 + 0.04 * math.sin(t * 2 + i)
        poly(c, [(sxp - 20, 0), (sxp + 20, 0), (sxp + 130, 620), (sxp - 130, 620)], "#FFFFFF", a)
    cur = 0
    for j in range(1, 6):
        if t >= x.at(j): cur = j
    for i, (key, nm, cl) in enumerate(NAMES):
        px = 330 + i * 215; on = cur == i + 1
        h_, sq = hop(t, x.at(i + 1) + x.cues.lens[i + 1] * 0.3, 34, 0.4, 3) if on else (0, 0)
        s = {"aslan": 0.6, "fil": 0.62, "zurafa": 0.42, "maymun": 0.78, "penguen": 0.84}[key]
        kw = {}
        if on and key in ("aslan", "fil", "maymun", "penguen"): kw = {"mouth": x.m}
        if key == "fil" and on: kw["trunk"] = 1.0
        if key == "maymun": kw["arms"] = "up" if on else "down"
        if key == "penguen" and on: kw["flap"] = 0.7
        AF[key](c, px, 560 - h_, s, t, **kw)
        if on:
            top = 560 - AH[key] * s
            for k in range(3):
                u = (t * 0.8 + k / 3) % 1
                text(c, "♪", px - 30 + k * 30, top - 20 - 90 * u, 40, "#FFE066", "#7A4B22", 3, a=1 - u)
    pamuk(c, 90, 706, 0.55, t, "laugh" if cur else "happy", "up" if cur else "wave", x.m, hop(t, 0.3, 30, 0.5, 8)[0] if cur else 0)
    tospik(c, 1210, 712, 0.5, t, 0, flip=True)
s9 = scene(L9, f9, gaps=[1.0, 0.6, 0.6, 0.6, 0.6, 0.8], tail=2.4, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing"), (5, "boing")], wipe="#C084FC")

s10 = outro_scene(["Hayvanat bahçesini gezmek çok eğlenceliydi.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "yaz")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
EPISODES = [("20261226_u1_hayvanat", SCENES, 1280, 720, 97)]

def cover(f):
    c = f.c
    outdoor(c, 1.0, "guz", sun_xy=(1190, 330), ground=480)
    aslan(c, 190, 640, 0.9, 0.5, 0.0); fil(c, 520, 650, 0.8, 0.4, 0.0, 1.0); zurafa(c, 800, 665, 0.55, 0.3, 0.0, 1.0)
    maymun(c, 1000, 665, 0.7, 0.5, 0.0, "up"); penguen(c, 1170, 680, 0.8, 0.4, 0.0, 0.5)
COVERS = {"20261226_u1_hayvanat": cover}
