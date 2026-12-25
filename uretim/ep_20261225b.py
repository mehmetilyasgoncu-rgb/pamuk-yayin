import sys, math, random; sys.path.insert(0, '/home/claude/scripts')
import kit
from kit import *
from ep_long import popk, RAINBOW
from ep_20261224d import duck, car

# 25 Aralik: 3 sarki Shorts (ozgun tekerleme-sarkilar): Dis fircalama, Banyo, Oyuncak toplama.
# Ritim: 100 BPM, her satir 1 olcu (4 vurus); gorsel kamera/ziplama vurusa gore atar; satir sozleri ritimle parlar.
BPM = 100
BEAT = 60.0 / BPM
kit.MUSIC_BPM = BPM
kit.MUSIC_MEL = 0.8
kit.RHYTHM = True
W_, H_ = 720, 1280

# ---------------- ortak: ritim, kamera, sozler ----------------
def pulse(t):
    p = (t % BEAT) / BEAT
    return math.exp(-p * 5.0)

def bounce(t):
    return abs(math.sin(math.pi * t / BEAT))

def cam_begin(f, t, amt=0.016):
    c = f.c; z = 1 + amt * pulse(t)
    c.save(); c.translate(f.W / 2, f.H * 0.55); c.scale(z, z); c.translate(-f.W / 2, -f.H * 0.55)

def cam_end(f):
    f.c.restore()

def bokeh(f, t, cols, n=14, seed=1, y0=0):
    c = f.c; r = random.Random(seed)
    for i in range(n):
        x = r.random() * f.W; sp = 12 + r.random() * 22; rad = 24 + r.random() * 56
        y = f.H * 1.1 - ((t * sp + r.random() * f.H) % (f.H * 1.2))
        if y > y0:
            ell(c, x + math.sin(t * 0.5 + i) * 22, y, rad, rad, cols[i % len(cols)], 0.10 + 0.10 * r.random())

def lyric(f, t, cues, lines, accent="#FF5C8A", y=1100, base="#3B3B6B"):
    c = f.c; act = -1
    for i, (c0, l) in enumerate(zip(cues, cues.lens)):
        if c0 - 0.1 <= t < c0 + l + 1.0:
            act = i
    if act < 0:
        return
    ln = lines[act]; words = ln.split()
    if len(ln) > 19:
        best, bk = 999, 1
        for k in range(1, len(words)):
            d = abs(len(" ".join(words[:k])) - len(" ".join(words[k:])))
            if d < best:
                best, bk = d, k
        rows = [words[:bk], words[bk:]]
    else:
        rows = [words]
    size = 52
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    total = sum(len(w) for w in words); c0 = cues[act]; l = cues.lens[act]
    p = clamp((t - c0) / max(0.4, l * 0.92))
    h = 78 * len(rows) + 40
    k_in = popk(t, c0 - 0.1, 0.3)
    rrect(c, 36, y - 66, 648, h, 40, "#FFFFFF", 0.93 * min(1, k_in * 2), accent, 6)
    cum = 0
    for ri, row in enumerate(rows):
        widths = [c.text_extents(w)[4] for w in row]; gap = size * 0.32
        tw = sum(widths) + gap * (len(row) - 1); x = 360 - tw / 2
        for wi, w in enumerate(row):
            start = cum / total; cum += len(w); end = cum / total
            done = p >= start; cur = start <= p < end
            yy = y + ri * 76 - (10 * math.sin(math.pi * clamp((p - start) / max(0.05, end - start))) if cur else 0)
            text(c, w, x, yy, size, accent if done else base, "#FFFFFF" if done else None, 5 if done else 0, align="l")
            x += widths[wi] + gap

def song_title(c, s1, t, size=70):
    k = popk(t, 0.05, 0.5)
    rainbow_text(c, s1, 360, 112, size * k, RAINBOW, "#FFFFFF", 9)

def song_scene(lines, draw, name, sfx=None):
    voice = tts_lines(lines)
    gaps = []
    for ln in lines:
        d = len(voice[ln]) / SR
        slot = math.ceil((d + 0.25) / (2 * BEAT)) * (2 * BEAT)
        gaps.append(slot - d)
    print(name, [round(len(voice[ln]) / SR, 2) for ln in lines])
    return Scene(lines, draw, gaps, lead=2 * BEAT, tail=4 * BEAT, sfx=sfx or [], name=name)

def paw(c, x, y, r=17):
    ell(c, x, y, r, r * 0.95, "#FFFFFF", 1, "#E3E3EE", 3)

# ---------------- ortak nesneler ----------------
def brush(c, x, y, ang, s=1.0, paste=0.0):
    """x,y = fircanin basi; sap +y yonunde (ang ile doner); elcik sapta"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -9, -4, 18, 150, 9, "#4FA8FF", 1, "#2C7FD6", 3)
    rrect(c, -15, -52, 30, 54, 9, "#FFFFFF", 1, "#C7D5E8", 3)
    for i in range(4):
        rrect(c, -12 + i * 8, -72, 6, 24, 3, "#7FD6FF", 1, "#4FA8FF", 1)
    if paste > 0.02:
        rrect(c, -14, -84 * paste - 4, 28, 14 * paste + 2, 7, "#FF5C8A", 1, "#FFFFFF", 2)
    paw(c, 0, 100, 19)
    c.restore()

def tooth(c, x, y, s=1.0, t=0.0, happy=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-60, -60); c.curve_to(-60, -112, -10, -104, 0, -84); c.curve_to(10, -104, 60, -112, 60, -60)
    c.curve_to(60, -10, 40, 10, 38, 60); c.curve_to(36, 104, 14, 104, 12, 60); c.curve_to(10, 30, -10, 30, -12, 60)
    c.curve_to(-14, 104, -36, 104, -38, 60); c.curve_to(-40, 10, -60, -10, -60, -60); c.close_path()
    g = cairo.LinearGradient(-50, -90, 50, 60)
    g.add_color_stop_rgb(0, *rgb("#FFFFFF")); g.add_color_stop_rgb(1, *rgb("#DCEBFF"))
    c.set_source(g); c.fill_preserve(); col(c, "#9FBEE0"); c.set_line_width(5); c.stroke()
    ell(c, -26, -64, 10, 16, "#FFFFFF", 0.9)
    for sx in (-1, 1):
        ell(c, sx * 20, -44, 7, 9, "#2B2B3A"); ell(c, sx * 20 + 2, -47, 2.4, 2.4, "#FFFFFF")
        ell(c, sx * 34, -26, 8, 5, "#FFB0C3", 0.8)
    col(c, "#2B2B3A"); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.arc(0, -32, 12, 0.3, math.pi - 0.3); c.stroke()
    c.restore()

def tube(c, x, y, squeeze, s=1.0):
    c.save(); c.translate(x, y); c.rotate(-0.5); c.scale(s, s)
    poly(c, [(-34, -70), (34, -70), (28, 90 - 30 * squeeze), (-28, 90 - 30 * squeeze)], "#FF5C8A", 1, "#D9356A", 4)
    rrect(c, -28, 90 - 30 * squeeze, 56, 26, 8, "#FFFFFF", 1, "#D9D9E8", 3)
    rrect(c, -22, -102, 44, 36, 8, "#FFFFFF", 1, "#D9D9E8", 3)
    text(c, "DİŞ", 0, 20, 26, "#FFFFFF")
    c.restore()

def cup_water(c, x, y, s=1.0, fill=0.7):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-40, -90), (40, -90), (30, 0), (-30, 0)], "#BFE3FF", 0.3, "#FFFFFF", 4)
    poly(c, [(-40 + 6 * (1 - fill) * 0, -90 + 90 * (1 - fill)), (40, -90 + 90 * (1 - fill)), (30, 0), (-30, 0)], "#6CB6FF", 0.55)
    c.restore()

def mirror(c, x, y, r, t):
    ell(c, x, y, r + 14, r + 14, "#C9D3E8", 1, "#9FAECB", 4)
    ell(c, x, y, r, r, "#DDF3FF", 0.9, "#FFFFFF", 4)
    col(c, "#FFFFFF", 0.7); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(x - r * 0.6, y - r * 0.3); c.line_to(x - r * 0.2, y - r * 0.7); c.stroke()
    c.set_line_width(7); c.new_path(); c.move_to(x - r * 0.72, y - r * 0.05); c.line_to(x - r * 0.62, y - r * 0.15); c.stroke()

def tiles(f, a, b, gap=90):
    c = f.c
    vgrad(f, [(0, a), (1, b)])
    col(c, "#FFFFFF", 0.35); c.set_line_width(3)
    for x in range(0, f.W + gap, gap):
        c.new_path(); c.move_to(x, 0); c.line_to(x, f.H); c.stroke()
    for y in range(0, f.H + gap, gap):
        c.new_path(); c.move_to(0, y); c.line_to(f.W, y); c.stroke()

def foam(c, x, y, s, t, n=7, seed=1):
    r = random.Random(seed)
    for i in range(n):
        rr = (14 + r.random() * 20) * s
        ell(c, x + (r.random() - 0.5) * 90 * s + math.sin(t * 2 + i) * 2, y + (r.random() - 0.5) * 40 * s, rr, rr, "#FFFFFF", 1, "#BFE3FF", 2)
        ell(c, x + (r.random() - 0.5) * 90 * s - rr * 0.3, y - rr * 0.3, rr * 0.22, rr * 0.22, "#FFFFFF", 0.9)

# ============================================================
# SARKI 1: Dis fircalama
# ============================================================
L1 = ["Fırçamı aldım, macunu sıktım!", "Aşağı yukarı, aşağı yukarı!", "Dönüp dönüp, ön dişlere!", "Arka dişlere köpük köpük!", "Çalkala, çalkala, tükür!", "Dişlerim parlıyor, ışıl ışıl!"]

def dis_draw(f, t, dur, cues):
    c = f.c
    tiles(f, "#D5F5EE", "#B9E8DE")
    bokeh(f, t, ["#FFFFFF", "#9FE8D8", "#FFE680"], 12, 3)
    cam_begin(f, t)
    mirror(c, 360, 380, 150, t)
    act = -1
    for i in range(6):
        if cues[i] - 0.05 <= t: act = i
    if act >= 5:
        k = popk(t, cues[5], 0.5)
        if k > 0.03:
            tooth(c, 360, 395, 1.1 * k, t)
        sparkles(f, t, 360, 380, 200, 10, "#FFE066", 16, seed=5)
    # raf, bardak, tup
    rrect(c, 40, 940, 640, 28, 10, "#FFFFFF", 1, "#BFD3DF", 3)
    if act != 4:
        cup_water(c, 590, 940, 0.9, 0.7)
    mx, my = 360, 757
    hop = bounce(t) * 12
    mo = mouth(t, cues) if act != 3 else 0.7 + 0.2 * math.sin(t * 20)
    bunny(f, 360, 985 - 0, 1.45, t, hop=hop, wave=0, mouth=mo, look=0, happy=True)
    p_i = 0.0
    if act >= 0:
        p_i = clamp((t - cues[act]) / max(0.4, cues.lens[act]))
    if act == 0:
        tq = tube(c, 585, 850, clamp(p_i * 1.4), 1.0)
        ang = -1.0; bx, by = lerp(500, 470, ease_io(p_i)), lerp(760, 840, ease_io(p_i))
        brush(c, bx, by, -0.9, 0.9, paste=clamp(p_i * 2.0))
    elif act == 1:
        brush(c, mx + 16, my + math.sin(t * math.pi / BEAT * 2) * 26, -1.05, 0.95, paste=1.0)
        text(c, "↑↓", 560, 700, 70, "#2C7FD6", "#FFFFFF", 7)
    elif act == 2:
        a = t * math.pi / BEAT
        brush(c, mx - 16 + math.cos(a) * 24, my + math.sin(a) * 24, -1.05, 0.95, paste=1.0)
        text(c, "↻", 560, 700, 80, "#2C7FD6", "#FFFFFF", 7)
    elif act == 3:
        brush(c, mx + 40 + math.sin(t * 14) * 10, my + 6, -1.2, 0.95, paste=1.0)
        n = int(3 + 9 * clamp(p_i))
        r = random.Random(4)
        for i in range(n):
            fx = mx + (r.random() - 0.5) * 120; fy = my + 20 + r.random() * 50 + math.sin(t * 3 + i) * 3
            rr = 11 + r.random() * 14
            ell(c, fx, fy, rr, rr, "#FFFFFF", 1, "#BFE3FF", 2)
    elif act == 4:
        q = ease_io(clamp(p_i * 1.6))
        cup_water(c, lerp(590, 470, q), lerp(940, 840, q) - 30 * q, 0.9 + 0.2 * q, 0.7 - 0.25 * q)
        for i in range(6):
            tt = (t * 2.4 + i * 0.17) % 1.0
            ell(c, 470 + 55 * tt * (1 if i % 2 else -0.4), 760 + 100 * tt * tt - 70 * tt, 6, 8, "#6CB6FF", 1 - tt)
    cam_end(f)
    song_title(c, "Diş Fırçalama", t, 74)
    lyric(f, t, cues, L1, "#2C9CD6")

S1 = song_scene(L1, dis_draw, "s11_dis", sfx=[(0, "pop"), (3, "pop"), (5, "ding")])

# ============================================================
# SARKI 2: Banyo
# ============================================================
L2 = ["Su ısındı, köpük geldi!", "Ellerimi yıkarım, şapır şapır!", "Kollarımı yıkarım, kıkır kıkır!", "Ördek de yüzüyor, vak vak vak!", "Duş zamanı, şırıl şırıl!", "Havluya sarıldım, tertemiz oldum!"]

def banyo_draw(f, t, dur, cues):
    c = f.c
    tiles(f, "#CFE9FF", "#B2D8F7", 100)
    bokeh(f, t, ["#FFFFFF", "#8EC8FF", "#FFD6E8"], 14, 7)
    cam_begin(f, t)
    act = -1
    for i in range(6):
        if cues[i] - 0.05 <= t: act = i
    p_i = clamp((t - cues[act]) / max(0.4, cues.lens[act])) if act >= 0 else 0
    # dus
    col(c, "#9AA7BD"); c.set_line_width(14); c.new_path(); c.move_to(560, 140); c.line_to(560, 250); c.line_to(430, 250); c.stroke()
    ell(c, 420, 262, 62, 22, "#C9D3E8", 1, "#9AA7BD", 4)
    if act == 4:
        r = random.Random(8)
        for i in range(34):
            q = (t * 1.6 + r.random()) % 1.0
            xx = 420 + (r.random() - 0.5) * 120 * (0.6 + q); yy = 280 + q * 520
            raindrop(c, xx, yy, 0.5, "#6CB6FF", 0.9 - 0.4 * q)
    # kuvet
    ell(c, 360, 1030, 320, 26, "#000000", 0.14)
    bunny_y = 1010 - bounce(t) * 8
    bunny(f, 360, bunny_y, 1.85, t, hop=0, wave=1 if act in (1, 2) else 0, mouth=mouth(t, cues), look=0, happy=True)
    if act == 5:
        rrect(c, 228, 640, 264, 230, 50, "#FFC9D9", 1, "#E58AA8", 4)
        for i in range(6):
            rrect(c, 246 + i * 42, 640, 16, 230, 5, "#FFFFFF", 0.4)
    rrect(c, 40, 890, 640, 140, 50, "#FFFFFF", 1, "#BFD3DF", 5)
    rrect(c, 40, 868, 640, 44, 22, "#F2F8FF", 1, "#BFD3DF", 5)
    for dx in (-250, 250):
        ell(c, 360 + dx, 1045, 36, 20, "#C9A24A", 1, "#A47F2E", 3)
    # kopukler
    nf = 4 if act < 0 else 4 + (6 if act >= 0 else 0)
    for sx_, sy_, sd in ((130, 868, 1), (590, 866, 2), (240, 862, 3), (480, 862, 4)):
        foam(c, sx_, sy_, 1.4, t, 6, sd)
    if act == 0:
        for i in range(int(14 * p_i)):
            r = random.Random(30 + i)
            q = (t * 0.7 + r.random()) % 1.0
            ell(c, 120 + r.random() * 480, 840 - q * 160, 9 + r.random() * 12, 9 + r.random() * 12, "#FFFFFF", 0.8 * (1 - q), "#8EC8FF", 2)
    # el ve kol sicramasi
    if act in (1, 2):
        for i in range(8):
            q = (t * 2.2 + i * 0.13) % 1.0
            ell(c, 360 + (i - 3.5) * 46, 840 - 90 * math.sin(q * math.pi), 6, 8, "#6CB6FF", 1 - q)
    # ordek
    dx = 540 + math.sin(t * 1.3) * 28; dy = 890 + math.sin(t * 2.6) * 6
    duck(c, dx, dy, 0.55, t, 0.9 if (act == 3 and bounce(t * 2) > 0.5) else 0.0)
    if act == 3:
        text(c, "vak!", dx - 10, dy - 130 - 20 * bounce(t), 50 * (0.8 + 0.3 * pulse(t)), "#F08A1C", "#FFFFFF", 6)
    if act == 5:
        sparkles(f, t, 360, 700, 280, 12, "#FFE066", 18, seed=12)
    cam_end(f)
    song_title(c, "Banyo Şarkısı", t, 74)
    lyric(f, t, cues, L2, "#3B82F6")

S2 = song_scene(L2, banyo_draw, "s12_banyo", sfx=[(0, "pop"), (3, "boing"), (5, "ding")])

# ============================================================
# SARKI 3: Oyuncak toplama
# ============================================================
L3 = ["Oyun bitti, toplama vakti!", "Topu al, kutuya at!", "Küpleri diz, kutuya koy!", "Arabayı sür, kutuya park et!", "Ördeği de unutma, hop!", "Oda tertemiz, aferin bana!"]

def toy_ball(c, x, y, r, t=0):
    ell(c, x, y + r * 0.9, r * 0.9, r * 0.18, "#000000", 0.14)
    ell(c, x, y, r, r, "#FF5C7A", 1, "#00000022", 3)
    c.save(); c.translate(x, y); c.rotate(t * 3)
    col(c, "#FFFFFF"); c.set_line_width(r * 0.22); c.new_path(); c.arc(0, 0, r * 0.62, 0.3, 1.5); c.stroke(); c.new_path(); c.arc(0, 0, r * 0.62, 3.4, 4.6); c.stroke()
    c.restore()
    ell(c, x - r * 0.35, y - r * 0.38, r * 0.2, r * 0.13, "#FFFFFF", 0.55)

def toy_block(c, x, y, s, color, letter):
    rrect(c, x - 36 * s, y - 72 * s, 72 * s, 72 * s, 10 * s, color, 1, "#00000026", 3)
    rrect(c, x - 36 * s, y - 72 * s, 72 * s, 16 * s, 8 * s, "#FFFFFF", 0.3)
    text(c, letter, x, y - 20 * s, 44 * s, "#FFFFFF", "#00000033", 3)

def toybox(c, x, y, w=260, h=190, front=True):
    if not front:
        rrect(c, x - w / 2, y - h, w, h, 18, "#7A4E26")
        return
    rrect(c, x - w / 2, y - h * 0.62, w, h * 0.62, 18, "#FF8A3D", 1, "#C9601A", 5)
    rrect(c, x - w / 2 - 10, y - h * 0.62 - 6, w + 20, 30, 12, "#FFB36B", 1, "#C9601A", 4)
    star(c, x, y - h * 0.3, 28, "#FFE066", 0, "#E0A800", 3)

def arc_path(p0, p1, q, hgt):
    x = lerp(p0[0], p1[0], q); y = lerp(p0[1], p1[1], q) - hgt * math.sin(math.pi * q)
    return x, y

def oyun_draw(f, t, dur, cues):
    c = f.c
    FL = 800
    vgrad(f, [(0, "#FFF1D6"), (1, "#FFDFB4")], 0, FL + 20)
    for i in range(9):
        rrect(c, i * 90 - 10, 0, 44, FL + 20, 0, "#FFFFFF", 0.22)
    rrect(c, 0, FL, f.W, f.H - FL, 0, "#D9A66B")
    col(c, "#B5834A", 0.6); c.set_line_width(3)
    for k in range(6):
        c.new_path(); c.move_to(0, FL + k * 60); c.line_to(f.W, FL + k * 60); c.stroke()
    # duvar susleri: bayrakcik, gokkusagi posteri, raf
    col(c, "#8D6A3A"); c.set_line_width(4); c.new_path(); c.move_to(0, 190); c.curve_to(240, 250, 480, 250, 720, 190); c.stroke()
    for i in range(10):
        q = (i + 0.5) / 10; fx = 720 * q; fy = 190 + 60 * math.sin(math.pi * q) * 0.98 + 2
        poly(c, [(fx - 22, fy), (fx + 22, fy), (fx, fy + 52 + 4 * math.sin(t * 2 + i))], RAINBOW[i % 6], 1, "#00000018", 2)
    rrect(c, 190, 300, 340, 270, 24, "#FFFFFF", 1, "#E6C8A0", 8)
    for k, cc in enumerate(RAINBOW):
        c.new_path(); c.arc(360, 520, 140 - k * 18, math.pi, 2 * math.pi); col(c, cc); c.set_line_width(18); c.stroke()
    cloud(c, 250, 525, 0.6); cloud(c, 470, 525, 0.6)
    rrect(c, 40, 640, 640, 22, 8, "#B27A43", 1, "#7A4E26", 3)
    ell(c, 120, 618, 48, 44, "#BFE3FF", 0.45, "#E4F2FF", 4); fish(f, 120 + math.sin(t) * 6, 616, 0.22, "#2F8CFF", t)
    for i, cc in enumerate(("#FF8FA3", "#FFE066", "#9ED0FF")):
        rrect(c, 470 + i * 56, 600, 44, 40, 8, cc, 1, "#00000022", 2)
    bokeh(f, t, ["#FFFFFF", "#FFE080", "#FFB0C8"], 8, 13, 700)
    cam_begin(f, t)
    act = -1
    for i in range(6):
        if cues[i] - 0.05 <= t: act = i
    bx, by = 140, 1010
    toybox(c, bx, by, 270, 230, front=False)
    items = [
        (1, (300, 1012), lambda x, y: toy_ball(c, x, y - 46, 46, t)),
        (2, (362, 1016), lambda x, y: (toy_block(c, x, y, 0.95, "#3B82F6", "A"), toy_block(c, x + 64, y, 0.85, "#2EAD4B", "B"), toy_block(c, x + 30, y - 68, 0.85, "#FFC93C", "C"))),
        (3, (415, 905), lambda x, y: car(c, x, y, 0.42, t, "#E8283C", 0.0)),
        (4, (255, 905), lambda x, y: duck(c, x, y, 0.55, t, 0.0)),
    ]
    for idx, p0, fn in items:
        cs = cues[idx]
        q = clamp((t - cs) / 1.0)
        if t < cs:
            fn(*p0)
        elif q < 1.0:
            x, y = arc_path(p0, (bx, by - 170), ease_io(q), 300)
            fn(x, y)
    toybox(c, bx, by, 270, 230, front=True)
    if act >= 5:
        sparkles(f, t, 360, 760, 320, 14, "#FFE066", 18, seed=14)
        sparkles(f, t, bx, by - 150, 150, 8, "#FFFFFF", 14, seed=15)
    hop = bounce(t) * (46 if act >= 5 else 14)
    wv = 1 if act in (0, 5) else 0
    bunny(f, 580, 1030, 1.4, t, hop=hop, wave=wv, mouth=mouth(t, cues), look=-12, happy=True)
    cam_end(f)
    song_title(c, "Toplama Şarkısı", t, 70)
    lyric(f, t, cues, L3, "#E8731A")

S3 = song_scene(L3, oyun_draw, "s13_oyun", sfx=[(1, "boing"), (2, "pop"), (3, "boing"), (4, "boing"), (5, "ding")])

EPISODES = [
    ("20261225_s11_dis", [S1], W_, H_, 20261225 + 11),
    ("20261225_s12_banyo", [S2], W_, H_, 20261225 + 12),
    ("20261225_s13_oyuncak", [S3], W_, H_, 20261225 + 13),
]
