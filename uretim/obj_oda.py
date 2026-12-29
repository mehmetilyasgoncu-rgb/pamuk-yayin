"""29 Aralik - Evimizin Odalari: kesit ev (2 kat, 4 oda), mobilyalar, merdiven, dis cephe, esyalar.
Baska dosyalari degistirmez; ortak/sinema/kit uzerine kurulur."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from ortak import *

# ------------------------------------------------------------------ geometri (dunya koordinati, ev 1140x580)
BASE = {"low": 646, "up": 376}        # mobilya tabani
FEET = {"low": 660, "up": 390}        # karakter ayagi
ROOMS = {                              # x0, y0, x1, y1, kat
    "mutfak": (90, 420, 534, 670, "low"),
    "salon": (746, 420, 1190, 670, "low"),
    "banyo": (746, 130, 1190, 400, "up"),
    "yatak": (90, 130, 534, 400, "up"),
}
ORDER = ["mutfak", "salon", "banyo", "yatak"]
WALL = {"mutfak": ("#FFF3CF", "#FFE6A8"), "salon": ("#EFE5FF", "#DCCBFF"), "banyo": ("#DDF8F4", "#BDEEE8"), "yatak": ("#FFE8EE", "#FFD3DF")}
FLOORC = {"mutfak": ("#D9A66B", "#BF8A50"), "salon": ("#C99A6A", "#AE7E50"), "banyo": ("#BFE3EA", "#9ACBD8"), "yatak": ("#E5B98A", "#CC9A6A")}
RCOL = {"mutfak": "#F2A93B", "salon": "#8F6BE0", "banyo": "#2BB5C9", "yatak": "#F06A93"}
# kamera: (odak x, odak y, yakinlastirma)
CAM = {"genel": (640, 360, 1.0), "mutfak": (320, 540, 2.0), "salon": (960, 540, 2.0), "banyo": (960, 270, 2.0),
       "yatak": (320, 270, 2.0), "hol_alt": (640, 540, 1.7), "hol_ust": (640, 300, 1.7)}
STEP_N = 7
def step_y(i): return 670 - (i + 1) * 270.0 / STEP_N      # i. basamak yuzeyi
def step_x(i): return 556 + i * 22.0

def stair_pos(u):
    """u: 0..1 -> merdivende ayak konumu (x, y); basamak basamak"""
    u = clamp(u); f = u * STEP_N
    i = min(STEP_N - 1, int(f)); k = f - i
    x = step_x(i) + 11 + (22 * k if i < STEP_N - 1 else 0)
    y0 = step_y(i - 1) if i > 0 else 670.0
    y = lerp(y0, step_y(i), ease_io(min(1.0, k * 2.0))) - 6
    return x, y

def shade(c, x, y, w, h, a=0.15, up=True):
    """ust/alt golge (alfa gradyan)"""
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, 0.05, 0.02, 0.15, a if up else 0); g.add_color_stop_rgba(1, 0.05, 0.02, 0.15, 0 if up else a)
    c.save(); c.set_source(g); c.rectangle(x, y, w, h); c.fill(); c.restore()

def glow(c, x, y, rx, ry, color="#FFF3A0", a=0.5):
    r_, g_, b_ = rgb(color)
    c.save(); c.translate(x, y); c.scale(max(rx, 1), max(ry, 1))
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, r_, g_, b_, a); g.add_color_stop_rgba(1, r_, g_, b_, 0)
    c.set_source(g); c.new_sub_path(); c.arc(0, 0, 1, 0, 6.2832); c.fill(); c.restore()

def sayi_balon(c, n, x, y, r=34, color="#E0457B", k=1.0):
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 0, 0, r, r, color, 1, "#FFFFFF", 6); text(c, str(n), 0, r * 0.38, r * 1.2, "#FFFFFF", "#00000030", 3)
    c.restore()

def tik(c, x, y, r=20, k=1.0):
    """yesil onay isareti"""
    if k <= 0.03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    ell(c, 0, 0, r, r, "#2EC27E", 1, "#FFFFFF", 4)
    col(c, "#FFFFFF"); c.set_line_width(r * 0.28); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(-r * 0.45, 0); c.line_to(-r * 0.1, r * 0.38); c.line_to(r * 0.5, -r * 0.38); c.stroke()
    c.restore()

# ------------------------------------------------------------------ gokyuzu ve bahce (ekran uzayi)
def sky_garden(c, t, gy=690.0, aksam=False):
    if aksam:
        lin(c, 0, 0, 0, gy, [(0, "#4F5FBF"), (0.5, "#FF9F8A"), (1, "#FFE3B0")]); c.rectangle(0, 0, W, H); c.fill()
        glow(c, 640, gy - 60, 520, 300, "#FFD27A", 0.75)
        ball(c, 640, gy - 70, 70, 70, "#FFB347", "#FFE3A0", "#FF8A3C")
        for q in range(14): twinkle(c, t, 60 + q * 92 + 20 * math.sin(q * 3.1), 40 + (q * 53) % 150, 8, "#FFF6C4", q)
        for i, (cy_, s_, v_) in enumerate(((84, 0.9, 7), (170, 0.6, 5), (60, 0.7, 6))):
            kit.cloud(c, (i * 430 + 120 + t * v_) % (W + 340) - 170, cy_, s_, 0.55)
    else:
        lin(c, 0, 0, 0, gy, [(0, "#A5DAFF"), (0.7, "#E6F5FF"), (1, "#FFF4E0")]); c.rectangle(0, 0, W, H); c.fill()
        sx, sy = 1110, 96
        glow(c, sx, sy, 190, 190, "#FFF2A8", 0.7)
        for i in range(10):
            c.save(); c.translate(sx, sy); c.rotate(t * 0.2 + i * math.pi / 5)
            rrect(c, 58, -5, 28 + 6 * math.sin(t * 3 + i), 10, 5, "#FFE27A"); c.restore()
        ball(c, sx, sy, 48, 48, "#FFD43B", "#FFF7B8", "#FFB224")
        for i, (cy_, s_, v_) in enumerate(((84, 0.9, 7), (170, 0.6, 5), (60, 0.7, 6))):
            kit.cloud(c, (i * 430 + 120 + t * v_) % (W + 340) - 170, cy_, s_, 0.92)
    # uzak tepeler + cim
    for base, amp, fr, ph, c1, c2 in ((gy - 50, 24, 0.006, 0.8, "#CFEFC9" if not aksam else "#9FB88F", "#B6E4B0" if not aksam else "#7E9E78"), (gy - 20, 16, 0.009, 2.3, "#A7E08C" if not aksam else "#6FA86A", "#8BD071" if not aksam else "#4E8C52")):
        c.new_path(); c.move_to(-10, H + 10)
        for xx in range(-10, W + 30, 14):
            c.line_to(xx, base + amp * math.sin(xx * fr + ph))
        c.line_to(W + 10, H + 10); c.close_path(); lin(c, 0, base - amp, 0, H, [(0, c1), (1, c2)]); c.fill()
    lin(c, 0, gy - 6, 0, H, [(0, "#8FD974" if not aksam else "#5FA85F"), (1, "#5DBB58" if not aksam else "#3E8A4A")]); c.rectangle(0, gy - 6, W, H - gy + 10); c.fill()

def bahce_on(c, t, gy=690.0, hs=1.0):
    """cephe onunde cicekler ve cali"""
    for i, (xx, cc) in enumerate(((40, "#FF6B8B"), (110, "#FFFFFF"), (1170, "#FFD93B"), (1240, "#C084FC"))):
        flowers(c, t, [(xx, gy + 22 + (i % 2) * 8, cc)], 0.9)

# ------------------------------------------------------------------ oda arka planlari
def _pencere(c, x, y, w, h, night=0.0, perde="#FFB3C7", t=0.0):
    rrect(c, x - 8, y - 8, w + 16, h + 16, 12, "#FFFFFF", 1, "#CDB9A0", 4)
    top = mixc("#8FD3FF", "#1B2A68", night); bot = mixc("#E6F6FF", "#3E4C9A", night)
    lin(c, 0, y, 0, y + h, [(0, top), (1, bot)]); c.rectangle(x, y, w, h); c.fill()
    if night < 0.5:
        ell(c, x + w * 0.3, y + h * 0.4, w * 0.16, h * 0.11, "#FFFFFF", 0.9); ell(c, x + w * 0.45, y + h * 0.45, w * 0.12, h * 0.09, "#FFFFFF", 0.9)
    else:
        ball(c, x + w * 0.7, y + h * 0.3, w * 0.16, w * 0.16, "#FFF6C4", "#FFFFFF", "#F0DC8A")
        for k, (px, py) in enumerate(((0.2, 0.25), (0.4, 0.6), (0.78, 0.7), (0.15, 0.7))):
            twinkle(c, t, x + w * px, y + h * py, 7, "#FFF3A0", k)
    col(c, "#FFFFFF"); c.set_line_width(6); c.new_path(); c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.move_to(x, y + h / 2); c.line_to(x + w, y + h / 2); c.stroke()
    for sx in (0, 1):
        px0 = x - 6 if sx == 0 else x + w - w * 0.22 + 6
        c.new_path(); c.move_to(px0, y - 6); c.line_to(px0 + w * 0.22, y - 6); c.curve_to(px0 + w * 0.22, y + h * 0.4, px0 + w * 0.12, y + h * 0.8, px0 + w * 0.2 * (1 if sx == 0 else 1), y + h + 6)
        c.line_to(px0, y + h + 6); c.close_path(); col(c, perde, 0.95); c.fill()

def room_bg(c, key, t, st):
    x0, y0, x1, y1, lv = ROOMS[key]
    w0, w1 = WALL[key]
    lin(c, 0, y0, 0, y1, [(0, w0), (1, w1)]); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    rng = random.Random({'mutfak': 11, 'salon': 12, 'banyo': 13, 'yatak': 14}[key])
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    if key == "mutfak":
        for i in range(34):
            ell(c, x0 + rng.random() * (x1 - x0), y0 + 10 + rng.random() * 150, 5, 5, "#FFD27A", 0.6)
        for r_ in range(4):
            for q in range(int((x1 - x0) / 36) + 1):
                if (r_ + q) % 2 == 0: c.rectangle(x0 + q * 36, y1 - 152 + r_ * 30, 36, 30)
        col(c, "#FFFFFF", 0.35); c.fill()
    elif key == "salon":
        for q in range(0, int(x1 - x0), 44):
            rrect(c, x0 + q, y0, 22, y1 - y0, 0, "#FFFFFF", 0.22)
    elif key == "banyo":
        col(c, "#FFFFFF", 0.55); c.set_line_width(3)
        for yy in range(int(y1 - 200), int(y1), 36):
            c.new_path(); c.move_to(x0, yy); c.line_to(x1, yy); c.stroke()
        for xx in range(int(x0), int(x1), 36):
            c.new_path(); c.move_to(xx, y1 - 200); c.line_to(xx, y1); c.stroke()
        for i in range(8):
            ell(c, x0 + 30 + rng.random() * (x1 - x0 - 60), y0 + 20 + rng.random() * 80, 7, 7, "#FFFFFF", 0.5)
    elif key == "yatak":
        for i in range(16):
            xx, yy = x0 + 20 + rng.random() * (x1 - x0 - 40), y0 + 14 + rng.random() * 120
            poly(c, kit.star_pts(xx, yy, 7 + rng.random() * 4, rng.random() * 3, 5, 0.5), "#FFC4D4", 0.9)
        for i in range(8):
            ell(c, x0 + rng.random() * (x1 - x0), y0 + 150 + rng.random() * 70, 4, 4, "#FFFFFF", 0.6)
    c.restore()
    # zemin seridi
    lin(c, 0, y1 - 34, 0, y1, [(0, FLOORC[key][0]), (1, FLOORC[key][1])]); c.rectangle(x0, y1 - 34, x1 - x0, 34); c.fill()
    col(c, "#00000016"); c.set_line_width(2)
    for xx in range(int(x0) + 20, int(x1), 62):
        c.new_path(); c.move_to(xx, y1 - 34); c.line_to(xx - 16, y1); c.stroke()
    rrect(c, x0, y1 - 40, x1 - x0, 8, 3, "#FFFFFF", 0.92)
    # tavan golgesi
    shade(c, x0, y0, x1 - x0, 26, 0.16)

def hol_bg(c, t, st):
    for (y0, y1, lv) in ((130, 400, "up"), (420, 670, "low")):
        lin(c, 0, y0, 0, y1, [(0, "#FFF6E0"), (1, "#FFE9BF")]); c.rectangle(546, y0, 188, y1 - y0); c.fill()
        col(c, "#FFFFFF", 0.4)
        for q in range(0, 188, 38): c.rectangle(546 + q, y0, 19, y1 - y0)
        c.fill()
        lin(c, 0, y1 - 34, 0, y1, [(0, "#CFA070"), (1, "#B58352")]); c.rectangle(546, y1 - 34, 188, 34); c.fill()
        rrect(c, 546, y1 - 40, 188, 8, 3, "#FFFFFF", 0.92)
        shade(c, 546, y0, 188, 26, 0.16)
    # alt hol: kapi paspasi, askilik, sarkit lamba
    rrect(c, 580, 650, 100, 14, 6, "#E85D75", 1, "#B83E56", 3)
    for q in range(3): ell(c, 600 + q * 30, 657, 6, 3, "#FFE2E8", 0.7)
    # ust hol: sarkit lamba
    col(c, "#8A6A4A"); c.set_line_width(4); c.new_path(); c.move_to(640, 130); c.line_to(640, 170); c.stroke()
    poly(c, [(612, 196), (668, 196), (656, 170), (624, 170)], "#FFC24D", 1, "#C98A22", 3)
    glow(c, 640, 206, 76, 50, "#FFF3A0", 0.55)

def merdiven(c, t, st):
    for i in range(STEP_N):
        x = step_x(i); y = step_y(i)
        rrect(c, x, y, 734 - x, 670 - y, 0, "#C48A58" if i % 2 else "#D49A66")
        rrect(c, x, y, 734 - x, 9, 3, "#F2C890")
        col(c, "#00000018"); c.rectangle(x, y + 9, 734 - x, 14); c.fill()
    # tirabzan
    col(c, "#8A5A32"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(556, 614); c.line_to(676, 404); c.stroke()
    for q in range(5):
        u = q / 4.0
        xx, yy = lerp(560, 672, u), lerp(607, 411, u)
        col(c, "#A8744A"); c.set_line_width(5); c.new_path(); c.move_to(xx, yy); c.line_to(xx, 670 - (xx - 556) * 270.0 / 154 - 4); c.stroke()

def yapi(c, t, st):
    """ev iskeleti: dis duvarlar, doseme, kapilar, merdiven bosluk koprusu"""
    rrect(c, 70, 110, 1140, 580, 16, "#F2CFA6", 1, "#B88553", 6)
    for key in ORDER: room_bg(c, key, t, st)
    hol_bg(c, t, st)
    # ic duvarlar
    for xx in (534, 734):
        rrect(c, xx, 130, 12, 540, 0, "#E9C79A")
    # kapi bosluklari
    for (xx, y0, y1, ck) in ((534, 470, 670, "low"), (734, 470, 670, "low"), (534, 200, 400, "up"), (734, 200, 400, "up")):
        hall = (546 if xx == 534 else 734)
        lin(c, 0, y0, 0, y1, [(0, "#FFF6E0"), (1, "#FFE9BF")]); c.rectangle(xx, y0, 12, y1 - y0 - 34); c.fill()
        lin(c, 0, y1 - 34, 0, y1, [(0, "#CFA070"), (1, "#B58352")]); c.rectangle(xx, y1 - 34, 12, 34); c.fill()
        col(c, "#A8744A"); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.new_path(); c.move_to(xx - 6, y1); c.line_to(xx - 6, y0 - 2); c.line_to(xx + 18, y0 - 2); c.line_to(xx + 18, y1); c.stroke()
    merdiven(c, t, st)
    # doseme levhalari
    slab = "#C98B5B"; dark = "#9C6238"
    for (xa, xb) in ((70, 548), (676, 1210)):
        rrect(c, xa, 400, xb - xa, 20, 0, slab); rrect(c, xa, 413, xb - xa, 7, 0, dark)
    rrect(c, 548, 398, 128, 9, 3, "#B8774A")                                          # kopru tahtasi
    col(c, "#8A5A32"); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(552, 340); c.line_to(672, 340); c.stroke()
    for q in range(5):
        xx = 552 + q * 30; c.new_path(); c.move_to(xx, 340); c.line_to(xx, 398); c.stroke()
    rrect(c, 70, 670, 1140, 20, 0, "#9C6238"); rrect(c, 70, 110, 1140, 20, 0, slab)
    rrect(c, 70, 124, 1140, 6, 0, dark)

def cephe(c, t, k, isik=0.0):
    """on duvar (k=1 kapali, 0 acik)"""
    if k < 0.02: return
    c.save()
    rrect(c, 70, 110, 1140, 580, 16, "#FFE2BC", k, "#B88553", 6)
    col(c, "#EBC79A", 0.7 * k); c.set_line_width(3)
    for yy in range(130, 690, 26):
        c.new_path(); c.move_to(80, yy); c.line_to(1200, yy); c.stroke()
    c.restore()
    # pencereler
    for (cx_, cy_) in ((312, 270), (968, 270), (312, 545), (968, 545)):
        rrect(c, cx_ - 70, cy_ - 62, 140, 124, 20, "#FFFFFF", k, "#CDB9A0", 5)
        c.save(); c.rectangle(cx_ - 60, cy_ - 52, 120, 104); c.clip()
        lin(c, 0, cy_ - 52, 0, cy_ + 52, [(0, mixc("#8FD3FF", "#FFE9A0", isik)), (1, mixc("#E6F6FF", "#FFC85A", isik))]); c.paint_with_alpha(k)
        if isik < 0.5: ell(c, cx_ - 20, cy_ - 22, 20, 10, "#FFFFFF", 0.9 * k)
        c.restore()
        if isik > 0.05: glow(c, cx_, cy_, 120, 100, "#FFD27A", 0.45 * isik * k)
        col(c, "#FFFFFF", k); c.set_line_width(6); c.new_path(); c.move_to(cx_, cy_ - 52); c.line_to(cx_, cy_ + 52); c.move_to(cx_ - 60, cy_); c.line_to(cx_ + 60, cy_); c.stroke()
        for sx in (-1, 1):
            rrect(c, cx_ + sx * 74 - 12, cy_ - 62, 24, 124, 8, "#E85D75", k, "#B83E56", 3)
        rrect(c, cx_ - 66, cy_ + 66, 132, 26, 8, "#B8774A", k, "#8A5A32", 3)
        for q in range(5):
            ell(c, cx_ - 48 + q * 24, cy_ + 64, 9, 9, ("#FF6B8B", "#FFD93B", "#FFFFFF", "#C084FC", "#FF9F43")[q] , k)
    # kapi
    rrect(c, 586, 530, 108, 160, 40, "#E85D75", k, "#B83E56", 5)
    rrect(c, 600, 548, 80, 70, 30, "#FFB3C2", 0.6 * k)
    ell(c, 668, 620, 7, 7, "#FFD93B", k)
    rrect(c, 592, 668, 96, 14, 6, "#8A5A32", k)
    rrect(c, 604, 478, 72, 34, 12, "#FFFFFF", k, "#CDB9A0", 3)
    if k > 0.5: text(c, "EV", 640, 504, 26, "#E85D75", a=k)

def cati(c, t):
    # baca
    c.save(); c.translate(0, 0)
    rrect(c, 1040, 30, 60, 90, 6, "#C26A4A", 1, "#8A3F2A", 4); rrect(c, 1032, 22, 76, 16, 6, "#8A3F2A")
    for i in range(3):
        u = (t * 0.35 + i / 3) % 1
        ell(c, 1070 + 20 * math.sin(u * 5 + i) + 10 * u, 16 - 80 * u, 12 + 14 * u, 10 + 10 * u, "#FFFFFF", 0.65 * (1 - u))
    c.restore()
    c.new_path(); c.move_to(30, 126); c.line_to(640, 6); c.line_to(1250, 126); c.close_path()
    lin(c, 0, 6, 0, 126, [(0, "#3CBAAE"), (1, "#1F8F86")]); c.fill_preserve(); col(c, "#14665F"); c.set_line_width(6); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.save(); c.new_path(); c.move_to(30, 126); c.line_to(640, 6); c.line_to(1250, 126); c.close_path(); c.clip()
    col(c, "#FFFFFF", 0.22); c.set_line_width(3)
    for r_ in range(5):
        yy = 126 - r_ * 22
        for q in range(-1, 26):
            xx = 30 + q * 52 + (26 if r_ % 2 else 0)
            c.new_path(); c.arc(xx, yy - 6, 26, 0.15, math.pi - 0.15); c.stroke()
    c.restore()
    ell(c, 640, 70, 26, 26, "#FFFFFF", 1, "#14665F", 5); ell(c, 640, 70, 16, 16, "#9FE3F5")
    rrect(c, 20, 118, 1240, 12, 6, "#14665F")

# ------------------------------------------------------------------ MUTFAK
def sutkutu(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -15, -52, 30, 52, 4, "#FFFFFF", 1, "#7FB4F0", 3)
    poly(c, [(-15, -52), (15, -52), (8, -64), (-8, -64)], "#BFE0FF", 1, "#7FB4F0", 3)
    ell(c, 0, -26, 8, 10, "#4DA3FF"); poly(c, [(0, -44), (-6, -30), (6, -30)], "#4DA3FF")
    c.restore()

def buzdolabi(c, x, b, k=0.0, t=0.0):
    w, h = 96, 204; top = b - h
    shadow(c, x + w / 2, b + 6, 62, 0.2)
    rrect(c, x, top, w, h, 16, "#DCEEFB", 1, "#86AECB", 4)
    if k > 0.02:
        rrect(c, x + 6, top + 6, w - 12, h - 12, 10, "#F6FCFF")
        for yy in (top + 80, top + 136):
            rrect(c, x + 6, yy, w - 12, 6, 2, "#BFD9EC")
        sutkutu(c, x + 28, top + 80, 0.75)
        kit.apple(c, x + 62, top + 62, 0.27)
        kit.carrot(c, x + 52, top + 124, 0.22, 1.35)
        kit.apple(c, x + 30, top + 118, 0.2, "#7FC24A")
        rrect(c, x + 16, top + 178, 64, 20, 8, "#FFE08A", 1, "#E0B040", 2)
    dw = w * (1 - 0.88 * clamp(k))
    rrect(c, x, top, dw, h, 14, "#EEF7FF", 1, "#86AECB", 4)
    if k < 0.5:
        rrect(c, x + 8, top + 70, dw - 16, 5, 2, "#B9D3E6")
        rrect(c, x + dw - 20, top + 24, 8, 34, 4, "#9AA9C2"); rrect(c, x + dw - 20, top + 90, 8, 56, 4, "#9AA9C2")
        kit.heart(c, x + 30, top + 44, 0.28, "#FF6B8B"); ell(c, x + 50, top + 120, 9, 9, "#FFD93B"); ell(c, x + 34, top + 140, 8, 8, "#2E9BFF")

def tencere(c, x, y, s=1.0, lid=0.0, t=0.0, buhar=0.0):
    """(x,y)= tencerenin tabani ortasi; ~78x52 (s=1)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1): rrect(c, sx * 40 - (6 if sx > 0 else 14), -34, 20, 9, 4, "#9A2F3A")
    rrect(c, -36, -52, 72, 52, 12, "#F05A66", 1, "#B83E56", 3)
    rrect(c, -28, -44, 12, 34, 5, "#FFFFFF", 0.35)
    ly = -52 - 7 * lid - 3 * abs(math.sin(t * 17)) * buhar
    c.save(); c.translate(0, ly); c.rotate(0.05 * math.sin(t * 15) * buhar)
    ell(c, 0, 0, 40, 10, "#FF7A86", 1, "#B83E56", 3); ell(c, 0, -10, 10, 8, "#FFD93B", 1, "#C98A22", 2)
    c.restore()
    c.restore()
    for i in range(4):
        u = (t * 0.7 + i * 0.25) % 1
        if buhar > 0.05:
            ell(c, x + s * (10 * math.sin(u * 6 + i * 2)), y - 62 * s - 70 * u * s, (10 + 12 * u) * s, (8 + 9 * u) * s, "#FFFFFF", 0.7 * (1 - u) * buhar)

def tezgah_ocak(c, x, b, t=0.0, buhar=0.0, lid=0.0):
    w, h = 160, 100; top = b - h
    shadow(c, x + w / 2, b + 6, 94, 0.2)
    rrect(c, x, top, w, h, 10, "#FFD79A", 1, "#C99A5B", 4)
    rrect(c, x + 20, top + 38, w - 40, 54, 10, "#FFF3D6", 1, "#C99A5B", 3)
    rrect(c, x + 32, top + 48, w - 64, 32, 8, "#6E5A7A"); ell(c, x + 52, top + 56, 14, 5, "#FFFFFF", 0.35)
    rrect(c, x + 30, top + 28, w - 60, 7, 3, "#C99A5B")
    rrect(c, x - 6, top - 12, w + 12, 16, 8, "#6B5B7B", 1, "#473B57", 3)
    for bx in (x + 44, x + 112):
        ell(c, bx, top - 16, 30, 6, "#2F2740")
    for q, kx in enumerate((x + 40, x + 80, x + 120)):
        ell(c, kx, top + 14, 6, 6, "#FF6B6B", 1, "#B83E56", 2)
    tencere(c, x + 44, top - 14, 0.95, lid, t, buhar)
    c.save(); c.translate(x + 112, top - 14)
    rrect(c, -28, -26, 56, 26, 8, "#7FD4FF", 1, "#3C9FE8", 3); rrect(c, -20, -34, 40, 10, 5, "#BFE9FF"); c.restore()

def yuvarlak_masa(c, x, b, t=0.0, tabak=True):
    shadow(c, x, b + 4, 68, 0.2)
    rrect(c, x - 7, b - 80, 14, 80, 4, "#C99A5B"); ell(c, x, b - 2, 34, 8, "#C99A5B")
    ell(c, x, b - 84, 66, 16, "#FFB36B", 1, "#C97A3C", 4)
    if tabak:
        kit.plate(c, x - 12, b - 92, 0.22)
        kit.apple(c, x - 12, b - 106, 0.17)
        kit.juice_glass(c, x + 36, b - 90, 0.34, 1.0)

def sandalye(c, x, b):
    rrect(c, x, b - 100, 9, 56, 4, "#E8A04A", 1, "#B87A28", 2)
    rrect(c, x - 6, b - 52, 52, 12, 5, "#FFBF5E", 1, "#B87A28", 2)
    for lx in (x - 2, x + 34): rrect(c, lx, b - 42, 8, 42, 3, "#C98A28")

def saat(c, x, y, t=0.0):
    ell(c, x, y, 21, 21, "#FFFFFF", 1, "#C98A5A", 5)
    for q in range(12):
        a = q * math.pi / 6; ell(c, x + math.sin(a) * 16, y - math.cos(a) * 16, 1.8, 1.8, "#8A5A32")
    col(c, "#3A2E4F"); c.set_line_cap(cairo.LINE_CAP_ROUND)
    a = (t * 0.2) % 6.283; c.set_line_width(3); c.new_path(); c.move_to(x, y); c.line_to(x + math.sin(a) * 15, y - math.cos(a) * 15); c.stroke()
    a = (t * 0.017) % 6.283; c.set_line_width(4); c.new_path(); c.move_to(x, y); c.line_to(x + math.sin(a) * 9, y - math.cos(a) * 9); c.stroke()

def sarkit_lamba(c, x, y0, y1, color="#FFC24D"):
    col(c, "#8A6A4A"); c.set_line_width(4); c.new_path(); c.move_to(x, y0); c.line_to(x, y1 - 30); c.stroke()
    poly(c, [(x - 28, y1), (x + 28, y1), (x + 18, y1 - 28), (x - 18, y1 - 28)], color, 1, "#C98A22", 3)
    glow(c, x, y1 + 10, 80, 46, "#FFF3A0", 0.5)

def mutfak_esyalar(c, t, st):
    b = BASE["low"]
    _pencere(c, 400, 446, 92, 82, 0.0, "#FFD27A", t)
    saat(c, 296, 458, t)
    buzdolabi(c, 108, b, st.get("fridge", 0.0), t)
    tezgah_ocak(c, 218, b, t, st.get("buhar", 0.0), 1.0 if st.get("buhar", 0.0) > 0.1 else 0.0)
    sandalye(c, 386, b); yuvarlak_masa(c, 478, b, t, st.get("tabak", True))

# ------------------------------------------------------------------ SALON
def koltuk(c, x, b, cl="#FF8A7A"):
    w = 170; dk = mixc(cl, "#3A1F4A", 0.28); lt = mixc(cl, "#FFFFFF", 0.22)
    shadow(c, x + w / 2, b + 4, 110, 0.2)
    rrect(c, x + 8, b - 104, w - 16, 76, 26, lt, 1, dk, 4)
    rrect(c, x - 8, b - 82, 46, 80, 22, cl, 1, dk, 4); rrect(c, x + w - 38, b - 82, 46, 80, 22, cl, 1, dk, 4)
    rrect(c, x + 26, b - 56, 58, 38, 14, cl, 1, dk, 3); rrect(c, x + 86, b - 56, 58, 38, 14, cl, 1, dk, 3)
    for lx in (x + 6, x + w - 14): rrect(c, lx, b - 6, 8, 12, 3, "#7A4E24")
    c.save(); c.translate(x + 54, b - 84); c.rotate(-0.2); rrect(c, -22, -22, 44, 44, 12, "#FFD93B", 1, "#E0B030", 3)
    star(c, 0, 0, 9, "#FFFFFF"); c.restore()
    c.save(); c.translate(x + 128, b - 82); c.rotate(0.18); rrect(c, -20, -20, 40, 40, 12, "#5BD1C7", 1, "#34A89E", 3); c.restore()

KITAP_RENK = ["#FF6B6B", "#FFC928", "#2E9BFF", "#2EC27E", "#9B5DE5"]

def kitaplik(c, x, b, t=0.0, lift=None, glowk=None):
    w, h = 126, 220; top = b - h
    shadow(c, x + w / 2, b + 4, 74, 0.2)
    rrect(c, x, top, w, h, 10, "#B87A48", 1, "#7A4E24", 4)
    rrect(c, x + 9, top + 9, w - 18, h - 18, 6, "#8A5A32")
    sh = (h - 18) / 3.0
    for q in range(1, 3):
        rrect(c, x + 6, top + 9 + q * sh - 4, w - 12, 8, 3, "#B87A48")
    ybook = top + 9 + 2 * sh - 4
    # ust raf: top + kucuk bitki
    yt = top + 9 + sh - 4
    ball(c, x + 34, yt - 20, 20, 20, "#FF7A59"); ell(c, x + 28, yt - 26, 6, 8, "#FFFFFF", 0.45)
    rrect(c, x + 72, yt - 34, 28, 34, 6, "#7FD4FF", 1, "#3C9FE8", 3); kit.leaf(c, x + 86, yt - 40, 0.16, "#2EAD4B", -1.3)
    # orta raf: bes kitap (sayilacak)
    for i in range(5):
        bx = x + 16 + i * 19.5; bh = (46, 52, 42, 50, 44)[i]
        lf = (lift[i] if lift else 0.0)
        yy = ybook - bh - 14 * lf
        if lf > 0.05 and glowk:
            glow(c, bx + 8, yy + bh / 2, 22, 36, "#FFF3A0", 0.8 * lf)
        rrect(c, bx, yy, 17, bh, 3, KITAP_RENK[i], 1, mixc(KITAP_RENK[i], "#000000", 0.28), 2)
        rrect(c, bx + 3, yy + 6, 11, 5, 2, "#FFFFFF", 0.6)
    # alt raf: yatan kitaplar ve sepet
    yb = top + 9 + 3 * sh - 4
    for q, cl in enumerate(("#F5A5C9", "#8ED9B5", "#FFD27A")):
        rrect(c, x + 16, yb - 14 - q * 14, 60 - q * 4, 13, 3, cl, 1, mixc(cl, "#000000", 0.25), 2)
    kit.basket_back(c, x + 98, yb + 2, 0.14); kit.basket_front(c, x + 98, yb + 2, 0.14)

def hali(c, cx, y, rx=150):
    for r_, cl in ((1.0, "#F5C451"), (0.82, "#FF8A7A"), (0.62, "#8F6BE0"), (0.42, "#5BD1C7")):
        ell(c, cx, y, rx * r_, rx * r_ * 0.12, cl, 1)
    ell(c, cx, y, rx, rx * 0.12, "#00000000", 0)

def ayakli_lamba(c, x, b, on=True, t=0.0):
    if on: glow(c, x, b - 190, 90, 90, "#FFF3A0", 0.55)
    rrect(c, x - 2.5, b - 170, 5, 168, 2, "#8A6A4A"); ell(c, x, b - 4, 22, 6, "#6A4E32")
    poly(c, [(x - 30, b - 168), (x + 30, b - 168), (x + 20, b - 206), (x - 20, b - 206)], "#FFC24D" if on else "#CBB38A", 1, "#C98A22", 3)

def tabure_akvaryum(c, x, b, st, t):
    shadow(c, x, b + 4, 36, 0.2)
    ell(c, x, b - 52, 34, 9, "#C99A5B", 1, "#8A5A32", 3); rrect(c, x - 26, b - 50, 8, 50, 3, "#B8774A"); rrect(c, x + 18, b - 50, 8, 50, 3, "#B8774A")
    fishbowl(st["f"], x, b - 52 - 36, 36, t, stand=False)

def salon_esyalar(c, t, st):
    b = BASE["low"]
    _pencere(c, 806, 446, 100, 80, 0.0, "#B9A0FF", t)
    koltuk(c, 768, b)
    tabure_akvaryum(c, 978, b, st, t)
    ayakli_lamba(c, 1026, b, True, t)
    kitaplik(c, 1062, b, t, st.get("kitap"), True)
    hali(c, 920, 653, 170)
    # duvar resmi
    rrect(c, 924, 446, 50, 40, 6, "#FFFFFF", 1, "#B8774A", 4); ell(c, 949, 474, 14, 7, "#9AD79B"); ell(c, 960, 457, 7, 7, "#FFD43B")

# ------------------------------------------------------------------ BANYO
def sabun_balon(c, t, x0, y0, n=9, seed=4, rise=90):
    rng = random.Random(seed)
    for i in range(n):
        u = (t * (0.18 + rng.random() * 0.14) + rng.random()) % 1
        r = 9 + rng.random() * 11
        xx = x0 + rng.random() * 140 - 40 + 14 * math.sin(t * 2 + i); yy = y0 - rise * 1.6 * u
        ell(c, xx, yy, r, r, "#E6F8FF", 0.35 * (1 - u * 0.6), "#FFFFFF", 2)
        ell(c, xx - r * 0.35, yy - r * 0.35, r * 0.25, r * 0.18, "#FFFFFF", 0.8 * (1 - u * 0.6))

def kuvet(c, x, b, t=0.0, su=False):
    w = 232
    shadow(c, x + w / 2, b + 4, 130, 0.2)
    for lx in (x + 18, x + w - 18): ell(c, lx, b - 6, 14, 10, "#F0C060", 1, "#C98A22", 2)
    rrect(c, x, b - 98, w, 82, 34, "#FFFFFF", 1, "#B3C6DA", 4)
    rrect(c, x + 14, b - 80, w - 28, 12, 6, "#BDE6FF", 0.8)
    rrect(c, x - 8, b - 108, w + 16, 18, 9, "#FFFFFF", 1, "#B3C6DA", 4)
    rng = random.Random(9)
    for i in range(16):
        bx = x + 14 + (w - 28) * i / 15.0; by = b - 112 - 8 * math.sin(i * 1.9 + t * 1.2) - rng.random() * 10; r = 15 + rng.random() * 10
        ell(c, bx, by, r, r * 0.9, "#FFFFFF", 1, "#CFE8FF", 3)
    # ordek
    dx = x + 150 + 6 * math.sin(t * 1.4); dy = b - 134 + 3 * math.sin(t * 2.2)
    ball(c, dx, dy, 22, 17, "#FFD93B"); ball(c, dx - 14, dy - 18, 12, 12, "#FFD93B"); poly(c, [(dx - 24, dy - 18), (dx - 36, dy - 14), (dx - 24, dy - 12)], "#FF8A1F")
    ell(c, dx - 16, dy - 21, 2.5, 2.5, "#3A2E4F")
    # musluk
    rrect(c, x + 26, b - 190, 10, 52, 4, "#B8C8DA"); rrect(c, x + 26, b - 194, 38, 12, 6, "#B8C8DA", 1, "#8A97AD", 2)
    if su:
        for q in range(7):
            yy = b - 182 + ((t * 300 + q * 20) % 76)
            ell(c, x + 58, yy, 4, 9, "#4DA3FF", 0.9)

def lavabo(c, x, b, t=0.0, su=False):
    shadow(c, x + 56, b + 4, 54, 0.2)
    rrect(c, x + 36, b - 102, 40, 94, 12, "#F4F8FF", 1, "#B3C6DA", 3)
    ell(c, x + 56, b - 102, 64, 20, "#FFFFFF", 1, "#B3C6DA", 4); ell(c, x + 56, b - 104, 50, 12, "#CFE8FF")
    rrect(c, x + 52, b - 148, 10, 40, 4, "#B8C8DA"); rrect(c, x + 34, b - 152, 36, 11, 5, "#B8C8DA", 1, "#8A97AD", 2)
    if su:
        for q in range(5):
            yy = b - 140 + ((t * 260 + q * 16) % 34)
            ell(c, x + 38, yy, 3.5, 8, "#4DA3FF", 0.9)
    rrect(c, x + 6, b - 228, 100, 72, 20, "#D8F1FF", 1, "#FFFFFF", 7)
    ell(c, x + 34, b - 206, 14, 6, "#FFFFFF", 0.6)
    rrect(c, x + 118, b - 168, 54, 7, 3, "#B8774A")
    rrect(c, x + 132, b - 200, 26, 32, 6, "#BFE9FF", 0.9, "#7FB4F0", 3)
    rrect(c, x + 138, b - 224, 6, 36, 3, "#FF8FB1"); rrect(c, x + 148, b - 218, 6, 32, 3, "#7FD4FF")

def havlu(c, x, b):
    rrect(c, x - 4, b - 240, 56, 8, 4, "#8A5A32")
    rrect(c, x, b - 232, 46, 100, 8, "#FF9F43", 1, "#D97A1F", 3)
    for q in range(3): rrect(c, x + 4, b - 214 + q * 22, 38, 6, 3, "#FFFFFF", 0.7)

def banyo_esyalar(c, t, st):
    b = BASE["up"]
    _pencere(c, 1030, 150, 90, 70, 0.0, "#7FD4FF", t)
    lavabo(c, 760, b, t, st.get("lavabo_su", False))
    havlu(c, 1140, b)
    kuvet(c, 946, b, t, st.get("kuvet_su", False))
    if st.get("sabun", False): sabun_balon(c, t, 970, b - 120, 11, 7, 140)
    # kucuk hali
    rrect(c, 776, b - 6, 150, 9, 4, "#7FD4FF", 0.0)

# ------------------------------------------------------------------ YATAK ODASI
def yastik(c, x, y, cl, k=0.0, rot=0.0):
    c.save(); c.translate(x, y - 14 * k); c.rotate(rot)
    if k > 0.05: glow(c, 0, 0, 40, 28, "#FFF3A0", 0.9 * k)
    ball(c, 0, 0, 27, 15, cl, mixc(cl, "#FFFFFF", 0.5), mixc(cl, "#6A4AA0", 0.18), mixc(cl, "#000000", 0.25), 2)
    c.restore()

YC = ["#FFB3CF", "#FFE08A", "#BFE9FF"]

def yatak(c, x, b, t=0.0, lift=None):
    shadow(c, x + 120, b + 6, 140, 0.2)
    rrect(c, x, b - 54, 244, 26, 8, "#C98A5A", 1, "#8A5A32", 3)
    rrect(c, x - 4, b - 136, 24, 124, 10, "#B8774A", 1, "#8A5A32", 3)
    rrect(c, x + 220, b - 92, 24, 82, 10, "#B8774A", 1, "#8A5A32", 3)
    rrect(c, x + 14, b - 82, 208, 34, 12, "#FFFFFF", 1, "#D9CFF0", 3)
    for i in range(3):
        yastik(c, x + 52 + i * 42, b - 96, YC[i], (lift[i] if lift else 0.0), (-0.1, 0.0, 0.1)[i])
    # yorgan
    rrect(c, x + 118, b - 102, 108, 64, 20, "#8FB5FF", 1, "#5F88D8", 3)
    rrect(c, x + 126, b - 96, 92, 14, 7, "#B5CEFF")
    for q, (sx_, sy_) in enumerate(((140, 70), (170, 58), (200, 72), (156, 48), (190, 46))):
        poly(c, kit.star_pts(x + sx_, b - sy_, 7, q, 5, 0.5), "#FFFFFF", 0.9)

def komodin_lamba(c, x, b, on=True):
    rrect(c, x, b - 62, 50, 62, 8, "#D79A62", 1, "#8A5A32", 3); rrect(c, x + 8, b - 52, 34, 20, 5, "#E8B684", 1, "#8A5A32", 2); ell(c, x + 25, b - 42, 3, 3, "#8A5A32")
    rrect(c, x + 22, b - 98, 6, 38, 3, "#8A6A4A"); ell(c, x + 25, b - 62, 16, 5, "#6A4E32")
    if on: glow(c, x + 25, b - 112, 110, 100, "#FFF3A0", 0.6)
    poly(c, [(x + 4, b - 96), (x + 46, b - 96), (x + 38, b - 128), (x + 12, b - 128)], "#FFC24D" if on else "#CBB38A", 1, "#C98A22", 3)

def dolap(c, x, b):
    shadow(c, x + 44, b + 4, 58, 0.2)
    rrect(c, x, b - 206, 88, 206, 10, "#E8B684", 1, "#8A5A32", 4)
    rrect(c, x + 6, b - 198, 36, 190, 6, "#F2C9A0", 1, "#C98A5A", 3); rrect(c, x + 46, b - 198, 36, 190, 6, "#F2C9A0", 1, "#C98A5A", 3)
    ell(c, x + 36, b - 104, 3.5, 3.5, "#8A5A32"); ell(c, x + 52, b - 104, 3.5, 3.5, "#8A5A32")
    kit.heart(c, x + 24, b - 160, 0.34, "#FF6B8B"); star(c, x + 64, b - 150, 8, "#FFD93B")

def yatak_esyalar(c, t, st):
    b = BASE["up"]
    _pencere(c, 210, 156, 96, 70, st.get("gece", 0.0), "#FFB3C7", t)
    yatak(c, 104, b, t, st.get("yastik"))
    komodin_lamba(c, 358, b, not st.get("lamba_kapali", False))
    dolap(c, 428, b)
    # kucuk hali
    ell(c, 250, 390, 100, 7, "#FFB3CF", 0.9); ell(c, 250, 390, 70, 5, "#FFFFFF", 0.5)

def gece_katman(c, k, t):
    """yatak odasi karartmasi; k=1 tam gece"""
    if k <= 0.02: return
    x0, y0, x1, y1, _ = ROOMS["yatak"]
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    col(c, "#141A4A", 0.55 * k); c.paint()
    c.restore()

# ------------------------------------------------------------------ esya (eslestirme ve ikonlar)
def fircasi(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -8, -4, 16, 84, 8, "#FF8FB1", 1, "#D9607F", 3); rrect(c, -9, -30, 18, 30, 5, "#FFFFFF", 1, "#B9AED8", 3)
    for q in range(4): rrect(c, -7 + q * 4.2, -42, 3, 14, 1.5, "#4DA3FF")
    c.restore()

def yastik_esya(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ball(c, 0, 0, 44, 28, "#FFB3CF", "#FFE1EC", "#E58BAD", "#C86A8E", 3)
    ell(c, -22, 0, 5, 5, "#FFFFFF", 0.7); ell(c, 22, 0, 5, 5, "#FFFFFF", 0.7)
    c.restore()

def kitap_esya(c, x, y, s=1.0, rot=0.0, cl="#2E9BFF"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -30, -38, 60, 76, 7, cl, 1, mixc(cl, "#000000", 0.3), 3)
    rrect(c, -22, -26, 44, 22, 5, "#FFFFFF", 0.9)
    for q in range(2): rrect(c, -16, -20 + q * 9, 32 - q * 10, 4, 2, mixc(cl, "#000000", 0.2))
    star(c, 0, 16, 9, "#FFD93B")
    c.restore()

def tencere_esya(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * 1.2, s * 1.2); c.translate(0, 26)
    tencere(c, 0, 0, 1.0, 0.0, 0.0, 0.0); c.restore()

def oda_ikon(c, key, r, t=0.0, hl=False):
    """kart icindeki oda ikonu (merkez 0,0; yaricap r)"""
    k = r / 130.0
    c.save(); c.scale(k, k)
    if key == "mutfak":
        tencere(c, 0, 48, 2.0, 0.0, t, 1.0 if hl else 0.0)
        rrect(c, -78, 52, 156, 16, 8, "#6B5B7B")
    elif key == "salon":
        koltuk(c, -98, 52, "#FF8A7A")
    elif key == "banyo":
        c.save(); c.translate(-116, 100); c.scale(1.0, 1.0)
        kuvet(c, 0, 0, t, False); c.restore()
    else:
        c.save(); c.translate(-118, 90); c.scale(0.95, 0.95); yatak(c, 0, 0, t, None); c.restore()
        ball(c, 60, -64, 20, 20, "#FFF6C4", "#FFFFFF", "#F0DC8A")
        for q, (px, py) in enumerate(((-60, -70), (-20, -88), (92, -26))): twinkle(c, t, px, py, 9, "#FFC928", q)
    c.restore()


# ------------------------------------------------------------------ butun ev
def ev(c, t, st, hs=1.0, gy=690.0, fg=None, top=None):
    """st: f (Frame, zorunlu), cover, fridge, buhar, lavabo_su, kuvet_su, sabun, kitap, yastik, gece, lamba_kapali, dim{oda:k}.
    fg(c): mobilyadan sonra (karakterler); top(c): cati dahil her seyden sonra. Dunya uzayinda (ev 1140x580)."""
    c.save(); c.translate(640, gy); c.scale(hs, hs); c.translate(-640, -690)
    shadow(c, 640, 696, 640, 0.25)
    yapi(c, t, st)
    mutfak_esyalar(c, t, st); salon_esyalar(c, t, st); banyo_esyalar(c, t, st); yatak_esyalar(c, t, st)
    gece_katman(c, st.get("gece", 0.0), t)
    for key, d in (st.get("dim") or {}).items():
        if d > 0.02:
            x0, y0, x1, y1, _ = ROOMS[key]
            c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip(); col(c, "#1E1650", 0.5 * d); c.paint(); c.restore()
    if fg: fg(c)
    cephe(c, t, st.get("cover", 0.0), st.get("isik", 0.0))
    cati(c, t)
    if top: top(c)
    c.restore()
