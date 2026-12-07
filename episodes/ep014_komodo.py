"""Episode 014 — Komodo betina bisa punya anak tanpa pejantan (partenogenesis).
Sumber: Britannica "Komodo dragon" & Smithsonian's National Zoo / Animal Diversity Web "Varanus komodoensis"
(kadal hidup terbesar, panjang hingga ±3 m, hanya ada di Pulau Komodo, Rinca, Flores, Gili Motang & Gili Dasami,
Indonesia); Watts dkk., Nature 444:1021 (2006) "Parthenogenesis in Komodo dragons" + National Geographic
"Virgin birth by Komodo dragons" & Live Science (Flora di Chester Zoo dan Sungai di London Zoo, Inggris,
bertelur & menetas tanpa kawin dengan jantan; semua anak hasil partenogenesis berkelamin jantan karena
kromosom seks ZW pada betina — anak ZZ = jantan).
"""
from kf_lib import *

TITLE = "Hewan Indonesia Bisa Punya Anak Tanpa Pejantan?"
SLUG = "014-komodo"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Indonesia"

LINES = [
 "Hewan asli Indonesia ini, bisa punya anak tanpa pejantan!",
 "Namanya komodo, kadal terbesar di dunia, yang aslinya cuma ada di Indonesia.",
 "Panjangnya bisa sampai tiga meter, dan rumahnya di Pulau Komodo, Rinca, dan Flores.",
 "Tahun dua ribu enam, dua komodo betina di kebun binatang Inggris bertelur, padahal nggak tinggal bareng pejantan.",
 "Ternyata telurnya menetas! Namanya partenogenesis, kelahiran tanpa pembuahan.",
 "Uniknya, semua bayi komodo hasil partenogenesis itu jantan!",
 "Kirim ke temanmu, dan follow ya. Soalnya, nggak banyak yang tahu,",
]
MIN_DUR = [3.4, 4.4, 4.6, 5.0, 4.4, 3.8, 3.6]

TEXTS = [
 [(0, ["Bisa punya anak", "*tanpa* *pejantan?*"])],
 [(0, ["*Komodo*, kadal", "*terbesar* di dunia"]), (0.5, ["Aslinya cuma ada", "di *Indonesia!*"])],
 [(0, ["Panjang sampai", "±*3* *meter*"]), (0.45, ["Pulau *Komodo*,", "*Rinca* & *Flores*"])],
 [(0, ["*2006*, kebun binatang", "di *Inggris*"]), (0.45, ["Betina bertelur", "*tanpa* *pejantan!*"])],
 [(0, ["Telurnya", "*menetas!*"]), (0.4, ["*Partenogenesis:*", "lahir tanpa pembuahan"])],
 [(0, ["Semua bayinya", "*jantan!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Komodo bisa punya", "anak *tanpa...*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta komodo!"

SKIN = "#7E8C5C"; SKIN_D = "#5B6741"; SKIN_L = "#A3AF7C"; BELLY = "#C9C79A"
TONGUE = "#FF5A6E"; EGG = "#F6EFD9"; EGG_D = "#D9CCA6"
SEA = "#2E7FB8"; SEA_D = "#1F5C8C"; LAND = "#8FCB6B"; LAND_D = "#5E9A45"
RED = "#E53935"; FENCE = "#C9A36B"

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

def eye(ctx, x, y, r, gt, mood="happy"):
    blink = (gt % 3.3) < 0.12
    if blink:
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(r * 0.5)
        ctx.move_to(x - r, y); ctx.line_to(x + r, y); ctx.stroke(); return
    ctx.arc(x, y, r * 1.35, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.arc(x + r * 0.2, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    ctx.arc(x + r * 0.5, y - r * 0.35, r * 0.35, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()

def komodo(ctx, x, y, s, gt, d=1, a=1.0, walk=0.0, bow=False, baby=False):
    """Komodo kartun tampak samping. (x,y) = pusat badan (kaki menapak ±y+95*s), s = skala (1 ≈ 640px)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(d * s, s)
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # ekor (melambai)
    tw = 18 * math.sin(gt * 2.4)
    ctx.move_to(-120, -30); ctx.curve_to(-220, -20, -260, 40 + tw, -330, 60 + tw)
    ctx.curve_to(-250, 70 + tw, -200, 40, -110, 40); ctx.close_path()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.fill()
    # kaki
    for i, lx in enumerate((-95, -40, 70, 125)):
        sw = 12 * math.sin(gt * 7 + i * 1.7) * walk
        col = SKIN_D if i in (1, 3) else SKIN
        ctx.move_to(lx, 10); ctx.line_to(lx + 8 + sw, 70); ctx.line_to(lx + 26 + sw, 92)
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(34); ctx.stroke()
        for c in (-10, 6, 22):
            ctx.move_to(lx + 26 + sw + c, 96); ctx.line_to(lx + 34 + sw + c, 104)
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(5); ctx.stroke()
    # badan
    ctx.save(); ctx.scale(1.0, 0.45); ctx.arc(0, 0, 160, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
    ctx.save(); ctx.scale(1.0, 0.22); ctx.arc(10, 170, 130, 0, math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(BELLY)); ctx.fill()
    # bintik sisik
    ctx.set_source_rgba(*hexc(SKIN_D))
    for k in range(7):
        ctx.arc(-110 + k * 34, -28 + 8 * (k % 2), 7, 0, 2 * math.pi); ctx.fill()
    # leher + kepala
    ctx.move_to(130, -30); ctx.curve_to(170, -55, 200, -60, 220, -50)
    ctx.line_to(225, 10); ctx.curve_to(190, 20, 160, 25, 140, 30); ctx.close_path()
    ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
    hx, hy = 250, -40
    ctx.save(); ctx.translate(hx, hy); ctx.scale(1.0, 0.55)
    ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(*hexc(SKIN_L)); ctx.fill()
    rounded_rect(ctx, hx, hy - 26, 110, 60, 28); ctx.fill()
    # mulut
    ctx.move_to(hx + 20, hy + 18); ctx.curve_to(hx + 60, hy + 28, hx + 90, hy + 24, hx + 108, hy + 14)
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(5); ctx.stroke()
    # lidah bercabang (keluar-masuk)
    tg = max(0.0, math.sin(gt * 3.2))
    if tg > 0.2:
        L = 70 * tg; tx = hx + 108
        ctx.move_to(tx, hy + 10); ctx.line_to(tx + L, hy + 14)
        ctx.line_to(tx + L + 22, hy + 2); ctx.move_to(tx + L, hy + 14); ctx.line_to(tx + L + 22, hy + 26)
        ctx.set_source_rgba(*hexc(TONGUE)); ctx.set_line_width(8); ctx.stroke()
    # mata + pipi
    eye(ctx, hx + 25, hy - 12, 11 if not baby else 14, gt)
    ctx.arc(hx + 10, hy + 18, 13, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.5); ctx.fill()
    # pita (penanda betina)
    if bow:
        bx, by = hx - 25, hy - 38
        for sgn in (-1, 1):
            ctx.move_to(bx, by); ctx.line_to(bx + sgn * 34, by - 22); ctx.line_to(bx + sgn * 34, by + 22); ctx.close_path()
            ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
        ctx.arc(bx, by, 11, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FF4F86")); ctx.fill()
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()

def egg(ctx, x, y, r, gt, a=1.0, crack=0.0, wob=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob * 0.12 * math.sin(gt * 14)); ctx.scale(a, a)
    ctx.save(); ctx.scale(0.78, 1.0); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(EGG)); ctx.fill()
    for (dx, dy, rr) in ((-0.3, -0.3, 0.1), (0.25, 0.1, 0.08), (-0.1, 0.45, 0.07)):
        ctx.arc(dx * r, dy * r, rr * r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(EGG_D)); ctx.fill()
    if crack > 0:
        pts = [(-0.75, -0.05), (-0.4, -0.25), (-0.15, 0.05), (0.15, -0.25), (0.45, 0.0), (0.75, -0.15)]
        n = max(2, int(len(pts) * crack))
        ctx.move_to(pts[0][0] * r, pts[0][1] * r)
        for px, py in pts[1:n]: ctx.line_to(px * r, py * r)
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def male_sign(ctx, x, y, r, col=CYAN, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(r * 0.32); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(r * 0.7, -r * 0.7); ctx.line_to(r * 1.6, -r * 1.6); ctx.stroke()
    ctx.move_to(r * 0.95, -r * 1.6); ctx.line_to(r * 1.6, -r * 1.6); ctx.line_to(r * 1.6, -r * 0.95); ctx.stroke()
    ctx.restore()

def cross(ctx, x, y, r, a):
    if a <= 0: return
    ctx.set_source_rgba(*hexc(RED, a)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.stroke()
    k = a; ctx.move_to(x - r * 0.7, y - r * 0.7); ctx.line_to(x - r * 0.7 + 1.4 * r * k, y - r * 0.7 + 1.4 * r * k); ctx.stroke()

def ground(ctx, y, a=0.6):
    ctx.rectangle(40, y, W - 230, 14); ctx.set_source_rgba(*hexc(LAND_D, a)); ctx.fill()

def question(ctx, gt, a):
    label(ctx, "?", 700, 560 + 12 * math.sin(gt * 5 + 1.5), 130, YELLOW, a)
    label(ctx, "?", 800, 470 + 12 * math.sin(gt * 5), 90, PINK, a)

def hook_scene(ctx, gt, extra=1.0):
    ground(ctx, 1080)
    komodo(ctx, 370, 965 + 3 * math.sin(gt * 2.2), 1.08, gt, bow=True)
    egg(ctx, 830, 1010, 66, gt, wob=0.5)
    male_sign(ctx, 170, 560, 46, CYAN, 1)
    cross(ctx, 195, 545, 92, 1)
    question(ctx, gt, extra)

def island(ctx, x, y, rx, ry, a, name, seed=0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.move_to(-rx, 0)
    for k in range(1, 13):
        ang = math.pi + k * math.pi * 2 / 12
        rr = 1 + 0.18 * math.sin(k * 2.3 + seed)
        ctx.line_to(rx * rr * math.cos(ang), ry * rr * math.sin(ang))
    ctx.close_path(); ctx.set_source_rgba(*hexc(LAND)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(LAND_D)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    label(ctx, name, x, y + ry + 60, 38, WHITE, a)

def fence(ctx, y0, y1):
    for k in range(9):
        x = 80 + k * 100
        rounded_rect(ctx, x, y0, 26, y1 - y0, 10); ctx.set_source_rgba(*hexc(FENCE)); ctx.fill()
    for yy in (y0 + 40, y1 - 60):
        ctx.rectangle(70, yy, 830, 20); ctx.set_source_rgba(*hexc(FENCE)); ctx.fill()

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    komodo(ctx, 420, 880 + 6 * math.sin(gt * 2), 1.15, gt, walk=1.0)
    a1 = ease_back(prog(t, 0.1, 0.5))
    pill(ctx, "KADAL TERBESAR", 440, 500, 50, YELLOW, a1, rot=-0.04)
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    if a2 > 0:
        # bendera merah putih
        ctx.save(); ctx.translate(440, 1130); ctx.scale(ease_back(a2), ease_back(a2))
        wv = 6 * math.sin(gt * 4)
        rounded_rect(ctx, -120, -55, 240, 55, 8); ctx.set_source_rgba(*hexc(RED)); ctx.fill()
        rounded_rect(ctx, -120, 0 + wv * 0, 240, 55, 8); ctx.set_source_rgba(1, 1, 1); ctx.fill()
        ctx.restore()
        pill(ctx, "ASLI INDONESIA", 440, 610, 44, GREEN, ease_back(a2), rot=0.04 + 0.02 * math.sin(gt * 3))

def s3(ctx, t, gt):
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    a1 = 1 - a2
    if a1 > 0:
        k = ease_in_out(prog(t, 0.2, 1.4))
        komodo(ctx, 450, 820, 0.95, gt, a=a1)
        y = 1020; x0 = 130; x1 = 130 + 640 * k
        ctx.set_source_rgba(*hexc(YELLOW, a1)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke()
        ctx.move_to(x0, y - 25); ctx.line_to(x0, y + 25); ctx.stroke()
        if k > 0.98: ctx.move_to(x1, y - 25); ctx.line_to(x1, y + 25); ctx.stroke()
        pill(ctx, "±3 METER", 450, 1110, 50, YELLOW, a1 * ease_back(prog(t, 1.0, 1.4)), rot=-0.03)
    if a2 > 0:
        rounded_rect(ctx, 60, 470, W - 270, 700, 60); ctx.set_source_rgba(*hexc(SEA, a2)); ctx.fill()
        for k in range(5):
            yy = 530 + k * 130; ph = gt * 2 + k
            ctx.move_to(90, yy)
            for xx in range(90, W - 230, 40): ctx.line_to(xx, yy + 8 * math.sin(xx / 40 + ph))
            ctx.set_source_rgba(*hexc(SEA_D, a2)); ctx.set_line_width(5); ctx.stroke()
        island(ctx, 200, 700, 95, 70, ease_back(prog(t, B2, B2 + 0.4)), "KOMODO", 1)
        island(ctx, 400, 880, 70, 55, ease_back(prog(t, B2 + 0.5, B2 + 0.9)), "RINCA", 2)
        island(ctx, 680, 700, 170, 80, ease_back(prog(t, B2 + 1.0, B2 + 1.4)), "FLORES", 3)
        komodo(ctx, 200, 690 + 3 * math.sin(gt * 3), 0.2 * ease_back(prog(t, B2, B2 + 0.4)), gt)

def s4(ctx, t, gt):
    fence(ctx, 560, 1100)
    pill(ctx, "2006 · INGGRIS", 450, 470, 48, CYAN, ease_back(prog(t, 0.0, 0.4)), rot=-0.03)
    komodo(ctx, 380, 960 + 3 * math.sin(gt * 2), 0.8, gt, bow=True)
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    for i, ex in enumerate((700, 790, 745)):
        ey = 1020 if i < 2 else 950
        egg(ctx, ex, ey, 46, gt, a=ease_back(prog(t, B2 + i * 0.25, B2 + i * 0.25 + 0.35)) if B2 < 100 else 0)
    if a2 > 0:
        male_sign(ctx, 760, 640, 40, CYAN, ease_back(a2))
        cross(ctx, 782, 627, 80, a2)

def s5(ctx, t, gt):
    ground(ctx, 1080)
    crk = prog(t, 0.0, 0.9)
    for i, ex in enumerate((250, 450, 650)):
        hatch = ease_back(prog(t, 0.9 + i * 0.25, 1.4 + i * 0.25))
        egg(ctx, ex, 1010, 70, gt, a=1 - 0.4 * hatch, crack=crk, wob=1 - hatch)
        if hatch > 0:
            komodo(ctx, ex - 10, 920 - 40 * hatch + 6 * math.sin(gt * 4 + i), 0.32 * hatch, gt + i, baby=True)
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    pill(ctx, "PARTENOGENESIS", 450, 560, 50, PINK, ease_back(a2), rot=0.03 * math.sin(gt * 3))
    for k in range(10):
        ang = k * math.pi / 5 + gt
        r = 330 + 15 * math.sin(gt * 4 + k)
        draw_drop(ctx, 450 + r * math.cos(ang), 900 + 0.5 * r * math.sin(ang), 9, prog(t, 1.0, 1.4) * 0.8, YELLOW)

def s6(ctx, t, gt):
    ground(ctx, 1080)
    for i, ex in enumerate((240, 470, 700)):
        a = ease_back(prog(t, i * 0.15, i * 0.15 + 0.4))
        komodo(ctx, ex - 30, 1000 + 6 * math.sin(gt * 4 + i), 0.42 * a, gt + i, walk=1.0, baby=True)
        male_sign(ctx, ex - 15, 740 + 10 * math.sin(gt * 3 + i), 34, CYAN, ease_back(prog(t, 0.5 + i * 0.2, 0.9 + i * 0.2)))
    pill(ctx, "SEMUA JANTAN!", 450, 500, 52, YELLOW, ease_back(prog(t, 1.0, 1.4)), rot=-0.04)

def s7(ctx, t, gt):
    hook_scene(ctx, gt, extra=prog(t, B2, B2 + 0.3) if B2 < 100 else 0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Hewan asli Indonesia ini bisa punya anak TANPA pejantan! 🦎

Namanya komodo, kadal terbesar di dunia. Panjangnya bisa sampai sekitar 3 meter, dan di alam liar cuma ada di Indonesia: Pulau Komodo, Rinca, Flores, dan beberapa pulau kecil di sekitarnya. 🇮🇩

Tahun 2006, dua komodo betina di kebun binatang Inggris (Chester Zoo dan London Zoo) bertelur padahal tidak tinggal bersama pejantan, dan telurnya menetas tanpa dibuahi! Ini disebut partenogenesis, kelahiran tanpa pembuahan. Hasilnya dimuat di jurnal Nature. 🥚

🧠 Fakta bonus: semua bayi komodo hasil partenogenesis itu jantan! Ini karena cara kerja kromosom seks pada komodo berbeda dengan manusia.

💡 Komodo termasuk satwa dilindungi. Kalau ke Taman Nasional Komodo, selalu ikuti arahan ranger ya! 🏝️

👉 Kamu pernah lihat komodo langsung? Cerita di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta komodo 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #komodo #faktahewan #indonesia #faktasains"""
