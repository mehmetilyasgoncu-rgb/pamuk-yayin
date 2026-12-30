"""30 Aralik - "Ciftlikte Gece" uyku videosu nesneleri: ahir, kumes, tavuk, civciv, yuruyen ordek, yatan inek, kuzu,
kivrik kedi, saman, korkuluk, yel degirmeni, silo, cit, misir, ev (baca dumani), pencere perdesi, yatakta Pamuk.
Yumusak yuvarlak sekiller, koyu kontur yok. obj_orman.py (gece yardimcilari) ustune kuruludur."""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from obj_orman import *

SH = "#0A0F30"   # golge rengi


def grp_end(c, a=1.0):
    c.pop_group_to_source(); c.paint_with_alpha(clamp(a))


# ------------------------------------------------------------------ tavuk / civciv / ordek (yuruyen)
def hen(c, x, y, s=1.0, t=0.0, walk=None, sleep=0.0, flip=False, body="#FFF0D6", wing="#F4C98B", comb="#FF5C70", tail="#E9A964", blink_ph=0.0):
    """tavuk (ayaklar x,y), ~125*s boy, saga bakar. walk: adim fazi (None=durur). sleep 0..1: oturur, gozler kapali"""
    sl = clamp(sleep)
    bob = 0.0 if walk is None else abs(math.sin(walk)) * 5
    br = 1 + 0.02 * math.sin(t * 1.3)
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    ell(c, 0, 2, 56, 8, SH, 0.30)
    if sl < 0.98:
        for ph in (0.0, math.pi):
            sw = 0.0 if walk is None else math.sin(walk + ph) * 10
            lx = 10 if ph else -8
            col(c, "#F59A3C", 1 - sl); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.move_to(lx, -38 + 22 * sl); c.line_to(lx + sw * 0.5, -3); c.line_to(lx + sw * 0.5 + 12, -2); c.stroke()
    by = 12 * sl
    for ang, cc in ((-2.55, tail), (-2.25, wing), (-2.85, tail)):
        c.save(); c.translate(-38, -58 + by - bob); c.rotate(ang); ell(c, 17, 0, 22, 8.5, cc); c.restore()
    ball(c, 0, -52 + by - bob, 46, 38 * br - 4 * sl, body)
    ball(c, -6, -50 + by - bob, 28, 20, wing)
    hx = lerp(38, 22, sl); hy = lerp(-92, -66, sl) + by - bob
    ball(c, hx, hy, 23, 21, body)
    for dx in (-9, 0, 9):
        ell(c, hx + dx, hy - 21 - (3 if dx == 0 else 0), 7, 8, comb)
    poly(c, [(hx + 18, hy - 2), (hx + 37, hy + 3), (hx + 18, hy + 9)], "#FFB02E")
    ell(c, hx + 17, hy + 14, 5, 8, comb)
    ell(c, hx + 4, hy + 8, 8, 5, "#FF9DBA", 0.5)
    if sl > 0.5 or ((t + blink_ph) % 3.7) < 0.12:
        curve(c, [(hx + 3, hy - 5), (hx + 8, hy + 1), (hx + 14, hy + 1), (hx + 18, hy - 5)], "#4A3A5A", 3)
    else:
        ell(c, hx + 10, hy - 6, 4.6, 5.6, "#2B2340"); ell(c, hx + 11.5, hy - 8, 1.7, 1.7, "#FFFFFF")
    c.restore()


def chick(c, x, y, s=0.45, t=0.0, walk=None, flip=False, sleep=0.0):
    hen(c, x, y, s, t, walk, sleep, flip, body="#FFE680", wing="#FFD24D", comb="#FFB347", tail="#FFD24D", blink_ph=x * 0.01)


def duck_walk(c, x, y, s=1.0, t=0.0, walk=0.0, flip=False, body="#FFE27A", wing="#FFD24D", sleep=0.0):
    """yuruyen ordek (ayaklar x,y), saga bakar"""
    wob = math.sin(walk) * 0.06
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    ell(c, 0, 2, 58, 8, SH, 0.30)
    for ph in (0.0, math.pi):
        sw = math.sin(walk + ph) * 8
        ox = 22 if ph else 0
        rrect(c, -9 + ox + sw * 0.5, -20, 5, 18, 2, "#F58A12")
        ell(c, -4 + ox + sw, -3, 14, 5, "#FF9F43")
    c.rotate(wob)
    poly(c, [(-44, -44), (-72, -60), (-48, -26)], wing)
    ball(c, 0, -38, 48, 30, body, "#FFF6C0", "#E8C050")
    ball(c, -6, -36, 28, 17, wing)
    ball(c, 38, -72, 22, 21, body, "#FFF6C0", "#E8C050")
    ell(c, 61, -66, 14, 7, "#FF9F43")
    if sleep > 0.5 or ((t + x * 0.01) % 3.9) < 0.12:
        curve(c, [(40, -78), (45, -72), (52, -72), (56, -78)], "#5A4A3A", 3)
    else:
        ell(c, 47, -77, 3.8, 4.8, "#2B2340"); ell(c, 48.5, -79, 1.5, 1.5, "#FFFFFF")
    ell(c, 44, -63, 6, 4, "#FF9DBA", 0.55)
    c.restore()


# ------------------------------------------------------------------ yapilar
def barn_night(c, x, y, s=1.0, door_k=0.0, win=1.0, body="#A64B60", roof="#5E3C78", trim="#F6E4DC", lit=1.0, door="#8A3F52"):
    """ahir on cephe (zemin x,y). door_k 0=acik, 1=kapali; win = ambar penceresi isigi; lit = ic isik"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 230, 16, SH, 0.30)
    rrect(c, -170, -196, 340, 196, 6, body)
    for i in range(-8, 9):
        rrect(c, i * 20 - 1, -196, 2, 196, 1, mixc(body, "#000000", 0.18), 0.5)
    col(c, "#FFFFFF", 0.06); c.rectangle(-170, -196, 340, 60); c.fill()
    poly(c, [(-192, -190), (-150, -258), (-72, -312), (72, -312), (150, -258), (192, -190)], roof)
    poly(c, [(-192, -190), (-150, -258), (-72, -312), (0, -312), (0, -190)], "#FFFFFF", 0.06)
    rrect(c, -196, -200, 392, 10, 5, trim, 0.9)
    wg = clamp(win)
    if wg > 0.02:
        glow(c, 0, -240, 96, "#FFDC8A", 0.30 * wg)
    rrect(c, -34, -268, 68, 56, 10, mixc("#2B2150", "#FFDC8A", wg), 1, trim, 4)
    col(c, trim, 0.9); c.set_line_width(3); c.new_path(); c.move_to(0, -268); c.line_to(0, -212); c.move_to(-34, -240); c.line_to(34, -240); c.stroke()
    dw = 74
    rrect(c, -dw, -146, 2 * dw, 146, 4, "#3A2250")
    if door_k < 0.999:
        lin(c, 0, -146, 0, 0, [(0, mixc("#3A2250", "#FFCB78", clamp(lit))), (1, mixc("#3A2250", "#E08A52", clamp(lit)))])
        c.rectangle(-dw, -146, 2 * dw, 146); c.fill()
        ell(c, -20, -10, 46, 16, "#E5B25C", 0.9 * lit); ell(c, 30, -6, 40, 13, "#D9A24A", 0.9 * lit)
    for sd in (-1, 1):
        px = (-dw - dw * (1 - door_k)) if sd < 0 else dw * (1 - door_k)
        rrect(c, px, -146, dw, 146, 3, door, 1, trim, 4)
        col(c, trim, 0.9); c.set_line_width(4); c.new_path()
        c.move_to(px + 3, -143); c.line_to(px + dw - 3, -3); c.move_to(px + dw - 3, -143); c.line_to(px + 3, -3); c.stroke()
    rrect(c, -dw - 6, -154, 2 * dw + 12, 9, 3, trim)
    c.restore()


def coop_night(c, x, y, s=1.0, door_k=0.0, body="#C9704A", roof="#6E4A8E", trim="#F6E4DC", win=1.0, lit=1.0):
    """tavuk kumesi (zemin x,y). door_k 0=acik, 1=kapali"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 120, 11, SH, 0.30)
    rrect(c, -86, -104, 172, 104, 6, body)
    for i in range(-4, 5):
        rrect(c, i * 20 - 1, -104, 2, 104, 1, mixc(body, "#000000", 0.2), 0.5)
    poly(c, [(-108, -100), (0, -176), (108, -100)], roof)
    poly(c, [(-108, -100), (0, -176), (0, -100)], "#FFFFFF", 0.07)
    rrect(c, -112, -106, 224, 9, 4, trim, 0.9)
    wg = clamp(win)
    if wg > 0.02:
        glow(c, 0, -138, 54, "#FFDC8A", 0.28 * wg)
    ell(c, 0, -138, 15, 15, mixc("#2B2150", "#FFDC8A", wg), 1, trim, 3)
    rrect(c, -27, -66, 54, 66, 24, mixc("#3A2250", "#FFC774", clamp(lit))); rrect(c, -27, -30, 54, 30, 2, mixc("#3A2250", "#E8A25A", clamp(lit)))
    if door_k > 0.01:
        rrect(c, -27, -66, 54, 66 * door_k, 5, "#8A4A38", 1, trim, 3)
    poly(c, [(-32, 0), (32, 0), (26, -13), (-26, -13)], "#9A6A48")
    rrect(c, 52, -28, 52, 6, 3, "#6A4A38")   # tunecik
    c.restore()


def silo(c, x, y, s=1.0, color="#7B86B8", dome="#5A6498", t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 66, 10, SH, 0.30)
    rrect(c, -40, -210, 80, 210, 8, color)
    col(c, "#FFFFFF", 0.07); c.rectangle(-40, -210, 26, 210); c.fill()
    for yy in (-170, -126, -82, -38):
        rrect(c, -40, yy, 80, 5, 2, mixc(color, "#000000", 0.25), 0.7)
    ball(c, 0, -210, 42, 30, dome)
    rrect(c, -4, -256, 8, 20, 3, dome)
    c.restore()


def windmill(c, x, y, s=1.0, t=0.0, spin=0.0, color="#3A4690", blade="#C9D2F0", lit=0.0):
    """yel degirmeni (zemin x,y); spin = donus acisi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 60, 8, SH, 0.28)
    poly(c, [(-38, 0), (38, 0), (22, -176), (-22, -176)], color)
    poly(c, [(-38, 0), (0, 0), (0, -176), (-22, -176)], "#FFFFFF", 0.07)
    rrect(c, -10, -34, 20, 34, 8, mixc(color, "#000000", 0.35))
    if lit > 0.02:
        rrect(c, -8, -118, 16, 24, 6, "#FFDC8A", lit); glow(c, 0, -106, 40, "#FFDC8A", 0.25 * lit)
    poly(c, [(-30, -172), (30, -172), (0, -214)], mixc(color, "#000000", 0.2))
    c.translate(0, -176); c.rotate(spin)
    for k in range(4):
        c.save(); c.rotate(k * math.pi / 2)
        rrect(c, -3, -112, 6, 112, 3, mixc(color, "#000000", 0.2))
        rrect(c, 4, -108, 26, 70, 3, blade, 0.92)
        col(c, mixc(color, "#000000", 0.2), 0.7); c.set_line_width(2)
        c.new_path()
        for yy in (-96, -80, -64, -48):
            c.move_to(4, yy); c.line_to(30, yy)
        c.move_to(17, -108); c.line_to(17, -38); c.stroke()
        c.restore()
    ell(c, 0, 0, 11, 11, mixc(color, "#000000", 0.35))
    c.restore()


def farmhouse(c, x, y, s=1.0, t=0.0, body="#C9A0B4", roof="#6A4A8A", trim="#F6E4DC", win=1.0, smoke=1.0):
    """ciftlik evi (zemin x,y): pencere isigi win, baca dumani"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 150, 11, SH, 0.30)
    rrect(c, 42, -196, 26, 70, 4, mixc(body, "#000000", 0.25))
    rrect(c, -110, -110, 220, 110, 6, body)
    col(c, "#FFFFFF", 0.06); c.rectangle(-110, -110, 220, 36); c.fill()
    poly(c, [(-134, -106), (0, -192), (134, -106)], roof)
    poly(c, [(-134, -106), (0, -192), (0, -106)], "#FFFFFF", 0.07)
    rrect(c, -138, -112, 276, 8, 4, trim, 0.9)
    wg = clamp(win)
    if wg > 0.02:
        glow(c, -50, -62, 90, "#FFD27A", 0.26 * wg)
    rrect(c, -78, -90, 54, 50, 8, mixc("#2B2150", "#FFD27A", wg), 1, trim, 4)
    col(c, trim, 0.9); c.set_line_width(3); c.new_path(); c.move_to(-51, -90); c.line_to(-51, -40); c.move_to(-78, -65); c.line_to(-24, -65); c.stroke()
    rrect(c, 22, -82, 46, 82, 8, "#7A4A5C", 1, trim, 3); ell(c, 58, -40, 3, 3, "#FFD27A")
    if smoke > 0.02:
        for i in range(5):
            u = (t * 0.10 + i / 5.0) % 1.0
            ell(c, 55 + u * 46 + 7 * math.sin(t * 0.5 + i), -200 - u * 130, 10 + u * 20, 8 + u * 15, "#C9D6FF", 0.20 * (1 - u) * smoke)
    c.restore()


def fence_night(c, x0, x1, y, s=1.0, color="#5E5290", light="#8F86C8", step=64):
    """cit: iki yatay tahta ve direkler (zemin y)"""
    rrect(c, x0, y - 54 * s, x1 - x0, 10 * s, 4 * s, color)
    rrect(c, x0, y - 30 * s, x1 - x0, 10 * s, 4 * s, color)
    x = x0 + 8
    i = 0
    while x < x1:
        rrect(c, x - 6 * s, y - 70 * s, 12 * s, 72 * s, 5 * s, color)
        rrect(c, x - 6 * s, y - 70 * s, 4 * s, 72 * s, 2 * s, light, 0.35)
        x += step * s; i += 1


def haystack(c, x, y, s=1.0, color="#D8A84E", dark="#9C6E36"):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 3, 90, 10, SH, 0.28)
    c.new_path(); c.move_to(-84, 0); c.curve_to(-92, -80, -40, -120, 0, -122); c.curve_to(40, -120, 92, -80, 84, 0); c.close_path()
    lin(c, -80, -120, 80, 0, [(0, mixc(color, "#FFFFFF", 0.2)), (1, dark)]); c.fill()
    r = random.Random(11)
    for i in range(26):
        sx = -70 + r.random() * 140; sy = -4 - r.random() * 100
        curve(c, [(sx, sy), (sx + 5, sy - 6), (sx + 11, sy - 6), (sx + 16, sy)], mixc(dark, "#000000", 0.2), 2, 0.5)
    c.restore()


def hay_bale(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 3, 84, 9, SH, 0.28)
    rrect(c, -72, -58, 144, 58, 10, "#E0B050")
    col(c, "#FFFFFF", 0.14); c.rectangle(-70, -56, 140, 16); c.fill()
    r = random.Random(4)
    for i in range(34):
        sx = -66 + r.random() * 132; sy = -52 + r.random() * 46
        curve(c, [(sx, sy), (sx + 6, sy - 2), (sx + 14, sy - 2), (sx + 20, sy)], "#B5832F", 2, 0.5)
    for bx in (-34, 34):
        rrect(c, bx - 3, -58, 6, 58, 2, "#8A6A3A", 0.9)
    c.restore()


def straw_floor(cc, y0, y1, seed=7):
    """samanli zemin (onbellekli arka plan icin)"""
    lin(cc, 0, y0, 0, y1, [(0, "#B98648"), (0.5, "#8F6438"), (1, "#5E4230")]); cc.rectangle(0, y0, 1280, y1 - y0 + 2); cc.fill()
    r = random.Random(seed)
    for i in range(420):
        sx = r.random() * 1280; sy = y0 + 6 + r.random() * (y1 - y0 - 6); L = 14 + r.random() * 26
        a = -0.3 + r.random() * 0.6
        curve(cc, [(sx, sy), (sx + L * 0.3, sy - 4 + a * 10), (sx + L * 0.7, sy - 4 - a * 10), (sx + L, sy + a * 8)],
              ("#E6BE6A", "#CDA050", "#F0D58C", "#A57A3A")[i % 4], 2.2, 0.55)


# ------------------------------------------------------------------ uyuyan hayvanlar
def cow_sleep(c, x, y, s=1.0, t=0.0, cream="#FFF2E2", patch="#9A7C94", nose="#FFBFCF"):
    """yatan inek (zemin x,y), saga bakar, kafasi on bacaklarin ustunde"""
    br = 1 + 0.018 * math.sin(t * 1.1)
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 10, 4, 205, 16, SH, 0.30)
    curve(c, [(-148, -76), (-192, -70), (-198, -40), (-170, -22)], "#CFC6D6", 9)
    ell(c, -170, -18, 11, 15, patch)
    ball(c, -88, -22, 62, 26, mixc(cream, "#000000", 0.05))
    c.save(); c.translate(0, 0); c.scale(1, br)
    ball(c, 0, -66, 150, 64, cream)
    ell(c, -56, -100, 46, 24, patch, 0.95); ell(c, 40, -48, 34, 20, patch, 0.95); ell(c, -100, -62, 24, 28, patch, 0.95)
    c.restore()
    ball(c, 96, -20, 80, 20, mixc(cream, "#000000", 0.04)); ell(c, 164, -15, 20, 15, "#B8B0C2")
    ball(c, 56, -30, 54, 22, mixc(cream, "#000000", 0.08))
    hx, hy = 148, -56
    for sd in (-1, 1):
        c.save(); c.translate(hx - 6 + sd * 30, hy - 36); c.rotate(-0.4 + sd * 0.7 + 0.05 * math.sin(t * 0.5 + sd)); ell(c, 0, 0, 28, 13, cream); ell(c, 0, 0, 17, 7, "#FFB6C8"); c.restore()
    for sd in (-1, 1):
        poly(c, [(hx + sd * 14, hy - 40), (hx + sd * 22, hy - 72), (hx + sd * 38, hy - 38)], "#F3D9A4")
    ball(c, hx, hy, 56, 48, cream)
    ell(c, hx - 24, hy - 26, 22, 18, patch, 0.95)
    ball(c, hx + 26, hy + 18, 46, 30, nose)
    ell(c, hx + 14, hy + 14, 5, 7, "#C86B86"); ell(c, hx + 40, hy + 14, 5, 7, "#C86B86")
    for ex in (hx - 14, hx + 24):
        curve(c, [(ex - 10, hy - 10), (ex - 4, hy - 2), (ex + 4, hy - 2), (ex + 10, hy - 10)], "#4A3A5A", 3.4)
    ell(c, hx - 30, hy + 6, 9, 6, "#FF9DBA", 0.6)
    curve(c, [(hx + 10, hy + 32), (hx + 24, hy + 38), (hx + 38, hy + 34), (hx + 46, hy + 28)], "#A8324F", 2.8, 0.7)
    c.restore()


def lamb_sleep(c, x, y, s=1.0, t=0.0):
    """kivrilip uyuyan kuzu (zemin x,y), saga bakar"""
    br = 1 + 0.025 * math.sin(t * 1.3 + 1)
    c.save(); c.translate(x, y); c.scale(s, s * br)
    ell(c, 0, 3, 98, 10, SH, 0.28)
    for dx, dy, r in ((-44, -34, 30), (-10, -52, 34), (30, -44, 32), (-20, -22, 28), (22, -20, 28), (-62, -20, 22)):
        ball(c, dx, dy, r, r * 0.92, "#FFF8EE", "#FFFFFF", "#E6DAC8")
    ball(c, 54, -12, 24, 12, "#7E6A80"); ball(c, 76, -8, 22, 11, "#7E6A80")
    hx, hy = 70, -34
    for sd in (-1, 1):
        c.save(); c.translate(hx + sd * 24, hy - 2); c.rotate(sd * 0.9); ell(c, 0, 0, 22, 10, "#F3CFC0"); c.restore()
    ball(c, hx, hy, 28, 26, "#F3CFC0", "#FFE9DF", "#D8A898")
    ball(c, hx - 2, hy - 26, 19, 12, "#FFF8EE")
    for ex in (hx - 10, hx + 10):
        curve(c, [(ex - 6, hy - 4), (ex - 2, hy + 2), (ex + 2, hy + 2), (ex + 6, hy - 4)], "#4A3A5A", 2.8)
    ell(c, hx + 1, hy + 9, 6, 4, "#C86B86"); ell(c, hx - 15, hy + 8, 6, 4, "#FF9DBA", 0.6); ell(c, hx + 17, hy + 8, 6, 4, "#FF9DBA", 0.6)
    c.restore()


def cat_curl(c, x, y, s=1.0, t=0.0, color="#FFAA3C"):
    """kivrilip uyuyan kedi (zemin x,y)"""
    br = 1 + 0.03 * math.sin(t * 1.5)
    c.save(); c.translate(x, y); c.scale(s, s * br)
    ell(c, 0, 3, 80, 10, SH, 0.28)
    ball(c, 0, -34, 66, 36, color, mixc(color, "#FFFFFF", 0.4), mixc(color, "#7A3A10", 0.25))
    for dx in (-30, -8, 14):
        curve(c, [(dx, -64), (dx + 4, -52), (dx + 4, -40), (dx, -30)], mixc(color, "#7A3A10", 0.35), 4, 0.6)
    curve(c, [(-58, -18), (-30, 6), (40, 4), (70, -14)], color, 18)
    ell(c, 71, -14, 11, 10, mixc(color, "#FFFFFF", 0.5))
    hx, hy = 44, -40
    for sd in (-1, 1):
        poly(c, [(hx + sd * 26, hy - 14), (hx + sd * 16, hy - 46), (hx + sd * 2, hy - 22)], color)
        poly(c, [(hx + sd * 21, hy - 18), (hx + sd * 15, hy - 38), (hx + sd * 6, hy - 22)], "#FFB6C8")
    ball(c, hx, hy, 34, 28, color, mixc(color, "#FFFFFF", 0.4), mixc(color, "#7A3A10", 0.25))
    for ex in (hx - 13, hx + 13):
        curve(c, [(ex - 6, hy - 2), (ex - 2, hy + 4), (ex + 2, hy + 4), (ex + 6, hy - 2)], "#3A2A3A", 2.8)
    poly(c, [(hx - 4, hy + 6), (hx + 4, hy + 6), (hx, hy + 11)], "#FF7FA3")
    ell(c, hx - 24, hy + 8, 7, 5, "#FF9DBA", 0.6); ell(c, hx + 24, hy + 8, 7, 5, "#FF9DBA", 0.6)
    col(c, "#3A2A3A", 0.5); c.set_line_width(2)
    for sd in (-1, 1):
        for dy, ey in ((6, 2), (10, 10)):
            c.move_to(hx + sd * 30, hy + dy); c.line_to(hx + sd * 54, hy + ey)
    c.stroke()
    c.restore()


# ------------------------------------------------------------------ tarla
def corn(c, x, y, s, t, ph=0.0, color="#2F7A66", cobc="#D9B24A"):
    sw = math.sin(t * 0.5 + ph) * 5 * s
    curve(c, [(x, y), (x + sw * 0.2, y - 70 * s), (x + sw * 0.6, y - 140 * s), (x + sw, y - 190 * s)], color, 6 * s)
    for hy_, side in ((50, -1), (92, 1), (130, -1), (160, 1)):
        yy = y - hy_ * s; xx = x + sw * hy_ / 190.0
        curve(c, [(xx, yy), (xx + side * 20 * s, yy - 26 * s), (xx + side * 52 * s, yy - 22 * s), (xx + side * 74 * s, yy + 4 * s)], color, 5 * s)
    if cobc:
        ell(c, x + sw * 0.55 + 9 * s, y - 108 * s, 7 * s, 18 * s, cobc, 0.9)


def scarecrow(c, x, y, s=1.0, t=0.0):
    """korkuluk (zemin x,y), sevimli, gozleri kapali"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 3, 50, 7, SH, 0.28)
    rrect(c, -6, -250, 12, 250, 4, "#7A5A4A")
    c.save(); c.translate(0, -186); c.rotate(0.02 * math.sin(t * 0.4))
    rrect(c, -112, -7, 224, 14, 7, "#8A6A4A")
    for sd in (-1, 1):
        rrect(c, sd * 76 - 26 + (0 if sd < 0 else 0), -18, 52, 40, 16, "#E4707E")
        for k in range(5):
            curve(c, [(sd * 106, -4 + k * 4), (sd * 118, -6 + k * 5), (sd * 126, -10 + k * 6), (sd * 134, -12 + k * 7)], "#F0C860", 3, 0.9)
    c.restore()
    rrect(c, -36, -200, 72, 86, 16, "#E4707E")
    col(c, "#FFFFFF", 0.10); c.rectangle(-36, -200, 24, 86); c.fill()
    rrect(c, -22, -178, 26, 26, 5, "#FFE08A"); rrect(c, 4, -148, 24, 24, 5, "#8FD0FF")
    for px, py in ((-22, -178), (4, -148)):
        col(c, "#FFFFFF", 0.7); c.set_line_width(1.6); c.set_dash([4, 3]); c.rectangle(px + 2, py + 2, 22, 22); c.stroke(); c.set_dash([])
    ball(c, 0, -236, 36, 34, "#F0D6A8", "#FFF0CC", "#D6B27A")
    for ex in (-13, 13):
        curve(c, [(ex - 7, -240), (ex - 3, -233), (ex + 3, -233), (ex + 7, -240)], "#4A3A5A", 3)
    ell(c, 0, -230, 4, 3, "#C86B86"); ell(c, -24, -226, 7, 5, "#FF9DBA", 0.6); ell(c, 24, -226, 7, 5, "#FF9DBA", 0.6)
    curve(c, [(-14, -218), (-6, -212), (6, -212), (14, -218)], "#7A3A4A", 2.6)
    for sd in (-1, 1):
        rrect(c, sd * 14 - 1.2, -220, 2.4, 9, 1, "#7A3A4A")
    ell(c, 0, -258, 62, 12, "#A6824F")
    ball(c, 0, -278, 32, 26, "#B8935A", "#D9B87C", "#8A6A3A")
    rrect(c, -32, -268, 64, 9, 4, "#E4707E")
    for dx, cc in ((22, "#FFD93B"), (30, "#FF8FB1")):
        ell(c, dx, -272, 7, 7, cc)
    c.restore()


# ------------------------------------------------------------------ pencere sahnesi
def curtain(c, x0, x1, y0, y1, t=0.0, color="#F7A8C4"):
    """perde seridi (x0..x1), kivrimli ve benekli"""
    w = x1 - x0
    if w < 3:
        return
    n = max(3, int(w / 24))
    for i in range(n):
        xa = x0 + w * i / n; xb = x0 + w * (i + 1) / n
        sh = 0.5 + 0.5 * math.sin(i * 1.9 + 0.4)
        col(c, mixc(color, "#7A3A66", 0.32 * sh)); c.rectangle(xa, y0, xb - xa + 1, y1 - y0); c.fill()
        col(c, "#FFFFFF", 0.12 * (1 - sh)); c.rectangle(xa, y0, (xb - xa) * 0.4, y1 - y0); c.fill()
    c.save(); c.rectangle(x0, y0, w, y1 - y0); c.clip()
    for k in range(int((y1 - y0) / 46) + 1):
        for j in range(int(w / 38) + 2):
            ell(c, x0 + (j + 0.5 * (k % 2)) * 38, y0 + 22 + k * 46, 5.5, 5.5, "#FFFFFF", 0.65)
    c.restore()
    rrect(c, x0, y1 - 8, w, 10, 4, mixc(color, "#7A3A66", 0.4))


def pamuk_bed(c, x, y, s, t):
    """yatakta uyuyan Pamuk: (x,y) = Pamuk'un ayak noktasi (yatay yatarken sag uc). yastik + yorgan dahil"""
    k = s / 0.95
    ball(c, x - 168 * k, y - 8 * k, 66 * k, 32 * k, "#FFFFFF", "#FFFFFF", "#DCD8F0")
    c.save(); c.translate(x, y); c.rotate(-1.38)
    pamuk(c, 0, 0, s, t, "sleep", "belly", 0, shade=False)
    c.restore()
    br = 1 + 0.012 * math.sin(t * 1.2)
    c.save(); c.translate(0, y + 42 * k); c.scale(1, br); c.translate(0, -(y + 42 * k))
    quilt(c, x - 95 * k, y - 88 * k, 325 * k, 130 * k, t)
    c.restore()
