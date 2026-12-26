"""26 Aralik - uzun video 4: Deniz Alti (balina, ahtapot, yengec, deniz yildizi, denizanasi) - denizalti gemisi duzeni."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X

def weed(c, t, x, y, h, color, ph):
    sw = math.sin(t * 1.5 + ph)
    curve(c, [(x, y), (x + 8 * sw, y - h * .33), (x - 10 * math.sin(t * 1.5 + ph + 1), y - h * .66), (x + 12 * math.sin(t * 1.5 + ph + 2), y - h)], color, 15)

def seabed(cc, floor="#E8C98A", dark="#C79A55"):
    cc.new_path(); cc.move_to(0, H)
    for px in range(0, W + 20, 20): cc.line_to(px, 620 + 22 * math.sin(px * 0.007 + 1) + 8 * math.sin(px * 0.02))
    cc.line_to(W, H); cc.close_path(); lin(cc, 0, 590, 0, H, [(0, floor), (1, dark)]); cc.fill()
    rng = random.Random(6)
    for i in range(40): ell(cc, rng.random() * W, 650 + rng.random() * 60, 3 + rng.random() * 6, 2 + rng.random() * 3, dark, .5)
    for rx, ry, rr in ((90, 640, 50), (1190, 650, 62), (640, 700, 30)):
        ball(cc, rx, ry, rr, rr * .6, "#8FA3B8", "#C5D3E2", "#5D7088")
    for cx_, cy_, cl in ((250, 660, "#FF7FA5"), (980, 668, "#FF9B5E"), (1100, 650, "#B98BFF")):
        for k in (-1, 0, 1):
            curve(cc, [(cx_, cy_), (cx_ + k * 14, cy_ - 22), (cx_ + k * 30, cy_ - 40), (cx_ + k * 34, cy_ - 62)], cl, 9)
            ell(cc, cx_ + k * 34, cy_ - 64, 9, 9, mixc(cl, "#FFFFFF", .3))

def sea(x, top="#6AD8FF", bot="#1668B0", floor="#E8C98A", dark="#C79A55", plants=True, key="a", glow=True):
    c, t = x.c, x.t
    def bg(cc):
        lin(cc, 0, 0, 0, H, [(0, top), (1, bot)]); cc.rectangle(0, 0, W, H); cc.fill()
        seabed(cc, floor, dark)
    layer(c, "z26_sea_" + key, bg)
    if glow:
        for i in range(5):
            a = 0.07 + 0.03 * math.sin(t * .8 + i)
            px = 120 + i * 270 + 30 * math.sin(t * .4 + i)
            poly(c, [(px - 30, 0), (px + 40, 0), (px + 190, 640), (px - 120, 640)], "#FFFFFF", a)
    if plants:
        for i, (wx, wh, wc) in enumerate(((60, 150, "#2EAD6B"), (150, 110, "#3DC27A"), (1130, 140, "#2EAD6B"), (1220, 170, "#4FD18A"), (860, 90, "#3DC27A"), (420, 100, "#2EAD6B"))):
            weed(c, t, wx, 690 - (i % 3) * 12, wh, wc, i)
    for i in range(16):
        u = (t * (0.05 + (i % 4) * 0.02) + i * 0.137) % 1
        ell(c, (i * 173) % W + 14 * math.sin(t * 2 + i), H + 20 - u * (H + 40), 4 + (i % 4) * 2, 4 + (i % 4) * 2, "#FFFFFF", .35)

def subm(c, f, x, y, s, t, mood="happy", mouth=0.0, look=(0, 0), tilt=0.0, light=False):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(tilt)
    if light:
        poly(c, [(150, -10), (150, 30), (640, 190), (640, -170)], "#FFF6B0", 0.28)
    rrect(c, -4, -150, 16, 70, 6, "#C9CFDD"); rrect(c, -4, -156, 56, 16, 6, "#C9CFDD")
    c.save(); c.translate(-182, 8); c.rotate(t * 9)
    for k in range(3):
        c.save(); c.rotate(k * 2.094); ell(c, 0, -26, 10, 28, "#9AA3B8"); c.restore()
    c.restore()
    ball(c, 0, 0, 175, 90, "#FFD43B", "#FFF3A8", "#E8A800")
    ball(c, 14, -78, 66, 38, "#FFC61F", "#FFE27A", "#D99A00")
    ell(c, 20, 6, 74, 74, "#FFFFFF", 1, "#B8860B", 8)
    c.save(); c.new_path(); c.arc(20, 6, 64, 0, 6.29); c.clip()
    lin(c, 0, -60, 0, 70, [(0, "#9FE0FF"), (1, "#53B6F0")]); c.rectangle(-60, -60, 160, 140); c.fill()
    k = 64 / 128 * 0.98
    pamuk(c, 20, 6 + 196 * k, k, t, mood, "down", mouth, look=look, shade=False)
    c.restore()
    for px in (-90, -130):
        ell(c, px, 14, 19, 19, "#FFFFFF", 1, "#B8860B", 5); ell(c, px, 14, 14, 14, "#8FD8FF")
    rrect(c, -150, 50, 300, 10, 5, "#E8A800", .6)
    c.restore()

def mavis(x, px, py, s=0.5, flip=False, color="#2E9BFF", fin="#7FD4FF", mouth=0.0):
    kit.fish(x.f, px, py + 6 * math.sin(x.t * 2.2 + px * .01), s, color, x.t, flip, fin, mouth)

def numtag(c, n, px, py, color, k=1.0):
    plate_text(c, str(n), px, py, 56, color, k)

# ------------------------------------------------------------ sahneler
def title_sea(title, sub_line, lines, accent):
    def fn(x):
        c, t = x.c, x.t
        camera(c, 1.1 - 0.1 * ease_io(seg(t, 0, 3.0)), W / 2, H * 0.55)
        sea(x, key="t")
        size = 100
        c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        while c.text_extents(title)[4] > 1100: size -= 4; c.set_font_size(size)
        total = c.text_extents(title)[4]; x0 = W / 2 - total / 2; n = 0
        cols = ["#FF4D6D", "#FF9F1C", "#F5B800", "#22B573", "#2E8BFF", "#9B5DE5"]
        for i, ch in enumerate(title):
            if ch == " ": continue
            adv = c.text_extents(title[:i])[4]; cw = c.text_extents(ch)[4]
            k = pop(t, 0.35 + i * 0.06, 0.5)
            if k > 0.03:
                c.save(); c.translate(x0 + adv + cw / 2, 165 + 7 * math.sin(t * 4 + i * 0.6)); c.scale(k, k)
                text(c, ch, 0, 4, size, "#0A2A55", a=0.25); text(c, ch, 0, 0, size, cols[n % 6], "#FFFFFF", 12); c.restore()
            n += 1
        plate_text(c, sub_line, W / 2, 268, 40, accent, pop(t, 1.6, 0.5))
        subm(c, x.f, 520 + 20 * math.sin(t * .9), 470 + 14 * math.sin(t * 1.4), 1.0, t, "happy", x.m)
        mavis(x, 900, 520, 0.7, True); mavis(x, 1040, 430, 0.45, True, "#FF9F43", "#FFD08A")
    return scene(lines, fn, lead=1.3, tail=0.8, sfx=[(0.35, "pop"), (0.6, "pop"), (0.85, "pop"), (1.6, "ding")])
s0 = title_sea("Deniz Altı", "Pamuk ve Maviş", ["Merhaba! Ben Pamuk.", "Denizaltı gemime bindim. Bugün deniz hayvanlarını tanıyacağız.", "Hazır mısın? Haydi dalıyoruz!"], "#1F6FB0")

L1 = ["Önce denizin yüzeyindeyiz.", "Ve şimdi dalıyoruz! Hop, aşağı, aşağı, aşağı!", "Bakın, burası denizin altı. Ne kadar güzel!"]
def f1(x):
    c, t = x.c, x.t
    dv = ease_io(seg(t, x.at(1) + 0.3, x.at(1) + 3.2))
    sea(x, key="d")
    sy = lerp(300, -140, dv)
    if sy > -130:
        c.save(); c.rectangle(0, 0, W, max(0, sy)); c.clip()
        lin(c, 0, 0, 0, 340, [(0, "#79C6FF"), (1, "#E4F6FF")]); c.rectangle(0, 0, W, 340); c.fill()
        ball(c, 1050, 110, 54, 54, "#FFD43B", "#FFF7B8", "#FFB224")
        for i, (cx_, cy_, s_) in enumerate(((200, 100, 1.0), (560, 60, .7), (820, 150, .55))): kit.cloud(c, cx_ + t * 8, cy_, s_)
        c.restore()
        col(c, "#2E8FE0", .65); c.new_path(); c.move_to(0, sy)
        for px in range(0, W + 20, 20): c.line_to(px, sy + 8 * math.sin(px * .03 + t * 2))
        c.line_to(W, sy + 40); c.line_to(0, sy + 40); c.close_path(); c.fill()
    suby = lerp(250, 410, dv) + 10 * math.sin(t * 1.5)
    subm(c, x.f, 640, suby, 1.15, t, "surprise" if 0.1 < dv < 0.9 else "happy", x.m, tilt=0.06 * math.sin(t * 1.2))
    if dv > 0.15:
        mavis(x, lerp(1300, 900, dv), 520, 0.6, True)
s1 = scene(L1, f1, gaps=[0.6, 0.6, 0.5], tail=1.4, sfx=[(1, "whoosh"), (2, "chime")], wipe="#4FC3F7")

# 2) balina
L2 = ["Bakın, dev gibi bir deniz hayvanı! Bu bir balina.", "Balina denizdeki en büyük hayvandır.", "Başındaki delikten su fışkırtır. Fışşş!", "Balina çok güzel şarkılar da söyler."]
def f2(x):
    c, t = x.c, x.t
    sea(x, key="w")
    sp = ease_io(seg(t, x.at(2) + 0.9, x.at(2) + 1.8)) * (1 - seg(t, x.end(2) + 1.0, x.end(2) + 2.0))
    bx = lerp(1500, 800, ease_out(seg(t, 0.2, x.end(0)))) + 10 * math.sin(t)
    balina(c, bx, 330, 1.25, t, x.m * 0.0, sp, True)
    if t > x.at(3) + 0.6:
        for i in range(5):
            u = ((t - x.at(3)) * 0.5 + i / 5) % 1
            text(c, "♪♫"[i % 2], 520 + i * 32, 260 - 120 * u, 46, ("#FFE066", "#FF9CC0", "#B9F2A0")[i % 3], "#1F4E7A", 3, a=1 - u)
    subm(c, x.f, 250, 520, 0.8, t, "surprise" if t < x.at(1) else "happy", x.m, look=(6, -3), tilt=-0.04, light=False)
    mavis(x, 400, 640, 0.5, False)
    tag(x, 0, "Balina", "#2E6FD0")
s2 = scene(L2, f2, gaps=[0.6, 0.7, 1.4, 0.5], tail=2.0, sfx=[(0, "whoosh"), (2, "splash")], wipe="#5B9BEB")

# 3) ahtapot
L3 = ["Bu da ahtapot! Ahtapotun sekiz kolu var.", "Hadi sayalım!", "Bir.", "İki.", "Üç.", "Dört.", "Beş.", "Altı.", "Yedi.", "Sekiz.", "Ahtapot kollarıyla merhaba diyor!"]
def f3(x):
    c, t = x.c, x.t
    sea(x, "#7B6BE8", "#1D2A7A", "#C9B6F0", "#8E7AC8", key="o")
    ox, oy, os_ = 640, 300, 1.35
    ahtapot(c, ox, oy, os_, t, x.m, 1.0 if t > x.at(10) else 0.0)
    for i in range(8):
        n = i + 1
        if t >= x.at(2 + i):
            a = -1 + i * 2 / 7; ph = t * 2.3 + i * 0.85
            tx_ = ox + (a * 150 + math.sin(ph + 1) * 22) * os_; ty_ = oy + 205 * os_ + 4
            plate_text(c, str(n), tx_, 618 + (i % 2) * 56, 40, "#7A3FB0", pop(t, x.at(2 + i), 0.35))
    subm(c, x.f, 150, 160, 0.6, t, "happy", x.m, look=(6, 3))
    mavis(x, 1130, 200, 0.55, True)
    tag(x, 0, "Ahtapot", "#9B3FC4")
s3 = scene(L3, f3, gaps=[0.6, 0.5] + [0.45] * 7 + [0.6, 0.5], tail=2.0, sfx=[(0, "pop")] + [(2 + i, "pop") for i in range(8)], wipe="#B792F0")

# 4) yengec
L4 = ["Bu yengeç! Yengeç yana yana yürür.", "İki kocaman kıskacı var. Kıskaçlarıyla tutar.", "Bakın, yengeç nasıl yürüyor! Yan yan, yan yan."]
def f4(x):
    c, t = x.c, x.t
    sea(x, "#7FE0E8", "#1A7FA8", "#F2DFA6", "#D4B26A", key="y")
    walk = seg(t, x.at(2) + 0.3, x.end(2) + 1.8)
    px_ = lerp(300, 980, ease_io(walk)) if t >= x.at(2) + 0.3 else 640
    snap = abs(math.sin(t * 5)) if x.at(1) < t < x.end(1) + 0.5 else 0.0
    yengec(c, px_, 640 + 10 * math.sin(t * 6) * (1 if 0 < walk < 1 else 0), 1.7, t, x.m * 0.0, snap)
    subm(c, x.f, 190, 190, 0.62, t, "happy", x.m, look=(6, 4))
    mavis(x, 1090, 200, 0.5, True, "#FFC23E", "#FFE08A")
    tag(x, 0, "Yengeç", "#D63F2A")
s4 = scene(L4, f4, gaps=[0.6, 0.7, 0.6], tail=1.8, sfx=[(0, "pop"), (1, "boing")], wipe="#FF7A5C")

# 5) deniz yildizi
L5 = ["Bu deniz yıldızı! Tam bir yıldıza benziyor.", "Beş kolu var. Haydi sayalım!", "Bir.", "İki.", "Üç.", "Dört.", "Beş.", "Deniz yıldızı kayanın üstünde dinleniyor."]
def f5(x):
    c, t = x.c, x.t
    sea(x, "#74D9C8", "#146A8E", "#F5E3B0", "#D9B873", key="s")
    ball(c, 640, 610, 330, 100, "#8FA3B8", "#C5D3E2", "#5D7088")
    sx_, sy_, ss = 640, 405, 1.5
    deniz_yildizi(c, sx_, sy_, ss, t, x.m * 0.0, 0.0)
    for i in range(5):
        if t >= x.at(2 + i):
            a = -math.pi / 2 + i * 2 * math.pi / 5
            numtag(c, i + 1, sx_ + math.cos(a) * 112 * ss * 1.0, sy_ + math.sin(a) * 112 * ss * 1.0 + (-10 if i == 0 else 0), "#C0592B", pop(t, x.at(2 + i), 0.35))
            twinkle(c, t, sx_ + math.cos(a) * 112 * ss * 1.18, sy_ + math.sin(a) * 112 * ss * 1.18, 20, "#FFF3A0", i)
    subm(c, x.f, 170, 180, 0.62, t, "happy", x.m, look=(6, 4))
    mavis(x, 1110, 220, 0.5, True)
    tag(x, 0, "Deniz Yıldızı", "#C0592B", 70)
s5 = scene(L5, f5, gaps=[0.6, 0.6, 0.45, 0.45, 0.45, 0.45, 0.45, 0.6], tail=2.0, sfx=[(0, "pop")] + [(2 + i, "pop") for i in range(5)], wipe="#FFB04A")

# 6) denizanasi
L6 = ["Bu da denizanası! Yumuşacık ve renkli.", "Yavaşça yüzer. Bir yukarı, bir aşağı.", "Işıl ışıl parlıyor! Çok güzel değil mi?"]
def f6(x):
    c, t = x.c, x.t
    sea(x, "#1B2A7A", "#05123A", "#2B3C8F", "#16205F", plants=False, key="j", glow=False)
    for i in range(40):
        ell(c, (i * 97) % W, (i * 61) % 560, 2, 2, "#9FD8FF", .3 + .5 * abs(math.sin(t * 1.4 + i)))
    for i, (jx, jy, js, jc) in enumerate(((640, 330, 1.55, "#F59CE0"), (240, 380, 0.85, "#9CE8F5"), (1060, 300, 1.0, "#FFE59C"), (900, 540, 0.6, "#B7F59C"))):
        anasi(c, jx + 20 * math.sin(t * .7 + i), jy + 40 * math.sin(t * 1.3 + i * 1.7), js, t + i, x.m * 0.0 if i else 0.0, jc)
    subm(c, x.f, 150, 640, 0.6, t, "surprise" if t < x.at(1) else "happy", x.m, look=(6, -5), light=True)
    mavis(x, 1150, 620, 0.5, True)
    tag(x, 0, "Denizanası", "#B0409B")
s6 = scene(L6, f6, gaps=[0.6, 0.7, 0.5], tail=2.2, sfx=[(0, "pop"), (2, "chime")], wipe="#9B5DE5")

# 7) quiz
L7 = ["Soru zamanı! Sekiz kolu olan hangisi?", "Evet! Ahtapotun sekiz kolu var.", "Peki en büyük hayvan hangisi?", "Doğru! En büyük hayvan balina.", "Yana yana kim yürür?", "Aferin! Yana yana yengeç yürür."]
SEAI = {"balina": (lambda c, cx, cy, r, t: balina(c, cx, cy + 4, r * .0034, t)), "ahtapot": (lambda c, cx, cy, r, t: ahtapot(c, cx, cy - r * .3, r * .0046, t)),
        "yengec": (lambda c, cx, cy, r, t: yengec(c, cx, cy + r * .36, r * .0054, t)), "yildiz": (lambda c, cx, cy, r, t: deniz_yildizi(c, cx, cy, r * .0062, t)),
        "anasi": (lambda c, cx, cy, r, t: anasi(c, cx, cy - r * .2, r * .0046, t))}
QR = [(0, 1, ["yengec", "ahtapot", "balina"], 1, "Sekiz kolu kimde?"), (2, 3, ["anasi", "balina", "yildiz"], 1, "En büyük kim?"), (4, 5, ["yildiz", "yengec", "ahtapot"], 1, "Yan yan kim yürür?")]
def f7(x):
    c, t = x.c, x.t
    sea(x, "#6AD8FF", "#2A8FD0", key="q", plants=False)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QR[g]
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 372, 150, lambda i, cx, cy, r, hl: SEAI[keys[i]](c, cx, cy, r, t), good, None, ttl, "#1F6FB0", 0)
    subm(c, x.f, 150, 640, 0.45, t, "happy", x.m)
s7 = scene(L7, f7, gaps=[0.6, 2.4, 0.8, 2.4, 0.8, 2.4], tail=1.4, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#FF8FB1")

# 8) sarki
L8 = ["Haydi deniz hayvanları şarkısını söyleyelim!", "Balina yüzer, fışş fışş fışş!", "Ahtapot sallanır, sekiz sekiz sekiz!", "Yengeç yürür, yan yan yan!", "Yıldız parlar, ışıl ışıl ışıl!", "Denizanası süzülür, yavaş yavaş yavaş!"]
def f8(x):
    c, t = x.c, x.t
    sea(x, "#6AD8FF", "#1668B0", key="m")
    cur = 0
    for j in range(1, 6):
        if t >= x.at(j): cur = j
    spots = [(150, 480), (410, 580), (670, 580), (920, 580), (1150, 500)]
    ords = [("balina", lambda c_, px, py, on: balina(c_, px, py - 60, 0.5, t, x.m * 0, 1.0 if on else 0.0)),
            ("ahtapot", lambda c_, px, py, on: ahtapot(c_, px, py - 140 - (16 * abs(math.sin(t * 6)) if on else 0), 0.82, t)),
            ("yengec", lambda c_, px, py, on: yengec(c_, px + (30 * math.sin(t * 6) if on else 0), py + 60, 1.0, t, 0, abs(math.sin(t * 6)) if on else 0)),
            ("yildiz", lambda c_, px, py, on: deniz_yildizi(c_, px, py - 30 - (16 * abs(math.sin(t * 6)) if on else 0), 1.0, t, 0, t if on else 0)),
            ("anasi", lambda c_, px, py, on: anasi(c_, px, py - 170 - 30 * math.sin(t * 1.5), 0.85, t))]
    for i, (key, fn) in enumerate(ords):
        fn(c, spots[i][0], spots[i][1], cur == i + 1)
        if cur == i + 1:
            for k in range(3):
                u = (t * 0.8 + k / 3) % 1
                text(c, "♪♫"[k % 2], spots[i][0] - 30 + k * 30, 330 - 100 * u, 44, "#FFE066", "#1F4E7A", 3, a=1 - u)
    subm(c, x.f, 640, 170 + 10 * math.sin(t * 2), 0.8, t, "laugh" if cur else "happy", x.m, tilt=0.05 * math.sin(t * 4))
s8 = scene(L8, f8, gaps=[1.0, 0.6, 0.6, 0.6, 0.6, 0.8], tail=2.4, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing"), (5, "boing")], wipe="#4FC3F7")

s9 = outro_scene(["Karaya döndük. Deniz altını gezmek çok güzeldi.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "yaz")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
EPISODES = [("20261226_u4_denizalti", SCENES, 1280, 720, 83)]

def cover(f):
    c = f.c; x = _X(f, 1.0)
    sea(x, key="c")
    balina(c, 860, 330, 1.0, 0.5, 0.0, 0.0, True)
    ahtapot(c, 250, 420, 0.8, 0.5); yengec(c, 560, 690, 1.15, 0.5, 0.0, 0.5); deniz_yildizi(c, 1010, 600, 1.0, 0.5); anasi(c, 1160, 420, 0.7, 0.5)
    subm(c, f, 700, 560, 0.7, 0.5, "laugh", 0.6)
COVERS = {"20261226_u4_denizalti": cover}
