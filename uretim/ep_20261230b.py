"""30 Aralik - uzun video B: Ailemiz (aile albumu).
Album kapagi acilir, aile fotografi + 'Bu kim?'; sayfa cevirerek anne-baba / nine-dede / bebek-Pamuk tanisma (yapiskan not '?' acilir);
yemek masasinda sayma (bir-alti), 'Pamuk'un annesi kim?' sorusu, 'Kim kimin?' eslestirme, boy siralamasi, 'Fotografta kim yok?' sorusu,
bahcede aile tekerlemesi ve kapanis. Yeni ozgun karakterler: obj_aile.py (anne, baba, nine, dede, bebek)."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *
from obj_aile import *
import kit


def vis(t, t0, t1=None, d=0.4):
    k = pop(t, t0, d)
    if t1 is not None and t > t1:
        k *= max(0.0, 1 - (t - t1) / 0.3)
    return k


def kalpler(c, t, t0, cx, cy, n=7, seed=1, spread=160, rise=190, size=0.34):
    """t0'dan itibaren yukari yuzen kalpler"""
    if t < t0: return
    rng = random.Random(seed)
    for i in range(n):
        ph = rng.random(); u = ((t - t0) * 0.45 + ph) % 1.0
        x = cx + (rng.random() - 0.5) * 2 * spread + math.sin(t * 2 + i) * 14
        y = cy - u * rise
        a = min(1.0, u * 5) * (1 - u)
        c.save(); c.translate(x, y); c.scale(size * (0.7 + 0.5 * rng.random()), size * (0.7 + 0.5 * rng.random()))
        c.new_path(); c.move_to(0, 46); c.curve_to(-96, -14, -62, -84, 0, -36); c.curve_to(62, -84, 96, -14, 0, 46); c.close_path()
        col(c, ("#FF6B8B", "#FF9FB8", "#FFB347", "#FF5E92")[i % 4], a); c.fill(); c.restore()


# ------------------------------------------------------------ 0) acilis: album kapagi acilir, aile fotografi, "Bu kim?"
L0 = ["Aile albümümüz açıldı! Bu fotoğrafta kimler var?", "Haydi, hepsini tanıyalım!"]
ROW = ["dede", "nine", "baba", "anne", "pamuk", "bebek"]
RXS = [-340, -204, -68, 74, 212, 345]


def f0(x):
    c, t = x.c, x.t
    layer(c, "a30_masa", bg_masa)
    z = 1.0 + 0.05 * ease_io(seg(t, 0, 7))
    c.save(); camera(c, z, 640, 400)
    ob = ease_out(seg(t, 0.7, 1.5))
    if ob > 0.02:
        kitap_acik(c, 640, 405, 1040 * ob + 10, 520, 1.0)
    if ob > 0.9:
        k = pop(t, 1.1, 0.5)
        st = {}
        for i, who in enumerate(ROW):
            hh, sq_ = hop(t, x.at(1) + 0.45 + i * 0.42, 26, 0.45, 1)
            st[who] = dict(lift=hh, sq=sq_, arms="up" if hh > 0 else "down", mood="laugh" if hh > 0 else "happy")
        grup_foto(c, 640, 410, 900, 360, ROW, RXS, 0.74, t, k, x.m, st)
    # kapak (acilirken x'te daralir)
    if t < 1.55:
        kk = pop(t, 0.0, 0.5)
        a = 1.0 - ease_io(seg(t, 0.75, 1.5))
        if a > 0.02:
            c.save(); c.translate(640 - 250, 0); c.scale(a, 1); c.translate(-(640 - 250), 0)
            album_kapak(c, 640, 405, 500, 520, kk, t)
            c.restore()
    c.restore()
    fit_plate(c, "Bu kim?", 640, 92, 62, pop(t, 0.2, 0.45), "#E0457B", 560)
    tospik(c, 1195, 712, 0.46, t, x.m * 0.0, "happy", True)
    if t > 1.6 and t < 4.2:
        for q in range(3):
            twinkle(c, t, 150 + q * 490, 640 - 30 * (q % 2), 18, "#FFF3A0", q)


s0 = scene(L0, f0, gaps=[0.5, 0.4], lead=0.25, tail=0.9, sfx=[(0.1, "pop"), (1.2, "chime")], wipe="#FF8FB1")


# ------------------------------------------------------------ 1-3) album sayfalari
FOTO_W, FOTO_H = 306, 336
PAGE_L, PAGE_R, PAGE_Y = 415, 865, 372


def make_spread(L, left, right, wipe, flip, sfx, gaps, pam_hint):
    def fn(x):
        c, t = x.c, x.t
        layer(c, "a30_masa", bg_masa)
        kitap_acik(c, 640, 385, 900, 490, 1.0)
        fit_plate(c, "Aile albümü", 640, 80, 50, pop(t, 0.2, 0.45), "#E0457B", 560)
        for (who, pcx, t_show, t_rev) in ((left, PAGE_L, (1.05 if flip else 0.5), x.at(1)),
                                          (right, PAGE_R, x.at(2) - 0.35, x.at(3))):
            kk = pop(t, t_show, 0.5)
            if kk <= 0.03: continue
            rev = t >= t_rev
            hh, sq_ = hop(t, t_rev + 0.45, 28, 0.5, 2)
            arms = "up" if (rev and t < t_rev + 2.4) else "down"
            foto(c, pcx, PAGE_Y, FOTO_W, FOTO_H, who, t, kk, x.m if (rev and who == "pamuk" and t < t_rev + 3.0) else 0.0,
                 "laugh" if (rev and t < t_rev + 2.4) else "happy", arms, FOTO_S[who], hh, sq_, glow=(1.0 if (rev and t < t_rev + 1.0) else 0.0))
            if not rev or t < t_rev + 0.45:
                u = seg(t, t_rev, t_rev + 0.45)
                soru_notu(c, pcx, PAGE_Y, FOTO_W + 14, kk * (1 - u), 0.08 + 1.4 * u, "#FFE066", t)
            etiket(c, pcx, 590, NAME[who], pop(t, t_rev + 0.12, 0.45), WCOL[who], 44)
            if rev and t < t_rev + 2.2:
                for q in range(4):
                    a = t * 1.6 + q * 1.57
                    twinkle(c, t, pcx + math.cos(a) * (FOTO_W / 2 + 44), PAGE_Y + math.sin(a) * (FOTO_H / 2 + 38), 18, "#FFF3A0", q)
        if flip:
            sayfa_cevir(c, 640, 385, 900, 490, seg(t, 0.42, 1.05))
        wait = (not (t >= x.at(1))) or (x.end(1) < t < x.at(2) + 1.0) or (x.end(2) < t < x.at(3))
        thinking = (x.end(0) < t < x.at(1)) or (x.end(2) < t < x.at(3))
        talking_rev = (x.at(1) <= t < x.end(1) + 0.5) or (t >= x.at(3))
        pamuk(c, 95, 712, 0.5, t, "think" if thinking else ("laugh" if talking_rev else "happy"),
              "cheek" if thinking else ("up" if talking_rev else "down"), x.m)
        tospik(c, 1195, 712, 0.46, t, 0.0, "happy", True)
    return scene(L, fn, gaps=gaps, lead=0.5, tail=0.9, sfx=sfx, wipe=wipe)


L1 = ["Bu kim?", "Evet, bu anne! Annem bana sarılır, bana masal okur.", "Peki bu kim?", "Doğru, bu baba! Babam beni omuzlarında gezdirir."]
s1 = make_spread(L1, "anne", "baba", "#FF9F43", False, [(1, "ding"), (3, "ding")], [1.7, 0.5, 1.6, 0.5], None)
L2 = ["Bu kim? Gözlüğü var, kurabiye yapar!", "Evet, bu nine! Ninem bize kurabiye pişirir.", "Peki bu kim? Bıyığı var, bastonla yürür!", "Doğru, bu dede! Dedem bana hikâye anlatır."]
s2 = make_spread(L2, "nine", "dede", "#9B5DE5", True, [(0.45, "whoosh"), (1, "ding"), (3, "ding")], [1.5, 0.5, 1.5, 0.5], None)
L3 = ["Bu minik kim? Emziği var!", "Evet, bu bebek kardeşim! O daha çok küçük.", "Ya bu kim?", "Bu da benim, Pamuk! Hepimiz bir aileyiz."]
s3 = make_spread(L3, "bebek", "pamuk", "#2EC27E", True, [(0.45, "whoosh"), (1, "ding"), (3, "chime")], [1.5, 0.5, 1.4, 0.5], None)


# ------------------------------------------------------------ 4) yemek masasi: kac kisiyiz? bir-alti
L4 = ["Şimdi hep birlikte yemek zamanı! Kaç kişiyiz? Sayalım!",
      "Nine bir. Dede iki. Bebek üç.",
      "Ben dört. Anne beş. Baba altı.",
      "Altı kişiyiz! Altı kişilik koca bir aile!",
      "Afiyet olsun!"]
SEAT = [("nine", 160), ("dede", 352), ("bebek", 542), ("pamuk", 734), ("anne", 932), ("baba", 1135)]
SD = 1.15
SEAT_Y = {"bebek": 632}
TABLE_Y = 566


def f4(x):
    c, t = x.c, x.t
    layer(c, "a30_yemek", bg_yemek)
    camera(c, 1.0 + 0.04 * ease_io(seg(t, 0, x.dur)), 640, 420)
    w1 = wt(x, 1, ["Nine", "bir.", "Dede", "iki.", "Bebek", "üç."])
    w2 = wt(x, 2, ["Ben", "dört.", "Anne", "beş.", "Baba", "altı."])
    NAMET = [w1[0], w1[2], w1[4], w2[0], w2[2], w2[4]]
    NUMT = [w1[1], w1[3], w1[5], w2[1], w2[3], w2[5]]
    end_all = t >= x.at(3)
    bebek_sandalye(c, 542, 640, 1.0)
    for i, (who, px) in enumerate(SEAT):
        fy = SEAT_Y.get(who, 660)
        hh, sq_ = hop(t, NAMET[i], 22, 0.45, 2)
        said = NAMET[i] <= t < NAMET[i] + 1.0
        arms = "up" if (end_all or said) else "down"
        mood = "laugh" if (end_all or said) else "happy"
        kisi(c, who, px, fy, SD, t, mood, arms, x.m if who == "pamuk" else 0.0, hh, sq_, None, (0, 0), 0.0, False, ph=i * 0.8)
    masa_on(c, t, TABLE_Y)
    for i, (who, px) in enumerate(SEAT):
        kase(c, px, TABLE_Y + 12, t, True, "#FFB347" if who != "bebek" else "#FFD9A0", 0.9 if who != "bebek" else 0.7, ph=i * 0.17)
    fishbowl(x.f, 638, TABLE_Y - 42, 42, t)
    for i, (who, px) in enumerate(SEAT):
        top = SEAT_Y.get(who, 660) - boy(who, SD)
        yy = max(70, top - 50)
        rozet(c, px, yy, i + 1, pop(t, NUMT[i], 0.4), RB[i % 6], 34, 46)
        if NAMET[i] <= t < NAMET[i] + 1.2:
            halka(c, px, top + 70, 80, 120, t, vis(t, NAMET[i], NAMET[i] + 1.1), "#FF8A00")
    ttl = "Altı kişiyiz!" if end_all else "Kaç kişiyiz?"
    fit_plate(c, ttl, 640, 112, 60, pop(t, 0.3 if not end_all else x.at(3), 0.45), "#E0457B", 560)
    if end_all:
        kalpler(c, t, x.at(3) + 0.2, 640, 440, 9, 4, 420, 230)
    if t > x.at(4): confetti(c, t - x.at(4), 640, 330, seed=41)
s4 = scene(L4, f4, gaps=[0.6, 0.4, 0.5, 0.5, 0.4], lead=0.5, tail=1.0, sfx=[(1, "pop"), (2, "pop"), (3, "chime")], wipe="#FF9F43")


# ------------------------------------------------------------ kart sorusu (ortak)
def kartlar(x, ql, ol, al, cxs, cy, r, whos, good, title, tcolor, tops):
    """ql: soru cumlesi, ol: secenek cumlesi (kartlar sirayla vurgulanir), al: cevap cumlesi"""
    c, t = x.c, x.t
    ans = t >= x.at(al)
    ow = wt(x, ol, tops)
    for i, who in enumerate(whos):
        k = pop(t, x.at(ql) + 0.25 + i * 0.16)
        spk = (ow[2 * i] <= t < ow[2 * i] + 0.85) and not ans
        hl = ans and i == good
        yy = cy - (16 * abs(math.sin(t * 6)) if hl else 0)
        rr = r * (1.1 if hl else (1.06 if spk else 1.0))
        if card(c, cxs[i], yy, rr, k, "#E7E4EF" if ans and not hl else "#FFF7E8", "#2EC27E" if hl else ("#FF8A00" if spk else "#FFB800")):
            c.save(); c.translate(cxs[i], yy); c.scale(k, k)
            sc_ = 1.95 * rr / boy(who, 1.0)
            kisi(c, who, 0, rr * 0.88, sc_, t, "happy" if not hl else "laugh", "down" if not hl else "up", 0.0, 0.0, 0.0, None, (0, 0), 0.0, False)
            c.restore()
        if hl:
            for j in range(5):
                a = t * 1.5 + j * 1.256
                twinkle(c, t, cxs[i] + math.cos(a) * (rr + 40), yy + math.sin(a) * (rr + 36), 20, ph=j)
    fit_plate(c, title, 640, 112, 58, pop(t, x.at(ql) - 0.2), tcolor, 1000)
    if ans:
        confetti(c, t - x.at(al), cxs[good], cy - 60, seed=60 + al)
    if not ans and t > x.end(ol):
        dots(c, t, x.end(ol), 640, 676, tcolor)


# ------------------------------------------------------------ 5) Pamuk'un annesi kim?
L5 = ["Soru zamanı! Benim annem kim?", "Nine mi? Anne mi? Baba mı?", "Evet! Anne, benim annem. Aferin sana!"]


def f5(x):
    c, t = x.c, x.t
    layer(c, "a30_p5", lambda cc: bg_pastel(cc, "#DDF3FF", "#FFF1D6", 5))
    kartlar(x, 0, 1, 2, [480, 780, 1080], 410, 130, ["nine", "anne", "baba"], 1, "Pamuk'un annesi kim?", "#7A55C8", ["Nine", "mi?", "Anne", "mi?", "Baba", "mı?"])
    ans = t >= x.at(2)
    hh, sq_ = hop(t, x.at(2) + 0.1, 36, 0.5, 2)
    pamuk(c, 150, 690, 1.0, t, "laugh" if ans else ("think" if t > x.end(0) else "happy"), "up" if ans else ("cheek" if t > x.end(0) else "down"), x.m, hh, sq_)
    if ans:
        kalpler(c, t, x.at(2) + 0.3, 770, 560, 6, 5, 110, 150)
s5 = scene(L5, f5, gaps=[2.0 * 0 + 0.5, 2.6, 0.5], lead=0.6, tail=1.0, sfx=[(2, "chime")], wipe="#2E9BFF")


# ------------------------------------------------------------ 6) Kim kimin? eslestirme
L6 = ["Şimdi eşleştirme oyunu! Kim kimin?",
      "Anne, minik bebeğine sarılıyor. Anne kiminle eşleşir?",
      "Evet! Anne ve bebek!",
      "Peki dede kiminle eşleşir? İpucu: Birlikte çay içerler.",
      "Doğru! Dede ve nine!"]
MC = {"anne": (330, 245), "dede": (330, 535), "nine": (950, 245), "bebek": (950, 535)}
MR = 100


def bez(p0, p1, p2, p3, u):
    a = (1 - u) ** 3; b = 3 * u * (1 - u) ** 2; cc = 3 * u * u * (1 - u); d = u ** 3
    return (a * p0[0] + b * p1[0] + cc * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + cc * p2[1] + d * p3[1])


def baglan(c, t, a, b, u, color):
    if u <= 0.01: return
    p0 = (a[0] + MR + 8, a[1]); p3 = (b[0] - MR - 8, b[1])
    p1 = (p0[0] + 190, p0[1]); p2 = (p3[0] - 190, p3[1])
    pts = [bez(p0, p1, p2, p3, i / 40.0 * u) for i in range(41)]
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    col(c, color, 0.9); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    col(c, "#FFFFFF", 0.7); c.set_line_width(4); c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()
    for j in range(1, 5):
        hx, hy = bez(p0, p1, p2, p3, (j / 5.0) * u)
        kit.heart(c, hx, hy, 0.24 + 0.02 * math.sin(t * 6 + j), "#FF5E92")


def f6(x):
    c, t = x.c, x.t
    layer(c, "a30_p6", lambda cc: bg_pastel(cc, "#FFEAF3", "#E6F4FF", 6))
    fit_plate(c, "Kim kimin?", 640, 100, 60, pop(t, 0.25, 0.45), "#E0457B", 560)
    u1 = ease_io(seg(t, x.at(2), x.at(2) + 1.3)); u2 = ease_io(seg(t, x.at(4), x.at(4) + 1.3))
    baglan(c, t, MC["anne"], MC["bebek"], u1, "#FF8FB1")
    baglan(c, t, MC["dede"], MC["nine"], u2, "#7FD36B")
    hint1 = x.at(1) <= t < x.end(1) + 1.8
    hint2 = x.at(3) <= t < x.end(3) + 1.8
    done1 = u1 >= 0.999; done2 = u2 >= 0.999
    for i, who in enumerate(("anne", "dede", "nine", "bebek")):
        cx_, cy_ = MC[who]
        k = pop(t, 0.35 + 0.14 * i, 0.5)
        hl = (who == "anne" and hint1) or (who == "dede" and hint2)
        ok = (who in ("anne", "bebek") and done1) or (who in ("dede", "nine") and done2)
        zoom = 1.0 + (0.06 * abs(math.sin(t * 5)) if hl else 0.0)
        if card(c, cx_, cy_, MR * zoom, k, "#FFF7E8" if not ok else "#EAFBE7", "#2EC27E" if ok else ("#FF8A00" if hl else "#FFB800")):
            c.save(); c.translate(cx_, cy_); c.scale(k, k)
            arms = "hold" if (who == "anne" and hint1) else ("up" if ok else "down")
            kisi(c, who, 0, MR * 0.86, 1.95 * MR / boy(who, 1.0), t, "laugh" if ok else "happy", arms, 0.0, 0, 0, None, (0, 0), 0.0, False)
            c.restore()
        etiket(c, cx_, cy_ + MR + 30, NAME[who], pop(t, 0.6 + 0.14 * i, 0.45), WCOL[who], 34)
    if hint1:
        kalpler(c, t, x.at(1) + 0.4, 640, 420, 5, 8, 110, 130, 0.3)
    if hint2:
        fincan(c, MC["dede"][0] + 150, MC["dede"][1] - 20, 0.78, t, pop(t, x.at(3) + 1.6, 0.4), 0.0)
        fincan(c, MC["nine"][0] - 150, MC["nine"][1] - 20, 0.78, t, pop(t, x.at(3) + 1.8, 0.4), 0.3)
    if done1 and t < x.at(2) + 3.0:
        confetti(c, t - x.at(2) - 1.3, 640, 400, 40, seed=71)
    if done2:
        confetti(c, t - x.at(4) - 1.3, 640, 400, 50, seed=72)
    thinking = (x.end(1) < t < x.at(2)) or (x.end(3) < t < x.at(4))
    pamuk(c, 640, 712, 0.6, t, "think" if thinking else ("laugh" if (done1 and t < x.at(3)) or done2 else "happy"), "cheek" if thinking else "down", x.m)
s6 = scene(L6, f6, gaps=[0.5, 2.4, 0.5, 2.4, 0.5], lead=0.5, tail=1.0, sfx=[(2, "ding"), (4, "chime")], wipe="#FF8FB1")


# ------------------------------------------------------------ 7) boy siralamasi
L7 = ["Şimdi boylarımıza bakalım. Kim en küçük, kim en uzun?",
      "Haydi, küçükten büyüğe sıralanalım!",
      "En küçük bebek. Sonra ben, sonra nine.",
      "Sonra dede, sonra anne. En uzun baba!"]
SORTED = ["bebek", "pamuk", "nine", "dede", "anne", "baba"]
SLOT_X = [150, 340, 535, 735, 940, 1140]
START = ["anne", "bebek", "baba", "nine", "pamuk", "dede"]
SB = 0.95


def f7(x):
    c, t = x.c, x.t
    layer(c, "a30_salon", bg_salon)
    fit_plate(c, "Boy sırası", 640, 104, 58, pop(t, 0.25, 0.45), "#3F7BE0", 560)
    mv0 = x.end(1) + 0.2; mvd = 3.0
    w2 = wt(x, 2, ["En", "küçük", "bebek.", "Sonra", "ben,", "sonra", "nine."])
    w3 = wt(x, 3, ["Sonra", "dede,", "sonra", "anne.", "En", "uzun", "baba!"])
    RT = {"bebek": w2[2], "pamuk": w2[4], "nine": w2[6], "dede": w3[1], "anne": w3[3], "baba": w3[6]}
    for who in sorted(START, key=lambda w: -SLOT_X[SORTED.index(w)]):
        i0 = START.index(who); i1 = SORTED.index(who)
        u = ease_io(seg(t, mv0 + 0.18 * i0, mv0 + 0.18 * i0 + mvd - 1.1))
        px = lerp(SLOT_X[i0], SLOT_X[i1], u)
        moving = 0.001 < u < 0.999
        hh = abs(math.sin(t * 9 + i0)) * 18 if moving else 0.0
        done = t > RT[who] if u >= 0.999 else False
        h2, s2_ = hop(t, RT[who], 24, 0.45, 1) if u >= 0.999 else (0.0, 0.0)
        kisi(c, who, px, 640, SB * (1 + 0.0), t, "laugh" if (done and t < RT[who] + 1.5) else "happy", "up" if (done and t < RT[who] + 1.5) else "down",
             x.m if who == "pamuk" else 0.0, hh + h2, s2_, (t * 9 + i0) if moving else None, (0, 0), 0.0, True, ph=i0 * 0.6)
    if t > mv0 + mvd:
        for who in SORTED:
            i1 = SORTED.index(who)
            top = 640 - boy(who, SB)
            rozet(c, SLOT_X[i1], max(60, top - 44), i1 + 1, pop(t, RT[who] + 0.05, 0.4), RB[i1], 30, 42)
        etiket(c, SLOT_X[0], 640 - boy("bebek", SB) - 92, "en küçük", pop(t, RT["bebek"], 0.45), "#16AFCB", 30)
        etiket(c, SLOT_X[5], 640 - boy("baba", SB) - 100, "en uzun", pop(t, RT["baba"], 0.45), "#3F7BE0", 30)
        if t > RT["baba"] + 0.2:
            confetti(c, t - RT["baba"] - 0.2, 640, 300, 40, seed=75)
        # boy cizgisi
        top_b = 640 - boy("baba", SB)
        col(c, "#3F7BE0", 0.55); c.set_line_width(4); c.set_dash([12, 10], t * 12)
        c.move_to(SLOT_X[0] - 70, top_b - 6); c.line_to(SLOT_X[5] + 80, top_b - 6); c.stroke(); c.set_dash([])
s7 = scene(L7, f7, gaps=[0.5, 3.1, 0.5, 0.5], lead=0.5, tail=1.2, sfx=[(1, "whoosh"), (3, "chime")], wipe="#2E9BFF")


# ------------------------------------------------------------ 8) fotografta kim yok?
L8 = ["Son soru! Bu fotoğrafta kim yok?", "Dede mi? Bebek mi? Anne mi?", "Evet! Fotoğrafta bebek yok. Bebek de bize katıldı!"]
G8 = ["dede", "nine", "baba", "anne", "pamuk"]
G8X = [-380, -225, -70, 85, 235]


def f8(x):
    c, t = x.c, x.t
    layer(c, "a30_masa", bg_masa)
    ans = t >= x.at(2)
    k = pop(t, 0.3, 0.5)
    land = x.at(2) + 0.55
    hh, sq_ = hop(t, land, 34, 0.5, 2)
    st = {"bebek": dict(lift=hh, sq=sq_, arms="up", mood="laugh")}
    for who in G8:
        a = hop(t, land + 0.3, 16, 0.4, 1)
        st[who] = dict(lift=a[0], sq=a[1], arms="up" if t >= land else "down", mood="laugh" if t >= land else "happy")
    order = G8 + (["bebek"] if t >= land else [])
    xs = G8X + ([395] if t >= land else [])
    grup_foto(c, 640, 322, 1000, 320, order, xs, 0.68, t, k, x.m, st,
              ghost=None if t >= land else ("bebek", 395, 0.8))
    pamuk_hint = t > x.end(1) and not ans
    kartlar(x, 0, 1, 2, [310, 640, 970], 600, 84, ["dede", "bebek", "anne"], 1, "Fotoğrafta kim yok?", "#E0457B", ["Dede", "mi?", "Bebek", "mi?", "Anne", "mi?"])
    if t >= land:
        kalpler(c, t, land + 0.2, 640, 400, 8, 9, 380, 200)
s8 = scene(L8, f8, gaps=[0.4, 2.4, 0.5], lead=0.5, tail=1.1, sfx=[(2, "chime")], wipe="#9B5DE5")


# ------------------------------------------------------------ 9) aile tekerlemesi (bahce)
L9 = ["Haydi, aile tekerlemesi!",
      "Anne sarılır, baba güler.",
      "Nine örer, dede anlatır.",
      "Bebek uyur, ben zıplarım.",
      "Hep birlikte, hep sevgiyle!"]
PARK = [("nine", 190), ("dede", 372), ("anne", 560), ("baba", 750), ("pamuk", 940), ("bebek", 1100)]
PS = 0.95


def f9(x):
    c, t = x.c, x.t
    layer(c, "a30_bahce", bg_bahce)
    fit_plate(c, "Aile tekerlemesi", 640, 96, 54, pop(t, 0.3, 0.45), "#E0457B", 600)
    w1 = wt(x, 1, ["Anne", "sarılır,", "baba", "güler."])
    w2 = wt(x, 2, ["Nine", "örer,", "dede", "anlatır."])
    w3 = wt(x, 3, ["Bebek", "uyur,", "ben", "zıplarım."])
    w4 = wt(x, 4, ["Hep", "birlikte,", "hep", "sevgiyle!"])
    HT = {"anne": w1[0], "baba": w1[2], "nine": w2[0], "dede": w2[2], "bebek": w3[0], "pamuk": w3[2]}
    for i, (who, px) in enumerate(PARK):
        h0, s0_ = hop(t, HT[who], 34, 0.5, 2)
        h4, s4_ = hop(t, w4[0], 40, 0.45, 3)
        hh, sq_ = (h0, s0_) if h0 > 0 else (h4, s4_)
        act = h0 > 0 or h4 > 0
        mood = "sleepy" if (who == "bebek" and HT[who] <= t < HT[who] + 2.2) else ("laugh" if act else "happy")
        arms = {"anne": "belly", "nine": "hold", "dede": "up", "baba": "up", "pamuk": "up"}.get(who, "down") if act else "down"
        if who == "bebek" and mood == "sleepy": arms = "down"
        kisi(c, who, px, 650, PS, t, mood, arms, x.m if who == "pamuk" else 0.0, hh, sq_, None, (0, 0), 0.0, True, ph=i * 0.6)
        if who == "bebek" and HT[who] <= t < HT[who] + 2.4:
            for q in range(3):
                u = ((t - HT[who]) * 0.9 + q * 0.33) % 1
                text(c, "z", px + 40 + q * 18, 470 - 70 * u - q * 16, 34 + q * 8, "#7A55C8", "#FFFFFF", 4, a=1 - u)
    for q in range(4):
        u = (t * 0.5 + q * 0.25) % 1
        if t > x.at(1):
            text(c, "♪♫"[q % 2], 260 + q * 250, 340 - 80 * u, 46, "#FFE066", "#7A4B22", 3, a=1 - u)
    if t > w4[0]:
        kalpler(c, t, w4[0], 640, 400, 10, 12, 480, 220)
    tospik(c, 1225, 712, 0.4, t, 0.0, "happy", True)
    fishbowl(x.f, 70, 560, 42, t)
s9 = scene(L9, f9, gaps=[0.5, 0.35, 0.35, 0.35, 0.3], lead=0.5, tail=1.1, sfx=[(1, "boing"), (2, "boing"), (3, "boing"), (4, "chime")], wipe="#FFC928")


# ------------------------------------------------------------ 10) kapanis
L10 = ["Herkesin ailesi farklıdır, hepsi çok değerli.", "Ailemizi çok seviyoruz. Hoşça kalın!"]
FINAL = [("dede", 165), ("nine", 345), ("baba", 535), ("anne", 725), ("pamuk", 895), ("bebek", 1018)]


def f10(x):
    c, t = x.c, x.t
    layer(c, "a30_bahce", bg_bahce)
    camera(c, 1.0 + 0.06 * ease_io(seg(t, 0, x.dur)), 640, 460)
    for i, (who, px) in enumerate(FINAL):
        hh, sq_ = hop(t, x.at(1) + 0.2 + i * 0.12, 30, 0.5, 2)
        kisi(c, who, px, 650, 1.0, t, "laugh" if t > x.at(1) else "happy", "wave" if (t > x.at(1) and who in ("pamuk", "anne", "baba")) else ("up" if t > x.at(1) else "down"),
             x.m if who == "pamuk" else 0.0, hh, sq_, None, (0, 0), 0.0, True, ph=i * 0.6)
    tospik(c, 1140, 664, 0.5, t, 0.0, "happy", True)
    fishbowl(x.f, 1196, 578, 32, t)
    kalpler(c, t, 0.5, 640, 440, 10, 14, 520, 260)
    c.save(); c.identity_matrix(); plate_text(c, "Görüşürüz!", 640, 112, 72, "#E0457B", pop(t, 0.4)); c.restore()
s10 = scene(L10, f10, gaps=[0.5, 0.4], lead=0.5, tail=2.4, sfx=[(0, "ding"), (1, "chime")], wipe="#FF8FB1")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
EPISODES = [("20261230_u2_aile", SCENES, 1280, 720, 20261232)]


def cover(f):
    c = f.c
    layer(c, "a30_kapak", bg_masa)
    st = {w: dict(mood="happy", arms="down") for w in ROW}
    st["pamuk"] = dict(mood="laugh", arms="wave")
    st["bebek"] = dict(mood="happy", arms="up")
    grup_foto(c, 640, 486, 1060, 350, ROW, [-420, -252, -86, 82, 250, 410], 0.80, 1.55, 1.0, 0.0, st)
COVERS = {"20261230_u2_aile": cover}
