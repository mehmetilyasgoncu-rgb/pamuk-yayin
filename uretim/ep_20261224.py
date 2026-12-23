import sys; sys.path.insert(0, '/home/claude/scripts')
import kit
from kit import *

# Konusmasiz uyku muzigi videosu (ses modeli gerekmez): yavas, sakin muzik; Pamuk ve Maviş geceye veda eder.
kit.MUSIC_BPM = 54
kit.MUSIC_MEL = 0.62

W_, H_ = 1280, 720

def fade(f, t, dur, k=1.2):
    a = max(1 - t / k, 1 - (dur - t) / k, 0)
    if a > 0:
        f.c.rectangle(0, 0, f.W, f.H); col(f.c, "#05061A", clamp(a)); f.c.fill()

def night_sky(f, t, seed=5, n=80, top="#0E1245", bot="#3B2A78", y1=None):
    c = f.c
    vgrad(f, [(0, top), (1, bot)], 0, y1)
    r = random.Random(seed)
    for i in range(n):
        x, y = r.random() * f.W, r.random() * f.H * 0.62
        sz = 3 + 4.5 * (0.5 + 0.5 * math.sin(t * 1.3 + i * 2.1))
        if r.random() < 0.18:
            star(c, x, y, sz * 1.5, "#FFF1B8", t * 0.3)
        else:
            ell(c, x, y, sz * 0.5, sz * 0.5, "#FFFFFF", 0.55 + 0.35 * math.sin(t + i))

def moon(c, x, y, r=90, a=1.0):
    ell(c, x, y, r * 2.1, r * 2.1, "#FFF3C2", 0.07 * a)
    ell(c, x, y, r * 1.5, r * 1.5, "#FFF3C2", 0.12 * a)
    ell(c, x, y, r, r, "#FFF3C2", a)
    for dx, dy, rr in ((-0.3, -0.22, 0.17), (0.32, 0.22, 0.13), (-0.06, 0.42, 0.1), (0.1, -0.4, 0.08)):
        ell(c, x + dx * r, y + dy * r, rr * r, rr * r, "#E6D79A", 0.7 * a)

def fireflies(f, t, n=14, seed=9, y0=330, y1=620):
    r = random.Random(seed)
    for i in range(n):
        bx, by = r.random() * f.W, y0 + r.random() * (y1 - y0)
        x = bx + math.sin(t * 0.5 + i * 1.7) * 60
        y = by + math.sin(t * 0.7 + i * 2.3) * 30
        g = 0.5 + 0.5 * math.sin(t * 1.4 + i * 1.3)
        ell(f.c, x, y, 16, 16, "#FFF27A", 0.12 * g)
        ell(f.c, x, y, 7, 7, "#FFF27A", 0.35 + 0.6 * g)

def zzz(c, x, y, t, t0, size=60):
    for i in range(3):
        ph = (t - t0 - i * 0.9)
        if ph > 0:
            q = (ph % 3.0) / 3.0
            text(c, "Z", x + q * 40 + i * 30, y - q * 110 - i * 28, size * (0.7 + 0.3 * i), "#FFFFFF", "#6B7BD9", 5, a=clamp(1 - q) * clamp(ph * 2))

def title_card(c, t, t0, t1, l1, l2, x, y1_, y2_, s1=84, s2=52):
    if t < t0 or t > t1 + 1.2:
        return
    a = min(clamp((t - t0) / 1.2), clamp((t1 + 1.2 - t) / 1.2))
    text(c, l1, x, y1_, s1, "#FFE9A8", "#1B1F5E", 7, a=a)
    text(c, l2, x, y2_, s2, "#FFFFFF", "#1B1F5E", 5, a=a)

# ---------------- 1) Ay yükseliyor, Pamuk tepede ----------------
def a_ay(f, t, dur, cues):
    c = f.c
    night_sky(f, t, seed=5)
    mk = ease_io(seg(t, 1.0, 14.0))
    moon(c, 1010, lerp(640, 190, mk), 92)
    hill(f, 520, 16, 0.005, 1.0, "#1D2A63")
    hill(f, 590, 14, 0.008, 3.0, "#26397A")
    hill(f, 640, 10, 0.01, 0.5, "#2F4A8F")
    fireflies(f, t, 12, 9, 340, 640)
    for i, (fx, fy) in enumerate(((120, 680), (240, 700), (900, 690), (1120, 700))):
        flower(c, fx, fy, 1.1, ("#C9A7FF", "#FFB6D5", "#FFE08A", "#9CD0FF")[i], t)
    look = 10 * math.sin(t * 0.35)
    bunny(f, 380, 660, 1.35, t, look=look, happy=True, closed=(18 < t < 21.5 or t > 30))
    title_card(c, t, 1.5, 7.5, "Pamuk ve Maviş", "Uyku Müziği", 470, 110, 185)
    fade(f, t, dur)

# ---------------- 2) Yıldızlar ve kayan yıldız ----------------
def a_yildiz(f, t, dur, cues):
    c = f.c
    night_sky(f, t, seed=21, n=110, top="#0A0F3A", bot="#2B2670")
    # nazik bulutlar
    for i in range(3):
        x = (i * 520 + t * 8) % 1700 - 200
        cloud_c(c, x, 150 + i * 90, 1.2 - i * 0.12, "#8D8FE0", 0.28)
    # kayan yıldızlar
    for k, t0 in enumerate((6.0, 17.5, 29.0)):
        p = seg(t, t0, t0 + 1.6)
        if 0 < p < 1:
            x0, y0 = 150 + k * 330, 70 + k * 40
            x, y = x0 + p * 480, y0 + p * 250
            for j in range(10):
                q = max(0, p - j * 0.035)
                ell(c, x0 + q * 480, y0 + q * 250, 11 - j, 11 - j, "#FFF3C2", 0.5 * (1 - j / 10))
            star(c, x, y, 20, "#FFF3C2", p * 6)
    hill(f, 560, 14, 0.006, 2.0, "#1D2A63")
    hill(f, 640, 12, 0.009, 4.0, "#26397A")
    fireflies(f, t, 10, 31, 360, 640)
    look = 14 * math.sin(t * 0.5)
    yawn = 1.0 if 33.0 < t < 34.8 else 0
    bunny(f, 640, 690, 1.3, t, look=look, mouth=yawn, closed=(yawn > 0 or t > 36))
    if t > 36.5:
        zzz(c, 700, 480, t, 36.5, 56)
    fade(f, t, dur)

# ---------------- 3) Maviş ve deniz arkadaşları ----------------
def a_deniz(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#1B4F9C"), (0.5, "#12337A"), (1, "#0A1C52")])
    # ay ışığı hüzmeleri
    for i in range(4):
        x0 = 220 + i * 280 + math.sin(t * 0.3 + i) * 40
        poly(c, [(x0, 0), (x0 + 80, 0), (x0 + 250 + math.sin(t * 0.4 + i) * 30, f.H), (x0 + 40, f.H)], "#FFF3C2", 0.05)
    hill(f, f.H * 0.9, 12, 0.007, 1.0, "#6E6AAE")
    for i, sx in enumerate((80, 210, 330, 960, 1100, 1210, 620)):
        col(c, ("#2BA37A", "#3DBE8B", "#1E8F78")[i % 3]); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        h = 100 + (i % 3) * 45
        c.new_path(); c.move_to(sx, f.H * 0.93)
        for k in range(1, 6):
            c.line_to(sx + math.sin(t * 0.9 + i + k * 0.8) * 12 * k / 3, f.H * 0.93 - h * k / 5)
        c.stroke()
    # deniz yıldızı ve kabuk
    star(c, 460, 665, 34, "#FF8FA3", 0.4, "#E0607A", 3)
    ell(c, 820, 668, 30, 22, "#FFD9A8", 1, "#E0B27A", 3)
    bubbles(f, t, 16, 11)
    # küçük arkadaşlar
    for i, (cx, cy, cc) in enumerate(((200, 300, "#FFB86B"), (270, 430, "#A78BFA"), (150, 500, "#FF8FA3"))):
        fish(f, cx + math.sin(t * 0.5 + i) * 20, cy + math.sin(t * 0.7 + i * 2) * 14, 0.5, cc, t * 0.6 + i)
    # Maviş yavaşça yüzer
    mx = 800 + math.sin(t * 0.35) * 150
    my = 330 + math.sin(t * 0.6) * 40
    sl = t > dur - 14
    fish(f, mx, my, 1.6, "#2F8CFF", t * (0.5 if not sl else 0.25), flip=math.cos(t * 0.35) < 0)
    if sl:
        c.save(); c.translate(mx, my); c.scale(-1.6 if math.cos(t * 0.35) < 0 else 1.6, 1.6)
        ell(c, 34, -12, 17, 17, "#2F8CFF")
        col(c, "#1B2A5A"); c.set_line_width(4); c.arc(36, -12, 9, 0.25, math.pi - 0.25); c.stroke()
        c.restore()
        zzz(c, mx + 40, my - 80, t, dur - 14, 52)
    fade(f, t, dur)

# ---------------- 4) Yatak odası, iyi geceler ----------------
def a_oda(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#2A2466"), (1, "#4A3A86")])
    # pencere (sol üst)
    rrect(c, 80, 80, 300, 220, 22, "#0F1550", 1, "#A68A5B", 10)
    for i in range(12):
        r = random.Random(i + 3)
        sz = 3 + 3 * (0.5 + 0.5 * math.sin(t * 1.2 + i))
        ell(c, 105 + r.random() * 250, 105 + r.random() * 170, sz, sz, "#FFFFFF", 0.8)
    moon(c, 305, 165, 34)
    c.set_source_rgba(0.65, 0.54, 0.36, 1); c.set_line_width(7); c.move_to(230, 80); c.line_to(230, 300); c.move_to(80, 190); c.line_to(380, 190); c.stroke()
    # zemin
    rrect(c, 0, 575, f.W, 145, 0, "#3B2E6E")
    # gece lambası (nazik parıltı)
    glow = 0.5 + 0.5 * math.sin(t * 0.6)
    ell(c, 1110, 330, 150 + 12 * glow, 150 + 12 * glow, "#FFD27A", 0.10 + 0.04 * glow)
    ell(c, 1110, 330, 80, 80, "#FFD27A", 0.2)
    rrect(c, 1070, 270, 80, 100, 18, "#FFE29A", 1, "#E0B35A", 4)
    rrect(c, 1088, 370, 44, 112, 8, "#B88A55")
    # komodin ve Maviş'in fanusu
    rrect(c, 1030, 480, 210, 190, 14, "#8A5A30", 1, "#5B3A1C", 4)
    ell(c, 1187, 436, 50, 46, "#BFE3FF", 0.35, "#DDEEFF", 4)
    ell(c, 1187, 450, 44, 34, "#2F6FD0", 0.35)
    fish(f, 1187 + math.sin(t * 0.6) * 4, 438, 0.36, "#2F8CFF", t * 0.3)
    for i in range(3):
        q = ((t * 0.5 + i * 0.33) % 1.0)
        ell(c, 1200 + math.sin(t + i) * 6, 430 - q * 70, 4 + i, 4 + i, "#FFFFFF", 0.4 * (1 - q), "#FFFFFF", 1)
    # yatak
    rrect(c, 330, 480, 650, 190, 28, "#9C6B3E", 1, "#6B4423", 5)
    rrect(c, 330, 380, 60, 290, 22, "#8A5A30", 1, "#6B4423", 5)
    rrect(c, 410, 425, 240, 95, 40, "#FFFFFF", 1, "#D9DDF0", 3)
    breath = math.sin(t * 0.9) * 4
    bunny(f, 530, 540 + breath, 1.0, t, closed=True, happy=True)
    rrect(c, 340, 485, 630, 175, 32, "#7FB5FF", 1, "#4C86D9", 5)
    for i in range(6):
        rrect(c, 385 + i * 95, 485, 38, 175, 6, "#FFFFFF", 0.18)
    zzz(c, 680, 380, t, 2.0, 62)
    # kapanış yazısı
    title_card(c, t, 24.0, dur - 2.5, "İyi geceler", "Tatlı rüyalar", 640, 90, 150, 86, 52)
    fade(f, t, dur, 1.5)

SC = [
    Scene([], a_ay, lead=0, tail=0, min_dur=36.0, name="ay"),
    Scene([], a_yildiz, lead=0, tail=0, min_dur=42.0, name="yildiz"),
    Scene([], a_deniz, lead=0, tail=0, min_dur=40.0, name="deniz"),
    Scene([], a_oda, lead=0, tail=0, min_dur=42.0, name="oda"),
]

EPISODES = [
    ("20261224_u1_uyku", SC, 1280, 720, 20261224 + 1),
]

# ---- kapak resmi (kapak.py COVERS ile çağırır) ----
def cover_uyku(f):
    c = f.c
    night_sky(f, 3.0, seed=5, n=90)
    moon(c, 1000, 440, 120)
    hill(f, 560, 16, 0.005, 1.0, "#1D2A63")
    hill(f, 625, 14, 0.008, 3.0, "#26397A")
    fireflies(f, 3.0, 12, 9, 380, 650)
    for i, (fx, fy) in enumerate(((120, 690), (700, 700), (860, 695), (1180, 700))):
        flower(c, fx, fy, 1.2, ("#C9A7FF", "#FFB6D5", "#FFE08A", "#9CD0FF")[i], 3.0)
    bunny(f, 420, 700, 1.4, 1.0, closed=True, happy=True)
    zzz(c, 560, 400, 7.0, 2.0, 70)

COVERS = {"20261224_u1_uyku": cover_uyku}
