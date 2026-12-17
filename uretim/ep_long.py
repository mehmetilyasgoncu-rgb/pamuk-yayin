import sys; sys.path.insert(0, '/home/claude/scripts')
from kit import *

W, H = 1280, 720
RAINBOW = ["#E8283C", "#FF8A1F", "#FFD93B", "#3FB950", "#3B82F6", "#8B5CF6"]

def popk(t, t0, d=0.5):
    return back(seg(t, t0, t0 + d))

# =============== VIDEO 1: renkler ===============
def v1_intro(f, t, dur, cues):
    c = f.c
    meadow(f, t); sun(c, 1140, 105, 50, t); clouds(f, t, 3, 90)
    rainbow_text(c, "Tavşan Pamuk", 640, 150, 90 * popk(t, 0.1), ["#FF6B8B", "#FF8A1F", "#3B82F6", "#3FB950"], "#FFFFFF", 9)
    rainbow_text(c, "ile Renkler", 640, 255, 90 * popk(t, 0.45), RAINBOW, "#FFFFFF", 9)
    bunny(f, 640, 700, 1.35, t, hop=abs(math.sin(t * 3.2)) * 16, wave=1, mouth=mouth(t, cues))

def color_scene(hexc, label, obj, lines, gaps, name):
    def draw(f, t, dur, cues):
        c = f.c
        vgrad(f, [(0, mixc(hexc, "#FFFFFF", 0.78)), (1, mixc(hexc, "#FFFFFF", 0.93))])
        for i in range(6):
            r = 55 + i * 14
            ell(c, (i * 263 + t * 12 * (1 + i % 3)) % (f.W + 200) - 100, 110 + (i * 97) % 480, r, r, hexc, 0.07)
        hill(f, f.H * 0.88, 10, 0.008, 1.0, mixc(hexc, "#FFFFFF", 0.55))
        ans = cues[2]
        a_in = popk(t, cues[0] - 0.3, 0.6)
        k = seg(t, ans, ans + 0.5)
        bounce = abs(math.sin((t - ans) * 5)) * 28 * (1 - seg(t, ans, ans + 2.5) * 0.7) if t > ans else 0
        if t > ans:
            sparkles(f, t, 850, 330, 260, 12, "#FFFFFF", 18, seed=5)
        if a_in > 0.02:
            obj(f, 850, 330 - bounce, a_in * (1 + 0.08 * back(k)), t)
        if cues[1] < t < ans:   # question bubble
            q = popk(t, cues[1], 0.35)
            rrect(c, 395 - 55 * q, 215 - 55 * q, 110 * q, 110 * q, 40 * q, "#FFFFFF", 0.95, hexc, 5)
            poly(c, [(375, 262), (360, 300), (405, 268)], "#FFFFFF", 0.95)
            text(c, "?", 395, 215 + 36 * q, 100 * q, hexc)
        if t > ans:
            w = popk(t, ans, 0.5)
            text(c, label, 850, 640, 130 * w, hexc, "#FFFFFF", 10)
        talk = mouth(t, cues)
        hop = abs(math.sin((t - ans) * 6)) * 34 if ans < t < ans + 2.2 else 0
        bunny(f, 230, 670, 1.1, t, hop=hop, wave=1 if t > ans else 0, mouth=talk, look=10)
    return Scene(lines, draw, gaps, sfx=[(0, "pop"), (2, "ding")], name=name)

def obj_apple(f, x, y, s, t): apple(f.c, x, y, 2.7 * s, "#E8283C", t)
def obj_sun(f, x, y, s, t): sun(f.c, x, y, 105 * s, t)
def obj_balloon(f, x, y, s, t): balloon(f.c, x, y - 40 + math.sin(t * 2) * 10, 2.3 * s, "#2F7BFF", t, slen=0.5)
def obj_leaf(f, x, y, s, t): leaf(f.c, x, y, 2.3 * s, "#2EAD4B", -0.45 + math.sin(t * 1.6) * 0.12)
def obj_carrot(f, x, y, s, t): carrot(f.c, x - 20, y - 70, 1.85 * s, 0.55 + math.sin(t * 2) * 0.05)

def v1_outro(f, t, dur, cues):
    c = f.c
    meadow(f, t); sun(c, 150, 110, 46, t); clouds(f, t, 2, 100)
    p = ease_out(seg(t, 0.2, 2.4))
    for i, rc in enumerate(RAINBOW):
        c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_BUTT); col(c, rc)
        c.new_path(); c.arc(640, 560, 400 - i * 36, math.pi, math.pi + math.pi * p); c.stroke()
    text(c, "Aferin!", 640, 150, 110 * popk(t, 0.3), "#FF6B8B", "#FFFFFF", 10)
    sparkles(f, t, 640, 330, 420, 12, "#FFE066", 18, seed=9)
    bunny(f, 640, 700, 1.3, t, hop=abs(math.sin(t * 3.4)) * 20, wave=1, mouth=mouth(t, cues))

V1 = [
    Scene(["Merhaba çocuklar! Ben Tavşan Pamuk.", "Bugün birlikte renkleri öğreneceğiz.", "Hazır mısınız? Haydi başlayalım!"], v1_intro, [0.3, 0.3, 0.2], sfx=[], name="intro"),
    color_scene("#E8283C", "Kırmızı", obj_apple, ["Bak, bu bir elma!", "Elma ne renk?", "Kırmızı! Elma kırmızı."], [0.3, 2.3, 0.2], "red"),
    color_scene("#F5B800", "Sarı", obj_sun, ["Gökyüzünde parlayan güneşe bak!", "Güneş ne renk?", "Sarı! Güneş sarı."], [0.3, 2.3, 0.2], "yellow"),
    color_scene("#2F7BFF", "Mavi", obj_balloon, ["Vay, uçan bir balon!", "Balon ne renk?", "Mavi! Balon mavi."], [0.3, 2.3, 0.2], "blue"),
    color_scene("#2EAD4B", "Yeşil", obj_leaf, ["Ağaçtan bir yaprak düştü!", "Yaprak ne renk?", "Yeşil! Yaprak yeşil."], [0.3, 2.3, 0.2], "green"),
    color_scene("#FF8A1F", "Turuncu", obj_carrot, ["Havuç, tavşanların en sevdiği yiyecek!", "Havuç ne renk?", "Turuncu! Havuç turuncu."], [0.3, 2.3, 0.2], "orange"),
    Scene(["Aferin size! Kırmızı, sarı, mavi, yeşil ve turuncu.", "Hepsini öğrendik!", "Hoşça kalın, yine görüşürüz!"], v1_outro, [0.3, 0.3, 0.2], name="outro"),
]

# =============== VIDEO 2: sayılar (Balık Maviş) ===============
def ocean(f, t):
    c = f.c
    vgrad(f, [(0, "#5BCBFF"), (0.55, "#1E88E5"), (1, "#0B3F8F")])
    for i in range(5):
        x0 = 150 + i * 260 + math.sin(t * 0.4 + i) * 40
        poly(c, [(x0, 0), (x0 + 70, 0), (x0 + 240 + math.sin(t * 0.5 + i) * 30, f.H), (x0 + 60, f.H)], "#FFFFFF", 0.06)
    hill(f, f.H * 0.9, 12, 0.007, 2.0, "#F2D49B")
    for i, sx in enumerate((90, 230, 1010, 1160, 640, 420)):
        col(c, ("#2FAE62", "#1E9E6E", "#3FBF6A")[i % 3]); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        h = 110 + (i % 3) * 40
        c.new_path(); c.move_to(sx, f.H * 0.93)
        for k in range(1, 6):
            c.line_to(sx + math.sin(t * 1.6 + i + k * 0.8) * 14 * k / 3, f.H * 0.93 - h * k / 5)
        c.stroke()
    bubbles(f, t)

FCOL = ["#FF6B6B", "#FF9F43", "#FFD93B", "#4CD964", "#3B82F6", "#A855F7", "#FF6BB5", "#14B8A6", "#F97316", "#6366F1"]

def v2_intro(f, t, dur, cues):
    c = f.c; ocean(f, t)
    rainbow_text(c, "Balık Maviş ile", 640, 140, 84 * popk(t, 0.1), ["#FFFFFF", "#FFE066"], "#0B3F8F", 8)
    rainbow_text(c, "Sayılar", 640, 245, 110 * popk(t, 0.4), ["#FF6B6B", "#FFD93B", "#4CD964", "#FF9F43"], "#FFFFFF", 9)
    fish(f, 640 + math.sin(t * 1.2) * 20, 480 + math.sin(t * 2) * 12, 2.0, "#2F8CFF", t, mouth=mouth(t, cues))

def v2_count(f, t, dur, cues):
    c = f.c; ocean(f, t)
    n = sum(1 for cu in cues if t >= cu)
    for i in range(10):
        row, colm = divmod(i, 5)
        x = 190 + colm * 225; y = 290 + row * 200
        k = popk(t, cues[i], 0.4) if t >= cues[i] else 0
        if k > 0.02:
            fish(f, x + math.sin(t * 2 + i) * 8, y + math.sin(t * 2.5 + i) * 6, 0.95 * k, FCOL[i], t + i)
            text(c, str(i + 1), x, y + 90, 46 * k, "#FFFFFF", "#0B3F8F", 6)
    if n:
        text(c, str(n), 640, 175, 130 * (1 + 0.25 * max(0, 1 - (t - cues[n - 1]) * 4)), "#FFFFFF", "#0B3F8F", 10)

def starfish(c, x, y, r, t, color="#FF9F43", face=True, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot)
    star(c, 0, 0, r, color, 0, "#E27A12", 4)
    c.restore()
    ell(c, x - r * 0.18, y - r * 0.05, r * 0.07, r * 0.09, "#2B2B3A"); ell(c, x + r * 0.18, y - r * 0.05, r * 0.07, r * 0.09, "#2B2B3A")
    col(c, "#2B2B3A"); c.set_line_width(3); c.arc(x, y + r * 0.04, r * 0.16, 0.3, math.pi - 0.3); c.stroke()

def v2_stars(f, t, dur, cues):
    c = f.c; ocean(f, t)
    pos = [(380, 460), (640, 400), (900, 470)]
    for i, (x, y) in enumerate(pos):
        k = popk(t, cues[0] + i * 0.15, 0.5)
        pulse = 1 + 0.35 * max(0, 1 - (t - cues[3 + i]) * 3) if t >= cues[3 + i] else 1
        if k > 0.02:
            starfish(c, x, y + math.sin(t * 2 + i) * 6, 95 * k * pulse, t, FCOL[i + 1], rot=math.sin(t + i) * 0.15)
        if t >= cues[3 + i]:
            text(c, str(i + 1), x, y - 110, 90 * popk(t, cues[3 + i], 0.3), "#FFFFFF", "#0B3F8F", 8)
    if cues[1] < t < cues[3]:
        q = popk(t, cues[1], 0.3); text(c, "?", 640, 190, 170 * q, "#FFE066", "#0B3F8F", 9)
    if t >= cues[5]:
        text(c, "3", 640, 150, 150 * popk(t, cues[5], 0.4), "#FFE066", "#0B3F8F", 11)
    fish(f, 160, 200 + math.sin(t * 2) * 10, 1.0, "#2F8CFF", t, mouth=mouth(t, cues))

def v2_add(f, t, dur, cues):
    c = f.c; ocean(f, t)
    fish(f, 360, 300 + math.sin(t * 2) * 8, 1.0, FCOL[0], t); fish(f, 360, 480 + math.sin(t * 2.3) * 8, 1.0, FCOL[1], t + 1)
    if t > cues[1] - 0.5:
        p = ease_out(seg(t, cues[1] - 0.5, cues[1] + 1.2))
        fish(f, lerp(1450, 700, p), 390 + math.sin(t * 2) * 8, 1.1, FCOL[4], t + 2, flip=True)
    if cues[2] < t < cues[3]:
        text(c, "?", 980, 400, 200 * popk(t, cues[2], 0.3), "#FFE066", "#0B3F8F", 10)
    if t > cues[3]:
        text(c, "2 + 1 = 3" if t > cues[4] else "2 + 1 = ?", 640, 130, 110 * popk(t, cues[3], 0.4), "#FFFFFF", "#0B3F8F", 9)
    if t > cues[4]:
        sparkles(f, t, 600, 390, 330, 12, "#FFE066", 18, seed=2)

def v2_down(f, t, dur, cues):
    c = f.c; ocean(f, t)
    n = sum(1 for cu in cues[1:11] if t >= cu)
    # bubbles in arc; pop order from highest index
    for i in range(10):
        ang = math.pi * (0.08 + 0.84 * i / 9)
        x = 640 - math.cos(ang) * 480; y = 590 - math.sin(ang) * 340
        pop_t = cues[1 + (9 - i)]
        if t < pop_t:
            r = 44 + math.sin(t * 3 + i) * 3
            ell(c, x, y, r, r, "#FFFFFF", 0.35, "#FFFFFF", 4); ell(c, x - r * 0.3, y - r * 0.3, r * 0.22, r * 0.22, "#FFFFFF", 0.8)
            text(c, str(i + 1), x, y + 14, 44, "#FFFFFF", "#0B3F8F", 5)
        elif t < pop_t + 0.35:
            q = (t - pop_t) / 0.35
            ell(c, x, y, 44 + q * 40, 44 + q * 40, "#FFFFFF", 0.6 * (1 - q), "#FFFFFF", 4)
    if n:
        text(c, str(11 - n), 640, 345, 190 * (1 + 0.2 * max(0, 1 - (t - cues[n]) * 4)), "#FFFFFF", "#0B3F8F", 12)
    tt = t - cues[11]
    if tt > 0:
        yy = 520 - ease_io(seg(tt, 0.1, 1.6)) * 700
        fish(f, 640, yy, 1.3, "#2F8CFF", t, mouth=0.6)
    else:
        fish(f, 640, 520, 1.3, "#2F8CFF", t, mouth=mouth(t, cues))

def v2_outro(f, t, dur, cues):
    c = f.c; ocean(f, t)
    text(c, "Aferin!", 640, 150, 120 * popk(t, 0.3), "#FFE066", "#0B3F8F", 11)
    for i in range(10):
        x = (i * 170 + t * (60 + 8 * (i % 3))) % (f.W + 300) - 150
        fish(f, x, 300 + (i % 3) * 130 + math.sin(t * 2 + i) * 14, 0.7, FCOL[i], t + i)
    fish(f, 640, 540 + math.sin(t * 2) * 10, 1.5, "#2F8CFF", t, mouth=mouth(t, cues))
    sparkles(f, t, 640, 330, 420, 10, "#FFFFFF", 14, seed=4)

V2 = [
    Scene(["Merhaba! Ben Balık Maviş.", "Bugün birlikte sayı sayacağız.", "Hazırsanız, haydi başlayalım!"], v2_intro, [0.3, 0.3, 0.2], name="intro"),
    Scene(["Bir,", "iki,", "üç,", "dört,", "beş,", "altı,", "yedi,", "sekiz,", "dokuz,", "on!"], v2_count, [0.35] * 10, tail=1.2,
          sfx=[(i, "pop") for i in range(10)], name="count"),
    Scene(["Bak, deniz dibinde yıldız balıkları var!", "Kaç tane yıldız balığı var?", "Birlikte sayalım.", "Bir,", "iki,", "üç!", "Üç yıldız balığı!"],
          v2_stars, [0.3, 2.4, 0.4, 0.3, 0.3, 0.3, 0.2], sfx=[(3, "pop"), (4, "pop"), (5, "pop"), (6, "ding")], name="stars"),
    Scene(["Maviş'in iki arkadaşı var.", "Bir balık daha geldi!", "Hepsi kaç balık?", "Bir, iki, üç!", "Üç balık!"],
          v2_add, [0.4, 0.3, 2.4, 0.3, 0.2], sfx=[(1, "pop"), (4, "ding")], name="add"),
    Scene(["Şimdi de geriye doğru sayalım!", "On,", "dokuz,", "sekiz,", "yedi,", "altı,", "beş,", "dört,", "üç,", "iki,", "bir!", "Fışşş!"],
          v2_down, [0.4] + [0.3] * 9 + [0.3, 0.2], sfx=[(i, "pop") for i in range(1, 11)] + [(11, "boing")], name="down"),
    Scene(["Aferin size! On'a kadar saydık.", "Çok güzel saydınız!", "Hoşça kalın, yine görüşürüz!"], v2_outro, [0.3, 0.3, 0.2], name="outro"),
]

# =============== VIDEO 3: şekiller ===============
def shape_path(c, kind, x, y, r, color, rot=0, line="#00000022", lw=5):
    c.save(); c.translate(x, y); c.rotate(rot)
    if kind == "daire":
        ell(c, 0, 0, r, r, color, 1, line, lw)
    elif kind == "kare":
        rrect(c, -r, -r, 2 * r, 2 * r, r * 0.14, color, 1, line, lw)
    elif kind == "üçgen":
        poly(c, [(0, -r * 1.05), (r * 1.15, r * 0.85), (-r * 1.15, r * 0.85)], color, 1, line, lw)
    elif kind == "dikdörtgen":
        rrect(c, -r * 1.35, -r * 0.8, r * 2.7, r * 1.6, r * 0.12, color, 1, line, lw)
    elif kind == "yıldız":
        poly(c, star_pts(0, 0, r * 1.15, 0), color, 1, line, lw)
    c.restore()

def face(c, x, y, r, t, talk=0.0):
    for sx in (-1, 1):
        ell(c, x + sx * r * 0.3, y - r * 0.1, r * 0.1, r * 0.13, "#FFFFFF"); ell(c, x + sx * r * 0.3 + 3, y - r * 0.08, r * 0.055, r * 0.07, "#2B2B3A")
    col(c, "#2B2B3A"); c.set_line_width(max(3, r * 0.04))
    if talk > 0.05:
        ell(c, x, y + r * 0.2, r * 0.14, r * 0.05 + r * 0.1 * talk, "#C23B5A", 1, "#2B2B3A", 3)
    else:
        c.arc(x, y + r * 0.12, r * 0.2, 0.3, math.pi - 0.3); c.stroke()
    ell(c, x - r * 0.45, y + r * 0.12, r * 0.09, r * 0.06, "#FF9DB5", 0.7); ell(c, x + r * 0.45, y + r * 0.12, r * 0.09, r * 0.06, "#FF9DB5", 0.7)

def obj_gift(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -80, 220, 190, 10, "#FF6B8B", 1, "#00000022", 4)
    rrect(c, -125, -115, 250, 52, 10, "#FF4F76", 1, "#00000022", 4)
    rrect(c, -18, -115, 36, 225, 4, "#FFE066"); 
    ell(c, -30, -135, 34, 24, "#FFE066", 1, "#E0B800", 3); ell(c, 30, -135, 34, 24, "#FFE066", 1, "#E0B800", 3); ell(c, 0, -125, 14, 14, "#FFC933")
    c.restore()

def obj_tent(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(0, -130), (150, 110), (-150, 110)], "#FF9F43", 1, "#00000022", 4)
    poly(c, [(0, -10), (52, 110), (-52, 110)], "#7A4A22")
    col(c, "#6B4423"); c.set_line_width(6); c.move_to(0, -130); c.line_to(0, -190); c.stroke()
    poly(c, [(0, -190), (52 + math.sin(t * 4) * 5, -172), (0, -154)], "#E8283C")
    c.restore()

def obj_night(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -190, -150, 380, 300, 26, "#1B2559")
    ell(c, -70, -30, 62, 62, "#FFE9A8"); ell(c, -40, -48, 54, 54, "#1B2559")
    for i, (sx, sy, sr) in enumerate(((60, -80, 22), (120, 10, 15), (20, 70, 18), (-120, 80, 14), (110, -100, 12))):
        star(c, sx, sy, sr * (1 + 0.25 * math.sin(t * 4 + i)), "#FFE066", t * 0.5)
    c.restore()

def shape_scene(kind, word, color, obj, lines, gaps):
    def draw(f, t, dur, cues):
        c = f.c
        vgrad(f, [(0, mixc(color, "#FFFFFF", 0.8)), (1, mixc(color, "#FFFFFF", 0.94))])
        for i in range(6):
            r = 50 + i * 13
            ell(c, (i * 241 - t * 11 * (1 + i % 3)) % (f.W + 200) - 100, 100 + (i * 131) % 520, r, r, color, 0.07)
        sparkles(f, t, 640, 380, 380, 8, "#FFFFFF", 16, seed=11)
        k = popk(t, cues[0] - 0.2, 0.6)
        mv = ease_io(seg(t, cues[2] - 0.3, cues[2] + 0.5))
        x = lerp(640, 330, mv); r = lerp(170, 105, mv)
        yy = lerp(380, 420, mv) + math.sin(t * 2.2) * 6
        if k > 0.02:
            shape_path(c, kind, x, yy, r * k, color, math.sin(t * 1.5) * 0.04)
            face(c, x, yy + (8 if kind == "üçgen" else 0), r * k * 0.8, t, mouth(t, cues))
        text(c, word, x, 140, 100 * popk(t, cues[0], 0.5), color, "#FFFFFF", 9)
        if t > cues[2]:
            o = popk(t, cues[2] + 0.2, 0.6)
            if o > 0.02:
                if kind == "daire":
                    sun(c, 940, 400, 110 * o, t)
                else:
                    obj(c, 900, 420, 1.3 * o, t)
            text(c, "→", 640, 440, 130 * o, "#FFFFFF", mixc(color, "#000000", 0.2), 8)
        bunny(f, 1190, 705, 0.6, t, wave=0, mouth=0, look=-10)
    return Scene(lines, draw, gaps, sfx=[(0, "pop"), (2, "ding")], name=kind)

def v3_intro(f, t, dur, cues):
    c = f.c
    meadow(f, t); sun(c, 1180, 100, 46, t); clouds(f, t, 3, 90)
    rainbow_text(c, "Tavşan Pamuk ile", 600, 130, 72 * popk(t, 0.1), ["#FF6B8B", "#FF8A1F", "#3B82F6", "#3FB950"], "#FFFFFF", 8)
    rainbow_text(c, "Şekiller", 640, 240, 110 * popk(t, 0.45), RAINBOW, "#FFFFFF", 10)
    for i, (kd, cl) in enumerate((("daire", "#FF6B8B"), ("kare", "#3B82F6"), ("üçgen", "#FFD93B"), ("yıldız", "#A855F7"))):
        x = 200 + i * 290; y = 520 - abs(math.sin(t * 2.4 + i * 0.9)) * 70
        shape_path(c, kind=kd, x=x, y=y, r=46 * popk(t, 0.9 + i * 0.2), color=cl)
    bunny(f, 640, 705, 1.0, t, hop=abs(math.sin(t * 3.2)) * 14, wave=1, mouth=mouth(t, cues))

def v3_house(f, t, dur, cues):
    c = f.c
    meadow(f, t); clouds(f, t, 2, 90)
    cx, base = 640, 640
    w = popk(t, cues[1], 0.5)
    if w > 0.02:
        rrect(c, cx - 150 * w, base - 270 * w, 300 * w, 270 * w, 8, "#FFC76B", 1, "#00000022", 4)
        if cues[1] + 0.5 < t < cues[3]:
            text(c, "kare", cx, base - 110, 70 * w, "#FFFFFF", "#C4852A", 7)
    if t > cues[2]:
        d = ease_out(seg(t, cues[2], cues[2] + 0.5))
        poly(c, [(cx, base - 270 - 150 * d), (cx + 190, base - 270 + 0 * d - 10 + (1 - d) * -300 + 0), (cx - 190, base - 270 - 10 + (1 - d) * -300)], "#E8553D", 1, "#00000022", 4) if False else None
        ry = (1 - d) * -260
        poly(c, [(cx, base - 420 + ry), (cx + 190, base - 270 + ry), (cx - 190, base - 270 + ry)], "#E8553D", 1, "#00000022", 4)
        if d >= 1 and t < cues[3]:
            text(c, "üçgen", cx, base - 305, 50, "#FFFFFF", "#9C2F1D", 6)
    if t > cues[3]:
        k = popk(t, cues[3], 0.4)
        rrect(c, cx - 38 * k, base - 140 * k, 76 * k, 140 * k, 8, "#8D5A32", 1, "#00000022", 3)
        ell(c, cx + 20, base - 70, 6, 6, "#FFD93B")
        for sx in (-95, 95):
            rrect(c, cx + sx - 30, base - 210, 60, 60, 6, "#BFE9FF", 1, "#FFFFFF", 6)
    if t > cues[4]:
        k = popk(t, cues[4], 0.5); sun(c, 1100, 120, 52 * k, t)
    if t > cues[5]:
        sparkles(f, t, cx, base - 200, 330, 12, "#FFE066", 20, seed=6)
    bunny(f, 1020, 700, 0.95, t, hop=abs(math.sin(t * 4)) * 22 if t > cues[5] else 0, wave=1 if t > cues[5] else 0, mouth=mouth(t, cues))

def v3_outro(f, t, dur, cues):
    c = f.c
    meadow(f, t); sun(c, 150, 110, 46, t); clouds(f, t, 2, 100)
    text(c, "Aferin!", 640, 150, 110 * popk(t, 0.3), "#FF6B8B", "#FFFFFF", 10)
    for i, (kd, cl) in enumerate((("daire", "#FF6B8B"), ("kare", "#3B82F6"), ("üçgen", "#FFD93B"), ("yıldız", "#A855F7"))):
        x = 220 + i * 280; y = 420 - abs(math.sin(t * 2.6 + i)) * 60
        shape_path(c, kd, x, y, 56, cl, math.sin(t * 2 + i) * 0.2)
    sparkles(f, t, 640, 330, 460, 12, "#FFE066", 18, seed=8)
    bunny(f, 640, 705, 1.25, t, hop=abs(math.sin(t * 3.4)) * 20, wave=1, mouth=mouth(t, cues))

V3 = [
    Scene(["Merhaba çocuklar! Ben Tavşan Pamuk.", "Bugün birlikte şekilleri öğreneceğiz.", "Haydi başlayalım!"], v3_intro, [0.3, 0.3, 0.2], name="intro"),
    shape_scene("daire", "Daire", "#FF6B8B", None, ["Bu bir daire!", "Daire yuvarlaktır, hiç köşesi yoktur.", "Güneş de bir daire gibi yuvarlak!"], [1.8, 0.3, 0.2]),
    shape_scene("kare", "Kare", "#3B82F6", obj_gift, ["Bu bir kare!", "Karenin dört tane eşit kenarı vardır.", "Hediye kutusu da bir kare gibi!"], [1.8, 0.3, 0.2]),
    shape_scene("üçgen", "Üçgen", "#E0A800", obj_tent, ["Bu bir üçgen!", "Üçgenin üç tane köşesi vardır.", "Çadır da bir üçgen gibi!"], [1.8, 0.3, 0.2]),
    shape_scene("yıldız", "Yıldız", "#A855F7", obj_night, ["Bu bir yıldız!", "Yıldızın beş tane ucu vardır.", "Geceleri gökyüzünde parlar!"], [1.8, 0.3, 0.2]),
    Scene(["Şimdi şekillerle bir ev yapalım!", "Önce bir kare. Duvar olsun!", "Sonra bir üçgen. Çatı olsun!", "Kapı ve pencereler de karelerden!", "Gökyüzüne de bir daire koyalım. Güneş olsun!", "İşte evimiz hazır!"],
          v3_house, [0.3, 0.9, 0.9, 0.9, 0.9, 0.2], sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "ding")], name="house"),
    Scene(["Aferin size! Daire, kare, üçgen ve yıldız.", "Şekilleri çok güzel öğrendiniz!", "Hoşça kalın, yine görüşürüz!"], v3_outro, [0.3, 0.3, 0.2], name="outro"),
]
