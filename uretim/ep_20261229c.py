"""29 Aralik - uzun video C: Ikiser Ikiser Sayalim (cift, gokkusagi merdiveni, ordek yavrulari, balon eslestirme, kelebek kanatlari, bisiklet tekerlekleri, tekerleme)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from obj_ikiser import *
import kit


def vis(t, t0, t1=None, d=0.4):
    k = pop(t, t0, d)
    if t1 is not None and t > t1:
        k *= max(0.0, 1 - (t - t1) / 0.3)
    return k


# ------------------------------------------------------------ 0) acilis
s0 = title_scene("İkişer İkişer", "Pamuk ve Maviş",
                 ["Merhaba! Ben Pamuk.", "Bugün ikişer ikişer sayacağız.", "Gökkuşağı merdivenine çıkalım, haydi!"],
                 "yaz", "#E0457B")

# ------------------------------------------------------------ 1) vucudumuzda ciftler
L1 = ["Bak, bende çiftler var! İki kulağım var. Bir, iki.",
      "İki gözüm var. Bir, iki.",
      "İki elim ve iki ayağım var. Bir, iki. Bir, iki.",
      "İki tane olan şeylere çift denir. Aferin bize!"]
def f1(x):
    c, t = x.c, x.t
    layer(c, "i29_p1", lambda cc: bg_pastel(cc, "#DDF3FF", "#FFF0D6"))
    w0 = wt(x, 0, ["Bak,", "bende", "çiftler", "var!", "İki", "kulağım", "var.", "Bir,", "iki."])
    w1 = wt(x, 1, ["İki", "gözüm", "var.", "Bir,", "iki."])
    w2 = wt(x, 2, ["İki", "elim", "ve", "iki", "ayağım", "var.", "Bir,", "iki.", "Bir,", "iki."])
    PS, PX, PY = 1.45, 400, 690
    done = t > x.at(3) + 0.5
    lift, sq = hop(t, x.at(3) + 0.7, 40, 0.5, 2)
    pamuk(c, PX, PY, PS, t, "laugh" if done else "happy", "up" if done else "down", x.m, lift, sq)
    RR = [
        ((-39, -292, 32, 88), (39, -292, 32, 88), w0[7], w0[8], x.at(1)),
        ((-28, -190, 28, 28), (28, -190, 28, 28), w1[3], w1[4], x.at(2)),
        ((-58, -95, 32, 38), (58, -95, 32, 38), w2[6], w2[7], w2[8]),
        ((-36, -12, 44, 26), (36, -12, 44, 26), w2[8], w2[9], x.at(3)),
    ]
    for (Lr, Rr, tl, tr, tv) in RR:
        for (dx, dy, rx, ry), ti in ((Lr, tl), (Rr, tr)):
            k = vis(t, ti, tv)
            if k > 0.03:
                halka(c, PX + dx * PS, PY + dy * PS - lift, rx * PS, ry * PS, t, k, "#FF8A00")
    CARDS = [("kulak", w0[4], 0), ("göz", x.at(1), 1), ("el", w2[0], 2), ("ayak", w2[3], 3)]
    for name, t0, i in CARDS:
        k = pop(t, t0, 0.45)
        cx_, cy_ = 840 + 240 * (i % 2), 290 + 215 * (i // 2)
        if k > 0.03:
            cl = RB[(i * 2 + 4) % 6] if i != 3 else RB[3]
            c.save(); c.translate(cx_, cy_); c.scale(k, k)
            rrect(c, -100, -82, 210, 180, 30, "#000000", 0.12)
            rrect(c, -105, -90, 210, 180, 30, "#FFFFFF", 1, cl, 6)
            text(c, name, 0, -22, 50, cl)
            cift(c, 0, 42, 18, 1.0, cl)
            rozet(c, 82, -78, 2, 1.0, "#E0457B", 26, 34)
            c.restore()
    ttl = "Çift = iki tane" if t >= x.at(3) else "Çiftler"
    plate_text(c, ttl, 840, 110, 58, "#7A55C8", pop(t, x.at(3) if t >= x.at(3) else 0.3, 0.45))
    if t > x.at(3) + 1.0: confetti(c, t - x.at(3) - 1.0, 400, 260, seed=21)
s1 = scene(L1, f1, gaps=[0.5, 0.5, 0.5, 0.4], lead=0.8, tail=0.9, sfx=[(0, "pop"), (3, "ding")], wipe="#FF9F43")

# ------------------------------------------------------------ 2) parkta ciftler: ordek, bisiklet, kelebek (yana kayan kamera)
L2 = ["Etrafımıza bakalım. Başka çiftler de var!",
      "Ördeğin iki ayağı var. Bir, iki.",
      "Bisikletin iki tekerleği var. Bir, iki.",
      "Kelebeğin iki kanadı var. Bir, iki.",
      "Hepsi çift! Çift, iki tane demektir."]
def f2(x):
    c, t = x.c, x.t
    o1 = ease_io(seg(t, x.end(1) + 0.1, x.at(2) - 0.1))
    o2 = ease_io(seg(t, x.end(2) + 0.1, x.at(3) - 0.1))
    off = 1280 * (o1 + o2)
    moving = (0.001 < o1 < 0.999) or (0.001 < o2 < 0.999)
    layer(c, "i29_park", bg_park, w=WORLD, h=H, dx=-off)
    w1 = wt(x, 1, ["Ördeğin", "iki", "ayağı", "var.", "Bir,", "iki."])
    w2 = wt(x, 2, ["Bisikletin", "iki", "tekerleği", "var.", "Bir,", "iki."])
    w3 = wt(x, 3, ["Kelebeğin", "iki", "kanadı", "var.", "Bir,", "iki."])
    c.save(); c.translate(-off, 0)
    # ordek (dunya x=700)
    ordek(c, 700, 672, 1.7, t, 1.0, False, 0.0)
    for dx, tt in ((-9, w1[4]), (23, w1[5])):
        k = vis(t, tt, x.end(1) + 0.05)
        if k > 0.03: halka(c, 700 + dx * 1.7, 664, 32, 21, t, k, "#7A55C8")
    rozet(c, 700, 452, 2, pop(t, w1[1], 0.4), "#E0457B", 36, 50)
    # bisiklet (dunya x=1280+680)
    bx = 1280 + 680
    bisiklet(c, bx, 690, 1.25, t, "#FF4D6D", 1.0, roll=(1.0 if 0 < o1 < 1 else 0.0))
    for dx, tt in ((-62, w2[4]), (62, w2[5])):
        k = vis(t, tt, x.end(2) + 0.05)
        if k > 0.03: halka(c, bx + dx * 1.25, 635, 66, 66, t, k, "#7A55C8")
    rozet(c, bx, 470, 2, pop(t, w2[1], 0.4), "#E0457B", 36, 50)
    # kelebek (dunya x=2560+700)
    kx, ky = 2560 + 700, 450 + 10 * math.sin(t * 2.0)
    kelebek(c, kx, ky, 1.5, t, "#FF8FC0", "#FFD1E6", False, 1.0)
    for dx, tt in ((-1, w3[4]), (1, w3[5])):
        k = vis(t, tt, x.at(4) - 0.2)
        if k > 0.03: halka(c, kx + dx * 62, ky, 70, 76, t, k, "#7A55C8")
    rozet(c, kx, 300, 2, pop(t, w3[1], 0.4), "#E0457B", 36, 50)
    c.restore()
    last = t >= x.at(4)
    pamuk(c, 150, 712, 0.52, t, "laugh" if last else "happy", "up" if last else ("point_r" if t > x.at(1) else "down"),
          x.m, 0, 0, walk=(t * 9 if moving else None))
    ttl = "Çift = iki tane" if last else "Çiftleri bulalım"
    plate_text(c, ttl, 640, 100, 58, "#7A55C8", pop(t, x.at(4) if last else 0.3, 0.45))
    if t > x.at(4) + 0.8: confetti(c, t - x.at(4) - 0.8, 640, 330, seed=22)
s2 = scene(L2, f2, gaps=[0.6, 1.3, 1.3, 0.7, 0.4], lead=0.7, tail=0.9, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "chime")], wipe="#7FD36B")

# ------------------------------------------------------------ 3) gokkusagi merdiveni: ikiser ikiser cik
L3 = ["Bak, gökkuşağı merdiveni! Tek tek değil, ikişer ikişer çıkacağız.",
      "Hop! İki. Hop! Dört. Hop! Altı.",
      "Hop! Sekiz. Hop! On!",
      "İkişer ikişer saydık: iki, dört, altı, sekiz, on!"]
SX0, SW_, SH_, SBASE = 96, 96, 44, 650
def spos(l):
    if l == 0: return 54.0, 652.0
    return SX0 + (l - 0.5) * SW_, SBASE - l * SH_ - 8.0
LS = [0, 2, 4, 6, 8, 10]
def f3(x):
    c, t = x.c, x.t
    layer(c, "i29_bulut", bg_bulut)
    w1 = wt(x, 1, ["Hop!", "İki.", "Hop!", "Dört.", "Hop!", "Altı."])
    w2 = wt(x, 2, ["Hop!", "Sekiz.", "Hop!", "On!"])
    w3 = wt(x, 3, ["İkişer", "ikişer", "saydık:", "iki,", "dört,", "altı,", "sekiz,", "on!"])
    T = [w1[1] + 0.05, w1[3] + 0.05, w1[5] + 0.05, w2[1] + 0.05, w2[3] + 0.05]
    HD = 0.6
    px_, py_ = spos(0); lift = 0.0; sq = 0.0; air = False
    for kk in range(5):
        a, b = T[kk] - HD, T[kk]
        if t >= b:
            px_, py_ = spos(LS[kk + 1])
            if t - b < 0.2: sq = 0.12 * (1 - (t - b) / 0.2)
        elif t >= a:
            u = (t - a) / HD; e = ease_io(u)
            xa, ya = spos(LS[kk]); xb, yb = spos(LS[kk + 1])
            px_, py_ = lerp(xa, xb, e), lerp(ya, yb, e); lift = 60 * 4 * u * (1 - u); air = True
            break
        else:
            px_, py_ = spos(LS[kk]); break
    dim, glow, nums = {}, {}, {}
    for kk in range(5):
        a, b = T[kk] - HD, T[kk]
        dim[LS[kk] + 1] = seg(t, a, b)
        glow[LS[kk + 1]] = (1 - seg(t, b, b + 0.9)) if t >= b else 0.0
        nums[LS[kk + 1]] = pop(t, b, 0.4)
    merdiven(c, SX0, SBASE, SW_, SH_, 10, t, dim, glow, nums)
    # bayrak
    fx_ = SX0 + 9 * SW_ + 82
    rrect(c, fx_ - 3, SBASE - 10 * SH_ - 100, 6, 92, 3, "#FFFFFF", 1, "#BDB3D9", 2)
    star(c, fx_ + 22, SBASE - 10 * SH_ - 96, 22, "#FFC928", t * 0.6, "#FFFFFF", 3)
    # bulut platformu ve Mavis
    for bx_, by_, rr_ in ((1120, 214, 80), (1210, 222, 70), (1165, 232, 90)):
        ell(c, bx_, by_, rr_, 28, "#FFFFFF", 0.97)
    fishbowl(x.f, 1166, 152, 56, t)
    tospik(c, 1190, 708, 0.5, t, 0.0, "happy", True)
    # sayac seridi
    for j in range(5):
        k = pop(t, T[j], 0.45)
        if k > 0.03:
            gj = 1.0 if (w3[3 + j] <= t < w3[3 + j] + 0.6) else 0.0
            c.save(); c.translate(130 + 124 * j, 214); c.scale(k * (1 + 0.1 * gj), k * (1 + 0.1 * gj))
            if gj: ell(c, 0, 0, 78, 74, "#FFF3A0", 0.7)
            rrect(c, -56, -56, 112, 112, 22, "#000000", 0.12)
            rrect(c, -58, -60, 116, 116, 22, "#FFFFFF", 1, RB[(2 * (j + 1) - 1) % 6], 5)
            cift(c, 0, -22, 12, 1.0, RB[(2 * (j + 1) - 1) % 6])
            text(c, str(2 * (j + 1)), 0, 36, 46, RB[(2 * (j + 1) - 1) % 6])
            c.restore()
    plate_text(c, "İkişer ikişer", 380, 108, 56, "#7A55C8", pop(t, 0.3, 0.45))
    fin = t > T[4]
    pamuk(c, px_, py_ - lift, 0.42, t, "laugh" if fin else "happy", "up" if (air or fin) else "down", x.m, 0, sq, shade=not air)
    if t > w3[7] + 0.1: confetti(c, t - w3[7] - 0.1, 1010, 230, seed=23)
s3 = scene(L3, f3, gaps=[0.6, 0.4, 0.5, 0.4], lead=0.8, tail=1.1, sfx=[(0, "whoosh"), (1, "boing"), (2, "boing"), (3, "chime")], wipe="#B58CFF")

# ------------------------------------------------------------ 4) quiz 1: sirada hangi sayi
L4 = ["Soru zamanı! İki, dört, altı, soru işareti. İkişer sayarsak sırada hangi sayı gelir?",
      "Evet! Altıdan sonra sekiz gelir. İki, dört, altı, sekiz!"]
def f4(x):
    c, t = x.c, x.t
    layer(c, "i29_q1", lambda cc: (bg_pastel(cc, "#DFF5FF", "#FFF3D8"), ell(cc, 640, 296, 620, 128, "#7FD3F7"), ell(cc, 640, 292, 590, 110, "#A9E6FF")))
    w0 = wt(x, 0, ["Soru", "zamanı!", "İki,", "dört,", "altı,", "soru", "işareti.", "İkişer", "sayarsak", "sırada", "hangi", "sayı", "gelir?"])
    w1 = wt(x, 1, ["Evet!", "Altıdan", "sonra", "sekiz", "gelir.", "İki,", "dört,", "altı,", "sekiz!"])
    PXS = [230, 450, 670, 890]
    nt = [w0[2], w0[3], w0[4]]
    for j in range(3):
        g = 1.0 if (w1[5 + j] <= t < w1[5 + j] + 0.6) else (1.0 if nt[j] <= t < nt[j] + 0.5 else 0.0)
        nilufer(c, PXS[j], 296, 92, t, pop(t, 0.5 + 0.15 * j, 0.45), RB[3], 2 * (j + 1), "#FFFFFF", g, j == 1)
    if t >= w1[3]:
        g = 1.0 if (w1[8] <= t < w1[8] + 0.7) or t < w1[3] + 0.9 else 0.0
        nilufer(c, PXS[3], 296, 92, t, pop(t, w1[3], 0.45), RB[3], 8, "#FFFFFF", g)
    else:
        hayalet(c, PXS[3], 292, 66, t, pop(t, w0[5], 0.4), "#1F7AA8")
    fishbowl(x.f, 1140, 292, 60, t)
    tospik(c, 1195, 712, 0.5, t, 0.0, "happy", True)
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 566, 84,
               lambda i, cx, cy, r, hl: text(c, str((7, 8, 9)[i]), 0, r * 0.38, r * 1.25, (RB[0], RB[3], RB[4])[i]),
               1, None, "Sırada hangi sayı?", "#1F7AA8", 0)
    pamuk(c, 110, 712, 0.5, t, "think" if (x.at(0) + 4 < t < x.at(1)) else "happy", "up" if t > x.at(1) else "down", x.m)
s4 = scene(L4, f4, gaps=[2.0, 0.6], lead=0.7, tail=0.9, sfx=[(1, "chime")], wipe="#2E9BFF")

# ------------------------------------------------------------ 5) ordek yavrulari ikiser ikiser gelir
L5 = ["Gölde ördek yavruları yüzüyor. Hepsi ikişer ikişer geliyor!",
      "Önce iki yavru geldi. İki!",
      "Sonra iki yavru daha geldi. Dört!",
      "Bir çift daha geldi. Altı! Bir çift daha geldi. Sekiz!",
      "Son çift de geldi. On! Gölde on ördek yavrusu var!"]
def f5(x):
    c, t = x.c, x.t
    layer(c, "i29_gol", bg_gol)
    w1 = wt(x, 1, ["Önce", "iki", "yavru", "geldi.", "İki!"])
    w2 = wt(x, 2, ["Sonra", "iki", "yavru", "daha", "geldi.", "Dört!"])
    w3 = wt(x, 3, ["Bir", "çift", "daha", "geldi.", "Altı!", "Bir", "çift", "daha", "geldi.", "Sekiz!"])
    w4 = wt(x, 4, ["Son", "çift", "de", "geldi.", "On!", "Gölde", "on", "ördek", "yavrusu", "var!"])
    ARR = [x.at(1) + 0.05, x.at(2) + 0.05, w3[0], w3[5], w4[0]]
    NUM = [w1[4], w2[5], w3[4], w3[9], w4[4]]
    SLOT = [220 + 215 * i for i in range(5)]
    SP = 0.82
    for i in range(5):
        u = ease_out(seg(t, ARR[i], ARR[i] + 1.9))
        if t < ARR[i] - 0.01: continue
        ck0 = pop(t, ARR[i] + 1.7, 0.4)
        if ck0 > 0.03:
            c.save(); c.translate(SLOT[i], 552); c.scale(ck0, ck0)
            rrect(c, -92, -60, 184, 118, 46, RB[(i * 2 + 1) % 6], 0.20, "#FFFFFF", 3)
            c.restore()
        px = lerp(-100, SLOT[i], u)
        for (dx, dy, ph, flip) in ((-42, 10, 0.0, False), (42, -2, 1.3, False)):
            yy = 592 + dy + 2.5 * math.sin(t * 3 + ph + i)
            c.save(); c.rectangle(px + dx - 130, 0, 260, yy - 16 * SP); c.clip()
            ordek(c, px + dx, yy, SP, t, 1.0, flip, 0.0, False, ph=ph + i)
            c.restore()
            su_halka(c, px + dx, yy - 14 * SP, 62, t, ph + i * 0.3, 0.55 * (0.4 + 0.6 * u))
            ell(c, px + dx, yy - 14 * SP + 4, 66 * SP + 14, 7, "#FFFFFF", 0.35)
        ck = pop(t, ARR[i] + 1.7, 0.4)
        cift(c, SLOT[i], 436, 17, ck, RB[(i * 2 + 1) % 6])
        rozet(c, SLOT[i], 362, 2 * (i + 1), pop(t, NUM[i], 0.4), RB[(i * 2 + 1) % 6], 38, 52)
    plate_text(c, "Ördek yavruları", 400, 112, 58, "#1F7AA8", pop(t, 0.3, 0.45), "#F0FAFF")
    last = t > w4[4]
    pamuk(c, 105, 722, 0.52, t, "laugh" if last else "happy", "up" if last else "down", x.m)
    tospik(c, 1195, 716, 0.46, t, 0.0, "happy", True)
    if t > w4[4] + 0.2: confetti(c, t - w4[4] - 0.2, 640, 330, seed=25)
s5 = scene(L5, f5, gaps=[0.6, 0.5, 0.5, 0.5, 0.4], lead=0.7, tail=0.9, sfx=[(1, "splash"), (2, "splash"), (3, "splash"), (4, "chime")], wipe="#2E9BFF")

# ------------------------------------------------------------ 6) cift bulma oyunu: balonlar
L6 = ["Şimdi çiftini bulma oyunu! Her renkten iki balon var.",
      "Kırmızı balon çiftini arıyor. Buldu! İki kırmızı balon, bir çift!",
      "Mavi balonun çifti de burada! İki mavi balon, bir çift!",
      "Sarı balonlar da çift oldu! Üç çift var: iki, dört, altı!"]
BI = [("k", 230, 250), ("m", 640, 250), ("s", 1050, 250), ("m", 230, 470), ("s", 640, 470), ("k", 1050, 470)]
PCOL = {"k": 260, "m": 640, "s": 1020}
def f6(x):
    c, t = x.c, x.t
    layer(c, "i29_b6", lambda cc: (bg_pastel(cc, "#CFEFFF", "#FFF3D9"), kit.cloud(cc, 190, 120, 0.8, 0.8), kit.cloud(cc, 1090, 90, 0.9, 0.8)))
    w1 = wt(x, 1, ["Kırmızı", "balon", "çiftini", "arıyor.", "Buldu!", "İki", "kırmızı", "balon,", "bir", "çift!"])
    w2 = wt(x, 2, ["Mavi", "balonun", "çifti", "de", "burada!", "İki", "mavi", "balon,", "bir", "çift!"])
    w3 = wt(x, 3, ["Sarı", "balonlar", "da", "çift", "oldu!", "Üç", "çift", "var:", "iki,", "dört,", "altı!"])
    TM = {"k": w1[4], "m": w2[4], "s": w3[0]}
    RZ = {"k": w1[5], "m": w2[5], "s": w3[8]}
    seen = {"k": 0, "m": 0, "s": 0}
    for (ck, ix, iy) in BI:
        side = seen[ck]; seen[ck] += 1
        tx = PCOL[ck] + (-66 if side == 0 else 66); ty = 330
        u = ease_io(seg(t, TM[ck], TM[ck] + 1.1))
        bx = lerp(ix, tx, u); by = lerp(iy, ty, u) - 70 * 4 * u * (1 - u)
        k = pop(t, 0.5 + 0.12 * (BI.index((ck, ix, iy))), 0.5)
        found = TM[ck] + 1.1 <= t < TM[ck] + 2.4
        balon2(c, bx, by, 56, BAL[ck], t, k, True, 1.0 - 0.7 * u, 1.0 if found else 0.0)
    for j, ck in enumerate(("k", "m", "s")):
        if t >= TM[ck] + 1.1:
            cift(c, PCOL[ck], 232, 17, pop(t, TM[ck] + 1.1, 0.4), BAL[ck])
        rozet(c, PCOL[ck], 168, 2 * (j + 1), pop(t, RZ[ck], 0.4), BAL[ck], 36, 50)
        if TM[ck] + 1.0 <= t < TM[ck] + 2.2:
            for q in range(4):
                twinkle(c, t, PCOL[ck] + math.cos(t * 1.6 + q * 1.57) * 130, 330 + math.sin(t * 1.6 + q * 1.57) * 90, 18, "#FFF3A0", q)
    plate_text(c, "Çiftini bul!", 640, 100, 58, "#E0457B", pop(t, 0.3, 0.45))
    last = t > w3[10]
    pamuk(c, 110, 712, 0.5, t, "laugh" if last else ("think" if t < TM["k"] else "happy"), "up" if last else ("point_r" if t < TM["k"] else "down"), x.m)
    tospik(c, 1190, 708, 0.5, t, 0.0, "happy", True)
    if t > w3[10] + 0.1: confetti(c, t - w3[10] - 0.1, 640, 330, seed=26)
s6 = scene(L6, f6, gaps=[0.6, 0.6, 0.6, 0.4], lead=0.7, tail=0.9, sfx=[(1, "ding"), (2, "ding"), (3, "chime")], wipe="#FF8FB1")

# ------------------------------------------------------------ 7) kelebek kanatlari
L7 = ["Çiçeklerin üstüne kelebekler kondu! Her kelebeğin iki kanadı var.",
      "Bir kelebek, iki kanat. İki kelebek, dört kanat.",
      "Üç kelebek, altı kanat. Dört kelebek, sekiz kanat!",
      "Kanatları da ikişer ikişer sayabiliriz: iki, dört, altı, sekiz!"]
KCOL = [("#FF8FC0", "#FFD1E6"), ("#6FB6FF", "#C9E4FF"), ("#FFB347", "#FFE0A8"), ("#B58CFF", "#E3D4FF")]
KX = [250, 520, 790, 1060]
FCOL = ["#FF6B8B", "#FFD93B", "#FFFFFF", "#C084FC"]
def bigflower(c, x, y, r, color, t, k=1.0):
    sw = math.sin(t * 1.6 + x * 0.02) * 3
    col(c, "#2F9A41"); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(x, 720); c.curve_to(x, 640, x + sw, 560, x + sw, y); c.stroke()
    ell(c, x - 34, 640, 34, 13, "#46B356"); ell(c, x + 36, 590, 32, 12, "#46B356")
    for a in range(8):
        ang = a * math.pi / 4
        ball(c, x + sw + math.cos(ang) * r * 0.78, y + math.sin(ang) * r * 0.78, r * 0.52, r * 0.52, color)
    ball(c, x + sw, y, r * 0.6, r * 0.6, "#FFC928")
def f7(x):
    c, t = x.c, x.t
    layer(c, "i29_bahce", bg_bahce)
    w1 = wt(x, 1, ["Bir", "kelebek,", "iki", "kanat.", "İki", "kelebek,", "dört", "kanat."])
    w2 = wt(x, 2, ["Üç", "kelebek,", "altı", "kanat.", "Dört", "kelebek,", "sekiz", "kanat!"])
    w3 = wt(x, 3, ["Kanatları", "da", "ikişer", "ikişer", "sayabiliriz:", "iki,", "dört,", "altı,", "sekiz!"])
    CNT = [w1[0], w1[4], w2[0], w2[4]]
    LAB = [w1[2], w1[6], w2[2], w2[6]]
    for i in range(4):
        bigflower(c, KX[i], 500, 36, FCOL[i], t)
    for i in range(4):
        land = 0.4 + 0.3 * i
        k = pop(t, land, 0.5)
        flap = t < x.at(1) - 0.2
        kelebek(c, KX[i], 425 + (6 * math.sin(t * 2 + i) if not flap else 0), 1.0, t + i, KCOL[i][0], KCOL[i][1], flap, k)
        if t >= CNT[i]:
            rozet(c, KX[i], 296, i + 1, pop(t, CNT[i], 0.4), "#2E9BFF", 26, 36)
            halka(c, KX[i], 425, 112, 80, t, vis(t, CNT[i] + 0.1, LAB[i] + 0.9), "#FF8A00")
        if t >= LAB[i]:
            plate_text(c, "%d kanat" % (2 * (i + 1)), KX[i], 222, 40, RB[(2 * i + 1) % 6], pop(t, LAB[i], 0.4))
        g = w3[5 + i]
        if g <= t < g + 0.9:
            halka(c, KX[i], 425, 118, 86, t, 1.0, "#2EC27E")
    plate_text(c, "Kanat sayalım", 640, 100, 56, "#E0457B", pop(t, 0.3, 0.45))
    last = t > w3[8]
    pamuk(c, 95, 712, 0.5, t, "laugh" if last else "happy", "up" if last else "down", x.m)
    if t > w3[8] + 0.1: confetti(c, t - w3[8] - 0.1, 640, 330, seed=27)
s7 = scene(L7, f7, gaps=[0.6, 0.5, 0.5, 0.4], lead=0.7, tail=0.9, sfx=[(0, "pop"), (1, "ding"), (2, "ding"), (3, "chime")], wipe="#FFC928")

# ------------------------------------------------------------ 8) quiz 2: bisiklet tekerlekleri
L8 = ["Bir soru daha! Burada üç bisiklet var. Her bisikletin iki tekerleği var. Hepsinde kaç tekerlek var?",
      "Evet! İki, dört, altı. Üç bisikletin altı tekerleği var!"]
BK = [(330, "#FF4D6D"), (640, "#2E9BFF"), (950, "#2EC27E")]
def f8(x):
    c, t = x.c, x.t
    layer(c, "i29_q2", lambda cc: bg_pastel(cc, "#FFF1D6", "#E4F4FF"))
    w1 = wt(x, 1, ["Evet!", "İki,", "dört,", "altı.", "Üç", "bisikletin", "altı", "tekerleği", "var!"])
    for j, (bx, bc) in enumerate(BK):
        k = pop(t, 0.4 + 0.2 * j, 0.5)
        tw = w1[1 + j]
        g = 1.0 if tw <= t < tw + 0.7 else 0.0
        bisiklet(c, bx, 440, 0.95, t, bc, k, 0.0, g)
        if t >= tw:
            halka(c, bx - 62 * 0.95, 440 - 44 * 0.95, 52, 52, t, vis(t, tw, tw + 0.8), "#FF8A00")
            halka(c, bx + 62 * 0.95, 440 - 44 * 0.95, 52, 52, t, vis(t, tw, tw + 0.8), "#FF8A00")
            rozet(c, bx, 268, 2 * (j + 1), pop(t, tw, 0.4), bc, 34, 46)
    quiz_cards(x, 0, 1, 3, [310, 640, 970], 590, 80,
               lambda i, cx, cy, r, hl: text(c, str((4, 6, 8)[i]), 0, r * 0.38, r * 1.25, (RB[1], RB[3], RB[5])[i]),
               1, None, "Kaç tekerlek?", "#E0457B", 0)
    pamuk(c, 105, 712, 0.5, t, "happy", "up" if t > x.at(1) else "down", x.m)
s8 = scene(L8, f8, gaps=[2.0, 0.6], lead=0.7, tail=0.9, sfx=[(1, "chime")], wipe="#FF9F43")

# ------------------------------------------------------------ 9) tekerleme: bulutlardan bulutlara
L9 = ["Haydi, ikişer ikişer tekerlemesi!",
      "İki, iki, hop hop hop! Dört, dört, hop hop hop!",
      "Altı, altı, hop hop hop! Sekiz, sekiz, hop hop hop!",
      "On, on, hop hop hop! İkişer ikişer saydık tam on!"]
CL = [(190, 545), (435, 455), (680, 375), (925, 455), (1170, 545)]
CS = 0.95
def cpos(i):
    if i < 0: return 60.0, 706.0
    return float(CL[i][0]), CL[i][1] - 46 * CS
def f9(x):
    c, t = x.c, x.t
    layer(c, "i29_gk", bg_gokkusagi)
    w1 = wt(x, 1, ["İki,", "iki,", "hop", "hop", "hop!", "Dört,", "dört,", "hop", "hop", "hop!"])
    w2 = wt(x, 2, ["Altı,", "altı,", "hop", "hop", "hop!", "Sekiz,", "sekiz,", "hop", "hop", "hop!"])
    w3 = wt(x, 3, ["On,", "on,", "hop", "hop", "hop!", "İkişer", "ikişer", "saydık", "tam", "on!"])
    LAND = [w1[0], w1[5], w2[0], w2[5], w3[0]]
    SMALL = [w1[2], w1[3], w1[4], w1[7], w1[8], w1[9], w2[2], w2[3], w2[4], w2[7], w2[8], w2[9], w3[2], w3[3], w3[4]]
    HD = 0.6
    for i, (cx_, cy_) in enumerate(CL):
        k = pop(t, 0.4 + 0.1 * i, 0.5)
        if k > 0.03:
            c.save(); c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
            kit.cloud(c, cx_, cy_, CS, 0.98)
            gl = 1.0 if LAND[i] <= t < LAND[i] + 0.7 else 0.0
            if gl: ell(c, cx_, cy_ + 10, 100, 54, "#FFF3A0", 0.6)
            text(c, str(2 * (i + 1)), cx_ + 4, cy_ + 26, 56, RB[(2 * i + 1) % 6], "#FFFFFF", 5)
            c.restore()
    px_, py_ = cpos(-1); lift = 0.0; air = False; sq = 0.0
    for i in range(5):
        a, b = LAND[i] - HD, LAND[i]
        if t >= b:
            px_, py_ = cpos(i)
            if t - b < 0.2: sq = 0.12 * (1 - (t - b) / 0.2)
        elif t >= a:
            u = (t - a) / HD; e = ease_io(u)
            xa, ya = cpos(i - 1); xb, yb = cpos(i)
            px_, py_ = lerp(xa, xb, e), lerp(ya, yb, e); lift = 70 * 4 * u * (1 - u); air = True
            break
        else:
            px_, py_ = cpos(i - 1); break
    sl = 0.0
    if not air:
        for ts in SMALL:
            if ts <= t < ts + 0.3:
                u = (t - ts) / 0.3; sl = 26 * 4 * u * (1 - u)
    fin = t > w3[5]
    pamuk(c, px_, py_ - lift - sl, 0.5, t, "laugh" if (t >= LAND[0] - 0.3) else "happy", "up" if (air or fin) else "wave", x.m, 0, sq, shade=not (air or sl > 1))
    tospik(c, 1195, 708, 0.5, t, 0.0, "happy", True)
    if t >= LAND[0]:
        for k_ in range(3):
            u_ = (t * 0.7 + k_ / 3) % 1
            text(c, "♪♫"[k_ % 2], 380 + k_ * 260, 300 - 80 * u_, 46, "#FFE066", "#7A4B22", 3, a=1 - u_)
    plate_text(c, "İkişer ikişer tekerleme", 640, 100, 52, "#7A55C8", pop(t, 0.3, 0.45))
    if t > w3[9] + 0.1: confetti(c, t - w3[9] - 0.1, 640, 300, seed=29)
s9 = scene(L9, f9, gaps=[0.6, 0.4, 0.4, 0.4], lead=0.7, tail=1.1, sfx=[(1, "boing"), (2, "boing"), (3, "chime")], wipe="#9B5DE5")

# ------------------------------------------------------------ 10) kapanis
s10 = outro_scene(["İkişer ikişer saymayı öğrendik. Aferin sana!", "Yeni maceralarda görüşürüz. Hoşça kalın!"], "sabah")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
EPISODES = [("20261229_u3_ikiser", SCENES, 1280, 720, 20261232)]


def cover(f):
    c = f.c
    layer(c, "i29_cov", bg_bulut)
    merdiven(c, 380, 664, 150, 62, 5, 1.0, None, None, None)
    for i in range(1, 6):
        xx = 380 + (i - 1) * 150; top = 664 - i * 62
        text(c, str(2 * i), xx + 75, top + 50, 54, "#FFFFFF", "#7A3A8C", 5)
    ordek(c, 380 + 4 * 150 + 38, 664 - 5 * 62 - 14, 0.62, 1.0, 1.0, False, 0.0)
    ordek(c, 380 + 4 * 150 + 108, 664 - 5 * 62 - 14, 0.62, 1.0, 1.0, False, 0.0)
    pamuk(c, 190, 712, 0.95, 1.0, "laugh", "up", 0.6)
    fishbowl(f, 1205, 300, 50, 1.0)
COVERS = {"20261229_u3_ikiser": cover}
