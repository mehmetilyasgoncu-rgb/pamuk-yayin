"""30 Aralik - uzun video: Ciftlikte Gece (konusmasiz uyku videosu, 5 x 90 sn = 7:30).
1) gun batimi: tavuklar kumese, ordekler ahira yuruyor, kapilar kapanir  2) ahirin ici: inek, kuzu, kedi, sallanan fener
3) tarla ve golet: korkuluk + baykus, misir, kurbaga, yel degirmeni  4) ciftlik evi penceresi: Pamuk ve Tospik, kapanan perde
5) derin gece: silueter, isiklar tek tek soner, yildiz kaymasi."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit
from obj_ciftlik_gece import *

kit.MUSIC_BPM = 48
kit.MUSIC_MEL = 0.45
kit.AMBIENT_VOL = 0.95
SEG = 90.0


def prog(t, t0, d):
    return clamp((t - t0) / d)


def alpha_draw(c, a, fn):
    if a <= 0.01:
        return
    c.push_group(); fn(); grp_end(c, a)


def fireflies_a(c, t, a, *args, **kw):
    if a > 0.02:
        c.push_group(); fireflies(c, t, *args, **kw); grp_end(c, a)


# ------------------------------------------------------------------ 1) gun batimi
def bg1(cc):
    hill_band(cc, 440, 34, 0.0045, 0.6, "#6A4E98", "#3E3A82")
    hill_band(cc, 486, 22, 0.0062, 2.2, "#40448E", "#2C3676")
    hill_band(cc, 514, 9, 0.010, 1.0, "#2F6272", "#1C3C58")
    cc.new_path(); cc.move_to(-20, 640); cc.curve_to(300, 606, 700, 628, 1300, 598); cc.line_to(1300, 722); cc.line_to(-20, 722); cc.close_path()
    lin(cc, 0, 600, 0, 720, [(0, "#8E78AC"), (1, "#5E4C84")]); cc.fill()
    r = random.Random(3)
    for i in range(70):
        ell(cc, r.random() * 1280, 640 + r.random() * 76, 6 + r.random() * 12, 2 + r.random() * 3, "#B49CCC", 0.22)
    for i in range(46):
        x = r.random() * 1280; y = 520 + r.random() * 90
        for dx in (-6, 0, 6):
            curve(cc, [(x + dx, y), (x + dx * 1.2, y - 8), (x + dx * 1.6, y - 14), (x + dx * 2.2, y - 20)], "#3E7A7A", 3, 0.7)
    fence_night(cc, 380, 760, 556, 0.8, "#5E5290", "#8F86C8")
    fence_night(cc, 1060, 1300, 560, 0.8, "#5E5290", "#8F86C8")


HENS = [(880, 674), (760, 694), (640, 680), (520, 698)]
CHICKS = [(430, 700), (390, 692), (350, 702)]


def s_gunbatimi(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, dur)), 640, 470)
    k = seg(t, 0, 78); e = ease_io(k)
    lin(c, 0, 0, 0, 520, [(0, mixc("#3C4CAA", "#070B3A", e)), (0.5, mixc("#D0709C", "#18246C", e)), (1, mixc("#FFB066", "#3E4A9C", e))])
    c.rectangle(0, 0, 1280, 720); c.fill()
    stars(c, t, 3, 90, 360, a=clamp((k - 0.45) * 2.2))
    for i, (cx_, cy_, s_, v) in enumerate(((140, 150, 1.3, 7), (620, 90, 1.0, 5), (980, 200, 1.5, 6), (380, 250, 0.8, 4))):
        kit.cloud_c(c, ((cx_ + t * v) % 1700) - 200, cy_, s_, mixc("#FFC0B0", "#4A4A9A", e), 0.62)
    sa = 1 - seg(t, 40, 56); sy = lerp(412, 548, ease_io(seg(t, 0, 56)))
    if sa > 0.02:
        glow(c, 380, sy, 340, "#FF9A5A", 0.45 * sa); glow(c, 380, sy, 130, "#FFD27A", 0.5 * sa)
        ball(c, 380, sy, 64, 64, "#FFC85A", "#FFF0A0", "#FF9A3A")
    moon(c, 560, lerp(330, 170, ease_io(seg(t, 34, 86))), 50, a=clamp(seg(t, 34, 54)))
    layer(c, "cg_bg1", bg1)
    glow(c, 380, 500, 420, "#FF9A5A", 0.20 * sa)
    roundtree(c, 50, 568, 0.8, "#2A4A7A", t, 0.5, "#2A2A4A"); roundtree(c, 1235, 566, 0.75, "#2A4A7A", t, 2.1, "#2A2A4A")
    door_c = ease_io(seg(t, 42, 49)); door_b = ease_io(seg(t, 62, 78))
    coop_night(c, 250, 588, 1.15, door_c, win=seg(t, 20, 45), lit=1.0)
    barn_night(c, 920, 574, 1.1, door_b, seg(t, 24, 55), lit=1.0)
    items = []
    for i, (hx0, hy0) in enumerate(HENS):
        t0 = 5 + 6.5 * i; u = prog(t, t0, 13)
        if u >= 1: continue
        x = lerp(hx0, 262, u); y = lerp(hy0, 598, u ** 1.5); s_ = lerp(0.95, 0.6, u); a = 1 - seg(u, 0.86, 1.0)
        wk = t * 8 + i if u > 0 else None
        items.append((y, lambda x=x, y=y, s_=s_, a=a, wk=wk, i=i: alpha_draw(c, a, lambda: hen(c, x, y, s_, t, wk, 0.0, True, blink_ph=i))))
    for j, (cx0, cy0) in enumerate(CHICKS):
        t0 = 27 + 1.3 * j; u = prog(t, t0, 10)
        if u >= 1: continue
        x = lerp(cx0, 262, u); y = lerp(cy0, 598, u ** 1.5); s_ = lerp(0.6, 0.36, u); a = 1 - seg(u, 0.84, 1.0)
        wk = t * 11 + j if u > 0 else None
        items.append((y, lambda x=x, y=y, s_=s_, a=a, wk=wk: alpha_draw(c, a, lambda: chick(c, x, y, s_, t, wk, True))))
    for idx in range(4):
        t0 = 22 + (0 if idx == 0 else 2.0 * idx); u = prog(t, t0, 30)
        if u <= 0 or u >= 1: continue
        base = 1.0 if idx == 0 else 0.5
        x = lerp(-90, 922, u); y = lerp(672 + (idx % 2) * 12, 590, u ** 1.4); s_ = lerp(base, base * 0.62, u); a = 1 - seg(u, 0.9, 1.0)
        items.append((y, lambda x=x, y=y, s_=s_, a=a, idx=idx: alpha_draw(c, a, lambda: duck_walk(c, x, y, s_, t, t * 7 + idx, False))))
    for _, fn in sorted(items, key=lambda it: it[0]):
        fn()
    fireflies_a(c, t, seg(t, 40, 62), 16, 5, 80, 1200, 420, 680)
    mist(c, t, 640, 8, 0.07, seed=5, speed=4.0)
    c.identity_matrix()
    title_card(c, t, 1.5, 12.0, "Çiftlikte Gece", "Gün batıyor, herkes yuvasına dönüyor", 640, 100, 164, 84, 44)
    fade(f, t, dur, 1.2, 3.5)


# ------------------------------------------------------------------ 2) ahirin ici
def bg2(cc):
    lin(cc, 0, 0, 0, 570, [(0, "#2C2250"), (1, "#4C3762")]); cc.rectangle(0, 0, 1280, 570); cc.fill()
    r = random.Random(9)
    for i in range(0, 1280, 64):
        sh = r.random()
        col(cc, "#000000", 0.10 + 0.10 * sh); cc.rectangle(i, 0, 4, 570); cc.fill()
        col(cc, "#FFFFFF", 0.035 * sh); cc.rectangle(i + 4, 0, 22, 570); cc.fill()
    rrect(cc, 0, 66, 1280, 28, 4, "#2A1E44"); rrect(cc, 0, 336, 1280, 20, 3, "#33264F")
    for x in (190, 720, 1236):
        rrect(cc, x - 18, 0, 36, 570, 4, "#2A1E44"); col(cc, "#FFFFFF", 0.05); cc.rectangle(x - 18, 0, 10, 570); cc.fill()
    rrect(cc, 936, 112, 128, 180, 62, "#2A1E44"); rrect(cc, 936, 232, 128, 60, 4, "#2A1E44")
    lin(cc, 0, 122, 0, 290, [(0, "#0C1450"), (1, "#3050A0")])
    rrect(cc, 946, 122, 108, 168, 52, "#14206A"); rrect(cc, 946, 232, 108, 58, 3, "#24388A")
    r2 = random.Random(2)
    for i in range(14):
        ell(cc, 956 + r2.random() * 88, 140 + r2.random() * 140, 1.3, 1.3, "#FFFFFF", 0.8)
    ball(cc, 1020, 190, 22, 22, "#FFF3C2", "#FFFCE6", "#EBD893")
    col(cc, "#2A1E44"); cc.set_line_width(6); cc.new_path(); cc.move_to(1000, 122); cc.line_to(1000, 290); cc.move_to(946, 220); cc.line_to(1054, 220); cc.stroke()
    straw_floor(cc, 568, 720)
    g_ = cairo.LinearGradient(0, 540, 0, 590); g_.add_color_stop_rgba(0, 0.04, 0.06, 0.19, 0); g_.add_color_stop_rgba(1, 0.04, 0.06, 0.19, 0.45)
    cc.set_source(g_); cc.rectangle(0, 540, 1280, 50); cc.fill()
    # kova ve dirgen
    cc.save(); cc.translate(110, 662)
    poly(cc, [(-28, -44), (28, -44), (21, 0), (-21, 0)], "#6E7CB8"); rrect(cc, -28, -48, 56, 8, 4, "#8F9CD0")
    curve(cc, [(-26, -44), (-22, -78), (22, -78), (26, -44)], "#4A5688", 3)
    cc.restore()
    curve(cc, [(66, 570), (74, 480), (84, 380), (92, 300)], "#8A6A4A", 6)
    for dx in (-12, 0, 12):
        curve(cc, [(92 + dx, 300), (92 + dx, 286), (92 + dx, 276), (92 + dx, 262)], "#9AA6D0", 3)
    rrect(cc, 76, 296, 32, 6, 3, "#9AA6D0")


def s_ahir(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.10 * ease_io(seg(t, 0, dur)), 640, 470)
    layer(c, "cg_bg2", bg2)
    fl = 0.93 + 0.07 * math.sin(t * 2.3) * math.sin(t * 1.3)
    # ay isigi huzmesi
    poly(c, [(950, 240), (1054, 240), (700, 720), (470, 720)], "#CFE0FF", 0.045 + 0.015 * math.sin(t * 0.3))
    # isik dizisi
    for i in range(13):
        u = i / 12.0; bx = 120 + u * 1040; by = 150 + 52 * math.sin(u * math.pi)
        g = 0.65 + 0.35 * math.sin(t * 0.9 + i * 1.7)
        glow(c, bx, by, 30, "#FFD27A", 0.30 * g); ell(c, bx, by, 5, 6, "#FFF0B0", 0.6 + 0.4 * g)
    col(c, "#6A5A7E"); c.set_line_width(2)
    c.new_path(); c.move_to(120, 150)
    for i in range(1, 49):
        u = i / 48.0; c.line_to(120 + u * 1040, 150 + 52 * math.sin(u * math.pi))
    c.stroke()
    # samanlar ve baliklar
    hay_bale(c, 1100, 654, 1.15); hay_bale(c, 1206, 654, 1.1); hay_bale(c, 1150, 654 - 58 * 1.12, 1.0)
    glow(c, 330, 330, 560, "#FFB46A", 0.15 * fl)
    # sallanan fener
    c.save(); c.translate(330, 96); c.rotate(0.05 * math.sin(t * 0.8))
    col(c, "#5A4A6E"); c.set_line_width(3); c.new_path(); c.move_to(0, 0); c.line_to(0, 92); c.stroke()
    lantern(c, 0, 220, 1.0, t, 1.0)
    c.restore()
    cow_sleep(c, 440, 650, 0.92, t)
    lamb_sleep(c, 800, 662, 0.95, t)
    cat_curl(c, 1146, 654 - 58 * 1.12 - 58 + 2, 0.62, t)
    # toz zerreleri
    r = random.Random(21)
    for i in range(26):
        bx = 560 + r.random() * 420; by = 260 + r.random() * 420; ph = r.random() * 20
        x = bx + 24 * math.sin(t * 0.17 + ph) + 14 * math.sin(t * 0.31 + ph * 2); y = by + 22 * math.sin(t * 0.13 + ph * 1.6)
        ell(c, x, y, 2.0, 2.0, "#FFF3C2", 0.25 + 0.25 * math.sin(t * 0.8 + ph))
    zzz(c, 620, 520, t, 6, 40); zzz(c, 870, 560, t, 14, 32); zzz(c, 1160, 480, t, 24, 28)
    c.identity_matrix()
    title_card(c, t, 1.5, 12.0, "Ahırın İçi", "Sıcak samanlar, tatlı uykular", 640, 100, 164, 84, 46)
    fade(f, t, dur, 3.0, 3.5)


# ------------------------------------------------------------------ 3) tarla ve golet
def bg3(cc):
    lin(cc, 0, 0, 0, 540, [(0, "#060A38"), (0.6, "#1A2C78"), (1, "#3452A0")]); cc.rectangle(0, 0, 1280, 720); cc.fill()
    hill_band(cc, 450, 36, 0.0048, 1.0, "#2A3C8A", "#1E2E74")
    hill_band(cc, 486, 22, 0.0066, 3.2, "#1F4670", "#14305A")
    lin(cc, 0, 500, 0, 640, [(0, "#1F5266"), (1, "#14324E")]); cc.rectangle(0, 500, 1280, 160); cc.fill()
    r = random.Random(6)
    for i in range(30):
        ell(cc, r.random() * 1280, 520 + r.random() * 90, 60 + r.random() * 90, 3 + r.random() * 3, "#5A8AB0", 0.10)
    # golet
    rrect(cc, -60, 628, 1400, 140, 46, "#0E2760")
    lin(cc, 0, 628, 0, 720, [(0, "#2C4C9E"), (1, "#0D2250")]); rrect(cc, -50, 634, 1380, 130, 42, "#1D3A82")
    lin(cc, 0, 634, 0, 720, [(0, "#2E4EA2"), (1, "#0C2050")]); cc.rectangle(0, 650, 1280, 70); cc.fill()
    fence_night(cc, -10, 1290, 618, 0.95, "#3A3E80", "#6A72B8")


def s_tarla(f, t, dur, cues):
    c = f.c
    pan = ease_io(seg(t, 0, dur))
    camera(c, 1.07, lerp(560, 720, pan), 470)
    layer(c, "cg_bg3", bg3)
    stars(c, t, 17, 90, 340)
    shooting(c, t, 43.0, 20.0, 50)
    moon(c, 1010, 150, 62)
    windmill(c, 250, 508, 1.05, t, t * 0.22, "#34428F", "#AFC0F0", 0.0)
    haystack(c, 1130, 566, 0.95, "#B88A48", "#7A5A32")
    for xx in range(-10, 1300, 40):
        corn(c, xx + (xx // 40 % 3) * 5, 530, 0.55, t, xx * 0.02, "#1D5A5E", None)
    for xx in range(0, 1300, 52):
        corn(c, xx + (xx // 52 % 2) * 9, 566, 0.75, t, xx * 0.03 + 1, "#236A62", "#B89A3C")
    scarecrow(c, 700, 590, 1.0, t)
    owl(c, 794, 407, 0.34, t, 1.0)
    for xx in range(20, 1300, 64):
        corn(c, xx + (xx // 64 % 2) * 12, 604, 0.95, t, xx * 0.017 + 2, "#2C7A68", "#D9B24A")
    # golet: yansimalar
    for i in range(12):
        yy = 656 + i * 5.5; wd = (96 - i * 5) * (1 + 0.12 * math.sin(t * 0.8 + i * 1.3)); a_ = 0.30 - i * 0.02
        ell(c, 940 + 6 * math.sin(t * 0.5 + i), yy, max(wd, 12), 2.8, "#FFF3C2", max(a_, 0.04))
    for rx, ry, per, off in ((280, 684, 11, 0), (760, 668, 13, 4), (1090, 700, 17, 9)):
        q = ((t + off) % per) / per
        for j in range(3):
            qq = q - j * 0.12
            if 0 < qq < 1:
                ring(c, rx, ry, 14 + 100 * qq, (14 + 100 * qq) * 0.28, "#CFE0FF", 0.35 * (1 - qq), 2.0)
    for (px, py, ps, bud) in ((180, 676, 0.9, None), (520, 696, 1.0, "#FFD0E8"), (800, 690, 0.95, "#FF9FD0"), (1060, 680, 1.0, None)):
        lilypad(c, px, py, ps, t, px * 0.01, bud)
    lilypad(c, 380, 690, 1.15, t, 0.5)
    frog(c, 380, 686, 0.8, t)
    reeds(c, 70, 716, 0.9, t, 0.0, 6); reeds(c, 1215, 716, 1.0, t, 1.0, 6)
    fireflies(c, t, 26, 7, 60, 1240, 250, 640)
    zzz(c, 810, 372, t, 10, 30)
    zzz(c, 410, 640, t, 22, 28)
    c.identity_matrix()
    title_card(c, t, 1.5, 12.0, "Tarla ve Gölet", "Korkuluk, baykuş ve kurbağa uyuyor", 640, 100, 164, 84, 46)
    fade(f, t, dur, 3.0, 3.5)


# ------------------------------------------------------------------ 4) ciftlik evi penceresi
def bg4_sky(cc):
    lin(cc, 0, 0, 0, 230, [(0, "#050830"), (1, "#26408E")]); cc.rectangle(0, 0, 1280, 240); cc.fill()


def bg4(cc):
    # catı
    lin(cc, 0, 110, 0, 230, [(0, "#5A4690"), (1, "#3E3078")])
    cc.new_path(); cc.move_to(-10, 232); cc.line_to(-10, 130); cc.curve_to(400, 116, 880, 116, 1290, 130); cc.line_to(1290, 232); cc.close_path(); cc.fill()
    for i in range(0, 1300, 46):
        for row in range(3):
            ell(cc, i + (23 if row % 2 else 0), 150 + row * 28, 24, 15, mixc("#4A3A82", "#FFFFFF", 0.05 * ((i // 46 + row) % 3)), 0.9)
    rrect(cc, -10, 222, 1300, 14, 4, "#F0E8FF")
    # duvar
    lin(cc, 0, 236, 0, 660, [(0, "#8472A8"), (1, "#5E5088")]); cc.rectangle(0, 236, 1280, 430); cc.fill()
    for yy in range(236, 660, 34):
        col(cc, "#000000", 0.13); cc.rectangle(0, yy, 1280, 3); cc.fill()
        col(cc, "#FFFFFF", 0.05); cc.rectangle(0, yy + 3, 1280, 6); cc.fill()
    # zemin
    lin(cc, 0, 660, 0, 720, [(0, "#245A68"), (1, "#12344E")]); cc.rectangle(0, 660, 1280, 60); cc.fill()
    r = random.Random(4)
    for i in range(50):
        x = r.random() * 1280; y = 668 + r.random() * 48
        curve(cc, [(x, y), (x + 3, y - 8), (x + 6, y - 14), (x + 9, y - 22)], "#3E8A7A", 3, 0.7)
    # pencere cercevesi
    rrect(cc, 322, 226, 636, 380, 12, "#F0E8FF")
    rrect(cc, 306, 596, 668, 22, 7, "#E4DAF4")
    rrect(cc, 332, 624, 616, 50, 8, "#8A5A4A"); col(cc, "#FFFFFF", 0.08); cc.rectangle(332, 624, 616, 14); cc.fill()
    # ic mekan (sicak oda)
    cc.save(); cc.rectangle(340, 248, 600, 342); cc.clip()
    lin(cc, 0, 248, 0, 590, [(0, "#F2B676"), (1, "#D98A5C")]); cc.rectangle(340, 248, 600, 342); cc.fill()
    for yy in range(262, 520, 38):
        col(cc, "#C0703A", 0.10); cc.rectangle(340, yy, 600, 2); cc.fill()
    lin(cc, 0, 520, 0, 590, [(0, "#C58A5A"), (1, "#9A6440")]); cc.rectangle(340, 520, 600, 70); cc.fill()
    for xx in range(340, 940, 60):
        col(cc, "#7A4A2A", 0.35); cc.rectangle(xx, 520, 2, 70); cc.fill()
    rrect(cc, 410, 296, 72, 72, 6, "#8A5A4A"); rrect(cc, 417, 303, 58, 58, 4, "#27337A")
    ball(cc, 446, 328, 14, 14, "#FFF3C2", "#FFFCE6", "#EBD893"); star(cc, 462, 346, 7, "#FFF1B8", 0.2)
    # komodin
    rrect(cc, 350, 462, 118, 66, 6, "#9A6A4A"); rrect(cc, 358, 472, 102, 20, 4, "#B98A62"); ell(cc, 409, 482, 4, 4, "#FFD27A")
    # lamba govdesi
    ell(cc, 414, 459, 18, 5, "#6A4A38"); rrect(cc, 411, 424, 6, 36, 3, "#6A4A38")
    # yatak
    rrect(cc, 500, 400, 18, 142, 6, "#8A5A4A"); rrect(cc, 922, 446, 16, 96, 6, "#8A5A4A")
    rrect(cc, 508, 486, 420, 48, 12, "#FFFFFF"); col(cc, "#C9C0E0", 0.5); cc.rectangle(512, 520, 412, 8); cc.fill()
    rrect(cc, 520, 528, 14, 18, 4, "#8A5A4A"); rrect(cc, 904, 528, 14, 18, 4, "#8A5A4A")
    # hali
    ell(cc, 640, 572, 120, 15, "#E86A8A", 0.95); ell(cc, 640, 572, 90, 10, "#FFB0C4", 0.7)
    cc.restore()
    # kutu cicekleri
    for i in range(12):
        fx = 352 + i * 52; cl = ("#FF8FB1", "#FFFFFF", "#C084FC", "#FFD93B")[i % 4]
        curve(cc, [(fx, 628), (fx, 618), (fx + 3, 606), (fx + 3, 596)], "#2E8A52", 4)
        for a in range(5):
            ang = a * 1.2566; ell(cc, fx + 3 + math.cos(ang) * 10, 590 + math.sin(ang) * 10, 7, 7, cl)
        ell(cc, fx + 3, 590, 5, 5, "#FFC928")


def s_pencere(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.08 * ease_io(seg(t, 0, dur)), 640, 410)
    layer(c, "cg_bg4s", bg4_sky)
    stars(c, t, 23, 60, 120)
    moon(c, 1110, 70, 36)
    layer(c, "cg_bg4", bg4)
    lamp = 1 - ease_io(seg(t, 56, 80))
    # sokaktaki fener (soner)
    lk = 1 - ease_io(seg(t, 36, 58))
    rrect(c, 140, 600, 96, 66, 6, "#7A5A4A")
    lantern(c, 188, 600, 1.0, t, lk)
    # yan duvar isigi
    glow(c, 640, 690, 520, "#FFC46B", 0.14 * lamp)
    # oda icerigi (canli)
    c.save(); c.rectangle(340, 248, 600, 342); c.clip()
    # lamba gölgesi / isigi
    shade_x, shade_y = 414, 428
    poly(c, [(shade_x - 34, shade_y), (shade_x + 34, shade_y), (shade_x + 22, shade_y - 38), (shade_x - 22, shade_y - 38)], mixc("#5A4A6E", "#FFF8E0", lamp))
    glow(c, shade_x, shade_y - 12, 230, "#FFD27A", 0.17 * lamp)
    fishbowl(f, 458, 436, 24, t, False)
    tospik(c, 590, 574, 0.40, t, 0.0, "sleep")
    pamuk_bed(c, 770, 468, 0.56, t)
    zzz(c, 640, 396, t, 10, 30)
    zzz(c, 600, 540, t, 24, 24)
    # gece kararmasi (lamba sonunca oda mavi olur, yildiz lamba kalir)
    col(c, "#0A1048", 0.62 * (1 - lamp)); c.rectangle(340, 248, 600, 342); c.fill()
    star(c, 440, 478, 9, "#FFE9A8", t * 0.3); glow(c, 440, 478, 110, "#FFD27A", 0.10 + 0.22 * (1 - lamp))
    c.restore()
    # perdeler (yavasca kapanir)
    wl = lerp(44, 272, ease_io(seg(t, 14, 74)))
    curtain(c, 340, 340 + wl, 246, 598, t, "#F7A8C4")
    curtain(c, 940 - wl, 940, 246, 598, t, "#F7A8C4")
    rrect(c, 310, 236, 660, 10, 5, "#8A5A4A")
    ell(c, 308, 241, 10, 10, "#B98A62"); ell(c, 972, 241, 10, 10, "#B98A62")
    fireflies(c, t, 8, 2, 120, 1160, 500, 700, 1.0)
    c.identity_matrix()
    title_card(c, t, 1.5, 12.0, "Pencereden Bak", "Pamuk ve Tospik uyuyor", 640, 80, 140, 80, 44)
    fade(f, t, dur, 3.0, 3.5)


# ------------------------------------------------------------------ 5) derin gece
def bg5(cc):
    lin(cc, 0, 0, 0, 560, [(0, "#03052A"), (0.6, "#10196A"), (1, "#26388C")]); cc.rectangle(0, 0, 1280, 720); cc.fill()
    cc.save(); cc.translate(640, 230); cc.rotate(-0.33)
    for i in range(11):
        ell(cc, -560 + i * 112, 0, 150, 34 + 10 * math.sin(i * 1.3), "#B8A8FF", 0.07)
    cc.restore()
    r = random.Random(8)
    for i in range(280):
        a = r.gauss(0, 55); u = (r.random() - 0.5) * 1300
        x = 640 + u * math.cos(-0.33) - a * math.sin(-0.33); y = 230 + u * math.sin(-0.33) + a * math.cos(-0.33)
        if 0 < y < 470:
            ell(cc, x, y, 1.0 + r.random() * 0.8, 1.0 + r.random() * 0.8, "#FFFFFF", 0.30 + r.random() * 0.4)
    hill_band(cc, 470, 32, 0.0050, 0.9, "#141E6C", "#0E1654")
    hill_band(cc, 520, 20, 0.0072, 3.1, "#101A5C", "#0A1248")
    lin(cc, 0, 560, 0, 720, [(0, "#0C1650"), (1, "#070C34")]); cc.rectangle(0, 568, 1280, 160); cc.fill()
    hill_band(cc, 566, 6, 0.01, 1.0, "#0C1650", "#070C34")


DK = dict(body="#2A2466", roof="#1A1752", trim="#3A3480", door="#30265E")


def s_derin(f, t, dur, cues):
    c = f.c
    camera(c, 1.0 + 0.06 * ease_io(seg(t, 0, dur)), 640, 520)
    layer(c, "cg_bg5", bg5)
    stars(c, t, 31, 70, 400, 0.9)
    shooting(c, t, 27.0, 12.0, 70); shooting(c, t, 41.0, 30.0, 40)
    moon(c, 930, 262, 70)
    for (x, s_) in ((60, 1.5), (160, 1.1), (1240, 1.6), (1150, 0.9)):
        pine(c, x, 600, s_ * 0.8, "#0C1450", t, x * 0.01, 0.4, "#2A3A9A")
    windmill(c, 250, 556, 1.3, t, t * 0.2, "#141C5A", "#26307A", 0.0)
    silo(c, 438, 560, 1.0, "#1A2268", "#12195A")
    barn_night(c, 680, 580, 0.85, 1.0, win=1 - ease_io(seg(t, 10, 40)), lit=0.0, **DK)
    coop_night(c, 925, 590, 0.7, 1.0, "#2A2466", "#1A1752", "#3A3480", 0.0, 0.0)
    farmhouse(c, 1120, 592, 1.0, t, "#2A2466", "#1A1752", "#3A3480", win=lerp(0.28, 1.0, 1 - ease_io(seg(t, 44, 78))), smoke=1 - ease_io(seg(t, 40, 80)))
    haystack(c, 505, 600, 0.7, "#3A3470", "#1E1C58"); haystack(c, 1010, 612, 0.6, "#3A3470", "#1E1C58")
    mist(c, t, 586, 10, 0.10, seed=8, speed=4.0)
    fence_night(c, -10, 1290, 640, 1.05, "#0E1654", "#1C2468")
    fireflies_a(c, t, 1 - seg(t, 40, 80), 9, 12, 100, 1180, 400, 640)
    mist(c, t, 660, 14, 0.07, seed=9, speed=5.0)
    c.identity_matrix()
    title_card(c, t, 40.0, 76.0, "İyi Geceler", "Tatlı rüyalar, küçük çiftlik", 640, 92, 152, 96, 48)
    fade(f, t, dur, 3.0, 7.0)


SC = [
    kit.Scene([], s_gunbatimi, lead=0, tail=0, min_dur=SEG, name="gunbatimi", ambient=["crickets", "wind"]),
    kit.Scene([], s_ahir, lead=0, tail=0, min_dur=SEG, name="ahir", ambient=["crickets"]),
    kit.Scene([], s_tarla, lead=0, tail=0, min_dur=SEG, name="tarla", ambient=["crickets", "wind"]),
    kit.Scene([], s_pencere, lead=0, tail=0, min_dur=SEG, name="pencere", ambient=["crickets", "wind"]),
    kit.Scene([], s_derin, lead=0, tail=0, min_dur=SEG, name="derin", ambient=["wind", "crickets"]),
]
EPISODES = [("20261230_u4_ciftlik_gecesi", SC, 1280, 720, 20261234)]


# ------------------------------------------------------------------ kapak
def cover(f):
    c = f.c
    lin(c, 0, 0, 0, 520, [(0, "#070B3A"), (0.6, "#243690"), (1, "#4A64B4")]); c.rectangle(0, 0, 1280, 720); c.fill()
    stars(c, 3.0, 31, 120, 380)
    moon(c, 960, 340, 100)
    hill_band(c, 500, 26, 0.005, 1.0, "#1E3478", "#16286A")
    hill_band(c, 590, 12, 0.006, 0.5, "#245A66", "#102C46")
    windmill(c, 1130, 590, 1.1, 1.0, 0.5, "#2A3880", "#AFC0F0", 0.0)
    barn_night(c, 330, 640, 1.15, 0.0, 1.0)
    straw_floor_cover(c)
    cow_sleep(c, 760, 690, 0.95, 1.0)
    lamb_sleep(c, 1050, 700, 0.9, 1.0)
    fireflies(c, 3.0, 16, 5, 60, 1220, 300, 600, 1.2)
    zzz(c, 900, 580, 12.0, 4.0, 52)
    text(c, "ÇİFTLİKTE GECE", 640, 140, 108, "#FFE9A8", "#1B1F5E", 12)
    text(c, "Rahatlatıcı Uyku Müziği", 640, 232, 56, "#FFFFFF", "#1B1F5E", 8)


def straw_floor_cover(c):
    c.save(); c.rectangle(0, 650, 1280, 70); c.clip(); straw_floor(c, 650, 720, 5); c.restore()


COVERS = {"20261230_u4_ciftlik_gecesi": cover}
