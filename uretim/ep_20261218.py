import sys; sys.path.insert(0, '/home/claude/scripts')
from kit import *
from ep_long import popk, RAINBOW, ocean, FCOL, face
from ep_short import vmeadow

# ======================= ortak yardımcılar =======================
def fit(c, s, size, maxw):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]
    return size if w <= maxw else size * maxw / w

def ftext(c, s, x, y, size, color, outline=None, ow=0, maxw=1100, k=1.0):
    text(c, s, x, y, fit(c, s, size, maxw - 2 * ow) * k, color, outline, ow)

def frainbow(c, s, x, y, size, colors, outline="#FFFFFF", ow=8, maxw=1100, k=1.0):
    rainbow_text(c, s, x, y, fit(c, s, size, maxw - 2 * ow) * k, colors, outline, ow)

def acc(f, x, y, s, hop, fn, k=1.0):
    """bunny koordinatlarında aksesuar çiz (şapka, atkı...)"""
    if k < 0.02:
        return
    c = f.c; c.save(); c.translate(x, y - hop); c.scale(s, s)
    c.translate(0, -200); c.scale(k, k); c.translate(0, 200)
    fn(c); c.restore()

def sunhat(c):
    ell(c, 0, -216, 94, 17, "#F6C64F", 1, "#B88A1C", 3)
    ell(c, 0, -232, 46, 28, "#F6C64F", 1, "#B88A1C", 3)
    rrect(c, -45, -240, 90, 12, 5, "#E8283C")

def beanie(c):
    ell(c, 0, -234, 58, 38, "#3B82F6", 1, "#2A5FB5", 3)
    rrect(c, -60, -222, 120, 24, 11, "#FFFFFF", 1, "#C9D6E8", 3)
    ell(c, 0, -276, 14, 14, "#FFFFFF", 1, "#C9D6E8", 3)

def scarf(c):
    rrect(c, -54, -126, 108, 22, 11, "#E8283C"); rrect(c, 22, -118, 24, 58, 9, "#E8283C")

def arrow(c, x, y, s, color, up=True):
    d = -1 if up else 1
    poly(c, [(x, y + d * 60 * s), (x + 46 * s, y), (x + 18 * s, y), (x + 18 * s, y - d * 60 * s),
             (x - 18 * s, y - d * 60 * s), (x - 18 * s, y), (x - 46 * s, y)], color, 1, "#FFFFFF", 5)

def fir(c, x, y, s):
    rrect(c, x - 14 * s, y - 36 * s, 28 * s, 46 * s, 4, "#8D5A32")
    for hw, a_dy, b_dy in ((100, -150, -30), (78, -212, -92), (54, -264, -152)):
        poly(c, [(x, y + a_dy * s), (x + hw * s, y + b_dy * s), (x - hw * s, y + b_dy * s)], "#2F8A64", 1, "#1F6A4B", 3)
        m = a_dy + 0.42 * (b_dy - a_dy)
        poly(c, [(x, y + a_dy * s), (x + hw * 0.42 * s, y + m * s), (x - hw * 0.42 * s, y + m * s)], "#FFFFFF")

# ======================= UZUN 1: HAVA DURUMU (Pamuk, pencere + 4 hava + kartlar) =======================
def room(f, t):
    c = f.c
    vgrad(f, [(0, "#FFE7D1"), (1, "#FFD2B8")])
    for i in range(16):
        r = 20 + (i % 3) * 6
        ell(c, (i * 97 + 40) % f.W, 60 + (i * 151) % 560, r, r, "#FFFFFF", 0.28)
    rrect(c, -20, 640, f.W + 40, 120, 0, "#C98F5B")
    col(c, "#B87A47"); c.set_line_width(3)
    for i in range(0, f.W + 160, 160):
        c.move_to(i, 640); c.line_to(i - 40, 720)
    c.stroke()

def v1_intro(f, t, dur, cues):
    c = f.c; room(f, t)
    frainbow(c, "Tavşan Pamuk ile", 640, 80, 58, ["#FF6B8B", "#FF8A1F", "#3B82F6", "#3FB950"], "#FFFFFF", 7, 900, popk(t, 0.1))
    frainbow(c, "Hava Durumu", 640, 178, 100, RAINBOW, "#FFFFFF", 9, 1000, popk(t, 0.4))
    wx, wy, ww, wh = 440, 215, 480, 350
    rrect(c, wx - 18, wy - 18, ww + 36, wh + 36, 18, "#FFFFFF", 1, "#E5C9B0", 4)
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip()
    vgrad(f, [(0, "#5BB8FF"), (1, "#CDEEFF")], wy, wy + wh)
    sun(c, wx + 360, wy + 90, 46, t)
    for i in range(2):
        cloud(c, wx + ((i * 300 + t * 24) % (ww + 260)) - 130, wy + 130 + i * 80, 0.9)
    hill(f, wy + wh - 60, 8, 0.02, 1.0, "#7AD56B")
    c.restore()
    col(c, "#FFFFFF"); c.set_line_width(10)
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh); c.move_to(wx, wy + wh / 2); c.line_to(wx + ww, wy + wh / 2); c.stroke()
    rrect(c, wx - 30, wy + wh + 16, ww + 60, 22, 8, "#FFFFFF", 1, "#E5C9B0", 3)
    rrect(c, wx - 78, wy - 30, 84, wh + 90, 22, "#FF8FB1", 1, "#E26F95", 3)
    rrect(c, wx + ww - 6, wy - 30, 84, wh + 90, 22, "#FF8FB1", 1, "#E26F95", 3)
    # saksı
    rrect(c, 1070, 570, 110, 72, 12, "#E8553D", 1, "#B83A25", 3)
    for dx, dy, r in ((-30, -20, 40), (10, -50, 44), (40, -12, 36)):
        ell(c, 1125 + dx + math.sin(t * 1.5 + dx) * 3, 560 + dy, r * 0.7, r, "#3FAE57", 1, "#2E8A43", 3)
    bunny(f, 215, 705, 1.2, t, hop=abs(math.sin(t * 3.2)) * 10, wave=1, mouth=mouth(t, cues))

def w_label(c, t, cues, word, color):
    ftext(c, word, 470, 150, 130, color, "#FFFFFF", 10, 800, popk(t, cues[0] + 0.1, 0.5))

def v1_sun(f, t, dur, cues):
    c = f.c
    meadow(f, t, sky=("#3FAEFF", "#BFEBFF"))
    sun(c, 1080, 200, 96 + math.sin(t * 2) * 3, t)
    w_label(c, t, cues, "Güneşli", "#FF9A00")
    on = t >= cues[2]
    hop = abs(math.sin(t * 3)) * 10 if on else 0
    bunny(f, 330, 705, 1.2, t, hop=hop, wave=1, mouth=mouth(t, cues))
    if on:
        acc(f, 330, 705, 1.2, hop, sunhat, popk(t, cues[2] + 0.2, 0.5))

def v1_cloud(f, t, dur, cues):
    c = f.c
    meadow(f, t, sky=("#8FA9C2", "#D3E0EC"), g1="#6DB66B", g2="#58A25A")
    sun(c, 900, 215, 90, t)
    cx = lerp(1700, 900, ease_io(seg(t, cues[3] - 0.1, cues[3] + 1.7)))
    cloud_c(c, cx, 240, 3.3, "#EDF2F7", 0.98)
    for i in range(3):
        cloud_c(c, (i * 480 + t * (14 + 6 * i) + 60) % (f.W + 400) - 200, 110 + i * 90 + (i % 2) * 40, 1.4 + 0.2 * i, "#E3EAF1", 0.95)
    w_label(c, t, cues, "Bulutlu", "#5B7FA6")
    bunny(f, 330, 705, 1.2, t, mouth=mouth(t, cues), look=8)

def v1_rain(f, t, dur, cues):
    c = f.c
    meadow(f, t, sky=("#5F7288", "#A5B5C6"), g1="#4F9A5B", g2="#3F8A4C", flowers=False)
    for i in range(5):
        cloud_c(c, (i * 330 + t * 10) % (f.W + 400) - 200, 60 + (i % 2) * 40, 1.9, "#7B8CA1", 0.97)
    for px, py, pr in ((560, 655, 90), (900, 690, 110), (1130, 645, 70)):
        ell(c, px, py, pr, pr * 0.22, "#8CC3F0", 0.75)
        ph = (t * 0.8 + px * 0.01) % 1.0
        rr = pr * 0.3 + pr * 0.6 * ph
        ell(c, px, py, rr, rr * 0.22, "#00000000", 0, "#FFFFFF", 3)
    col(c, "#CBE8FF", 0.85); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(70):
        x = (i * 83 + 40) % (f.W + 80) - 20; sp = 520 + (i * 37) % 260
        y = (t * sp + i * 131) % (f.H + 120) - 60
        c.move_to(x, y); c.line_to(x - 10, y + 34)
    c.stroke()
    w_label(c, t, cues, "Yağmurlu", "#3F6FB5")
    umb = popk(t, cues[2], 0.5) if t >= cues[2] else 0
    hold = (lambda cc: umbrella(cc, 66, -300, 0.85 * umb, "#FFD93B", 0, 215, t)) if umb > 0.02 else None
    bunny(f, 330, 705, 1.2, t, mouth=mouth(t, cues), hold=hold)

def v1_snow(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#7F9BBB"), (1, "#D6E3F0")], 0, f.H * 0.7)
    hill(f, f.H * 0.66, 16, 0.006, 1.0, "#F4F8FD"); hill(f, f.H * 0.8, 12, 0.009, 3.0, "#E3ECF7")
    fir(c, 90, 560, 1.0); fir(c, 1190, 560, 1.25); fir(c, 1030, 585, 0.8)
    for i in range(46):
        x = (i * 89 + math.sin(t * 1.2 + i) * 28) % (f.W + 60) - 30
        y = (t * (70 + (i * 17) % 60) + i * 57) % (f.H + 80) - 40
        snowflake(c, x, y, 9 + (i * 7) % 12, t * 0.6 + i, "#FFFFFF")
    w_label(c, t, cues, "Karlı", "#3F6FB5")
    if t >= cues[3]:
        k = popk(t, cues[3] + 0.3, 0.6)
        if k > 0.02:
            snowman(c, 960, 700, 1.25 * k, t)
    hp = abs(math.sin(t * 3)) * 8 if t >= cues[3] else 0
    bunny(f, 330, 705, 1.2, t, mouth=mouth(t, cues), hop=hp)
    acc(f, 330, 705, 1.2, hp, lambda cc: (beanie(cc), scarf(cc)), popk(t, cues[2] + 0.2, 0.5) if t >= cues[2] else 0)

def icon_sun(c, cx, cy, t): sun(c, cx, cy, 46, t)
def icon_cloud(c, cx, cy, t): cloud_c(c, cx - 6, cy, 1.2, "#C9D6E4", 1.0)
def icon_rain(c, cx, cy, t):
    cloud_c(c, cx - 6, cy - 20, 1.2, "#8EA2B8", 1.0)
    for i in range(3):
        d = (t * 70 + i * 28) % 70
        raindrop(c, cx - 40 + i * 40, cy + 30 + d, 0.9, "#4DA3FF", max(0.1, 1 - d / 80))
def icon_snow(c, cx, cy, t):
    cloud_c(c, cx - 6, cy - 20, 1.2, "#B7C7D9", 1.0)
    for i in range(3):
        d = (t * 40 + i * 28) % 80
        snowflake(c, cx - 40 + i * 40, cy + 36 + d, 14, t + i, "#6BA7E8", 3)

CARDS = [("Güneşli", "#FF9A00", icon_sun, "#FFF4C2"), ("Bulutlu", "#5B7FA6", icon_cloud, "#E6EEF7"),
         ("Yağmurlu", "#3F6FB5", icon_rain, "#DCEBFF"), ("Karlı", "#4A7FC0", icon_snow, "#EAF4FF")]

def v1_quiz(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFF1C9"), (1, "#FFD9E8")]); hill(f, f.H * 0.86, 12, 0.008, 1.0, "#7AD56B")
    if t < cues[1] - 0.1:
        ftext(c, "Hava nasıl?", 640, 250, 130, "#FF8A1F", "#FFFFFF", 10, 1000, popk(t, 0.2, 0.5))
    for i, (word, wc, icon, bg) in enumerate(CARDS):
        cx = 205 + i * 290
        if t < cues[i + 1] - 0.1:
            continue
        k = popk(t, cues[i + 1] - 0.1, 0.5)
        if k < 0.02:
            continue
        c.save(); c.translate(cx, 235); c.scale(k, k); c.translate(-cx, -235)
        rrect(c, cx - 125, 70, 250, 330, 28, "#FFFFFF", 1, wc, 6)
        rrect(c, cx - 112, 83, 224, 224, 22, bg)
        icon(c, cx, 195, t)
        ftext(c, word, cx, 365, 46, wc, None, 0, 220)
        c.restore()
    bunny(f, 640, 712, 0.85, t, hop=abs(math.sin(t * 3.4)) * 10 if t > cues[4] else 0, wave=1 if t > cues[4] else 0, mouth=mouth(t, cues))

def v1_outro(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFB38A"), (0.5, "#FFD7A8"), (1, "#FFF1D0")], 0, f.H * 0.9)
    sun(c, 640, 430, 130, t, "#FFE27A", "#FFF0A8")
    hill(f, f.H * 0.72, 14, 0.007, 1.5, "#8FD36B"); hill(f, f.H * 0.84, 10, 0.01, 3.0, "#6FBF5A")
    for i, bc in enumerate(("#FF6B6B", "#3B82F6", "#A855F7")):
        bird(f, (t * 90 + i * 300) % (f.W + 300) - 150, 190 + i * 70 + math.sin(t * 2 + i) * 14, 1.2, bc, t + i, flap=True)
    ftext(c, "Aferin!", 640, 135, 120, "#FF6B8B", "#FFFFFF", 10, 900, popk(t, 0.3))
    sparkles(f, t, 640, 330, 420, 12, "#FFE066", 18, seed=12)
    bunny(f, 640, 705, 1.25, t, hop=abs(math.sin(t * 3.4)) * 20, wave=1, mouth=mouth(t, cues))

U1 = [
    Scene(["Merhaba çocuklar! Ben Tavşan Pamuk.", "Bugün hava nasıl?", "Haydi, pencereden bakalım!"], v1_intro, [0.3, 0.3, 0.2], name="intro"),
    Scene(["Bak, hava güneşli!", "Güneş parlıyor, hava sıcak.", "Güneşli havada şapka takarız!", "Pamuk şapkasını taktı. Ne güzel!"], v1_sun, [0.3, 0.3, 0.4, 0.2], sfx=[(0, "pop"), (2, "ding")], name="gunesli"),
    Scene(["Gökyüzünde bulutlar var.", "Hava bulutlu.", "Bulutlar gökyüzünde yüzüyor.", "Güneş bulutların arkasına saklandı!"], v1_cloud, [0.3, 0.3, 0.4, 0.2], sfx=[(0, "pop"), (3, "boing")], name="bulutlu"),
    Scene(["Şimdi yağmur yağıyor!", "Damla damla, şıp şıp şıp!", "Yağmurlu havada şemsiye açarız!", "Şemsiyemiz bizi ıslanmaktan korur."], v1_rain, [0.3, 0.3, 0.4, 0.2], sfx=[(0, "pop"), (2, "ding")], name="yagmurlu"),
    Scene(["Bak, kar yağıyor!", "Beyaz beyaz kar taneleri!", "Karlı havada kalın giyiniriz.", "Haydi, kardan adam yapalım!"], v1_snow, [0.3, 0.3, 0.4, 0.2], sfx=[(0, "pop"), (2, "ding"), (3, "boing")], name="karli"),
    Scene(["Şimdi birlikte söyleyelim!", "Güneşli!", "Bulutlu!", "Yağmurlu!", "Karlı!"], v1_quiz, [0.3, 0.45, 0.45, 0.45, 0.2],
          sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "ding")], name="tekrar"),
    Scene(["Aferin size! Hava nasıl olursa olsun eğlenebiliriz.", "Hoşça kalın, yine görüşürüz!"], v1_outro, [0.3, 0.2], name="outro"),
]


# ======================= UZUN 2: ZIT ANLAMLAR (Balık Maviş, bölünmüş paneller) =======================
def sea(f, t, pal=("#5BCBFF", "#1E88E5", "#0B3F8F"), sand="#F2D49B"):
    c = f.c
    vgrad(f, [(0, pal[0]), (0.55, pal[1]), (1, pal[2])])
    for i in range(5):
        x0 = 150 + i * 260 + math.sin(t * 0.4 + i) * 40
        poly(c, [(x0, 0), (x0 + 70, 0), (x0 + 240 + math.sin(t * 0.5 + i) * 30, f.H), (x0 + 60, f.H)], "#FFFFFF", 0.06)
    hill(f, f.H * 0.9, 12, 0.007, 2.0, sand)
    bubbles(f, t)

def panel(c, x, y, w, h, a=0.16):
    rrect(c, x, y, w, h, 30, "#FFFFFF", a, "#FFFFFF66", 3)

def weed(c, x, base, h, t, color="#2FAE62", wid=16, k=1.0):
    h = h * k
    if h < 6:
        return
    col(c, color); c.set_line_width(wid); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    n = 14; amp = 14 * (h / 300 + 0.4)
    c.new_path(); c.move_to(x, base)
    for i in range(1, n + 1):
        c.line_to(x + math.sin(t * 1.6 + i * 0.5) * amp * i / n, base - h * i / n)
    c.stroke()
    for i in range(2, n, 2):
        yy = base - h * i / n; xx = x + math.sin(t * 1.6 + i * 0.5) * amp * i / n
        sd = 1 if (i // 2) % 2 else -1
        ell(c, xx + sd * 24, yy - 6, 24, 10, color)

def u2_intro(f, t, dur, cues):
    c = f.c; sea(f, t)
    frainbow(c, "Balık Maviş ile", 640, 130, 78, ["#FFFFFF", "#FFE066"], "#0B3F8F", 8, 1000, popk(t, 0.1))
    frainbow(c, "Zıt Anlamlar", 640, 245, 110, ["#FF6B6B", "#FFD93B", "#4CD964", "#FF9F43"], "#FFFFFF", 9, 1000, popk(t, 0.4))
    fish(f, 230 - math.sin(t * 1.3) * 20, 470 + math.sin(t * 2) * 10, 1.0, "#FF9F43", t, flip=True)
    fish(f, 1050 + math.sin(t * 1.3) * 20, 470 + math.sin(t * 2.2) * 10, 1.0, "#A855F7", t)
    fish(f, 640, 520 + math.sin(t * 2) * 10, 1.7, "#2F8CFF", t, mouth=mouth(t, cues))

def u2_bigsmall(f, t, dur, cues):
    c = f.c; sea(f, t, ("#7FE3E0", "#2BB3C0", "#0E6F8F"), "#F6DDA8")
    panel(c, 40, 190, 570, 460); panel(c, 670, 190, 570, 460)
    k1 = popk(t, cues[0] - 0.1, 0.6); k2 = popk(t, cues[1] - 0.1, 0.6)
    if t > cues[2]:
        sparkles(f, t, 640, 330, 520, 10, "#FFFFFF", 14, seed=21)
    if k1 > 0.02:
        fish(f, 335 + math.sin(t * 1.5) * 10, 400 + math.sin(t * 2) * 8, 2.2 * k1, "#2F8CFF", t, mouth=mouth(t, cues))
    if k2 > 0.02:
        fish(f, 960 + math.sin(t * 1.5) * 10, 420 + math.sin(t * 2.6) * 8, 0.7 * k2, "#FF9F43", t)
    if t > cues[0]:
        ftext(c, "Büyük", 325, 620, 84, "#FFFFFF", "#0B3F8F", 8, 520, popk(t, cues[0] + 0.3, 0.4))
    if t > cues[1]:
        ftext(c, "Küçük", 955, 620, 84, "#FFFFFF", "#0B3F8F", 8, 520, popk(t, cues[1] + 0.3, 0.4))
    if t > cues[2]:
        ftext(c, "Büyük ↔ Küçük", 640, 125, 82, "#FFE066", "#0B3F8F", 8, 1100, popk(t, cues[2], 0.4))

def u2_longshort(f, t, dur, cues):
    c = f.c; sea(f, t, ("#8EE6C2", "#2AA37D", "#0B5A52"), "#EBD49E")
    kl = popk(t, cues[0] - 0.3, 0.9); ks = popk(t, cues[1] - 0.3, 0.9)
    weed(c, 300, 640, 450, t, "#1E9E6E", 22, kl)
    weed(c, 940, 640, 140, t, "#3FBF6A", 22, ks)
    fish(f, 620 + math.sin(t) * 40, 330 + math.sin(t * 1.7) * 30, 1.1, "#2F8CFF", t, mouth=mouth(t, cues))
    if t > cues[0]:
        ftext(c, "Uzun", 300, 678, 64, "#FFE066", "#0B3F8F", 8, 400, popk(t, cues[0] + 0.3, 0.4))
    if t > cues[1]:
        ftext(c, "Kısa", 940, 678, 64, "#FFE066", "#0B3F8F", 8, 400, popk(t, cues[1] + 0.3, 0.4))
    if t > cues[2]:
        ftext(c, "Uzun ↔ Kısa", 640, 110, 82, "#FFFFFF", "#0B5A52", 8, 1100, popk(t, cues[2], 0.4))

def u2_updown(f, t, dur, cues):
    c = f.c; sea(f, t, ("#7AC7FF", "#3C6FE0", "#1A2F8F"), "#E6C98E")
    up = ease_io(seg(t, cues[0] + 0.15, cues[0] + cues.lens[0])); dn = ease_io(seg(t, cues[1] + 0.15, cues[1] + cues.lens[1]))
    y = 560 - 380 * up + 380 * dn
    fish(f, 520, y + math.sin(t * 3) * 6, 1.3, "#2F8CFF", t, mouth=mouth(t, cues))
    if t > cues[0]:
        k = popk(t, cues[0], 0.4)
        ftext(c, "Yukarı", 1020, 150, 82, "#FFE066", "#0B3F8F", 8, 400, k)
        arrow(c, 1020, 270, 1.2 * k, "#FF6B6B", True)
    if t > cues[1]:
        k = popk(t, cues[1], 0.4)
        ftext(c, "Aşağı", 1020, 450, 82, "#FFE066", "#0B3F8F", 8, 400, k)
        arrow(c, 1020, 560, 1.2 * k, "#4CD964", False)

def u2_fastslow(f, t, dur, cues):
    c = f.c; sea(f, t, ("#FFC48A", "#E0709A", "#5B3A94"), "#D9A27B")
    panel(c, 40, 120, 1200, 250); panel(c, 40, 400, 1200, 250)
    if t > cues[0]:
        ftext(c, "Hızlı", 220, 195, 66, "#FFFFFF", "#7A2A6A", 7, 360, popk(t, cues[0] + 0.1, 0.4))
        x = ((t - cues[0]) * 1000) % 1700 - 250
        for j in range(3):
            col(c, "#FFFFFF", 0.6); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x - 150 - j * 28, 270 + j * 22); c.line_to(x - 80 - j * 28, 270 + j * 22); c.stroke()
        fish(f, x, 290, 1.1, "#2F8CFF", t * 3)
    if t > cues[1]:
        ftext(c, "Yavaş", 220, 475, 66, "#FFFFFF", "#7A2A6A", 7, 360, popk(t, cues[1] + 0.1, 0.4))
        x = 120 + ((t - cues[1]) * 55) % 1200
        fish(f, x, 560, 1.1, "#4CD964", t * 0.5)

def u2_quiz(f, t, dur, cues):
    c = f.c; sea(f, t, ("#FFE8A0", "#FFB347", "#C25A2C"), "#E8C48E")
    ftext(c, "Şimdi sıra sizde!", 640, 120, 84, "#FFFFFF", "#8A3A12", 8, 1000, popk(t, 0.2, 0.5))
    ans1 = cues[2]; ans2 = cues[4]
    hs = (math.sin((t - ans1) * 9) * 20 if ans1 < t < ans1 + 1.2 else 0)
    hb = (math.sin((t - ans2) * 9) * 20 if ans2 < t < ans2 + 1.2 else 0)
    ks = popk(t, 0.4, 0.6); kb = popk(t, 0.6, 0.6)
    if t >= ans1:
        sparkles(f, t, 360, 470, 200, 8, "#FFFFFF", 14, seed=71)
    if t >= ans2:
        sparkles(f, t, 910, 440, 300, 10, "#FFFFFF", 14, seed=72)
    if ks > 0.02:
        fish(f, 350 + math.sin(t * 1.5) * 10, 470 - abs(hs) + math.sin(t * 2) * 8, 0.8 * ks, "#4CD964", t)
    if kb > 0.02:
        fish(f, 920 + math.sin(t * 1.5) * 10, 430 - abs(hb) + math.sin(t * 2.2) * 8, 1.9 * kb, "#FF6BB5", t, mouth=0)
    if cues[1] <= t < ans1:
        ftext(c, "?", 640, 560, 190 * popk(t, cues[1], 0.3), "#FFFFFF", "#8A3A12", 10, 200)
    if cues[3] <= t < ans2:
        ftext(c, "?", 640, 560, 190 * popk(t, cues[3], 0.3), "#FFFFFF", "#8A3A12", 10, 200)
    if t >= ans1:
        ftext(c, "Küçük", 350, 620, 70, "#4CD964", "#FFFFFF", 8, 360, popk(t, ans1, 0.4))
    if t >= ans2:
        ftext(c, "Büyük", 920, 630, 70, "#FF6BB5", "#FFFFFF", 8, 360, popk(t, ans2, 0.4))
    fish(f, 640, 285 + math.sin(t * 2) * 6, 0.85, "#2F8CFF", t, mouth=mouth(t, cues))

def pair_icon_big(c, f, cx, t):
    ell(c, cx - 56, 320, 52, 52, "#FF9F43", 1, "#00000022", 3); ell(c, cx + 62, 346, 24, 24, "#FF9F43", 1, "#00000022", 3)
def pair_icon_long(c, f, cx, t):
    rrect(c, cx - 70, 215, 38, 166, 12, "#3FBF6A", 1, "#00000022", 3); rrect(c, cx + 32, 311, 38, 70, 12, "#3FBF6A", 1, "#00000022", 3)
def pair_icon_ud(c, f, cx, t):
    arrow(c, cx - 56, 300, 0.95, "#FF6B6B", True); arrow(c, cx + 56, 300, 0.95, "#4CD964", False)
def pair_icon_speed(c, f, cx, t):
    for j in range(3):
        col(c, "#9CC8F0"); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx - 112 - j * 6, 238 + j * 14); c.line_to(cx - 70 - j * 6, 238 + j * 14); c.stroke()
    fish(f, cx, 262, 0.5, "#2F8CFF", t * 3); fish(f, cx, 350, 0.5, "#4CD964", t * 0.5)

PAIRS = [("Büyük", "Küçük", pair_icon_big), ("Uzun", "Kısa", pair_icon_long), ("Yukarı", "Aşağı", pair_icon_ud), ("Hızlı", "Yavaş", pair_icon_speed)]

def u2_outro(f, t, dur, cues):
    c = f.c; sea(f, t, ("#BDF0FF", "#6CC8FF", "#2F8CFF"), "#F2D49B")
    ftext(c, "Aferin!", 640, 115, 100, "#FFE066", "#0B3F8F", 10, 900, popk(t, 0.3))
    for i, (w1, w2, icon) in enumerate(PAIRS):
        cx = 190 + i * 300
        if t < cues[i + 1] - 0.1:
            continue
        k = popk(t, cues[i + 1] - 0.1, 0.5)
        if k < 0.02:
            continue
        c.save(); c.translate(cx, 330); c.scale(k, k); c.translate(-cx, -330)
        rrect(c, cx - 135, 165, 270, 345, 26, "#FFFFFF", 0.93, "#FFFFFF", 3)
        icon(c, f, cx, t)
        ftext(c, w1, cx, 440, 44, "#2F6FD0", None, 0, 240)
        ftext(c, w2, cx, 487, 44, "#E8663D", None, 0, 240)
        c.restore()
    fish(f, 640, 640 + math.sin(t * 2) * 8, 1.0, "#2F8CFF", t, mouth=mouth(t, cues))

U2 = [
    Scene(["Merhaba! Ben Balık Maviş.", "Bugün zıt anlamları öğreneceğiz.", "Zıt anlam, tam tersi demektir!", "Haydi, birlikte bakalım!"], u2_intro, [0.3, 0.3, 0.4, 0.2], name="intro"),
    Scene(["Bak, büyük bir balık!", "Bu da küçük bir balık.", "Büyük, küçük. Zıt anlamlı!"], u2_bigsmall, [0.3, 0.3, 0.2], tail=1.4, sfx=[(0, "pop"), (1, "pop"), (2, "ding")], name="buyuk"),
    Scene(["Bu yosun çok uzun!", "Bu yosun ise kısa.", "Uzun, kısa. Zıt anlamlı!"], u2_longshort, [0.3, 0.3, 0.2], tail=1.4, sfx=[(0, "pop"), (1, "pop"), (2, "ding")], name="uzun"),
    Scene(["Maviş yukarı çıkıyor!", "Şimdi de aşağı iniyor!", "Yukarı, aşağı. Zıt anlamlı!"], u2_updown, [0.5, 0.5, 0.2], tail=1.0, sfx=[(0, "boing"), (1, "boing"), (2, "ding")], name="yukari"),
    Scene(["Bu balık çok hızlı! Vızzz!", "Bu balık yavaş yavaş yüzüyor.", "Hızlı, yavaş. Zıt anlamlı!"], u2_fastslow, [0.3, 0.3, 0.2], tail=1.4, sfx=[(0, "boing"), (2, "ding")], name="hizli"),
    Scene(["Şimdi sıra sizde!", "Hangi balık küçük?", "Evet! Bu balık küçük!", "Peki hangi balık büyük?", "Evet! Bu balık büyük!"], u2_quiz, [0.3, 0.3, 0.5, 0.3, 0.2],
          sfx=[(2, "ding"), (4, "ding")], name="soru"),
    Scene(["Aferin size!", "Büyük, küçük!", "Uzun, kısa!", "Yukarı, aşağı!", "Hızlı, yavaş!", "Hoşça kalın, yine görüşürüz!"], u2_outro, [0.3, 0.3, 0.3, 0.3, 0.4, 0.2],
          sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "ding")], name="outro"),
]

# ======================= UZUN 3: PAMUK BOYUYOR (stüdyo, tuval, mor-pembe-kahverengi) =======================
CX0, CY0, CW, CH = 430, 160, 760, 440

def studio(f, t):
    c = f.c
    vgrad(f, [(0, "#FFF8EA"), (1, "#FFE8CC")])
    for i in range(18):
        r = 14 + (i % 3) * 5
        ell(c, (i * 113 + 50) % f.W, 40 + (i * 167) % 600, r, r, "#FFFFFF", 0.5)
    rrect(c, -20, 665, f.W + 40, 100, 0, "#E2B98A")

def easel(c):
    col(c, "#B07A45"); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(CX0 + 120, CY0 + CH); c.line_to(CX0 + 50, 690); c.move_to(CX0 + CW - 120, CY0 + CH); c.line_to(CX0 + CW - 50, 690)
    c.move_to(CX0 + CW / 2, CY0 + CH); c.line_to(CX0 + CW / 2, 640); c.stroke()
    rrect(c, CX0 - 16, CY0 - 16, CW + 32, CH + 32, 18, "#C58F55", 1, "#7A4E24", 4)
    rrect(c, CX0, CY0, CW, CH, 8, "#FFFFFF")

def wipe(c, p, color):
    c.save(); c.rectangle(CX0, CY0, CW, CH); c.clip()
    edge = CX0 + p * (CW + 60) - 30
    c.new_path(); c.move_to(CX0 - 5, CY0 - 5); c.line_to(edge, CY0 - 5)
    for k in range(0, 21):
        c.line_to(edge + 16 * math.sin(k * 0.9 + p * 6), CY0 + CH * k / 20)
    c.line_to(edge, CY0 + CH + 5); c.line_to(CX0 - 5, CY0 + CH + 5); c.close_path()
    col(c, color); c.fill(); c.restore()

def brush_h(color):
    def h(c):
        c.save(); c.translate(64, -112); c.rotate(0.35)
        rrect(c, -5, -120, 10, 140, 4, "#C58F55", 1, "#7A4E24", 2)
        rrect(c, -7, -142, 14, 24, 3, "#C9CED6", 1, "#8A909C", 2)
        ell(c, 0, -162, 11, 22, color, 1, "#00000030", 2)
        c.restore()
    return h

def paintpot(c, x, y, s, color):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -46, -62, 92, 62, 10, "#C9CED6", 1, "#8A909C", 3)
    rrect(c, -52, -72, 104, 16, 7, "#E4E8EE", 1, "#8A909C", 3)
    ell(c, 0, -66, 42, 8, color); ell(c, 14, -30, 8, 22, color)
    c.restore()

def u3_intro(f, t, dur, cues):
    c = f.c; studio(f, t)
    frainbow(c, "Tavşan Pamuk ile", 760, 90, 58, ["#FF6B8B", "#FF8A1F", "#3B82F6", "#3FB950"], "#FFFFFF", 7, 800, popk(t, 0.1))
    frainbow(c, "Yeni Renkler", 760, 200, 104, ["#8B3FD9", "#FF4F9A", "#8B5A2B", "#FF8A1F"], "#FFFFFF", 9, 800, popk(t, 0.4))
    # tuval üstünde boya lekeleri
    rrect(c, 520, 250, 480, 340, 14, "#C58F55", 1, "#7A4E24", 4); rrect(c, 534, 264, 452, 312, 8, "#FFFFFF")
    for i, (bx, by, bc) in enumerate(((650, 380, "#8B3FD9"), (780, 450, "#FF4F9A"), (890, 360, "#8B5A2B"))):
        k = popk(t, 1.2 + i * 0.5, 0.5)
        if k > 0.02:
            ell(c, bx, by, 62 * k, 52 * k, bc, 1, "#00000022", 3); ell(c, bx - 18, by - 18, 14 * k, 9 * k, "#FFFFFF", 0.5)
    paintpot(c, 400, 690, 1.0, "#8B3FD9")
    bunny(f, 210, 705, 1.25, t, hop=abs(math.sin(t * 3.2)) * 12, wave=0, mouth=mouth(t, cues), hold=brush_h("#FF4F9A"))

def u3_color(word, hexc, tint, o1, o2, lines, gaps, name):
    def draw(f, t, dur, cues):
        c = f.c; studio(f, t); easel(c)
        p = ease_io(seg(t, cues[0] + 0.5, cues[1] + 0.1))
        if p > 0.01:
            wipe(c, p, tint)
        if t >= cues[3]:
            sparkles(f, t, CX0 + CW / 2, CY0 + CH / 2, 420, 10, "#FFFFFF", 18, seed=33)
        k1 = popk(t, cues[1], 0.6) if t >= cues[1] else 0
        k2 = popk(t, cues[2], 0.6) if t >= cues[2] else 0
        if k1 > 0.02:
            o1(c, CX0 + 230, CY0 + 230 + math.sin(t * 2) * 6, k1, t)
        if k2 > 0.02:
            o2(c, CX0 + 540, CY0 + 230 + math.sin(t * 2 + 1) * 6, k2, t)
        if t >= cues[1]:
            ftext(c, word, CX0 + CW / 2, 120, 104, hexc, "#FFFFFF", 10, 740, popk(t, cues[1], 0.5))
        paintpot(c, 360, 690, 1.0, hexc)
        bunny(f, 190, 705, 1.2, t, wave=0, mouth=mouth(t, cues), hold=brush_h(hexc),
              hop=abs(math.sin((t - cues[2]) * 6)) * 14 if cues[2] < t < cues[2] + 2.0 else 0)
    return Scene(lines, draw, gaps, sfx=[(1, "pop"), (2, "pop")], name=name)

def o_grapes(c, x, y, k, t): grapes(c, x, y + 10, 1.9 * k, "#8B3FD9", t)
def o_pballoon(c, x, y, k, t): balloon(c, x, y - 40, 1.75 * k, "#8B3FD9", t, True, 0.4)
def o_pflower(c, x, y, k, t): flower(c, x, y + 160, 5.2 * k, "#FF6FAE", t)
def o_heart(c, x, y, k, t): heart(c, x, y, 2.3 * k * (1 + 0.04 * math.sin(t * 5)), "#FF6FAE", t)
def o_cookie(c, x, y, k, t): cookie(c, x, y, 1.9 * k, t)
def o_log(c, x, y, k, t): logw(c, x, y - 10, 2.0 * k, t)

def u3_quiz(f, t, dur, cues):
    c = f.c; studio(f, t)
    ftext(c, "Şimdi sıra sizde!", 640, 70, 70, "#E8663D", "#FFFFFF", 8, 900, popk(t, 0.2, 0.5)) if t < cues[1] else None
    items = [("Mor", "#8B3FD9", "#E0CCF7", lambda cc, x, y, k, tt: grapes(cc, x, y + 15, 1.0 * k, "#8B3FD9", tt)),
             ("Pembe", "#FF4F9A", "#FFD6E8", lambda cc, x, y, k, tt: heart(cc, x, y, 1.8 * k, "#FF6FAE", tt)),
             ("Kahverengi", "#8B5A2B", "#F1DFC6", lambda cc, x, y, k, tt: cookie(cc, x, y, 1.15 * k, tt))]
    for i, (nm, hc, tint, fn) in enumerate(items):
        cx = 260 + i * 380; cue = cues[i + 1]
        if t < cue - 0.1:
            continue
        k = popk(t, cue - 0.1, 0.5)
        if k < 0.02:
            continue
        ans = cue + cues.lens[i + 1] * 0.5
        c.save(); c.translate(cx, 250); c.scale(k, k); c.translate(-cx, -250)
        rrect(c, cx - 150, 90, 300, 345, 28, tint if t >= ans else "#FFFFFF", 1, hc, 6)
        fn(c, cx, 245 + math.sin(t * 2 + i) * 5, 1.0, t)
        if t < ans:
            ftext(c, "Ne renk?", cx, 410, 40, "#8A909C", None, 0, 260)
        else:
            ftext(c, nm, cx, 410, 46, hc, "#FFFFFF", 5, 270, popk(t, ans, 0.4))
        c.restore()
    bunny(f, 640, 712, 0.8, t, mouth=mouth(t, cues), wave=1 if t > cues[3] else 0)

def u3_palette(f, t, dur, cues):
    c = f.c; studio(f, t)
    ftext(c, "Yeni renklerimiz", 790, 100, 84, "#E8663D", "#FFFFFF", 8, 760, popk(t, cues[0] + 0.1, 0.5))
    ell(c, 790, 400, 400, 235, "#E8C08A", 1, "#B07A45", 6)
    ell(c, 1100, 520, 40, 28, "#FFF1DC", 1, "#B07A45", 5)
    for i, (bx, by, bc, nm) in enumerate(((600, 380, "#8B3FD9", "Mor"), (790, 320, "#FF4F9A", "Pembe"), (975, 385, "#8B5A2B", "Kahverengi"))):
        if t < cues[i + 1]:
            continue
        k = popk(t, cues[i + 1], 0.5); pulse = 1 + 0.15 * max(0, 1 - (t - cues[i + 1]) * 3)
        ell(c, bx, by, 78 * k * pulse, 66 * k * pulse, bc, 1, "#00000026", 4); ell(c, bx - 24, by - 24, 18 * k, 11 * k, "#FFFFFF", 0.5)
        ftext(c, nm, bx, by + 118, 40, bc, "#FFFFFF", 6, 400, k)
    cur = "#FFFFFF"
    for i, cc in enumerate(("#FFFFFF", "#8B3FD9", "#FF4F9A", "#8B5A2B")):
        if i > 0 and t >= cues[i]:
            cur = cc
    bunny(f, 190, 705, 1.2, t, wave=0, mouth=mouth(t, cues), hold=brush_h(cur if cur != "#FFFFFF" else "#FFB86B"))

def u3_outro(f, t, dur, cues):
    c = f.c; studio(f, t); easel(c)
    ftext(c, "Aferin!", CX0 + CW / 2, 100, 100, "#FF4F9A", "#FFFFFF", 10, 740, popk(t, 0.3))
    if t > cues[2]:
        sparkles(f, t, CX0 + CW / 2, CY0 + CH / 2, 380, 12, "#FFE066", 18, seed=31)
    for tt, fn, x, y in ((cues[1] + 0.2, lambda cc, x, y, k, t: grapes(cc, x, y, 1.25 * k, "#8B3FD9", t), CX0 + 170, CY0 + 290),
                         (cues[1] + 0.9, lambda cc, x, y, k, t: heart(cc, x, y, 1.7 * k, "#FF6FAE", t), CX0 + 400, CY0 + 150),
                         (cues[1] + 1.6, lambda cc, x, y, k, t: cookie(cc, x, y, 1.15 * k, t), CX0 + 600, CY0 + 300)):
        k = popk(t, tt, 0.5) if t >= tt else 0
        if k > 0.02:
            fn(c, x, y + math.sin(t * 2 + x) * 5, k, t)
    bunny(f, 190, 705, 1.25, t, hop=abs(math.sin(t * 3.4)) * 18, wave=1, mouth=mouth(t, cues))

U3 = [
    Scene(["Merhaba çocuklar! Ben Tavşan Pamuk.", "Bugün yeni renkleri öğreneceğiz.", "Fırçamı aldım, haydi boyayalım!"], u3_intro, [0.3, 0.3, 0.2], name="intro"),
    u3_color("Mor", "#8B3FD9", "#E0CCF7", o_grapes, o_pballoon, ["Fırçamı mora daldırıyorum.", "Bak, mor oldu! Üzüm de mor.", "Mor balon da mor!", "Mor çok güzel bir renk!"], [0.3, 0.3, 0.4, 0.2], "mor"),
    u3_color("Pembe", "#FF4F9A", "#FFD6E8", o_pflower, o_heart, ["Şimdi de pembe!", "Pembe çiçek açtı. Çiçek pembe!", "Pembe kalp de pembe!", "Pembe de çok tatlı bir renk!"], [0.3, 0.3, 0.4, 0.2], "pembe"),
    u3_color("Kahverengi", "#8B5A2B", "#F1DFC6", o_cookie, o_log, ["Sıra kahverengi renkte!", "Kurabiye kahverengi!", "Kütük de kahverengi!", "Kahverengi de çok güzel!"], [0.3, 0.3, 0.4, 0.2], "kahve"),
    Scene(["Şimdi sıra sizde!", "Üzüm ne renk? Mor!", "Kalp ne renk? Pembe!", "Kurabiye ne renk? Kahverengi!"], u3_quiz, [0.3, 0.5, 0.5, 0.2],
          sfx=[(1, "ding"), (2, "ding"), (3, "ding")], name="soru"),
    Scene(["Şimdi hepsine bir bakalım!", "Mor!", "Pembe!", "Kahverengi!", "Ne güzel renkler!"], u3_palette, [0.3, 0.5, 0.5, 0.5, 0.2],
          sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "ding")], name="palet"),
    Scene(["Aferin size!", "Mor, pembe ve kahverengi!", "Resmimiz çok güzel oldu!", "Hoşça kalın, yine görüşürüz!"], u3_outro, [0.3, 0.3, 0.4, 0.2], name="outro"),
]


# ======================= SHORTS (720x1280) =======================
def vt(c, s, y, size, colors, k=1.0, maxw=640):
    frainbow(c, s, 360, y, size, colors, "#FFFFFF", 9, maxw, k)

# ---- S1: zıpla ve say ----
def s1_zipla(f, t, dur, cues):
    c = f.c
    vmeadow(f, t, sky=("#FFB8D9", "#FFF0D1")); sun(c, 620, 440, 40, t); clouds(f, t, 2, 560, 16, 1.0)
    vt(c, "Kaç kere zıpladı?", 150, 74, ["#FF6B8B", "#3B82F6", "#FF9F1C", "#3FB950"], popk(t, 0.1))
    n = sum(1 for i in range(1, 6) if t >= cues[i])
    for i in range(5):
        x = 360 + (i - 2) * 100; on = t >= cues[i + 1]
        ell(c, x, 250, 30, 30, "#FFD93B" if on else "#FFFFFF", 1 if on else 0.6, "#FF9F1C" if on else "#FFFFFF", 5)
    hop = 0
    for i in range(1, 6):
        if cues[i] - 0.05 <= t < cues[i] + 0.6:
            hop = math.sin(math.pi * seg(t, cues[i] - 0.05, cues[i] + 0.6)) * 150
    if n:
        ftext(c, str(n), 360, 480, 200, "#FFFFFF", "#FF6B8B", 12, 400, 1 + 0.2 * max(0, 1 - (t - cues[n]) * 4))
    bunny(f, 360, 1180, 1.5, t, hop=hop, wave=1 if t > cues[6] else 0, mouth=mouth(t, cues))
    if t > cues[6]:
        sparkles(f, t, 360, 800, 300, 10, "#FFE066", 18, seed=41)

S1 = Scene(["Pamuk zıplıyor! Sen de say!", "Bir,", "iki,", "üç,", "dört,", "beş!", "Pamuk beş kere zıpladı!", "Sen de zıplayabilir misin?"], s1_zipla,
           [0.4, 0.35, 0.35, 0.35, 0.35, 0.4, 0.5, 0.2], lead=0.5, tail=2.6, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "ding")], name="zipla")

# ---- S2: hangi çiçek büyük ----
def s2_cicek(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFE9A8"), (1, "#FFF8DC")]); sun(c, 600, 320, 40, t)
    hill(f, f.H * 0.8, 16, 0.01, 2.0, "#8ED66B"); hill(f, f.H * 0.88, 12, 0.012, 1.0, "#68C458")
    vt(c, "Hangisi büyük?", 150, 84, ["#FF6B8B", "#3B82F6", "#FF9F1C", "#3FB950"], popk(t, 0.1))
    gs = popk(t, 0.2, 0.8); gb = popk(t, 0.4, 0.8)
    pb = 1 + (0.18 * max(0, 1 - (t - cues[2]) * 3) if t >= cues[2] else 0)
    flower(c, 150, 1010, 3.4 * gs, "#FF6BB5", t)
    flower(c, 540, 1010, 6.4 * gb * pb, "#FF8A5C", t)
    if cues[1] <= t < cues[2]:
        half = cues[1] + cues.lens[1] * 0.45
        ax = 150 if t < half else 540
        ay = (700 if t < half else 520) + math.sin(t * 8) * 12
        arrow(c, ax, ay, 0.9, "#FF6B6B", False)
    if t >= cues[2]:
        ftext(c, "Büyük", 535, 590, 80, "#FF6B6B", "#FFFFFF", 9, 280, popk(t, cues[2], 0.4))
        sparkles(f, t, 540, 770, 200, 8, "#FFFFFF", 16, seed=43)
    if t >= cues[3]:
        ftext(c, "Küçük", 150, 770, 64, "#3B82F6", "#FFFFFF", 8, 240, popk(t, cues[3], 0.4))
    bunny(f, 330, 1262, 1.0, t, mouth=mouth(t, cues), wave=1 if t >= cues[2] else 0, hop=abs(math.sin((t - cues[2]) * 5)) * 20 if cues[2] < t < cues[2] + 1.5 else 0)

S2 = Scene(["Hangi çiçek daha büyük?", "Bu mu? Yoksa bu mu?", "Evet! Bu çiçek daha büyük!", "Bu çiçek de daha küçük!", "Büyük çiçek, küçük çiçek. Hepsi çok güzel!"], s2_cicek,
           [0.3, 0.9, 0.5, 0.5, 0.2], lead=0.5, tail=2.0, sfx=[(2, "ding"), (3, "pop")], name="cicek")

# ---- S3: renk karıştırma (yüzlü damlalar) ----
def blob(f, x, y, r, color, t, talk=0.0):
    c = f.c
    ell(c, x, y + r * 0.88, r * 0.9, r * 0.14, "#000000", 0.12)
    ell(c, x, y, r, r * 0.9, color, 1, "#00000026", 4)
    ell(c, x - r * 0.42, y - r * 0.5, r * 0.2, r * 0.13, "#FFFFFF", 0.5)
    face(c, x, y, r * 0.9, t, talk)

def s3_karisim(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#EFE6FF"), (1, "#FFFFFF")])
    for i in range(10):
        ell(c, (i * 163 + 40) % 720, 380 + (i * 211) % 700, 40 + (i % 3) * 14, 40 + (i % 3) * 14, ("#BFA8FF", "#FFE08A", "#9ED8FF")[i % 3], 0.18)
    vt(c, "Mavi + Sarı", 170, 90, ["#2F7BFF", "#F5B800"], popk(t, 0.1))
    done = t >= cues[2]
    vt(c, "= Yeşil!" if done else "= ?", 290, 110, ["#2EAD4B"] if done else ["#8B5A8B"], popk(t, cues[2] if done else 0.4, 0.4))
    m = ease_io(seg(t, cues[1] + 0.2, cues[1] + 1.4))
    tk = mouth(t, cues)
    if not done:
        bx = lerp(150, 345, m); yx = lerp(570, 375, m)
        by = 700 + math.sin(t * 3) * 8
        blob(f, bx, by, 110, "#2F7BFF", t, tk)
        blob(f, yx, by + math.sin(t * 3 + 1) * 6 - math.sin(t * 3) * 8, 110, "#F5B800", t, 0)
        if m < 0.6:
            ftext(c, "+", 360, 730, 140 * (1 - m), "#8B5A8B", None, 0, 200)
    else:
        k = popk(t, cues[2], 0.6)
        blob(f, 360, 700 + math.sin(t * 3) * 8, 150 * k, "#2EAD4B", t, tk)
        sparkles(f, t, 360, 700, 300, 12, "#FFE066", 20, seed=47)
    bunny(f, 360, 1250, 1.2, t, hop=abs(math.sin(t * 5)) * 18 if done else 0, wave=1 if done else 0, mouth=0)

S3 = Scene(["Mavi ile sarıyı karıştırırsak ne olur?", "Mavi ve sarı birlikte...", "Yeşil oldu!", "Mavi ile sarı karışınca yeşil olur.", "Haydi, sen de dene!"], s3_karisim,
           [0.4, 0.9, 0.5, 0.5, 0.2], lead=0.5, tail=2.0, sfx=[(2, "ding")], name="karisim")

# ---- S4: miyav, bu ses kimin? ----
def s4_miyav(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#5B2A86"), (1, "#8E3FA8")])
    poly(c, [(360, 0), (40, 1200), (680, 1200)], "#FFFFFF", 0.10)
    rrect(c, -20, 1120, 760, 200, 0, "#B07A45")
    col(c, "#9A6636"); c.set_line_width(4)
    for i in range(-1, 8):
        c.move_to(i * 100, 1120); c.line_to(i * 100 - 50, 1280)
    c.stroke()
    for sx, flip in ((0, 1), (720, -1)):
        poly(c, [(sx, 0), (sx + flip * 150, 0), (sx + flip * 105, 1200), (sx, 1200)], "#C8283C")
        col(c, "#9E1A2C"); c.set_line_width(6)
        for dx in (40, 85, 125):
            c.move_to(sx + flip * dx, 0); c.line_to(sx + flip * (dx - 25), 1200)
        c.stroke()
    ftext(c, "Bu ses kimin?", 360, 150, 84, "#FFE066", "#3B1A5A", 9, 560, popk(t, 0.1))
    r_in = t >= cues[2] - 0.2
    op = ease_out(seg(t, cues[2] - 0.15, cues[2] + 0.5))
    if t >= cues[2]:
        sparkles(f, t, 360, 560, 330, 10, "#FFE066", 20, seed=53)
    if r_in:
        cat(f, 360, lerp(1400, 1040, op), 2.0, t, "#FFAA3C", mouth(t, cues))
    # kutu
    bx, by, bw, bh = 140, 860, 440, 250
    rrect(c, bx, by, bw, bh, 14, "#FFB84D", 1, "#C98300", 5)
    if t < cues[2]:
        ftext(c, "?", 360, 1040, 170 * (1 + 0.06 * math.sin(t * 6)), "#FFFFFF", "#C98300", 8, 200)
    e = ease_out(seg(t, cues[2] - 0.2, cues[2] + 0.6))
    c.save(); c.translate(360 + e * 200, 846 - 1150 * e); c.rotate(0.9 * e)
    rrect(c, -240, -26, 480, 52, 10, "#FFC970", 1 - e * 0.85, "#C98300", 5)
    c.restore()
    if cues[0] <= t < cues[2] - 0.2:
        k = max(0.03, popk(t, cues[0] + 0.2, 0.4))
        c.save(); c.translate(360, 560); c.scale(k, k)
        rrect(c, -190, -90, 380, 180, 60, "#FFFFFF", 0.96, "#3B1A5A", 5)
        poly(c, [(-30, 88), (30, 88), (0, 150)], "#FFFFFF", 0.96)
        ftext(c, "Miyav!", 0, 30, 110 * (1 + 0.05 * math.sin(t * 9)), "#FF8A1F", None, 0, 340)
        c.restore()

S4 = Scene(["Miyav miyav! Bu ses kimin?", "Bir bakalım! Kutuyu açıyoruz.", "Evet! Bu bir kedi!", "Kedi miyav der.", "Sen de miyav de!"], s4_miyav,
           [0.4, 0.5, 0.5, 0.5, 0.2], lead=0.5, tail=3.0, sfx=[(2, "ding")], name="miyav")

# ---- S5: farklı olan balık ----
def s5_farkli(f, t, dur, cues):
    c = f.c
    sea(f, t, ("#8FD8FF", "#3A9BEA", "#17479E"), "#F2D49B")
    frainbow(c, "Hangi balık farklı?", 360, 150, 76, ["#FFE066", "#FF9F43", "#9BFFB0"], "#0B3F8F", 9, 640, popk(t, 0.1))
    odd = 1
    pos = [(215, 520), (525, 560), (215, 880), (525, 920)]
    if t >= cues[2]:
        sparkles(f, t, pos[odd][0] - 20, pos[odd][1], 200, 8, "#FFFFFF", 16, seed=57)
    for i, (x, y) in enumerate(pos):
        k = popk(t, 0.2 + i * 0.15, 0.5)
        if k < 0.02:
            continue
        fish(f, x + math.sin(t * 1.5 + i) * 8, y + math.sin(t * 2 + i * 1.3) * 8, 1.3 * k, "#FF9F43" if i == odd else "#2F8CFF", t + i)
    if t >= cues[1] and t < cues[2]:
        for i, (x, y) in enumerate(pos):
            if i != odd:
                ftext(c, "mavi", x - 10, y + 100, 44, "#FFFFFF", "#0B3F8F", 6, 200, popk(t, cues[1] + 0.15 * i, 0.4))
    if t >= cues[2]:
        x, y = pos[odd]
        rr = 150 + 8 * math.sin(t * 6)
        ell(c, x - 20, y, rr, rr * 0.7, "#00000000", 0, "#FFE066", 8)
        ftext(c, "Turuncu farklı!", 360, 1120, 90, "#FFE066", "#0B3F8F", 9, 600, popk(t, cues[2], 0.4))

S5 = Scene(["Hangi balık diğerlerinden farklı?", "Üç tanesi mavi, biri başka renk!", "Evet! Turuncu balık farklı!", "Sen de buldun mu?"], s5_farkli,
           [0.4, 0.9, 0.5, 0.2], lead=0.5, tail=3.0, sfx=[(2, "ding")], name="farkli")

# ---- S6: el yıkama ----
def s6_el(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#CFF3F2"), (1, "#EAFBFA")])
    col(c, "#FFFFFF", 0.8); c.set_line_width(5)
    for gx in range(0, 721, 120):
        c.move_to(gx, 0); c.line_to(gx, 1280)
    for gy in range(0, 1281, 120):
        c.move_to(0, gy); c.line_to(720, gy)
    c.stroke()
    step = sum(1 for i in range(1, 5) if t >= cues[i])
    vt(c, "Ellerimizi yıkayalım!", 120, 64, ["#2F7BFF", "#FF6B8B", "#3FB950", "#FF9F1C"], popk(t, 0.1))
    names = ["Islat!", "Köpürt!", "Ovala!", "Durula!"]
    for i in range(4):
        x = 120 + i * 160; act = step == i + 1; done = step > i + 1
        ell(c, x, 225, 44, 44, "#FF9F1C" if act else ("#7AD56B" if done else "#FFFFFF"), 1, "#FFFFFF", 5)
        text(c, str(i + 1), x, 242, 52, "#FFFFFF" if (act or done) else "#8AA6B5")
    if step:
        ftext(c, names[step - 1], 360, 385, 90, "#2F7BFF", "#FFFFFF", 9, 560, popk(t, cues[step], 0.4))
    # musluk
    col(c, "#B8C3CF"); c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(430, 500); c.line_to(280, 500); c.line_to(280, 565); c.stroke()
    col(c, "#FFFFFF", 0.5); c.set_line_width(10); c.new_path(); c.move_to(430, 490); c.line_to(290, 490); c.stroke()
    rrect(c, 410, 465, 60, 70, 12, "#8FA0B3", 1, "#6C7A8C", 3)
    flow = (cues[1] <= t < cues[2] - 0.2) or (t >= cues[4])
    if flow:
        rrect(c, 266, 585, 28, 400, 12, "#6CB8FF", 0.75)
        ell(c, 280, 990, 46, 10, "#BFE3FF", 0.8)
        for k in range(6):
            yy = 585 + ((t * 420 + k * 55) % 300)
            ell(c, 280, yy, 5, 13, "#FFFFFF", 0.55)
    # lavabo
    rrect(c, 40, 940, 480, 300, 70, "#FFFFFF", 1, "#B9D8E6", 6)
    ell(c, 280, 990, 220, 30, "#DCEFF8")
    rub = math.sin(t * 14) * 16 if cues[3] <= t < cues[4] else 0
    py = 850 + (math.sin(t * 14) * 8 if cues[3] <= t < cues[4] else 0)
    for sx in (-1, 1):
        ell(c, 280 + sx * 38 + rub * sx, py, 34, 54, "#FFFFFF", 1, "#D3D3E6", 3)
        ell(c, 280 + sx * 38 + rub * sx, py + 16, 17, 14, "#FFB6C8")
    if cues[2] <= t < cues[4] + 1.0:
        fade = 1 - seg(t, cues[4], cues[4] + 1.0)
        for i in range(16):
            ang = i * 0.9 + t * 0.7; rad = 40 + (i * 13) % 50
            r = (10 + (i * 7) % 18) * fade
            ell(c, 280 + math.cos(ang) * (rad + 30), py - 10 + math.sin(ang) * rad * 0.7 - (t * 15 + i * 9) % 30, r, r, "#FFFFFF", 0.9, "#BFE3FF", 2)
    if t >= cues[4] + 0.8:
        sparkles(f, t, 280, 830, 160, 8, "#FFE066", 16, seed=61)
    bunny(f, 610, 1255, 0.9, t, mouth=mouth(t, cues), wave=1 if step == 4 else 0)

S6 = Scene(["Haydi ellerimizi yıkayalım!", "Önce ıslatıyoruz.", "Sonra sabunla köpürtüyoruz.", "Ovala, ovala, ovala!", "Sonra durula. Tertemiz eller!"], s6_el,
           [0.4, 0.4, 0.5, 0.5, 0.2], lead=0.5, tail=1.8, sfx=[(1, "pop"), (2, "pop"), (3, "boing"), (4, "ding")], name="elyikama")

# ---- S7: iyi geceler ----
def s7_gece(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#12184A"), (1, "#3A2A7A")])
    _r = random.Random(77)
    for i in range(46):
        sx_, sy_ = _r.random() * 700 + 10, _r.random() * 760 + 20
        sz = 6 + 5 * math.sin(t * 2 + i * 1.7)
        if sz > 1:
            star(c, sx_, sy_, sz, "#FFE9A8", t * 0.5)
    mk = ease_out(seg(t, 0.2, cues[0] + 1.2))
    mx, my = 520, lerp(900, 270, mk)
    ell(c, mx, my, 150, 150, "#FFF3C2", 0.12); ell(c, mx, my, 96, 96, "#FFF3C2")
    for dx, dy, r in ((-28, -20, 16), (30, 22, 12), (-6, 40, 9)):
        ell(c, mx + dx, my + dy, r, r, "#E6D79A", 0.7)
    ftext(c, "İyi geceler", 360, 130, 90, "#FFE9A8", "#1B1F5E", 8, 620, popk(t, cues[3], 0.5)) if t >= cues[3] else None
    # yatak
    rrect(c, 30, 1050, 660, 190, 30, "#9C6B3E", 1, "#6B4423", 5)
    rrect(c, 30, 930, 70, 310, 24, "#8A5A30", 1, "#6B4423", 5)
    rrect(c, 180, 965, 270, 100, 40, "#FFFFFF", 1, "#D9DDF0", 3)
    yawn = 1.0 if cues[2] + 0.4 < t < cues[2] + 1.6 else 0
    sleepy = t > cues[2] + 1.8
    bunny(f, 360, 1160, 1.35, t, mouth=(mouth(t, cues) if t < cues[3] else 0) if not yawn else 1.0, closed=sleepy or yawn > 0, look=0)
    rrect(c, 30, 1005, 660, 235, 36, "#7FB5FF", 1, "#4C86D9", 5)
    for i in range(6):
        rrect(c, 70 + i * 105, 1005, 42, 235, 6, "#FFFFFF", 0.18)
    if t > cues[3]:
        for i, (zx, zy, zs) in enumerate(((470, 870, 70), (540, 790, 90), (600, 700, 110))):
            ph = (t - cues[3] - i * 0.6)
            if ph > 0:
                a = clamp(1 - (ph % 2.4) / 2.4)
                text(c, "Z", zx + (ph % 2.4) * 14, zy - (ph % 2.4) * 40, zs, "#FFFFFF", "#6B7BD9", 6, a=a)

S7 = Scene(["Gece oldu. Ay yükseldi.", "Yıldızlar göz kırpıyor.", "Tavşan Pamuk çok uykulu.", "İyi geceler çocuklar. Tatlı rüyalar!"], s7_gece,
           [0.5, 0.5, 0.4, 0.2], lead=0.8, tail=3.0, sfx=[(2, "boing"), (3, "ding")], name="gece")

# ======================= BÖLÜM LİSTESİ =======================
D = 20261218
EPISODES = [
    ("20261218_u1_hava", U1, 1280, 720, D + 1),
    ("20261218_u2_zit", U2, 1280, 720, D + 2),
    ("20261218_u3_boya", U3, 1280, 720, D + 3),
    ("20261218_s1_zipla", [S1], 720, 1280, D + 4),
    ("20261218_s2_cicek", [S2], 720, 1280, D + 5),
    ("20261218_s3_karisim", [S3], 720, 1280, D + 6),
    ("20261218_s4_miyav", [S4], 720, 1280, D + 7),
    ("20261218_s5_farkli", [S5], 720, 1280, D + 8),
    ("20261218_s6_elyikama", [S6], 720, 1280, D + 9),
    ("20261218_s7_gece", [S7], 720, 1280, D + 10),
]


# ======================= KAPAK RESİMLERİ (özel kompozisyon; kapak.py COVERS sözlüğünü kullanır) =======================
def cov_hava(f):
    c = f.c; t = 1.0
    vgrad(f, [(0, "#4FB8FF"), (1, "#CDEEFF")])
    hill(f, f.H * 0.8, 20, 0.006, 1.0, "#7AD56B"); hill(f, f.H * 0.9, 14, 0.009, 3.0, "#58BE55")
    sun(c, 200, 420, 75, t)
    cloud_c(c, 1070, 390, 2.0, "#7E91A8", 1.0)
    for i in range(7):
        raindrop(c, 930 + i * 42 + (i % 2) * 8, 470 + (i * 37) % 100, 1.3, "#4DA3FF")
    for i in range(5):
        snowflake(c, 440 + i * 100, 300 + (i % 2) * 60, 20, i * 0.5, "#FFFFFF", 4)
    bunny(f, 640, 705, 1.15, t, wave=1, mouth=0.6, hold=lambda cc: umbrella(cc, 66, -300, 0.85, "#FFD93B", 0, 215, t))

def cov_zit(f):
    c = f.c; t = 1.0
    sea(f, t)
    fish(f, 340, 520, 2.3, "#2F8CFF", t, mouth=0.6)
    fish(f, 990, 500, 0.75, "#FF9F43", t)
    ftext(c, "↔", 640, 560, 150, "#FFFFFF", "#0B3F8F", 9, 200)

def cov_boya(f):
    c = f.c; t = 1.0
    studio(f, t)
    c.save(); c.translate(0, 120)
    easel(c)
    for i, (tint, fn) in enumerate((("#E0CCF7", lambda cc, x, y: grapes(cc, x, y, 1.0, "#8B3FD9", t)),
                                    ("#FFD6E8", lambda cc, x, y: heart(cc, x, y, 1.6, "#FF6FAE", t)),
                                    ("#F1DFC6", lambda cc, x, y: cookie(cc, x, y, 1.1, t)))):
        bw = CW / 3
        rrect(c, CX0 + i * bw + (4 if i == 0 else 0), CY0, bw - (4 if i == 0 else 0), CH, 0, tint)
        fn(c, CX0 + i * bw + bw / 2, CY0 + CH / 2 + 10)
    rrect(c, CX0 - 16, CY0 - 16, CW + 32, CH + 32, 18, "#00000000", 0, "#C58F55", 14)
    c.restore()
    bunny(f, 190, 705, 1.2, t, wave=0, mouth=0.6, hold=brush_h("#8B3FD9"))

COVERS = {"20261218_u1_hava": cov_hava, "20261218_u2_zit": cov_zit, "20261218_u3_boya": cov_boya}
