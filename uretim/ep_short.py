import sys; sys.path.insert(0, '/home/claude/scripts')
from kit import *
from ep_long import popk, RAINBOW

W, H = 720, 1280

def vmeadow(f, t, sky=("#7EC8FF", "#D4F0FF")):
    c = f.c
    vgrad(f, [(0, sky[0]), (1, sky[1])], 0, f.H * 0.62)
    hill(f, f.H * 0.6, 22, 0.009, 1.0, "#7AD56B"); hill(f, f.H * 0.72, 18, 0.012, 3.0, "#58BE55")
    for fx, fy, pc in ((0.08, 0.84, "#FF6B8B"), (0.9, 0.9, "#FFFFFF"), (0.2, 0.95, "#FFD93B"), (0.78, 0.97, "#C084FC")):
        flower(c, f.W * fx, f.H * fy, 1.6, pc, t)

# ---------- S1: hangi balon ----------
def s1(f, t, dur, cues):
    c = f.c
    vmeadow(f, t); sun(c, 600, 120, 44, t); clouds(f, t, 3, 330, 18, 1.1)
    rainbow_text(c, "Hangi balon?", 360, 150, 80 * popk(t, 0.1), ["#FF6B8B", "#3B82F6", "#F5B800"], "#FFFFFF", 9)
    cols = [("#E8283C", "Kırmızı"), ("#2F7BFF", "Mavi"), ("#F5B800", "Sarı")]
    xs = [125, 360, 595]
    hits = {1: cues[2], 2: cues[4]}
    for i, (cc, nm) in enumerate(cols):
        k = popk(t, 0.2 + i * 0.2, 0.6)
        y = 640 + math.sin(t * 1.8 + i * 1.3) * 22
        h = hits.get(i); b = 0
        if h is not None and t > h:
            b = abs(math.sin((t - h) * 6)) * 46 * (1 - seg(t, h, h + 1.6) * 0.8)
        if k > 0.02:
            balloon(c, xs[i], y - b, 1.9 * k, cc, t, slen=0.5)
        if h is not None and t > h:
            text(c, nm, xs[i], y - 170 - b, 54 * popk(t, h, 0.4), cc, "#FFFFFF", 7)
    for lo, hi, nm, cc in ((cues[1], cues[2], "Mavi?", "#2F7BFF"), (cues[3], cues[4], "Sarı?", "#F5B800")):
        if lo < t < hi:
            text(c, nm, 360, 330, 130 * popk(t, lo, 0.35), cc, "#FFFFFF", 10)
    bunny(f, 360, 1235, 1.45, t, hop=abs(math.sin(t * 6)) * 24 if (cues[2] < t < cues[2] + 1.5 or t > cues[4]) else 0,
          wave=1 if t > cues[4] else 0, mouth=mouth(t, cues))

S1 = Scene(["Haydi çocuklar, balonları bulalım!", "Hangi balon mavi?", "İşte! Bu balon mavi!", "Peki hangi balon sarı?", "Evet! Bu balon sarı!"], s1,
           [0.3, 2.2, 0.7, 2.2, 0.2], sfx=[(2, "ding"), (4, "ding")], tail=1.0, name="balloons")

# ---------- S2: kuşları say ----------
def s2(f, t, dur, cues):
    c = f.c
    vgrad(f, [(0, "#8FD3FF"), (1, "#DDF3FF")]); sun(c, 120, 150, 50, t); clouds(f, t, 3, 260, 16, 1.2)
    hill(f, f.H * 0.8, 20, 0.01, 2.0, "#7AD56B"); hill(f, f.H * 0.88, 16, 0.012, 1.0, "#58BE55")
    # branch
    rrect(c, -20, 770, f.W + 40, 46, 22, "#8D5A32", 1, "#00000022", 4)
    for lx in (60, 300, 600):
        ell(c, lx, 770 + math.sin(t * 1.3 + lx) * 2, 70, 36, "#3FAE57", 1, "#2E8A43", 3)
    rainbow_text(c, "Kaç kuş var?", 360, 150, 84 * popk(t, 0.1), ["#FF6B8B", "#3B82F6", "#F5B800", "#3FB950"], "#FFFFFF", 9)
    tx = [150, 360, 570]; bc = ["#FF6B6B", "#3B82F6", "#FFD93B"]
    land = [cues[2], cues[3], cues[4]]; leave = cues[6]
    for i in range(3):
        a = land[i] - 1.2
        if t < a:
            continue
        p = ease_out(seg(t, a, land[i]))
        sx = -120 if i % 2 == 0 else f.W + 120
        x = lerp(sx, tx[i], p); y = lerp(300, 735, p) - math.sin(p * math.pi) * 120
        flying = p < 1
        if t > leave:
            q = ease_io(seg(t, leave, leave + 2.0)); x += q * (700 if i % 2 == 0 else -700) * (1 if i % 2 == 0 else 1); y -= q * 650; flying = True
        flip = (sx > 0) if t <= leave else (i % 2 == 1)
        if t > leave:
            flip = (i % 2 == 1)
        bird(f, x, y - (0 if flying else 8) + (0 if flying else math.sin(t * 3 + i) * 3), 1.85, bc[i], t, flap=flying, flip=flip)
    n = sum(1 for lt in land if t >= lt)
    if n and t < leave:
        text(c, str(n), 360, 430, 220 * (1 + 0.25 * max(0, 1 - (t - land[n - 1]) * 4)), "#FFFFFF", "#2D6CDF", 13)
    if cues[1] < t < cues[2] - 0.6:
        pass
    bunny(f, 360, 1235, 1.3, t, hop=0, wave=1 if t > cues[5] else 0, mouth=mouth(t, cues))
    if t > cues[5] and t < leave:
        sparkles(f, t, 360, 600, 330, 8, "#FFE066", 18, seed=3)

S2 = Scene(["Dalın üstünde kaç kuş var?", "Birlikte sayalım!", "Bir,", "iki,", "üç!", "Üç kuş var!", "Güle güle kuşlar!"], s2,
           [0.3, 2.0, 0.4, 0.4, 0.4, 0.7, 0.2], lead=0.6, tail=2.0, sfx=[(2, "pop"), (3, "pop"), (4, "pop"), (5, "ding")], name="birds")

# ---------- S3: pamuk nerede ----------
def s3(f, t, dur, cues):
    c = f.c
    vmeadow(f, t); sun(c, 110, 130, 46, t); clouds(f, t, 3, 280, 15, 1.1)
    rainbow_text(c, "Pamuk nerede?", 360, 150, 68 * popk(t, 0.1), ["#FF6B8B", "#3B82F6", "#FF8A1F", "#3FB950"], "#FFFFFF", 9)
    reveal = cues[4]
    # bunny hidden behind bush (right); rises at reveal
    up = ease_out(seg(t, reveal, reveal + 0.5))
    by = lerp(1290, 1010, up) if t >= reveal else 1290 + math.sin(t * 2) * 3
    if t >= reveal:
        by = 1010 - abs(math.sin((t - reveal) * 5)) * 30 * (1 - seg(t, reveal + 0.5, reveal + 2.5))
    bunny(f, 520, by, 1.35, t, wave=1 if t >= reveal else 0, mouth=mouth(t, cues) if t >= reveal else 0, hop=0)
    # tree (left) and bush (right) and rock
    tree(c, 205, 1060, 1.9, t)
    ell(c, 450, 1060, 120, 96, "#3FAE57", 1, "#2E8A43", 4); ell(c, 560, 1040, 130, 104, "#48BC62", 1, "#2E8A43", 4); ell(c, 650, 1070, 90, 80, "#3FAE57", 1, "#2E8A43", 4)
    ell(c, 330, 1130, 80, 46, "#9AA0AD", 1, "#6C7280", 4)
    if cues[1] < t < cues[2]:
        text(c, "?", 205, 640, 140 * popk(t, cues[1], 0.3), "#FFFFFF", "#2D6CDF", 10)
    if cues[2] <= t < cues[3] + 0.3:
        text(c, "✗", 205, 640, 120 * popk(t, cues[2], 0.3), "#E8283C", "#FFFFFF", 8)
    if cues[3] < t < reveal:
        text(c, "?", 560, 800, 140 * popk(t, cues[3], 0.3), "#FFFFFF", "#2D6CDF", 10)
    if t >= reveal:
        text(c, "Buldun!", 360, 360, 110 * popk(t, reveal + 0.2, 0.5), "#FF6B8B", "#FFFFFF", 10)
        sparkles(f, t, 520, 800, 260, 10, "#FFE066", 18, seed=7)

S3 = Scene(["Tavşan Pamuk saklambaç oynuyor!", "Pamuk nerede? Ağacın arkasında mı?", "Hayır! Burada değil.", "Çalının arkasında mı?", "Evet! İşte Pamuk! Buldun beni!"], s3,
           [0.3, 2.2, 0.5, 2.2, 0.2], tail=1.8, sfx=[(2, "boing"), (4, "ding")], name="hide")

SH = [S1, S2, S3]
