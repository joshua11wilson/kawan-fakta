"""Episode 002 — Pisang itu buah beri, stroberi bukan!
Sumber: Live Science (Judy Jernstedt, UC Davis); CNBC Indonesia (4 Sep 2025); Wikipedia "Berry (botany)".
"""
from kf_lib import *

TITLE = "Pisang Itu Buah Beri, Stroberi Bukan!"
SLUG = "002-pisang-beri"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tumbuhan"

LINES = [
 "Coba tebak, mana yang termasuk buah beri: stroberi, atau pisang?",
 "Jawabannya bikin kaget. Pisang itu buah beri, sedangkan stroberi, bukan!",
 "Menurut ilmu botani, buah beri harus tumbuh dari satu bunga dengan satu bakal buah, dan bijinya ada di dalam daging buah.",
 "Pisang lolos semua syarat. Bintik hitam kecil di tengah pisang itu, sebenarnya sisa bijinya.",
 "Stroberi justru gagal. Dagingnya tumbuh dari pangkal bunga, dan bintik di kulitnya itu, ternyata buah-buah kecil berisi biji!",
 "Bonus: tomat, anggur, terong, cabai, bahkan semangka, semuanya termasuk buah beri.",
 "Jadi, nama nggak selalu menentukan isi. Follow untuk fakta seru setiap hari!",
]
MIN_DUR = [3.8, 4.0, 5.5, 5.0, 5.5, 5.0, 4.8]

TEXTS = [
 [(0, ["Mana yang termasuk", "*buah* *beri?*"]), (0.55, ["*Stroberi*", "atau *pisang?*"])],
 [(0, ["Jawabannya..."]), (0.3, ["*Pisang* = buah beri", "*Stroberi* = bukan!"])],
 [(0, ["Syarat buah beri:", "*1* *bunga,* *1* *bakal* *buah*"]), (0.6, ["biji ada *di* *dalam*", "daging buah"])],
 [(0, ["Pisang *lolos* semua", "syaratnya!"]), (0.4, ["Bintik hitam di tengah", "= *sisa* *biji*"])],
 [(0, ["Stroberi *gagal!*", "Dagingnya dari *pangkal* *bunga*"]), (0.5, ["Bintik di kulitnya", "= *buah* *kecil* berisi biji!"])],
 [(0, ["*Bonus:* ini semua", "juga *buah* *beri!*"])],
 [(0, ["Nama nggak selalu", "menentukan *isi*"]), (0.5, ["Follow untuk *fakta* *seru*", "*setiap* *hari!*"])],
]
B2 = 0.0

BANANA = "#FFE066"; BANANA_D = "#E0B020"; STRAW = "#F2485B"; STRAW_D = "#B8233A"; LEAF = "#5FC45A"

# ---------- gambar ----------
def face(ctx, mood="happy", eye_dx=0.28, y=0.0, a=1.0):
    ctx.set_source_rgba(*hexc(NAVY1, a))
    if mood == "happy":
        ctx.set_line_width(0.06); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for ex in (-eye_dx, eye_dx):
            ctx.arc(ex, y, 0.09, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
        ctx.arc(0, y + 0.12, 0.15, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    else:
        for ex in (-eye_dx, eye_dx):
            ctx.set_source_rgba(1, 1, 1, a); ctx.arc(ex, y, 0.12, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.arc(ex, y + 0.02, 0.06, 0, 2 * math.pi); ctx.fill()
        ctx.set_source_rgba(*hexc(NAVY1, a))
        if mood == "shock":
            ctx.arc(0, y + 0.28, 0.09, 0, 2 * math.pi); ctx.fill()
        else:
            ctx.set_line_width(0.05); ctx.arc(0, y + 0.18, 0.1, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    for ex in (-eye_dx - 0.1, eye_dx + 0.1):
        ctx.arc(ex, y + 0.16, 0.07, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.5 * a); ctx.fill()

def banana(ctx, cx, cy, s, gt, mood="happy", rot=0.0, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot + 0.04 * math.sin(gt * 3)); ctx.scale(s, s)
    ctx.move_to(-0.95, -0.55)
    ctx.curve_to(-0.6, 0.12, 0.6, 0.12, 0.95, -0.55)
    ctx.curve_to(0.98, -0.6, 1.02, -0.5, 0.98, -0.42)
    ctx.curve_to(0.8, 1.15, -0.8, 1.15, -0.98, -0.42)
    ctx.curve_to(-1.02, -0.5, -0.98, -0.6, -0.95, -0.55)
    ctx.close_path()
    g = cairo.LinearGradient(0, -0.4, 0, 0.8)
    g.add_color_stop_rgba(0, *hexc("#FFF1A0", a)); g.add_color_stop_rgba(1, *hexc(BANANA_D, a))
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#9C7A10", a)); ctx.set_line_width(0.035); ctx.stroke()
    for x in (-0.97, 0.97):
        ctx.arc(x, -0.5, 0.06, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#5D4310", a)); ctx.fill()
    ctx.save(); ctx.translate(0, 0.42); ctx.scale(0.8, 0.8); face(ctx, mood, a=a); ctx.restore()
    ctx.restore()

def strawberry(ctx, cx, cy, s, gt, mood="happy", glow=0.0, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(0.04 * math.sin(gt * 3 + 1)); ctx.scale(s, s)
    ctx.move_to(0, 1.0)
    ctx.curve_to(-0.6, 0.7, -0.95, 0.1, -0.85, -0.35)
    ctx.curve_to(-0.75, -0.75, 0.75, -0.75, 0.85, -0.35)
    ctx.curve_to(0.95, 0.1, 0.6, 0.7, 0, 1.0); ctx.close_path()
    g = cairo.RadialGradient(-0.3, -0.3, 0.05, 0, 0, 1.1)
    g.add_color_stop_rgba(0, *hexc("#FF7A86", a)); g.add_color_stop_rgba(1, *hexc(STRAW_D, a))
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#8A1328", a)); ctx.set_line_width(0.035); ctx.stroke()
    random.seed(12)
    for _ in range(16):
        x = random.uniform(-0.65, 0.65); y = random.uniform(-0.35, 0.75)
        if abs(x) > 0.75 - 0.45 * max(0, y): continue
        if abs(x) < 0.45 and -0.1 < y < 0.45: continue
        r = 0.035 + 0.03 * glow * (0.5 + 0.5 * math.sin(gt * 6 + x * 9))
        if glow > 0:
            ctx.arc(x, y, r * 2.5, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.9, 0.3, 0.35 * glow * a); ctx.fill()
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.5); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    for k in range(5):
        ang = -math.pi / 2 + (k - 2) * 0.45
        ctx.save(); ctx.translate(0, -0.62); ctx.rotate(ang + math.pi / 2)
        ctx.move_to(0, 0); ctx.curve_to(0.12, -0.15, 0.1, -0.35, 0, -0.42); ctx.curve_to(-0.1, -0.35, -0.12, -0.15, 0, 0)
        ctx.set_source_rgba(*hexc(LEAF, a)); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(0, 0.12); ctx.scale(0.8, 0.8); face(ctx, mood, eye_dx=0.26, a=a); ctx.restore()
    ctx.restore()

def badge(ctx, x, y, r, ok, a):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(GREEN if ok else "#FF4D6D", a)); ctx.fill()
    ctx.set_line_width(r * 0.22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(1, 1, 1, a)
    if ok:
        ctx.move_to(x - r * 0.45, y + r * 0.02); ctx.line_to(x - r * 0.1, y + r * 0.38); ctx.line_to(x + r * 0.5, y - r * 0.35)
    else:
        q = r * 0.4
        ctx.move_to(x - q, y - q); ctx.line_to(x + q, y + q); ctx.move_to(x + q, y - q); ctx.line_to(x - q, y + q)
    ctx.stroke()

def flower(ctx, cx, cy, s, gt, a=1.0, glow=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.set_source_rgba(*hexc(LEAF, a)); ctx.set_line_width(0.08); ctx.move_to(0, 0.3); ctx.line_to(0, 1.3); ctx.stroke()
    for k in range(5):
        ctx.save(); ctx.rotate(k * 2 * math.pi / 5 + 0.1 * math.sin(gt))
        ctx.save(); ctx.translate(0, -0.48); ctx.scale(0.3, 0.45); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc("#FFB3C7", a)); ctx.fill(); ctx.restore()
    if glow > 0:
        ctx.arc(0, 0, 0.42, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.9, 0.3, 0.4 * glow * a); ctx.fill()
    ctx.arc(0, 0, 0.25, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.restore()

def fruit_section(ctx, cx, cy, s, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#7B3FA0", a)); ctx.fill()
    ctx.arc(0, 0, 0.88, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#C9A0E8", a)); ctx.fill()
    ctx.arc(0, 0, 0.45, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#E8D5F7", a)); ctx.fill()
    for k in range(6):
        ang = k * math.pi / 3
        ctx.save(); ctx.translate(0.27 * math.cos(ang), 0.27 * math.sin(ang)); ctx.rotate(ang); ctx.scale(1, 0.6)
        ctx.arc(0, 0, 0.08, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.fill()
    ctx.restore()

def banana_slice(ctx, cx, cy, s, gt, glow=0.0, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(BANANA, a)); ctx.fill()
    ctx.arc(0, 0, 0.9, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FFF6D5", a)); ctx.fill()
    ctx.set_line_width(0.03); ctx.set_source_rgba(*hexc("#E8D7A0", a))
    for k in range(3):
        ang = k * 2 * math.pi / 3 - math.pi / 2
        ctx.move_to(0, 0); ctx.line_to(0.35 * math.cos(ang), 0.35 * math.sin(ang)); ctx.stroke()
    for k in range(9):
        ang = k * 2 * math.pi / 9; r = 0.18 + 0.06 * (k % 2)
        x, y = r * math.cos(ang), r * math.sin(ang)
        if glow > 0:
            ctx.arc(x, y, 0.08 + 0.02 * math.sin(gt * 6 + k), 0, 2 * math.pi); ctx.set_source_rgba(1, 0.85, 0.2, 0.5 * glow * a); ctx.fill()
        ctx.arc(x, y, 0.035, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#3A2A12", a)); ctx.fill()
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, a, col=WHITE):
    ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(col, a))
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x1, y1); ctx.line_to(x1 - 34 * math.cos(ang - 0.5), y1 - 34 * math.sin(ang - 0.5))
    ctx.move_to(x1, y1); ctx.line_to(x1 - 34 * math.cos(ang + 0.5), y1 - 34 * math.sin(ang + 0.5)); ctx.stroke()

def label(ctx, txt, x, y, size, col, a):
    set_font(ctx, size); e = ctx.text_extents(txt)
    ctx.move_to(x - e.x_advance / 2, y); ctx.text_path(txt)
    ctx.set_source_rgba(*hexc(NAVY1, 0.9 * a)); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def tomato(ctx, x, y, r, a):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#E8412C", a)); ctx.fill()
    for k in range(5):
        ang = -math.pi / 2 + (k - 2) * 0.5
        ctx.move_to(x, y - r * 0.85); ctx.line_to(x + r * 0.45 * math.cos(ang + math.pi / 2 - 1.57 + 1.57), y - r * 0.85 + r * 0.25 * math.sin(k))
    ctx.set_line_width(r * 0.12); ctx.set_source_rgba(*hexc(LEAF, a)); ctx.stroke()

def grapes(ctx, x, y, r, a):
    for i, (dx, dy) in enumerate([(-1, -1), (0, -1), (1, -1), (-0.5, 0), (0.5, 0), (0, 1)]):
        ctx.arc(x + dx * r * 0.6, y + dy * r * 0.55, r * 0.34, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#8E5BD9", a)); ctx.fill()
    ctx.set_line_width(r * 0.1); ctx.set_source_rgba(*hexc("#6D4C41", a)); ctx.move_to(x, y - r * 0.9); ctx.line_to(x + r * 0.2, y - r * 1.3); ctx.stroke()

def eggplant(ctx, x, y, r, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.5); ctx.scale(r, r)
    ctx.move_to(0, -0.8); ctx.curve_to(0.5, -0.6, 0.7, 0.4, 0.35, 0.9); ctx.curve_to(0.1, 1.15, -0.4, 1.05, -0.5, 0.7)
    ctx.curve_to(-0.6, 0.2, -0.35, -0.6, 0, -0.8); ctx.close_path(); ctx.set_source_rgba(*hexc("#5B2A86", a)); ctx.fill()
    ctx.arc(0, -0.85, 0.22, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(LEAF, a)); ctx.fill()
    ctx.restore()

def chili(ctx, x, y, r, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.6); ctx.scale(r, r)
    ctx.move_to(-0.25, -0.8); ctx.curve_to(0.3, -0.7, 0.3, 0.3, 0.05, 1.0); ctx.curve_to(-0.1, 0.4, -0.35, -0.3, -0.25, -0.8)
    ctx.set_source_rgba(*hexc("#E53935", a)); ctx.fill()
    ctx.move_to(-0.25, -0.8); ctx.line_to(-0.1, -1.05); ctx.set_line_width(0.12); ctx.set_source_rgba(*hexc(LEAF, a)); ctx.stroke()
    ctx.restore()

def watermelon(ctx, x, y, r, a):
    ctx.move_to(x - r, y - r * 0.3); ctx.arc_negative(x, y - r * 0.3, r, math.pi, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc("#2E8B3E", a)); ctx.fill()
    ctx.move_to(x - r * 0.85, y - r * 0.3); ctx.arc_negative(x, y - r * 0.3, r * 0.85, math.pi, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc("#FF5C70", a)); ctx.fill()
    for k in range(5):
        ang = math.pi * (0.2 + 0.15 * k)
        ctx.arc(x + r * 0.5 * math.cos(ang), y - r * 0.3 + r * 0.5 * math.sin(ang), r * 0.05, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.fill()

# ---------- adegan ----------
def s1(ctx, t, gt):
    pa = ease_back(prog(t, 0, 0.5)); pb = ease_back(prog(t, 0.25, 0.75))
    banana(ctx, 270, 760 + 10 * math.sin(gt * 3), 210 * pa + 1, gt, "think", rot=-0.3)
    strawberry(ctx, 790, 780 + 10 * math.sin(gt * 3 + 1), 200 * pb + 1, gt, "think")
    va = ease_back(prog(t, 0.6, 1.0))
    if va > 0:
        ctx.save(); ctx.translate(W / 2 - 15, 790); ctx.scale(va, va)
        ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        set_font(ctx, 60); e = ctx.text_extents("VS"); ctx.move_to(-e.x_advance / 2, 22); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text("VS")
        ctx.restore()
    qa = prog(t, 1.0, 1.4)
    for x in (300, 790):
        label(ctx, "?", x + 120, 540 + 12 * math.sin(gt * 5 + x), 110, YELLOW, qa)

def s2(ctx, t, gt):
    rev = prog(t, B2 - 0.1, B2 + 0.4)
    banana(ctx, 290, 760, 210 * (1 + 0.12 * ease_back(rev)), gt, "happy" if rev > 0.5 else "think", rot=-0.3)
    strawberry(ctx, 790, 790, 200 * (1 - 0.12 * rev), gt, "shock" if rev > 0.5 else "think")
    if rev > 0:
        badge(ctx, 300, 560, 70 * ease_back(rev), True, 1)
        badge(ctx, 790, 560, 70 * ease_back(rev), False, 1)
        label(ctx, "BERI", 300, 1060, 64, GREEN, rev)
        label(ctx, "BUKAN BERI", 790, 1060, 56, "#FF6B81", rev)
    if rev > 0.3:
        random.seed(2)
        for i in range(18):
            ph = (gt * 0.6 + random.random()) % 1
            ctx.arc(150 + random.random() * 300, 450 + ph * 650, 8, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(random.choice([YELLOW, CYAN, PINK, GREEN]), 1 - ph)); ctx.fill()

def s3(ctx, t, gt):
    fa = ease_back(prog(t, 0, 0.5))
    flower(ctx, 300, 700, 180 * fa + 1, gt, glow=prog(t, 1.0, 1.6))
    la = prog(t, 0.9, 1.3)
    if la > 0:
        label(ctx, "1 bunga", 300, 470, 46, WHITE, la)
        arrow(ctx, 330, 760, 330, 990, 0)
    aa = prog(t, B2 - 0.4, B2)
    if aa > 0:
        arrow(ctx, 520, 720, 640, 720, aa, YELLOW)
    ra = ease_back(prog(t, B2, B2 + 0.5))
    if ra > 0:
        fruit_section(ctx, 820, 720, 190 * ra + 1)
        label(ctx, "biji di dalam", 820, 980, 46, YELLOW, prog(t, B2 + 0.3, B2 + 0.7))
    label(ctx, "1 bakal buah", 300, 1010, 46, YELLOW, prog(t, 1.4, 1.8))

def s4(ctx, t, gt):
    ba = ease_back(prog(t, 0, 0.5))
    banana(ctx, 320, 690, 190 * ba + 1, gt, "happy", rot=-0.25)
    for k in range(3):
        ca = ease_back(prog(t, 0.4 + k * 0.25, 0.7 + k * 0.25))
        if ca > 0:
            badge(ctx, 180 + k * 150, 950, 46 * ca, True, 1)
    sa = ease_back(prog(t, B2 - 0.3, B2 + 0.3))
    if sa > 0:
        banana_slice(ctx, 790, 690, 220 * sa + 1, gt, glow=prog(t, B2 + 0.3, B2 + 0.8))
        la = prog(t, B2 + 0.5, B2 + 0.9)
        if la > 0:
            arrow(ctx, 790, 960, 790, 790, la, YELLOW)
            label(ctx, "sisa biji", 790, 1010, 50, YELLOW, la)

def s5(ctx, t, gt):
    sa = ease_back(prog(t, 0, 0.5))
    glow = prog(t, B2, B2 + 0.6)
    strawberry(ctx, 430, 760, 280 * sa + 1, gt, "shock", glow=glow)
    badge(ctx, 650, 470, 60 * ease_back(prog(t, 0.4, 0.8)), False, 1)
    za = ease_back(prog(t, B2 + 0.5, B2 + 1.1))
    if za > 0:
        x, y = 830, 900
        arrow(ctx, 560, 860, x - 110, y - 20, prog(t, B2 + 0.4, B2 + 0.8), YELLOW)
        ctx.arc(x, y, 100 * za, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
        ctx.set_line_width(6); ctx.set_source_rgba(*hexc(YELLOW)); ctx.arc(x, y, 100 * za, 0, 2 * math.pi); ctx.stroke()
        ctx.save(); ctx.translate(x, y); ctx.scale(za, za * 1.4)
        ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        ctx.arc(0, 4, 18, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#8D6E1A")); ctx.fill()
        ctx.restore()
        label(ctx, "buah kecil", x, y + 160, 44, WHITE, za)
        label(ctx, "+ biji", x, y + 210, 44, YELLOW, za)

def s6(ctx, t, gt):
    items = [(tomato, 260, 640, 100, "tomat"), (grapes, 540, 620, 110, "anggur"), (eggplant, 820, 640, 120, "terong"),
             (chili, 360, 960, 110, "cabai"), (watermelon, 720, 980, 130, "semangka")]
    for k, (fn, x, y, r, name) in enumerate(items):
        a = ease_back(prog(t, 0.3 + k * 0.45, 0.7 + k * 0.45))
        if a <= 0: continue
        bob = 8 * math.sin(gt * 3 + k)
        ctx.save(); ctx.translate(x, y + bob); ctx.scale(a, a); fn(ctx, 0, 0, r, 1); ctx.restore()
        label(ctx, name, x, y + r + 60, 40, WHITE, min(1, a))
        badge(ctx, x + r * 0.8, y - r * 0.8, 28 * a, True, 1)
    sa = ease_back(prog(t, 0.0, 0.4))
    ctx.save(); ctx.translate(W / 2, 430); ctx.rotate(-0.04); ctx.scale(sa, sa)
    set_font(ctx, 52); txt = "FAKTA BONUS"; e = ctx.text_extents(txt)
    rounded_rect(ctx, -e.x_advance / 2 - 28, -50, e.x_advance + 56, 78, 39); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, 10); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
    ctx.restore()

def s7(ctx, t, gt):
    pa = ease_back(prog(t, 0, 0.5))
    j = abs(math.sin(gt * 4)) * 30
    banana(ctx, 330, 780 - j, 200 * pa + 1, gt, "happy", rot=-0.3)
    strawberry(ctx, 760, 800 - abs(math.sin(gt * 4 + 1.2)) * 30, 180 * pa + 1, gt, "happy")
    random.seed(4)
    for i in range(24):
        ph = (gt * 0.5 + random.random()) % 1
        ctx.arc(random.random() * W, 420 + ph * 700, 7, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(random.choice([YELLOW, CYAN, PINK, GREEN]), (1 - ph) * prog(t, 0.3, 0.8))); ctx.fill()

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Coba tebak: mana yang buah beri, stroberi atau pisang? 🍓🍌

Jawabannya: PISANG! Menurut ilmu botani, buah beri harus tumbuh dari satu bunga dengan satu bakal buah, dan bijinya ada di dalam daging buah. Pisang lolos semua syarat — bintik hitam kecil di tengahnya itu sebenarnya sisa biji.

Stroberi justru bukan beri sejati. Dagingnya tumbuh dari pangkal bunga, dan "bintik" di kulitnya itu ternyata buah-buah kecil yang masing-masing berisi biji! 🤯

🍅 Fakta bonus: tomat, anggur, terong, cabai, bahkan semangka juga termasuk buah beri.

👉 Kamu tim kaget atau udah tahu dari dulu? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta seru setiap hari! Bagikan ke teman yang suka stroberi 🍓

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #pisang #stroberi #botani #reelsindonesia"""
