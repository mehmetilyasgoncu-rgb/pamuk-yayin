"""25 Aralik - uzun video 4: Pamuk'un Sabahi (gunluk rutin: uyan, gerin, yika, dis fircala, giyin, kahvalti, topla)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
from kit import apple, strawberry, balloon

def tag(x, i, s, color, size=76, y=108):
    c = x.c; c.save(); c.identity_matrix()
    plate_text(c, s, W / 2, y, size, color, pop(x.t, x.at(i) + 0.05))
    c.restore()

def fly(k, p0, p1, h=220):
    k = clamp(k); e = ease_io(k)
    return lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - h * 4 * k * (1 - k)

# ------------------------------------------------------------ mekanlar
def window(c, x, y, t, night=0.0):
    rrect(c, x - 14, y - 14, 308, 248, 18, "#FFFFFF")
    c.save(); c.rectangle(x, y, 280, 220); c.clip()
    lin(c, 0, y, 0, y + 220, [(0, mixc("#6FC2FF", "#232862", night)), (1, mixc("#FFE9C4", "#4A4C92", night))]); c.paint()
    sy = lerp(y + 90, y + 230, night)
    ball(c, x + 200, sy, 42, 42, "#FFD43B", "#FFF7B8", "#FFB224")
    kit.cloud(c, x + 60 + (t * 9) % 200, y + 60, 0.55)
    ell(c, x + 90, y + 235, 190, 60, "#77CE5A")
    c.restore()
    rrect(c, x + 134, y, 12, 220, 5, "#FFFFFF"); rrect(c, x, y + 104, 280, 12, 5, "#FFFFFF")

def curtains(c, x, y):
    for sx, px in ((-1, x - 30), (1, x + 310)):
        c.new_path(); c.move_to(px - 36, y - 24); c.line_to(px + 36, y - 24)
        c.curve_to(px + 20, y + 100, px + sx * 50, y + 180, px + sx * 42, y + 262); c.line_to(px - sx * 40, y + 262)
        c.curve_to(px - sx * 20, y + 150, px - 40, y + 80, px - 36, y - 24); c.close_path(); col(c, "#FF8FAB"); c.fill()
    rrect(c, x - 80, y - 36, 440, 18, 9, "#B98556")

def bedroom(x):
    c, t = x.c, x.t
    def bg(cc):
        lin(cc, 0, 0, 0, 520, [(0, "#D9E8FF"), (1, "#C3D5FF")]); cc.rectangle(0, 0, W, 520); cc.fill()
        rng = random.Random(4)
        for _ in range(60):
            poly(cc, kit.star_pts(rng.random() * W, rng.random() * 480, 8), "#FFFFFF", 0.75)
        lin(cc, 0, 520, 0, 720, [(0, "#D7A46C"), (1, "#B07B48")]); cc.rectangle(0, 520, W, 200); cc.fill()
        for gx in range(0, W, 160): rrect(cc, gx, 520, 3, 200, 1, "#96653A", 0.6)
        rrect(cc, -10, 508, W + 20, 18, 6, "#F4E3CC")
        ell(cc, 640, 650, 420, 56, "#FFB6C8"); ell(cc, 640, 650, 340, 42, "#FFD3DF")
    layer(c, "bedroom", bg)
    window(c, 90, 90, t); curtains(c, 90, 90)

def bed(c, x, y, cover=True, t=0, part="all"):
    if part in ("all", "back"):
        rrect(c, x - 230, y - 190, 36, 200, 16, "#A9713F", 1, "#7C5030", 4)
        rrect(c, x + 196, y - 120, 36, 130, 16, "#A9713F", 1, "#7C5030", 4)
        rrect(c, x - 205, y - 62, 420, 60, 18, "#FFFFFF", 1, "#D5D0EC", 3)
        rrect(c, x - 190, y - 100, 130, 50, 24, "#FFF6B8", 1, "#E5CF6A", 3)
    if part in ("all", "front") and cover:
        rrect(c, x - 90, y - 92 + 4 * math.sin(t * 1.8), 300, 92, 36, "#6DB7F0", 1, "#3F86C4", 4)
        for i in range(5): star(c, x - 50 + i * 56, y - 46 + (i % 2) * 20, 13, "#FFF3A0")
        rrect(c, x - 215, y - 18, 440, 34, 14, "#8D5A32")

def bathroom(x):
    c, t = x.c, x.t
    def bg(cc):
        lin(cc, 0, 0, 0, 540, [(0, "#C9F2EC"), (1, "#AEE6DF")]); cc.rectangle(0, 0, W, 540); cc.fill()
        for gx in range(0, W, 90):
            for gy in range(280, 540, 66):
                rrect(cc, gx + 3, gy + 3, 84, 60, 10, "#FFFFFF" if (gx // 90 + gy // 66) % 2 else "#E6FBF8")
        lin(cc, 0, 540, 0, 720, [(0, "#8CC7D6"), (1, "#5F9FB3")]); cc.rectangle(0, 540, W, 180); cc.fill()
        ball(cc, 640, 225, 190, 185, "#F0C35A", "#FFF0B0", "#C9952C"); ell(cc, 640, 225, 166, 162, "#E4F6FF")
        for k in range(3):
            col(cc, "#FFFFFF", 0.6); cc.set_line_width(20 - k * 5); cc.move_to(520 + k * 50, 230 - k * 40); cc.line_to(590 + k * 50, 100 - k * 20); cc.stroke()
        rrect(cc, 80, 190, 210, 18, 9, "#B98556"); rrect(cc, 110, 110, 56, 80, 12, "#FF9F6B"); rrect(cc, 186, 130, 46, 60, 10, "#8FB8FF")
        rrect(cc, 1040, 150, 150, 26, 8, "#9AA6BC"); rrect(cc, 1056, 170, 118, 200, 18, "#FFD45C")
        for yy in (230, 270): rrect(cc, 1056, yy, 118, 14, 4, "#FFFFFF")
    layer(c, "bathroom", bg)

def sink(c, t, water=False):
    curve(c, [(860, 525), (860, 440), (800, 430), (794, 468)], "#B9C3D4", 24)
    rrect(c, 776, 456, 38, 24, 8, "#9AA6BC")
    if water:
        for i in range(16):
            u = (t * 2.6 + i / 16) % 1
            kit.raindrop(c, 795 + 6 * math.sin(i * 5), 488 + u * 60, 0.5, "#6FC4FF", 0.9)
    c.new_path(); c.move_to(440, 540); c.line_to(840, 540); c.curve_to(820, 640, 740, 660, 640, 660); c.curve_to(540, 660, 460, 640, 440, 540); c.close_path()
    lin(c, 0, 540, 0, 660, [(0, "#FFFFFF"), (1, "#CFE0EC")]); c.fill_preserve(); col(c, "#9BB7C9"); c.set_line_width(4); c.stroke()
    rrect(c, 420, 524, 440, 30, 15, "#FFFFFF", 1, "#9BB7C9", 3)
    rrect(c, 610, 655, 60, 70, 8, "#DDE8F0")

def toothbrush(c, x, y, rot=0.0, s=1.0, foam=0.0, t=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -90, -9, 150, 18, 9, "#FF5D9E", 1, "#C23B76", 3)
    rrect(c, 46, -12, 54, 20, 8, "#FF5D9E", 1, "#C23B76", 3)
    for i in range(7): rrect(c, 50 + i * 7, -30, 5, 20, 2, "#FFFFFF", 1, "#B8C8D8", 1)
    if foam > 0:
        for i in range(6):
            ell(c, 52 + i * 9, -32 - 4 * math.sin(t * 6 + i), 8 * foam, 8 * foam, "#FFFFFF", 0.95)
    c.restore()

def bubbles_at(c, t, cx, cy, n=12, spread=90, seed=5):
    rng = random.Random(seed)
    for i in range(n):
        u = (t * (0.5 + rng.random()) + rng.random()) % 1
        x = cx + (rng.random() - 0.5) * spread * 2; y = cy - u * 130; r = 5 + rng.random() * 12
        ell(c, x, y, r, r, "#FFFFFF", 0.55 * (1 - u)); ell(c, x - r * 0.3, y - r * 0.3, r * 0.25, r * 0.25, "#FFFFFF", 1 - u)

# ------------------------------------------------------------ sahneler
s0 = title_scene("Günaydın Pamuk!", "Pamuk ve Maviş", ["Günaydın! Ben Pamuk.", "Sabah uyanınca neler yaparım?", "Gel, sen de benimle birlikte yap!"], "sabah", "#E8702A")

L1 = ["Cik cik! Kuşlar uyandı, güneş doğdu.", "Pamuk, uyanma vakti!", "Gözlerimi açtım. Günaydın güneş! Günaydın Maviş!", "Şimdi gerinelim. Kollar yukarı, uzan, uzan!", "Ohh, ne güzel oldu."]
def f1(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.16 * (1 - ease_io(seg(t, x.at(3) - 0.6, x.at(3) + 0.2))), 640, 500)
    bedroom(x)
    awake = t > x.at(2)
    up = ease_io(seg(t, x.at(3) - 0.5, x.at(3) + 0.3))
    if up < 1:
        bed(c, 700, 660, part="back", t=t)
        pamuk(c, 690, 672 - 8 * awake, 0.95, t, "laugh" if t > x.at(2) + 1 else ("sleepy" if awake else "sleep"),
              "wave" if t > x.at(2) + 1.2 else "belly", x.m, shade=False)
        bed(c, 700, 660, part="front", t=t)
    else:
        bed(c, 960, 640, t=t)
        stretch = math.sin(min(math.pi, max(0, (t - x.at(3) - 1.0) / (x.end(3) - x.at(3)) * math.pi)))
        pamuk(c, 520, 665, 1.15, t, "calm" if stretch > 0.5 else "laugh", "up" if t < x.at(4) + 0.6 else "down", x.m, squash=-0.12 * stretch)
    fishbowl(x.f, 215, 610, 62, t)
    if t < x.at(2):
        for i in range(3):
            u = (t * 0.45 + i / 3) % 1
            text(c, "z", 760 + 80 * u, 380 - 130 * u, 26 + 26 * u, "#5B4BB0", "#FFFFFF", 4, a=1 - u)
    if x.at(0) < t < x.at(2):
        kit.bird(x.f, 230, 300 - abs(math.sin(t * 6)) * 14, 0.9, "#FFC928", t, True)
        for i in range(2):
            u = (t * 0.8 + i * 0.5) % 1
            text(c, "cik", 280 + 60 * u, 260 - 60 * u, 36, "#E8702A", "#FFFFFF", 5, a=1 - u)
    if t > x.at(1): tag(x, 1, "Uyandık!", "#E8702A")
s1 = scene(L1, f1, gaps=[0.7, 0.9, 0.7, 1.4, 0.5], tail=1.6, sfx=[(0, "chime"), (1, "ding")], wipe="#FFB04A")

L2 = ["Sırada elimi yüzümü yıkamak var.", "Musluğu açtım. Şır şır şır!", "Yüzüme su çarpıyorum. Bir, iki, üç!", "Havluyla kurulayalım. Pırıl pırıl oldum!"]
def f2(x):
    c, t = x.c, x.t
    bathroom(x)
    washing = x.at(1) <= t < x.at(3)
    splash_t = x.at(2) + x.cues.lens[2] * 0.45
    pamuk(c, 640, 610, 1.35, t, "calm" if splash_t < t < x.at(3) else ("laugh" if t > x.at(3) + 1.2 else "happy"),
          "cheek" if x.at(2) < t < x.end(3) - 0.6 else "down", x.m, shade=False)
    sink(c, t, washing)
    if washing and t > splash_t:
        n = min(3, 1 + int((t - splash_t) / 0.55))
        plate_text(c, str(n), 960, 330, 120, "#1F6FB0", 1.0)
        bubbles_at(c, t * 2, 640, 420, 18, 120)
    if x.at(3) < t < x.end(3) - 0.6:
        wob = math.sin(t * 14) * 20
        rrect(c, 570 + wob, 392, 140, 92, 26, "#FFD45C", 1, "#D9A92A", 4)
        for yy in (415, 445): rrect(c, 570 + wob, yy, 140, 10, 4, "#FFFFFF")
    if t > x.end(3) - 0.5:
        for i in range(7):
            a = t + i * 0.9
            twinkle(c, t, 640 + math.cos(a) * 190, 330 + math.sin(a) * 150, 24, "#FFF3A0", i)
    tag(x, 0, "Yüzümü yıkarım", "#1F6FB0", 62)
s2 = scene(L2, f2, gaps=[0.8, 0.9, 1.4, 0.8], tail=2.0, sfx=[(1, "splash"), (2, "splash"), (3, "chime")], wipe="#4FC3F7")

L3 = ["Şimdi diş fırçalama zamanı!", "Fırçaya bezelye kadar macun sürüyoruz.", "Yukarıdan aşağıya, yukarıdan aşağıya.", "Sağa sola, sağa sola.", "Küçük daireler çizelim, döne döne.", "Ağzımı çalkaladım. Dişlerim tertemiz!", "Dişlerimizi sabah ve akşam fırçalarız."]
def f3(x):
    c, t = x.c, x.t
    camera(c, 1 + 0.1 * ease_io(seg(t, x.at(2), x.at(2) + 1)) - 0.1 * ease_io(seg(t, x.at(5), x.at(5) + 1)), 640, 420)
    bathroom(x)
    brushing = x.at(2) <= t < x.at(5)
    pamuk(c, 640, 610, 1.35, t, "laugh" if brushing or t > x.at(5) + 0.8 else "happy", "hold" if brushing else "down", 0 if brushing else x.m, shade=False)
    sink(c, t, x.at(5) <= t < x.at(5) + 1.6)
    my = 610 - 1.35 * 146
    if brushing:
        ph = t * 9
        dx, dy, lab = 0, 0, ""
        if t < x.at(3): dy = math.sin(ph) * 34; lab = "Yukarı aşağı"
        elif t < x.at(4): dx = math.sin(ph) * 46; lab = "Sağa sola"
        else: dx = math.cos(ph) * 28; dy = math.sin(ph) * 28; lab = "Döne döne"
        toothbrush(c, 560 + dx, my + 14 + dy, -0.05, 1.05, 1.0, t)
        bubbles_at(c, t * 1.6, 660, my + 30, 14, 60, 9)
        plate_text(c, lab, 990, 430, 46, "#C23B76", 1.0)
    if x.at(1) <= t < x.at(2):
        toothbrush(c, 900, 420, -0.35, 1.7, pop(t, x.at(1) + 1.2), t)
        rrect(c, 960, 250, 150, 50, 16, "#8FD3FF", 1, "#3F8FC4", 4)
    if t > x.at(5) + 0.8:
        for i in range(8):
            a = t * 1.2 + i * 0.8
            twinkle(c, t, 640 + math.cos(a) * 210, 390 + math.sin(a) * 170, 24, "#FFFFFF", i)
    fishbowl(x.f, 210, 610, 64, t)
    tag(x, 0, "Diş fırçalama", "#C23B76")
    confetti(c, t - x.at(6), 640, 250, seed=33)
s3 = scene(L3, f3, gaps=[0.6, 1.4, 2.2, 2.4, 2.6, 0.8, 0.6], tail=1.8, sfx=[(5, "splash"), (6, "chime")], wipe="#FF8FB1")

SHIRTS = [("#FF5D5D", "kırmızı"), ("#3FA9F5", "mavi"), ("#FFCE2E", "sarı")]
def tshirt(c, x, y, color, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-34, -62), (-78, -40), (-66, -6), (-44, -16), (-44, 62), (44, 62), (44, -16), (66, -6), (78, -40), (34, -62), (16, -50), (-16, -50)], color, 1, mixc(color, "#000000", 0.25), 5)
    rrect(c, -44, 4, 88, 12, 4, "#FFFFFF", 0.7)
    c.restore()

L4 = ["Pijamamı çıkarıp giyineceğim. Hangi tişörtü seçsem?", "Kırmızı mı, mavi mi, sarı mı?", "Bugün mavi tişörtümü giyiyorum.", "Atkımı da taktım. Çok yakıştı!"]
def f4(x):
    c, t = x.c, x.t
    bedroom(x)
    pick = ease_io(seg(t, x.at(2) + 0.6, x.at(2) + 1.5))
    rrect(c, 690, 150, 500, 22, 11, "#B98556")
    for i, (cl, nm) in enumerate(SHIRTS):
        if i == 1 and pick > 0: continue
        sw = math.sin(t * 2 + i) * 0.05
        hl = x.at(1) + x.cues.lens[1] * i / 3 <= t < x.at(1) + x.cues.lens[1] * (i + 1) / 3
        cx = 770 + i * 170
        col(c, "#8A8A99"); c.set_line_width(5); c.move_to(cx, 170); c.line_to(cx, 205); c.stroke()
        c.save(); c.translate(cx, 270); c.rotate(sw); tshirt(c, 0, 0, cl, 1.2 if hl else 1.0); c.restore()
    worn = pick >= 1
    lift, sq = hop(t, x.at(2) + 1.5, 60, 0.5, 2)
    pamuk(c, 460, 665, 1.15, t, "laugh" if worn else "think", "up" if worn and t < x.at(3) else ("cheek" if t < x.at(2) else "point_r"), x.m, lift, sq,
          shirt="#3FA9F5" if worn else None, scarf="#FF5D73" if t > x.at(3) + 0.4 else None)
    if 0 < pick < 1:
        px, py = fly(pick, (940, 270), (460, 560), 100); tshirt(c, px, py, "#3FA9F5", 1.2)
    fishbowl(x.f, 1150, 590, 64, t)
    tag(x, 0, "Giyiniyorum", "#2E6FD0")
    confetti(c, t - x.at(3) - 0.4, 460, 260, seed=41)
s4 = scene(L4, f4, gaps=[0.8, 1.8, 1.2, 0.6], tail=1.8, sfx=[(2, "whoosh"), (3, "chime")], wipe="#7ED65A")

L5 = ["Karnım guruldadı. Kahvaltı zamanı!", "Masada ne var? Peynir, yumurta, zeytin, domates ve süt.", "Ham! Bir lokma peynir.", "Sıra yumurtada.", "Sütümü de içtim. Güçlendim!"]
def cheese(c, x, y):
    poly(c, [(x - 52, y + 24), (x + 52, y + 24), (x + 52, y - 14), (x - 52, y - 34)], "#FFF4C2", 1, "#D9B84A", 4)
    ell(c, x + 14, y + 6, 8, 6, "#F1DC8A"); ell(c, x - 24, y + 2, 6, 5, "#F1DC8A")
def egg(c, x, y):
    ball(c, x, y, 52, 34, "#FFFFFF", dark="#E3DEF2", line="#C9C2E0"); ball(c, x + 6, y - 6, 20, 18, "#FFC020", "#FFE680", "#F09000")
def olives(c, x, y):
    for dx, dy in ((-26, 6), (0, -10), (26, 6), (2, 14)):
        ball(c, x + dx, y + dy, 16, 13, "#5A6B2A", "#A8BE5A", "#2F3A12")
def tomatoes(c, x, y):
    for dx in (-26, 26):
        ball(c, x + dx, y, 28, 24, "#EE3B36", "#FF9B86", "#C41F2E"); ell(c, x + dx, y - 22, 12, 5, "#3FB24A")
def milk(c, x, y, fill=1.0):
    if fill > 0: rrect(c, x - 26, y - 60 + (1 - fill) * 90, 52, 90 * fill, 8, "#FFFFFF")
    rrect(c, x - 32, y - 70, 64, 104, 12, "#CFEFFF", 0.35, "#FFFFFF", 5)
FOODS = [cheese, egg, olives, tomatoes, milk]
def f5(x):
    c, t = x.c, x.t
    camera(c, 1.06, 640, 420)
    bedroom(x)
    eat = t > x.at(2)
    mouthful = any(x.at(i) + 0.55 < t < x.at(i) + 1.5 for i in (2, 3))
    pamuk(c, 640, 622, 1.2, t, "laugh" if t > x.at(4) + 1 else "happy", "up" if t > x.at(4) + 1.6 else "down",
          abs(math.sin(t * 9)) * 0.55 if mouthful else x.m, shade=False)
    rrect(c, 120, 560, 1040, 46, 20, "#D9A15B", 1, "#9A6430", 4)
    for lx in (190, 1050): rrect(c, lx, 600, 46, 130, 14, "#B47C4A")
    names_d = x.cues.lens[1]
    for i, fn in enumerate(FOODS):
        px = 210 + i * 215
        hl = x.at(1) + names_d * (0.3 + i * 0.14) <= t < x.at(1) + names_d * (0.3 + (i + 1) * 0.14)
        ell(c, px, 552, 90, 20, "#FFFFFF", 1, "#C9D4EA", 3)
        yy = 522 - (44 if hl else 0)
        gone = 0
        for j, fi in ((2, 0), (3, 1)):
            st = x.at(j)
            if i == fi and t > st:
                k = seg(t, st, st + 0.55); gone = 1
                if k < 1:
                    qx, qy = fly(k, (px, yy), (640, 650 - 1.15 * 148), 90)
                    c.save(); c.translate(qx, qy); c.scale(1 - 0.6 * k, 1 - 0.6 * k); fn(c, 0, 0); c.restore()
        if fn is milk:
            drink = seg(t, x.at(4) + 0.3, x.at(4) + 2.0)
            milk(c, px - (px - 700) * ease_io(seg(t, x.at(4), x.at(4) + 0.4)) * (1 - ease_io(seg(t, x.at(4) + 2.0, x.at(4) + 2.5))), yy - 4, 1 - drink * 0.9)
        elif not gone:
            c.save(); c.translate(px, yy); c.scale(1.5 if hl else 1.25, 1.5 if hl else 1.25); fn(c, 0, -6); c.restore()
    tag(x, 0, "Kahvaltı", "#D9671F")
    confetti(c, t - x.at(4) - 2.0, 640, 250, seed=53)
s5 = scene(L5, f5, gaps=[0.7, 0.8, 1.6, 1.6, 0.6], tail=2.8, sfx=[(2, "pop"), (3, "pop"), (4, "chime")], wipe="#FFC24D")

L6 = ["Oyun oynamadan önce odamı topluyorum.", "Top sepete. Bir!", "Ayıcık sepete. İki!", "Blok sepete. Üç!", "Kitap sepete. Dört!", "Odam tertemiz oldu. Aferin bana!"]
def ballt(c, x, y):
    ball(c, x, y, 46, 46, "#FF5D5D"); curve(c, [(x - 44, y), (x - 18, y - 22), (x + 18, y - 22), (x + 44, y)], "#FFFFFF", 11)
def teddy(c, x, y):
    for sx in (-1, 1): ball(c, x + sx * 30, y - 52, 17, 17, "#C98F55"); ball(c, x + sx * 34, y + 30, 17, 20, "#B87C44")
    ball(c, x, y + 14, 36, 40, "#C98F55"); ball(c, x, y - 26, 38, 34, "#D5A06A")
    for sx in (-1, 1): ell(c, x + sx * 13, y - 32, 5, 6, INK)
    ball(c, x, y - 17, 14, 11, "#F3D9B0"); ell(c, x, y - 21, 6, 4, INK)
def cube(c, x, y):
    rrect(c, x - 40, y - 40, 80, 80, 12, "#3FC380", 1, "#2A8A58", 5); star(c, x, y, 24, "#FFFFFF")
def book(c, x, y):
    rrect(c, x - 48, y - 34, 96, 68, 8, "#8E6BE0", 1, "#5B3FA8", 5); rrect(c, x - 34, y - 34, 10, 68, 3, "#5B3FA8"); heart_(c, x + 12, y, 0.34)
def heart_(c, x, y, s): kit.heart(c, x, y, s, "#FFD0DC")
TOYS = [(ballt, (200, 640)), (teddy, (370, 610)), (cube, (850, 650)), (book, (1010, 620))]
def f6(x):
    c, t = x.c, x.t
    bedroom(x)
    bed(c, 1010, 540, t=t)
    kit.basket_back(c, 640, 690, 1.05)
    cnt = 0
    for i, (fn, pos) in enumerate(TOYS):
        st = x.at(i + 1)
        k = seg(t, st + 0.3, st + 1.2)
        px, py = pos
        if t > st + 0.3:
            px, py = fly(k, pos, (640 + (i - 1.5) * 52, 600), 260)
        if k >= 1: cnt += 1
        c.save(); c.translate(px, py); c.rotate(k * 6.28 if 0 < k < 1 else 0); c.scale(lerp(1.15, 0.8, k), lerp(1.15, 0.8, k)); fn(c, 0, 0); c.restore()
    kit.basket_front(c, 640, 690, 1.05)
    lift, sq = hop(t, x.at(5), 80, 0.55, 3)
    pamuk(c, 620, 500, 0.9, t, "laugh" if t > x.at(5) else "happy", "up" if t > x.at(5) else "point_r", x.m, lift, sq, shirt="#3FA9F5")
    for i in range(1, 5):
        if x.at(i) + 0.9 <= t < x.at(i + 1) + 0.9 if i < 4 else x.at(4) + 0.9 <= t < x.at(5):
            plate_text(c, str(i), 860, 300, 130, "#2A8A58", pop(t, x.at(i) + 0.9, 0.3))
    tag(x, 0, "Toparlanma", "#2A8A58")
    confetti(c, t - x.at(5), 640, 240, seed=61)
s6 = scene(L6, f6, gaps=[0.7, 1.4, 1.4, 1.4, 1.4, 0.5], tail=2.0, sfx=[(1, "whoosh"), (2, "whoosh"), (3, "whoosh"), (4, "whoosh"), (5, "chime")], wipe="#3FC380")

ROUTINE = ["Uyandım", "Yıkandım", "Dişlerimi fırçaladım", "Giyindim", "Kahvaltı yaptım"]
def icon(x, i, cx, cy, s):
    c = x.c
    if i == 0:
        ball(c, cx, cy, 46 * s, 46 * s, "#FFD43B", "#FFF7B8", "#FFB224")
        for k in range(10):
            a = k * 0.628 + x.t * 0.5
            curve(c, [(cx + math.cos(a) * 54 * s, cy + math.sin(a) * 54 * s)] * 2 + [(cx + math.cos(a) * 66 * s, cy + math.sin(a) * 66 * s)] * 2, "#FFB224", 7 * s)
    elif i == 1:
        for dx, dy, k in ((0, -12, 1.5), (-34, 22, 1.0), (34, 26, 0.9)): kit.raindrop(c, cx + dx * s, cy + dy * s, k * s * 1.3, "#4AA8F0")
    elif i == 2: toothbrush(c, cx - 4 * s, cy + 8 * s, -0.6, 0.95 * s, 1.0, x.t)
    elif i == 3: tshirt(c, cx, cy, "#3FA9F5", 0.85 * s)
    else: egg(c, cx, cy)

L7 = ["Sabah neler yaptık? Birlikte sayalım.", "Bir: uyandık.", "İki: yıkandık.", "Üç: dişlerimizi fırçaladık.", "Dört: giyindik.", "Beş: kahvaltı yaptık.", "Artık güne hazırız!"]
def f7(x):
    c, t = x.c, x.t
    outdoor(c, t, "sabah", ground=520)
    for i in range(5):
        cx = 160 + i * 240; active = x.at(i + 1) <= t < x.at(i + 1) + 1.6
        cy = 300 - (26 * abs(math.sin((t - x.at(i + 1)) * 5)) if active else 0)
        k = pop(t, x.at(i + 1) - 0.1)
        if card(c, cx, cy, 104 * (1.14 if active else 1), k, ring="#2EC27E" if t > x.at(i + 1) else "#FFB800"):
            icon(x, i, cx, cy, 1.1 if active else 0.95)
            plate_text(c, str(i + 1), cx, 470, 54, "#E8702A", k)
    plate_text(c, "Sabah rutinim", W / 2, 120, 64, "#E8702A", pop(t, 0.5))
    lift, sq = hop(t, x.at(6), 60, 0.5, 3)
    pamuk(c, 640, 718, 0.72, t, "laugh" if t > x.at(6) else "happy", "up" if t > x.at(6) else "down", x.m, lift, sq, shirt="#3FA9F5")
    confetti(c, t - x.at(6), 640, 260, seed=71)
s7 = scene(L7, f7, gaps=[0.8, 1.2, 1.2, 1.2, 1.2, 1.2, 0.5], tail=1.8, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "chime")], wipe="#FF8FB1")

L8 = ["Sabah tekerlemesi! Benimle yap.", "Uyan uyan, gerin gerin!", "Yıka yıka, pırıl pırıl!", "Fırça fırça, fış fış fış!", "Giyin giyin, hop hop hop!", "Günaydın dünya, günaydın!"]
def f8(x):
    c, t = x.c, x.t
    camera(c, 1.04 + 0.04 * math.sin(t * 0.8), 640, 420)
    outdoor(c, t, "gun")
    flowers(c, t, ((90, 668, "#FF6B8B"), (175, 702, "#FFFFFF"), (1110, 672, "#C084FC"), (1200, 704, "#FFD93B")))
    butterfly(c, t, 640, 250, "#FF8FC0", 0.4, 420); butterfly(c, t, 640, 220, "#FFB443", 3.0, 380)
    i = 0
    for j in range(1, 6):
        if t >= x.at(j): i = j
    mood, arms = {0: ("happy", "wave"), 1: ("calm", "up"), 2: ("laugh", "cheek"), 3: ("laugh", "hold"), 4: ("happy", "up"), 5: ("laugh", "wave")}[i]
    lift = abs(math.sin(t * 5.5)) * 40 if i >= 4 else 0
    pamuk(c, 480, 662, 1.2, t, mood, arms, x.m, lift, -0.1 * abs(math.sin(t * 3)) if i == 1 else 0, tilt=0.07 * math.sin(t * 6) if i == 2 else 0, shirt="#3FA9F5")
    if i == 3: toothbrush(c, 420 + math.sin(t * 14) * 30, 662 - 1.2 * 146 + 14, 0, 1.0, 1.0, t)
    if i == 2: bubbles_at(c, t * 1.5, 480, 420, 16, 130, 12)
    tospik(c, 965, 668, 1.1, t, 0, "happy", flip=True)
    fishbowl(x.f, 690, 612, 58, t)
    for k in range(7):
        u = (t * 0.35 + k / 7) % 1
        nx = 90 + (k * 197) % 1100; cl = ("#FF4D6D", "#2E9BFF", "#2EC27E", "#9B5DE5")[k % 4]
        ell(c, nx, 520 - u * 430, 14, 11, cl, 1 - u); curve(c, [(nx + 12, 518 - u * 430), (nx + 12, 500 - u * 430), (nx + 12, 486 - u * 430), (nx + 12, 474 - u * 430)], cl, 5, 1 - u)
s8 = scene(L8, f8, gaps=[0.7, 0.9, 0.9, 0.9, 0.9, 0.6], tail=2.0, sfx=[(1, "boing"), (5, "chime")], wipe="#7ED65A")

s9 = outro_scene(["Sen de sabah rutinini yapmayı unutma.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "gun")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
EPISODES = [("20261225_u4_sabah", SCENES, 1280, 720, 29)]

class _X:
    def __init__(s, f): s.f, s.c, s.t = f, f.c, 1.3
def cover(f):
    x = _X(f); c = f.c
    outdoor(c, 1.0, "sabah", sun_xy=None, ground=500)
    pamuk(c, 340, 712, 1.3, 1.0, "laugh", "up", 0.7, shirt="#3FA9F5")
    for i, (cx, cy) in enumerate(((760, 420), (1010, 390), (900, 610))):
        card(c, cx, cy, 110, 1.0)
        icon(x, (0, 2, 4)[i], cx, cy, 1.2)
COVERS = {"20261225_u4_sabah": cover}
