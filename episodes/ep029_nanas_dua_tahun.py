"""Episode 029 — "Nanas butuh hampir 2 tahun": dari tanam sampai panen nanas butuh sekitar 18–24 bulan, dan satu tanaman
biasanya hanya menghasilkan satu buah. Buah nanas adalah buah majemuk (syncarp) dari gabungan puluhan sampai ±200 bunga
kecil yang menyatu. Buah-buah kecilnya tersusun dalam dua spiral, sering 8 dan 13 (bilangan Fibonacci).
Sumber:
- UF/IFAS MG055 "Pineapple Growing in the Florida Home Landscape": "The time from planting to harvest ... ranges from 18
  to 24 months."; "The inflorescence consists of from 50 to over 200 individual flowers."; "A syncarp is a fruit derived
  from the fusion of many individual flowers into one fruit."; "Individual pineapple plants may produce up to two fruit
  (plant crop and ratoon crop)."
- UF/IFAS Gardening Solutions "Pineapple": "Only one fruit is produced per pineapple plant. Sometimes you can harvest a
  second crop, the ratoon crop."; "a single fruit made up of many individual flowers."
- Wikipedia "Pineapple": flowers "fuse to form a multiple fruit"; "usually produces up to 200 flowers"; fruitlets
  "usually arranged in two interlocking helices, often with 8 in one direction and 13 in the other".
- Cornell Liberty Hyde Bailey Conservatory "Ananas comosus": "a multiple fruit ... many unpollinated berries fused together."
- Fibonacci Quarterly (Onderdonk, "Phyllotaxis of the pineapple") & Univ. of Illinois Extension: spiral nanas = bilangan Fibonacci.
"""
from kf_lib import *

TITLE = "Kenapa Nanas Butuh Hampir 2 Tahun Buat Tumbuh?"
SLUG = "029-nanas-dua-tahun"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "makanan"

LINES = [
 "Satu buah nanas, butuh hampir dua tahun buat tumbuh!",
 "Dan satu tanaman, biasanya cuma ngasih satu buah.",
 "Kenapa? Karena nanas itu bukan satu buah, tapi gabungan sampai dua ratus bunga kecil!",
 "Bunga ungunya mekar satu per satu, tiap bunga jadi buah mini, lalu semuanya menyatu.",
 "Ternyata, sekali makan nanas, kamu makan banyak buah kecil sekaligus!",
 "Bonus, sisik kulitnya membentuk spiral, sering delapan dan tiga belas, angka Fibonacci!",
 "Kirim ke teman yang doyan rujak, dan follow ya. Inget,",
]
MIN_DUR = [3.4, 3.4, 5.0, 5.0, 4.6, 4.8, 3.9]

TEXTS = [
 [(0, ["1 nanas butuh", "hampir *2* *TAHUN!*"])],
 [(0, ["1 tanaman,", "cuma *1* *buah*"])],
 [(0, ["Nanas *bukan*", "satu buah..."]), (0.4, ["Gabungan sampai", "*200* *bunga!*"])],
 [(0, ["Tiap bunga jadi", "*buah* *mini*"]), (0.55, ["...lalu semuanya", "*menyatu!*"])],
 [(0, ["Sekali makan,", "*banyak* *buah* *kecil*", "sekaligus!"])],
 [(0, ["Sisiknya membentuk", "*spiral*"]), (0.45, ["Sering *8* & *13*,", "angka *Fibonacci!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["1 nanas butuh", "hampir *2* *TAHUN!*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman yang doyan rujak!"

ORANGE = "#FFA62B"; ORANGE_D = "#E07B12"; LEAF = "#3DBE6B"; LEAF_D = "#228A4A"; FLOWER = "#B57BFF"; SOIL = "#7A5236"
RED = "#FF4D4D"

# ---------- gambar ----------
def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def pill(ctx, txt, x, y, size, bg, a, rot=0.0, fg=NAVY1):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(rot)
    set_font(ctx, size); e = ctx.text_extents(txt)
    w = e.x_advance + size * 0.9; h = size * 1.55
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, size * 0.36); ctx.set_source_rgba(*hexc(fg)); ctx.show_text(txt)
    ctx.restore()

def face(ctx, x, y, s, mood="happy"):
    ctx.set_source_rgba(*hexc(NAVY1))
    for sd in (-1, 1):
        ctx.new_path(); ctx.arc(x + sd * 0.3 * s, y - 0.1 * s, 0.1 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.3 * s + 0.035 * s, y - 0.14 * s, 0.035 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1); ctx.fill(); ctx.set_source_rgba(*hexc(NAVY1))
    ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    if mood == "shock":
        ellipse(ctx, x, y + 0.22 * s, 0.1 * s, 0.13 * s); ctx.fill()
    else:
        ctx.arc(x, y + 0.08 * s, 0.2 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(PINK, 0.6))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 0.5 * s, y + 0.12 * s, 0.1 * s, 0.06 * s); ctx.fill()

def crown(ctx, x, y, s, gt):
    """Mahkota daun nanas, titik dasar di (x, y)."""
    for k in range(-3, 4):
        ang = k * 0.32 + 0.04 * math.sin(gt * 3 + k)
        L_ = s * (1.0 - 0.12 * abs(k))
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
        ctx.new_path(); ctx.move_to(-s * 0.1, 0); ctx.curve_to(-s * 0.08, -L_ * 0.5, -s * 0.02, -L_ * 0.8, 0, -L_)
        ctx.curve_to(s * 0.02, -L_ * 0.8, s * 0.08, -L_ * 0.5, s * 0.1, 0); ctx.close_path()
        ctx.set_source_rgba(*hexc(LEAF if k % 2 else LEAF_D)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()

def pineapple(ctx, x, y, s, gt, a=1.0, mood="happy", spiral=0.0, flowers=0.0, merge=1.0, spiral2=0.0):
    """Nanas kartun. s = setengah tinggi badan. spiral: sorot garis spiral; flowers: bunga ungu di tiap mata;
    merge: 0 = buah-buah kecil terpisah, 1 = menyatu."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    rx, ry = s * 0.72, s
    crown(ctx, 0, -ry * 0.92, s * 0.95, gt)
    # badan
    if merge > 0.02:
        ellipse(ctx, 0, 0, rx, ry); ctx.set_source_rgba(*hexc(ORANGE, merge)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(NAVY1, merge)); ctx.set_line_width(7); ctx.stroke()
    # mata/sisik di grid diagonal
    ctx.save(); ellipse(ctx, 0, 0, rx * (1 + 0.25 * (1 - merge)), ry * (1 + 0.15 * (1 - merge))); ctx.clip()
    step = s * 0.3
    for i in range(-5, 6):
        for j in range(-6, 7):
            px = (i + (0.5 if j % 2 else 0)) * step; py = j * step * 0.62
            spread = 1 + 0.35 * (1 - merge)
            px *= spread; py *= spread
            if (px / (rx * spread)) ** 2 + (py / (ry * spread)) ** 2 > 0.92: continue
            r = step * 0.36
            ctx.new_path(); ctx.move_to(px, py - r); ctx.line_to(px + r, py); ctx.line_to(px, py + r); ctx.line_to(px - r, py); ctx.close_path()
            ctx.set_source_rgba(*hexc(ORANGE_D if merge > 0.5 else ORANGE)); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc(NAVY1, 0.55)); ctx.set_line_width(3); ctx.stroke()
            if flowers > 0:
                fa = clamp(flowers * 3 - ((i + j + 12) % 7) * 0.3)
                if fa > 0:
                    for p in range(5):
                        ang = p * 2 * math.pi / 5 + gt
                        ctx.new_path(); ctx.arc(px + r * 0.45 * fa * math.cos(ang), py + r * 0.45 * fa * math.sin(ang), r * 0.32 * fa, 0, 2 * math.pi)
                        ctx.set_source_rgba(*hexc(FLOWER)); ctx.fill()
                    ctx.new_path(); ctx.arc(px, py, r * 0.2 * fa, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    ctx.restore()
    if spiral > 0:
        ctx.save(); ellipse(ctx, 0, 0, rx, ry); ctx.clip()
        ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for sgn, col, amt in ((1, CYAN, spiral), (-1, PINK, spiral2)):
            if amt <= 0: continue
            for k in range(-3, 4):
                x0 = k * s * 0.55 - sgn * rx * 0.9
                ctx.new_path(); ctx.move_to(x0, -ry * 1.05)
                ctx.curve_to(x0 + sgn * rx * 0.2, -ry * 0.3, x0 + sgn * rx * 1.2, ry * 0.3, x0 + sgn * rx * 1.8, ry * 1.05)
                ctx.set_source_rgba(*hexc(col, 0.9 * amt)); ctx.stroke()
        ctx.restore()
    # wajah
    if mood:
        rounded_rect(ctx, -s * 0.42, -s * 0.38, s * 0.84, s * 0.62, s * 0.3); ctx.set_source_rgba(*hexc(YELLOW, 0.95)); ctx.fill()
        face(ctx, 0, -s * 0.08, s * 0.5, mood)
    ctx.restore()

def plant(ctx, x, y, s, gt, a=1.0):
    """Rumpun daun nanas berduri di tanah, dasar (x, y)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ellipse(ctx, 0, 10, s * 1.3, s * 0.18); ctx.set_source_rgba(*hexc(SOIL)); ctx.fill()
    for k in range(-5, 6):
        ang = k * 0.26 + 0.03 * math.sin(gt * 2.5 + k)
        L_ = s * (1.25 - 0.06 * abs(k))
        ctx.save(); ctx.rotate(ang)
        ctx.new_path(); ctx.move_to(-s * 0.07, 0); ctx.curve_to(-s * 0.06, -L_ * 0.6, -s * 0.01, -L_ * 0.85, 0, -L_)
        ctx.curve_to(s * 0.01, -L_ * 0.85, s * 0.06, -L_ * 0.6, s * 0.07, 0); ctx.close_path()
        ctx.set_source_rgba(*hexc(LEAF_D if k % 2 else LEAF)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    ctx.restore()

def calendar(ctx, x, y, s, a, gt, txt="2 TAHUN"):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.06 * math.sin(gt * 2)); ctx.scale(a, a)
    rounded_rect(ctx, -s, -s * 0.85, 2 * s, 1.85 * s, 24); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(7); ctx.stroke()
    rounded_rect(ctx, -s, -s * 0.85, 2 * s, s * 0.5, 24); ctx.set_source_rgba(*hexc(RED)); ctx.fill()
    for sd in (-1, 1):
        rounded_rect(ctx, sd * s * 0.5 - 10, -s * 1.0, 20, s * 0.32, 10); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    set_font(ctx, s * 0.42); e = ctx.text_extents(txt.split()[0])
    ctx.move_to(-e.x_advance / 2, s * 0.35); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt.split()[0])
    set_font(ctx, s * 0.26); e = ctx.text_extents(txt.split()[1])
    ctx.move_to(-e.x_advance / 2, s * 0.75); ctx.show_text(txt.split()[1])
    ctx.restore()

def sparkle(ctx, x, y, r, a, col=YELLOW):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.new_path()
    for k in range(8):
        rr = r if k % 2 == 0 else r * 0.35; ang = k * math.pi / 4
        (ctx.move_to if k == 0 else ctx.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()

def hook_scene(ctx, gt):
    pineapple(ctx, 420, 800 + 10 * math.sin(gt * 3), 260, gt, 1.0, "shock")
    calendar(ctx, 810, 640, 130, 1.0, gt, "2 TAHUN")
    for k in range(4):
        sparkle(ctx, 760 + 70 * math.cos(gt * 1.5 + k * 1.6), 980 + 40 * math.sin(gt * 1.5 + k * 1.6), 22, 0.8, [YELLOW, CYAN, PINK, GREEN][k])

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    plant(ctx, 470, 1110, 300, gt, ease_back(prog(t, 0.0, 0.4)))
    grow = ease_back(prog(t, 0.4, 1.0))
    rounded_rect(ctx, 458, 760, 24, 340, 10); ctx.set_source_rgba(*hexc(LEAF_D, min(1.0, grow))); ctx.fill()
    pineapple(ctx, 470, 700 - 30 * grow, 150, gt, grow, "happy")
    pill(ctx, "1 TANAMAN", 820, 560, 50, CYAN, ease_back(prog(t, 0.8, 1.2)), rot=0.04)
    pill(ctx, "= 1 BUAH", 830, 670, 56, YELLOW, ease_back(prog(t, 1.2, 1.6)), rot=-0.03)

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    tt = t - b
    # kalimat 1: nanas utuh dengan tanda tanya
    a1 = ease_back(prog(t, 0.0, 0.4)) * (1 - prog(tt, 0.0, 0.3))
    pineapple(ctx, 540, 780, 250, gt, a1, "shock")
    pill(ctx, "?", 840, 560, 90, PINK, a1 * ease_back(prog(t, 0.4, 0.8)))
    # kalimat 2: tangkai bunga ungu yang penuh bunga
    a2 = ease_back(prog(tt, 0.0, 0.5))
    if a2 > 0:
        pineapple(ctx, 540, 790, 230, gt, a2, None, flowers=prog(tt, 0.2, 1.6), merge=0.0)
        pill(ctx, "±200 BUNGA", 540, 1140, 56, FLOWER, ease_back(prog(tt, 0.8, 1.2)), fg=WHITE)

def fruitlet(ctx, x, y, r, a):
    if a <= 0: return
    ctx.new_path(); ctx.move_to(x, y - r * a); ctx.line_to(x + r * a, y); ctx.line_to(x, y + r * a); ctx.line_to(x - r * a, y); ctx.close_path()
    ctx.set_source_rgba(*hexc(ORANGE)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(4); ctx.stroke()

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.6
    tt = t - b
    # buah mini terpisah, lalu menyatu jadi nanas
    m = ease_in_out(prog(tt, 0.0, 1.4))
    pineapple(ctx, 540, 790, 240, gt, 1.0, "happy" if m > 0.8 else None, flowers=max(0.0, 1 - prog(t, 0.3, 1.6)), merge=m)
    if tt < 0:
        for k in range(6):
            sparkle(ctx, 540 + 320 * math.cos(gt + k), 790 + 360 * math.sin(gt + k), 18, prog(t, 0.2 * k, 0.2 * k + 0.4), [YELLOW, CYAN, PINK][k % 3])
    pill(ctx, "MENYATU!", 540, 1150, 60, YELLOW, ease_back(prog(tt, 1.2, 1.6)), rot=-0.03)

def s5(ctx, t, gt):
    # irisan nanas + banyak buah mini berloncatan
    pineapple(ctx, 360, 800, 200, gt, ease_back(prog(t, 0.0, 0.4)), "happy")
    for k in range(9):
        a = ease_back(prog(t, 0.4 + 0.12 * k, 0.8 + 0.12 * k))
        col = k % 3; row = k // 3
        fruitlet(ctx, 700 + col * 110, 620 + row * 150 + 15 * math.sin(gt * 5 + k), 48, a)
    pill(ctx, "BANYAK BUAH!", 790, 1120, 52, YELLOW, ease_back(prog(t, 1.6, 2.0)), rot=0.03)

def s6(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    tt = t - b
    pineapple(ctx, 470, 790, 260, gt, ease_back(prog(t, 0.0, 0.4)), None, spiral=ease_in_out(prog(t, 0.4, 1.2)), spiral2=ease_in_out(prog(tt, 0.2, 0.8)))
    pill(ctx, "8", 840, 600, 90, CYAN, ease_back(prog(tt, 0.0, 0.4)), rot=0.05)
    pill(ctx, "13", 860, 790, 90, PINK, ease_back(prog(tt, 0.3, 0.7)), rot=-0.05)
    pill(ctx, "1,1,2,3,5,8,13", 540, 1150, 48, YELLOW, ease_back(prog(tt, 0.8, 1.2)))

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Satu buah nanas butuh hampir 2 TAHUN buat tumbuh! 🍍⏳

Dari tanam sampai panen, nanas biasanya butuh sekitar 18–24 bulan. Dan satu tanaman umumnya cuma menghasilkan satu buah utama.

Kenapa lama? Karena nanas itu bukan satu buah biasa, tapi buah majemuk: gabungan dari puluhan sampai sekitar 200 bunga ungu kecil. Bunganya mekar satu per satu, tiap bunga berkembang jadi buah mini, lalu semuanya menyatu jadi satu nanas. Jadi sekali makan nanas, kamu sebenarnya makan banyak buah kecil sekaligus! 😮

💡 Bonus: sisik di kulit nanas tersusun dalam dua arah spiral, sering 8 dan 13 — dua-duanya angka dalam deret Fibonacci!

👉 Kamu paling suka makan nanas gimana: dirujak, dijus, atau di pizza? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang doyan rujak 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #nanas #faktamakanan #faktasains #buah"""
