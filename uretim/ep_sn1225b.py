"""25 Aralik - uzun video 2: Pamuk'un Duygulari (hikayeli: mutlu, uzgun, saskin, kizgin/sakin, uykulu)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
from kit import balloon, bird

MEADOW = ((90, 668, "#FF6B8B"), (175, 702, "#FFFFFF"), (1110, 672, "#C084FC"), (1200, 704, "#FFD93B"))
def park(x, pal="bahar", sun_xy=(1130, 110)):
    c, t = x.c, x.t
    outdoor(c, t, pal, sun_xy=sun_xy)
    flowers(c, t, MEADOW)

def tag(x, i, s, color, size=82, y=112):
    c = x.c; c.save(); c.identity_matrix()
    plate_text(c, s, W / 2, y, size, color, pop(x.t, x.at(i) + 0.05))
    c.restore()

def block(c, x, y, k, rot=0.0, s=1.0):
    color = ("#FF5D73", "#FFB23E", "#3FC380", "#3F9BFF", "#A66BE8")[k % 5]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -52, -40, 104, 80, 14, color, 1, mixc(color, "#000000", 0.28), 5)
    rrect(c, -40, -30, 80, 12, 6, "#FFFFFF", 0.35)
    star(c, 0, 8, 20, "#FFFFFF")
    c.restore()

def moon(c, x, y, r, t):
    g = cairo.RadialGradient(x, y, r * 0.6, x, y, r * 2.6)
    g.add_color_stop_rgba(0, 1, 0.96, 0.75, 0.45); g.add_color_stop_rgba(1, 1, 0.96, 0.75, 0)
    c.set_source(g); c.arc(x, y, r * 2.6, 0, 6.29); c.fill()
    ball(c, x, y, r, r, "#FFEFA8", "#FFFBE0", "#F2D46A")
    for ex in (-0.34, 0.34):
        curve(c, [(x + ex * r - 10, y - 6), (x + ex * r - 5, y + 4), (x + ex * r + 5, y + 4), (x + ex * r + 10, y - 6)], "#A87C1E", 4)
    curve(c, [(x - 14, y + 20), (x - 6, y + 30), (x + 6, y + 30), (x + 14, y + 20)], "#A87C1E", 4)

def night(x):
    c, t = x.c, x.t
    outdoor(c, t, "gece", sun_xy=None, clouds=False)
    rng = random.Random(8)
    for i in range(70):
        sx, sy = rng.random() * W, rng.random() * 380
        ell(c, sx, sy, 2.4, 2.4, "#FFFFFF", 0.35 + 0.65 * abs(math.sin(t * 1.5 + i)))
    for i, (sx, sy) in enumerate(((180, 130), (420, 80), (760, 160), (940, 70))):
        twinkle(c, t * 0.6, sx, sy, 20, ph=i)
    moon(c, 1100, 140, 62, t)

def face_card(x, cx, cy, r, mood, k=1.0, ring="#FFB800", bg="#FFF7E8", mouth=0.0):
    c = x.c
    if not card(c, cx, cy, r, k, bg, ring): return
    c.save(); c.new_sub_path(); c.arc(cx, cy, (r - 9) * k, 0, 6.29); c.clip()
    s = r / 128 * k
    pamuk(c, cx, cy + 196 * s, s, x.t, mood, "down", mouth, shade=False)
    c.restore()

# ------------------------------------------------------------ sahneler
s0 = title_scene("Duygularım", "Pamuk ve Maviş", ["Merhaba! Ben Pamuk.", "Bugün duygularımızı tanıyacağız.", "Sen bugün nasıl hissediyorsun?"], "bahar", "#C0397B")

# 1) mutlu
L1 = ["Tospik bana kırmızı bir balon getirdi!", "Yaşasın! Çok mutluyum.", "Mutlu olunca gülümseriz, zıplarız, güleriz.", "Haydi sen de kocaman gülümse!"]
def f1(x):
    c, t = x.c, x.t
    park(x)
    walk = 1 - ease_out(seg(t, 0.2, x.end(0)))
    give = ease_io(seg(t, x.end(0) - 0.1, x.end(0) + 0.7))
    lift, sq = hop(t, x.at(1) + 0.3, 90, 0.6, 4)
    bx = lerp(875 + 500 * walk, 610, give); by = lerp(330, 300 - lift, give)
    hand = (bx, by + 195) if give < 1 else (595, 540 - lift)
    curve(c, [(bx, by + 80), (bx - 20, by + 130), (lerp(bx, hand[0], 0.5) + 20, lerp(by + 80, hand[1], 0.6)), hand], "#7A7A8C", 3)
    balloon(c, bx, by, 1.25, "#FF3B55", t, string=False)
    pamuk(c, 520, 660, 1.1, t, "laugh" if t > x.at(1) else "surprise", "point_r" if t > x.end(0) else "down", x.m, lift, sq)
    tospik(c, 980 + 480 * walk, 665, 1.05, t, 0, flip=True, walk=t * 9 if walk > 0.01 else None)
    if t > x.at(1):
        tag(x, 1, "Mutlu", "#E8950A")
        for i in range(9):
            k = ((t - x.at(1)) * 0.45 + i / 9) % 1
            kit.heart(c, 250 + i * 40 + 20 * math.sin(t * 2 + i), 520 - k * 380, 0.34 * (1 - k * 0.5), ("#FF6B8B", "#FF9F1C", "#FFD60A")[i % 3])
    if t > x.at(3): face_card(x, 1110, 270, 120, "laugh", pop(t, x.at(3)))
    confetti(c, t - x.at(1), 520, 250)
s1 = scene(L1, f1, gaps=[0.8, 0.5, 0.5, 0.5], tail=2.2, sfx=[(1, "chime")], wipe="#FFD60A")

# 2) uzgun
L2 = ["Aaa! Rüzgâr esti, balonum elimden kaçtı.", "Gidiyor... gidiyor... Üzüldüm.", "Üzülünce gözlerimiz dolabilir. Ağlamak çok normaldir.", "Tospik bana sarıldı.", "Sarılmak ve anlatmak iyi gelir."]
def f2(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.22 * ease_io(seg(t, x.at(2), x.at(2) + 1.5)) - 0.12 * ease_io(seg(t, x.at(3), x.at(3) + 1.0)), 560, 500)
    park(x, "guz", None)
    falling(c, t, "yaprak", 24)
    k = seg(t, x.at(0) + 1.0, x.at(2))
    bx, by = 610 + 560 * k + 30 * math.sin(t * 3), 300 - 460 * ease_io(k)
    if k < 1:
        curve(c, [(bx, by + 76), (bx - 30, by + 130), (bx - 50, by + 150), (bx - 60, by + 210)], "#7A7A8C", 3)
        balloon(c, bx, by, 1.2 * (1 - 0.6 * k), "#FF3B55", t, string=False)
    for i in range(5):
        u = (t * 1.6 + i * 0.2) % 1
        if t < x.at(2):
            curve(c, [(-100 + u * 1400, 170 + i * 70), (-20 + u * 1400, 150 + i * 70), (60 + u * 1400, 190 + i * 70), (150 + u * 1400, 165 + i * 70)], "#FFFFFF", 6, 0.6 * math.sin(u * math.pi))
    hug = ease_io(seg(t, x.at(3) - 0.4, x.at(3) + 0.6))
    mood = "surprise" if t < x.at(1) + 0.3 else ("happy" if t > x.at(4) + 0.8 else "sad")
    tospik(c, lerp(1010, 670, hug), 668, 1.05, t, x.m * 0 , "happy", flip=True, walk=t * 9 if 0.02 < hug < 0.98 else None)
    pamuk(c, 500, 660, 1.1, t, mood, "point_r" if t < x.at(1) else "down", x.m, look=(6, -5) if t < x.at(2) else (0, 2))
    if t > x.at(3) + 0.5:
        for i in range(6):
            u = ((t - x.at(3)) * 0.4 + i / 6) % 1
            kit.heart(c, 520 + i * 36, 420 - u * 220, 0.36 * (1 - u * 0.4), "#FF6B8B")
    if t > x.at(1): tag(x, 1, "Üzgün", "#2E6FD0")
s2 = scene(L2, f2, gaps=[0.6, 0.8, 0.6, 0.7, 0.5], tail=1.8, sfx=[(0, "whoosh")], wipe="#5B9BE8")

# 3) saskin
L3 = ["O da ne? Gökyüzünden bir şey geliyor!", "Bir kuş, balonumu geri getirdi!", "Çok şaşırdım! Gözlerim kocaman açıldı.", "Şaşırınca ağzımız da açılır. Aaa!", "Teşekkür ederim minik kuş!"]
def f3(x):
    c, t = x.c, x.t
    park(x)
    k = ease_out(seg(t, x.at(0) + 0.4, x.end(1) + 0.2))
    leave = seg(t, x.end(4) + 0.1, x.dur)
    bx, by = lerp(1450, 760, k), lerp(40, 270, k) + math.sin(t * 5) * 12
    give = ease_io(seg(t, x.end(1) + 0.2, x.end(1) + 1.0))
    balx, baly = lerp(bx + 10, 610, give), lerp(by + 110, 320, give)
    hand = (lerp(bx + 10, 590, give), lerp(by + 30, 545, give))
    if give < 1:
        curve(c, [(balx, baly + 78), (balx, baly + 40), (hand[0], hand[1] + 40), hand], "#7A7A8C", 3)
    else:
        curve(c, [(balx, baly + 80), (balx - 20, baly + 130), (600, 480), (592, 540)], "#7A7A8C", 3)
    balloon(c, balx, baly, 1.15, "#FF3B55", t, string=False)
    bird(x.f, bx + 700 * leave, by - 280 * leave, 1.5, "#FFC928", t, True, True)
    lift, sq = hop(t, x.at(2), 50, 0.5, 1)
    pamuk(c, 520, 660, 1.1, t, "surprise" if t < x.at(4) else "happy", "cheek" if x.at(2) < t < x.at(4) else ("wave" if t > x.at(4) else "point_r" if give >= 1 else "down"),
          x.m, lift, sq, look=(5, -4) if give < 1 else (0, 0))
    tospik(c, 1030, 665, 0.95, t, 0, flip=True)
    if t > x.at(2):
        tag(x, 2, "Şaşkın", "#8E3FD0")
        face_card(x, 1110, 270, 120, "surprise", pop(t, x.at(2)))
    confetti(c, t - x.at(2), 520, 260, seed=21)
s3 = scene(L3, f3, gaps=[1.0, 0.9, 0.5, 0.6, 0.5], tail=1.8, sfx=[(0, "whoosh"), (2, "boing")], wipe="#A66BE8")

# 4) kizgin
L4 = ["Şimdi bloklardan yüksek bir kule yapıyorum.", "Bir, iki, üç, dört.", "Küt! Eyvah, kulem devrildi!", "Of! Çok kızdım. Yanaklarım kıpkırmızı oldu.", "Kızmak da normaldir. Ama vurmak ve bir şeyleri fırlatmak yok."]
def stack_pos(i): return 760 + (6 if i % 2 else -6), 620 - i * 82
def f4(x):
    c, t = x.c, x.t
    park(x, "bahar")
    d = x.cues.lens[1]
    crash = x.at(2) + 0.05
    for i in range(4):
        st = x.at(1) + d * (i * 0.25) - 0.15
        px, py = stack_pos(i)
        if t < st:
            block(c, 940 + i * 80, 624, i, 0, 0.72)
        elif t < crash:
            k = seg(t, st, st + 0.45)
            qx, qy = fly(k, (940 + i * 80, 624), (px, py), 150)
            block(c, qx, qy, i, 0, lerp(0.72, 1.0, k))
        else:
            k = ease_out(seg(t, crash, crash + 0.7))
            tx, ty = ((700, 628), (870, 630), (1000, 624), (1110, 632))[i]
            qx, qy = fly(k, (px, py), (tx, ty), 90)
            block(c, qx, qy, i, k * (i - 1.5) * 1.4)
    if x.at(1) < t < crash:
        n = min(4, 1 + int((t - x.at(1)) / (d * 0.25)))
        plate_text(c, str(n), 940, 300, 110, "#D94A2B", 1.0)
    angry = t > x.at(3)
    shake = math.sin(t * 34) * 4 if x.at(3) < t < x.at(4) else 0
    pamuk(c, 420 + shake, 660, 1.1, t, "surprise" if crash < t < x.at(3) else ("angry" if angry else "happy"),
          "cheek" if crash < t < x.at(3) else ("belly" if angry else "point_r"), x.m, look=(5, 2))
    if angry:
        for sx in (-1, 1): ell(c, 420 + shake + sx * 54, 660 - 1.1 * 164, 24, 17, "#FF4D5E", 0.55 * seg(t, x.at(3), x.at(3) + 0.6))
        for i in range(3):
            u = (t * 1.3 + i / 3) % 1
            ell(c, 320 - 40 * u + i * 100, 330 - 90 * u, 16 + 20 * u, 14 + 16 * u, "#FFFFFF", 0.8 * (1 - u))
        tag(x, 3, "Kızgın", "#D93A3A")
    tospik(c, 150, 668, 0.85, t, 0)
s4 = scene(L4, f4, gaps=[0.6, 0.7, 0.7, 0.6, 0.6], tail=1.4, sfx=[(2, "boing"), (2, "splash")], wipe="#FF6B4A")

# 5) nefes
L5 = ["Tospik bana sakinleşme oyununu öğretti.", "Burnundan, çiçek koklar gibi nefes al.", "Ağzından, mum üfler gibi yavaşça ver.", "Bir daha. Kokla...", "Ve üfle...", "Oh! Şimdi çok daha sakinim.", "Kulemi yeniden yapabilirim!"]
def f5(x):
    c, t = x.c, x.t
    park(x, "gun")
    def breath(t):
        k = 0.0
        for a, b, v0, v1 in ((x.at(1), x.end(1) + 0.9, 0, 1), (x.at(2), x.end(2) + 0.9, 1, 0), (x.at(3), x.end(3) + 1.4, 0, 1), (x.at(4), x.end(4) + 1.6, 1, 0)):
            if t >= a: k = lerp(v0, v1, ease_io(seg(t, a, b)))
        return k
    k = breath(t)
    inhale = x.at(1) <= t < x.at(2) or x.at(3) <= t < x.at(4)
    exhale = x.at(2) <= t < x.at(3) or x.at(4) <= t < x.at(5)
    if x.at(1) - 0.3 < t < x.at(5):
        r = 90 + 120 * k
        ell(c, 640, 320, r + 26, r + 26, "#BDE8FF", 0.35)
        ball(c, 640, 320, r, r, "#8FD3FF", "#E6F7FF", "#5AB4F0")
        plate_text(c, "Kokla" if inhale else ("Üfle" if exhale else "Hazır"), 640, 345, 62, "#1F6FB0", 1.0)
    calm = t > x.at(5)
    pamuk(c, 300, 662, 1.1, t, "calm" if (inhale or exhale) else ("laugh" if calm else "angry" if t < x.at(1) else "happy"),
          "up" if t > x.at(6) else "belly", x.m, squash=-0.05 * k)
    if inhale: flowers(c, t, ((372, 520, "#FF6B8B"),), 2.0)
    if exhale:
        rrect(c, 392, 500, 26, 90, 8, "#FFF3D0", 1, "#D9B36A", 3)
        fx = 405 + 14 * math.sin(t * 18) + 16 * (1 - k)
        ball(c, fx, 478, 13, 22, "#FFB02E", "#FFF2A0", "#FF6A1F")
        for i in range(3):
            u = (t * 1.6 + i / 3) % 1
            curve(c, [(345 + u * 40, 480 + i * 12), (356 + u * 40, 476 + i * 12), (368 + u * 40, 482 + i * 12), (380 + u * 40, 478 + i * 12)], "#FFFFFF", 4, 1 - u)
    tospik(c, 1000, 668, 1.1, t, 0, "sleep" if (inhale or exhale) else "happy", flip=True)
    if t > x.at(6):
        for i in range(4):
            u = seg(t, x.at(6) + i * 0.25, x.at(6) + i * 0.25 + 0.4)
            if u > 0: block(c, 640, lerp(200, 620 - i * 82, ease_out(u)), i)
    if calm:
        tag(x, 5, "Sakin", "#1F9E72")
    confetti(c, t - x.end(6), 640, 250, seed=31)
s5 = scene(L5, f5, gaps=[0.6, 1.3, 1.3, 1.6, 1.8, 0.6, 0.6], tail=2.0, sfx=[(5, "chime")], wipe="#4FC3F7")

# 6) uykulu
L6 = ["Akşam oldu. Güneş gitti, ay dede geldi.", "Haaa... Esniyorum.", "Gözlerim kapanıyor. Uykum geldi.", "Uykulu olunca vücudumuz dinlenmek ister.", "İyi geceler!"]
def f6(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.2 * ease_io(seg(t, x.at(1), x.at(3))), 560, 500)
    night(x)
    asleep = t > x.end(4)
    yawn = x.at(1) <= t < x.end(1) + 0.4
    rrect(c, 330, 610, 520, 60, 26, "#7C62B8", 1, "#55408A", 4)
    rrect(c, 340, 590, 150, 46, 22, "#FFFFFF", 0.95, "#C9C2E8", 3)
    pamuk(c, 570, 640, 1.05, t, "sleep" if asleep or yawn else "sleepy", "cheek" if yawn else "belly", max(x.m, 0.9 if yawn else 0))
    rrect(c, 420, 545 + 6 * math.sin(t * 1.6), 330, 110, 44, "#5AA8E8", 1, "#3A7FC0", 4)
    for i in range(6): star(c, 455 + i * 52, 600 + (i % 2) * 22, 13, "#FFF3A0")
    tospik(c, 990, 668, 0.95, t, 0, "sleep" if t > x.at(2) else "happy", flip=True)
    fishbowl(x.f, 210, 600, 66, t)
    if t > x.at(2):
        for i in range(3):
            u = (t * 0.45 + i / 3) % 1
            plate_u = 26 + 26 * u
            text(c, "z", 660 + 70 * u + i * 6, 330 - 130 * u, plate_u, "#E8E4FF", a=1 - u)
        tag(x, 2, "Uykulu", "#5B4BB0")
s6 = scene(L6, f6, gaps=[0.7, 0.9, 0.6, 0.6, 0.5], tail=2.4, wipe="#2E2A6E")

# 7) bil bakalim
L7 = ["Bil bakalım oyunu!", "Hangi Pamuk mutlu?", "Evet! Gülen Pamuk mutlu.", "Hangi Pamuk üzgün?", "Bildin! Gözünde yaş olan Pamuk üzgün.", "Peki hangi Pamuk kızgın?", "Aferin! Kaşları çatık olan kızgın."]
def f7(x):
    c, t = x.c, x.t
    outdoor(c, t, "sabah", ground=540)
    g = 0 if t < x.at(3) else (1 if t < x.at(5) else 2)
    qi, ai, moods, good = [(1, 2, ["sad", "laugh", "angry"], 1), (3, 4, ["sad", "surprise", "happy"], 0), (5, 6, ["happy", "sleepy", "angry"], 2)][g]
    ans = t > x.at(ai)
    for i, md in enumerate(moods):
        k = pop(t, x.at(qi) - 0.3 + i * 0.14)
        hl = ans and i == good
        cx = 290 + i * 350; cy = 365 - (16 * abs(math.sin(t * 6)) if hl else 0)
        face_card(x, cx, cy, 152 * (1.1 if hl else 1.0), md, k, "#2EC27E" if hl else "#FFB800", "#E7E4EF" if ans and not hl else "#FFF7E8")
        if hl:
            for j in range(5):
                a = t * 1.5 + j * 1.256
                twinkle(c, t, cx + math.cos(a) * 190, cy + math.sin(a) * 185, 22, ph=j)
    plate_text(c, ("Mutlu hangisi?", "Üzgün hangisi?", "Kızgın hangisi?")[g], W / 2, 118, 62, "#C0397B", pop(t, x.at(qi) - 0.3) if t > x.at(1) - 0.3 else pop(t, x.at(0) + 0.2))
    if ans: confetti(c, t - x.at(ai), 290 + good * 350, 320, seed=50 + g)
    if not ans and t > x.end(qi):
        for i in range(3):
            ell(c, 590 + i * 50, 610, 15, 15, "#C0397B" if int((t - x.end(qi)) / 0.6) >= i else "#FFFFFF")
s7 = scene(L7, f7, gaps=[0.6, 2.4, 0.8, 2.4, 0.8, 2.4, 0.6], tail=1.4, sfx=[(2, "chime"), (4, "chime"), (6, "chime")], wipe="#FF8FB1")

# 8) ayna oyunu
L8 = ["Şimdi ayna oyunu! Ben ne yaparsam, sen de yap.", "Mutlu yüz!", "Üzgün yüz!", "Şaşkın yüz!", "Kızgın yüz!", "Uykulu yüz!", "Ve yine kocaman mutlu yüz!"]
MIRROR = [("laugh", "Mutlu", "#E8950A"), ("sad", "Üzgün", "#2E6FD0"), ("surprise", "Şaşkın", "#8E3FD0"), ("angry", "Kızgın", "#D93A3A"), ("sleepy", "Uykulu", "#5B4BB0"), ("laugh", "Mutlu", "#E8950A")]
def f8(x):
    c, t = x.c, x.t
    outdoor(c, t, "gun", ground=560)
    i = -1
    for j in range(6):
        if t >= x.at(j + 1): i = j
    ball(c, 640, 385, 262, 300, "#D9B45A", "#FFF0B0", "#B8862E")
    ell(c, 640, 385, 234, 272, "#E4F5FF")
    c.save(); c.new_path(); c.save(); c.translate(640, 385); c.scale(234, 272); c.arc(0, 0, 1, 0, 6.29); c.restore(); c.clip()
    for k in range(3):
        col(c, "#FFFFFF", 0.55); c.set_line_width(26 - k * 7); c.move_to(420 + k * 60, 340 - k * 60); c.line_to(520 + k * 60, 140 - k * 30); c.stroke()
    bounce = 1 + 0.06 * math.sin(min(math.pi, max(0, (t - x.at(max(0, i) + 1)) * 8))) if i >= 0 else 1
    mood = MIRROR[i][0] if i >= 0 else "happy"
    pamuk(c, 640, 730, 1.55 * bounce, t, mood, "down", x.m, shade=False)
    c.restore()
    if i >= 0: tag(x, i + 1, MIRROR[i][1] + " yüz", MIRROR[i][2], 62, 80)
    else: plate_text(c, "Ayna oyunu", W / 2, 80, 62, "#C0397B", pop(t, 0.5))
    tospik(c, 170, 690, 0.9, t, 0)
    fishbowl(x.f, 1110, 600, 74, t)
s8 = scene(L8, f8, gaps=[0.8, 2.0, 2.0, 2.0, 2.0, 2.0, 0.8], tail=1.8, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "chime")], wipe="#FFC24D")

# 9) tekerleme
L9 = ["Duygu tekerlemesi! Benimle söyle.", "Mutluyum, gülerim, hop hop hop!", "Üzgünüm, sarılırım, sım sım sım!", "Kızgınım, üflerim, püf püf püf!", "Uykum var, uyurum, mış mış mış!", "Her duygu gelir, sonra geçer."]
def f9(x):
    c, t = x.c, x.t
    camera(c, 1.04 + 0.04 * math.sin(t * 0.8), 640, 420)
    park(x, "bahar")
    butterfly(c, t, 640, 260, "#FF8FC0", 0.4, 420); butterfly(c, t, 640, 230, "#FFB443", 3.0, 380)
    i = 0
    for j in range(1, 6):
        if t >= x.at(j): i = j
    mood, arms = {0: ("happy", "wave"), 1: ("laugh", "up"), 2: ("sad", "belly"), 3: ("angry", "belly"), 4: ("sleepy", "cheek"), 5: ("laugh", "wave")}[i]
    lift, sq = hop(t, x.at(1) + x.cues.lens[1] * 0.55, 80, 0.36, 3)
    if i == 5: lift = abs(math.sin(t * 5)) * 30
    pamuk(c, 460, 662, 1.2, t, mood, arms, x.m, lift, sq, tilt=0.07 * math.sin(t * 5) if i in (0, 2, 5) else 0)
    tospik(c, 690 if i == 2 else 900, 668, 1.1, t, 0, "sleep" if i == 4 else "happy", flip=True)
    if i == 2:
        for k in range(5): kit.heart(c, 500 + k * 50, 250 + 20 * math.sin(t * 3 + k), 0.4, "#FF6B8B")
    if i == 3:
        for k in range(5):
            u = (t * 1.8 + k / 5) % 1
            ell(c, 540 + u * 280, 470 - 20 * math.sin(k * 2) - u * 50, 12 + 18 * u, 10 + 14 * u, "#FFFFFF", 0.85 * (1 - u))
    if i == 4:
        for k in range(3):
            u = (t * 0.6 + k / 3) % 1
            text(c, "z", 580 + 80 * u, 300 - 120 * u, 30 + 26 * u, "#5B4BB0", "#FFFFFF", 4, a=1 - u)
    for k in range(7):
        u = (t * 0.35 + k / 7) % 1
        nx = 90 + (k * 197) % 1100; cl = ("#FF4D6D", "#2E9BFF", "#2EC27E", "#9B5DE5")[k % 4]
        ell(c, nx, 520 - u * 430, 14, 11, cl, 1 - u); curve(c, [(nx + 12, 518 - u * 430), (nx + 12, 500 - u * 430), (nx + 12, 486 - u * 430), (nx + 12, 474 - u * 430)], cl, 5, 1 - u)
s9 = scene(L9, f9, gaps=[0.7, 0.8, 0.8, 0.8, 1.0, 0.6], tail=1.8, sfx=[(1, "boing"), (5, "chime")], wipe="#7ED65A")

s10 = outro_scene(["Bugün duygularını söylemeyi unutma.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "bahar")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
EPISODES = [("20261225_u2_duygular", SCENES, 1280, 720, 67)]

def fly(k, p0, p1, h=220):
    k = clamp(k); e = ease_io(k)
    return lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - h * 4 * k * (1 - k)

class _X:  # kapak icin
    def __init__(s, f): s.f, s.c, s.t = f, f.c, 1.0
def cover(f):
    x = _X(f); c = f.c
    outdoor(c, 1.0, "bahar", sun_xy=None, ground=520)
    for i, (md, ring) in enumerate((("laugh", "#FFB800"), ("sad", "#2E9BFF"), ("surprise", "#9B5DE5"), ("angry", "#FF4D4D"))):
        face_card(x, 190 + i * 300, 480, 142, md, 1.0, ring)
COVERS = {"20261225_u2_duygular": cover}
