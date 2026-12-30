"""30 Aralik - Short: Sicak mi Soguk mu? (720x1280)
Tur 1: dondurma / corba (hangisi sicak), Tur 2: kar topu / gunes (hangisi soguk), Tur 3: hizli oyun (buz kupu, cay, kar adami, ekmek),
sonda kisa tekerleme. Pamuk soguktan titrer, sicaktan ufler. Yeni nesneler: obj_sicak.py"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from sinema import *
import kit
from obj_sicak import *
from ortak import dots

CX2 = (190, 530); CY0 = 560


def tfit(c, s, size, maxw):
    c.save(); c.select_font_face(kit.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]; c.restore()
    return size * maxw / w if w > maxw else size


def check_badge(c, x, y, k):
    if k < 0.03:
        return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 0, 0, 34, 34, "#2EC27E", 1, "#FFFFFF", 6)
    col(c, "#FFFFFF"); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(-14, 1); c.line_to(-4, 12); c.line_to(15, -11); c.stroke()
    c.restore()


def opt_card(c, t, cx, cy, k, state, drawfn, label, lcol, zoom=1.0, aura=0.0, mouth=0.0):
    if k < 0.03:
        return
    c.save(); c.translate(cx, cy); z = k * zoom; c.scale(z, z); c.translate(-cx, -cy)
    ring = {"idle": "#FFB800", "good": "#2EC27E", "dim": "#CFC8E0"}[state]
    rrect(c, cx - 150 + 6, cy - 270 + 14, 300, 540, 44, "#000000", .14)
    rrect(c, cx - 150, cy - 270, 300, 540, 44, "#E9E6F2" if state == "dim" else "#F6F2FF", 1, ring, 8)
    c.save(); rrect_clip(c, cx - 146, cy - 266, 292, 532, 40)
    drawfn(c, cx, cy - 24, t, aura, mouth)
    c.restore()
    size = tfit(c, label, 50, 256)
    text(c, label, cx, cy + 232, size, lcol, "#FFFFFF", 7)
    if state == "dim":
        rrect(c, cx - 150, cy - 270, 300, 540, 44, "#E9E6F2", .55)
    if state == "good":
        check_badge(c, cx + 128, cy - 250, 1.0)
    c.restore()


def rrect_clip(c, x, y, w, h, r):
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path(); c.clip()


def pamuk_tepki(c, t, m, kind, t_ans, px=350, py=1250, s=0.9, think_arms="hold"):
    """kind: None (dusunuyor) | 'soguk' | 'sicak'; t_ans: cevap zamani"""
    if kind is None or t < t_ans:
        pamuk(c, px, py, s, t, "think", think_arms, m)
        return
    u = t - t_ans
    if kind == "soguk":
        j = 6 * math.sin(u * 46) * max(0.0, 1 - u / 4.0)
        pamuk(c, px + j, py, s, t, "surprise", "belly", m, 0, 0, tilt=0.04 * math.sin(u * 37), scarf="#2E9BFF")
    else:
        h_, sq_ = hop(t, t_ans + 0.1, 28, 0.5, 2)
        pamuk(c, px, py, s, t, "surprise", "wave", m, h_, sq_)
        ufle(c, px + 30 * s, py - 150 * s, t, t_ans + 0.5, 4, 1.0)


def sag_alt(c, t, aa, kind, level_from=0.5, k_label=None):
    """termometre (sol alt) + sicak/soguk etiketi (sag)"""
    ka = seg(t, aa, aa + 0.6)
    tgt = 1.0 if kind == "sicak" else 0.0
    termometre(c, 92, 1206, 270, lerp(level_from, tgt, ease_io(ka)), t, pop(t, aa + 0.05, 0.45))
    etiket(c, "Sıcak!" if kind == "sicak" else "Soğuk!", 556, 1010, 46, HOT if kind == "sicak" else COLD, pop(t, aa + 0.25, 0.45), 200)


# ---------------------------------------------------------------- tur 1 ve 2
def make_round(cfg, wipe, trans=True):
    good = cfg["good"]; kind = cfg["kind"]
    def fn(x):
        c, t = x.c, x.t
        aa = x.at(3); ans = t >= aa
        sicak_bg(c, t, kind if ans else None, ease_io(seg(t, aa, aa + 0.7)))
        etiket(c, cfg["title"], 360, 118, 70, cfg["tcol"], pop(t, 0.1), 560)
        for i in (0, 1):
            li = 1 + i
            k = pop(t, 0.05 + 0.12 * i, 0.5)
            sp = (x.at(li) <= t < x.end(li)) and not ans
            if not ans:
                state = "idle"
            else:
                state = "good" if i == good else "dim"
            zoom = 1.03 if sp else (1.04 if state == "good" else 1.0)
            lift = abs(math.sin((t - aa) * 7)) * 8 if (state == "good" and t - aa < 1.2) else 0.0
            ka = ease_io(seg(t, aa, aa + 0.7)) if state == "good" else 0.0
            mo = (0.4 + 0.4 * abs(math.sin(t * 13))) if (sp or (state == "good" and x.at(4) > t >= aa)) else 0.0
            c.save(); c.translate(0, -lift)
            opt_card(c, t, CX2[i], CY0, k, state, cfg["draw"][i], cfg["label"][i], cfg["lcol"][i], zoom, ka, mo)
            c.restore()
        if not ans and t > x.end(2):
            dots(c, t, x.end(2), 360, 886, cfg["tcol"], 3, 0.42)
        if ans:
            sag_alt(c, t, aa, kind)
            confetti(c, t - aa - 0.35, CX2[good], 560, 46, seed=cfg["seed"])
        pamuk_tepki(c, t, x.m, kind if ans else None, aa)
    return scene(cfg["lines"], fn, gaps=cfg["gaps"], lead=cfg["lead"], tail=0.8, sfx=[(0, "pop"), (3, "chime")], wipe=wipe, trans=trans)


def d_dondurma(c, x, y, t, aura, mouth): dondurma(c, x, y + 4, 1.0, t, mouth, aura)
def d_corba(c, x, y, t, aura, mouth): corba(c, x, y + 6, 0.93, t, mouth, aura)
def d_kar(c, x, y, t, aura, mouth): kar_topu(c, x, y, 1.0, t, mouth, aura)
def d_gunes(c, x, y, t, aura, mouth): gunes(c, x, y, 0.8, t, mouth, aura)

cfg1 = dict(title="Hangisi sıcak?", tcol="#E0457B", good=1, kind="sicak", seed=31, lead=0.2,
            draw=(d_dondurma, d_corba), label=("Dondurma", "Çorba"), lcol=(COLD, HOT),
            lines=["Hangisi sıcak?", "Dondurma mı?", "Çorba mı?", "Evet! Çorba sıcak!", "Üfle üfle, oh!"],
            gaps=[0.3, 0.25, 1.15, 0.3, 0.3])
cfg2 = dict(title="Hangisi soğuk?", tcol="#2E7DD1", good=0, kind="soguk", seed=47, lead=0.25,
            draw=(d_kar, d_gunes), label=("Kar topu", "Güneş"), lcol=(COLD, "#E88A00"),
            lines=["Peki, hangisi soğuk?", "Kar topu mu?", "Güneş mi?", "Evet! Kar topu soğuk!", "Çok soğuk, titriyorum!"],
            gaps=[0.3, 0.25, 1.15, 0.3, 0.3])
s1 = make_round(cfg1, "#FF9F43", trans=False)
s2 = make_round(cfg2, "#7FD3F7")


# ---------------------------------------------------------------- tur 3: hizli oyun
ITEMS = [  # (cizim, olcek, tur)
    (lambda c, x, y, t, a, m: buz_kupu(c, x, y, 1.18, t, m, a), "soguk"),
    (lambda c, x, y, t, a, m: cay(c, x, y - 6, 1.18, t, m, a), "sicak"),
    (lambda c, x, y, t, a, m: kar_adami(c, x, y - 10, 1.1, t, m, a), "soguk"),
    (lambda c, x, y, t, a, m: ekmek(c, x, y - 14, 1.45, t, m, a), "sicak"),
]
L3 = ["Şimdi hızlı oyun! Sıcak mı, soğuk mu?", "Buz küpü!", "Soğuk!", "Çay!", "Sıcak!", "Kar adamı!", "Soğuk!", "Ekmek!", "Sıcak!"]


def pill(c, t, cx, cy, label, color, state, k):
    """state: idle | good | dim"""
    if k < 0.03:
        return
    z = k * (1.14 if state == "good" else 1.0)
    c.save(); c.translate(cx, cy); c.scale(z, z)
    rrect(c, -130 + 5, -46 + 10, 260, 92, 46, "#000000", .14)
    rrect(c, -130, -46, 260, 92, 46, color, 1, "#FFE27A" if state == "good" else "#FFFFFF", 7 if state == "good" else 5)
    if label == "Soğuk":
        kit.snowflake(c, -78, 0, 24, t * 0.5, "#FFFFFF", 3.5)
    else:
        ell(c, -78, 0, 15, 15, "#FFE27A")
        for q in range(8):
            a_ = q * math.pi / 4 + t
            c.save(); c.translate(-78 + math.cos(a_) * 24, math.sin(a_) * 24); c.rotate(a_); rrect(c, -5, -2.5, 10, 5, 2.5, "#FFE27A"); c.restore()
    text(c, label, 20, 16, 46, "#FFFFFF", "#00000030", 4)
    if state == "dim":
        rrect(c, -130, -46, 260, 92, 46, "#E9E6F2", .55)
    c.restore()


def f3(x):
    c, t = x.c, x.t
    # hangi ogedeyiz?
    it_t = [x.at(1 + 2 * j) for j in range(4)]
    an_t = [x.at(2 + 2 * j) for j in range(4)]
    cur = -1
    for j in range(4):
        if t >= it_t[j] - 0.05:
            cur = j
    ans = cur >= 0 and t >= an_t[cur]
    kind_now = ITEMS[cur][1] if ans else None
    sicak_bg(c, t, kind_now, ease_io(seg(t, an_t[cur], an_t[cur] + 0.6)) if ans else 0.0)
    etiket(c, "Sıcak mı, soğuk mu?", 360, 118, 62, "#7A55C8", pop(t, 0.1), 560)
    # sahne dairesi
    ks = pop(t, 0.05, 0.5)
    if ks > 0.03:
        c.save(); c.translate(360, 470); c.scale(ks, ks); c.translate(-360, -470)
        ell(c, 366, 486, 262, 262, "#000000", .13)
        ell(c, 360, 470, 262, 262, "#F6F2FF", 1, "#FFB800", 8)
        c.restore()
    if cur < 0:
        q = 1 + 0.08 * math.sin(t * 5)
        c.save(); c.translate(360, 480); c.scale(q, q); text(c, "?", 0, 80, 250, "#7A55C8", "#FFFFFF", 9); c.restore()
    else:
        k = pop(t, it_t[cur], 0.5)
        sp = it_t[cur] <= t < x.end(1 + 2 * cur)
        mo = 0.4 + 0.4 * abs(math.sin(t * 13)) if (sp or (ans and t < x.end(2 + 2 * cur))) else 0.0
        if k > 0.03:
            c.save(); c.translate(360, 470); c.scale(k, k); c.translate(-360, -470)
            c.save(); c.arc(360, 470, 256, 0, 6.29); c.clip()
            kk = ease_io(seg(t, an_t[cur], an_t[cur] + 0.6)) if ans else 0.0
            ITEMS[cur][0](c, 360, 470 + 6, t, kk, mo)
            c.restore()
            c.restore()
    # secenekler
    for i, (lab, colr, kd) in enumerate((("Soğuk", COLD, "soguk"), ("Sıcak", HOT, "sicak"))):
        st = "idle" if not ans else ("good" if kd == kind_now else "dim")
        pill(c, t, (190, 530)[i], 836, lab, colr, st, pop(t, 0.2 + 0.1 * i, 0.45))
    if cur >= 0 and not ans and t > x.end(1 + 2 * cur):
        dots(c, t, x.end(1 + 2 * cur), 360, 906, "#7A55C8", 3, 0.3)
    # termometre + etiket
    if ans:
        lev = 0.5
        for j in range(cur):
            lev = 1.0 if ITEMS[j][1] == "sicak" else 0.0
        sag_alt(c, t, an_t[cur], kind_now, lev)
        confetti(c, t - an_t[cur] - 0.25, 360, 470, 36, seed=60 + cur)
    last_kind = kind_now if ans else (ITEMS[cur - 1][1] if cur > 0 else None)
    t_ref = an_t[cur] if ans else (an_t[cur - 1] if cur > 0 else 0.0)
    pamuk_tepki(c, t, x.m, last_kind, t_ref if last_kind else 1e9)


s3 = scene(L3, f3, gaps=[0.3, 0.7, 0.5, 0.7, 0.5, 0.7, 0.5, 0.7, 0.4], lead=0.25, tail=0.8, sfx=[(2, "chime"), (4, "chime"), (6, "chime"), (8, "chime")], wipe="#B58CFF")


# ---------------------------------------------------------------- kapanis: tekerleme
def outro(x):
    c, t = x.c, x.t
    c.save(); c.rectangle(0, 0, 360, VH); c.clip(); sicak_bg(c, t, "soguk", 1.0); c.restore()
    c.save(); c.rectangle(360, 0, 360, VH); c.clip(); sicak_bg(c, t, "sicak", 1.0); c.restore()
    rrect(c, 355, 150, 10, 1030, 5, "#FFFFFF", 0.85)
    etiket(c, "SOĞUK", 182, 130, 54, COLD, pop(t, 0.15), 250)
    etiket(c, "SICAK", 540, 130, 54, HOT, pop(t, 0.2), 250)
    hot_on = x.at(0); cold_on = x.at(1); bye = x.at(2)
    kh = pop(t, 0.4, 0.5); kc = pop(t, 0.5, 0.5)
    mo_h = (0.4 + 0.4 * abs(math.sin(t * 13))) if hot_on <= t < x.end(0) else 0.0
    mo_c = (0.4 + 0.4 * abs(math.sin(t * 13))) if cold_on <= t < x.end(1) else 0.0
    zh = 1.0 + (0.08 if hot_on <= t < x.end(0) else 0.0)
    zc = 1.0 + (0.08 if cold_on <= t < x.end(1) else 0.0)
    def put(fn_, cx, cy, k, z):
        if k > 0.03:
            c.save(); c.translate(cx, cy); c.scale(k * z, k * z); c.translate(-cx, -cy); fn_(); c.restore()
    put(lambda: dondurma(c, 180, 450, 0.78, t, mo_c, 0.8), 180, 450, kc, zc)
    put(lambda: kar_topu(c, 180, 860, 0.72, t, mo_c, 0.8), 180, 860, pop(t, 0.62, 0.5), zc)
    put(lambda: corba(c, 540, 460, 0.72, t, mo_h, 0.8), 540, 460, kh, zh)
    put(lambda: gunes(c, 540, 860, 0.64, t, mo_h, 0.8), 540, 860, pop(t, 0.52, 0.5), zh)
    if t >= bye:
        confetti(c, t - bye, 360, 620, 60, seed=71)
    h_, sq_ = hop(t, bye + 0.05, 36, 0.5, 3)
    if t < bye:
        j = 5 * math.sin(t * 44) if cold_on <= t < x.end(1) else 0.0
        pamuk(c, 360 + j, 1250, 0.9, t, "happy", "up" if hot_on <= t < x.end(0) else "belly", x.m, 0, 0,
              scarf="#2E9BFF" if cold_on <= t < x.end(1) else None)
    else:
        pamuk(c, 360, 1250, 0.9, t, "laugh", "wave", x.m, h_, sq_)


s4 = scene(["Çorba sıcak, üfle üfle!", "Dondurma soğuk, titre titre!", "Hoşça kalın!"], outro,
           gaps=[0.3, 0.3, 0.3], lead=0.25, tail=0.9, sfx=[(2, "chime")], wipe="#FF8FB1")

SCENES = [s1, s2, s3, s4]
EPISODES = [("20261230_s1_sicak", SCENES, VW, VH, 20261235)]
