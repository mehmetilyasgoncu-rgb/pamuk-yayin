import sys; sys.path.insert(0, '/home/claude/scripts')
import kit
from kit import *
from ep_20261224 import night_sky, moon, fireflies, zzz, title_card, fade   # ayni gece araclari (MUSIC_BPM=54 burada ayarlanir)

# 25 Aralik: konusmasiz uyku muzigi 2 — "Yagmurlu Gece" (6+ dk). Arka plan: yagmur, gol dalgasi, ruzgar, circir bocegi sesleri.
kit.MUSIC_BPM = 52
kit.MUSIC_MEL = 0.5

# ---------------- ortak nesneler ----------------
def rain_on_glass(f, t, x0, y0, w, h, n=22, seed=1):
    c = f.c; r = random.Random(seed)
    col(c, "#D7EBFF", 0.6); c.set_line_width(2.6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        x = x0 + 8 + r.random() * (w - 16); sp = 16 + r.random() * 28; ph = r.random() * h; ln = 10 + r.random() * 30
        y = y0 + ((t * sp + ph) % (h + ln)) - ln
        ya, yb = max(y0, y), min(y0 + h, y + ln)
        if yb > ya:
            c.new_path(); c.move_to(x + math.sin(y * 0.05 + i) * 1.5, ya); c.line_to(x + math.sin(yb * 0.05 + i) * 1.5, yb); c.stroke()
    for i in range(7):
        bx = x0 + 14 + (i * 97 + seed * 31) % (w - 28); by = y0 + 20 + (i * 61 + int(t * 6 + i * 37)) % (h - 40)
        ell(c, bx, by, 3.2, 4.4, "#D7EBFF", 0.55)

def falling_rain(f, t, n=110, seed=2, slant=0.12, a=0.45, y0=0):
    c = f.c; r = random.Random(seed)
    col(c, "#CFE6FF", a); c.set_line_width(2.2); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        x = r.random() * (f.W + 200) - 100; sp = 520 + r.random() * 320; ph = r.random() * f.H; ln = 22 + r.random() * 26
        y = ((t * sp + ph) % (f.H + 80)) - 40
        if y > y0:
            xx = x + y * slant
            c.new_path(); c.move_to(xx, y); c.line_to(xx + ln * slant, y + ln); c.stroke()

def owl(c, x, y, s=1.0, t=0.0, blink_at=4.0):
    """y = ayak (dal) hizasi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, -62, 60, 74, "#8A6A4A", 1, "#5E4630", 4)
    ell(c, 0, -46, 38, 50, "#E9D9BE")
    for k in range(3):
        for j in (-1, 0, 1):
            col(c, "#B79B76"); c.set_line_width(3); c.new_path(); c.arc(j * 18, -56 + k * 17, 9, 0.2, math.pi - 0.2); c.stroke()
    for sx in (-1, 1):
        poly(c, [(sx * 26, -122), (sx * 52, -150), (sx * 56, -108)], "#8A6A4A", 1, "#5E4630", 3)
        ell(c, sx * 62, -56, 18, 46, "#7A5A3C", 1, "#5E4630", 3)
    bl = ((t + blink_at) % 5.2) < 0.2
    for sx in (-1, 1):
        ell(c, sx * 24, -92, 24, 24, "#FFF3C2", 1, "#5E4630", 3)
        if bl:
            col(c, "#2B2B3A"); c.set_line_width(4); c.new_path(); c.arc(sx * 24, -92, 12, 0.2, math.pi - 0.2); c.stroke()
        else:
            ell(c, sx * 24, -92, 11, 12, "#2B2B3A"); ell(c, sx * 24 + 3, -96, 3.5, 3.5, "#FFFFFF")
    poly(c, [(-8, -80), (8, -80), (0, -64)], "#FF9F1C")
    for sx in (-1, 1):
        for k in (-8, 0, 8):
            ell(c, sx * 22 + k, -4, 6, 5, "#FF9F1C")
    c.restore()

def pine(c, x, y, s, color, snow=False, sway=0.0):
    c.save(); c.translate(x + sway, y); c.scale(s, s)
    rrect(c, -14, -40, 28, 50, 4, "#2A1F3A" if not snow else "#4A3A52")
    for k, (w, yy) in enumerate(((130, -30), (108, -100), (84, -165), (58, -225))):
        poly(c, [(-w / 2, yy), (w / 2, yy), (0, yy - 90)], color)
        if snow:
            poly(c, [(-w / 2 + 14, yy - 14), (-w / 6, yy - 62), (w / 6, yy - 62), (w / 2 - 14, yy - 14), (0, yy - 40)], "#FFFFFF", 0.92)
    c.restore()

def sleepcat(c, x, y, s, t, color="#FFAA3C"):
    c.save(); c.translate(x, y); c.scale(s, s * (1 + 0.025 * math.sin(t * 0.9)))
    ell(c, 0, 4, 90, 14, "#000000", 0.18)
    col(c, color); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND)
    ell(c, 0, -34, 84, 42, color, 1, "#00000026", 3)
    c.new_path(); c.move_to(70, -22); c.curve_to(112, -10, 100, 18, 40, 6); c.stroke()
    ell(c, -50, -36, 36, 32, color, 1, "#00000026", 3)
    for sx in (-1, 1):
        poly(c, [(-50 + sx * 10, -62), (-50 + sx * 34, -56), (-50 + sx * 26, -86)], color, 1, "#00000026", 2)
    col(c, "#2B2B3A"); c.set_line_width(3.5)
    for dx in (-62, -40):
        c.new_path(); c.arc(dx, -36, 7, 0.2, math.pi - 0.2); c.stroke()
    poly(c, [(-56, -26), (-46, -26), (-51, -20)], "#FF7FA3")
    c.restore()

def lantern(c, x, y, s, t, hue="#FFB347"):
    ell(c, x, y, 36 * s, 36 * s, hue, 0.12)
    ell(c, x, y, 20 * s, 20 * s, hue, 0.22)
    rrect(c, x - 10 * s, y - 14 * s, 20 * s, 28 * s, 5 * s, "#FFE6A8", 0.95, hue, 2)
    ell(c, x, y, 4 * s, 7 * s, "#FFFFFF", 0.9)

def flame(c, x, y, s, t):
    for k, (w, h, cc) in enumerate(((46, 120, "#FF7A1A"), (32, 92, "#FFB02E"), (18, 58, "#FFE680"))):
        sw = math.sin(t * (5 + k) + k) * 5
        c.save(); c.translate(x + sw * 0.4, y); c.scale(s, s)
        c.new_path(); c.move_to(-w, 0); c.curve_to(-w, -h * 0.4, -w * 0.3 + sw, -h * 0.75, sw, -h * (0.95 + 0.05 * math.sin(t * 7 + k)))
        c.curve_to(w * 0.3 + sw, -h * 0.75, w, -h * 0.4, w, 0); c.close_path()
        col(c, cc); c.fill(); c.restore()

# ================= 1) Sicak oda: sömine, yagmurlu pencere =================
def s_oda(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#3A2A55"), (1, "#5B3E5E")], 0, 600)
    rrect(c, 0, 600, f.W, 120, 0, "#5A3B2E")
    for i in range(8):
        col(c, "#00000018"); c.set_line_width(3); c.new_path(); c.move_to(i * 190, 600); c.line_to(i * 190 - 60, 720); c.stroke()
    # pencere
    rrect(c, 800, 70, 360, 340, 18, "#0E1A4A", 1, "#A68A5B", 12)
    for i in range(16):
        r = random.Random(i + 11); ell(c, 820 + r.random() * 320, 90 + r.random() * 160, 2.2, 2.2, "#FFFFFF", 0.35 + 0.3 * math.sin(t + i))
    cloud_c(c, 930 + math.sin(t * 0.1) * 30, 150, 1.1, "#6E78B8", 0.6)
    rain_on_glass(f, t, 800, 70, 360, 340, 28, 3)
    col(c, "#A68A5B"); c.set_line_width(9); c.new_path(); c.move_to(980, 70); c.line_to(980, 410); c.move_to(800, 240); c.line_to(1160, 240); c.stroke()
    rrect(c, 780, 408, 400, 22, 8, "#8A6A45")
    # somine
    glow = 0.6 + 0.4 * math.sin(t * 3.1) * math.sin(t * 1.7)
    rrect(c, 70, 300, 340, 320, 10, "#8D7A90", 1, "#6C5A70", 5)
    for r_ in range(5):
        for k_ in range(4):
            rrect(c, 80 + k_ * 82 + (r_ % 2) * 20, 310 + r_ * 62, 78, 56, 8, "#9C8AA0", 0.8)
    c.new_path(); c.move_to(120, 620); c.line_to(120, 440); c.curve_to(120, 370, 360, 370, 360, 440); c.line_to(360, 620); c.close_path()
    col(c, "#1A0F1F"); c.fill()
    flame(c, 240, 610, 1.0, t); flame(c, 170, 612, 0.6, t + 1.3); flame(c, 310, 612, 0.65, t + 2.2)
    rrect(c, 120, 600, 240, 24, 6, "#5A3B2E")
    ell(c, 240, 520, 360 + 20 * glow, 220, "#FFB46A", 0.07 + 0.03 * glow)
    ell(c, 520, 640, 520 + 20 * glow, 120, "#FFB46A", 0.06 + 0.02 * glow)
    rrect(c, 60, 285, 360, 22, 8, "#6B4423")
    # halı ve kedi
    ell(c, 250, 680, 230, 36, "#B8505E", 1, "#8E3844", 4); ell(c, 250, 680, 170, 24, "#D97A86", 0.5)
    sleepcat(c, 210, 690, 0.95, t)
    # kanepe
    rrect(c, 520, 430, 560, 220, 40, "#6B8FD9", 1, "#4C6FB8", 5)
    rrect(c, 500, 520, 60, 150, 24, "#5B7FC9", 1, "#4C6FB8", 4); rrect(c, 1040, 520, 60, 150, 24, "#5B7FC9", 1, "#4C6FB8", 4)
    rrect(c, 560, 560, 480, 100, 28, "#7FA2EA", 1, "#4C6FB8", 4)
    look = 8 * math.sin(t * 0.3)
    closed = t > 38 or (t % 7.3) < 0.2
    bunny(f, 800, 630 + math.sin(t * 0.9) * 2, 1.0, t, look=look, closed=closed, happy=True)
    rrect(c, 650, 520, 300, 140, 30, "#FFC9A8", 1, "#E69A78", 4)
    for i in range(5):
        rrect(c, 680 + i * 56, 520, 22, 140, 6, "#FFFFFF", 0.25)
    rrect(c, 540, 470, 90, 70, 26, "#FFE29A", 1, "#E0B35A", 3)
    if t > 40:
        zzz(c, 860, 400, t, 40, 56)
    # lamba
    col(c, "#6B4423"); c.set_line_width(7); c.new_path(); c.move_to(1210, 690); c.line_to(1210, 430); c.stroke()
    ell(c, 1210, 410, 110, 100, "#FFD27A", 0.09); poly(c, [(1170, 440), (1250, 440), (1230, 380), (1190, 380)], "#FFE29A", 1, "#E0B35A", 3)
    title_card(c, t, 1.5, 9.0, "Yağmurlu Gece", "Uyku Müziği", 640, 110, 180, 88, 52)
    fade(f, t, dur)

# ================= 2) Yagmurlu orman: semsiye altinda Pamuk, baykus =================
def s_orman(f, t, dur, cues):
    c = f.c
    night_sky(f, t, seed=41, n=40, top="#0B1038", bot="#26346E", y1=560)
    cloud_c(c, 300 + math.sin(t * 0.08) * 40, 120, 1.7, "#4B5694", 0.55); cloud_c(c, 900 + math.cos(t * 0.07) * 40, 90, 1.5, "#3C4784", 0.55)
    moon(c, 1010, 210, 56, 0.35)
    hill(f, 520, 14, 0.006, 1.0, "#18224F")
    for i, px in enumerate(range(20, 1300, 110)):
        pine(c, px + (i % 3) * 14, 540, 0.8 + (i % 3) * 0.08, "#1A2756", sway=math.sin(t * 0.5 + i) * 2)
    # uzak ev
    rrect(c, 140, 470, 70, 52, 4, "#2C2250"); poly(c, [(130, 472), (220, 472), (175, 430)], "#201840")
    rrect(c, 160, 488, 18, 18, 3, "#FFD27A"); ell(c, 169, 497, 36, 36, "#FFD27A", 0.1)
    hill(f, 600, 14, 0.008, 3.0, "#1E2D63")
    for i, px in enumerate(range(60, 1300, 190)):
        pine(c, px + (i % 2) * 40, 640, 1.15 + (i % 3) * 0.1, "#22357A", sway=math.sin(t * 0.4 + i * 2) * 3)
    hill(f, 650, 10, 0.01, 0.5, "#2A3F86")
    fireflies(f, t, 9, 17, 380, 640)
    # kalin agac govdesi ve baykus
    rrect(c, 1040, 120, 120, 600, 16, "#33264A", 1, "#241A38", 4)
    rrect(c, 880, 340, 220, 30, 14, "#33264A", 1, "#241A38", 3)
    owl(c, 960, 342, 1.25, t)
    # kütük ve Pamuk, semsiye
    rrect(c, 250, 560, 330, 110, 24, "#8B5A2B", 1, "#5A3A1A", 4); ell(c, 415, 560, 165, 26, "#C58F55", 1, "#5A3A1A", 4)
    bunny(f, 415, 566, 0.95, t, look=6 * math.sin(t * 0.3), closed=(t > dur - 28 or (t % 6.4) < 0.18), happy=True)
    umbrella(c, 415, 300 + math.sin(t * 0.7) * 2, 1.7, "#E8553D", 0.0, 260, t)
    for i in range(7):
        q = (t * 0.9 + i * 0.37) % 1.0
        ell(c, 415 - 200 + i * 66, 304 + q * 70, 3.4, 5, "#CFE6FF", 0.8 * (1 - q))
    falling_rain(f, t, 120, 5, 0.1, 0.4, 0)
    # su birikintisi halkalari
    for i in range(6):
        q = (t * 0.7 + i * 0.5) % 1.0; px = 130 + i * 210 + (i % 2) * 40
        ell(c, px, 690, 8 + q * 40, 3 + q * 12, "#00000000", 0, "#CFE6FF", 2)
    if t > dur - 28:
        zzz(c, 500, 400, t, dur - 28, 52)
    title_card(c, t, 1.5, 7.0, "Yağmur ve Orman", "Sakin bir gece", 640, 100, 160, 78, 48)
    fade(f, t, dur)

# ================= 3) Gol: kagit tekne, fenerler =================
def s_gol(f, t, dur, cues):
    c = f.c
    night_sky(f, t, seed=63, n=120, top="#080B33", bot="#2A2A78", y1=470)
    moon(c, 880, 230, 78)
    # daglar
    c.new_path(); c.move_to(0, 470)
    for x in range(0, f.W + 40, 40):
        c.line_to(x, 410 - 70 * abs(math.sin(x * 0.004 + 0.8)) - 28 * math.sin(x * 0.011))
    c.line_to(f.W, 470); c.close_path(); col(c, "#171E5E"); c.fill()
    # su
    vgrad(f, [(0, "#1B2B78"), (1, "#0C1450")], 470, 720)
    for i in range(14):
        w = 160 - i * 8; yy = 485 + i * 15
        ell(c, 880 + math.sin(t * 0.8 + i) * 14, yy, w * (0.45 + 0.1 * math.sin(t + i)), 3.5, "#FFF3C2", 0.14 + 0.04 * math.sin(t * 0.7 + i))
    # halkalar (yagmursiz, balik sicramasi)
    for i in range(3):
        q = (t * 0.22 + i * 0.33) % 1.0
        ell(c, 250 + i * 330, 620 + (i % 2) * 40, 12 + q * 120, 3 + q * 26, "#00000000", 0, "#9DB5FF", 2)
    # fenerler yukseliyor
    r = random.Random(7)
    for i in range(12):
        bx = 60 + r.random() * 1160; sp = 8 + r.random() * 10; ph = r.random() * 700
        y = 680 - ((t * sp + ph) % 640)
        lantern(c, bx + math.sin(t * 0.4 + i) * 20, y, 0.8 + (i % 3) * 0.2, t, ("#FFB347", "#FF8FA3", "#FFE680")[i % 3])
    # kamislar
    for i, rx in enumerate((40, 90, 150, 1130, 1190, 1240)):
        col(c, "#16613D"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        h = 200 + (i % 3) * 50
        c.new_path(); c.move_to(rx, 730); c.curve_to(rx + 14 * math.sin(t * 0.6 + i), 730 - h * 0.5, rx - 10, 730 - h * 0.8, rx + 20 * math.sin(t * 0.5 + i), 730 - h); c.stroke()
        ell(c, rx + 20 * math.sin(t * 0.5 + i), 730 - h - 10, 8, 26, "#6B4423")
    # kagit tekne
    bx = 560 + math.sin(t * 0.25) * 70; by = 600 + math.sin(t * 0.7) * 6
    c.save(); c.translate(bx, by); c.rotate(math.sin(t * 0.7) * 0.03)
    poly(c, [(-190, -40), (190, -40), (130, 40), (-130, 40)], "#FFFFFF", 1, "#C9CFF2", 4)
    poly(c, [(-190, -40), (-110, -40), (-50, -150), (-50, -40)], "#FFD9E6", 1, "#E8A3BC", 3)
    poly(c, [(190, -40), (110, -40), (50, -150), (50, -40)], "#D9E8FF", 1, "#9DBBE8", 3)
    c.restore()
    c.save(); c.translate(bx, by); c.rotate(math.sin(t * 0.7) * 0.03)
    bunny(f, -10, -28, 0.62, t, look=0, closed=(t > 40 or (t % 7) < 0.18), happy=True)
    c.restore()
    c.save(); c.translate(bx, by); c.rotate(math.sin(t * 0.7) * 0.03)
    ell(c, 105, -64, 36, 34, "#BFE3FF", 0.4, "#E4F2FF", 3); ell(c, 105, -56, 32, 24, "#2F6FD0", 0.35)
    fish(f, 105 + math.sin(t * 0.8) * 4, -62, 0.22, "#2F8CFF", t * 0.4)
    c.restore()
    ell(c, bx, 650, 230, 12, "#000000", 0.18)
    if t > 42:
        zzz(c, bx + 70, by - 180, t, 42, 50)
    title_card(c, t, 1.5, 7.0, "Kağıt Tekne", "Göl kıyısında rüya", 640, 100, 160, 80, 48)
    fade(f, t, dur)

# ================= 4) Karli gece ve kutup isiklari =================
def s_kar(f, t, dur, cues):
    c = f.c
    night_sky(f, t, seed=88, n=100, top="#050A2E", bot="#0F3B5E", y1=560)
    for k, (cc, y0_, ph) in enumerate((("#58F2B0", 150, 0.0), ("#7C8CFF", 210, 1.7), ("#B66CFF", 120, 3.1))):
        for rep in range(2):
            c.new_path(); c.move_to(0, y0_ + 140)
            for x in range(0, f.W + 30, 30):
                c.line_to(x, y0_ + 60 * math.sin(x * 0.006 + t * 0.12 + ph + rep) + 22 * math.sin(x * 0.016 - t * 0.2 + ph))
            c.line_to(f.W, y0_ + 300 + 40 * rep); c.line_to(0, y0_ + 300 + 40 * rep); c.close_path()
            g = cairo.LinearGradient(0, y0_ - 60, 0, y0_ + 300)
            g.add_color_stop_rgba(0, *rgb(cc), 0.0); g.add_color_stop_rgba(0.35, *rgb(cc), 0.34 - 0.1 * rep); g.add_color_stop_rgba(1, *rgb(cc), 0.0)
            c.set_source(g); c.fill()
    hill(f, 520, 16, 0.005, 1.0, "#CFE0F5"); hill(f, 590, 14, 0.008, 2.5, "#E6F0FC"); hill(f, 660, 10, 0.01, 4.0, "#F5FAFF")
    for i, px in enumerate((90, 210, 1090, 1220)):
        pine(c, px, 600 - (i % 2) * 20, 0.9 + (i % 2) * 0.15, "#2D6B58", snow=True)
    # evler
    for hx, hy, s in ((860, 560, 0.62), (1000, 590, 0.5)):
        house(c, hx, hy, s, "#D9A06B", "#F5F8FF", t)
        ell(c, hx, hy - 120 * s, 70 * s, 60 * s, "#FFD27A", 0.1)
    snowman(c, 250, 700, 1.0, t)
    bunny(f, 640, 700, 1.15, t, look=0, closed=(t > dur - 22 or (t % 6.9) < 0.18), happy=True)
    rrect(c, 592, 574, 96, 24, 10, "#E8283C"); rrect(c, 650, 584, 24, 60, 8, "#E8283C")
    # kar yagisi
    r = random.Random(9)
    for i in range(90):
        x = r.random() * f.W; sp = 20 + r.random() * 40; ph = r.random() * f.H; sz = 2 + r.random() * 4
        y = (t * sp + ph) % (f.H + 20) - 10
        ell(c, x + math.sin(t * 0.8 + i) * 14, y, sz, sz, "#FFFFFF", 0.85)
    if t > dur - 22:
        zzz(c, 720, 420, t, dur - 22, 52)
    title_card(c, t, 1.5, 7.0, "Karlı Gece", "Kutup ışıkları", 640, 100, 160, 80, 48)
    if t > dur - 14:
        title_card(c, t, dur - 14, dur - 2.5, "İyi geceler", "Tatlı rüyalar", 640, 360, 430, 96, 54)
    fade(f, t, dur, 1.8)

SC = [
    Scene([], s_oda, lead=0, tail=0, min_dur=100.0, name="oda", ambient=["rain"]),
    Scene([], s_orman, lead=0, tail=0, min_dur=95.0, name="orman", ambient=["rain", "crickets"]),
    Scene([], s_gol, lead=0, tail=0, min_dur=95.0, name="gol", ambient=["waves", "crickets"]),
    Scene([], s_kar, lead=0, tail=0, min_dur=100.0, name="kar", ambient=["wind"]),
]

EPISODES = [
    ("20261225_u6_yagmurlu_gece", SC, 1280, 720, 20261225 + 5),
]

def cover_gece(f):
    c = f.c
    night_sky(f, 2.0, seed=41, n=70, top="#0B1038", bot="#26346E", y1=700)
    cloud_c(c, 300, 300, 1.7, "#4B5694", 0.55); cloud_c(c, 980, 330, 1.5, "#3C4784", 0.55)
    moon(c, 1010, 450, 80, 0.5)
    hill(f, 580, 14, 0.006, 1.0, "#18224F")
    for i, px in enumerate(range(40, 1300, 150)):
        pine(c, px, 650, 1.0 + (i % 3) * 0.1, "#22357A")
    rrect(c, 300, 560, 330, 110, 24, "#8B5A2B", 1, "#5A3A1A", 4); ell(c, 465, 560, 165, 26, "#C58F55", 1, "#5A3A1A", 4)
    bunny(f, 465, 566, 1.25, 1.0, closed=True, happy=True)
    zzz(c, 600, 330, 7.0, 2.0, 70)
    owl(c, 900, 700, 1.5, 1.0)
    fireflies(f, 2.0, 12, 17, 380, 650)
    col(c, "#CFE6FF", 0.4); c.set_line_width(2)
    for i in range(70):
        x = (i * 211) % 1300; y = (i * 97) % 720
        c.new_path(); c.move_to(x, y); c.line_to(x + 5, y + 20); c.stroke()

COVERS = {"20261225_u6_yagmurlu_gece": cover_gece}
