"""27 Aralik - uzun video 6: Zit Anlamlar 2 (sicak-soguk, acik-kapali, dolu-bos, islak-kuru) - bolunmus ekran, perde, tahterevalli."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
from obj_zit import *

def ov_text(c, s, x, y, size, color, k=1.0):
    c.save(); c.identity_matrix(); plate_text(c, s, x, y, size, color, k); c.restore()

def banner(c, x, a, b, ca, cb, i, y=92):
    """'A <-> B' basligi (cumle i'de acilir)"""
    k = pop(x.t, x.at(i) + 0.1, 0.45)
    if k < 0.03: return
    c.save(); c.identity_matrix(); c.translate(W / 2, y); c.scale(k, k)
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(56)
    wa = c.text_extents(a)[4]; wb = c.text_extents(b)[4]; tot = wa + wb + 150
    rrect(c, -tot / 2 - 30, -62, tot + 60, 92, 46, "#FFFFFF", 1, "#7A55C8", 6)
    text(c, a, -tot / 2 + wa / 2, 0, 56, ca); text(c, "↔", 0, -2, 56, "#7A55C8"); text(c, b, tot / 2 - wb / 2, 0, 56, cb)
    c.restore()

# ------------------------------------------------------------ 0) acilis
s0 = title_scene("Zıt Anlamlar 2", "Pamuk ve Maviş",
                 ["Merhaba! Ben Pamuk.", "Bugün zıt anlamlı kelimeleri öğreneceğiz.", "Haydi, birlikte bakalım!"], "sabah", "#7A55C8")

# ------------------------------------------------------------ 1) tanitim
def it_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#E4F3FF"), (1, "#FFF0DC")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(14)
    for i in range(28):
        r_ = 8 + rng.random() * 22
        ell(cc, rng.random() * W, rng.random() * 600, r_, r_, ("#FFFFFF", "#FFD9EC", "#D6E8FF", "#FFF2B8")[i % 4], .55)
    lin(cc, 0, 620, 0, H, [(0, "#CFE4F7"), (1, "#A9C9EA")]); cc.rectangle(0, 620, W, 100); cc.fill()
    rrect(cc, 0, 612, W, 12, 6, "#EAF4FF")
L1 = ["Zıt anlam, bir şeyin tam tersi demektir.", "Bugün dört zıt anlamlı çift öğreneceğiz.", "Sıcak ve soğuk, açık ve kapalı, dolu ve boş, ıslak ve kuru."]
def f1(x):
    c, t = x.c, x.t
    layer(c, "z27_it_bg", it_bg)
    plate_text(c, "Zıt Anlamlar", W / 2, 96, 70, "#7A55C8", pop(t, 0.3))
    for i, (a, b) in enumerate(PAIRS):
        x0 = 98 + i * 278; y0 = 190; w, h = 250, 250
        kc = pop(t, 0.7 + 0.12 * i, 0.5)
        ks = pop(t, x.at(2) + x.cues.lens[2] * (0.02 + 0.26 * i), 0.5)
        if kc < 0.03: continue
        cx, cy = x0 + w / 2, y0 + h / 2 + 5 * math.sin(t * 2 + i)
        c.save(); c.translate(cx, cy); c.scale(kc, kc); c.translate(-cx, -cy)
        rrect(c, x0 + 6, cy - h / 2 + 10, w, h, 30, "#000000", 0.14)
        rrect(c, x0, cy - h / 2, w, h, 30, "#FFF8E8", 1, ICON[a][1] if ks > 0.03 else "#CFC6E8", 7)
        if ks > 0.03:
            c.save(); rrect(c, x0 + 4, cy - h / 2 + 4, w / 2 - 4, h - 8, 26, mixc(ICON[a][1], "#FFFFFF", 0.82)); rrect(c, x0 + w / 2, cy - h / 2 + 4, w / 2 - 4, h - 8, 26, mixc(ICON[b][1], "#FFFFFF", 0.82)); c.restore()
            c.save(); c.translate(cx, cy); c.scale(ks, ks); c.translate(-cx, -cy)
            ICON[a][2](c, x0 + w * 0.25, cy - 6, 44, t); ICON[b][2](c, x0 + w * 0.75, cy - 6, 44, t)
            text(c, ICON[a][0], x0 + w * 0.25, cy + 88, 25, ICON[a][1]); text(c, ICON[b][0], x0 + w * 0.75, cy + 88, 25, ICON[b][1])
            c.restore()
            rrect(c, cx - 3, cy - h / 2 + 12, 6, h - 24, 3, "#FFFFFF")
        else:
            text(c, "?", cx, cy + 36, 110 * kc, "#CFC6E8")
        c.restore()
    lift, sq = hop(t, x.at(2) + 0.3, 40, 0.5, 2)
    pamuk(c, 90, 705, 0.72, t, "happy", "wave" if t < x.at(1) else "up" if t > x.at(2) else "down", x.m, lift, sq)
    tospik(c, 1180, 705, 0.72, t, 0, flip=True)
s1 = scene(L1, f1, gaps=[0.7, 0.8, 0.5], tail=1.6, sfx=[(2, "chime")], wipe="#8FD1FF")

# ------------------------------------------------------------ 2) sicak - soguk (perde ile bolunmus)
def warm_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFD59A"), (1, "#FF9E6B")]); cc.rectangle(0, 0, 640, H); cc.fill()
    lin(cc, 0, 580, 0, H, [(0, "#E8B070"), (1, "#C98A4E")]); cc.rectangle(0, 580, 640, H - 580); cc.fill()
    rrect(cc, 0, 566, 640, 16, 0, "#FFF0D0", 0.9)
def cold_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#CFEAFF"), (1, "#7FB9F0")]); cc.rectangle(640, 0, 640, H); cc.fill()
    lin(cc, 0, 580, 0, H, [(0, "#FFFFFF"), (1, "#D5E6F8")]); cc.rectangle(640, 580, 640, H - 580); cc.fill()
    ell(cc, 900, 580, 260, 26, "#FFFFFF"); ell(cc, 1150, 585, 200, 22, "#F2F8FF")
L2 = ["Bu çay çok sıcak! Ona dokunmayalım.", "Ama bu dondurma çok soğuk! Brr!", "Sıcak ve soğuk birbirinin zıddıdır.", "Yazın terleriz, kışın üşürüz."]
def f2(x):
    c, t = x.c, x.t
    layer(c, "z27_warm", warm_bg); layer(c, "z27_cold", cold_bg)
    kit.sun(c, 110, 130, 46, t)
    rrect(c, 40, 520, 320, 24, 10, "#C98F54", 1, "#8A5A2B", 4); rrect(c, 80, 544, 24, 80, 6, "#A8713A"); rrect(c, 296, 544, 24, 80, 6, "#A8713A")
    ic_sicak(c, 200, 428, 100, t)
    c.save(); c.rectangle(640, 0, 640, H); c.clip()
    for i in range(22):
        u = (t * (0.07 + (i % 5) * 0.02) + i * 0.137) % 1
        kit.snowflake(c, 660 + (i * 97) % 600 + 14 * math.sin(t * 1.5 + i), -20 + u * 620, 8 + (i % 4) * 3, t + i, "#FFFFFF")
    c.restore()
    kit.snowman(c, 1215, 650, 0.72, t)
    cy = 420 + 8 * math.sin(t * 2); ic_soguk(c, 820, cy, 112, t)
    sl = ease_io(seg(t, x.at(1) - 0.3, x.at(1) + 1.0))
    if sl < 0.995: curtain_panel(c, 640 + sl * 700, 1290, t)
    ov_text(c, "SICAK", 320, 84, 60, "#E8553D", pop(t, 0.3))
    ov_text(c, "SOĞUK", 960, 84, 60, "#2E9BFF", pop(t, x.at(1) + 0.9))
    w0, w1 = x.at(1) + 0.1, x.at(1) + 1.9
    u = ease_io(seg(t, w0, w1)); px = lerp(480, 1000, u); moving = 0 < seg(t, w0, w1) < 1
    cold = px > 760
    pamuk(c, px, 690, 0.95, t, "happy", "point_l" if (t < x.at(1) and x.at(0) < t) else "down", x.m, walk=t * 9 if moving else None,
          tilt=0.04 * math.sin(t * 26) if (cold and not moving) else 0.0, scarf="#E8283C" if cold else None)
    if not cold and x.at(2) > t:
        for i in range(2): kit.raindrop(c, px + 72 + 6 * i, 690 - 0.95 * 200 - 6 + ((t * 40 + i * 20) % 40), 0.55, "#6FC0FF", 0.9)
    banner(c, x, "Sıcak", "Soğuk", "#E8553D", "#2E9BFF", 2, 175)
s2 = scene(L2, f2, gaps=[0.8, 1.0, 0.9, 0.5], tail=1.8, sfx=[(0, "pop"), (1, "boing"), (2, "chime")], wipe="#FF9E6B")

# ------------------------------------------------------------ 3) acik - kapali (kapi + sandik)
def r_bg(cc):
    lin(cc, 0, 0, 0, 600, [(0, "#E6F7D9"), (1, "#CFEFC2")]); cc.rectangle(0, 0, W, 600); cc.fill()
    lin(cc, 0, 600, 0, H, [(0, "#C99562"), (1, "#9C6A3A")]); cc.rectangle(0, 600, W, H - 600); cc.fill()
    rrect(cc, 0, 588, W, 18, 0, "#FFFFFF", 0.9)
    col(cc, "#7C522B", 0.4); cc.set_line_width(3)
    for px in range(0, W + 140, 140): cc.move_to(px, 606); cc.line_to(px - 50, H)
    cc.stroke()
    ell(cc, 930, 650, 190, 24, "#FFFFFF", 0.2)
L3 = ["Bu kapı kapalı. Tak tak tak! Kapıyı çalalım.", "Şimdi kapıyı açıyoruz. Bak, kapı açık!", "Açık ve kapalı birbirinin zıddıdır.", "Sandık da önce kapalıydı, şimdi açık!"]
DXL, DYL, DWL, DHL = 200, 160, 240, 430
def state_label(c, t, t_change, a_txt, b_txt, ca, cb, cx, cy):
    changed = t >= t_change
    ov_text(c, b_txt if changed else a_txt, cx, cy, 44, cb if changed else ca, pop(t, t_change if changed else 0.4))
def f3(x):
    c, t = x.c, x.t
    layer(c, "z27_r", r_bg)
    t_open = x.at(1) + 0.3
    ang = 1.2 * ease_io(seg(t, t_open, t_open + 1.1))
    knock = [x.at(0) + 1.7 + 0.55 * i for i in range(3)]
    shake = sum(3.5 * math.sin((t - k) * 40) * math.exp(-(t - k) * 9) for k in knock if t >= k) if t < t_open else 0
    c.save(); c.translate(shake, 0); door_leaf(c, DXL, DYL, DWL, DHL, ang); c.restore()
    if t > t_open + 0.5:
        tk = pop(t, t_open + 0.5, 0.5)
        c.save(); c.translate(DXL + 150, DYL + DHL - 4); c.scale(tk, tk); tospik(c, 0, 0, 0.5, t, 0.0, "happy"); c.restore()
    t_chest = x.at(3) + 0.4
    uc = ease_io(seg(t, t_chest, t_chest + 0.9))
    chest(c, 940, 590, uc, t, 1.25)
    state_label(c, t, t_open + 0.4, "KAPALI", "AÇIK", "#9B5DE5", "#2EC27E", 320, 660)
    state_label(c, t, t_chest + 0.3, "KAPALI", "AÇIK", "#9B5DE5", "#2EC27E", 940, 660)
    k_hop = max(0, 1 if any(k <= t < k + 0.3 for k in knock) else 0)
    lift = 18 * max([math.sin((t - k) / 0.3 * math.pi) for k in knock if 0 <= t - k < 0.3] or [0])
    pamuk(c, 620, 680, 0.88, t, "happy", "point_l" if t < t_open else ("up" if t > t_chest else "down"), x.m, lift, 0, look=(-5, 0) if t < t_chest else (5, 0))
    banner(c, x, "Açık", "Kapalı", "#2EC27E", "#9B5DE5", 2, 92)
s3 = scene(L3, f3, gaps=[0.8, 0.9, 0.9, 0.5], tail=1.8, sfx=[(0, "pop"), (1, "ding"), (2, "chime"), (3, "boing")], wipe="#B792F0")

# ------------------------------------------------------------ 4) dolu - bos (bardak + sepet)
def k_bg(cc):
    lin(cc, 0, 0, 0, 500, [(0, "#FFF3D6"), (1, "#FFE3B0")]); cc.rectangle(0, 0, W, 500); cc.fill()
    rng = random.Random(6)
    for i in range(20):
        ell(cc, rng.random() * W, rng.random() * 480, 14, 14, "#FFFFFF", 0.4)
    rrect(cc, 0, 500, W, 30, 0, "#C98F54", 1, "#8A5A2B", 4)
    lin(cc, 0, 530, 0, H, [(0, "#E8C9A0"), (1, "#C9A070")]); cc.rectangle(0, 530, W, H - 530); cc.fill()
    col(cc, "#B88E5C", 0.5); cc.set_line_width(4)
    for px in range(0, W + 1, 160): cc.move_to(px, 530); cc.line_to(px, H)
    cc.stroke()
L4 = ["Bu bardak dolu. İçinde portakal suyu var.", "Pamuk suyu içti. Şimdi bardak boş!", "Dolu ve boş birbirinin zıddıdır.", "Sepet de önce doluydu. Şimdi boş!"]
APPLES = [(-70, -92, 0), (-25, -98, 1), (25, -92, 2), (70, -98, 3), (-45, -122, 4), (45, -122, 5)]
def f4(x):
    c, t = x.c, x.t
    layer(c, "z27_k", k_bg)
    drink0, drink1 = x.at(1) + 0.3, x.at(1) + 2.3
    fill = 1.0 - ease_io(seg(t, drink0, drink1))
    kit.juice_glass(c, 260, 500, 2.3, fill, "#FF9F1C", t)
    sb = 1.5
    kit.basket_back(c, 1000, 520, sb)
    eat0 = x.at(3) + 0.3
    flying = []
    for dx, dy, i in APPLES:
        ti = eat0 + 0.35 * i; u = seg(t, ti, ti + 0.9)
        if u <= 0:
            kit.apple(c, 1000 + dx * sb, 520 + dy * sb + 6, 0.38 * sb, ("#E8283C", "#F5C400", "#7ED321")[i % 3], t)
        elif u < 1:
            flying.append((u, dx, dy, i))
    kit.basket_front(c, 1000, 520, sb)
    eating = drink0 < t < drink1
    pamuk(c, 620, 690, 0.95, t, "happy", "down", (0.35 + 0.3 * math.sin(t * 14)) if eating else x.m, look=(-6, 0) if eating else (0, 0), tilt=-0.04 if eating else 0.0)
    for u, dx, dy, i in flying:
        px_, py_ = fly(u, (1000 + dx * sb, 520 + dy * sb), (640, 540), 160)
        kit.apple(c, px_, py_, 0.38 * sb * (1 - 0.7 * u), ("#E8283C", "#F5C400", "#7ED321")[i % 3], t)
    empty_t = eat0 + 0.35 * 5 + 0.9
    state_label(c, t, drink1, "DOLU", "BOŞ", "#FF9F1C", "#7A8CA8", 260, 640)
    state_label(c, t, empty_t, "DOLU", "BOŞ", "#FF9F1C", "#7A8CA8", 1000, 640)
    banner(c, x, "Dolu", "Boş", "#FF9F1C", "#7A8CA8", 2, 92)
s4 = scene(L4, f4, gaps=[0.9, 0.9, 0.9, 0.5], tail=2.2, sfx=[(0, "pop"), (1, "boing"), (2, "chime"), (3, "pop")], wipe="#FF9F1C")

# ------------------------------------------------------------ 5) islak - kuru (yagmur perdesi cekilir)
ITEMS = [(shirt, 170, "#E8283C"), (pants, 330, "#2E8BFF"), (sock, 470, "#F5C400"), (shirt, 850, "#2EC27E"), (pants, 990, "#FF8A3D"), (sock, 1130, "#FF8FB1")]
LINE_Y = 262
def sun_bg(cc):
    lin(cc, 0, 0, 0, 560, [(0, "#6FC3FF"), (1, "#DFF4FF")]); cc.rectangle(0, 0, W, 560); cc.fill()
    ell(cc, 300, 640, 640, 150, "#8FDD6E"); ell(cc, 1000, 660, 600, 140, "#6FCF52")
    lin(cc, 0, 600, 0, H, [(0, "#78D25A"), (1, "#4FB54B")]); cc.rectangle(0, 610, W, H - 610); cc.fill()
    for px in (60, 1220): rrect(cc, px - 8, 230, 16, 400, 5, "#8A5A2B", 1, "#5A3A1A", 3)
    col(cc, "#C9B07A"); cc.set_line_width(4); cc.move_to(60, LINE_Y - 4); cc.curve_to(400, LINE_Y + 10, 880, LINE_Y + 10, 1220, LINE_Y - 4); cc.stroke()
def rain_bg(cc, xd, t):
    c = cc; c.save(); c.rectangle(0, 0, max(0, xd), H); c.clip()
    lin(c, 0, 0, 0, H, [(0, "#7B8AA3"), (1, "#B8C4D6")]); c.rectangle(0, 0, W, H); c.fill()
    for i in range(6): kit.cloud_c(c, 100 + i * 230 + 10 * math.sin(t + i), 80 + (i % 2) * 50, 1.2, "#5E6B84", 0.95)
    ell(c, 300, 640, 640, 150, "#6E8F6A"); ell(c, 1000, 660, 600, 140, "#5E8460")
    lin(c, 0, 610, 0, H, [(0, "#5F8E5B"), (1, "#3F6E44")]); c.rectangle(0, 610, W, H - 610); c.fill()
    for px in (60, 1220): rrect(c, px - 8, 230, 16, 400, 5, "#6A4A2A", 1, "#4A3220", 3)
    col(c, "#9E8F6A"); c.set_line_width(4); c.move_to(60, LINE_Y - 4); c.curve_to(400, LINE_Y + 10, 880, LINE_Y + 10, 1220, LINE_Y - 4); c.stroke()
    for i in range(90):
        u = (t * 1.6 + i * 0.173) % 1; rx = (i * 83) % (W + 80) - 20; ry = u * (H + 60) - 30
        col(c, "#BFE0FF", 0.7); c.set_line_width(3); c.new_path(); c.move_to(rx, ry); c.line_to(rx - 8, ry + 26); c.stroke()
    c.restore()
L5 = ["Yağmur yağıyor! Çamaşırlar ıslak oldu.", "Sonra güneş çıktı. Çamaşırlar kurudu!", "Islak ve kuru birbirinin zıddıdır.", "Islak çamaşır damlar. Kuru çamaşır yumuşak ve sıcaktır."]
def f5(x):
    c, t = x.c, x.t
    layer(c, "z27_sun", sun_bg)
    kit.sun(c, 1110, 120, 48, t)
    xd = 1330 - 1400 * ease_io(seg(t, x.at(1) - 0.2, x.at(1) + 2.0))
    rain_bg(c, xd, t)
    for fn, ix, color in ITEMS:
        wet = clamp((xd - ix) / 90.0)
        fn(c, ix, LINE_Y, 1.0, color, wet, t)
    px = 640; raining = px < xd - 20
    if raining:
        umbrella(c, px, 690 - 0.95 * 262, 0.95, "#E8283C", 0.0, 140)
    pamuk(c, px, 690, 0.95, t, "happy" if raining else "laugh", "down" if raining else "up", x.m)
    if raining:
        for i in range(5):
            u = (t * 1.5 + i * 0.21) % 1
            kit.raindrop(c, px - 110 + i * 55, 690 - 260 + u * 270, 0.45, "#4DA3FF", 1 - u)
    banner(c, x, "Islak", "Kuru", "#3C8DE8", "#E0A800", 2, 92)
s5 = scene(L5, f5, gaps=[0.9, 0.9, 0.9, 0.5], tail=2.0, sfx=[(0, "pop"), (1, "chime"), (2, "chime")], wipe="#3C8DE8")

# ------------------------------------------------------------ 6) eslestirme
def mt_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#FFF6C9"), (1, "#E4F0FF")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(23)
    for i in range(30):
        poly(cc, kit.star_pts(rng.random() * W, rng.random() * H, 8 + rng.random() * 10, rng.random() * 3, 5, 0.5), ("#FFFFFF", "#FFD93B", "#B9D8FF")[i % 3], 0.55)
LEFT = ["sicak", "acik", "dolu", "islak"]
RIGHT = ["kuru", "bos", "soguk", "kapali"]
MATE = {"sicak": "soguk", "acik": "kapali", "dolu": "bos", "islak": "kuru"}
ROWS = [190, 330, 470, 610]
LX, RX_, MR = 250, 1030, 68
L6 = ["Şimdi zıt anlamlıları eşleştirelim.", "Sıcağın zıddı soğuk.", "Açığın zıddı kapalı.", "Dolunun zıddı boş.", "Islağın zıddı kuru.", "Hepsini doğru eşleştirdik. Harikasın!"]
def f6(x):
    c, t = x.c, x.t
    layer(c, "z27_mt", mt_bg)
    plate_text(c, "Zıtlarını Eşleştir", W / 2, 70, 50, "#7A55C8", pop(t, 0.3))
    done = {}
    for i, key in enumerate(LEFT):
        t0 = x.at(1 + i) + 0.35; k = ease_io(seg(t, t0, t0 + 0.9)); done[key] = k
        yl = ROWS[i]; yr = ROWS[RIGHT.index(MATE[key])]
        if k > 0.01:
            c.save(); c.new_path(); c.move_to(LX + MR, yl); c.curve_to(LX + MR + 220, yl, RX_ - MR - 220, yr, RX_ - MR, yr)
            col(c, ICON[key][1], 0.28); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_dash([760 * k, 3000]); c.stroke_preserve()
            col(c, ICON[key][1]); c.set_line_width(10); c.stroke(); c.set_dash([]); c.restore()
    for i, key in enumerate(LEFT):
        k = pop(t, 0.5 + 0.1 * i, 0.5); icon_card(c, key, LX, ROWS[i], MR, t, k, "#2EC27E" if done[key] > 0.99 else None)
    for i, key in enumerate(RIGHT):
        k = pop(t, 0.9 + 0.1 * i, 0.5); mate = [a for a in LEFT if MATE[a] == key][0]
        icon_card(c, key, RX_, ROWS[i], MR, t, k, "#2EC27E" if done[mate] > 0.99 else None)
    for i, key in enumerate(LEFT):
        if 0.99 < done[key] < 1.0 or 0 < t - (x.at(1 + i) + 1.25) < 0.8:
            yl = ROWS[i]; yr = ROWS[RIGHT.index(MATE[key])]
            for j in range(3):
                a = j * 2.1 + t * 4
                twinkle(c, t, LX + math.cos(a) * 90, yl + math.sin(a) * 84, 18, "#FFD93B", j); twinkle(c, t, RX_ + math.cos(a) * 90, yr + math.sin(a) * 84, 18, "#FFD93B", j)
    if t > x.at(5): confetti(c, t - x.at(5), 640, 300, seed=71)
    pamuk(c, 70, 706, 0.5, t, "laugh" if t > x.at(5) else "happy", "up" if t > x.at(5) else "down", x.m)
    tospik(c, 1212, 708, 0.5, t, 0, flip=True)
s6 = scene(L6, f6, gaps=[0.9, 1.1, 1.1, 1.1, 1.1, 0.5], tail=1.6, sfx=[(1, "ding"), (2, "ding"), (3, "ding"), (4, "ding"), (5, "chime")], wipe="#FFD93B")

# ------------------------------------------------------------ 7) quiz
def zq_bg(cc):
    lin(cc, 0, 0, 0, H, [(0, "#E4F3FF"), (1, "#FFE6F3")]); cc.rectangle(0, 0, W, H); cc.fill()
    rng = random.Random(41)
    for i in range(24):
        r_ = 8 + rng.random() * 20
        ell(cc, rng.random() * W, rng.random() * 600, r_, r_, ("#FFFFFF", "#FFD9EC", "#D6E8FF", "#FFF2B8")[i % 4], .5)
    lin(cc, 0, 600, 0, H, [(0, "#CFE4F7"), (1, "#A9C9EA")]); cc.rectangle(0, 600, W, 120); cc.fill()
L7 = ["Soru zamanı! Sıcağın zıddı hangisi?", "Evet! Sıcağın zıddı soğuk.", "Peki dolunun zıddı hangisi?", "Doğru! Dolunun zıddı boş.", "Kapalının zıddı hangisi?", "Aferin! Kapalının zıddı açık."]
QZ = [(0, 1, ["bos", "soguk", "kapali"], 1, "Sıcağın zıddı hangisi?"), (2, 3, ["acik", "sicak", "bos"], 2, "Dolunun zıddı hangisi?"), (4, 5, ["acik", "dolu", "kuru"], 0, "Kapalının zıddı hangisi?")]
def f7(x):
    c, t = x.c, x.t
    layer(c, "z27_zq", zq_bg)
    g = 0 if t < x.at(2) else (1 if t < x.at(4) else 2)
    qi, ai, keys, good, ttl = QZ[g]
    def drawic(i, cx, cy, r, hl):
        nm, cl, fn = ICON[keys[i]]
        fn(c, cx, cy - 16, r * 0.52, t); text(c, nm, cx, cy + r * 0.72, r * 0.27, cl)
    quiz_cards(x, qi, ai, 3, [290, 640, 990], 385, 140, drawic, good, None, ttl, "#7A55C8", 0)
    pamuk(c, 1195, 708, 0.55, t, "happy", "up" if t > x.at(ai) else "down", x.m)
s7 = scene(L7, f7, gaps=[0.6, 2.4, 0.8, 2.4, 0.8, 2.4], tail=1.4, sfx=[(1, "chime"), (3, "chime"), (5, "chime")], wipe="#8FD1FF")

# ------------------------------------------------------------ 8) sarki (tahterevalli)
L8 = ["Haydi zıt anlam şarkısını söyleyelim!", "Sıcak, soğuk, sıcak, soğuk, buz gibi, buz gibi!", "Açık, kapalı, açık, kapalı, tak tak tak!", "Dolu, boş, dolu, boş, bardak gibi, bardak gibi!", "Islak, kuru, ıslak, kuru, çabuk kurur, çabuk kurur!"]
def f8(x):
    c, t = x.c, x.t
    outdoor(c, t, "gun", ground=470)
    flowers(c, t, ((90, 668, "#FF6B8B"), (190, 702, "#FFFFFF"), (1100, 672, "#C084FC"), (1200, 704, "#FFD93B")))
    cur = 0
    for j in range(1, 5):
        if t >= x.at(j): cur = j
    seesaw_base(c, 640, 570)
    amp = 0.0 if cur == 0 else 0.22
    a = amp * math.sin((t - x.at(cur if cur else 0)) * 2.8 + 0.0) if cur else 0.04 * math.sin(t * 1.5)
    c.save(); c.translate(640, 566); c.rotate(a); rrect(c, -460, -14, 920, 28, 12, "#E8B87A", 1, "#9A6B3A", 4)
    for sx in (-1, 1): rrect(c, sx * 380 - 10, -44, 20, 34, 5, "#8A5A2B")
    c.restore()
    if cur:
        A, B = PAIRS[cur - 1]
        L_ = 420
        for key, sg in ((A, -1), (B, 1)):
            ex, ey = 640 + sg * L_ * math.cos(a), 566 + sg * L_ * math.sin(a)
            icon_card(c, key, ex, ey - 96, 82, t, pop(t, x.at(cur), 0.5))
    lift, sq = hop(t, x.at(cur) + 0.2, 30, 0.5, 4) if cur else (0, 0)
    pamuk(c, 640, 552, 0.85, t, "laugh" if cur else "happy", "up" if cur else "wave", x.m, lift * 0.5, sq, tilt=0.5 * a, shade=False)
    if cur:
        for k in range(3):
            u = (t * 0.7 + k / 3) % 1
            text(c, "♪♫"[k % 2], 540 + k * 100, 250 - 110 * u, 50, "#FFE066", "#7A4B22", 3, a=1 - u)
s8 = scene(L8, f8, gaps=[1.0, 0.8, 0.8, 0.8, 0.9], tail=2.4, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing")], wipe="#C084FC")

s9 = outro_scene(["Zıt anlamlıları öğrenmek çok güzel.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "gun")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
EPISODES = [("20261227_u6_zit2", SCENES, 1280, 720, 76)]

def cover(f):
    c = f.c; x = _X(f)
    lin(c, 0, 0, 0, H, [(0, "#E4F3FF"), (1, "#FFE6F3")]); c.rectangle(0, 0, W, H); c.fill()
    rng = random.Random(9)
    for i in range(26):
        r_ = 8 + rng.random() * 22
        ell(c, rng.random() * W, 250 + rng.random() * 470, r_, r_, ("#FFFFFF", "#FFD9EC", "#D6E8FF", "#FFF2B8")[i % 4], .55)
    pamuk(c, 215, 728, 1.3, 1.0, "laugh", "up", 0.6)
    pos = [(480, 410), (700, 410), (920, 410), (1140, 410), (480, 600), (700, 600), (920, 600), (1140, 600)]
    keys = ["sicak", "soguk", "acik", "kapali", "dolu", "bos", "islak", "kuru"]
    for (px, py), key in zip(pos, keys):
        icon_card(c, key, px, py, 88, 1.0, 1.0)
COVERS = {"20261227_u6_zit2": cover}
