"""25 Aralik - uzun video 3: Elma Agacinin Dort Mevsimi (ilkbahar, yaz, sonbahar, kis)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
from kit import apple, snowman, umbrella, bird

def tag(x, i, s, color, size=80, y=108):
    c = x.c; c.save(); c.identity_matrix()
    plate_text(c, s, W / 2, y, size, color, pop(x.t, x.at(i) + 0.05))
    c.restore()

def fly(k, p0, p1, h=220):
    k = clamp(k); e = ease_io(k)
    return lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - h * 4 * k * (1 - k)

CROWN = ((0, -300, 120), (-105, -255, 92), (105, -255, 92), (-55, -350, 88), (60, -352, 86), (0, -235, 110))
SPOTS = ((-110, -270), (-45, -335), (50, -360), (112, -280), (0, -268), (-70, -215), (78, -215), (8, -325), (-135, -235), (140, -240))

def atree(c, x, y, season, t, s=1.0, blossom=1.0, apples=0, asize=1.0, skip=()):
    """(x,y)=govde tabani"""
    c.save(); c.translate(x, y); shadow(c, 0, 0, 170 * s, 0.2); c.scale(s, s)
    c.new_path(); c.move_to(-42, 4); c.curve_to(-22, -40, -26, -130, -30, -210); c.line_to(30, -210); c.curve_to(26, -130, 22, -40, 46, 4); c.close_path()
    lin(c, -40, 0, 40, 0, [(0, "#A9713F"), (1, "#74482A")]); c.fill()
    for ex, ey in ((-95, -285), (90, -290), (-40, -350), (45, -345)):
        curve(c, [(0, -180), (ex * 0.2, -230), (ex * 0.7, ey + 40), (ex, ey)], "#8A5832", 20)
    if season != "kis":
        base = {"bahar": "#7FD65C", "yaz": "#35A843", "guz": "#E8922E"}[season]
        for i, (dx, dy, r) in enumerate(CROWN):
            col_ = base if season != "guz" else ("#E8922E", "#D9552F", "#F0B332")[i % 3]
            ball(c, dx + math.sin(t * 1.5 + i) * 3, dy, r, r * 0.88, col_)
        if season == "bahar":
            for i, (bx, by) in enumerate(SPOTS + ((-90, -310), (100, -325), (30, -250), (-20, -380))):
                k = clamp(blossom * 2 - i * 0.07)
                if k <= 0.02: continue
                for j in range(5):
                    a = j * 1.2566 + i
                    ell(c, bx + math.cos(a) * 10 * k, by + math.sin(a) * 10 * k, 9 * k, 9 * k, "#FFD0E2")
                ell(c, bx, by, 6 * k, 6 * k, "#FFC928")
        for i in range(apples):
            if i in skip: continue
            ax, ay = SPOTS[i]
            apple(c, ax + math.sin(t * 2 + i) * 2, ay + 12, 0.36 * asize, "#E8283C" if season == "guz" else "#8FCB3C")
    else:
        for i, (dx, dy, r) in enumerate(((-95, -288, 30), (90, -292, 30), (-40, -352, 26), (45, -347, 26), (0, -215, 34))):
            ball(c, dx, dy, r, r * 0.55, "#FFFFFF", "#FFFFFF", "#C9DCF5")
    c.restore()

def land(x, pal, sun=True, clouds=True):
    c, t = x.c, x.t
    outdoor(c, t, pal, sun_xy=(1140, 112) if sun else None, clouds=clouds)

def rain(c, t, n=70, seed=2):
    rng = random.Random(seed)
    for i in range(n):
        x = rng.random() * W; y = (rng.random() * H + t * 420) % H
        kit.raindrop(c, x, y, 0.45, "#5FB4FF", 0.85)

def rainbow(c, cx, cy, r, k):
    for i, cl in enumerate(("#FF5A5F", "#FF9F1C", "#FFD60A", "#57CC5A", "#3AA5FF", "#9B5DE5")):
        col(c, cl, 0.85 * k); c.set_line_width(20); c.new_sub_path(); c.arc(cx, cy, r - i * 19, math.pi, 2 * math.pi); c.stroke()

def sunhat(c, x, y, s=1.0, col_="#FFD45C"):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 92, 22, col_, 1, "#C99A2A", 4); ball(c, 0, -20, 50, 34, col_); rrect(c, -50, -16, 100, 16, 6, "#FF5D73")
    c.restore()

def beanie(c, x, y, s=1.0, col_="#E8404F"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.arc(0, 0, 58, math.pi, 2 * math.pi); c.close_path(); col(c, col_); c.fill()
    rrect(c, -64, -10, 128, 24, 12, "#FFFFFF", 1, "#D8D3EA", 3); ball(c, 0, -64, 20, 20, "#FFFFFF", dark="#DCD6F0")
    c.restore()

def bee(c, t, cx, cy, ph=0.0):
    x = cx + math.sin(t * 1.2 + ph) * 90; y = cy + math.sin(t * 3.1 + ph) * 26
    for sx in (-1, 1):
        ell(c, x + sx * 9, y - 18, 11, 16 * (0.5 + 0.5 * abs(math.sin(t * 24 + sx))), "#FFFFFF", 0.85)
    ball(c, x, y, 26, 19, "#FFCB2E")
    for dx in (-8, 6): rrect(c, x + dx, y - 18, 7, 36, 3, INK)
    ell(c, x + 19, y - 4, 4, 5, INK)

def pool(c, x, y, f, t):
    shadow(c, x, y + 50, 190, 0.2)
    ell(c, x, y, 180, 46, "#3E9FE0"); ell(c, x, y - 4, 162, 34, "#8FD8FF")
    kit.fish(f, x + 70 * math.sin(t * 1.1), y - 30 - 34 * abs(math.sin(t * 2.2)), 0.7, "#2E9BFF", t, flip=math.cos(t * 1.1) < 0, fin="#7FD4FF")
    c.new_path(); c.save(); c.translate(x, y); c.scale(180, 46); c.arc(0, 0, 1, 0, math.pi); c.restore()
    col(c, "#FF6B8B"); c.set_line_width(26); c.stroke()

SEASONS = [("bahar", "İlkbahar", "#E0457B"), ("yaz", "Yaz", "#E8950A"), ("guz", "Sonbahar", "#C4581E"), ("kis", "Kış", "#2E6FD0")]

# ------------------------------------------------------------ sahneler
s0 = title_scene("Dört Mevsim", "Pamuk ve Maviş", ["Merhaba! Ben Pamuk.", "Bahçemde bir elma ağacı var.", "Ağacım her mevsim değişiyor. Gel, birlikte bakalım!"], "bahar", "#2E8B3E",
                 extra=lambda x: atree(x.c, 108, 640, "guz", x.t, 0.42 * pop(x.t, 1.0) + 0.001, apples=6))

L1 = ["İlkbahar geldi! Havalar ısınıyor.", "Ağacım pembe beyaz çiçekler açtı.", "Arılar ve kelebekler çiçekleri çok sever.", "Bazen yağmur yağar. Şıp, şıp, şıp!", "Yağmurdan sonra gökkuşağı çıkar."]
def f1(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.12 * ease_io(seg(t, x.at(1), x.at(1) + 1.5)) - 0.12 * ease_io(seg(t, x.at(3), x.at(3) + 1)), 860, 330)
    land(x, "bahar")
    rb = seg(t, x.at(4), x.at(4) + 1.5)
    if rb > 0: rainbow(c, 560, 520, 470, rb)
    atree(c, 900, 610, "bahar", t, 1.05, blossom=seg(t, x.at(1), x.at(1) + 2.2))
    flowers(c, t, ((80, 660, "#FF6B8B"), (170, 700, "#FFFFFF"), (560, 690, "#FFD93B"), (690, 710, "#C084FC"), (1210, 690, "#FF9F43")))
    butterfly(c, t, 830, 260, "#FF8FC0", 0.2, 200); butterfly(c, t, 930, 300, "#FFB443", 2.5, 170)
    if t > x.at(2): bee(c, t, 780, 330); bee(c, t, 990, 260, 2.0)
    wet = x.at(3) <= t < x.at(4)
    if wet: rain(c, t)
    pamuk(c, 350, 662, 1.05, t, "happy" if t < x.at(4) else "laugh", "point_r" if t < x.at(3) else ("up" if t > x.at(4) else "down"), x.m,
          hold=(lambda cc: umbrella(cc, 40, -330, 1.0, "#FF5D73", 0.05, 220)) if wet else None, look=(5, -4))
    tospik(c, 590, 668, 0.85, t, 0)
    tag(x, 0, "İlkbahar", "#E0457B")
s1 = scene(L1, f1, gaps=[0.6, 1.2, 0.8, 0.9, 0.6], tail=2.0, sfx=[(0, "chime"), (3, "splash"), (4, "chime")], wipe="#FF9CC0")

L2 = ["Sonra yaz gelir. Güneş parıl parıl parlar.", "Ağacımın yaprakları koyu yeşil olur.", "Minik yeşil elmalar büyümeye başlar.", "Hava sıcak olunca şapka takarız ve bol su içeriz.", "Maviş de havuzda serinliyor!"]
def f2(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.2 * ease_io(seg(t, x.at(2), x.at(2) + 1.2)) - 0.2 * ease_io(seg(t, x.at(3), x.at(3) + 1)), 900, 300)
    land(x, "yaz")
    n = int(clamp((t - x.at(2)) * 4, 0, 8))
    atree(c, 900, 610, "yaz", t, 1.05, apples=n, asize=0.8)
    butterfly(c, t, 600, 280, "#7FB8FF", 1.0, 180)
    hat = t > x.at(3)
    pamuk(c, 330, 662, 1.05, t, "laugh" if t > x.at(4) else "happy", "point_r" if t < x.at(3) else "wave", x.m,
          hold=(lambda cc: sunhat(cc, 0, -240, 0.95)) if hat else None)
    if hat:
        rrect(c, 410, 560, 44, 66, 8, "#BFE6FF", 0.85, "#FFFFFF", 4); rrect(c, 415, 585, 34, 36, 6, "#4AA8F0", 0.85)
    pk = pop(t, x.at(4) - 0.3)
    if pk > 0.05:
        c.save(); c.translate(630, 630); c.scale(pk, pk); pool(c, 0, 0, x.f, t); c.restore()
    tag(x, 0, "Yaz", "#E8950A")
s2 = scene(L2, f2, gaps=[0.6, 0.8, 1.4, 0.8, 0.6], tail=2.2, sfx=[(0, "chime"), (4, "splash")], wipe="#FFC928")

L3 = ["Şimdi sonbahar. Yapraklar sarı, turuncu ve kırmızı oldu.", "Rüzgâr esiyor, yapraklar dans ederek düşüyor.", "Elmalarım da kızardı! Haydi toplayıp sayalım.", "Bir.", "İki.", "Üç.", "Dört.", "Beş! Sepette tam beş kırmızı elma var."]
def f3(x):
    c, t = x.c, x.t
    land(x, "guz")
    picks = (4, 5, 6, 0, 3)
    gone = [i for j, i in enumerate(picks) if t > x.at(3 + j)]
    atree(c, 880, 610, "guz", t, 1.05, apples=10, asize=1.05, skip=tuple(gone))
    if t > x.at(1): falling(c, t, "yaprak", 45)
    kit.basket_back(c, 540, 665, 0.95)
    for j, i in enumerate(picks):
        st = x.at(3 + j)
        if t <= st: continue
        ax, ay = SPOTS[i]; p0 = (880 + ax * 1.05, 610 + (ay + 12) * 1.05)
        k = seg(t, st, st + 0.8)
        px, py = fly(k, p0, (540 + (j - 2) * 46, 585 - (j % 2) * 18), 140)
        apple(c, px, py, lerp(0.4, 0.46, k))
    kit.basket_front(c, 540, 665, 0.95)
    if gone:
        plate_text(c, str(len(gone)), 540, 420, 130, "#C41F2E", pop(t, x.at(2 + len(gone)), 0.3))
    pamuk(c, 260, 662, 1.0, t, "laugh" if t > x.at(7) + 0.5 else "happy", "up" if t > x.at(7) else "point_r", x.m,
          hop(t, x.at(7), 60, 0.5, 2)[0], look=(5, -3), scarf="#3FAE8C")
    tospik(c, 1130, 668, 0.8, t, 0, flip=True)
    tag(x, 0, "Sonbahar", "#C4581E")
    confetti(c, t - x.at(7) - 0.3, 540, 280, seed=71)
s3 = scene(L3, f3, gaps=[0.7, 1.0, 0.8, 1.1, 1.1, 1.1, 1.1, 0.8], tail=2.0, sfx=[(0, "chime"), (1, "whoosh"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "pop"), (7, "ding")], wipe="#E8702A")

L4 = ["Brr! Kış geldi. Her yer bembeyaz.", "Gökten kar taneleri süzülüyor.", "Ağacımın yaprakları yok. O şimdi dinleniyor.", "Üşümemek için bere ve atkı takarız.", "Haydi kardan adam yapalım! Bir top, iki top, üç top.", "Kardan adamımız hazır!"]
def f4(x):
    c, t = x.c, x.t
    land(x, "kis", sun=False)
    atree(c, 1030, 610, "kis", t, 1.0)
    d = x.cues.lens[4]
    times = [x.at(4) + d * f for f in (0.5, 0.68, 0.86)]
    done = t > x.at(5)
    if not done:
        for i, (r, yy) in enumerate(((78, 590), (58, 475), (42, 390))):
            if t > times[i]:
                k = ease_out(seg(t, times[i], times[i] + 0.4))
                ball(c, 660, lerp(120, yy, k), r, r * 0.95, "#FFFFFF", "#FFFFFF", "#C3D8F4", "#AFC6E6", 4)
    else:
        lift, sq = hop(t, x.at(5), 30, 0.45, 2)
        snowman(c, 660, 648 - lift, 1.25 * (1 + sq * 0.3), t)
    warm = t > x.at(3)
    shiver = math.sin(t * 40) * 3 if x.at(0) <= t < x.end(0) else 0
    pamuk(c, 340 + shiver, 662, 1.05, t, "surprise" if t < x.at(1) else ("laugh" if done else "happy"),
          "belly" if not warm else ("up" if done else "point_r"), x.m,
          hold=(lambda cc: beanie(cc, 0, -236, 0.95)) if warm else None, scarf="#E8404F" if warm else None)
    fishbowl(x.f, 150, 610, 60, t)
    falling(c, t, "kar", 90)
    tag(x, 0, "Kış", "#2E6FD0")
    confetti(c, t - x.at(5), 660, 250, seed=81)
s4 = scene(L4, f4, gaps=[0.6, 0.8, 0.8, 0.9, 0.8, 0.6], tail=2.2, sfx=[(0, "chime"), (5, "chime")], wipe="#9CC4F5")

def season_card(x, cx, cy, r, i, k=1.0, hl=False, dim=False):
    c = x.c
    if not card(c, cx, cy, r, k, "#E7E4EF" if dim else "#FFFFFF", "#2EC27E" if hl else "#FFB800"): return
    c.save(); c.new_sub_path(); c.arc(cx, cy, (r - 9) * k, 0, 6.29); c.clip()
    pal = SEASONS[i][0]; p = PAL[pal]
    lin(c, cx, cy - r, cx, cy + r, [(0, p["sky"][0]), (1, p["sky"][1])]); c.paint()
    ell(c, cx, cy + r * 0.95, r * 1.4, r * 0.55, p["mid"][0])
    atree(c, cx, cy + r * 0.62, pal, x.t, r / 330 * k, apples=8 if i in (1, 2) else 0, asize=0.8 if i == 1 else 1.1)
    if pal == "kis":
        for j in range(16):
            ell(c, cx - r + (j * 67) % (2 * r), cy - r + (x.t * 50 + j * 41) % (2 * r), 4, 4, "#FFFFFF")
    c.restore()

L5 = ["Sıra oyunda! Hangi mevsimde kar yağar?", "Evet! Kışın kar yağar.", "Hangi mevsimde ağaç çiçek açar?", "Bildin! İlkbaharda.", "Hangi mevsimde yapraklar dökülür?", "Aferin sana! Sonbaharda."]
def f5(x):
    c, t = x.c, x.t
    outdoor(c, t, "sabah", ground=560)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, good = [(0, 1, 3), (2, 3, 0), (4, 5, 2)][g]
    ans = t > x.at(ai)
    for i in range(4):
        hl = ans and i == good
        cx = 190 + i * 300; cy = 370 - (16 * abs(math.sin(t * 6)) if hl else 0)
        season_card(x, cx, cy, 134 * (1.1 if hl else 1), i, pop(t, 0.3 + i * 0.15), hl, ans and not hl)
        if hl:
            plate_text(c, SEASONS[i][1], cx, 570, 44, SEASONS[i][2], pop(t, x.at(ai)))
            for j in range(5):
                a = t * 1.5 + j * 1.256
                twinkle(c, t, cx + math.cos(a) * 170, cy + math.sin(a) * 170, 22, ph=j)
    plate_text(c, ("Kar hangisinde?", "Çiçek hangisinde?", "Dökülen yapraklar?")[g], W / 2, 118, 60, "#7A3FC4", pop(t, x.at(qi), 0.4))
    if ans: confetti(c, t - x.at(ai), 190 + good * 300, 330, seed=90 + g)
    else:
        if t > x.end(qi):
            for i in range(3):
                ell(c, 590 + i * 50, 640, 15, 15, "#7A3FC4" if int((t - x.end(qi)) / 0.65) >= i else "#FFFFFF")
s5 = scene(L5, f5, gaps=[2.6, 1.0, 2.6, 1.0, 2.6, 0.6], tail=1.6, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#C084FC")

L6 = ["Peki ne giyeriz? Karlı havada hangisi lazım?", "Bere! Başımızı sıcacık tutar.", "Güneşli yaz gününde hangisi lazım?", "Şapka! Güneşten korur.", "Yağmurlu havada ne alırız?", "Şemsiye! Bizi kuru tutar."]
def f6(x):
    c, t = x.c, x.t
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    pal = ("kis", "yaz", "bahar")[g]
    outdoor(c, t, pal, sun_xy=(1140, 112) if g == 1 else None, ground=500)
    if g == 0: falling(c, t, "kar", 60)
    if g == 2: rain(c, t, 60)
    qi, ai, good = [(0, 1, 0), (2, 3, 1), (4, 5, 2)][g]
    ans = t > x.at(ai)
    items = [lambda cx, cy, s_: beanie(c, cx, cy + 20, s_), lambda cx, cy, s_: sunhat(c, cx, cy + 20, s_ * 0.9), lambda cx, cy, s_: umbrella(c, cx, cy - 6, s_ * 0.62, "#FF5D73", 0.0, 110)]
    for i in range(3):
        hl = ans and i == good
        cx = 640 + (i - 1) * 250; cy = 260 - (16 * abs(math.sin(t * 6)) if hl else 0)
        if card(c, cx, cy, 108 * (1.14 if hl else 1), 1.0, "#E7E4EF" if ans and not hl else "#FFFFFF", "#2EC27E" if hl else "#FFB800"):
            items[i](cx, cy, 1.14 if hl else 1.0)
    hold = None
    if ans:
        hold = (lambda cc: beanie(cc, 0, -236, 0.95)) if g == 0 else ((lambda cc: sunhat(cc, 0, -240, 0.95)) if g == 1 else (lambda cc: umbrella(cc, 40, -330, 1.0, "#FF5D73", 0.05, 220)))
    lift, sq = hop(t, x.at(ai), 40, 0.45, 2)
    pamuk(c, 640, 700, 0.92, t, "laugh" if ans else "think", "down" if ans else "cheek", x.m, lift, sq, hold=hold, scarf="#E8404F" if g == 0 else None)
s6 = scene(L6, f6, gaps=[2.4, 1.0, 2.4, 1.0, 2.4, 0.6], tail=1.6, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#4FC3F7")

L7 = ["Mevsim tekerlemesi! Ellerini çırp.", "İlkbahar geldi, çiçek açtı, pıt pıt pıt!", "Yaz geldi, güneş açtı, ışıl ışıl ışıl!", "Sonbahar geldi, yaprak uçtu, vın vın vın!", "Kış geldi, kar yağdı, lapa lapa lapa!", "Dört mevsim döner durur, hep birlikte!"]
def f7(x):
    c, t = x.c, x.t
    i = 0
    for j in range(1, 5):
        if t >= x.at(j): i = j - 1
    pal = SEASONS[i][0] if t < x.at(5) else SEASONS[int((t - x.at(5)) * 2.2) % 4][0]
    outdoor(c, t, pal, sun_xy=(1140, 112) if pal in ("yaz", "bahar") else None)
    atree(c, 900, 610, pal, t, 1.05, apples=0 if pal in ("kis", "bahar") else 8, asize=0.8 if pal == "yaz" else 1.1)
    if pal == "bahar": falling(c, t, "tac", 30)
    elif pal == "guz": falling(c, t, "yaprak", 40)
    elif pal == "kis": falling(c, t, "kar", 80)
    else:
        for k in range(8): twinkle(c, t, 120 + k * 150, 190 + 60 * math.sin(k * 2.3), 26, ph=k)
    clap = abs(math.sin(t * 6))
    pamuk(c, 370, 662, 1.1, t, "laugh", "up" if t > x.at(5) else ("hold" if clap > 0.5 else "cheek"), x.m, clap * 24,
          tilt=0.06 * math.sin(t * 3), hold=(lambda cc: beanie(cc, 0, -236, 0.95)) if pal == "kis" else ((lambda cc: sunhat(cc, 0, -240, 0.95)) if pal == "yaz" else None))
    tospik(c, 620, 668 - clap * 14, 0.95, t, 0)
    if x.at(1) <= t < x.at(5): tag(x, i + 1, SEASONS[i][1], SEASONS[i][2])
s7 = scene(L7, f7, gaps=[0.8, 0.8, 0.8, 0.8, 0.9, 0.6], tail=2.0, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "chime")], wipe="#7ED65A")

L8 = ["Şimdi sırayla söyleyelim.", "İlkbahar.", "Yaz.", "Sonbahar.", "Kış.", "Sonra yine ilkbahar gelir. Mevsimler hiç durmaz!"]
def f8(x):
    c, t = x.c, x.t
    outdoor(c, t, "gun", ground=600)
    pos = [(400, 225), (880, 225), (880, 520), (400, 520)]
    active = -1
    for j in range(4):
        if t >= x.at(j + 1): active = j
    if t > x.at(5): active = int((t - x.at(5)) * 1.6) % 4
    for i in range(4):
        a, b = pos[i], pos[(i + 1) % 4]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        if t >= x.at(min(5, i + 2)):
            poly(c, [(mx + ux * 30, my + uy * 30), (mx - ux * 18 - uy * 24, my - uy * 18 + ux * 24), (mx - ux * 18 + uy * 24, my - uy * 18 - ux * 24)], "#FF7A1F", 1, "#FFFFFF", 6)
    for i, (px, py) in enumerate(pos):
        season_card(x, px, py, 128 * (1.12 if active == i else 1), i, pop(t, x.at(i + 1) - 0.1), active == i)
        if t > x.at(i + 1):
            plate_text(c, SEASONS[i][1], px + (-240 if i in (0, 3) else 240), py + 14, 44, SEASONS[i][2], pop(t, x.at(i + 1)))
    pamuk(c, 640, 530, 0.7, t, "laugh" if t > x.at(5) else "happy", "up" if t > x.at(5) else "down", x.m)
    confetti(c, t - x.at(5) - 1.0, 640, 260, seed=99)
s8 = scene(L8, f8, gaps=[0.6, 1.3, 1.3, 1.3, 1.3, 0.6], tail=2.6, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "chime")], wipe="#FFB04A")

s9 = outro_scene(["Senin en sevdiğin mevsim hangisi?", "Yeni maceralarda görüşürüz. Hoşça kal!"], "bahar")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
EPISODES = [("20261225_u3_mevsimler", SCENES, 1280, 720, 83)]

class _X:
    def __init__(s, f): s.f, s.c, s.t = f, f.c, 1.3
def cover(f):
    x = _X(f); c = f.c
    outdoor(c, 1.0, "gun", sun_xy=None, ground=520)
    for i in range(4):
        season_card(x, 185 + i * 303, 450, 140, i)
    pamuk(c, 640, 730, 0.62, 1.0, "laugh", "up", 0.7)
COVERS = {"20261225_u3_mevsimler": cover}
