"""30 Aralik - uzun video A: Tohumdan Cicege (toprak kesiti: tohum, su, kok, filiz, fidan, cicek, kelebek).
Oyunlar: 'Bu tohum ne olacak?', bitki ne ister (su/gunes/sapka), yaprak sayma, siralama (tohum-filiz-fidan-cicek), tac yapragi sayma, kok nerede, tekerleme."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from obj_tohum import *
import obj_tohum as O
import kit

PY = GY + 14


def pocket(c, k=1.0):
    """tohumun yattigi kucuk toprak odasi"""
    if k <= 0.03: return
    ell(c, PX, SEEDY + 6, 48 * k, 58 * k, "#4A2C18", 0.45)
    ell(c, PX, SEEDY + 6, 44 * k, 54 * k, "#6B4222", 1)
    ell(c, PX, SEEDY + 10, 36 * k, 44 * k, "#7A4E2B", 0.8)


def big_title(c, t, s, y, size=92, t0=0.05):
    cols = ["#FF4D6D", "#FF9F1C", "#F5B800", "#22B573", "#2E8BFF", "#9B5DE5"]
    c.save(); c.identity_matrix()
    c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    total = c.text_extents(s)[4]; x0 = W / 2 - total / 2; n = 0
    for i, ch in enumerate(s):
        if ch == " ": continue
        adv = c.text_extents(s[:i])[4]; cw = c.text_extents(ch)[4]
        k = pop(t, t0 + i * 0.05, 0.45)
        if k > 0.02:
            c.save(); c.translate(x0 + adv + cw / 2, y + 6 * math.sin(t * 4 + i * 0.6)); c.scale(k, k)
            text(c, ch, 0, 4, size, "#2A1B4A", a=0.18)
            text(c, ch, 0, 0, size, cols[n % 6], "#FFFFFF", 11); c.restore()
        n += 1
    c.restore()


# ------------------------------------------------------------ 0) acilis: dev renkli tohum + soru
L0 = ["Bak, bir tohum buldum! Sence bu tohum ne olacak?", "Haydi, tohumu toprağa ekelim ve bekleyelim!"]
def f0(x):
    c, t = x.c, x.t
    camera(c, 1.0 + 0.07 * ease_io(seg(t, 0, x.dur)), W / 2, 430)
    outdoor(c, t, "bahar", sun_xy=(1200, 150))
    flowers(c, t, ((90, 665, "#FF6B8B"), (210, 700, "#FFFFFF"), (430, 690, "#FFD93B"), (880, 700, "#FF6B8B"), (1090, 668, "#C084FC"), (1200, 705, "#FF9F43")))
    butterfly(c, t, 300, 340, "#FF8FC0", 0.3); butterfly(c, t, 1000, 380, "#7FB8FF", 2.4)
    lift, sq = hop(t, 0.35, 70, 0.7, 3)
    wow = t < x.end(0)
    shadow(c, 640, 640, 125 * (1 - min(0.4, lift / 250)), 0.22)
    for i in range(10):
        a = t * 0.9 + i * 0.628; rr = 190 + 20 * math.sin(t * 2 + i)
        twinkle(c, t, 640 + math.cos(a) * rr * 1.1, 495 + math.sin(a) * rr * 0.75, 18 + 4 * (i % 3), RB[i % 6] if i % 2 else "#FFF3A0", i)
    tohum(c, 640, 505 - lift, 2.3 * (1 + sq), t, 0.08 * math.sin(t * 3), "wow" if wow else "happy", 0.0, 0.8)
    w0 = wt(x, 0, ["Bak,", "bir", "tohum", "buldum!", "Sence", "bu", "tohum", "ne", "olacak?"])
    for i, (qx, qy, qc) in enumerate(((450, 380, RB[0]), (850, 360, RB[4]))):
        k = pop(t, w0[7] + 0.15 * i, 0.5)
        if k > 0.03:
            c.save(); c.translate(qx, qy + 10 * math.sin(t * 4 + i)); c.rotate(0.25 * math.sin(t * 3 + i)); c.scale(k, k)
            text(c, "?", 0, 40, 130, qc, "#FFFFFF", 9); c.restore()
    h2, sq2 = hop(t, x.at(1) + 1.2, 40, 0.5, 2)
    pamuk(c, 190, 690, 0.95, t, "surprise" if wow else "laugh", "point_r" if wow else "up", x.m, h2, sq2)
    fishbowl(x.f, 1110, 610, 64, t)
    c.save(); c.identity_matrix(); c.restore()
    big_title(c, t, "Tohumdan Çiçeğe", 160, 92)
    ttl(c, "Pamuk ve Maviş", W / 2, 232, 36, "#5B3FA8", pop(t, 0.9, 0.5))
s0 = scene(L0, f0, gaps=[0.5, 0.4], lead=0.3, tail=0.8, sfx=[(0.12, "ding"), (0.35, "pop"), (1, "boing")], wipe="#9BE46B")

# ------------------------------------------------------------ 1) cukur ac, tohumu ek
L1 = ["Önce toprağa küçük bir çukur açıyoruz.", "Tohumu çukura koyuyoruz. Üstünü toprakla örtüyoruz.", "Şimdi tohum toprağın altında uyuyor. Şşş!"]
def f1(x):
    c, t = x.c, x.t
    world(c, t, 0.4)
    w1 = wt(x, 1, ["Tohumu", "çukura", "koyuyoruz.", "Üstünü", "toprakla", "örtüyoruz."])
    kd = ease_io(seg(t, x.at(0) + 0.3, x.end(0) + 0.1))
    kf = ease_io(seg(t, w1[3], x.end(1) + 0.4))
    drop0 = w1[1] - 0.1
    dk = seg(t, drop0, drop0 + 0.8)
    # kazilan cukur (govde) + oda
    yb = GY + (SEEDY + 40 - GY) * kd; ytop = GY + (SEEDY - 40 - GY) * kf
    if kd > 0.02 and ytop < yb:
        rrect(c, PX - 29, ytop, 58, yb - ytop, 14, "#4A2C18", 0.35)
        rrect(c, PX - 26, ytop, 52, yb - ytop - 2, 13, "#6B4222")
        rrect(c, PX - 18, ytop + 4, 12, max(0.1, yb - ytop - 14), 6, "#7A4E2B", 0.7)
    pocket(c, ease_out(seg(kd, 0.55, 1.0)))
    if kf >= 0.999:
        ell(c, PX, GY + 3, 54, 11, "#8A5A34"); ell(c, PX - 12, GY, 20, 5, "#A67A52", 0.8)
    if 0.02 < kd < 0.98:
        for i in range(12):
            u = (t * 1.4 + i * 0.37) % 1; sd = 1 if i % 2 else -1
            ell(c, PX + sd * (24 + 70 * u * (0.6 + 0.4 * (i % 3) / 2)), GY - 96 * math.sin(u * math.pi), 6, 5, "#8A5A34", 1 - u * 0.4)
    if 0.0 < kf < 1.0:
        for i in range(9):
            u = (t * 1.2 + i * 0.29) % 1
            ell(c, PX - 22 + 44 * ((i * 5) % 9) / 8, GY - 44 + (ytop - GY + 44) * u, 5, 4.5, "#8A5A34", 1 - 0.3 * u)
    # solucan konuk
    wx = 380 + 150 * math.sin(t * 0.45); solucan(c, wx, GY + 250, 1.0, t, flip=math.cos(t * 0.45) < 0)
    # tohum: elde -> cukura
    if dk <= 0:
        pass
    elif dk < 1:
        yy = lerp(252, SEEDY, dk * dk); sc = lerp(0.42, 0.95, ease_io(dk))
        tohum(c, PX, yy, sc, t, 0.4 * dk, "wow")
    else:
        ob = seg(t, drop0 + 0.8, drop0 + 1.1)
        asleep = t > x.at(2)
        tohum(c, PX, SEEDY + 4 * math.sin(ob * math.pi) * 0.0, 0.95, t, 0.0, "sleep" if asleep else "happy")
        if asleep: zzz(c, PX + 38, SEEDY - 40, t, 1.4)
    PXP = 736
    h_, sq_ = hop(t, x.at(0) + 0.3, 14, 0.5, 2)
    pamuk(c, PXP, PY, 0.8, t, "calm" if t > x.at(2) else "happy", "down" if t > x.at(2) else "point_r", x.m, h_, sq_)
    if dk <= 0:
        tohum(c, PX, 250 + 4 * math.sin(t * 3), 0.42, t, 0.1 * math.sin(t * 2), "happy")
    ttl(c, "Tohumu ekelim", 360, 70, 42, "#7A55C8", pop(t, 0.3, 0.45))
s1 = scene(L1, f1, gaps=[0.4, 0.5, 0.4], lead=0.5, tail=0.9, sfx=[(0, "whoosh"), (1, "boing"), (2, "ding")], wipe="#B07A44")

# ------------------------------------------------------------ 2) su ver, tohum uyansin
L2 = ["Tohum susadı! Ona su verelim.", "Damla damla, su toprağa iniyor.", "Tohum suyu içiyor ve uyanıyor!", "Bak, tohumun kabuğu çatladı!"]
def f2(x):
    c, t = x.c, x.t
    world(c, t, 0.3)
    pour = ease_io(seg(t, x.at(1) - 0.7, x.at(1) + 0.1)) * (1 - ease_io(seg(t, x.end(2) + 0.3, x.end(2) + 1.0)))
    wet = ease_io(seg(t, x.at(1) + 1.0, x.end(2)))
    pocket(c, 1.0)
    if wet > 0.02:
        ell(c, PX, SEEDY, 120 * wet, 130 * wet, "#2E1A0C", 0.34 * wet)
        ell(c, PX, SEEDY, 80 * wet, 90 * wet, "#2E1A0C", 0.22 * wet)
    ax = lerp(1250, 60, seg(t, 0, x.dur)); karinca(c, ax, GY + 92, 0.95, t, flip=True)
    wx = 360 + 120 * math.sin(t * 0.5 + 1); solucan(c, wx, GY + 285, 1.0, t, flip=math.cos(t * 0.5 + 1) < 0)
    drink = seg(t, x.at(2), x.end(2))
    mood = "sleep" if t < x.at(2) - 0.3 else "wow"
    crack = ease_out(seg(t, x.at(3) + 0.2, x.at(3) + 1.5))
    tohum(c, PX, SEEDY, 0.95 * (1 + 0.13 * drink) * (1 + 0.03 * math.sin(t * 9) * crack), t, 0.08 * math.sin(t * 10) * crack, mood, crack, 0.8 * drink + 0.2 * crack)
    if mood == "sleep": zzz(c, PX + 38, SEEDY - 40, t, 1.4)
    if wet > 0.05:
        for j in range(10):
            u = (t * 0.8 + j / 10) % 1
            kit.raindrop(c, PX + (j % 5 - 2) * 12, GY + 10 + (SEEDY - 60 - GY) * u, 0.32, "#2F6DB0", pour * (1 - u) * 0.95)
    if crack > 0.05:
        for j in range(6):
            a = j * 1.05 + 0.3
            kk = seg(t, x.at(3) + 0.3 + 0.07 * j, x.at(3) + 1.3)
            if 0 < kk < 1: curve(c, [(PX + math.cos(a) * 52, SEEDY + math.sin(a) * 60), (PX + math.cos(a) * 62, SEEDY + math.sin(a) * 70), (PX + math.cos(a) * 70, SEEDY + math.sin(a) * 78), (PX + math.cos(a) * 80, SEEDY + math.sin(a) * 88)], "#FFE680", 3.5, 1 - kk)
    PXP = 556
    pamuk(c, PXP, PY, 0.8, t, "surprise" if t > x.at(3) else "happy", "point_r", x.m)
    tip = sulama(c, PXP + 152, 258 + 2 * math.sin(t * 3), 0.85, 0.55 * pour, t)
    if pour > 0.15:
        for j in range(12):
            u = (t * 1.5 + j / 12) % 1
            dx = tip[0] + 6 * ((j * 5) % 3 - 1) + 14 * u; dy = tip[1] + (GY - 8 - tip[1]) * u ** 1.5
            kit.raindrop(c, dx, dy, 0.45, "#5BB6FF", pour)
    ttl(c, "Su verelim!", 300, 70, 42, "#2E8BFF", pop(t, 0.3, 0.45))
s2 = scene(L2, f2, gaps=[0.5, 0.5, 0.5, 0.4], lead=0.5, tail=1.0, sfx=[(0, "pop"), (1, "splash"), (2, "ding"), (3, "boing")], wipe="#2E9BFF")

# ------------------------------------------------------------ 3) kok, filiz, gece-gunduz (zaman atlamasi)
L3 = ["Önce kök aşağı doğru uzuyor.", "Sonra küçük bir filiz topraktan çıkıyor!", "Güneş battı, gece oldu, güneş yine doğdu.", "Filiz her gün biraz daha büyüyor."]
def f3(x):
    c, t = x.c, x.t
    a = seg(t, 0, x.at(2) - 0.1); b = seg(t, x.at(2) - 0.1, x.end(2) + 0.3); d_ = seg(t, x.end(2) + 0.3, x.end(3) + 0.4)
    ph = 0.18 + 0.18 * a + 0.66 * ease_io(b) + 0.28 * d_
    world(c, t, ph)
    night = sky_state(ph)[0]
    L = 190 * ease_io(seg(t, x.at(1), x.at(2) + 0.2)) + 70 * ease_io(seg(t, x.at(2), x.end(2))) + 70 * seg(t, x.end(2), x.end(3) + 0.3)
    rk = 0.55 * ease_io(seg(t, x.at(0) - 0.2, x.end(0) + 1.2)) + 0.3 * seg(t, x.at(2), x.end(3))
    tohum(c, PX, SEEDY + 10, lerp(0.95, 0.62, seg(L, 0, 120)), t, 0.0, "happy", 1.0)
    kok(c, PX, rk, t)
    bitki(c, PX, t, L, 2.0 * seg(L, 255, 335), seg(L, 170, 215) * (1 - seg(L, 265, 300)))
    grass_front(c, PX, t)
    lab = "1. gün" if ph < 0.5 else ("Gece" if ph < 1.0 else "2. gün")
    ttl(c, lab, 170, 72, 42, "#5B3FA8" if night < 0.6 else "#2A3A8C", 1.0)
    h2, s2_ = hop(t, x.at(1) + 0.7, 30, 0.5, 2)
    sleepy = night > 0.7
    pamuk(c, 560, PY, 0.8, t, "sleepy" if sleepy else ("surprise" if x.at(1) + 0.5 < t < x.end(1) + 0.8 else "happy"), "down", x.m, h2, s2_)
    if sleepy: zzz(c, 610, PY - 250, t, 1.3)
s3 = scene(L3, f3, gaps=[0.6, 0.5, 0.5, 0.4], lead=0.5, tail=1.1, sfx=[(0, "pop"), (1, "boing"), (2, "whoosh"), (3, "ding")], wipe="#5BC85A")

# ------------------------------------------------------------ 4) quiz 1: bitki ne ister?
L4 = ["Soru zamanı! Bitki büyümek için ne ister? Su mu, güneş mi, şapka mı?", "Evet! Bitki su ister, güneş ister. Şapka istemez!"]
def f4(x):
    c, t = x.c, x.t
    layer(c, "th_q1", lambda cc: bg_pastel(cc, "#DDF3FF", "#FFF4D0"))
    names = ("su", "güneş", "şapka"); icons = (ic_su, ic_gunes, ic_sapka)
    def dr(i, cx, cy, r, hl):
        icons[i](c, 0, -r * 0.2, r * 0.68)
        text(c, names[i], 0, r * 0.7, r * 0.34, ("#1F6FC0", "#C97A0A", "#8A6420")[i])
    quiz2(x, 0, 1, 3, [310, 640, 970], 410, 112, dr, (0, 1), ("Bitki ne ister?", "Su ve güneş!"), "#1F7AA8")
    ans = t > x.at(1)
    pamuk(c, 105, 712, 0.5, t, "laugh" if ans else ("think" if t > x.end(0) - 2 else "happy"), "up" if ans else "down", x.m)
    tospik(c, 1195, 708, 0.5, t, 0.0, "happy", True)
s4 = scene(L4, f4, gaps=[2.2, 0.6], lead=0.6, tail=1.0, sfx=[(1, "chime")], wipe="#FFC928")

# ------------------------------------------------------------ 5) fidan: yaprak say, parcalari tani
L5 = ["Bak, filiz fidan oldu! Yapraklarını sayalım.", "Bir, iki, üç, dört. Dört yaprağı var!", "Gövde bitkiyi dik tutar.", "Kökler su içer. Yapraklar güneşi yakalar."]
def f5(x):
    c, t = x.c, x.t
    world(c, t, 0.1)
    w1 = wt(x, 1, ["Bir,", "iki,", "üç,", "dört.", "Dört", "yaprağı", "var!"])
    w3 = wt(x, 3, ["Kökler", "su", "içer.", "Yapraklar", "güneşi", "yakalar."])
    L = lerp(250, 330, ease_io(seg(t, 0, x.at(1))))
    nl = 3.0 + ease_out(seg(t, 0.2, x.at(0) + 1.2))
    rk = lerp(0.6, 0.9, ease_io(seg(t, 0, x.at(0) + 1.0)))
    kok(c, PX, rk, t)
    top = bitki(c, PX, t, L, nl, 0.7)
    grass_front(c, PX, t)
    # sayma
    for i in range(4):
        tw = w1[i]
        h = SEEDY - LEAF_Y[i]; ax_, ay_ = stem_x(h, t), LEAF_Y[i]; ang = leaf_ang(i)
        cx_, cy_ = ax_ + 0.52 * LEAFLEN * math.cos(ang), ay_ + 0.52 * LEAFLEN * math.sin(ang)
        halka(c, cx_, cy_, 72, 46, t, vis(t, tw, tw + 0.9), "#FF8A00")
        tx_, ty_ = leaf_tip(L, t, i, LEAFLEN)
        rozet(c, tx_ + (28 if i % 2 == 0 else -28), ty_ - 24, i + 1, pop(t, tw, 0.4), RB[(i + 1) % 6], 30, 42)
    if t > w1[3] + 0.3 and t < x.at(2):
        pass
    # etiketler
    tk = pop(t, x.at(2) + 0.35, 0.45)
    etiket(c, "gövde", 1085, 330, stem_x(SEEDY - 300, t) + 6, 300, tk, "#2E9B5A")
    kp = kok_pts(PX, rk)[0]
    etiket(c, "kök", 1060, 620, kp[9][0] + 4, kp[9][1], pop(t, w3[0], 0.45), "#A0682A")
    lt = leaf_tip(L, t, 2, 0.7 * LEAFLEN)
    etiket(c, "yaprak", 1090, 170, lt[0], lt[1], pop(t, w3[3], 0.45), "#2E9B5A")
    # su yukari cikar (kok -> yaprak)
    if w3[1] <= t < w3[3] + 0.4:
        for j in range(7):
            u = ((t - w3[1]) * 0.5 + j / 7) % 1
            hh = -140 + u * (L + 140)
            xx = stem_x(max(hh, 0), t, PX) if hh > 0 else PX + 8 * math.sin(((-hh) / 170) * 3.1)
            ell(c, xx, SEEDY - hh, 6, 6, "#7CC4FF", 0.95, "#FFFFFF", 2)
    if t >= w3[3]:
        for i in range(4):
            tx_, ty_ = leaf_tip(L, t, i, 0.8 * LEAFLEN)
            twinkle(c, t, tx_ + (14 if i % 2 == 0 else -14), ty_ - 20, 15, "#FFF3A0", i)
    pamuk(c, 560, PY, 0.8, t, "laugh" if t > w1[3] else "happy", "point_r" if t < w1[3] + 1.5 else "up", x.m)
    fishbowl(x.f, 120, 470, 50, t)
    ttl(c, "Fidan", 220, 70, 46, "#2E9B5A", pop(t, 0.3, 0.45))
s5 = scene(L5, f5, gaps=[0.5, 0.6, 0.5, 0.4], lead=0.5, tail=1.0, sfx=[(0, "pop"), (1, "ding"), (3, "chime")], wipe="#2EC27E")

# ------------------------------------------------------------ 6) siralama oyunu
L6 = ["Sıra oyunu! Bitki hangi sırayla büyür?", "Birinci sırada tohum var.", "İkinci sırada filiz.", "Üçüncü sırada fidan.", "Dördüncü sırada kocaman bir çiçek! Aferin!"]
STG = ["tohum", "filiz", "fidan", "çiçek"]
SLX = [230, 510, 790, 1070]; SLY = 292; CR = 100
START = {3: (250, 548), 0: (520, 548), 2: (790, 548), 1: (1060, 548)}
def f6(x):
    c, t = x.c, x.t
    layer(c, "th_q6", lambda cc: bg_pastel(cc, "#E3F5FF", "#FFF2D9"))
    tdone = x.at(4) + 1.2
    for i in range(4):
        k = pop(t, 0.3 + 0.1 * i, 0.45)
        if k <= 0.03: continue
        placed = t >= x.at(i + 1) + 1.15
        c.save(); c.translate(SLX[i], SLY); c.scale(k, k)
        ell(c, 0, 0, CR + 14, CR + 14, "#FFFFFF", 0.55)
        c.new_path(); c.arc(0, 0, CR + 14, 0, 6.2832); col(c, "#B8AEDD" if not placed else "#2EC27E", 0.95); c.set_line_width(5); c.set_dash([13, 10], t * 12); c.stroke(); c.set_dash([])
        if not placed:
            text(c, "?", 0, 34, 100, "#C6BDE6", "#FFFFFF", 4)
        c.restore()
    for i in range(4):
        t0 = x.at(i + 1) + 0.15
        sx_, sy_ = START[i]; k = seg(t, t0, t0 + 1.0)
        if k <= 0:
            px, py = sx_, sy_ + 6 * math.sin(t * 2.5 + i)
        elif k < 1:
            px, py = fly(k, (sx_, sy_), (SLX[i], SLY), 150)
        else:
            px, py = SLX[i], SLY
        pk = pop(t, 0.5 + 0.12 * i, 0.5)
        placed = k >= 1
        scl = 1.0 + (0.08 * abs(math.sin((t - t0 - 1.0) * 6)) if (placed and t < t0 + 1.8) else 0.0)
        if card(c, px, py, CR * scl, pk, "#FFF7E8", "#2EC27E" if placed else "#FFB800"):
            c.save(); c.translate(px, py); c.scale(pk, pk)
            ic_stage(c, i, 0, -4, CR * 0.88)
            c.restore()
            text(c, STG[i], px, py + CR + 38, 38, "#5B3FA8", "#FFFFFF", 5, a=pk)
        if placed:
            rozet(c, px - 78, py - 78, i + 1, pop(t, t0 + 1.0, 0.4), RB[(i * 2 + 1) % 6], 30, 42)
    if t > tdone - 0.2:
        for i in range(3):
            k = pop(t, tdone + 0.15 * i, 0.4)
            if k > 0.03:
                ax_ = (SLX[i] + SLX[i + 1]) / 2
                c.save(); c.translate(ax_, SLY); c.scale(k, k)
                rrect(c, -34, -9, 50, 18, 6, "#7A55C8"); poly(c, [(12, -26), (42, 0), (12, 26)], "#7A55C8")
                c.restore()
        confetti(c, t - tdone, 640, 330, 60, seed=61)
    q = "Hangisi önce?" if t < tdone else "Tohumdan çiçeğe!"
    ttl(c, q, W / 2, 98, 58, "#E0457B" if t < tdone else "#1F9E5A", pop(t, 0.3, 0.45) if t < tdone else pop(t, tdone, 0.45))
    if t > x.end(0) and t < x.at(1) + 0.3:
        dots(c, t, x.end(0), 640, 440, "#7A55C8", 3, 0.4)
    last = t > tdone
    pamuk(c, 105, 712, 0.5, t, "laugh" if last else ("think" if t < x.at(1) else "happy"), "up" if last else "down", x.m)
    tospik(c, 1195, 708, 0.5, t, 0.0, "happy", True)
s6 = scene(L6, f6, gaps=[0.7, 0.8, 0.8, 0.8, 0.4], lead=0.6, tail=1.0, sfx=[(1, "whoosh"), (2, "whoosh"), (3, "whoosh"), (4, "chime")], wipe="#FF9F43")

# ------------------------------------------------------------ 7) cicek acar: tac yapragi say, kelebek konar
L7 = ["Bak, tomurcuk açılıyor! Taç yapraklarını sayalım.", "Bir, iki, üç, dört, beş. Beş taç yaprağı var!", "Çiçek kocaman oldu. Çok güzel kokuyor!", "Bir kelebek geldi. Çiçeğin üstüne kondu!"]
def f7(x):
    c, t = x.c, x.t
    w1 = wt(x, 1, ["Bir,", "iki,", "üç,", "dört,", "beş.", "Beş", "taç", "yaprağı", "var!"])
    world(c, t, 0.43)
    LL = lerp(330, 370, ease_io(seg(t, 0, x.at(0) + 1.5)))
    kok(c, PX, 1.0, t)
    top = bitki(c, PX, t, LL, 4.0, 0.0)
    tx_, ty_ = top
    R = 78
    TP = [w1[i] for i in range(5)]
    pk = [pop(t, TP[i], 0.5) for i in range(5)]
    bud = seg(t, 0.2, x.at(0) + 1.2) * (1 - seg(t, TP[0] - 0.05, TP[0] + 0.25))
    tomurcuk(c, tx_, ty_, bud, t)
    fk = seg(t, w1[4], w1[4] + 0.9)
    cicek(c, tx_, ty_, R, pk, "#FF6BA8", t, fk)
    grass_front(c, PX, t)
    for i in range(5):
        px_, py_ = petal_xy(tx_, ty_, R, i, 5)
        if t >= TP[i]:
            rozet(c, px_, py_, i + 1, pop(t, TP[i], 0.4), RB[(i + 1) % 6], 28, 38)
    # koku: kalpler
    if t > x.at(2):
        for i in range(6):
            u = ((t - x.at(2)) * 0.45 + i / 6) % 1
            kit.heart(c, tx_ + 50 * math.sin(i * 2.1 + u * 3) + (i - 3) * 14, ty_ - 30 - 120 * u, 0.28 * math.sin(u * math.pi), ("#FF6B8B", "#FF9FC0", "#FFB4D0")[i % 3])
    # kelebek
    kk = ease_io(seg(t, x.at(3) - 0.2, x.at(3) + 2.0))
    if kk > 0:
        bx = lerp(1330, tx_ + 66, kk) + 70 * math.sin(kk * 9) * (1 - kk)
        by = lerp(110, ty_ - 6, kk) + 40 * math.cos(kk * 7) * (1 - kk)
        kel(c, bx, by, 1.15, t, "#FFB443", seg(kk, 0.85, 1.0))
        if kk >= 1: ell(c, tx_ + 66, ty_ + 18, 14, 6, "#000000", 0.0)
    last = t > x.at(3) + 2.0
    pamuk(c, 560, PY, 0.8, t, "laugh" if (last or t > x.at(2)) else "happy", "up" if last else ("point_r" if t < w1[4] + 0.5 else "belly"), x.m)
    tospik(c, 1130, PY + 4, 0.62, t, 0.0, "happy", True)
    ttl(c, "Çiçek açtı!", 300, 70, 44, "#E0457B", pop(t, 0.3, 0.45))
    if last: confetti(c, t - x.at(3) - 2.0, tx_, ty_, 40, seed=71)
s7 = scene(L7, f7, gaps=[0.6, 0.6, 0.5, 0.4], lead=0.5, tail=1.1, sfx=[(0, "pop"), (1, "ding"), (3, "chime")], wipe="#FF8FB1")

# ------------------------------------------------------------ 8) quiz 2: kok nerede?
L8 = ["Bir soru daha! Çiçeğin hangi kısmı toprağın altında?", "Evet! Kök toprağın altındadır. Kök, bitkiyi tutar ve su içer."]
def f8(x):
    c, t = x.c, x.t
    layer(c, "th_q8", lambda cc: bg_pastel(cc, "#E8F8D8", "#FFF3D6"))
    names = ("yaprak", "kök", "taç yaprak"); icons = (ic_yaprak, ic_kok, ic_tac)
    def dr(i, cx, cy, r, hl):
        icons[i](c, 0, -r * 0.22, r * 0.66)
        text(c, names[i], 0, r * 0.7, r * (0.3 if i == 2 else 0.34), ("#1F8A3A", "#A0682A", "#D0457E")[i])
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 410, 112, dr, 1, None, "Toprağın altında hangisi?", "#1F7AA8", 0)
    ans = t > x.at(1)
    pamuk(c, 105, 712, 0.5, t, "laugh" if ans else ("think" if t > x.end(0) - 1.5 else "happy"), "up" if ans else "down", x.m)
    fishbowl(x.f, 1190, 640, 46, t)
s8 = scene(L8, f8, gaps=[2.0, 0.6], lead=0.6, tail=1.0, sfx=[(1, "chime")], wipe="#2E9BFF")

# ------------------------------------------------------------ 9) tekerleme: dort pencere
L9 = ["Haydi, tohum tekerlemesini söyleyelim!", "Küçük tohum toprakta, uyuyor uyuyor.", "Yağmur yağdı, su içti, uyanıyor uyanıyor.", "Güneş güldü, filiz çıktı, uzuyor uzuyor.", "Çiçek açtı rengarenk, gülüyor gülüyor!"]
WX0 = [85, 385, 685, 985]; WW = 250; WYT = 108
WLAB = ["uyuyor", "uyanıyor", "uzuyor", "gülüyor"]
def f9(x):
    c, t = x.c, x.t
    layer(c, "th_q9", lambda cc: bg_pastel(cc, "#FFEFD8", "#E6F4FF"))
    for i in range(4):
        li = i + 1
        act = x.at(li) <= t < x.end(li) + 0.5
        k = pop(t, 0.3 + 0.12 * i, 0.5)
        if k <= 0.03: continue
        bob = -8 * abs(math.sin((t - x.at(li)) * 7)) if act else 0.0
        c.save(); cx_ = WX0[i] + WW / 2; cy_ = WYT + 200
        c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_ + bob)
        h = mini(c, WX0[i], WYT, WW, i, t, 1.0 if act else 0.0)
        c.restore()
        lk = pop(t, x.at(li), 0.45)
        text(c, WLAB[i], WX0[i] + WW / 2, WYT + 532 * WW / 340.0 + 52, 40 * (0.9 + 0.2 * lk), RB[(i * 2 + 1) % 6], "#FFFFFF", 6, a=min(1.0, k))
    if t > x.at(1):
        for k_ in range(3):
            u_ = (t * 0.7 + k_ / 3) % 1
            text(c, "♪♫"[k_ % 2], 330 + k_ * 310, 570 - 90 * u_, 46, "#FFE066", "#7A4B22", 3, a=1 - u_)
    ttl(c, "Tohum tekerlemesi", W / 2, 66, 44, "#7A55C8", pop(t, 0.3, 0.45))
    h_, sq_ = hop(t, x.at(1), 26, 0.5, 8)
    fin = t > x.end(4)
    pamuk(c, 640, 716, 0.42, t, "laugh" if (fin or t > x.at(1)) else "happy", "up" if (fin or int(t * 2) % 2 == 0) else "wave", x.m, h_ if t < x.end(4) else 0, sq_ if t < x.end(4) else 0)
    if t > x.end(4) + 0.1: confetti(c, t - x.end(4) - 0.1, 640, 300, 50, seed=91)
s9 = scene(L9, f9, gaps=[0.6, 0.5, 0.5, 0.5, 0.4], lead=0.5, tail=1.2, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "chime")], wipe="#9B5DE5")

# ------------------------------------------------------------ 10) kapanis
s10 = outro_scene(["Tohum su ve güneşle çiçek oldu. Aferin sana!", "Hoşça kalın!"], "bahar")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
EPISODES = [("20261230_u1_tohum", SCENES, 1280, 720, 20261231)]


def cover(f):
    c = f.c
    outdoor(c, 1.0, "bahar", sun_xy=(1160, 250))
    # buyuk cicek
    fx, fy = 905, 430
    pts = [(fx + 8 * math.sin(i * 0.5), 740 - i * 28.2) for i in range(12)]
    O._tube(c, pts, 20, 16, GREEN, GREEN_D, 4)
    leaf2(c, fx + 4, 700, -0.45, 210, 1.0); leaf2(c, fx - 2, 640, math.pi + 0.45, 190, 1.0)
    pcols = "#FF6BA8"
    cicek(c, fx, fy, 150, [1.0] * 6, pcols, 1.0, 1.0)
    for i in range(6):
        twinkle(c, 1.0 + i * 0.4, fx + math.cos(i * 1.05) * 250, fy + math.sin(i * 1.05) * 190, 18, "#FFF3A0", i)
    tohum(c, 505, 590, 1.2, 1.0, 0.0, "happy", 0.0, 0.7)
    pamuk(c, 215, 712, 1.1, 1.0, "laugh", "up", 0.6)
    kel(c, 650, 330, 1.8, 1.0, "#FFB443", 0.0)
COVERS = {"20261230_u1_tohum": cover}
