"""28 Aralik - uzun video C: Copleri Ayiralim (Geri Donusum). Park panoramasi, istasyon, tasima bandi, quiz, esleme, sarki."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from ortak import _X
from obj_geri import *
import kit

GRN = "#1F8A5B"

# ------------------------------------------------------------ yardimcilar
def track(t, pts):
    """pts=[(t0,v0),(t1,v1)...]; aralarda yumusak gecis, disinda sabit"""
    if t <= pts[0][0]: return pts[0][1]
    for (ta, va), (tb, vb) in zip(pts, pts[1:]):
        if t <= tb: return lerp(va, vb, ease_io(seg(t, ta, tb)))
    return pts[-1][1]

def bump(t, lands, amp=16, dur=0.45):
    b = 0.0
    for tl in lands:
        u = (t - tl) / dur
        if 0 <= u < 1: b = max(b, amp * math.sin(u * math.pi) * (1 - u))
    return b

def throw(x, li, items, src, dst, h=200, step=None, first=0.25, dur=0.8, s0=0.9, s1=0.6, spin=3.0):
    """li. cumle sirasinda esyalari src'den dst'ye atar; dst kutu agzinin biraz ustu. Kutu on govdesinden ONCE cizilmeli.
    Doner: inis zamanlari"""
    c, t = x.c, x.t
    d = x.cues.lens[li]; t0 = x.at(li) + first
    step = step or max(0.75, (d - first - dur * 0.3) / max(1, len(items)))
    lands = []
    for j, key in enumerate(items):
        ts = t0 + j * step; tl = ts + dur; lands.append(tl)
        k = (t - ts) / dur
        if 0 <= k < 1:
            px, py = fly(k, src, dst, h)
            sc = lerp(s0, s1, ease_io(k)) * (0.4 + 0.6 * min(1.0, k * 5))
            esya(c, key, px, py, sc, k * spin * (1 if j % 2 else -1))
        elif 1 <= k < 1.35:
            u = (k - 1) / 0.35
            esya(c, key, dst[0], dst[1] + 150 * u, s1 * (1 - 0.35 * u), spin * (1 if j % 2 else -1))
    return lands

# ------------------------------------------------------------ panorama
LIT_W = [760, 1110, 1460, 1810]
LIT_K = ["gazete", "sise", "kavanoz", "muz"]
LIT_R = [0.12, 1.45, 0.8, 0.0]
LIT_Y = [668, 678, 664, 664]
PX1 = 420
SCR = [w - (PX1 + 170) for w in LIT_W]       # [170, 520, 870, 1220]
SACK = (290, 692)

def pano(c, scroll, t):
    layer(c, "g_pfar", pano_far, w=1800, h=720, dx=-scroll * 0.35)
    layer(c, "g_pnear", pano_near, w=2560, h=720, dx=-scroll)
    for cx_, cy_, sc_, v_ in ((150, 110, 1.0, 9), (520, 210, 0.7, 6), (900, 80, 0.8, 8)):
        xx = (cx_ + t * v_ - scroll * 0.2) % (W + 340) - 170
        kit.cloud(c, xx, cy_, sc_, 0.92)

def litter(c, scroll, tp):
    for i in range(4):
        if tp[i] is not None and tp[i] <= 0: continue
        sx = LIT_W[i] - scroll
        if -160 < sx < 1440:
            shadow(c, sx, 690, 46, 0.18)
            esya(c, LIT_K[i], sx, LIT_Y[i], 1.0, LIT_R[i])

# ------------------------------------------------------------ 0) acilis
L0 = ["Merhaba! Ben Pamuk.", "Bugün çöpleri ayırmayı öğreneceğiz!", "Hazır mısın? Haydi, parka gidelim!"]
def f0(x):
    c, t = x.c, x.t
    c.save(); camera(c, 1.10 - 0.10 * ease_io(seg(t, 0, 3.0)), 640, 430)
    pano(c, 0.0, t)
    litter(c, 0.0, [None] * 4)
    lift, sq = hop(t, 1.0, 70, 0.6, 2)
    pamuk(c, 330, 690, 1.0, t, "happy", "wave", x.m, lift, sq)
    wi = 1 - ease_out(seg(t, 0.3, 2.4))
    tospik(c, 110 - 330 * wi, 690, 0.8, t, 0.0, walk=(t * 9 if wi > 0.01 else None))
    fishbowl(x.f, 935, 612, 60, t)
    c.restore()
    plate_text(c, "Çöpleri Ayıralım", 640, 128, 88, GRN, pop(t, 0.3, 0.6))
    plate_text(c, "Geri Dönüşüm", 640, 214, 44, "#2E7BE8", pop(t, 1.4, 0.5))
s0 = scene(L0, f0, gaps=[0.5, 0.6, 0.5], lead=1.2, tail=1.0, sfx=[(0.35, "pop"), (1.4, "ding")], wipe="#6BCB5B")

# ------------------------------------------------------------ 1) parkta cop toplama (kaydirmali panorama)
L1 = ["Aaa, bak! Parkta çöpler var.", "Çöpü yere atmak doğayı üzer.", "Haydi, çöpleri toplayalım!",
      "Önce şu gazeteyi alalım.", "Sonra plastik şişeyi.", "Cam kavanozu da alalım.", "Bir de muz kabuğu!",
      "Hepsini topladık. Park tertemiz oldu!"]
def f1(x):
    c, t = x.c, x.t
    pts = [(0.0, 0.0), (x.at(2) + 1.0, 0.0)]
    for i in range(4):
        pts.append((x.at(3 + i) - 0.1, SCR[i]))
        if i < 3: pts.append((x.at(3 + i) + 1.15, SCR[i]))
    sc_ = track(t, pts)
    moving = abs(track(t + 0.06, pts) - track(t - 0.06, pts)) > 0.15
    tp = [x.at(3 + i) + 0.25 for i in range(4)]            # toplama baslangici
    pano(c, sc_, t)
    litter(c, sc_, [-1 if t >= tp[i] else None for i in range(4)])     # toplananlar cizilmez
    done = sum(1 for i in range(4) if t >= tp[i] + 0.75)
    lands = [tp[i] + 0.75 for i in range(4)]
    torba(c, SACK[0], SACK[1], 0.8, done / 4.0, bounce=bump(t, lands, 10))
    for i in range(4):
        k = (t - tp[i]) / 0.75
        if 0 <= k < 1:
            sx = LIT_W[i] - track(tp[i], pts)
            px, py = fly(k, (sx, LIT_Y[i]), (SACK[0], SACK[1] - 110), 170)
            esya(c, LIT_K[i], px, py, lerp(1.0, 0.5, ease_io(k)), LIT_R[i] + k * 4 * (1 if i % 2 else -1))
    if done:
        sayi_balon(c, done, SACK[0], SACK[1] - 190, 30, "#E0457B", pop(t, lands[done - 1], 0.4))
    picking = any(tp[i] - 0.1 < t < tp[i] + 0.9 for i in range(4))
    sad = x.at(1) < t < x.at(2) - 0.2
    clean = t > x.at(7)
    pw = (t * 9) if moving else None
    lift, sq = hop(t, x.at(7) + 0.3, 50, 0.5, 2) if clean else (0, 0)
    pamuk(c, PX1, 690, 1.0, t, "sad" if sad else ("laugh" if clean else "happy"),
          "point_r" if picking else ("up" if clean else "down"), x.m, lift, sq, walk=pw)
    tospik(c, 105, 690, 0.62, t, 0.0, walk=(t * 9 if moving else None))
    if clean:
        for k_ in range(6):
            u_ = ((t - x.at(7)) * 0.5 + k_ / 6) % 1
            kit.heart(c, 360 + k_ * 100 + 14 * math.sin(t * 2 + k_), 520 - 260 * u_, 0.28, ("#FF6B8B", "#FF9F1C", "#2EC27E")[k_ % 3])
        for k_ in range(5): twinkle(c, t, 640 + math.cos(t + k_ * 1.3) * 380, 420 + math.sin(t * 1.2 + k_) * 90, 20, "#FFF3A0", k_)
        plate_text(c, "Tertemiz!", 640, 128, 90, GRN, pop(t, x.at(7) + 0.2, 0.6))
s1 = scene(L1, f1, gaps=[0.4, 0.5, 1.2, 1.1, 1.1, 1.1, 1.1, 0.5], lead=0.6, tail=1.2,
           sfx=[(3, "pop"), (4, "pop"), (5, "pop"), (6, "pop"), (7, "chime")], wipe="#6BCB5B")

# ------------------------------------------------------------ 2) istasyon: dort kutu
ITEMS2 = [("gazete", "defter"), ("sise", "yogurt"), ("kavanoz", "camsise"), ("muz", "elma")]
L2 = ["Bak, burada dört renkli kutu var!", "Bir, iki, üç, dört!", "Mavi kutuya kâğıt atarız.", "Sarı kutuya plastik atarız.",
      "Yeşil kutuya cam atarız.", "Kahverengi kutuya meyve ve sebze kabuklarını atarız."]
def f2(x):
    c, t = x.c, x.t
    d = x.cues.lens[1]
    n = sum(1 for j in range(4) if t >= x.at(1) + d * (0.04 + j * 0.23))
    focus = -1
    for j in range(4):
        if t >= x.at(2 + j) - 0.1: focus = j
    if t > x.end(5) + 0.6: focus = -1
    z = track(t, [(x.at(2) - 0.5, 1.0), (x.at(2) + 0.4, 1.2), (x.end(5) + 0.4, 1.2), (x.end(5) + 1.4, 1.0)])
    fpts = [(x.at(2) - 0.5, 640.0), (x.at(2) + 0.4, BX[0])]
    for j in range(1, 4):
        fpts += [(x.at(2 + j) - 0.2, BX[j - 1]), (x.at(2 + j) + 0.5, BX[j])]
    fpts += [(x.end(5) + 0.4, BX[3]), (x.end(5) + 1.4, 640.0)]
    c.save(); camera(c, z, track(t, fpts), 420)
    layer(c, "g_ist", istasyon_bg)
    for j, kind in enumerate(KEYS):
        k = pop(t, 0.4 + 0.25 * j, 0.5)
        if k < 0.03: continue
        hl = 1.0 if focus == j else 0.0
        cnt = t >= x.at(1) + d * (0.04 + j * 0.23)
        bn = bump(t, [x.at(1) + d * (0.04 + j * 0.23)], 22) if cnt else 0.0
        ok = ease_io(seg(t, x.at(2 + j) - 0.1, x.at(2 + j) + 0.5)) if focus == j else 0.0
        kutu(c, BX[j], 640, 1.0 * k, kind, open_k=ok, hl=hl, t=t, bounce=bn, part="back")
        if t > x.at(2 + j) + 0.35:
            for q, key in enumerate(ITEMS2[j]):
                kk = pop(t, x.at(2 + j) + 0.35 + 0.25 * q, 0.5)
                if kk > 0.03:
                    esya(c, key, BX[j] - 44 + 88 * q, 268 + 10 * math.sin(t * 3 + q + j), 0.85 * kk, 0.1 * (q - 0.5) * 2)
        kutu(c, BX[j], 640, 1.0 * k, kind, open_k=ok, hl=hl, t=t, bounce=bn, part="front")
        if cnt:
            sayi_balon(c, j + 1, BX[j], 178, 28, BCOL[kind], pop(t, x.at(1) + d * (0.04 + j * 0.23), 0.35))
    pm = "wave" if t < x.at(1) else "point_r"
    pamuk(c, 95, 692, 0.62, t, "happy", pm, x.m)
    tospik(c, 1225, 692, 0.5, t, 0.0, flip=True)
    c.restore()
s2 = scene(L2, f2, gaps=[0.5, 0.7, 0.7, 0.7, 0.7, 0.5], tail=1.2, sfx=[(0, "pop"), (1, "pop"), (2, "ding"), (3, "ding"), (4, "ding"), (5, "ding")], wipe="#2EB872")

# ------------------------------------------------------------ 3) mavi kutu: kagit
L3 = ["Önce mavi kutu. Kâğıtlar buraya gider.", "Gazete, defter ve buruşuk kâğıt mavi kutuya!", "Kâğıt ağaçlardan yapılır.", "Kâğıdı geri dönüştürürsek ağaçları koruruz!"]
def f3(x):
    c, t = x.c, x.t
    BXY = (860, 690); bs = 1.25
    c.save(); camera(c, 1.0 + 0.05 * ease_io(seg(t, 0, x.dur)), 700, 430)
    outdoor(c, t, "sabah", ground=470, sun_xy=(150, 120))
    flowers(c, t, ((60, 676, "#FF6B8B"), (560, 706, "#FFFFFF"), (700, 680, "#FFD93B")))
    g = ease_out(seg(t, x.at(3) - 0.2, x.at(3) + 1.8))
    tk = lerp(0.35, 1.05, g)
    kit.tree(c, 1150, 700, tk, t)
    if g > 0.05:
        for q in range(5): twinkle(c, t, 1150 + math.cos(t * 1.1 + q * 1.3) * 150, 410 + math.sin(t * 1.3 + q) * 120 * g, 18, "#FFF3A0", q)
    op = track(t, [(x.at(1) - 0.3, 0.0), (x.at(1) + 0.2, 1.0), (x.end(1) + 0.9, 1.0), (x.end(1) + 1.5, 0.0)])
    kutu(c, BXY[0], BXY[1], bs, "kagit", open_k=op, t=t, bounce=0, part="back")
    lands = throw(x, 1, ["gazete", "defter", "topu"], (500, 560), (BXY[0] - 10, BXY[1] - 250 * bs - 20), h=190)
    bn = bump(t, [l + 0.15 for l in lands], 18)
    kutu(c, BXY[0], BXY[1], bs, "kagit", open_k=op, t=t, bounce=bn, part="front")
    thr = x.at(1) < t < x.end(1) + 0.3
    lift, sq = hop(t, x.at(3) + 1.6, 40, 0.5, 2)
    pamuk(c, 330, 690, 1.0, t, "laugh" if t > x.at(3) + 1.6 else "happy", "point_r" if thr else ("up" if t > x.at(3) + 1.6 else "wave"), x.m, lift, sq)
    tospik(c, 120, 692, 0.7, t, 0.0)
    c.restore()
    tag(x, 0, "Mavi Kutu: Kâğıt", BTXT["kagit"], 72)
s3 = scene(L3, f3, gaps=[0.5, 0.5, 0.5, 0.5], tail=1.0, sfx=[(0, "pop"), (1, "boing"), (3, "chime")], wipe="#2E7BE8")

# ------------------------------------------------------------ 4) sari kutu: plastik (plaj, Mavis)
L4 = ["Şimdi sarı kutu. Plastikler buraya gider.", "Su şişesi ve yoğurt kabı sarı kutuya!", "Plastik denize ve toprağa karışmasın.", "Maviş temiz denizde yüzmek istiyor!"]
def f4(x):
    c, t = x.c, x.t
    BXY = (790, 690); bs = 1.25
    c.save(); camera(c, 1.0 + 0.04 * ease_io(seg(t, 0, x.dur)), 640, 420)
    layer(c, "g_plaj", plaj_bg)
    for i, (cx_, cy_, sc_, v_) in enumerate(((200, 100, 1.0, 10), (700, 170, 0.7, 7), (1050, 70, 0.8, 9))):
        kit.cloud(c, (cx_ + t * v_) % (W + 340) - 170, cy_, sc_, 0.9)
    # deniz: Mavis
    bob = 6 * math.sin(t * 1.6)
    leap = 0.0
    if t > x.at(3) + 0.4:
        u = (t - x.at(3) - 0.4) / 1.3
        if 0 <= u < 1: leap = 4 * 110 * u * (1 - u)
    fx = 1000 + 90 * math.sin(t * 0.7)
    kit.fish(x.f, fx, 420 + bob - leap, 0.42, "#2E9BFF", t, flip=math.cos(t * 0.7) < 0, fin="#7FD4FF")
    for q in range(4):
        u_ = (t * 0.5 + q * 0.27) % 1
        ell(c, fx + 40 + 10 * math.sin(t * 3 + q), 410 - 60 * u_, 5 + q % 2 * 3, 5 + q % 2 * 3, "#FFFFFF", 0.7 * (1 - u_))
    if x.at(2) < t < x.at(3):
        # denizde yuzen sise (once)
        sbx = 520 + 20 * math.sin(t * 1.2)
        sise(c, sbx, 405 + 5 * math.sin(t * 2.0), 0.7, 1.3)
        k_ = pop(t, x.at(2) + 0.2, 0.4)
        if k_ > 0.03:
            c.save(); c.translate(sbx + 70, 350); c.scale(k_, k_)
            ell(c, 0, 0, 24, 24, "#FF4D6D", 1, "#FFFFFF", 5); col(c, "#FFFFFF"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.move_to(-9, -9); c.line_to(9, 9); c.move_to(9, -9); c.line_to(-9, 9); c.stroke()
            c.restore()
    if t > x.at(3):
        for q in range(7): twinkle(c, t, 420 + q * 130 + 16 * math.sin(t * 2 + q), 380 + 40 * math.sin(t * 1.5 + q * 2), 16, "#FFFFFF", q)
    op = track(t, [(x.at(1) - 0.3, 0.0), (x.at(1) + 0.2, 1.0), (x.end(1) + 0.9, 1.0), (x.end(1) + 1.5, 0.0)])
    kutu(c, BXY[0], BXY[1], bs, "plastik", open_k=op, t=t, part="back")
    lands = throw(x, 1, ["sise", "yogurt"], (480, 560), (BXY[0] - 10, BXY[1] - 250 * bs - 20), h=190)
    bn = bump(t, [l + 0.15 for l in lands], 18)
    kutu(c, BXY[0], BXY[1], bs, "plastik", open_k=op, t=t, bounce=bn, part="front")
    thr = x.at(1) < t < x.end(1) + 0.3
    pamuk(c, 300, 690, 1.0, t, "happy", "point_r" if thr else "wave", x.m)
    tospik(c, 100, 692, 0.7, t, 0.0)
    c.restore()
    tag(x, 0, "Sarı Kutu: Plastik", BTXT["plastik"], 72)
s4 = scene(L4, f4, gaps=[0.5, 0.5, 0.6, 0.5], tail=1.0, sfx=[(0, "pop"), (1, "boing"), (3, "splash")], wipe="#F7C21B")

# ------------------------------------------------------------ 5) yesil kutu: cam (mutfak, dikkat)
L5 = ["Şimdi yeşil kutu. Camlar buraya gider.", "Kavanoz ve cam şişe yeşil kutuya!", "Cam kırılabilir, o yüzden dikkatli tutarız.", "Kırık cama dokunma. Büyüklerden yardım iste!"]
def bg_mutfak(cc):
    bg_room(cc, ("#FFF0D6", "#FFE2B5"), ("#C99A6A", "#A87B4A"), 590)
    window(cc, 90, 90, 200, 190)
    rrect(cc, 360, 300, 440, 16, 6, "#B07A45", 1, "#7A4E24", 4)
    for k, jx in enumerate((420, 520, 620, 720)):
        kavanoz(cc, jx, 270, 0.62 if k % 2 == 0 else 0.5, 0)
    rrect(cc, 360, 150, 440, 16, 6, "#B07A45", 1, "#7A4E24", 4)
    for k, (jx, cl) in enumerate(((430, "#FF8FB1"), (520, "#FFD43B"), (610, "#7FD4FF"), (700, "#B9F2A0"))):
        rrect(cc, jx - 28, 96, 56, 54, 10, cl, 1, "#FFFFFF", 3)
    rrect(cc, 0, 600, W, 120, 0, "#8A5A32", 0.0)
def f5(x):
    c, t = x.c, x.t
    BXY = (880, 690); bs = 1.25
    c.save(); camera(c, 1.0 + 0.04 * ease_io(seg(t, 0, x.dur)), 640, 430)
    layer(c, "g_mutfak", bg_mutfak)
    op = track(t, [(x.at(1) - 0.3, 0.0), (x.at(1) + 0.2, 1.0), (x.end(1) + 0.9, 1.0), (x.end(1) + 1.5, 0.0)])
    kutu(c, BXY[0], BXY[1], bs, "cam", open_k=op, t=t, part="back")
    lands = throw(x, 1, ["kavanoz", "camsise"], (500, 560), (BXY[0] - 10, BXY[1] - 250 * bs - 20), h=130, dur=1.0, step=1.3, spin=0.8)
    bn = bump(t, [l + 0.15 for l in lands], 14)
    kutu(c, BXY[0], BXY[1], bs, "cam", open_k=op, t=t, bounce=bn, part="front")
    for l in lands:
        if 0 < t - l < 0.7:
            for q in range(4): twinkle(c, t, BXY[0] - 10 + math.cos(q * 1.6 + t) * 70, BXY[1] - 330 + math.sin(q * 1.6 + t) * 40, 14, "#FFFFFF", q)
    dk = pop(t, x.at(2) + 0.2, 0.5)
    if dk > 0.03 and t < x.at(3) + 0.1: dikkat(c, 150, 390, 1.15 + 0.06 * math.sin(t * 5), dk)
    if t > x.at(3):
        dikkat(c, 640, 470, 1.3 + 0.07 * math.sin(t * 5), pop(t, x.at(3) + 0.1, 0.5))
    thr = x.at(1) < t < x.end(1) + 0.3
    pamuk(c, 340, 690, 1.0, t, "think" if x.at(3) - 0.2 < t else "happy", "point_r" if thr else ("hold" if t > x.at(3) else "wave"), x.m)
    tospik(c, 120, 692, 0.7, t, 0.0)
    c.restore()
    tag(x, 0, "Yeşil Kutu: Cam", BTXT["cam"], 72)
s5 = scene(L5, f5, gaps=[0.5, 0.5, 0.6, 0.5], tail=1.0, sfx=[(0, "pop"), (1, "ding"), (3, "chime")], wipe="#2EB872")

# ------------------------------------------------------------ 6) kahverengi kutu: organik (bahce, cicek buyur)
L6 = ["Son olarak kahverengi kutu.", "Muz kabuğu ve elma artığı kahverengi kutuya!", "Bu artıklar toprağa karışır ve bitkilere yemek olur.", "Bak, minik çiçek büyüyor!"]
def f6(x):
    c, t = x.c, x.t
    BXY = (720, 690); bs = 1.25
    c.save(); camera(c, 1.0 + 0.04 * ease_io(seg(t, 0, x.dur)), 760, 430)
    outdoor(c, t, "bahar", ground=470, sun_xy=(1120, 120))
    layer(c, "g_toprak", lambda cc: (rrect(cc, 950, 640, 290, 70, 30, "#7A4E2A", 1, "#5C3A1E", 5),
                                      [ell(cc, 980 + i * 26, 660 + (i % 3) * 14, 4, 3, "#5C3A1E", 0.8) for i in range(10)]))
    op = track(t, [(x.at(1) - 0.3, 0.0), (x.at(1) + 0.2, 1.0), (x.end(1) + 0.9, 1.0), (x.end(1) + 1.5, 0.0)])
    kutu(c, BXY[0], BXY[1], bs, "organik", open_k=op, t=t, part="back")
    lands = throw(x, 1, ["muz", "elma"], (440, 560), (BXY[0] - 10, BXY[1] - 250 * bs - 20), h=190)
    bn = bump(t, [l + 0.15 for l in lands], 18)
    kutu(c, BXY[0], BXY[1], bs, "organik", open_k=op, t=t, bounce=bn, part="front")
    if t > x.at(2):
        for q in range(6):
            u_ = ((t - x.at(2)) * 0.7 + q / 6) % 1
            ell(c, 990 + q * 45, 610 + 20 * u_, 5, 5, "#FFE680", 0.9 * (1 - u_))
    k = ease_out(seg(t, x.at(3) + 0.1, x.at(3) + 2.4))
    if k > 0.03: flowers(c, t, ((1095, 676, "#FF6B8B"),), 1.0 + 1.3 * k)
    if k > 0.3:
        for q in range(4): twinkle(c, t, 1095 + math.cos(t + q * 1.6) * 110, 560 + math.sin(t * 1.3 + q) * 50, 16, "#FFF3A0", q)
    thr = x.at(1) < t < x.end(1) + 0.3
    lift, sq = hop(t, x.at(3) + 1.5, 40, 0.5, 2)
    pamuk(c, 300, 690, 1.0, t, "laugh" if t > x.at(3) + 1.5 else "happy", "point_r" if thr else ("up" if t > x.at(3) + 1.5 else "wave"), x.m, lift, sq)
    tospik(c, 95, 692, 0.7, t, 0.0)
    c.restore()
    tag(x, 0, "Kahverengi Kutu: Organik", BTXT["organik"], 64)
s6 = scene(L6, f6, gaps=[0.5, 0.5, 0.6, 0.5], tail=1.0, sfx=[(0, "pop"), (1, "boing"), (3, "chime")], wipe="#8A5A32")

# ------------------------------------------------------------ 7) tasima bandi: sayma
L7 = ["Bak, bu bir taşıma bandı!", "Bantta plastik şişeler geliyor. Haydi sayalım!", "Bir, iki, üç, dört, beş!", "Beş şişe var. Hepsi sarı kutuya gidiyor!"]
BOT_X = [170, 310, 450, 590, 730]
def f7(x):
    c, t = x.c, x.t
    BXY = (1000, 690); bs = 0.9; BEND = 880; V = 260.0
    layer(c, "g_tas", tas_bg)
    t_run = x.at(3) + 0.6
    run = max(0.0, t - t_run)
    konveyor(c, 60, BEND, 430, run, V)
    d = x.cues.lens[2]
    op = track(t, [(t_run - 0.3, 0.0), (t_run + 0.3, 1.0)])
    kutu(c, BXY[0], BXY[1], bs, "plastik", open_k=op, t=t, part="back")
    lands = []
    for j in range(5):
        xb = BOT_X[j] + V * run
        tc = x.at(2) + d * (0.02 + j * 0.19)
        jump = 26 * math.sin(clamp((t - tc) / 0.4) * math.pi) if t >= tc else 0.0
        yb = 430 - 0.8 * 66 - jump; rot = 0.0
        lands.append(t_run + (BEND - BOT_X[j]) / V + 0.42)
        if xb > BEND:
            u = (xb - BEND) / V
            yb += 700 * u * u; rot = 2.2 * u
        elif run > 0 or True:
            shadow(c, xb, 432, 30, 0.14)
        if yb < 560:
            sise(c, xb, yb, 0.8, rot, "#8FD6FF" if j % 2 == 0 else "#B8E6FF", "#FF6B6B" if j % 2 == 0 else "#FFB347")
        if t >= tc and t < t_run + 0.2:
            sayi_balon(c, j + 1, BOT_X[j], 280, 28, "#E0457B", pop(t, tc, 0.35))
    bn = bump(t, lands, 14)
    kutu(c, BXY[0], BXY[1], bs, "plastik", open_k=op, t=t, bounce=bn, part="front")
    if t > x.at(3):
        plate_text(c, "5 şişe", 640, 246, 84, "#E0457B", pop(t, x.at(3) + 0.1, 0.5))
    pamuk(c, 1180, 692, 0.85, t, "happy", "wave" if t < x.at(2) else "point_l", x.m)
    tospik(c, 85, 692, 0.5, t, 0.0)
    if t > max(lands): confetti(c, t - max(lands), 640, 330, seed=21)
s7 = scene(L7, f7, gaps=[0.6, 0.7, 1.4, 1.0], tail=2.7, sfx=[(0, "pop"), (2, "chime"), (3, "ding")], wipe="#F7C21B")

# ------------------------------------------------------------ 8) quiz: hangi kutu?
L8 = ["Şimdi soru zamanı! Bu şişe hangi kutuya atılır?", "Evet! Plastik şişe sarı kutuya atılır.",
      "Peki muz kabuğu hangi kutuya atılır?", "Aferin! Muz kabuğu kahverengi kutuya atılır."]
QZ = [(0, 1, "sise", ["kagit", "plastik", "organik"], 1), (2, 3, "muz", ["cam", "organik", "kagit"], 1)]
QXS = [330, 640, 950]
def bg_quiz(cc):
    lin(cc, 0, 0, 0, H, [(0, "#E9F7FF"), (1, "#FFF3DC")]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(3)
    for i in range(24):
        rr = 10 + r.random() * 34
        ell(cc, r.random() * W, r.random() * 640, rr, rr, ("#FFFFFF", "#FFE3F0", "#D6F0FF", "#FFF2B8")[i % 4], 0.55)
    rrect(cc, 0, 640, W, 80, 0, "#BFD6F2")
def f8(x):
    c, t = x.c, x.t
    layer(c, "g_quiz", bg_quiz)
    g = 0 if t < x.at(2) - 0.5 else 1
    qi, ai, item, opts, good = QZ[g]
    ans = t > x.at(ai)
    plate_text(c, "Hangi kutu?", 640, 100, 62, "#7A55C8", pop(t, x.at(qi) - 0.2))
    k = pop(t, x.at(qi) - 0.1, 0.5)
    ay = 0.0
    if ans:
        u = (t - x.at(ai) - 0.5) / 1.0
        ay = u
    if k > 0.03 and not (ans and ay > 1.0):
        c.save(); c.translate(640, 290); c.scale(k, k)
        if not ans or ay < 0:
            card(c, 0, 0, 130, 1.0, "#FFF8E8", "#FFB800")
            esya(c, item, 0, 0, 1.45, 0.0)
        c.restore()
    BY = 690; bsz = 0.85
    for j, kind in enumerate(opts):
        kk = pop(t, x.at(qi) + 0.2 + 0.14 * j)
        if kk < 0.03: continue
        hl = 1.0 if (ans and j == good) else 0.0
        yy = BY - (16 * abs(math.sin(t * 6)) if hl else 0.0)
        op = 1.0 if (ans and j == good) else 0.0
        kutu(c, QXS[j], yy, bsz * kk, kind, open_k=op, hl=hl, t=t, part="back")
        if ans and j == good and 0 <= ay <= 1.0:
            px, py = fly(ay, (640, 290), (QXS[j] - 4, BY - 250 * bsz - 10), 150)
            esya(c, item, px, py, lerp(1.45, 0.6, ease_io(ay)), ay * 5)
        kutu(c, QXS[j], yy, bsz * kk, kind, open_k=op, hl=hl, t=t, part="front")
        if hl:
            for q in range(5):
                a_ = t * 1.5 + q * 1.256; twinkle(c, t, QXS[j] + math.cos(a_) * 150, yy - 120 + math.sin(a_) * 120, 18, ph=q)
    if ans: confetti(c, t - x.at(ai), QXS[good], 360, seed=60 + g)
    if not ans and t > x.end(qi): dots(c, t, x.end(qi), 860, 290, "#7A55C8")
    pamuk(c, 70, 708, 0.42, t, "happy", "up" if ans else "down", x.m)
s8 = scene(L8, f8, gaps=[2.2, 0.6, 2.2, 0.6], tail=1.2, sfx=[(1, "chime"), (3, "chime")], wipe="#9B5DE5")

# ------------------------------------------------------------ 9) esleme: cizgiyle bagla
L9 = ["Şimdi eşleştirelim! Hangi çöp hangi kutuya gider?", "Muz kabuğu kahverengi kutuya.", "Gazete mavi kutuya.",
      "Kavanoz yeşil kutuya.", "Şişe sarı kutuya.", "Hepsini doğru eşleştirdik. Süpersin!"]
PAIRS = [("muz", 190, 3), ("gazete", 450, 0), ("kavanoz", 710, 2), ("sise", 970, 1)]      # esya, x, hedef kutu (KEYS sirasi)
MX = [190, 450, 710, 970]
def bg_esle(cc):
    lin(cc, 0, 0, 0, H, [(0, "#F0E8FF"), (1, "#FFEAF4")]); cc.rectangle(0, 0, W, H); cc.fill()
    r = random.Random(8)
    for i in range(20):
        rr = 12 + r.random() * 30
        ell(cc, r.random() * W, r.random() * 600, rr, rr, ("#FFFFFF", "#D6E8FF", "#FFF2B8", "#FFD9EC")[i % 4], 0.5)
    rrect(cc, 0, 670, W, 50, 0, "#D9C2F5")
def f9(x):
    c, t = x.c, x.t
    layer(c, "g_esle", bg_esle)
    plate_text(c, "Eşleştir!", 640, 100, 62, "#7A55C8", pop(t, 0.3))
    BY = 700; bsz = 0.75
    for j, kind in enumerate(KEYS):
        li = [i for i, p in enumerate(PAIRS) if p[2] == j][0] + 1
        k = ease_io(seg(t, x.at(li) + 0.3, x.at(li) + 1.2))
        hl = 1.0 if (t > x.at(li) + 1.1 and t < x.at(li) + 2.4) else 0.0
        bn = bump(t, [x.at(li) + 1.2], 20)
        kp = pop(t, 0.2 + 0.12 * j, 0.5)
        if kp > 0.03: kutu(c, MX[j], BY, bsz * kp, kind, hl=hl, t=t, bounce=bn)
    for i, (key, px, tj) in enumerate(PAIRS):
        li = i + 1
        k = pop(t, 0.4 + 0.15 * i, 0.5)
        if k > 0.03:
            c.save(); c.translate(px, 250); c.scale(k, k)
            card(c, 0, 0, 92, 1.0, "#FFF8E8", "#FFB800"); esya(c, key, 0, 0, 0.95, 0.0)
            c.restore()
        a = ease_io(seg(t, x.at(li) + 0.3, x.at(li) + 1.2))
        if a > 0.01:
            x0_, y0_ = px, 350; x1_, y1_ = MX[tj], 470
            col(c, BCOL[KEYS[tj]]); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            n_ = 40
            c.new_path(); c.move_to(x0_, y0_)
            for s_ in range(1, int(n_ * a) + 1):
                u = s_ / n_
                c.line_to(lerp(x0_, x1_, ease_io(u)), lerp(y0_, y1_, u))
            c.stroke()
            ell(c, x0_, y0_, 10, 10, BCOL[KEYS[tj]], 1, "#FFFFFF", 3)
            if a >= 0.99: ell(c, x1_, y1_ + 2, 10, 10, BCOL[KEYS[tj]], 1, "#FFFFFF", 3)
    if t > x.at(5): confetti(c, t - x.at(5), 640, 300, seed=44)
    pamuk(c, 1175, 706, 0.62, t, "laugh" if t > x.at(5) else "happy", "up" if t > x.at(5) else "point_l", x.m)
s9 = scene(L9, f9, gaps=[0.6, 0.8, 0.8, 0.8, 0.8, 0.5], tail=1.2, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "chime")], wipe="#C084FC")

# ------------------------------------------------------------ 10) tasarruf: isik ve su
L10 = ["Doğaya yardım etmenin başka yolları da var.", "Odadan çıkarken ışığı kapatırız.", "Dişlerimizi fırçalarken musluğu kapatırız.",
       "Böylece elektriği ve suyu boşa harcamayız!"]
def bg_oda_ts(cc):
    bg_room(cc, ("#E9E0FF", "#F4EEFF"), ("#E0B98C", "#C79A6A"), 600)
    window(cc, 400, 120, 160, 150)
    rrect(cc, 560, 360, 50, 80, 10, "#FFFFFF", 1, "#B9AED8", 4)           # anahtar paneli
    rrect(cc, 840, 120, 260, 190, 22, "#CFEFFF", 1, "#FFFFFF", 10)         # ayna
    ell(cc, 910, 180, 38, 18, "#FFFFFF", 0.5)
    rrect(cc, 830, 540, 290, 160, 12, "#C79A6A", 1, "#8A5A32", 5)          # dolap
    rrect(cc, 850, 560, 120, 120, 8, "#D9AE80", 1, "#8A5A32", 3); rrect(cc, 980, 560, 120, 120, 8, "#D9AE80", 1, "#8A5A32", 3)
    ell(cc, 975, 520, 150, 36, "#FFFFFF", 1, "#B9C5D6", 5)                 # lavabo
    ell(cc, 975, 524, 118, 22, "#CFE8FF")
    rrect(cc, 960, 430, 28, 90, 10, "#B9C5D6", 1, "#8A97AD", 3)            # musluk govde
    rrect(cc, 960, 420, 110, 26, 12, "#B9C5D6", 1, "#8A97AD", 3)
def f10(x):
    c, t = x.c, x.t
    off_l = x.at(1) + 1.7
    off_w = x.at(2) + 1.9
    c.save(); camera(c, 1.0 + 0.04 * ease_io(seg(t, 0, x.dur)), 640, 410)
    layer(c, "g_oda_ts", bg_oda_ts)
    lamp_on = t < off_l
    # sarkit lamba
    col(c, "#5C5775"); c.set_line_width(5); c.new_path(); c.move_to(240, 0); c.line_to(240, 160); c.stroke()
    if lamp_on: isik(c, 240, 230, 300, 280, "#FFF3A0", 0.9 + 0.05 * math.sin(t * 9))
    poly(c, [(190, 210), (290, 210), (264, 160), (216, 160)], "#FF9F1C", 1, "#C95A30", 4)
    ell(c, 240, 214, 26, 14, "#FFF3A0" if lamp_on else "#A89E8A")
    # su
    tap_on = t < off_w
    if tap_on:
        for q in range(9):
            yy = 446 + ((t * 260 + q * 18) % 80)
            ell(c, 1050, yy, 6, 10, "#4DA3FF", 0.9)
        rrect(c, 1042, 446, 16, 74, 7, "#4DA3FF", 0.35)
    # musluk kolu
    ang = 0.0 if tap_on else track(t, [(off_w, 0.0), (off_w + 0.4, 1.2)])
    c.save(); c.translate(1018, 424); c.rotate(-ang); rrect(c, -30, -8, 60, 16, 8, "#FF6B6B", 1, "#C94A4A", 3); c.restore()
    # bardak + fircas
    rrect(c, 920, 480, 36, 40, 8, "#BFE9FF", 0.9, "#7FB4F0", 3)
    rrect(c, 930, 440, 8, 48, 4, "#FF8FB1"); rrect(c, 926, 436, 16, 12, 4, "#FFFFFF", 1, "#B9AED8", 2)
    # Pamuk yer degistirir
    px = track(t, [(x.at(1) - 0.2, 360.0), (x.at(1) + 0.9, 480.0), (x.at(2) - 0.2, 480.0), (x.at(2) + 1.0, 780.0)])
    mv = abs(track(t + 0.05, [(x.at(1) - 0.2, 360.0), (x.at(1) + 0.9, 480.0), (x.at(2) - 0.2, 480.0), (x.at(2) + 1.0, 780.0)]) -
             track(t - 0.05, [(x.at(1) - 0.2, 360.0), (x.at(1) + 0.9, 480.0), (x.at(2) - 0.2, 480.0), (x.at(2) + 1.0, 780.0)])) > 0.1
    arms = "point_r" if (x.at(1) + 0.9 < t < off_l + 0.5) else ("point_r" if (x.at(2) + 1.0 < t < off_w + 0.5) else ("laugh" if False else "down"))
    final = t > x.at(3)
    pamuk(c, px, 692, 0.95, t, "laugh" if final else "happy", "up" if final else (arms if not mv else "down"), x.m, walk=(t * 9 if mv else None))
    tospik(c, 150, 692, 0.7, t, 0.0)
    # lamba sonrasi sol yarim koyu
    if not lamp_on:
        a = 0.46 * ease_io(seg(t, off_l, off_l + 0.4))
        g_ = cairo.LinearGradient(440, 0, 800, 0)
        g_.add_color_stop_rgba(0, 0.11, 0.11, 0.29, a); g_.add_color_stop_rgba(1, 0.11, 0.11, 0.29, 0)
        c.save(); c.rectangle(0, 0, 800, H); c.set_source(g_); c.fill(); c.restore()
    c.restore()
    if final:
        for k_ in range(6):
            u_ = ((t - x.at(3)) * 0.5 + k_ / 6) % 1
            kit.heart(c, 360 + k_ * 100, 520 - 260 * u_, 0.28, ("#FF6B8B", "#FF9F1C", "#2EC27E")[k_ % 3])
    tag(x, 0, "Doğaya Yardım", "#7A55C8", 66)
s10 = scene(L10, f10, gaps=[0.6, 1.0, 1.0, 0.5], tail=1.3, sfx=[(0, "pop"), (3, "chime")], wipe="#9B5DE5")

# ------------------------------------------------------------ 11) sarki
L11 = ["Haydi, geri dönüşüm şarkısını söyleyelim!", "Kâğıt mavi kutuya, hop hop hop!", "Plastik sarı kutuya, hop hop hop!",
       "Cam yeşil kutuya, hop hop hop!", "Kabuklar kahverengi kutuya, hop hop hop!", "Doğayı seviyoruz, çöpü ayırıyoruz!"]
SX = [190, 440, 840, 1090]
SONG_ITEM = ["gazete", "sise", "kavanoz", "muz"]
def f11(x):
    c, t = x.c, x.t
    layer(c, "g_senlik", senlik_bg)
    for i in range(5):
        a = t * 0.8 + i * 1.256
        poly(c, [(640, 40), (640 + math.cos(a) * 700 - 40, 600), (640 + math.cos(a) * 700 + 40, 600)], ("#FFE066", "#7FD6FF", "#FF9CC0", "#B9F2A0")[i % 4], 0.10)
    cur = 0
    for j in range(1, 6):
        if t >= x.at(j): cur = j
    for j, kind in enumerate(KEYS):
        act = (cur == j + 1) or cur == 5
        fr = 0.0
        if cur == j + 1:
            d = x.cues.lens[cur]; fr = clamp((t - x.at(cur)) / max(0.1, d))
        beat = abs(math.sin(t * 6.0)) if cur == 5 else 0.0
        op = 1.0 if act else 0.0
        kutu(c, SX[j], 640, 0.72, kind, open_k=op, hl=1.0 if act else 0.0, t=t, bounce=22 * beat if cur == 5 else 0.0, part="back")
        if cur == j + 1:
            # esya uc kez ziplar, sonra kutuya girer
            u = fr * 3.0
            if fr < 0.88:
                hh = 120 * abs(math.sin(u * math.pi * 0.999))
                esya(c, SONG_ITEM[j], SX[j], 360 - hh, 0.85, 0.2 * math.sin(u * 6))
            else:
                w = (fr - 0.88) / 0.12
                esya(c, SONG_ITEM[j], SX[j], 360 + 90 * w, 0.85 * (1 - 0.4 * w), 0.0)
        kutu(c, SX[j], 640, 0.72, kind, open_k=op, hl=1.0 if act else 0.0, t=t, bounce=22 * beat if cur == 5 else 0.0, part="front")
    lift, sq = hop(t, x.at(cur) + 0.2, 46, 0.45, 4) if cur else (0, 0)
    arms = {0: "wave", 1: "point_l", 2: "point_l", 3: "point_r", 4: "point_r", 5: "up"}[cur]
    pamuk(c, 640, 708, 0.92, t, "laugh" if cur else "happy", arms, x.m, lift, sq, tilt=0.06 * math.sin(t * 5))
    fishbowl(x.f, 1225, 646, 44, t)
    tospik(c, 70, 700, 0.5, t, 0.0)
    if cur:
        for k_ in range(3):
            u_ = (t * 0.7 + k_ / 3) % 1
            text(c, "♪♫"[k_ % 2], 520 + k_ * 120, 420 - 120 * u_, 50, "#FFE066", "#7A4B22", 3, a=1 - u_)
    if cur == 5 and t > x.at(5) + 0.8: confetti(c, t - x.at(5) - 0.8, 640, 300, seed=12)
    plate_text(c, "Geri Dönüşüm Şarkısı", 640, 110, 56, "#7A55C8", pop(t, 0.3))
s11 = scene(L11, f11, gaps=[0.8, 0.6, 0.6, 0.6, 0.6, 0.7], tail=1.4, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "boing"), (5, "chime")], wipe="#C084FC")

s12 = outro_scene(["Bugün çöpleri ayırmayı öğrendik. Aferin sana!", "Çöpü her zaman kutuya atmayı unutma. Hoşça kal!"], "yaz")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
EPISODES = [("20261228_u3_geridonusum", SCENES, 1280, 720, 281203)]

# ------------------------------------------------------------ kapak
def cover(f):
    c = f.c; x = _X(f)
    def bg(cc):
        istasyon_bg(cc)
        rrect(cc, 240, 20, 800, 110, 0, "#FFF6E2")                  # basligi kapat (kapak yazisi gelecek)
        lin(cc, 0, 0, 0, 250, [(0, "#CFEFFF"), (1, "#FFF0D4")]); cc.rectangle(0, 0, W, 250); cc.fill()
    layer(c, "g_kapak_ist", bg)
    for j, kind in enumerate(KEYS):
        kutu(c, BX[j], 690, 1.05, kind, open_k=1.0 if j % 2 == 0 else 0.0, hl=0.0, t=1.0, part="back")
        for q, key in enumerate(ITEMS2[j]):
            esya(c, key, BX[j] - 38 + 76 * q, 330 + 10 * (q % 2), 0.95, 0.15 * (q * 2 - 1))
        kutu(c, BX[j], 690, 1.05, kind, open_k=1.0 if j % 2 == 0 else 0.0, hl=0.0, t=1.0, part="front")
    pamuk(c, 105, 706, 0.72, 1.0, "laugh", "up", 0.6)
    tospik(c, 1225, 704, 0.55, 1.0, 0.0, flip=True)
COVERS = {"20261228_u3_geridonusum": cover}
