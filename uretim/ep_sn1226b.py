"""26 Aralik - uzun video 2: Vucudumuz (goz, kulak, burun, agiz, el, ayak) - Pamuk buyuk plan."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X

PX, PY, PS = 640, 704, 1.66
def wp(lx, ly): return PX + lx * PS, PY + ly * PS

def studio(x):
    c, t = x.c, x.t
    def bg(cc):
        lin(cc, 0, 0, 0, H, [(0, "#EAD9FF"), (1, "#FFE6F2")]); cc.rectangle(0, 0, W, H); cc.fill()
        rng = random.Random(9)
        for i in range(28):
            r_ = 14 + rng.random() * 44
            ell(cc, rng.random() * W, rng.random() * 590, r_, r_, ("#FFFFFF", "#FFD9EC", "#D6E8FF", "#FFF2B8")[i % 4], .5)
        lin(cc, 0, 600, 0, H, [(0, "#D9C2F5"), (1, "#B79BE8")]); cc.rectangle(0, 600, W, 120); cc.fill()
        rrect(cc, 0, 592, W, 14, 6, "#F3E8FF")
    layer(c, "z26_studio", bg)
    for i, (sx, sy) in enumerate(((140, 140), (1150, 120), (260, 420), (1040, 440))):
        twinkle(c, t * 0.7, sx, sy, 18, ph=i)

# ------------------------------------------------------------ ikonlar
def ic_goz(c, cx, cy, r, t=0.0):
    ell(c, cx, cy, r * .8, r * .5, "#FFFFFF", 1, "#B9B2D6", 4)
    ball(c, cx, cy, r * .36, r * .36, "#5BB8FF", "#A8DBFF", "#2E7FD0")
    ell(c, cx, cy, r * .18, r * .18, INK); ell(c, cx + r * .09, cy - r * .1, r * .07, r * .07, "#FFFFFF")
    for k in (-1, 0, 1):
        curve(c, [(cx + k * r * .32, cy - r * .42), (cx + k * r * .36, cy - r * .52), (cx + k * r * .4, cy - r * .56), (cx + k * r * .44, cy - r * .6)], INK, 3)

def ic_kulak(c, cx, cy, r, t=0.0):
    ball(c, cx, cy, r * .42, r * .74, "#FFFFFF", line="#D8D3EA", lw=4)
    ball(c, cx, cy + r * .06, r * .22, r * .54, "#FFB3CB", "#FFD6E4", "#F58FB0")

def ic_burun(c, cx, cy, r, t=0.0):
    ball(c, cx, cy, r * .4, r * .3, "#FF6F9C", "#FFB0C8", "#E4517F")
    for sx in (-1, 1):
        curve(c, [(cx + sx * r * .5, cy - r * .1), (cx + sx * r * .7, cy - r * .12), (cx + sx * r * .85, cy - r * .02), (cx + sx * r * .95, cy - r * .06)], "#A79FC4", 3)
        curve(c, [(cx + sx * r * .5, cy + r * .08), (cx + sx * r * .7, cy + r * .12), (cx + sx * r * .85, cy + r * .2), (cx + sx * r * .95, cy + r * .22)], "#A79FC4", 3)

def ic_agiz(c, cx, cy, r, t=0.0):
    ell(c, cx, cy, r * .6, r * .36, "#C2395E"); ell(c, cx, cy + r * .12, r * .34, r * .16, "#FF7C9E")
    rrect(c, cx - r * .2, cy - r * .34, r * .4, r * .15, 4, "#FFFFFF")

def ic_ayak(c, cx, cy, r, t=0.0):
    ball(c, cx, cy + r * .12, r * .6, r * .36, "#FFFFFF", line="#D8D3EA", lw=4)
    ell(c, cx, cy + r * .16, r * .34, r * .18, "#FFC6D8")
    for k in (-1, 0, 1): ball(c, cx + k * r * .3, cy - r * .22, r * .15, r * .13, "#FFFFFF", line="#D8D3EA", lw=3)

FING = [(-50, 18, -1.1, 70, 21), (-32, -30, -0.28, 100, 18), (-6, -40, -0.02, 112, 18.5), (20, -36, 0.2, 102, 17.5), (42, -24, 0.42, 78, 15.5)]
def el(c, x, y, s=1.0, rot=0.0, flip=False, hl=-1, tint="#FFFFFF"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    for i, (bx, by, ang, ln, w) in enumerate(FING):
        c.save(); c.translate(bx, by); c.rotate(ang); g = 1.12 if i == hl else 1.0
        ball(c, 0, -ln / 2, w * g, ln / 2 * g, "#FFF3A8" if i == hl else tint, dark="#DAD3EE", line="#D8D3EA", lw=3)
        ell(c, 0, -ln + 10, w * .5, 7, "#FFD0DC"); c.restore()
    ball(c, 0, 16, 58, 64, tint, dark="#DED7F0", line="#D8D3EA", lw=3)
    ball(c, 0, 30, 30, 26, "#FFF2F6", "#FFFFFF", "#FFE0EA")
    c.restore()

PARTS = [("goz", "Göz", "#2E7FD0", ic_goz), ("kulak", "Kulak", "#D6337C", ic_kulak), ("burun", "Burun", "#D94A7B", ic_burun),
         ("agiz", "Ağız", "#C2395E", ic_agiz), ("el", "El", "#7A55C8", lambda c, cx, cy, r, t=0: el(c, cx, cy + r * .1, r / 120)), ("ayak", "Ayak", "#2E9E6B", ic_ayak)]
PD = {k: (nm, cl, fn) for k, nm, cl, fn in PARTS}

def corner(c, t, x, cl, fn):
    k = pop(t, x.at(0))
    if k < 0.03: return
    c.save(); c.identity_matrix(); card(c, 1130, 160, 76, k, "#FFF8E8", cl); c.translate(1130, 160); c.scale(k, k); fn(c, 0, 0, 76); c.restore()

def label(c, key, cx, cy, r):
    PD[key][2](c, cx, cy, r)

# ------------------------------------------------------------ sahneler
s0 = title_scene("Vücudumuz", "Pamuk ve Maviş", ["Merhaba! Ben Pamuk.", "Bugün vücudumuzu tanıyacağız.", "Gözlerimiz, kulaklarımız, burnumuz... Hepsi çok önemli!"], "yaz", "#7A55C8")

L1 = ["Bak, bu benim vücudum.", "Başım, kollarım ve ayaklarım var.", "Haydi, önce yüzüme yakından bakalım!"]
def f1(x):
    c, t = x.c, x.t
    studio(x)
    lift, sq = hop(t, x.at(2) + 0.6, 40, 0.5, 2)
    pamuk(c, PX, PY, PS, t, "happy", "wave" if t < x.at(1) else "down", x.m, lift, sq)
    ts = [x.at(1) + x.cues.lens[1] * f for f in (0.05, 0.4, 0.78)]
    items = [("Baş", wp(60, -215), (1010, 190), "#D6337C"), ("Kol", wp(96, -120), (1070, 390), "#2E7FD0"), ("Ayak", wp(52, -8), (1000, 600), "#2E9E6B")]
    for i, (nm, tip, pos, cl) in enumerate(items):
        k = pop(t, ts[i], 0.4)
        if k > 0.02:
            curve(c, [pos, (pos[0] - 60, pos[1]), (tip[0] + 60, tip[1]), tip], cl, 5, k)
            ell(c, tip[0], tip[1], 9 * k, 9 * k, cl)
            plate_text(c, nm, pos[0] + 60, pos[1] + 18, 44, cl, k)
s1 = scene(L1, f1, gaps=[0.7, 0.8, 0.5], tail=1.2, sfx=[(1, "pop")], wipe="#C084FC")

# 2) goz
L2 = ["Bunlar benim gözlerim.", "Gözlerimizle görürüz.", "Bak, bir kelebek geliyor! Gözlerim onu takip ediyor.", "Sen de gözlerinle etrafa bak!"]
def f2(x):
    c, t = x.c, x.t
    z = 1 + 1.2 * ease_io(seg(t, 0.2, 1.4)) - 0.9 * ease_io(seg(t, x.end(3) - 0.2, x.end(3) + 1.0))
    ex, ey = wp(0, -190)
    camera(c, z, ex, ey + 10)
    studio(x)
    bt = x.at(2) + 0.2
    u = clamp((t - bt) / 4.2)
    bx = lerp(360, 930, ease_io(u)); by = 300 + 90 * math.sin(u * 5)
    lk = (clamp((bx - 640) / 60, -1, 1) * 7, clamp((by - 360) / 60, -1, 1) * 6) if 0 < u < 1 else (0, 0)
    pamuk(c, PX, PY, PS, t, "happy", "down", x.m * 0.0 + (x.m if t > x.at(1) else 0), look=lk, shade=False)
    if 0 < u < 1:
        butterfly(c, t, bx, by, "#FF8FC0", 0.3, 0.1, 0.1, 1.5)
    tag(x, 0, "Göz", "#2E7FD0", 70, 112)
    corner(c, t, x, "#2E7FD0", ic_goz)
s2 = scene(L2, f2, gaps=[0.6, 0.7, 0.7, 0.5], tail=1.6, sfx=[(0, "pop"), (2, "chime")], wipe="#5BB8FF")

# 3) kulak
L3 = ["Bunlar benim kulaklarım.", "Kulaklarımızla duyarız.", "Şşş, dinle! Bir müzik sesi geliyor.", "Çok güzel bir şarkı!"]
def radio(c, x, y, s, t, on):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -120, 180, 120, 22, "#FF8A5B", 1, "#C95A30", 5); rrect(c, -70, -100, 90, 70, 10, "#FFE9C8")
    ell(c, 50, -76, 20, 20, "#FFFFFF", 1, "#C95A30", 4); ell(c, 50, -36, 14, 14, "#FFD93B", 1, "#C95A30", 3)
    curve(c, [(-60, -120), (-30, -170), (20, -190), (50, -210)], "#7A7A8C", 4)
    for i in range(5): rrect(c, -64 + i * 16, -86 - (16 * abs(math.sin(t * 7 + i)) if on else 0) + 16, 8, 14 + (16 * abs(math.sin(t * 7 + i)) if on else 0), 3, "#E8553D")
    c.restore()
def f3(x):
    c, t = x.c, x.t
    on = t > x.at(2)
    z = 1 + 0.7 * ease_io(seg(t, 0.2, 1.2)) - 0.45 * ease_io(seg(t, x.at(2) - 0.3, x.at(2) + 0.6))
    camera(c, z, 640, lerp(230, 330, seg(t, x.at(2) - 0.3, x.at(2) + 0.6)))
    studio(x)
    radio(c, 400, 440, 1.25, t, on)
    listening = t > x.at(2) + 0.8
    pamuk(c, PX, PY, PS, t, "calm" if listening else "happy", "down", x.m, tilt=0.06 * math.sin(t * 2.5) if listening else 0.0, shade=False)
    if on:
        for i in range(9):
            u = ((t - x.at(2)) * 0.5 + i / 9) % 1
            side = -1 if i % 2 == 0 else 1
            ex_, ey_ = wp(side * 34, -300)
            nx_, ny_ = fly(u, (400, 330), (ex_, ey_), 140)
            text(c, "♪♫"[i % 2], nx_, ny_, 54, ("#FF4D6D", "#2E9BFF", "#2EC27E", "#9B5DE5")[i % 4], "#FFFFFF", 4, a=0.95 * (1 - u * 0.4))
    tag(x, 0, "Kulak", "#D6337C", 70, 112)
    corner(c, t, x, "#D6337C", ic_kulak)
s3 = scene(L3, f3, gaps=[0.6, 0.7, 0.7, 0.5], tail=2.2, sfx=[(0, "pop"), (2, "ding")], wipe="#FF8FB1")

# 4) burun
L4 = ["Bu da benim burnum.", "Burnumuzla koklarız.", "Bu çiçek çok güzel kokuyor! Hmm!", "Sen de bir çiçek kokla."]
def f4(x):
    c, t = x.c, x.t
    nx, ny = wp(0, -171)
    z = 1 + 2.0 * ease_io(seg(t, 0.2, 1.3)) - 1.0 * ease_io(seg(t, x.end(3) - 0.2, x.end(3) + 1.0))
    camera(c, z, nx, ny + 8)
    studio(x)
    k = ease_io(seg(t, x.at(2) - 0.2, x.at(2) + 1.2))
    fx, fy = lerp(930, nx + 55, k), lerp(560, ny + 124, k)
    sniff = t > x.at(2) + 0.9
    pamuk(c, PX, PY, PS, t, "calm" if sniff else "happy", "down", x.m, shade=False, tilt=0.03 * math.sin(t * 9) if sniff else 0.0)
    if t > x.at(2) - 0.2:
        flowers(c, t, ((fx, fy, "#FF6B8B"),), 2.6)
    if sniff:
        for i in range(5):
            u = (t * 0.7 + i / 5) % 1
            ox = nx + 40 + u * 20
            curve(c, [(ox + 90 - u * 60, ny + 90 - u * 30 + i * 6 - 20), (ox + 60 - u * 40, ny + 70 - u * 30 + i * 6 - 20), (ox + 80 - u * 40, ny + 50 - u * 30 + i * 6 - 20), (ox + 40 - u * 30, ny + 30 - u * 20 + i * 6 - 20)], "#FF9CC0", 4, 0.7 * math.sin(u * math.pi))
        for i in range(4): kit.heart(c, nx - 30 + i * 22, ny - 60 - ((t * 40 + i * 30) % 90), 0.18, "#FF6B8B")
    tag(x, 0, "Burun", "#D94A7B", 70, 112)
    corner(c, t, x, "#D94A7B", ic_burun)
s4 = scene(L4, f4, gaps=[0.6, 0.7, 0.8, 0.5], tail=1.6, sfx=[(0, "pop"), (2, "chime")], wipe="#FF9CC0")

# 5) agiz
L5 = ["Bu benim ağzım.", "Ağzımızla yemek yer, konuşur ve şarkı söyleriz.", "Mmm! Bu çilek çok lezzetli.", "Yemekten sonra dişlerimizi fırçalamayı unutmayalım!"]
def f5(x):
    c, t = x.c, x.t
    mx, my = wp(0, -158)
    z = 1 + 1.4 * ease_io(seg(t, 0.2, 1.3)) - 0.7 * ease_io(seg(t, x.end(3) - 0.2, x.end(3) + 1.0))
    camera(c, z, mx, my - 10)
    studio(x)
    eat0 = x.at(2) + 0.1
    k = ease_io(seg(t, eat0, eat0 + 1.0))
    sx_, sy_ = lerp(900, mx, k), lerp(330, my - 2, k)
    chew = x.at(2) + 1.1 < t < x.end(2) + 0.2
    mo = x.m if not chew and t < eat0 + 0.6 or t > x.at(3) else (0.35 + 0.3 * math.sin(t * 12) if chew else 0.7 * seg(t, eat0 + 0.5, eat0 + 1.0))
    pamuk(c, PX, PY, PS, t, "laugh" if t > x.end(2) else "happy", "down", mo, shade=False)
    if t > eat0 - 0.3 and k < 1:
        strawberry(c, sx_, sy_, 1.3 * (1 - 0.25 * k), t)
    if chew:
        for i in range(4): kit.heart(c, mx - 50 + i * 34, my - 90 - ((t * 50 + i * 25) % 80), 0.2, "#FF6B8B")
    tag(x, 0, "Ağız", "#C2395E", 70, 112)
    corner(c, t, x, "#C2395E", ic_agiz)
s5 = scene(L5, f5, gaps=[0.6, 0.7, 0.9, 0.5], tail=1.6, sfx=[(0, "pop"), (2, "boing")], wipe="#FF6B8B")

# 6) el
L6 = ["Bunlar benim ellerim. Her elimde beş parmak var.", "Bir, iki, üç, dört, beş!", "Ellerimizle tutar, çizer ve el çırparız.", "Haydi, birlikte alkışlayalım!"]
def f6(x):
    c, t = x.c, x.t
    studio(x)
    d1 = x.cues.lens[1]
    n = sum(1 for j in range(5) if t >= x.at(1) + d1 * (0.02 + j * 0.19))
    cl = t > x.at(3) + 0.8
    ap = ease_io(seg(t, x.at(3) + 0.5, x.at(3) + 1.0))
    sep = 0.0
    if cl: sep = abs(math.sin((t - x.at(3) - 0.8) * 4.0))
    if t < x.at(2) - 0.2:
        if pop(t, 0.3) > 0.03: el(c, 640, 400, 2.1 * pop(t, 0.3), 0.0, False, n - 1 if n else -1)
        for j in range(n):
            bx, by, ang, ln, w = FING[j]
            tx_ = 640 + (bx + math.sin(ang) * ln) * 2.1; ty_ = 400 + (by - math.cos(ang) * ln) * 2.1
            plate_text(c, str(j + 1), tx_, ty_ - 32, 46, "#7A55C8", pop(t, x.at(1) + d1 * (0.02 + j * 0.19), 0.3))
    else:
        for sg in (-1, 1):
            gx = 640 + sg * (60 + 330 * (sep if cl else 0.6))
            el(c, gx, 400 - 10 * math.sin(t * 3 + sg), 1.9, sg * -0.5, sg > 0)
        if cl and sep < 0.12:
            for i in range(6):
                a = i * 1.047 + t * 3
                twinkle(c, t, 640 + math.cos(a) * 90, 330 + math.sin(a) * 70, 22, "#FFD93B", i)
    tag(x, 0, "El", "#7A55C8", 70, 112)
    pamuk(c, 140, 700, 0.8, t, "laugh" if cl else "happy", "up" if cl else "wave", x.m, hop(t, x.at(3) + 0.8, 30, 0.5, 6)[0] if cl else 0)
    tospik(c, 1150, 700, 0.8, t, 0, flip=True)
s6 = scene(L6, f6, gaps=[0.7, 0.9, 0.8, 0.6], tail=2.6, sfx=[(0, "pop"), (3, "chime")], wipe="#B792F0")

# 7) ayak
L7 = ["Bunlar benim ayaklarım.", "Ayaklarımızla yürür, koşar ve zıplarız.", "Önce yürüyorum. Tap, tap, tap!", "Şimdi koşuyorum! Şimdi de zıplıyorum. Hop, hop, hop!"]
def f7(x):
    c, t = x.c, x.t
    kz = ease_io(seg(t, x.at(2) - 0.4, x.at(2) + 0.4))
    z = 1 + 1.3 * ease_io(seg(t, 0.2, 1.2)) - 1.3 * kz
    camera(c, z, lerp(200, 640, kz), lerp(610, 420, kz))
    outdoor(c, t, "bahar", ground=470)
    flowers(c, t, ((90, 668, "#FF6B8B"), (175, 702, "#FFFFFF"), (1110, 672, "#C084FC"), (1200, 704, "#FFD93B")))
    w0 = x.at(2) + 0.2; w1 = x.end(2); r0 = x.at(3) + 0.1; r1 = x.at(3) + x.cues.lens[3] * 0.55
    if t < w0: px_, walk = 200, None
    elif t < w1: px_, walk = lerp(200, 640, ease_io(seg(t, w0, w1))), t * 9
    elif t < r0: px_, walk = 640, None
    elif t < r1: px_, walk = lerp(640, 1100, seg(t, r0, r1)), t * 16
    else: px_, walk = 1100, None
    for p in range(260, 1100, 62):
        if p < px_ - 30: ell(c, p, 692, 12, 6, "#F3A9C0", .75)
    lift, sq = hop(t, r1 + 0.1, 90, 0.5, 3)
    pamuk(c, px_, 664, 1.15, t, "laugh" if t > r1 else "happy", "down" if (walk or t < w0) else "up", x.m, lift, sq, walk=walk, tilt=0.1 if (walk and t > r0) else 0.0)
    tag(x, 0, "Ayak", "#2E9E6B", 70, 112)
    corner(c, t, x, "#2E9E6B", ic_ayak)
s7 = scene(L7, f7, gaps=[0.6, 0.7, 0.7, 0.5], tail=2.2, sfx=[(0, "pop"), (3, "boing")], wipe="#7ED65A")

# 8) Pamuk der ki
L8 = ["Şimdi bir oyun oynayalım. Pamuk der ki!", "Pamuk der ki: gözlerini kapat!", "Pamuk der ki: kulaklarını göster!", "Pamuk der ki: burnuna dokun!", "Pamuk der ki: ellerini çırp!", "Pamuk der ki: zıpla!", "Harika oynadın!"]
GAME = [("goz", "eyes", "calm"), ("kulak", "up", "happy"), ("burun", "point_r", "happy"), ("el", "up", "laugh"), ("ayak", "down", "laugh")]
def f8(x):
    c, t = x.c, x.t
    studio(x)
    cur = -1
    for j in range(5):
        if t >= x.at(j + 1): cur = j
    key, arms, mood = GAME[cur] if cur >= 0 else (None, "wave", "happy")
    jump = cur == 4
    lift, sq = hop(t, x.at(5) + x.cues.lens[5] * 0.55, 80, 0.45, 3) if jump else (0, 0)
    if cur == 3: lift = 30 * abs(math.sin(t * 8))
    pamuk(c, 520, 700, 1.5, t, mood, arms, x.m, lift, sq, shade=True)
    if key:
        nm, cl, fn = PD[key]
        k = pop(t, x.at(cur + 1) + 0.2)
        if k > 0.03:
            card(c, 1080, 330, 150, k, "#FFF8E8", cl)
            c.save(); c.translate(1080, 330); c.scale(k, k); fn(c, 0, 0, 150); c.restore()
            plate_text(c, nm, 1080, 540, 54, cl, k)
    else:
        plate_text(c, "Pamuk der ki", 1000, 300, 60, "#7A55C8", pop(t, 0.5))
    if cur == 5 or t > x.at(6): confetti(c, t - x.at(6), 520, 300, seed=44)
    tospik(c, 1180, 700, 0.7, t, 0, flip=True)
s8 = scene(L8, f8, gaps=[0.8, 2.6, 2.6, 2.6, 2.6, 2.8, 0.5], tail=1.6, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "boing"), (6, "chime")], wipe="#C084FC")

# 9) quiz
L9 = ["Soru zamanı! Hangisiyle koklarız?", "Evet! Burnumuzla koklarız.", "Peki hangisiyle görürüz?", "Doğru! Gözlerimizle görürüz.", "Hangisiyle duyarız?", "Aferin! Kulaklarımızla duyarız."]
QR = [(0, 1, ["goz", "burun", "kulak"], 1, "Hangisiyle koklarız?"), (2, 3, ["kulak", "goz", "agiz"], 1, "Hangisiyle görürüz?"), (4, 5, ["el", "ayak", "kulak"], 2, "Hangisiyle duyarız?")]
def f9(x):
    c, t = x.c, x.t
    outdoor(c, t, "sabah", ground=540)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QR[g]
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 372, 150, lambda i, cx, cy, r, hl: label(c, keys[i], cx, cy, r - 10), good, None, ttl, "#7A55C8", 0)
    pamuk(c, 120, 700, 0.5, t, "happy", "up" if t > x.at(ai) else "down", x.m)
s9 = scene(L9, f9, gaps=[0.6, 2.4, 0.8, 2.4, 0.8, 2.4], tail=1.4, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#FF8FB1")

# 10) sarki
L10 = ["Haydi vücudumuz şarkısını söyleyelim!", "Gözlerim görür, bak bak bak!", "Kulağım duyar, dinle dinle dinle!", "Burnum koklar, hmm hmm hmm!", "Ağzım güler, ha ha ha!", "Ellerim çırpar, çat çat çat!"]
SONG = ["goz", "kulak", "burun", "agiz", "el"]
def f10(x):
    c, t = x.c, x.t
    def disco(cc):
        lin(cc, 0, 0, 0, H, [(0, "#3A2E8F"), (1, "#E27AC8")]); cc.rectangle(0, 0, W, H); cc.fill()
        lin(cc, 0, 600, 0, H, [(0, "#8E5BD6"), (1, "#5B3FA8")]); cc.rectangle(0, 600, W, 120); cc.fill()
    layer(c, "z26_disco", disco)
    for i in range(8):
        a = t * 0.8 + i * 0.785
        poly(c, [(640, -20), (640 + math.cos(a) * 900 - 40, 700), (640 + math.cos(a) * 900 + 40, 700)], ("#FFE066", "#7FD6FF", "#FF9CC0", "#B9F2A0")[i % 4], 0.10)
    cur = 0
    for j in range(1, 6):
        if t >= x.at(j): cur = j
    for i, key in enumerate(SONG):
        px_ = (150, 300, 1000, 1150, 640)[i]; py_ = (300, 520, 520, 300, 160)[i]
        on = cur == i + 1
        nm, cl, fn = PD[key]
        card(c, px_, py_, 84 * (1.25 if on else 1.0), 1.0, "#FFF8E8", cl)
        fn(c, px_, py_, 84 * (1.25 if on else 1.0))
    arms = {0: "wave", 1: "point_r", 2: "up", 3: "cheek", 4: "belly", 5: "up"}[cur]
    mood = "laugh" if cur else "happy"
    lift, sq = hop(t, x.at(cur) + 0.2, 50, 0.45, 4) if cur else (0, 0)
    pamuk(c, 640, 690, 1.15, t, mood, arms, x.m, lift, sq, tilt=0.07 * math.sin(t * 5))
    if cur:
        for k in range(3):
            u = (t * 0.7 + k / 3) % 1
            text(c, "♪♫"[k % 2], 560 + k * 80, 300 - 140 * u, 50, "#FFE066", "#7A4B22", 3, a=1 - u)
s10 = scene(L10, f10, gaps=[1.0, 0.7, 0.7, 0.7, 0.7, 0.8], tail=2.4, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing"), (5, "boing")], wipe="#C084FC")

s11 = outro_scene(["Vücudumuzu tanımak çok güzel.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "yaz")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
EPISODES = [("20261226_u2_vucudumuz", SCENES, 1280, 720, 61)]

def cover(f):
    c = f.c; x = _X(f)
    studio(x)
    pamuk(c, 330, 722, 1.32, 1.0, "laugh", "up", 0.6)
    for i, (key, ang) in enumerate((("goz", 0), ("kulak", 1), ("burun", 2), ("agiz", 3), ("el", 4))):
        nm, cl, fn = PD[key]
        px_, py_ = ((740, 400), (950, 400), (1160, 400), (845, 590), (1055, 590))[i]
        card(c, px_, py_, 82, 1.0, "#FFF8E8", cl); fn(c, px_, py_, 82)
COVERS = {"20261226_u2_vucudumuz": cover}
