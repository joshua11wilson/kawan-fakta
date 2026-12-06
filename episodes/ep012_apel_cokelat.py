"""Episode 012 — Kenapa apel yang dipotong jadi cokelat.
Sumber: Britannica "Why Do Sliced Apples Turn Brown?" (enzim polyphenol oxidase/PPO terpicu saat jaringan terkena
oksigen, mengoksidasi senyawa fenol, hasil akhirnya melanin berwarna cokelat; asam pada jus lemon/nanas
memperlambat reaksi); Scientific American "Why do apple slices turn brown after being cut?" (PPO + oksigen pada
jaringan yang rusak mengubah fenol tak berwarna menjadi produk cokelat; jus lemon menurunkan pH sehingga PPO kurang
aktif); UW–Madison News "Curiosities: Why do apple slices turn brown?" (pisau menumpahkan isi sel apel; pigmen
cokelat termasuk keluarga melanin, sebagian di antaranya memberi warna kulit manusia; reaksi disebut pencokelatan
enzimatis); Science Buddies "Fruits Gone Bad? Discover Enzymatic Browning" (PPO dan fenol tersimpan terpisah di sel,
sel rusak membuat keduanya bercampur dengan oksigen; melanin = pigmen yang juga mewarnai rambut, kulit, iris mata;
lemon/asam mencegah pencokelatan karena PPO tidak bekerja baik di lingkungan asam).
"""
from kf_lib import *

TITLE = "Kenapa Apel yang Dipotong Jadi Cokelat?"
SLUG = "012-apel-cokelat"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sains sehari-hari"

LINES = [
 "Kenapa apel yang dipotong, cepat berubah jadi cokelat?",
 "Tenang, itu bukan busuk! Itu reaksi kimia, namanya pencokelatan enzimatis.",
 "Di dalam sel apel, ada enzim dan senyawa fenol, yang disimpan terpisah.",
 "Pas dipotong, selnya pecah. Enzim dan fenol bercampur, lalu bereaksi dengan oksigen.",
 "Hasilnya, pigmen cokelat bernama melanin, sekeluarga dengan pigmen kulit kita!",
 "Mau tetap putih? Olesi air lemon, asamnya bikin enzim melambat.",
 "Kirim ke temanmu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.4, 4.4, 4.2, 5.0, 4.6, 4.2, 3.8]

TEXTS = [
 [(0, ["Kenapa *apel* dipotong", "jadi *cokelat?*"])],
 [(0, ["Itu *bukan* *busuk!*"]), (0.45, ["Tapi *reaksi* *kimia:*", "pencokelatan *enzimatis*"])],
 [(0, ["Di sel apel ada", "*enzim* & *fenol*"]), (0.6, ["Disimpan *terpisah!*"])],
 [(0, ["Dipotong =", "sel *pecah!*"]), (0.4, ["Enzim + fenol", "+ *oksigen* di udara"])],
 [(0, ["Hasilnya: pigmen", "*melanin* cokelat"]), (0.5, ["Satu keluarga dengan", "pigmen *kulit* *kita!*"])],
 [(0, ["Mau tetap putih?", "Olesi *air* *lemon!*"]), (0.5, ["*Asamnya* bikin", "enzim *melambat*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Jadi, kenapa *apel*", "dipotong jadi *cokelat?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta apel!"

RED = "#E53950"; RED_D = "#A8213A"; FLESH = "#FFF1C9"; BROWN = "#A0612B"; BROWN_D = "#6E3D16"
LEAF = "#66BB6A"; STEM = "#6D4C41"; LEMON = "#FFE45C"; LEMON_D = "#E0B820"; SKIN = "#C68B59"

# ---------- gambar ----------
def label(ctx, txt, x, y, size, col, a):
    if a <= 0: return
    set_font(ctx, size); e = ctx.text_extents(txt)
    ctx.move_to(x - e.x_advance / 2, y); ctx.text_path(txt)
    ctx.set_source_rgba(*hexc(NAVY1, 0.9 * a)); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def pill(ctx, txt, x, y, size, bg, a, rot=0.0, fg=NAVY1):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(rot)
    set_font(ctx, size); e = ctx.text_extents(txt)
    w = e.x_advance + size * 0.9; h = size * 1.55
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, size * 0.36); ctx.set_source_rgba(*hexc(fg)); ctx.show_text(txt)
    ctx.restore()

def face(ctx, x, y, s, gt, mood="happy"):
    blink = (gt % 3.3) < 0.12
    for ex in (-0.28, 0.28):
        if blink or mood == "sleep":
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s)
            ctx.move_to(x + (ex - 0.08) * s, y); ctx.line_to(x + (ex + 0.08) * s, y); ctx.stroke()
        else:
            r = 0.09 if mood != "shock" else 0.07
            ctx.arc(x + ex * s, y, r * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ctx.arc(x + (ex + 0.03) * s, y - 0.03 * s, 0.03 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "shock":
        ctx.arc(x, y + 0.25 * s, 0.08 * s, 0, 2 * math.pi); ctx.fill()
    elif mood == "sad":
        ctx.arc(x, y + 0.36 * s, 0.12 * s, 1.15 * math.pi, 1.85 * math.pi); ctx.stroke()
    elif mood == "sleep":
        ctx.arc(x, y + 0.22 * s, 0.06 * s, 0, 2 * math.pi); ctx.stroke()
    else:
        ctx.arc(x, y + 0.14 * s, 0.13 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.45, 0.45):
        ctx.arc(x + ex * s, y + 0.16 * s, 0.07 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55); ctx.fill()

def apple_path(ctx, s):
    # bentuk apel (pusat 0,0; lebar ±s)
    ctx.move_to(0, -0.72 * s)
    ctx.curve_to(0.35 * s, -1.0 * s, 1.05 * s, -0.95 * s, 1.0 * s, -0.15 * s)
    ctx.curve_to(0.98 * s, 0.55 * s, 0.55 * s, 0.98 * s, 0.22 * s, 0.92 * s)
    ctx.curve_to(0.1 * s, 0.9 * s, -0.1 * s, 0.9 * s, -0.22 * s, 0.92 * s)
    ctx.curve_to(-0.55 * s, 0.98 * s, -0.98 * s, 0.55 * s, -1.0 * s, -0.15 * s)
    ctx.curve_to(-1.05 * s, -0.95 * s, -0.35 * s, -1.0 * s, 0, -0.72 * s)
    ctx.close_path()

def stem_leaf(ctx, s, gt):
    ctx.move_to(0, -0.7 * s); ctx.curve_to(0.02 * s, -0.95 * s, 0.08 * s, -1.05 * s, 0.14 * s, -1.12 * s)
    ctx.set_source_rgba(*hexc(STEM)); ctx.set_line_width(0.08 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.save(); ctx.translate(0.1 * s, -0.98 * s); ctx.rotate(-0.5 + 0.12 * math.sin(gt * 3))
    ctx.move_to(0, 0); ctx.curve_to(0.2 * s, -0.22 * s, 0.5 * s, -0.18 * s, 0.6 * s, 0)
    ctx.curve_to(0.45 * s, 0.14 * s, 0.2 * s, 0.14 * s, 0, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(LEAF)); ctx.fill(); ctx.restore()

def half_apple(ctx, x, y, s, gt, brown=0.0, mood="happy", rot=0.0, a=1.0):
    """Apel terbelah (penampang). brown 0..1 = tingkat cokelat."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.push_group()
    stem_leaf(ctx, s, gt)
    apple_path(ctx, s); ctx.set_source_rgba(*hexc(RED)); ctx.fill()
    ctx.save(); ctx.scale(0.88, 0.88); apple_path(ctx, s); ctx.restore()
    ctx.set_source_rgba(*hexc(FLESH)); ctx.fill()
    # bercak cokelat
    if brown > 0:
        ctx.save(); ctx.scale(0.88, 0.88); apple_path(ctx, s); ctx.restore(); ctx.clip()
        for k, (bx, by, br) in enumerate(((-0.5, -0.3, 0.55), (0.45, 0.2, 0.6), (-0.2, 0.5, 0.5), (0.3, -0.45, 0.45), (0, 0, 0.7))):
            rg = cairo.RadialGradient(bx * s, by * s, 0, bx * s, by * s, br * s * (0.6 + 0.6 * brown))
            rg.add_color_stop_rgba(0, *hexc(BROWN, 0.95 * brown)); rg.add_color_stop_rgba(1, *hexc(BROWN, 0))
            ctx.set_source(rg); ctx.paint()
        ctx.reset_clip()
    # inti & biji
    ctx.save(); ctx.scale(0.42, 0.55)
    ctx.arc(0, 0.05 * s, 0.5 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#F3D98E", 0.8)); ctx.fill()
    for k in (-1, 1):
        ctx.save(); ctx.translate(k * 0.09 * s, 0.05 * s); ctx.rotate(k * 0.35)
        ctx.scale(0.06 * s, 0.11 * s); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc("#4E2A12")); ctx.fill()
    face(ctx, 0, -0.3 * s, 0.62 * s, gt, mood)
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()

def question(ctx, gt, a):
    label(ctx, "?", 150, 560 + 12 * math.sin(gt * 5 + 1.5), 130, YELLOW, a)
    label(ctx, "?", 800, 520 + 12 * math.sin(gt * 5), 100, PINK, a)

def hook_scene(ctx, gt, extra=1.0):
    # kiri: apel segar; kanan: apel sudah cokelat
    bob = 10 * math.sin(gt * 2.2)
    half_apple(ctx, 270, 830 + bob, 190, gt, 0.0, "happy", rot=-0.05)
    half_apple(ctx, 660, 830 - bob, 190, gt + 0.7, 0.85, "shock", rot=0.05)
    # panah waktu
    ctx.save(); ctx.translate(465, 1050)
    ctx.move_to(-80, 0); ctx.line_to(60, 0); ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(50, -26); ctx.line_to(90, 0); ctx.line_to(50, 26); ctx.close_path(); ctx.fill(); ctx.restore()
    label(ctx, "BARU", 270, 1125, 44, WHITE, 1)
    label(ctx, "BEBERAPA MENIT", 660, 1125, 40, WHITE, 1)
    question(ctx, gt, extra)

def phenol(ctx, x, y, r, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    hexagon(ctx, 0, 0, r); ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(0, 0, r * 0.45, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def oxygen(ctx, x, y, r, a=1.0):
    if a <= 0: return
    ctx.new_path()
    for dx in (-0.55, 0.55):
        ctx.arc(x + dx * r, y, r * 0.7, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CYAN, 0.35 * a)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(CYAN, a)); ctx.set_line_width(4); ctx.stroke()
    set_font(ctx, r * 0.8); e = ctx.text_extents("O2")
    ctx.move_to(x - e.x_advance / 2, y + r * 0.3); ctx.set_source_rgba(1, 1, 1, a); ctx.show_text("O2")

random.seed(41)
ENZ = [(random.uniform(-250, -70), random.uniform(-200, 200), random.uniform(0, 6)) for _ in range(5)]
PHE = [(random.uniform(70, 250), random.uniform(-200, 200), random.uniform(0, 6)) for _ in range(5)]
MIXT = [(random.uniform(-260, 260), random.uniform(-200, 200)) for _ in range(10)]

def cell(ctx, cx, cy, gt, split=0.0, mix=0.0, ox=0.0, brown=0.0, label_a=0.0):
    w, h = 640, 560
    rounded_rect(ctx, cx - w / 2, cy - h / 2, w, h, 80)
    ctx.set_source_rgba(*hexc(FLESH, 0.22)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(FLESH)); ctx.set_line_width(12)
    if split > 0: ctx.set_dash([60 * (1 - split) + 10, 40 * split])
    ctx.stroke(); ctx.set_dash([])
    if split < 1:
        a = 1 - split; gap = split * 160
        ctx.set_line_width(12); ctx.set_source_rgba(*hexc(FLESH, a))
        ctx.move_to(cx, cy - h / 2 + 30); ctx.line_to(cx, cy - gap); ctx.stroke()
        ctx.move_to(cx, cy + gap); ctx.line_to(cx, cy + h / 2 - 30); ctx.stroke()
    m = ease_in_out(mix)
    for i, (ex, ey, ph) in enumerate(ENZ):
        tx, ty = MIXT[i]
        x = cx + ex + (tx - ex) * m + 14 * math.sin(gt * 3 + i); y = cy + ey + (ty - ey) * m + 14 * math.cos(gt * 2.5 + i)
        draw_enzyme(ctx, x, y, 34, 1, gt * 2 + ph)
    for i, (px, py, ph) in enumerate(PHE):
        tx, ty = MIXT[5 + i]
        x = cx + px + (tx - px) * m + 14 * math.sin(gt * 2.7 + i); y = cy + py + (ty - py) * m + 14 * math.cos(gt * 3.1 + i)
        if brown > 0:
            ctx.arc(x, y, 30 + 6 * brown, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(BROWN, brown)); ctx.fill()
        phenol(ctx, x, y, 28, 1 - 0.7 * brown, gt * 0.8 + ph)
    if label_a > 0:
        label(ctx, "ENZIM", cx - 160, cy - h / 2 - 30, 46, CYAN, label_a)
        label(ctx, "FENOL", cx + 160, cy - h / 2 - 30, 46, PINK, label_a)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    cx = W / 2 - 40
    half_apple(ctx, cx, 800 + 8 * math.sin(gt * 2), 250, gt, 0.8, "happy", rot=0.05 * math.sin(gt * 1.5))
    # tanda silang "BUSUK"
    a1 = ease_back(prog(t, 0.2, 0.6))
    pill(ctx, "BUSUK?", 260, 470, 48, PINK, a1, rot=-0.08)
    if t > 0.7:
        ctx.save(); ctx.translate(260, 470); ctx.set_source_rgba(*hexc(WHITE)); ctx.set_line_width(10)
        k = prog(t, 0.7, 1.0)
        ctx.move_to(-110, -40); ctx.line_to(-110 + 220 * k, -40 + 80 * k); ctx.stroke(); ctx.restore()
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    if a2 > 0:
        pill(ctx, "REAKSI KIMIA!", 680, 470, 46, YELLOW, ease_back(a2), rot=0.05 + 0.03 * math.sin(gt * 3))
        for k in range(8):
            ang = k * math.pi / 4 + gt * 0.8
            rr = 330 + 20 * math.sin(gt * 4 + k)
            draw_drop(ctx, cx + rr * math.cos(ang), 800 + rr * 0.9 * math.sin(ang), 10, a2 * 0.8, YELLOW)

def s3(ctx, t, gt):
    cx, cy = W / 2 - 40, 820
    a = ease_back(prog(t, 0.0, 0.5))
    ctx.save(); ctx.translate(cx, cy); ctx.scale(0.6 + 0.4 * a, 0.6 + 0.4 * a); ctx.translate(-cx, -cy)
    cell(ctx, cx, cy, gt, label_a=prog(t, 0.4, 0.8))
    ctx.restore()
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    if a2 > 0:
        ctx.save(); ctx.set_source_rgba(*hexc(YELLOW, a2)); ctx.set_line_width(14)
        ctx.move_to(cx, cy - 250); ctx.line_to(cx, cy + 250); ctx.stroke(); ctx.restore()
        pill(ctx, "TERPISAH", cx, cy + 340, 44, YELLOW, ease_back(a2), rot=0.04 * math.sin(gt * 3))

def s4(ctx, t, gt):
    cx, cy = W / 2 - 40, 830
    cut = ease_in_out(prog(t, 0.1, 0.8))
    split = ease_in_out(prog(t, 0.6, 1.4))
    mix = prog(t, 1.0, (B2 + 1.5) if B2 < 100 else 3.0)
    cell(ctx, cx, cy, gt, split=split, mix=mix, label_a=1 - split)
    # pisau menyayat
    if cut < 1 or t < 1.2:
        kx = cx + 380 - 760 * cut
        draw_knife(ctx, kx, cy - 330 + 20 * math.sin(gt * 6), 140, 0.0)
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    for k in range(5):
        u = (gt * 0.35 + k / 5) % 1
        x = cx - 300 + k * 150 + 30 * math.sin(gt * 2 + k)
        y = 420 + 300 * u
        oxygen(ctx, x, y, 40, a2 * min(1, (1 - u) * 3))
    if split > 0.5:
        pill(ctx, "PECAH!", 790, 1110, 46, PINK, ease_back(prog(t, 0.9, 1.3)), rot=-0.06)

def s5(ctx, t, gt):
    a2 = prog(t, B2 - 0.2, B2 + 0.4) if B2 < 100 else 0
    br = ease_in_out(prog(t, 0.0, 1.5))
    ax = 470 - 190 * ease_in_out(a2)
    half_apple(ctx, ax, 800 + 8 * math.sin(gt * 2), 230 - 40 * a2, gt, 0.2 + 0.75 * br, "shock" if br > 0.5 else "happy")
    pill(ctx, "MELANIN", ax, 470, 50, YELLOW, ease_back(prog(t, 0.5, 0.9)) * (1 - 0.0 * a2), rot=-0.05)
    if a2 > 0:
        # wajah orang (kulit cokelat) di kanan
        px, py = 690, 830
        ctx.save(); ctx.translate(px, py); s = ease_back(a2); ctx.scale(s, s)
        ctx.arc(0, 0, 170, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
        ctx.arc(0, -30, 175, 1.05 * math.pi, 1.95 * math.pi); ctx.set_source_rgba(*hexc("#3E2415")); ctx.set_line_width(60); ctx.stroke()
        for ex in (-1, 1):
            ctx.arc(ex * 172, 10, 30, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
        face(ctx, 0, 10, 150, gt, "happy")
        ctx.restore()
        label(ctx, "KULIT", px, 1090, 46, WHITE, a2)
        # tanda keluarga (hati) di tengah
        hs = 1 + 0.12 * math.sin(gt * 6)
        ctx.save(); ctx.translate(480, 640); ctx.scale(hs * a2, hs * a2)
        ctx.move_to(0, 30); ctx.curve_to(-70, -20, -40, -80, 0, -40); ctx.curve_to(40, -80, 70, -20, 0, 30)
        ctx.close_path(); ctx.set_source_rgba(*hexc(PINK)); ctx.fill(); ctx.restore()

def lemon(ctx, x, y, s, gt, squeeze=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.5); ctx.scale(1 + 0.12 * squeeze, 1 - 0.12 * squeeze)
    ctx.save(); ctx.scale(1.25 * s, s); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(LEMON)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(LEMON_D)); ctx.set_line_width(8); ctx.stroke()
    for k in (-1, 1):
        ctx.arc(k * 1.28 * s, 0, 0.16 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(LEMON_D)); ctx.fill()
    face(ctx, 0, -0.05 * s, 0.7 * s, gt, "happy")
    ctx.restore()

def s6(ctx, t, gt):
    ax, ay = 420, 900
    sq = 0.5 + 0.5 * math.sin(gt * 5)
    lemon(ctx, 730, 500, 110, gt, sq * prog(t, 0.4, 0.8))
    drip = prog(t, 0.5, 1.0)
    for k in range(6):
        u = (gt * 0.9 + k / 6) % 1
        ctx.new_path(); draw_drop(ctx, 640 - 160 * u + 15 * k % 40, 600 + 200 * u, 20, drip * (1 - u * 0.5), LEMON)
    half_apple(ctx, ax, ay + 8 * math.sin(gt * 2), 230, gt, 0.0, "happy")
    pill(ctx, "TETAP PUTIH", ax, 1180, 44, GREEN, ease_back(prog(t, 0.8, 1.2)), rot=-0.04)
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    if a2 > 0:
        # enzim mengantuk
        ex, ey = 760, 900
        draw_enzyme(ctx, ex, ey, 70 * ease_back(a2), 1, 0.3 * math.sin(gt))
        for k in range(3):
            u = (gt * 0.5 + k / 3) % 1
            label(ctx, "z", ex + 50 + 40 * u, ey - 80 - 120 * u, int(36 + 20 * u), WHITE, a2 * (1 - u))
        label(ctx, "ENZIM", ex, ey + 120, 40, CYAN, a2)

def s7(ctx, t, gt):
    hook_scene(ctx, gt, extra=prog(t, B2, B2 + 0.3) if B2 < 100 else 0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Kenapa apel yang dipotong cepat jadi COKELAT? 🍎

Tenang, itu bukan busuk! Itu reaksi kimia yang namanya pencokelatan enzimatis. 😮

Di dalam sel apel ada enzim polifenol oksidase (PPO) dan senyawa fenol yang disimpan terpisah. Begitu apel dipotong, sel-selnya pecah, enzim dan fenol bercampur lalu bereaksi dengan oksigen di udara. Hasil akhirnya: pigmen cokelat bernama melanin. 🔬

🧠 Fakta bonus: melanin di apel satu keluarga dengan pigmen yang memberi warna pada kulit, rambut, dan mata kita!

💡 Tips: olesi potongan apel dengan air lemon. Asamnya bikin enzim PPO kerjanya melambat, jadi apel tetap putih lebih lama. 🍋

👉 Kamu tim apel dikupas langsung makan, atau dipotong-potong dulu? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta apel 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #apel #sainsseharihari #kimia"""
