"""29 Aralik - Short: Eksik parca hangisi? (720x1280)
Oda zemini + yap-boz cercevesi. Tur 1: kelebegin eksik kanadi (renk/desen eslestirme), Tur 2: arabanin eksik tekerlegi (sekil/parca).
Secenekler 1-2-3 numarali kartlar; dogru parca karttan ucup yerine oturur. Sonda kisa tekerleme."""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit
from obj_eksik import *
from ortak import dots, fly

CXS = (124, 360, 596); CY = 850


def make_round(cfg, wipe):
    th = cfg["th"]; acc = THEMES[th][4]; good = cfg["good"]
    def fn(x):
        c, t = x.c, x.t
        room_bg(c, t, th)
        aa = x.at(5); ans = t >= aa
        kk = seg(t, aa + 0.55, aa + 1.35); land = aa + 1.35
        filled = t >= land; ta = t - land
        # ---- baslik
        if not ans:
            fit_plate(c, "Eksik parça hangisi?", 360, 80, 54, pop(t, 0.12), "#5B3FA8", 540)
        else:
            fit_plate(c, cfg["ans_title"], 360, 80, 54, pop(t, aa), "#1F9E5A", 540)
        # ---- cerceve + resim
        kb = pop(t, 0.1, 0.5)
        if kb > 0.03:
            c.save(); c.translate(360, 430); c.scale(kb, kb); c.translate(-360, -430)
            board(c, th, lambda cc: cfg["pic"](cc, t, filled, ta))
            c.restore()
        # ---- secenek kartlari
        for i in range(3):
            li = 2 + i
            k = pop(t, x.at(li) - 0.12, 0.4)
            speaking = x.at(li) <= t < x.end(li) and not ans
            zoom = 1.0 + (0.08 if speaking else 0.0)
            lift = 0.0
            if not ans:
                state = "idle"
            elif i == good:
                state = "gone" if kk > 0 else "good"
                lift = abs(math.sin((t - aa) * 7)) * 10 if kk <= 0 else 0.0
                zoom = 1.06
            else:
                state = "dim"
            option_card(c, t, CXS[i], CY, k, state, acc, cfg["pieces"][i], i + 1, zoom, lift)
        # ---- ucan parca
        if 0 < kk < 1:
            p0 = (CXS[good], CY); p1 = cfg["hole"]
            fx, fy = fly(kk, p0, p1, 160)
            cfg["fly_draw"](c, fx, fy, kk, t)
        if filled:
            confetti(c, ta, cfg["hole"][0], cfg["hole"][1] - 40, 56, seed=cfg["seed"])
        # ---- dusunme noktalari ve Pamuk
        if not ans and t > x.end(4):
            dots(c, t, x.end(4), 545, 1095, "#5B3FA8", 3, 0.45)
        if not ans:
            pamuk(c, 360, 1240, 0.74, t, "think", "cheek", x.m, 0, 0)
        else:
            h_, sq_ = hop(t, aa + 0.1, 36, 0.5, 2)
            pamuk(c, 360, 1240, 0.74, t, "laugh", "up", x.m, h_, sq_)
    sfx = [(0, "pop"), (5, "chime")]
    return scene(cfg["lines"], fn, gaps=[0.3, 0.2, 0.12, 0.12, 1.5, 0.2], lead=0.2, tail=0.85, sfx=sfx, wipe=wipe)


def fly_wing(c, fx, fy, kk, t):
    s = lerp(0.48, 1.0, ease_io(kk))
    wing(c, fx - WING_C[0] * s, fy - WING_C[1] * s, s, "pembe")


def fly_wheel(c, fx, fy, kk, t):
    wheel(c, fx, fy, lerp(62, CAR_R, ease_io(kk)), kk * 7)


cfg1 = dict(th="p", pic=pic_kelebek, good=1, hole=(PX + 290 + WING_C[0], PY + 250 + WING_C[1]),
            pieces=[pc_wing("mavi"), pc_wing("pembe"), pc_tri], fly_draw=fly_wing, seed=31,
            ans_title="İki numara: kanat!",
            lines=["Kelebeğin bir kanadı eksik!", "Hangisi uyar?", "Bir mi?", "İki mi?", "Üç mü?", "Evet! İki numara, kanat!"])
cfg2 = dict(th="l", pic=pic_araba, good=2, hole=(PX + CAR_RW[0], PY + CAR_RW[1]),
            pieces=[pc_star, pc_box, pc_wheel], fly_draw=fly_wheel, seed=47,
            ans_title="Üç numara: tekerlek!",
            lines=["Arabanın bir parçası eksik!", "Hangisi uyar?", "Bir mi?", "İki mi?", "Üç mü?", "Doğru! Üç numara, tekerlek!"])


# ---------------------------------------------------------------- 0) acilis
def intro(x):
    c, t = x.c, x.t
    room_bg(c, t, "m")
    fit_plate(c, "Eksik parça hangisi?", 360, 150, 70, pop(t, 0.15), "#2FB48F", 560)
    # bos yuva
    e_ = x.end(0) - 0.55
    filled = t >= e_
    sx_, sy_ = 360, 700
    k = pop(t, 0.5, 0.5)
    if k > 0.03:
        c.save(); c.translate(sx_, sy_); c.scale(k, k)
        rrect(c, -122, -122, 244, 244, 40, "#FFFFFF", .55)
        c.save(); rr_path(c, -122, -122, 244, 244, 40); col(c, "#7A5BD0"); c.set_line_width(7); c.set_dash([18, 13], -t * 26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
        if not filled:
            q = 1 + .08 * math.sin(t * 5); c.save(); c.scale(q, q); text(c, "?", 0, 50, 150, "#7A5BD0", "#FFFFFF", 7); c.restore()
        c.restore()
    cols = ("#FF6FB0", "#FFB02E", "#4FA3FF")
    for i, (px, py) in enumerate(((130, 440), (360, 390), (590, 440))):
        kp = pop(t, 0.3 + i * 0.25, 0.5)
        if kp < 0.03:
            continue
        if i == 1 and t >= e_:   # sari parca yuvaya ziplar
            u = seg(t, e_, e_ + 0.5)
            fx, fy = fly(u, (px, py), (sx_, sy_), 120)
            puzzle_piece(c, fx, fy, lerp(0.8, 1.45, ease_io(u)), cols[i], t, i)
        else:
            puzzle_piece(c, px, py - 10 * abs(math.sin(t * 3 + i * 1.2)), 0.8 * kp, cols[i], t, i, 0.08 * math.sin(t * 2 + i))
    if t >= e_ + 0.5:
        confetti(c, t - e_ - 0.5, sx_, sy_ - 40, 48, seed=12)
    h_, sq_ = hop(t, 0.9, 40, 0.55, 2)
    pamuk(c, 360, 1240, 1.0, t, "happy", "wave" if t < e_ else "up", x.m, h_, sq_)


s0 = scene(["Merhaba! Eksik parçayı bulalım!"], intro, gaps=[0.3], lead=0.25, tail=0.6, sfx=[(0, "pop")], trans=False)
s1 = make_round(cfg1, "#FF8FB1")
s2 = make_round(cfg2, "#C084FC")


# ---------------------------------------------------------------- 3) tekerleme
def outro(x):
    c, t = x.c, x.t
    room_bg(c, t, "m")
    last = x.at(3)
    fit_plate(c, "Tam oldu!", 360, 80, 60, pop(t, 0.1), "#1F9E5A", 520)
    for i, (y0, picfn) in enumerate(((130, lambda cc: pic_kelebek(cc, t, True, t + 1.0)), (528, lambda cc: pic_araba(cc, t, True, t + 0.2)))):
        act = (x.at(0) <= t < x.at(2)) if i == 0 else (x.at(2) <= t < x.at(3))
        h_ = hop(t, x.at(0) if i == 0 else x.at(2), 14, 0.5, 1)[0]
        k = pop(t, 0.2 + i * 0.25, 0.5)
        c.save(); c.translate(0, -h_)
        mini_frame(c, y0, 0.66, "p" if i == 0 else "l", picfn, act or t >= last, k)
        c.restore()
    if t >= last:
        confetti(c, t - last, 360, 520, 70, seed=44)
        for j in range(6):
            a_ = t * 1.3 + j * 1.05
            twinkle(c, t, 360 + math.cos(a_) * 330, 520 + math.sin(a_ * 1.2) * 360, 18, ph=j)
    h_, sq_ = hop(t, last + 0.1, 40, 0.5, 2)
    pamuk(c, 360, 1240, 0.85, t, "laugh" if t >= last else "happy", "wave" if t >= last else "down", x.m, h_, sq_)


s3 = scene(["Eksik parçayı bulalım,", "Yerine tam koyalım!", "Şimdi hepsi tamam, yaşasın!", "Hoşça kalın!"],
           outro, gaps=[0.2, 0.25, 0.25, 0.3], lead=0.25, tail=0.9, sfx=[(2, "chime")], wipe="#FF8FB1")

SCENES = [s0, s1, s2, s3]
EPISODES = [("20261229_s1_eksik", SCENES, VW, VH, 20261233)]
