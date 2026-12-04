"""Episode 008 — Gurita punya 3 jantung & darah biru.
Sumber: Smithsonian Magazine "Ten Wild Facts About Octopuses" (dua jantung memompa darah lewat insang,
jantung ketiga mengalirkan darah kaya oksigen ke organ & otot; jantung ketiga berhenti berdetak saat gurita
berenang, menjelaskan kegemarannya merayap; darah berbasis hemosianin yang mengandung tembaga, bukan hemoglobin
berbasis besi; tembaga membuat darahnya tampak biru);
Live Science "How many hearts does an octopus have?" (tiga jantung: jantung sistemik memompa darah beroksigen
ke tubuh, dua jantung branchial masing-masing memompa darah lewat satu insang; jantung gurita berhenti sebentar
saat berenang — Kirt Onthank; "copper-rich blue blood").
"""
from kf_lib import *

TITLE = "Hewan Apa yang Punya 3 Jantung & Darah Biru?"
SLUG = "008-gurita"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Hewan"

LINES = [
 "Hewan apa yang punya tiga jantung, dan darahnya biru?",
 "Jawabannya, gurita! Dua jantung kecilnya, khusus memompa darah lewat insang.",
 "Jantung ketiga, mengalirkan darah kaya oksigen, ke seluruh tubuh.",
 "Darahnya biru, karena pakai tembaga. Bukan besi, seperti darah kita.",
 "Anehnya, jantung utamanya berhenti sebentar, setiap kali gurita berenang!",
 "Makanya, gurita lebih suka merayap di dasar laut, daripada berenang.",
 "Kirim ke temanmu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.4, 4.2, 4.0, 4.2, 4.2, 4.0, 4.0]

TEXTS = [
 [(0, ["Punya *3* *jantung*", "& darah *biru?*"])],
 [(0, ["Jawabannya:", "*GURITA!*"]), (0.45, ["*2* jantung kecil", "pompa darah ke *insang*"])],
 [(0, ["Jantung *ketiga*"]), (0.35, ["alirkan darah *kaya* *oksigen*", "ke *seluruh* *tubuh*"])],
 [(0, ["Darahnya *biru*", "karena *tembaga*"]), (0.55, ["bukan *besi*", "seperti darah kita"])],
 [(0, ["Jantung utamanya..."]), (0.4, ["*BERHENTI* sebentar", "saat *berenang!*"])],
 [(0, ["Makanya gurita", "lebih suka *merayap*"]), (0.5, ["di *dasar* *laut*", "daripada berenang"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Jadi, hewan dengan", "*3* *jantung?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta laut!"

OCT = "#B565A7"; OCT_D = "#8E4A86"; OCT_L = "#D58ACB"
HEART = "#FF5C7A"; BLUEB = "#3B8FE0"; SAND = "#E8C07A"; SAND_D = "#C99D56"; RED = "#E0303A"

# ---------- gambar ----------
def label(ctx, txt, x, y, size, col, a):
    if a <= 0: return
    set_font(ctx, size); e = ctx.text_extents(txt)
    ctx.move_to(x - e.x_advance / 2, y); ctx.text_path(txt)
    ctx.set_source_rgba(*hexc(NAVY1, 0.9 * a)); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def pill(ctx, txt, x, y, size, bg, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(rot)
    set_font(ctx, size); e = ctx.text_extents(txt)
    w = e.x_advance + size * 0.9; h = size * 1.55
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, size * 0.36); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
    ctx.restore()

def heart(ctx, x, y, s, col=HEART, a=1.0, beat=0.0, mood=None):
    """Hati kartun; beat 0..1 membesarkan sedikit."""
    if a <= 0 or s <= 0.5: return
    k = s * (1 + 0.12 * beat)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.move_to(0, 0.75)
    ctx.curve_to(-0.15, 0.6, -1.0, 0.1, -1.0, -0.35)
    ctx.curve_to(-1.0, -0.8, -0.35, -1.0, 0, -0.55)
    ctx.curve_to(0.35, -1.0, 1.0, -0.8, 1.0, -0.35)
    ctx.curve_to(1.0, 0.1, 0.15, 0.6, 0, 0.75); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1, 0.6 * a)); ctx.set_line_width(0.08); ctx.stroke()
    ctx.arc(-0.5, -0.45, 0.14, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.fill()
    if mood:
        ctx.set_source_rgba(*hexc(NAVY1, a))
        if mood == "sleep":
            ctx.set_line_width(0.07); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for ex in (-0.3, 0.3):
                ctx.move_to(ex - 0.12, -0.15); ctx.line_to(ex + 0.12, -0.15); ctx.stroke()
            ctx.arc(0, 0.15, 0.08, 0, 2 * math.pi); ctx.stroke()
        else:
            for ex in (-0.3, 0.3):
                ctx.arc(ex, -0.15, 0.09, 0, 2 * math.pi); ctx.fill()
            ctx.set_line_width(0.07); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.arc(0, 0.05, 0.16, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    ctx.restore()

def blood_drop(ctx, x, y, r, col, a=1.0, mood="happy"):
    if a <= 0 or r <= 1: return
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, -r * 1.6); ctx.curve_to(r * 0.5, -r * 0.8, r, -r * 0.3, r, r * 0.2)
    ctx.arc(0, r * 0.2, r, 0, math.pi); ctx.curve_to(-r, -r * 0.3, -r * 0.5, -r * 0.8, 0, -r * 1.6)
    ctx.close_path(); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.arc(-r * 0.4, -r * 0.2, r * 0.18, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1, a))
    for ex in (-0.32, 0.32):
        ctx.arc(ex * r, r * 0.2, r * 0.1, 0, 2 * math.pi); ctx.fill()
    ctx.set_line_width(r * 0.08); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "happy":
        ctx.arc(0, r * 0.35, r * 0.2, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    else:
        ctx.arc(0, r * 0.6, r * 0.2, 1.15 * math.pi, 1.85 * math.pi); ctx.stroke()
    ctx.restore()

def element(ctx, x, y, s, sym, name, col, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    rounded_rect(ctx, -s / 2, -s / 2, s, s, s * 0.14); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    set_font(ctx, s * 0.45); e = ctx.text_extents(sym)
    ctx.move_to(-e.x_advance / 2, s * 0.08); ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.show_text(sym)
    set_font(ctx, s * 0.15); e = ctx.text_extents(name)
    ctx.move_to(-e.x_advance / 2, s * 0.36); ctx.show_text(name)
    ctx.restore()

def octopus(ctx, x, y, s, gt, mood="happy", show_hearts=0.0, beat=(0, 0, 0), blink=True, legs="wave", stopped=False):
    """Gurita kartun. (x,y) = pusat kepala. show_hearts 0..1 menampilkan 3 jantung di badan."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    # tentakel
    for i in range(8):
        base = -0.75 + i * (1.5 / 7)
        ph = gt * 3 + i * 0.8
        ctx.new_path(); ctx.move_to(base * 0.8, 0.45)
        pts = []
        for j in range(1, 11):
            u = j / 10
            if legs == "swim":
                dx = base * (0.6 + 0.5 * u) + 0.06 * math.sin(ph + u * 4)
                dy = 0.45 + u * 1.35
            elif legs == "crawl":
                spread = base * (1.0 + 1.2 * u)
                dx = spread + 0.08 * math.sin(ph + u * 5)
                dy = 0.45 + u * 0.75 - 0.15 * u * u
            else:
                dx = base * (0.9 + 0.9 * u) + 0.12 * math.sin(ph + u * 5) * u
                dy = 0.45 + u * 1.05 + 0.08 * math.sin(ph * 0.7 + u * 3)
            pts.append((dx, dy))
        for (px, py) in pts: ctx.line_to(px, py)
        ctx.set_source_rgba(*hexc(OCT_D)); ctx.set_line_width(0.24); ctx.stroke_preserve()
        ctx.set_source_rgba(*hexc(OCT)); ctx.set_line_width(0.17); ctx.stroke()
        for (px, py) in pts[2:9:2]:
            ctx.arc(px, py, 0.035, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(OCT_L)); ctx.fill()
    # kepala (mantel)
    ctx.save(); ctx.scale(1.0, 1.15)
    ctx.arc(0, -0.15, 0.85, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(OCT)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(OCT_D)); ctx.set_line_width(0.05); ctx.stroke()
    ctx.arc(-0.35, -0.7, 0.18, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill()
    for (sx, sy, sr) in ((0.45, -0.75, 0.09), (0.55, -0.45, 0.06), (-0.55, -0.2, 0.07)):
        ctx.arc(sx, sy, sr, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(OCT_L)); ctx.fill()
    # wajah
    ey = 0.15
    for ex in (-0.3, 0.3):
        ctx.arc(ex, ey, 0.17, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
        bl = blink and (gt % 3.3) < 0.12
        if bl:
            ctx.move_to(ex - 0.12, ey); ctx.line_to(ex + 0.12, ey)
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05); ctx.stroke()
        else:
            r = 0.1 if mood != "shock" else 0.07
            ctx.arc(ex + 0.02, ey + 0.02, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ctx.arc(ex + 0.05, ey - 0.03, 0.035, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05)
    if mood == "shock":
        ctx.arc(0, 0.45, 0.08, 0, 2 * math.pi); ctx.fill()
    elif mood == "tired":
        ctx.move_to(-0.1, 0.45); ctx.curve_to(-0.03, 0.4, 0.03, 0.5, 0.1, 0.45); ctx.stroke()
    else:
        ctx.arc(0, 0.38, 0.12, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.5, 0.5):
        ctx.arc(ex, 0.38, 0.08, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55); ctx.fill()
    ctx.restore()
    if show_hearts > 0:
        # 2 jantung insang kiri-kanan, 1 jantung utama di tengah atas
        hs = show_hearts
        heart(ctx, x - 0.62 * s, y - 0.35 * s, 0.17 * s * hs, CYAN, 1, beat[0])
        heart(ctx, x + 0.62 * s, y - 0.35 * s, 0.17 * s * hs, CYAN, 1, beat[1])
        heart(ctx, x, y - 0.72 * s, 0.26 * s * hs, HEART if not stopped else "#C9A0AE", 1, beat[2],
              mood="sleep" if stopped else "happy")

def beats(gt, speed=5.0):
    return tuple(max(0, math.sin(gt * speed + k * 0.6)) ** 4 for k in range(3))

def bubbles(ctx, gt, n=8, a=0.5):
    for k in range(n):
        x = 90 + (k * 137) % 780
        y = 1200 - ((gt * 60 + k * 170) % 800)
        r = 8 + (k % 3) * 5
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CYAN, a)); ctx.set_line_width(3); ctx.stroke()

def hook_scene(ctx, gt, mood, qmarks=1.0):
    bubbles(ctx, gt)
    octopus(ctx, W / 2 - 40, 700 + 14 * math.sin(gt * 2), 230, gt, mood, 1.0, beats(gt))
    blood_drop(ctx, 140, 1080 + 10 * math.sin(gt * 3), 48, BLUEB, 1)
    blood_drop(ctx, 800, 1080 + 10 * math.sin(gt * 3 + 1), 48, BLUEB, 1)
    label(ctx, "?", 860, 470 + 12 * math.sin(gt * 5), 130, YELLOW, qmarks)
    label(ctx, "?", 110, 520 + 12 * math.sin(gt * 5 + 1.5), 100, PINK, qmarks)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt, "shock")
    pill(ctx, "x3", W / 2 + 110, 470, 46, YELLOW, 1, rot=0.08 * math.sin(gt * 3))

def s2(ctx, t, gt):
    bubbles(ctx, gt)
    octopus(ctx, W / 2 - 40, 720 + 10 * math.sin(gt * 2), 240, gt, "happy", 1.0, beats(gt))
    pill(ctx, "GURITA!", W / 2 - 40, 345, 58, YELLOW, ease_back(prog(t, 0.1, 0.5)), rot=0.05 * math.sin(gt * 3))
    g = prog(t, B2, B2 + 0.5)
    if g > 0:
        # sorot 2 jantung insang + label
        for sx in (-1, 1):
            hx = W / 2 - 40 + sx * 0.62 * 240; hy = 720 - 0.35 * 240
            ctx.new_path(); ctx.arc(hx, hy, 70 + 8 * math.sin(gt * 6), 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(YELLOW, 0.9 * g)); ctx.set_line_width(8); ctx.stroke()
            # insang (gelembung kecil biru) & panah
            gx = hx + sx * 150
            for k in range(3):
                ctx.arc(gx, hy - 40 + k * 40, 16, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CYAN, g)); ctx.fill()
            label(ctx, "insang", gx, hy + 100, 38, CYAN, g)
            px = hx + sx * (75 + 20 * ((gt * 1.5) % 1))
            ctx.move_to(px, hy); ctx.line_to(px + sx * 40, hy)
            ctx.set_source_rgba(*hexc(WHITE, g)); ctx.set_line_width(7); ctx.stroke()

def s3(ctx, t, gt):
    bubbles(ctx, gt)
    cx, cy = W / 2 - 40, 760
    octopus(ctx, cx, cy, 200, gt, "happy", 0.0, beats(gt))
    b = beats(gt, 6)[2]
    heart(ctx, cx, 470, 95 * ease_back(prog(t, 0.0, 0.4)) if t < 0.4 else 95, HEART, 1, b, mood="happy")
    # partikel darah mengalir ke seluruh tubuh
    fa = prog(t, B2, B2 + 0.3)
    if fa > 0:
        for k in range(16):
            ang = k * 2 * math.pi / 16
            u = (gt * 0.6 + k * 0.13) % 1
            d = 80 + u * 380
            px = cx + d * math.cos(ang) * 1.0; py = 520 + d * math.sin(ang) * 0.95 + u * 120
            if 380 < py < 1200 and 40 < px < 900:
                ctx.arc(px, py, 13 * (1 - u * 0.5), 0, 2 * math.pi)
                ctx.set_source_rgba(*hexc(BLUEB, fa * (1 - u * 0.4))); ctx.fill()
        pill(ctx, "O2", 800, 460, 44, CYAN, fa)

def s4(ctx, t, gt):
    lx, rx, cy = 260, 680, 760
    blood_drop(ctx, lx, cy + 10 * math.sin(gt * 3), 110, BLUEB, 1, "happy")
    label(ctx, "GURITA", lx, cy + 230, 50, CYAN, 1)
    element(ctx, lx, 470, 150, "Cu", "tembaga", "#F2A65A", ease_back(prog(t, 0.2, 0.6)))
    a2 = ease_back(prog(t, B2, B2 + 0.4))
    if a2 > 0:
        blood_drop(ctx, rx, cy + 10 * math.sin(gt * 3 + 1), 110 * a2, RED, 1, "happy")
        label(ctx, "MANUSIA", rx, cy + 230, 50, PINK, a2)
        element(ctx, rx, 470, 150 * a2, "Fe", "besi", "#C7CED9", 1)
    label(ctx, "vs", (lx + rx) / 2, cy + 20, 70, YELLOW, prog(t, B2, B2 + 0.3))

def s5(ctx, t, gt):
    bubbles(ctx, gt, a=0.7)
    stopped = t > B2
    y = 780 - 40 * math.sin(gt * 2.2)
    octopus(ctx, W / 2 - 40, y, 190, gt, "shock" if stopped else "happy", 1.0,
            (0, 0, 0) if stopped else beats(gt), legs="swim", stopped=stopped)
    # garis gerak (berenang ke atas)
    for k in range(4):
        ctx.new_path(); ctx.move_to(W / 2 - 140 + k * 65, y + 370 + (gt * 200 + k * 40) % 50)
        ctx.line_to(W / 2 - 140 + k * 65, y + 405 + (gt * 200 + k * 40) % 50)
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(6); ctx.stroke()
    p = ease_back(prog(t, B2, B2 + 0.4))
    if p > 0:
        pill(ctx, "STOP!", 780, 460, 60 * p, PINK, 1, rot=0.08 * math.sin(gt * 4))
        label(ctx, "z", 600 + 10 * math.sin(gt * 3), y - 230, 50, WHITE, p)
        label(ctx, "z", 640 + 10 * math.sin(gt * 3 + 1), y - 290, 40, WHITE, p)

def s6(ctx, t, gt):
    # dasar laut
    ctx.move_to(0, 1080)
    for k in range(0, W + 60, 60): ctx.line_to(k, 1080 + 12 * math.sin(k * 0.02))
    ctx.line_to(W, 1250); ctx.line_to(0, 1250); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND)); ctx.fill()
    for (rx, rr) in ((120, 50), (820, 65)):
        ctx.arc(rx, 1085, rr, math.pi, 0); ctx.set_source_rgba(*hexc(SAND_D)); ctx.fill()
    # rumput laut
    for k, sx in enumerate((210, 760, 880)):
        ctx.move_to(sx, 1085)
        for j in range(1, 8):
            ctx.line_to(sx + 18 * math.sin(gt * 2 + j * 0.8 + k), 1085 - j * 32)
        ctx.set_source_rgba(*hexc(GREEN)); ctx.set_line_width(14); ctx.stroke()
    x = 300 + ((t * 70) % 500)
    octopus(ctx, x, 900 + 8 * math.sin(gt * 6), 150, gt, "happy", 0, legs="crawl")
    bubbles(ctx, gt, 5, 0.4)
    pill(ctx, "merayap", 640, 470, 50, GREEN, ease_back(prog(t, 0.3, 0.7)))

def s7(ctx, t, gt):
    hook_scene(ctx, gt, "happy" if t < B2 else "shock", qmarks=prog(t, B2, B2 + 0.3))

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Hewan apa yang punya 3 jantung DAN darah biru? Jawabannya: GURITA! 🐙💙

Dua jantung kecilnya khusus memompa darah lewat insang. Jantung ketiga (jantung utama) mengalirkan darah kaya oksigen ke seluruh tubuh. ❤️❤️❤️

Darahnya biru karena memakai hemosianin, protein yang mengandung TEMBAGA. Darah kita merah karena hemoglobin yang mengandung BESI. 🩸

🧠 Fakta bonus: jantung utama gurita berhenti berdetak sebentar setiap kali dia berenang! Makanya gurita lebih sering merayap di dasar laut daripada berenang.

👉 Kalau kamu bisa punya satu kemampuan gurita, mau yang mana? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta laut 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktahewan #gurita #hewanlaut #faktasains"""
