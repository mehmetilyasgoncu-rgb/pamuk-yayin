import sys; sys.path.insert(0, '/home/claude/scripts')
from kit import *
from ep_long import popk, RAINBOW

# Uzun video: "Nerede?" (içinde / üstünde / altında / yanında) — yeni kavram, kutu-masa-ağaç-ev düzeni, tekerlemeli özet.

def room(f, t, wall=("#FFF1D6", "#FFE0B0"), floor="#E8B97C", fy=610, window=True):
    c = f.c
    vgrad(f, [(0, wall[0]), (1, wall[1])], 0, fy + 20)
    rrect(c, 0, fy, f.W, f.H - fy, 0, floor)
    col(c, "#00000018"); c.set_line_width(3); c.move_to(0, fy); c.line_to(f.W, fy); c.stroke()
    if window:
        rrect(c, 90, 80, 210, 170, 14, "#BFE9FF", 1, "#FFFFFF", 9)
        cloud(c, 190, 150, 0.6)
        col(c, "#FFFFFF"); c.set_line_width(7); c.move_to(195, 80); c.line_to(195, 250); c.move_to(90, 165); c.line_to(300, 165); c.stroke()

def chip(c, s, x, y, t, t0, color, size=110):
    w = popk(t, t0, 0.5)
    if w > 0.02:
        text(c, s, x, y, size * w, color, "#FFFFFF", 10)

def qbubble(c, t, t0, t1, x, y, color):
    if t0 < t < t1:
        q = popk(t, t0, 0.35)
        rrect(c, x - 55 * q, y - 55 * q, 110 * q, 110 * q, 40 * q, "#FFFFFF", 0.95, color, 5)
        text(c, "?", x, y + 36 * q, 100 * q, color)

def pamuk(f, t, cues, x=230, y=685, s=1.1, hop=0.0, wave=0, look=10):
    bunny(f, x, y, s, t, hop=hop, wave=wave, mouth=mouth(t, cues), look=look)

def box_back(c, cx, by, w=300, h=190):
    rrect(c, cx - w / 2, by - h, w, h, 14, "#B27A43", 1, "#7A4E26", 4)
    ell(c, cx, by - h + 6, w / 2 - 8, 22, "#6B4220")

def box_front(c, cx, by, w=300, h=190):
    top = by - h * 0.55
    rrect(c, cx - w / 2, top, w, by - top, 14, "#D49A5C", 1, "#7A4E26", 4)
    rrect(c, cx - 40, top + 22, 80, 26, 8, "#FFE7B8")
    poly(c, [(cx - w / 2, by - h), (cx - w / 2 - 30, by - h - 40), (cx - w / 2 + 60, by - h - 6)], "#C28A4E", 1, "#7A4E26", 3)
    poly(c, [(cx + w / 2, by - h), (cx + w / 2 + 30, by - h - 40), (cx + w / 2 - 60, by - h - 6)], "#C28A4E", 1, "#7A4E26", 3)

def table(c, cx, top, floor_y, w=430, color="#C98B4B", leg="#9A6430"):
    for dx in (-w / 2 + 34, w / 2 - 34):
        rrect(c, cx + dx - 16, top + 20, 32, floor_y - top - 20, 8, leg, 1, "#00000022", 3)
    rrect(c, cx - w / 2, top, w, 38, 14, color, 1, "#00000026", 4)

def ball(c, x, y, r, t=0):
    ell(c, x, y, r, r, "#FF5C7A", 1, "#00000022", 3)
    c.save(); c.translate(x, y); c.rotate(t * 2)
    col(c, "#FFFFFF"); c.set_line_width(r * 0.22)
    c.arc(0, 0, r * 0.62, 0.3, 1.5); c.stroke(); c.arc(0, 0, r * 0.62, 3.4, 4.6); c.stroke()
    c.restore()
    ell(c, x - r * 0.35, y - r * 0.38, r * 0.2, r * 0.13, "#FFFFFF", 0.55)

def fishbowl(f, x, y, r, t, sleepy=False):
    c = f.c
    ell(c, x, y + r * 0.95, r * 0.7, r * 0.12, "#000000", 0.12)
    ell(c, x, y, r, r * 0.92, "#BFE3FF", 0.35, "#E4F2FF", 6)
    ell(c, x, y + r * 0.2, r * 0.9, r * 0.66, "#2F6FD0", 0.30)
    fish(f, x + math.sin(t * 0.9) * r * 0.2, y + r * 0.05 + math.sin(t * 1.3) * 6, r / 130 * 1.0, "#2F8CFF", t, flip=math.cos(t * 0.9) < 0)
    for i in range(3):
        q = ((t * 0.5 + i * 0.33) % 1.0)
        ell(c, x + r * 0.3 + math.sin(t + i) * 6, y - q * r * 0.8, 5 + i, 5 + i, "#FFFFFF", 0.5 * (1 - q), "#FFFFFF", 1)
    ell(c, x - r * 0.45, y - r * 0.4, r * 0.12, r * 0.22, "#FFFFFF", 0.35)

# ---------------- 1) giriş ----------------
def n_intro(f, t, dur, cues):
    c = f.c
    meadow(f, t); sun(c, 1140, 105, 50, t); clouds(f, t, 3, 90)
    rainbow_text(c, "Nerede?", 640, 150, 130 * popk(t, 0.1), RAINBOW, "#FFFFFF", 10)
    if t > cues[2] - 0.2:
        text(c, "İçinde · Üstünde · Altında · Yanında · Arkasında", 640, 245, 40 * popk(t, cues[2] - 0.2, 0.5), "#1F5FA8", "#FFFFFF", 6)
    pamuk(f, t, cues, 640, 700, 1.25, hop=abs(math.sin(t * 3.2)) * 16, wave=1, look=0)

# ---------------- 2) içinde ----------------
def n_icinde(f, t, dur, cues):
    c = f.c; room(f, t)
    cx, by = 830, 640
    box_back(c, cx, by)
    d0 = cues[1] + 0.6
    p = seg(t, d0, d0 + 0.9)
    ay = lerp(170, 515, p * p) + (math.sin(t * 3) * 6 if p <= 0 else 0)
    a = popk(t, cues[0] + 0.3, 0.5)
    if a > 0.02:
        apple(c, cx, ay, 0.7 * a, "#E8283C", t)
    box_front(c, cx, by)
    if t > d0 + 0.9 and t < d0 + 2.4:
        sparkles(f, t, cx, 470, 120, 8, "#FFE066", 14, seed=3)
    qbubble(c, t, cues[2], cues[3], 520, 300, "#E8283C")
    chip(c, "İÇİNDE", 830, 190, t, cues[3], "#E8283C")
    pamuk(f, t, cues, 230, 685, 1.1, hop=(abs(math.sin((t - cues[3]) * 6)) * 30 if cues[3] < t < cues[3] + 2 else 0), wave=1 if t > cues[3] else 0)

# ---------------- 3) üstünde ----------------
def n_ustunde(f, t, dur, cues):
    c = f.c; room(f, t, ("#E6F7EA", "#CFEFD8"), "#D9B98C")
    cx, top, fl = 820, 470, 655
    table(c, cx, top, fl)
    j0 = cues[1] + 0.5
    p = seg(t, j0, j0 + 0.9)
    x = lerp(520, cx, ease_io(p)); y = lerp(fl + 5, top, ease_io(p)) - 170 * math.sin(math.pi * p)
    cat(f, x, y, 0.62, t, mouth=0.0)
    if t > j0 + 0.9 and t < j0 + 2.6:
        sparkles(f, t, cx, 380, 150, 8, "#FFE066", 14, seed=7)
    qbubble(c, t, cues[2], cues[3], 520, 300, "#2EAD4B")
    chip(c, "ÜSTÜNDE", 820, 190, t, cues[3], "#2EAD4B")
    pamuk(f, t, cues, 230, 685, 1.1, wave=1 if t > cues[3] else 0)

# ---------------- 4) altında ----------------
def n_altinda(f, t, dur, cues):
    c = f.c; room(f, t, ("#E6F0FF", "#CFE0FF"), "#C9B28A")
    cx, top, fl = 820, 470, 655
    table(c, cx, top, fl, 430, "#6FBF73", "#4C9A54")
    k = popk(t, cues[3], 0.5)
    if k > 0.02:
        carrot(c, cx, fl - 30, 0.9 * k, 1.35)
        sparkles(f, t, cx, fl - 60, 110, 6, "#FFE066", 12, seed=11)
    qbubble(c, t, cues[2], cues[3], 520, 300, "#3B82F6")
    chip(c, "ALTINDA", 820, 190, t, cues[3], "#3B82F6")
    px = lerp(230, 480, ease_io(seg(t, cues[3] - 0.2, cues[3] + 0.8)))
    pamuk(f, t, cues, px, 685, 1.1, look=(10 * math.sin(t * 1.5) if t < cues[3] else 14), wave=1 if t > cues[3] + 0.8 else 0)

# ---------------- 5) yanında ----------------
def n_yaninda(f, t, dur, cues):
    c = f.c; meadow(f, t); sun(c, 150, 105, 46, t); clouds(f, t, 2, 100)
    house(c, 900, 600, 1.1, t=t)
    p = seg(t, cues[1] + 0.2, cues[1] + 1.8)
    px = lerp(170, 600, ease_io(p))
    hop = abs(math.sin(p * math.pi * 3)) * 60 * (1 if 0 < p < 1 else 0)
    qbubble(c, t, cues[2], cues[3], 420, 300, "#FF8A1F")
    chip(c, "YANINDA", 640, 150, t, cues[3], "#FF8A1F")
    bunny(f, px, 700, 1.1, t, hop=hop, wave=1 if t > cues[3] else 0, mouth=mouth(t, cues), look=14)
    if t > cues[3] + 0.2 and t < cues[3] + 2.4:
        sparkles(f, t, 760, 440, 190, 10, "#FFE066", 14, seed=13)

# ---------------- 6-8) sıra sizde ----------------
def q_top(f, t, dur, cues):
    c = f.c; room(f, t, ("#FFEFF3", "#FFD9E3"), "#E3B27E")
    cx, top, fl = 820, 470, 655
    table(c, cx, top, fl, 430, "#C98B4B")
    b = abs(math.sin(t * 2.6)) * 36
    ball(c, cx, top - 44 - b, 44, t)
    qbubble(c, t, cues[1], cues[2], 520, 300, "#FF5C7A")
    chip(c, "ÜSTÜNDE", 820, 190, t, cues[2], "#FF5C7A")
    pamuk(f, t, cues, 230, 685, 1.1, wave=1 if t > cues[2] else 0)

def q_bowl(f, t, dur, cues):
    c = f.c; room(f, t, ("#E8F7FF", "#CBEBFF"), "#D8BE94")
    rrect(c, 640, 560, 380, 40, 12, "#C98B4B", 1, "#00000026", 4)
    rrect(c, 680, 598, 30, 60, 6, "#9A6430"); rrect(c, 950, 598, 30, 60, 6, "#9A6430")
    fishbowl(f, 830, 430, 135, t)
    qbubble(c, t, cues[0], cues[1], 520, 300, "#2F8CFF")
    chip(c, "İÇİNDE", 830, 190, t, cues[1], "#2F8CFF")
    pamuk(f, t, cues, 230, 685, 1.1, wave=1 if t > cues[1] else 0)

def q_tree(f, t, dur, cues):
    c = f.c; meadow(f, t); clouds(f, t, 2, 95)
    tree(c, 850, 640, 1.9, t)
    cat(f, 850, 680, 0.6, t, closed=True)
    qbubble(c, t, cues[0], cues[1], 520, 300, "#3B82F6")
    chip(c, "ALTINDA", 450, 130, t, cues[1], "#3B82F6")
    if t > cues[1] + 0.2 and t < cues[1] + 2.4:
        sparkles(f, t, 850, 600, 160, 8, "#FFE066", 13, seed=17)
    bird(f, 945, 395 + math.sin(t * 2) * 3, 0.7, "#6CB6FF", t, flap=False)
    pamuk(f, t, cues, 230, 700, 1.1, wave=1 if t > cues[1] else 0)

# ---------------- 8b) arkasında (sürpriz saklambaç) ----------------
def bush(c, x, y, s=1.0):
    for dx, dy, rx, ry in ((-75, -48, 72, 56), (75, -48, 72, 56), (0, -78, 92, 72), (-30, -30, 80, 40), (30, -30, 80, 40)):
        ell(c, x + dx * s, y + dy * s, rx * s, ry * s, "#3FAE57", 1, "#2E8A43", 3)
    for dx, dy in ((-60, -80), (40, -100), (70, -50), (-20, -45)):
        ell(c, x + dx * s, y + dy * s, 8 * s, 8 * s, "#FF8FA3")

def n_arkasinda(f, t, dur, cues):
    c = f.c; meadow(f, t); sun(c, 1140, 105, 46, t); clouds(f, t, 2, 100)
    r0 = cues[3]
    up = ease_out(seg(t, r0, r0 + 0.5))
    hop = (up * 110 + abs(math.sin((t - r0 - 0.5) * 6)) * 24) if t > r0 else 0
    bunny(f, 840, 700, 0.7, t, hop=hop, wave=1 if t > r0 + 0.5 else 0, mouth=0.0, look=0)
    bush(c, 840, 705, 1.3)
    cat(f, 300, 695, 0.8, t, mouth=mouth(t, cues))
    qbubble(c, t, cues[2], cues[3], 500, 300, "#8B5CF6")
    chip(c, "ARKASINDA", 640, 170, t, cues[3], "#8B5CF6", 100)
    if t > r0 + 0.2 and t < r0 + 2.4:
        sparkles(f, t, 840, 470, 200, 9, "#FFE066", 14, seed=23)

# ---------------- 9) tekerleme ----------------
def mini(f, kind, t):
    c = f.c
    if kind < 2:
        vgrad(f, [(0, "#FFF1D6"), (1, "#FFE0B0")], 0, 300)
        rrect(c, 0, 300, 640, 80, 0, "#E8B97C")
    else:
        vgrad(f, [(0, "#BFE6FF"), (1, "#E8F7FF")], 0, 300)
        rrect(c, 0, 290, 640, 90, 0, "#7AD56B"); rrect(c, 0, 290, 640, 12, 0, "#58BE55")
    if kind == 0:
        box_back(c, 320, 330, 200, 130); apple(c, 320, 268, 0.45, "#E8283C", t); box_front(c, 320, 330, 200, 130)
    elif kind == 1:
        table(c, 320, 215, 335, 300); cat(f, 320, 215, 0.42, t)
    elif kind == 2:
        tree(c, 320, 330, 0.9, t); cat(f, 320, 335, 0.36, t, closed=True)
    else:
        house(c, 430, 335, 0.75, t=t); bunny(f, 190, 335, 0.6, t, wave=1)

LBL = [("İÇİNDE", "#E8283C"), ("ÜSTÜNDE", "#2EAD4B"), ("ALTINDA", "#3B82F6"), ("YANINDA", "#FF8A1F")]
PAN = [(50, 60), (670, 60), (50, 390), (670, 390)]

def n_tekerleme(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFF8E1"), (1, "#FFE3F1")])
    for i in range(4):
        px, py = PAN[i]
        t0 = cues[i + 1] - 0.1
        k = popk(t, t0, 0.5)
        if k < 0.02:
            rrect(c, px, py, 560, 290, 26, "#FFFFFF", 0.5, "#E6D9F2", 4)
            text(c, "?", px + 280, py + 190, 150, "#D6C8E8")
            continue
        active = cues[i + 1] <= t < cues[i + 1] + cues.lens[i + 1] + 0.3
        c.save(); c.translate(px + 280, py + 145); c.scale(k, k); c.translate(-280, -145)
        c.new_path(); c.save(); rrect(c, 0, 0, 560, 290, 26, "#FFFFFF"); c.restore()
        c.save()
        c.new_path(); c.move_to(26, 0); c.arc(534, 26, 26, -math.pi / 2, 0); c.arc(534, 264, 26, 0, math.pi / 2); c.arc(26, 264, 26, math.pi / 2, math.pi); c.arc(26, 26, 26, math.pi, 1.5 * math.pi); c.close_path(); c.clip()
        c.translate(24, 1); c.scale(0.8, 0.8)
        mini(f, i, t)
        c.restore()
        text(c, LBL[i][0], 280, 52, 44, LBL[i][1], "#FFFFFF", 6)
        rrect(c, 0, 0, 560, 290, 26, "#00000000", 1, "#FFD93B" if active else LBL[i][1], 10 if active else 4)
        c.restore()
        if active:
            sparkles(f, t, px + 280, py + 145, 250, 6, "#FFE066", 14, seed=20 + i)

# ---------------- 10) kapanış ----------------
def n_outro(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#FFE9F3"), (1, "#E4F1FF")])
    r = random.Random(4)
    for i in range(14):
        x = r.random() * f.W; y = (r.random() * f.H + t * 30) % f.H
        star(c, x, y, 10 + 6 * math.sin(t * 2 + i), ["#FFE066", "#FF9FB5", "#9ED0FF"][i % 3], t + i)
    text(c, "Aferin!", 640, 100, 92 * popk(t, 0.3), "#FF6B8B", "#FFFFFF", 9)
    for i, (lab, cc) in enumerate(LBL + [("ARKASINDA", "#8B5CF6")]):
        k = popk(t, cues[0] + 0.4 + i * 0.45, 0.5)
        if k > 0.02:
            x = 41 + i * 242
            c.save(); c.translate(x + 115, 175); c.scale(k, k); c.translate(-115, -35)
            rrect(c, 0, 0, 230, 70, 24, cc, 1, "#FFFFFF", 5)
            c.restore()
            text(c, lab, x + 115, 175 + 11 * k, 30 * k, "#FFFFFF", None, 0)
    bunny(f, 640, 700, 1.25, t, hop=abs(math.sin(t * 3.4)) * 20, wave=1, mouth=mouth(t, cues))
    sparkles(f, t, 640, 450, 380, 10, "#FFE066", 16, seed=9)

NERE = [
    Scene(["Merhaba çocuklar! Ben Tavşan Pamuk.", "Bugün nesnelerin nerede olduğunu öğreneceğiz.", "İçinde, üstünde, altında, yanında ve arkasında!"], n_intro, [0.3, 0.3, 0.2], name="intro"),
    Scene(["Bak, bu bir kutu.", "Elmayı kutunun içine koyuyorum.", "Elma nerede?", "Elma kutunun içinde!"], n_icinde, [0.4, 0.5, 2.4, 0.2], sfx=[(0, "pop"), (3, "ding")], name="icinde"),
    Scene(["Şimdi bir masa var.", "Kedi masaya zıpladı!", "Kedi nerede?", "Kedi masanın üstünde!"], n_ustunde, [0.4, 0.5, 2.4, 0.2], sfx=[(1, "boing"), (3, "ding")], name="ustunde"),
    Scene(["Pamuk havucunu arıyor.", "Hmm, nereye saklandı?", "Havuç nerede?", "Havuç masanın altında!"], n_altinda, [0.4, 0.4, 2.4, 0.2], sfx=[(3, "ding")], name="altinda"),
    Scene(["Pamuk bir ev gördü.", "Pamuk eve doğru zıpladı!", "Pamuk nerede?", "Pamuk evin yanında!"], n_yaninda, [0.4, 0.5, 2.4, 0.2], sfx=[(1, "boing"), (3, "ding")], name="yaninda"),
    Scene(["Şimdi sıra sizde! Söyleyebilir misiniz?", "Top nerede?", "Top masanın üstünde!"], q_top, [0.5, 2.8, 0.2], sfx=[(2, "ding")], name="q_top"),
    Scene(["Maviş nerede?", "Maviş fanusun içinde!"], q_bowl, [2.8, 0.2], sfx=[(1, "ding")], name="q_bowl"),
    Scene(["Kedi nerede?", "Kedi ağacın altında!"], q_tree, [2.8, 0.2], sfx=[(1, "ding")], name="q_tree"),
    Scene(["Bir de sürpriz var! Kedi ve Pamuk saklambaç oynuyor.", "Pamuk çalının arkasına saklandı.", "Pamuk nerede?", "Pamuk çalının arkasında!"], n_arkasinda, [0.4, 0.5, 2.6, 0.2], sfx=[(3, "ding")], name="arkasinda"),
    Scene(["Tekerleme zamanı!", "İçinde, içinde, elma kutunun içinde.", "Üstünde, üstünde, kedi masanın üstünde.", "Altında, altında, kedi ağacın altında.", "Yanında, yanında, Pamuk evin yanında."], n_tekerleme, [0.5, 0.6, 0.6, 0.6, 0.4], sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop")], name="tekerleme"),
    Scene(["Aferin size! İçinde, üstünde, altında, yanında ve arkasında.", "Hepsini öğrendik!", "Hoşça kalın, yine görüşürüz!"], n_outro, [0.5, 0.3, 0.2], name="outro"),
]

def cover_nerede(f):
    c = f.c; room(f, 2.0, window=False)
    table(c, 880, 470, 655, 400)
    cat(f, 880, 470, 0.75, 1.0, mouth=0.0)
    box_back(c, 500, 645, 260, 170); apple(c, 500, 548, 0.62, "#E8283C", 0); box_front(c, 500, 645, 260, 170)
    bunny(f, 170, 700, 1.2, 1.0, wave=1, mouth=0.5, look=10)

COVERS = {"20261224_u2_nerede": cover_nerede}

EPISODES = [
    ("20261224_u2_nerede", NERE, 1280, 720, 20261224 + 11),
]
