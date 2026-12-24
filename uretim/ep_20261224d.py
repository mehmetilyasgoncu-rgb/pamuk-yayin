import sys, math, random; sys.path.insert(0, '/home/claude/scripts')
from kit import *
from ep_long import popk, RAINBOW

# 24 Aralik aksam: 2 uzun (ciftlik hayvanlari, tasitlar) + 3 Shorts (Kedi nerede, Mavis nerede, Bu ses kimin)

# ================= yardimcilar =================
def chip(c, s, x, y, t, t0, color, size=100):
    w = popk(t, t0, 0.5)
    if w > 0.02:
        text(c, s, x, y, size * w, color, "#FFFFFF", 10)

def qbubble(c, t, t0, t1, x, y, color, r=55):
    if t0 < t < t1:
        q = popk(t, t0, 0.35)
        rrect(c, x - r * q, y - r * q, 2 * r * q, 2 * r * q, r * 0.7 * q, "#FFFFFF", 0.95, color, 5)
        text(c, "?", x, y + r * 0.65 * q, r * 1.8 * q, color)

def said(t, cues, i, extra=0.0):
    return cues[i] <= t < cues[i] + cues.lens[i] + extra

def pamuk(f, t, cues, x=170, y=695, s=1.0, hop=0.0, wave=0, look=10):
    bunny(f, x, y, s, t, hop=hop, wave=wave, mouth=mouth(t, cues), look=look)

# ================= hayvanlar (ayak hizasi x,y) =================
OUT = "#00000024"

def eyes(c, x1, x2, y, t, r=10, white=False):
    blink = (t % 3.4) < 0.13
    for ex in (x1, x2):
        if blink:
            col(c, "#FFFFFF" if white else "#2B2B3A"); c.set_line_width(4); c.new_path(); c.arc(ex, y, r, 0.2, math.pi - 0.2); c.stroke()
        else:
            if white:
                ell(c, ex, y, r + 3, r + 4, "#FFFFFF")
            ell(c, ex, y, r * 0.85, r, "#2B2B3A"); ell(c, ex + 3, y - 4, 3, 3, "#FFFFFF")

def cow(c, x, y, s=1.0, t=0.0, mo=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, -2, 140, 14, "#000000", 0.14)
    col(c, "#C9C3D0"); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(-112, -130); c.curve_to(-165, -130, -150, -70 + math.sin(t * 3) * 10, -165, -55 + math.sin(t * 3) * 14); c.stroke()
    ell(c, -165, -48 + math.sin(t * 3) * 14, 13, 18, "#4A4452")
    for dx in (-88, -44, 36, 80):
        rrect(c, dx - 15, -85, 30, 85, 12, "#FFFFFF", 1, OUT, 3); rrect(c, dx - 15, -18, 30, 18, 7, "#6A6272")
    ell(c, 0, -112, 128, 76, "#FFFFFF", 1, OUT, 3)
    ell(c, -55, -135, 40, 30, "#4A4452"); ell(c, -5, -78, 30, 20, "#4A4452"); ell(c, -92, -95, 18, 22, "#4A4452")
    hx, hy = 92, -190
    for sx in (-1, 1):
        c.save(); c.translate(hx + sx * 66, hy - 18); c.rotate(sx * 0.35); ell(c, 0, 0, 30, 16, "#FFFFFF", 1, OUT, 3); ell(c, 0, 0, 18, 8, "#FFB6C8"); c.restore()
        poly(c, [(hx + sx * 22, hy - 52), (hx + sx * 46, hy - 92), (hx + sx * 46, hy - 46)], "#F3D9A4", 1, "#D8B874", 3)
    ell(c, hx, hy, 62, 62, "#FFFFFF", 1, OUT, 3)
    ell(c, hx + 30, hy - 22, 24, 26, "#4A4452")
    eyes(c, hx - 24, hx + 26, hy - 16, t, 11, white=True)
    ell(c, hx, hy + 30, 52, 33, "#FFB6C8", 1, "#E98FA8", 3)
    ell(c, hx - 20, hy + 20, 7, 9, "#C86B86"); ell(c, hx + 20, hy + 20, 7, 9, "#C86B86")
    if mo > 0.05:
        ell(c, hx, hy + 45, 16, 4 + 11 * mo, "#A8324F")
    else:
        col(c, "#A8324F"); c.set_line_width(3.5); c.new_path(); c.arc(hx, hy + 34, 15, 0.5, math.pi - 0.5); c.stroke()
    c.restore()

def sheep(c, x, y, s=1.0, t=0.0, mo=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    face, leg = "#F4CBB2", "#8A6F7E"
    ell(c, 0, -2, 125, 13, "#000000", 0.14)
    for dx in (-62, -28, 28, 60):
        rrect(c, dx - 11, -70, 22, 70, 9, leg)
    wool = [(-80, -105, 44), (-50, -145, 46), (0, -160, 50), (50, -145, 46), (80, -105, 42), (50, -70, 46), (0, -62, 50), (-50, -70, 46)]
    for dx, dy, r in wool:
        ell(c, dx, dy, r, r, "#FFF8EE", 1, "#E5D8C8", 4)
    ell(c, 0, -108, 86, 62, "#FFF8EE")
    hx, hy = 78, -175
    for sx in (-1, 1):
        c.save(); c.translate(hx + sx * 52, hy + 4); c.rotate(sx * 0.5); ell(c, 0, 0, 30, 15, face, 1, OUT, 3); c.restore()
    ell(c, hx, hy, 50, 56, face, 1, OUT, 3)
    for dx, dy, r in ((-26, -46, 22), (0, -56, 26), (26, -46, 22)):
        ell(c, hx + dx, hy + dy, r, r, "#FFF8EE", 1, "#E5D8C8", 3)
    eyes(c, hx - 19, hx + 19, hy - 10, t, 10)
    ell(c, hx - 30, hy + 12, 10, 7, "#FF9DB5", 0.8); ell(c, hx + 30, hy + 12, 10, 7, "#FF9DB5", 0.8)
    ell(c, hx, hy + 12, 8, 6, "#B56A77")
    if mo > 0.05:
        ell(c, hx, hy + 32, 11, 4 + 10 * mo, "#A8324F")
    else:
        col(c, "#8A4A58"); c.set_line_width(3); c.new_path(); c.arc(hx, hy + 22, 12, 0.5, math.pi - 0.5); c.stroke()
    c.restore()

def duck(c, x, y, s=1.0, t=0.0, mo=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, -2, 95, 11, "#000000", 0.14)
    for dx in (-24, 26):
        rrect(c, dx - 5, -34, 10, 30, 4, "#F08A1C")
        poly(c, [(dx - 6, -12), (dx + 32, 0), (dx - 18, 0)], "#FF9F1C", 1, "#F08A1C", 4)
    poly(c, [(-70, -90), (-128, -124), (-92, -56)], "#FFD93B", 1, "#E8B800", 3)
    ell(c, -6, -76, 90, 58, "#FFD93B", 1, "#E8B800", 3)
    c.save(); c.translate(-20, -80); c.rotate(0.15 + math.sin(t * 5) * 0.08); ell(c, 0, 0, 48, 28, "#FFE773", 1, "#E8B800", 3); c.restore()
    hx, hy = 52, -156
    ell(c, hx, hy, 52, 50, "#FFD93B", 1, "#E8B800", 3)
    eyes(c, hx - 2, hx + 28, hy - 14, t, 9)
    op = 14 * mo
    poly(c, [(hx + 34, hy - 2), (hx + 92, hy + 8 - op * 0.3), (hx + 36, hy + 14)], "#FF9F1C", 1, "#E8801A", 3)
    poly(c, [(hx + 34, hy + 16), (hx + 80, hy + 17 + op), (hx + 34, hy + 26)], "#F58A12", 1, "#E8801A", 3)
    ell(c, hx + 2, hy + 12, 11, 7, "#FF9DB5", 0.7)
    c.restore()

def rooster(c, x, y, s=1.0, t=0.0, mo=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, -2, 90, 11, "#000000", 0.14)
    col(c, "#F08A1C"); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-20, 24):
        c.new_path(); c.move_to(dx, -55); c.line_to(dx, -6); c.line_to(dx + 24, -4); c.move_to(dx, -6); c.line_to(dx - 14, -4); c.stroke()
    for k, cc in enumerate(("#2E9BFF", "#2EC27E", "#9B5DE5", "#FF4D6D")):
        c.save(); c.translate(-52, -112); c.rotate(-2.55 + k * 0.33 + math.sin(t * 2 + k) * 0.04); ell(c, 56, 0, 58, 17, cc, 1, OUT, 3); c.restore()
    ell(c, -5, -104, 80, 68, "#FFF4E0", 1, "#E2CBA4", 3)
    c.save(); c.translate(-18, -102); c.rotate(0.25); ell(c, 0, 0, 46, 30, "#FFD9A0", 1, "#E2B878", 3); c.restore()
    hx, hy = 48, -192
    for dx, dy, r in ((-20, -42, 17), (2, -52, 20), (24, -42, 16)):
        ell(c, hx + dx, hy + dy, r, r, "#F23B4F")
    ell(c, hx, hy, 46, 46, "#FFF4E0", 1, "#E2CBA4", 3)
    rrect(c, hx - 30, hy + 20, 48, 46, 18, "#FFF4E0")
    eyes(c, hx - 4, hx + 24, hy - 10, t, 9)
    op = 13 * mo
    ell(c, hx + 36, hy + 36, 10, 17, "#F23B4F")
    poly(c, [(hx + 34, hy - 2), (hx + 76, hy + 8 - op * 0.4), (hx + 36, hy + 12)], "#FF9F1C", 1, "#E8801A", 3)
    poly(c, [(hx + 34, hy + 13), (hx + 64, hy + 15 + op), (hx + 34, hy + 22)], "#F58A12", 1, "#E8801A", 3)
    c.restore()

# ================= ciftlik sahnesi =================
def barn(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -120, -170, 240, 170, 4, "#E8553D", 1, OUT, 3)
    poly(c, [(-138, -168), (-88, -248), (0, -288), (88, -248), (138, -168)], "#B8402E", 1, "#FFFFFF", 7)
    rrect(c, -52, -110, 104, 110, 6, "#8D4A2A", 1, "#FFFFFF", 6)
    col(c, "#FFFFFF"); c.set_line_width(6); c.new_path(); c.move_to(-52, -110); c.line_to(52, 0); c.move_to(52, -110); c.line_to(-52, 0); c.stroke()
    ell(c, 0, -212, 26, 26, "#FFE7A8", 1, "#FFFFFF", 6)
    c.restore()

def fence(c, x0, x1, y):
    rrect(c, x0, y - 58, x1 - x0, 14, 6, "#F3E2C4")
    rrect(c, x0, y - 30, x1 - x0, 14, 6, "#F3E2C4")
    for x in range(int(x0), int(x1), 62):
        rrect(c, x, y - 74, 20, 74, 8, "#FFF1D6", 1, "#D9C29A", 3)

def farm(f, t, sky=("#8FD3FF", "#E4F6FF"), barn_x=170):
    c = f.c
    meadow(f, t, sky=sky, flowers=False, horizon=0.6)
    sun(c, 1150, 100, 48, t); clouds(f, t, 2, 90)
    barn(c, barn_x, 470, 0.9)
    fence(c, 330, 1280, 470)
    for fx, fy, pc in ((60, 640, "#FF6B8B"), (1215, 600, "#FFFFFF"), (420, 690, "#FFD93B"), (1100, 690, "#C084FC")):
        flower(c, fx, fy, 1.1, pc, t)

ANIM = {"inek": (cow, "İNEK", "Möö!", "#7A5AC8"), "koyun": (sheep, "KOYUN", "Meee!", "#E8628A"),
        "ordek": (duck, "ÖRDEK", "Vak vak!", "#F08A1C"), "horoz": (rooster, "HOROZ", "Ü ürü üü!", "#E8283C"),
        "kedi": (None, "KEDİ", "Miyav!", "#FF8A1F")}

def draw_animal(f, kind, x, y, s, t, mo=0.0):
    if kind == "kedi":
        cat(f, x, y, s * 1.15, t, mouth=mo)
    else:
        ANIM[kind][0](f.c, x, y, s, t, mo)

def animal_scene(kind, sky, barn_x=170):
    fn, name, ses, color = ANIM[kind]
    def draw(f, t, dur, cues):
        c = f.c; farm(f, t, sky, barn_x)
        # 0: kim geliyor, 1: ad, 2: ses soylenisi, 3: ses, 4: tekrar daveti
        p = ease_out(seg(t, 0.2, 1.6))
        x = lerp(1500, 760, p)
        hop = abs(math.sin(t * 9)) * 22 * (1 - p) + (abs(math.sin((t - cues[3]) * 7)) * 30 if said(t, cues, 3) else 0)
        mo = mouth(t, cues) if (said(t, cues, 3) or t >= cues[4] + cues.lens[4] + 0.6) else 0.0
        draw_animal(f, kind, x, 650 - hop, 1.5, t, mo)
        chip(c, name, 640, 130, t, cues[1], color, 110)
        if t > cues[3]:
            k = popk(t, cues[3], 0.4)
            rrect(c, 1040 - 190 * k, 245 - 60 * k, 380 * k, 120 * k, 50 * k, "#FFFFFF", 1, color, 6)
            text(c, ses, 1040, 245 + 22 * k, 60 * k, color)
        bunny(f, 160, 700, 0.95, t, mouth=0.0 if said(t, cues, 3) else mouth(t, cues), look=12, wave=1 if said(t, cues, 4) else 0)
    return draw

def f_intro(f, t, dur, cues):
    c = f.c; farm(f, t)
    rainbow_text(c, "Çiftlik Hayvanları", 640, 140, 96 * popk(t, 0.1), RAINBOW, "#FFFFFF", 10)
    for i, (kind, x) in enumerate((("inek", 500), ("koyun", 750), ("ordek", 955), ("horoz", 1140))):
        k = popk(t, cues[2] + 0.2 + i * 0.35, 0.5)
        if k > 0.02:
            draw_animal(f, kind, x, 650, 0.8 * k, t)
    pamuk(f, t, cues, 190, 700, 1.15, hop=abs(math.sin(t * 3.2)) * 14, wave=1, look=0)

def guess_scene(kind, sky):
    fn, name, ses, color = ANIM[kind]
    def draw(f, t, dur, cues):
        c = f.c; farm(f, t, sky)
        r = cues[2]
        up = ease_out(seg(t, r - 0.1, r + 0.6))
        # calinin arkasindan cikar
        draw_animal(f, kind, 800, 690 - up * 40, 0.55 + 0.9 * up, t, mouth(t, cues) if said(t, cues, 0) else 0.0)
        for i, (dx, dy, rad) in enumerate(((-170, -60, 110), (-60, -130, 135), (80, -120, 130), (180, -55, 105), (0, -40, 140))):
            sx = (-1 if dx < 0 else 1) * up * 460
            if dx == 0:
                sx = 0
            yy = 690 + dy + (up * 300 if dx == 0 else 0)
            ell(c, 800 + dx + sx, yy, rad, rad * 0.82, "#3FAE57", 1, "#2E8A43", 4)
        if said(t, cues, 0, 0.3):
            text(c, ses, 800, 190, 110 * popk(t, cues[0], 0.35), color, "#FFFFFF", 10)
        qbubble(c, t, cues[1], r, 500, 250, color)
        chip(c, name + "!", 800, 190, t, r, color, 110)
        if r < t < r + 2.2:
            sparkles(f, t, 800, 480, 260, 10, "#FFE066", 15, seed=41)
        pamuk(f, t, cues, 180, 700, 1.05, wave=1 if t > r else 0)
    return draw

def f_song(f, t, dur, cues):
    c = f.c; vgrad(f, [(0, "#FFF8E1"), (1, "#E5F4FF")])
    order = ("inek", "koyun", "ordek", "horoz")
    pan = [(50, 40), (665, 40), (50, 375), (665, 375)]
    for i, kind in enumerate(order):
        _, name, ses, color = ANIM[kind]
        px, py = pan[i]
        active = said(t, cues, i + 1, 0.3)
        rrect(c, px, py, 565, 305, 30, "#FFFFFF", 1, "#FFD93B" if active else color, 12 if active else 5)
        bob = abs(math.sin(t * 7)) * 16 if active else 0
        draw_animal(f, kind, px + 165, py + 292 - bob, 0.82, t, mouth(t, cues) if active else 0.0)
        text(c, name, px + 420, py + 120, 52, color, "#FFFFFF", 6)
        text(c, ses, px + 420, py + 205, 46 * (1.12 if active else 1.0), color)
        if active:
            sparkles(f, t, px + 282, py + 150, 250, 6, "#FFE066", 14, seed=50 + i)

def f_outro(f, t, dur, cues):
    c = f.c; farm(f, t, ("#FFC9A8", "#FFF0D6"))
    text(c, "Aferin!", 640, 130, 100 * popk(t, 0.2), "#FF6B8B", "#FFFFFF", 10)
    for i, (kind, x) in enumerate((("inek", 250), ("koyun", 500), ("ordek", 1010), ("horoz", 1170))):
        draw_animal(f, kind, x, 610 - abs(math.sin(t * 3 + i)) * 16, 0.85, t)
    pamuk(f, t, cues, 755, 705, 1.15, hop=abs(math.sin(t * 3.4)) * 18, wave=1, look=0)

def asked(kind, intro, ad, ses_cumle, ses, sky, barn_x=170):
    return Scene([intro, ad, ses_cumle, ses, "Hadi sen de söyle!"], animal_scene(kind, sky, barn_x),
                 [0.5, 0.45, 0.35, 0.6, 2.2], lead=0.8, tail=0.8, sfx=[(1, "pop")], name=kind)

FARM = [
    Scene(["Merhaba çocuklar! Ben Tavşan Pamuk.", "Bugün çiftliğe gidiyoruz!", "Hayvanları ve seslerini öğreneceğiz."], f_intro, [0.3, 0.3, 0.4], tail=1.0, name="intro"),
    asked("inek", "Bak, kim geliyor?", "Bu bir inek.", "İnek nasıl ses çıkarır?", "Möö! Möö!", ("#8FD3FF", "#E4F6FF")),
    asked("koyun", "Pamuk pamuk tüyleri olan kim?", "Bu bir koyun.", "Koyun nasıl ses çıkarır?", "Meee! Meee!", ("#B9E4FF", "#FFF3E0"), 190),
    asked("ordek", "Paytak paytak yürüyen kim?", "Bu bir ördek.", "Ördek nasıl ses çıkarır?", "Vak vak! Vak vak!", ("#7FCBFF", "#D8F4F0")),
    asked("horoz", "Sabah erkenden bizi kim uyandırır?", "Bu bir horoz.", "Horoz nasıl ses çıkarır?", "Ü ürü üü!", ("#FFC9A8", "#FFF0D6"), 190),
    asked("kedi", "Çiftlikte bir de minik dostumuz var.", "Bu bir kedi.", "Kedi nasıl ses çıkarır?", "Miyav! Miyav!", ("#C9D8FF", "#F6E9FF")),
    Scene(["Möö! Möö!", "Bu ses kimin?", "Bu ses ineğin!"], guess_scene("inek", ("#8FD3FF", "#E4F6FF")), [0.6, 2.8, 0.2], sfx=[(2, "ding")], tail=1.2, name="t1"),
    Scene(["Vak vak! Vak vak!", "Bu ses kimin?", "Bu ses ördeğin!"], guess_scene("ordek", ("#C9D8FF", "#F6E9FF")), [0.6, 2.8, 0.2], sfx=[(2, "ding")], tail=1.2, name="t2"),
    Scene(["Meee! Meee!", "Bu ses kimin?", "Bu ses koyunun!"], guess_scene("koyun", ("#FFC9A8", "#FFF0D6")), [0.6, 2.8, 0.2], sfx=[(2, "ding")], tail=1.2, name="t3"),
    Scene(["Şimdi hep birlikte tekrar edelim!", "İnek der ki, möö!", "Koyun der ki, meee!", "Ördek der ki, vak vak!", "Horoz der ki, ü ürü üü!"], f_song,
          [0.6, 0.9, 0.9, 0.9, 0.6], sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop")], name="song"),
    Scene(["Aferin size! Çiftlik hayvanlarını öğrendik.", "Hoşça kalın, yine görüşürüz!"], f_outro, [0.5, 0.3], tail=1.2, name="outro"),
]

# ================= tasitlar (x orta, y tekerlek alti) =================
def wheel(c, x, y, r, t, spin=1.0):
    ell(c, x, y, r, r, "#4A4658"); ell(c, x, y, r * 0.55, r * 0.55, "#D9D6E4")
    col(c, "#8A86A0"); c.set_line_width(max(2, r * 0.11))
    for k in range(3):
        a = t * 8 * spin + k * math.pi / 3
        c.new_path(); c.move_to(x - math.cos(a) * r * 0.5, y - math.sin(a) * r * 0.5); c.line_to(x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5); c.stroke()
    ell(c, x, y, r * 0.14, r * 0.14, "#4A4658")

def car(c, x, y, s=1.0, t=0.0, color="#E8283C", spin=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, -2, 175, 12, "#000000", 0.14)
    rrect(c, -95, -185, 180, 100, 40, color, 1, OUT, 3)
    rrect(c, -74, -168, 66, 56, 16, "#CFEFFF", 1, "#FFFFFF", 5); rrect(c, 6, -168, 62, 56, 16, "#CFEFFF", 1, "#FFFFFF", 5)
    rrect(c, -165, -120, 330, 82, 36, color, 1, OUT, 3)
    ell(c, 150, -92, 14, 18, "#FFF2A8"); ell(c, -158, -90, 9, 16, "#FFB0B0")
    rrect(c, 0, -98, 34, 9, 4, "#FFFFFF", 0.8)
    wheel(c, -96, -36, 37, t, spin); wheel(c, 96, -36, 37, t, spin)
    c.restore()

def bus(c, x, y, s=1.0, t=0.0, spin=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, -2, 240, 13, "#000000", 0.14)
    rrect(c, -235, -245, 470, 207, 34, "#FFC21F", 1, "#E09A00", 4)
    rrect(c, -235, -105, 470, 18, 0, "#FF8A1F")
    for i in range(4):
        rrect(c, -212 + i * 90, -218, 74, 78, 14, "#CFEFFF", 1, "#FFFFFF", 5)
    rrect(c, 152, -218, 66, 170, 14, "#CFEFFF", 1, "#FFFFFF", 6)
    col(c, "#FFFFFF"); c.set_line_width(5); c.new_path(); c.move_to(185, -215); c.line_to(185, -52); c.stroke()
    ell(c, 224, -70, 10, 14, "#FFF2A8")
    wheel(c, -140, -38, 40, t, spin); wheel(c, 90, -38, 40, t, spin)
    c.restore()

def engine(c, x, y, s, t, spin=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -105, -200, 95, 160, 16, "#2E7BE0", 1, OUT, 3)
    rrect(c, -115, -216, 115, 26, 10, "#FF5C6C")
    rrect(c, -90, -178, 64, 56, 12, "#CFEFFF", 1, "#FFFFFF", 5)
    rrect(c, -30, -130, 140, 90, 42, "#2E9BFF", 1, OUT, 3)
    rrect(c, 52, -186, 30, 62, 8, "#4A4658"); rrect(c, 44, -198, 46, 20, 8, "#FF5C6C")
    poly(c, [(100, -70), (138, -30), (98, -30)], "#FF5C6C")
    rrect(c, -115, -52, 220, 20, 8, "#4A4658")
    for wx in (-72, 2, 66):
        wheel(c, wx, -26, 27, t, spin)
    c.restore()
    for i in range(3):
        q = (t * 0.7 + i * 0.33) % 1.0
        ell(c, x + (67 - q * 110) * s, y - (215 + q * 100) * s, (14 + 22 * q) * s, (13 + 20 * q) * s, "#FFFFFF", 0.9 * (1 - q))

def wagon(c, x, y, s, t, color, num=None, spin=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -82, -150, 164, 108, 20, color, 1, OUT, 3)
    rrect(c, -58, -130, 48, 46, 10, "#CFEFFF", 1, "#FFFFFF", 4); rrect(c, 10, -130, 48, 46, 10, "#CFEFFF", 1, "#FFFFFF", 4)
    rrect(c, -92, -52, 184, 20, 8, "#4A4658")
    wheel(c, -48, -26, 27, t, spin); wheel(c, 48, -26, 27, t, spin)
    c.restore()
    if num:
        ell(c, x, y - 205 * s, 40, 40, "#FFFFFF", 1, color, 6); text(c, str(num), x, y - 205 * s + 18, 52, color)

def boat(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y + math.sin(t * 2) * 7); c.rotate(math.sin(t * 1.6) * 0.035); c.scale(s, s)
    rrect(c, -95, -175, 160, 90, 18, "#FFFFFF", 1, "#B9C6DA", 4)
    for dx in (-60, -10, 36):
        ell(c, dx, -132, 17, 17, "#CFEFFF", 1, "#2E7BE0", 5)
    rrect(c, -55, -235, 40, 66, 8, "#FF8A1F"); rrect(c, -55, -235, 40, 18, 6, "#4A4658")
    col(c, "#8D5A32"); c.set_line_width(7); c.new_path(); c.move_to(95, -92); c.line_to(95, -220); c.stroke()
    poly(c, [(98, -220), (150 + math.sin(t * 6) * 5, -200), (98, -178)], "#FFD93B")
    poly(c, [(-175, -96), (185, -96), (125, -5), (-125, -5)], "#E8283C", 1, OUT, 4)
    rrect(c, -165, -82, 338, 16, 8, "#FFFFFF")
    c.restore()

def plane(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y + math.sin(t * 2.4) * 10); c.rotate(math.sin(t * 1.2) * 0.03); c.scale(s, s)
    poly(c, [(-140, -15), (-205, -105), (-160, -105), (-90, -20)], "#FF5C6C", 1, OUT, 3)
    poly(c, [(-20, -20), (-75, -110), (-30, -112), (50, -20)], "#2E7BE0", 1, OUT, 3)
    ell(c, 0, 0, 180, 55, "#FFFFFF", 1, "#B9C6DA", 4)
    for dx in (-85, -35, 15, 65):
        ell(c, dx, -10, 16, 16, "#CFEFFF", 1, "#2E9BFF", 4)
    ell(c, 135, -12, 24, 20, "#9FD8FF", 1, "#2E7BE0", 4)
    poly(c, [(-10, 14), (-85, 122), (-35, 122), (65, 14)], "#2E9BFF", 1, OUT, 3)
    poly(c, [(-150, 8), (-195, 48), (-165, 48), (-105, 12)], "#2E9BFF", 1, OUT, 3)
    c.restore()

def road_bg(f, t, sky=("#8FD3FF", "#E4F6FF"), speed=220):
    c = f.c
    vgrad(f, [(0, sky[0]), (1, sky[1])], 0, 480)
    sun(c, 1150, 100, 46, t); clouds(f, t, 2, 90)
    hill(f, 440, 26, 0.008, 1.0, "#7AD56B")
    rrect(c, 0, 520, f.W, 150, 0, "#6E6A7C"); rrect(c, 0, 512, f.W, 12, 0, "#B9B6C6")
    for i in range(10):
        x = (i * 160 - t * speed) % 1600 - 120
        rrect(c, x, 590, 80, 12, 6, "#FFE066")
    rrect(c, 0, 670, f.W, 50, 0, "#58BE55")

def rails(f, t):
    c = f.c; meadow(f, t, sky=("#FFD3A8", "#FFF4DC"), flowers=False, horizon=0.55)
    sun(c, 130, 110, 46, t); clouds(f, t, 2, 95)
    for tx in (90, 1190):
        tree(c, tx, 500, 0.8, t)
    rrect(c, 0, 600, f.W, 66, 0, "#C9A77C")
    for i in range(24):
        rrect(c, i * 56 + 8, 612, 26, 44, 6, "#8D5A32")
    rrect(c, 0, 620, f.W, 10, 0, "#8A86A0"); rrect(c, 0, 648, f.W, 10, 0, "#8A86A0")

def sea_bg(f, t):
    c = f.c
    vgrad(f, [(0, "#A8E0FF"), (1, "#FFF2D0")], 0, 480)
    sun(c, 160, 110, 50, t); clouds(f, t, 3, 90)
    rrect(c, 0, 470, f.W, 250, 0, "#2F93E0")

def waves(f, t, y, color, a=1.0, ph=0.0):
    c = f.c; c.new_path(); c.move_to(0, f.H)
    for x in range(0, f.W + 20, 20):
        c.line_to(x, y + 13 * math.sin(x * 0.025 + t * 2.4 + ph))
    c.line_to(f.W, f.H); c.close_path(); col(c, color, a); c.fill()

def sky_bg(f, t):
    c = f.c
    vgrad(f, [(0, "#5BB8FF"), (1, "#D8F1FF")])
    for i in range(6):
        x = (i * 270 - t * 90) % 1620 - 170
        cloud(c, x, 120 + (i * 137) % 480, 0.9 + (i % 3) * 0.2)

def horn(t, cues, i, word, x, y, color, c):
    if t > cues[i]:
        k = popk(t, cues[i], 0.4)
        rrect(c, x - 170 * k, y - 55 * k, 340 * k, 110 * k, 46 * k, "#FFFFFF", 1, color, 6)
        text(c, word, x, y + 20 * k, 54 * k, color)

def rider(f, t, cues):
    bunny(f, 140, 710, 0.85, t, mouth=mouth(t, cues), look=12)

def v_car(f, t, dur, cues):
    c = f.c; road_bg(f, t)
    x = lerp(-250, 720, ease_out(seg(t, 0.2, 2.0)))
    car(c, x, 640 - (abs(math.sin(t * 8)) * 5), 1.45, t)
    chip(c, "ARABA", 640, 130, t, cues[1], "#E8283C", 110)
    horn(t, cues, 3, "Düt düt!", 1050, 280, "#E8283C", c)
    rider(f, t, cues)

def v_bus(f, t, dur, cues):
    c = f.c; road_bg(f, t, ("#C9D8FF", "#FFEFF5"), 0)
    rrect(c, 1150, 300, 14, 222, 6, "#8A86A0"); ell(c, 1157, 290, 46, 46, "#2E9BFF", 1, "#FFFFFF", 7); text(c, "D", 1157, 310, 56, "#FFFFFF")
    x = lerp(1600, 700, ease_out(seg(t, 0.2, 2.2)))
    bus(c, x, 645, 1.3, t, spin=0 if t > 2.2 else -1)
    chip(c, "OTOBÜS", 640, 130, t, cues[1], "#E09A00", 110)
    horn(t, cues, 3, "Bip bip!", 280, 280, "#E09A00", c)
    rider(f, t, cues)

def v_train(f, t, dur, cues):
    c = f.c; rails(f, t)
    x = lerp(-300, 1010, ease_out(seg(t, 0.2, 2.6)))
    spin = 0 if t > 2.6 else 1
    cols = ("#E8283C", "#2EAD4B", "#8B3FD9")
    for i, cc in enumerate(cols):
        lit = i + 4 < len(cues) and t >= cues[i + 4]
        wagon(c, x - 225 - i * 195, 650, 1.0, t, cc, (i + 1) if lit else None, spin)
    engine(c, x, 650, 1.0, t, spin)
    chip(c, "TREN", 640, 120, t, cues[1], "#2E7BE0", 110)
    if said(t, cues, 2, 0.6):
        text(c, "Çuf çuf!", 1040, 260, 66 * popk(t, cues[2], 0.35), "#2E7BE0", "#FFFFFF", 9)

def v_boat(f, t, dur, cues):
    c = f.c; sea_bg(f, t)
    waves(f, t, 500, "#59B4F0", 1, 2.0)
    x = lerp(-300, 720, ease_out(seg(t, 0.2, 2.4)))
    boat(c, x, 570, 1.45, t)
    waves(f, t, 565, "#2F93E0"); waves(f, t, 640, "#2278C4", 1, 1.2)
    chip(c, "GEMİ", 640, 130, t, cues[1], "#1F6FC4", 110)
    horn(t, cues, 3, "Düüüt!", 1070, 260, "#1F6FC4", c)
    rrect(c, 40, 640, 220, 40, 14, "#C98B4B", 1, OUT, 3)
    bunny(f, 150, 655, 0.8, t, mouth=mouth(t, cues), look=12)

def v_plane(f, t, dur, cues):
    c = f.c; sky_bg(f, t)
    x = lerp(-300, 720, ease_out(seg(t, 0.2, 2.2)))
    plane(c, x, 420, 1.6, t)
    chip(c, "UÇAK", 640, 130, t, cues[1], "#FF5C6C", 110)
    horn(t, cues, 3, "Vuuuu!", 1060, 610, "#2E7BE0", c)
    cloud(c, 160, 690, 1.5)
    bunny(f, 160, 700, 0.85, t, mouth=mouth(t, cues), look=12)

def v_intro(f, t, dur, cues):
    c = f.c; road_bg(f, t, speed=0)
    rainbow_text(c, "Taşıtlar", 640, 150, 130 * popk(t, 0.1), RAINBOW, "#FFFFFF", 10)
    k = popk(t, cues[2], 0.5)
    if k > 0.02:
        car(c, 520, 650, 0.85 * k, t, spin=0)
        bus(c, 980, 650, 0.82 * k, t, spin=0)
        plane(c, 990, 300, 0.6 * k, t)
    bunny(f, 180, 705, 1.15, t, hop=abs(math.sin(t * 3.2)) * 14, wave=1, mouth=mouth(t, cues), look=0)

def q_three(ans, sky_top):
    def draw(f, t, dur, cues):
        c = f.c; vgrad(f, [(0, sky_top), (1, "#FFF8E8")])
        r = cues[1]
        xs = (230, 640, 1050)
        for i, x in enumerate(xs):
            win = t > r and i == ans[0]
            rrect(c, x - 185, 210, 370, 330, 34, "#FFFFFF", 1, "#2EAD4B" if win else "#D8D2EE", 12 if win else 5)
        items = ans[1]
        for i, (x, kind) in enumerate(zip(xs, items)):
            jump = abs(math.sin((t - r) * 7)) * 24 if (t > r and i == ans[0]) else 0
            if kind == "car":
                car(c, x, 470 - jump, 0.92, t, spin=0)
            elif kind == "boat":
                boat(c, x, 465 - jump, 0.9, t)
            elif kind == "plane":
                plane(c, x + 8, 370 - jump, 0.78, t)
            elif kind == "bus":
                bus(c, x, 470 - jump, 0.68, t, spin=0)
        text(c, ans[2], 640, 130, 70 * popk(t, 0.1), "#4A2F8F", "#FFFFFF", 9)
        if t > r:
            sparkles(f, t, xs[ans[0]], 370, 220, 9, "#FFC21F", 16, seed=61 + ans[0])
        qbubble(c, t, cues[0] + cues.lens[0] + 0.2, r, 640, 630, "#4A2F8F", 50)
        bunny(f, 130, 710, 0.6, t, mouth=mouth(t, cues), look=12)
    return draw

def v_outro(f, t, dur, cues):
    c = f.c; road_bg(f, t, ("#FFC9A8", "#FFF0D6"), 160)
    text(c, "Aferin!", 640, 120, 100 * popk(t, 0.2), "#FF6B8B", "#FFFFFF", 10)
    plane(c, 250, 250, 0.65, t)
    car(c, 290, 655, 0.85, t); bus(c, 990, 655, 0.82, t)
    bunny(f, 610, 705, 1.1, t, hop=abs(math.sin(t * 3.4)) * 18, wave=1, mouth=mouth(t, cues))

def veh(draw, intro, ad, soru, ses, name):
    return Scene([intro, ad, soru, ses], draw, [0.5, 0.6, 0.5, 1.4], lead=1.2, tail=0.8, sfx=[(1, "pop")], name=name)

VEH = [
    Scene(["Merhaba çocuklar! Ben Tavşan Pamuk.", "Bugün taşıtları öğreniyoruz.", "Karada, denizde ve havada giden taşıtlar!"], v_intro, [0.3, 0.3, 0.4], tail=1.0, name="intro"),
    veh(v_car, "Vın vın! Kim geliyor?", "Bu bir araba.", "Araba yolda gider.", "Kornası düt düt der!", "araba"),
    veh(v_bus, "Kocaman, sarı bir taşıt geliyor.", "Bu bir otobüs.", "Otobüs bir sürü yolcu taşır.", "Kornası bip bip der!", "otobus"),
    Scene(["Raylarda giden kim?", "Bu bir tren.", "Tren çuf çuf diye gider.", "Haydi vagonları sayalım!", "Bir!", "İki!", "Üç! Trenin üç vagonu var."], v_train,
          [0.5, 0.5, 0.8, 0.6, 0.7, 0.7, 0.8], lead=1.4, sfx=[(4, "pop"), (5, "pop"), (6, "ding")], name="tren"),
    veh(v_boat, "Şimdi denize bakalım.", "Bu bir gemi.", "Gemi suda yüzer.", "Düdüğü düüüt diye öter!", "gemi"),
    veh(v_plane, "Gökyüzüne bak!", "Bu bir uçak.", "Uçak havada uçar.", "Vuuuu diye geçer!", "ucak"),
    Scene(["Hangisi havada uçar?", "Uçak havada uçar!"], q_three((1, ("car", "plane", "boat"), "Hangisi uçar?"), "#CDEBFF"), [3.0, 0.3], sfx=[(1, "ding")], tail=1.2, name="q1"),
    Scene(["Hangisi suda yüzer?", "Gemi suda yüzer!"], q_three((2, ("plane", "bus", "boat"), "Hangisi yüzer?"), "#C8F2E8"), [3.0, 0.3], sfx=[(1, "ding")], tail=1.2, name="q2"),
    Scene(["Hangisi yolda gider?", "Araba yolda gider!"], q_three((0, ("car", "boat", "plane"), "Hangisi yolda gider?"), "#FFE3C2"), [3.0, 0.3], sfx=[(1, "ding")], tail=1.2, name="q3"),
    Scene(["Aferin size! Araba, otobüs, tren, gemi ve uçak.", "Taşıtları öğrendik.", "Hoşça kalın, yine görüşürüz!"], v_outro, [0.4, 0.3, 0.3], tail=1.2, name="outro"),
]

# ================= SHORT 1: Kedi nerede? (kutular) =================
def room_v(f, wall=("#FFF1D6", "#FFD9B0"), floor="#E3AE72", fy=960):
    c = f.c
    vgrad(f, [(0, wall[0]), (1, wall[1])], 0, fy + 10)
    rrect(c, 0, fy, f.W, f.H - fy, 0, floor)
    for i in range(30):
        ell(c, 40 + (i * 137) % 660, 320 + (i * 211) % 560, 9, 9, "#FFFFFF", 0.45)

def gbox(f, t, x, by, color, dark, lift=0.0, inside=False, peek=False, w=200, h=170):
    c = f.c
    if inside:
        up = lift
        cat(f, x, by - 5 - up * 150, 0.68, t)
    elif peek:
        cat(f, x, by - h + 118 + math.sin(t * 3) * 4, 0.68, t)
    rrect(c, x - w / 2, by - h, w, h, 18, color, 1, dark, 5)
    rrect(c, x - w / 2 - 12, by - h - 6, w + 24, 34, 12, dark)
    star(c, x, by - h / 2 + 14, 30, "#FFFFFF")

def k_box(f, t, dur, cues):
    c = f.c; room_v(f)
    rainbow_text(c, "Kedi nerede?", 360, 170, 86 * popk(t, 0.05), RAINBOW, "#FFFFFF", 10)
    r = cues[3]
    boxes = ((125, "#FF6B6B", "#D9434B"), (360, "#4FA8FF", "#2C7FD6"), (595, "#FFC93C", "#E09A00"))
    for i, (x, cc, dk) in enumerate(boxes):
        lift = ease_out(seg(t, r, r + 0.5)) if i == 1 else 0
        wig = math.sin(t * 22) * 7 if (i == 1 and cues[2] < t < cues[2] + 1.0) else 0
        gbox(f, t, x + wig, 900, cc, dk, lift, inside=(i == 1 and t > r - 0.05), w=205)
        qbubble(c, t, cues[1] + i * 0.2, r, x, 610, dk, 50)
    chip(c, "İÇİNDE!", 360, 450, t, r, "#2C7FD6", 110)
    if r < t < r + 2.0:
        sparkles(f, t, 360, 690, 230, 10, "#FFE066", 16, seed=71)
    bunny(f, 360, 1240, 0.92, t, mouth=mouth(t, cues), wave=1 if t > r else 0)

def shelf(c, x, y, w):
    rrect(c, x - w / 2, y, w, 32, 10, "#B27A43", 1, "#7A4E26", 4)
    for dx in (-w / 2 + 50, w / 2 - 50):
        poly(c, [(x + dx - 16, y + 32), (x + dx + 16, y + 32), (x + dx, y + 90)], "#7A4E26")

def k_top(f, t, dur, cues):
    c = f.c; room_v(f, ("#E6F0FF", "#CBD9FF"), "#C9B28A")
    text(c, "Şimdi nerede?", 360, 170, 74 * popk(t, 0.05), "#3B4FB8", "#FFFFFF", 9)
    r = cues[2]
    shelf(c, 360, 640, 420)
    p = ease_io(seg(t, 0.2, 1.3))
    cat(f, lerp(-120, 360, p), lerp(960, 640, p) - math.sin(math.pi * p) * 220, 1.0, t, mouth=0.0)
    gbox(f, t, 360, 960, "#FF8FB1", "#D95C84", w=240, h=190)
    qbubble(c, t, cues[0], r, 590, 450, "#3B4FB8", 55)
    chip(c, "RAFIN ÜSTÜNDE!", 360, 330, t, r, "#3B4FB8", 66)
    if r < t < r + 2.0:
        sparkles(f, t, 360, 520, 240, 10, "#FFE066", 16, seed=73)
    bunny(f, 360, 1255, 0.88, t, mouth=mouth(t, cues), wave=1 if t > r else 0)

def k_peek(f, t, dur, cues):
    c = f.c; room_v(f, ("#E6F7EA", "#C6EBD0"), "#D9B98C")
    text(c, "Peki şimdi?", 360, 170, 80 * popk(t, 0.05), "#1F7A45", "#FFFFFF", 9)
    r = cues[1]
    # masa ve altindaki kedi
    p = ease_out(seg(t, r, r + 0.5))
    for dx in (-215, 215):
        rrect(c, 360 + dx - 20, 640, 40, 325, 10, "#9A6430")
    rrect(c, 100, 610, 520, 46, 18, "#C98B4B", 1, OUT, 4)
    cat(f, 360, 955, 0.9, t, closed=False)
    rrect(c, 118, lerp(656, 640, p), 484, max(2, (1 - p) * 250), 18, "#FF8FB1", 1 if p < 0.98 else 0)
    if p < 0.5:
        for i in range(6):
            ell(c, 170 + i * 76, 656 + (1 - p) * 250, 38, 22, "#FF8FB1")
        col(c, "#FFAA3C"); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(560, 935); c.curve_to(640, 940, 655, 880 + math.sin(t * 4) * 20, 625, 850 + math.sin(t * 4) * 24); c.stroke()
    qbubble(c, t, cues[0], r, 360, 440, "#1F7A45", 60)
    chip(c, "MASANIN ALTINDA!", 360, 450, t, r, "#1F7A45", 58)
    if r < t < r + 2.0:
        sparkles(f, t, 360, 820, 250, 10, "#FFE066", 16, seed=75)
    bunny(f, 360, 1262, 0.85, t, mouth=mouth(t, cues), wave=1 if t > r else 0)

S_KEDI = [
    Scene(["Kedi saklandı!", "Hangi kutunun içinde?", "Kırmızı mı, mavi mi, sarı mı?", "Mavi kutunun içinde!"], k_box, [0.3, 0.3, 2.4, 0.2], lead=0.2, tail=0.7, sfx=[(3, "ding")], name="kutu"),
    Scene(["Kedi şimdi nerede?", "Bulabildin mi?", "Rafın üstünde!"], k_top, [0.2, 2.0, 0.2], lead=0.9, tail=0.7, sfx=[(0, "boing"), (2, "ding")], name="raf"),
    Scene(["Peki şimdi nerede?", "Masanın altında! Aferin sana!"], k_peek, [2.4, 0.2], lead=0.4, tail=0.9, sfx=[(1, "ding")], name="alt"),
]

# ================= SHORT 2: Mavis nerede? (deniz alti) =================
def ocean_v(f, t):
    c = f.c
    vgrad(f, [(0, "#4FC3F7"), (1, "#0E5C9C")])
    for i in range(4):
        x = 90 + i * 190 + math.sin(t * 0.7 + i) * 24
        poly(c, [(x, 0), (x + 60, 0), (x - 40, 900), (x - 160, 900)], "#FFFFFF", 0.07)
    bubbles(f, t, 16, 5)
    hill(f, 1070, 20, 0.012, 1.0, "#F2D493"); hill(f, 1160, 14, 0.016, 2.0, "#E3C07A")

def weed(c, x, y, h, t, color="#2FAE6A", ph=0.0):
    col(c, color); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND)
    s = math.sin(t * 1.6 + ph) * 26
    c.new_path(); c.move_to(x, y); c.curve_to(x + 30, y - h * 0.35, x - 40, y - h * 0.65, x + s, y - h); c.stroke()

def rock(c, x, y):
    for dx, dy, rx, ry, cc in ((-95, -70, 120, 105, "#8D8AA8"), (80, -60, 130, 95, "#7F7C9C"), (0, -135, 140, 150, "#9C99B8")):
        ell(c, x + dx, y + dy, rx, ry, cc, 1, "#6B6888", 4)
    ell(c, x - 40, y - 215, 34, 20, "#FFFFFF", 0.22)

MAVI = "#2F8CFF"

def m_rock(f, t, dur, cues):
    c = f.c; ocean_v(f, t)
    text(c, "Maviş nerede?", 360, 170, 80 * popk(t, 0.05), "#FFFFFF", "#0E4C86", 10)
    r = cues[2]
    weed(c, 80, 1100, 330, t); weed(c, 660, 1110, 420, t, "#38BE78", 1.5)
    p = ease_io(seg(t, r, r + 0.9))
    if t < r:
        # yalniz kuyrugu gorunur
        fish(f, 410 + math.sin(t * 5) * 5, 900, 1.25, MAVI, t, flip=True, fin="#BFE3FF")
    rock(c, 360, 1090)
    if t >= r:
        fish(f, lerp(410, 360, p), lerp(900, 640, p), 1.25 + 0.55 * p, MAVI, t, flip=False, fin="#BFE3FF", mouth=mouth(t, cues))
    qbubble(c, t, cues[1], r, 360, 470, "#0E4C86", 62)
    chip(c, "KAYANIN ARKASINDA!", 360, 360, t, r, "#0E4C86", 50)
    if r < t < r + 2.0:
        sparkles(f, t, 360, 640, 250, 10, "#FFE066", 16, seed=81)

def chest_lid(c, x, y, open_k):
    c.save(); c.translate(x - 150, y - 150); c.rotate(-1.25 * open_k)
    rrect(c, 0, -74, 300, 78, 34, "#B8773F", 1, "#6E4018", 5); rrect(c, 130, -74, 40, 78, 6, "#FFD23F")
    c.restore()

def chest_body(c, x, y):
    rrect(c, x - 150, y - 150, 300, 150, 18, "#A66A36", 1, "#6E4018", 5)
    rrect(c, x - 150, y - 100, 300, 26, 6, "#FFD23F"); rrect(c, x - 24, y - 110, 48, 56, 10, "#FFD23F", 1, "#C99700", 4)

def m_chest(f, t, dur, cues):
    c = f.c; ocean_v(f, t)
    text(c, "Şimdi nerede?", 360, 170, 76 * popk(t, 0.05), "#FFFFFF", "#0E4C86", 10)
    r = cues[2]
    weed(c, 70, 1110, 460, t, "#38BE78", 0.7); weed(c, 650, 1100, 300, t, "#2FAE6A", 2.2)
    o = ease_out(seg(t, r, r + 0.5))
    wig = math.sin(t * 20) * 6 if cues[1] < t < cues[1] + 0.9 else 0
    if t >= r:
        chest_lid(c, 360 + wig, 1010, o)
        p = ease_out(seg(t, r + 0.15, r + 0.9))
        fish(f, 400, lerp(940, 825, p) + math.sin(t * 3) * 5, 1.4, MAVI, t, fin="#BFE3FF", mouth=mouth(t, cues))
    chest_body(c, 360 + wig, 1010)
    if t < r:
        chest_lid(c, 360 + wig, 1010, 0)
    if t < r:
        for i in range(4):
            q = (t * 0.8 + i * 0.25) % 1.0
            ell(c, 380 + math.sin(t * 2 + i) * 20, 850 - q * 220, 10 + i * 3, 10 + i * 3, "#FFFFFF", 0.7 * (1 - q), "#FFFFFF", 2)
    qbubble(c, t, cues[0], r, 360, 470, "#0E4C86", 62)
    chip(c, "SANDIĞIN İÇİNDE!", 360, 360, t, r, "#0E4C86", 56)
    if r < t < r + 2.0:
        sparkles(f, t, 360, 680, 260, 10, "#FFE066", 16, seed=83)

def shell(c, x, y):
    for i in range(7):
        a = math.pi + 0.22 + i * 0.45
        ell(c, x + math.cos(a) * 100, y + math.sin(a) * 100, 52, 52, "#FF9DBB", 1, "#E06A90", 4)
    ell(c, x, y - 45, 112, 75, "#FFB7CD")
    col(c, "#E06A90"); c.set_line_width(5)
    for i in range(7):
        a = math.pi + 0.22 + i * 0.45
        c.new_path(); c.move_to(x, y); c.line_to(x + math.cos(a) * 130, y + math.sin(a) * 130); c.stroke()
    rrect(c, x - 55, y - 18, 110, 36, 14, "#FF9DBB", 1, "#E06A90", 4)

def m_shell(f, t, dur, cues):
    c = f.c; ocean_v(f, t)
    text(c, "Peki şimdi?", 360, 170, 80 * popk(t, 0.05), "#FFFFFF", "#0E4C86", 10)
    r = cues[1]
    weed(c, 640, 1110, 360, t, "#38BE78", 0.3); weed(c, 90, 1110, 280, t, "#2FAE6A", 1.9)
    shell(c, 360, 1040)
    p = ease_io(seg(t, 0.2, 1.4))
    fish(f, lerp(-160, 360, p), lerp(560, 800, p) + math.sin(t * 2) * 8, 1.4, MAVI, t, fin="#BFE3FF", mouth=mouth(t, cues) if t > r else 0)
    qbubble(c, t, cues[0], r, 360, 470, "#0E4C86", 62)
    chip(c, "KABUĞUN ÜSTÜNDE!", 360, 360, t, r, "#0E4C86", 52)
    if r < t < r + 2.0:
        sparkles(f, t, 360, 850, 260, 10, "#FFE066", 16, seed=85)

S_MAVIS = [
    Scene(["Balık Maviş saklandı!", "Kuyruğunu görüyor musun?", "Kayanın arkasında!"], m_rock, [0.3, 2.4, 0.2], lead=0.2, tail=0.9, sfx=[(2, "ding")], name="kaya"),
    Scene(["Maviş şimdi nerede?", "Baloncuklar nereden çıkıyor?", "Sandığın içinde!"], m_chest, [0.3, 2.4, 0.2], lead=0.3, tail=0.9, sfx=[(2, "ding")], name="sandik"),
    Scene(["Peki şimdi nerede?", "Deniz kabuğunun üstünde! Aferin sana!"], m_shell, [2.4, 0.2], lead=1.0, tail=0.9, sfx=[(1, "ding")], name="kabuk"),
]

# ================= SHORT 3: Bu ses kimin? =================
def door(c, p, color="#8D4A2A"):
    w = 230 * (1 - p)
    for sx, x in ((-1, 130), (1, 590 - w)):
        if w > 3:
            rrect(c, x, 440, w, 520, 8, color, 1, "#FFFFFF", 7)
            col(c, "#FFFFFF"); c.set_line_width(7); c.new_path(); c.move_to(x + 4, 446); c.line_to(x + w - 4, 954); c.move_to(x + w - 4, 446); c.line_to(x + 4, 954); c.stroke()

def guess_v(kind, wall):
    _, name, ses, color = ANIM[kind]
    def draw(f, t, dur, cues):
        c = f.c
        vgrad(f, [(0, "#8FD3FF"), (1, "#E4F6FF")], 0, 1000)
        rrect(c, 0, 960, f.W, f.H - 960, 0, "#7AD56B")
        rrect(c, 60, 390, 600, 580, 18, wall, 1, OUT, 4)
        poly(c, [(30, 400), (130, 300), (360, 240), (590, 300), (690, 400)], "#B8402E", 1, "#FFFFFF", 8)
        rrect(c, 130, 440, 460, 520, 8, "#3A2A38")
        r = cues[2]
        p = ease_out(seg(t, r - 0.1, r + 0.6))
        if t > r - 0.1:
            s = {"inek": 1.25, "ordek": 1.7, "koyun": 1.5}[kind]
            draw_animal(f, kind, {"inek": 362, "ordek": 340, "koyun": 340}[kind], 935, s, t, mouth(t, cues) if said(t, cues, 2) else 0.0)
        door(c, p)
        text(c, "Bu ses kimin?", 360, 160, 82 * popk(t, 0.05), "#4A2F8F", "#FFFFFF", 10)
        if cues[0] <= t < r:
            k = popk(t, cues[0], 0.35)
            rrect(c, 360 - 210 * k, 660 - 70 * k, 420 * k, 140 * k, 60 * k, "#FFFFFF", 1, color, 7)
            text(c, ses, 360, 660 + 24 * k, 68 * k, color)
        qbubble(c, t, cues[1], r, 360, 830, color, 55)
        chip(c, name + "!", 360, 370, t, r, color, 110)
        if r < t < r + 2.0:
            sparkles(f, t, 360, 700, 290, 10, "#FFE066", 18, seed=91)
        bunny(f, 360, 1232, 0.85, t, mouth=0.0 if said(t, cues, 0) else mouth(t, cues), wave=1 if t > r else 0)
    return draw

S_SES = [
    Scene(["Möö! Möö!", "Bu ses kimin?", "İnek!"], guess_v("inek", "#E8553D"), [0.4, 2.4, 0.2], lead=0.3, tail=1.1, sfx=[(2, "ding")], name="s_inek"),
    Scene(["Vak vak! Vak vak!", "Peki bu kim?", "Ördek!"], guess_v("ordek", "#2E9BFF"), [0.4, 2.4, 0.2], lead=0.4, tail=1.1, sfx=[(2, "ding")], name="s_ordek"),
    Scene(["Meee! Meee!", "Ya bu kim?", "Koyun! Aferin sana!"], guess_v("koyun", "#8B5CF6"), [0.4, 2.4, 0.2], lead=0.4, tail=1.1, sfx=[(2, "ding")], name="s_koyun"),
]

# ================= kapaklar =================
def cover_farm(f):
    c = f.c; farm(f, 1.0)
    cow(c, 265, 690, 1.38, 1.0, 0.5); sheep(c, 575, 690, 1.3, 1.0, 0.0); duck(c, 845, 695, 1.1, 1.0, 0.4); rooster(c, 1150, 690, 1.18, 1.0, 0.5)

def cover_veh(f):
    c = f.c; road_bg(f, 1.0, speed=0)
    plane(c, 1050, 310, 0.72, 1.0); bus(c, 900, 665, 1.05, 1.0, 0); car(c, 360, 665, 1.15, 1.0, spin=0)
    bunny(f, 120, 520, 0.75, 1.0, wave=1, mouth=0.5, look=10)

COVERS = {"20261224_u4_ciftlik": cover_farm, "20261224_u5_tasitlar": cover_veh}

EPISODES = [
    ("20261224_u4_ciftlik", FARM, 1280, 720, 20261224 + 31),
    ("20261224_u5_tasitlar", VEH, 1280, 720, 20261224 + 42),
    ("20261224_s8_kedi", S_KEDI, 720, 1280, 20261224 + 53),
    ("20261224_s9_mavis", S_MAVIS, 720, 1280, 20261224 + 64),
    ("20261224_s10_ses", S_SES, 720, 1280, 20261224 + 75),
]
