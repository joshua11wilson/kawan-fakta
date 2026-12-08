"""Episode 016 — Rafflesia: bunga tunggal terbesar di dunia, tapi nggak punya daun, batang, atau akar.
Sumber: Guinness World Records "Largest single flower" (Rafflesia arnoldii, bunga tunggal terbesar; spesimen 111 cm
di Sumatra Barat, Jan 2020; bisa sampai 11 kg; tanpa daun, batang, akar, hidup sebagai parasit di tanaman merambat
hutan; bau busuk untuk menarik lalat penyerbuk; setelah berbulan-bulan berkembang, bunga mekar hanya sekitar seminggu);
Britannica "Rafflesia" (bunga individu terbesar, hingga 11 kg & hampir 1 m; tanpa daun, akar, batang; parasit pada
akar tanaman merambat Tetrastigma; bau bangkai beberapa hari saat mekar, diserbuki lalat pemakan bangkai; hutan
pegunungan Sumatra dan Kalimantan); AMNH OLogy "Rafflesia arnoldii" (bunga terbesar, ±1 m, tanpa batang/daun/akar,
bau daging busuk menarik lalat bangkai).
"""
from kf_lib import *

TITLE = "Bunga Terbesar di Dunia Nggak Punya Daun?"
SLUG = "016-rafflesia"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Rekor dunia"

LINES = [
 "Bunga terbesar di dunia, ternyata nggak punya daun, batang, atau akar!",
 "Namanya Rafflesia, dan dia tumbuh di hutan Sumatra, dan Kalimantan.",
 "Lebarnya bisa sekitar satu meter, beratnya sampai sebelas kilo!",
 "Terus, makannya gimana? Dia numpang hidup, alias parasit, di tanaman merambat.",
 "Pas mekar, baunya kayak daging busuk, buat memanggil lalat penyerbuk!",
 "Ternyata, setelah berbulan-bulan jadi kuncup, mekarnya cuma sekitar seminggu!",
 "Kirim ke temanmu, dan follow ya. Jadi, ingat,",
]
MIN_DUR = [3.8, 4.0, 4.0, 4.6, 4.2, 4.4, 3.6]

TEXTS = [
 [(0, ["Bunga *terbesar* dunia", "*nggak* punya *daun!*"])],
 [(0, ["Namanya *Rafflesia*"]), (0.45, ["Tumbuh di *Sumatra*", "& *Kalimantan*"])],
 [(0, ["Lebarnya sekitar", "*1 meter!*"]), (0.5, ["Beratnya sampai", "*11 kg!*"])],
 [(0, ["Nggak punya daun,", "makannya *gimana?*"]), (0.45, ["Dia *parasit* di", "tanaman *merambat*"])],
 [(0, ["Baunya kayak", "*daging* *busuk!*"]), (0.5, ["Buat memanggil", "*lalat* penyerbuk"])],
 [(0, ["Kuncupnya tumbuh", "*berbulan-bulan*"]), (0.5, ["Mekarnya cuma", "sekitar *seminggu!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Bunga *terbesar* dunia", "*nggak* punya *daun!*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta bunga!"

PET = "#C2352B"; PET_D = "#7E1F1A"; SPOT = "#F6E3CB"; RIM = "#D9573F"; DISC = "#F2DCC0"; DISC_D = "#C9A27E"
BUD = "#7A3B2A"; BUD_D = "#4E2219"; LEAF = "#5BBF4A"; LEAF_D = "#2F7D2A"; VINE = "#8D5A3B"; VINE_D = "#5E3A24"
STINK = "#A5D86A"; RED = "#FF4D4D"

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
    blink = (gt % 3.1) < 0.12
    for ex in (-0.28, 0.28):
        if blink:
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s)
            ctx.move_to(x + (ex - 0.08) * s, y); ctx.line_to(x + (ex + 0.08) * s, y); ctx.stroke()
        else:
            ctx.new_path(); ctx.arc(x + ex * s, y, 0.09 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ctx.arc(x + (ex + 0.03) * s, y - 0.03 * s, 0.03 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path()
    if mood == "shock":
        ctx.arc(x, y + 0.25 * s, 0.08 * s, 0, 2 * math.pi); ctx.fill()
    elif mood == "smug":
        ctx.move_to(x - 0.15 * s, y + 0.2 * s); ctx.curve_to(x - 0.05 * s, y + 0.28 * s, x + 0.1 * s, y + 0.24 * s, x + 0.2 * s, y + 0.12 * s); ctx.stroke()
    elif mood == "sleep":
        for ex in (-0.28, 0.28):
            pass
        ctx.arc(x, y + 0.2 * s, 0.06 * s, 0, 2 * math.pi); ctx.stroke()
    else:
        ctx.arc(x, y + 0.14 * s, 0.13 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.45, 0.45):
        ctx.new_path(); ctx.arc(x + ex * s, y + 0.16 * s, 0.07 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55); ctx.fill()

def rafflesia(ctx, x, y, s, gt, open_=1.0, mood="happy", a=1.0, rot=0.0):
    """Bunga Rafflesia kartun: 5 kelopak merah bertotol krem, cakram tengah pucat berwajah."""
    if a <= 0 or s <= 1: return
    ctx.push_group()
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.92); ctx.rotate(rot + 0.04 * math.sin(gt * 1.6))
    o = clamp(open_)
    for k in range(5):
        ang = -math.pi / 2 + 2 * math.pi * k / 5 + 0.03 * math.sin(gt * 2 + k)
        ctx.save(); ctx.rotate(ang); ctx.translate(s * (0.25 + 0.33 * o), 0); ctx.scale(0.5 + 0.5 * o, 1)
        ctx.save(); ctx.scale(1, 0.84); ctx.new_path(); ctx.arc(0, 0, s * 0.5, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(PET)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(PET_D)); ctx.set_line_width(s * 0.035); ctx.stroke()
        for (dx, dy, r) in [(0.1, -0.18, 0.07), (0.26, 0.05, 0.06), (0.05, 0.16, 0.08), (-0.12, -0.02, 0.05),
                            (0.3, -0.2, 0.045), (0.22, 0.25, 0.05), (-0.05, -0.3, 0.04), (0.36, 0.12, 0.035)]:
            ctx.new_path(); ctx.arc(dx * s, dy * s, r * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SPOT, 0.95)); ctx.fill()
        ctx.restore()
    # cincin (diafragma) & cakram tengah
    ctx.new_path(); ctx.arc(0, 0, s * 0.4, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(RIM)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PET_D)); ctx.set_line_width(s * 0.03); ctx.stroke()
    for k in range(14):
        an = 2 * math.pi * k / 14
        ctx.new_path(); ctx.arc(math.cos(an) * s * 0.34, math.sin(an) * s * 0.34, s * 0.03, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(SPOT, 0.9)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, s * 0.27, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(DISC)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(DISC_D)); ctx.set_line_width(s * 0.02); ctx.stroke()
    ctx.rotate(-(rot + 0.04 * math.sin(gt * 1.6)))
    face(ctx, 0, -s * 0.03, s * 0.26, gt, mood)
    ctx.restore()
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)

def bud(ctx, x, y, s, gt, a=1.0):
    """Kuncup Rafflesia: bola cokelat berlapis seperti kubis."""
    if a <= 0 or s <= 1: return
    ctx.save(); ctx.translate(x, y)
    ctx.new_path(); ctx.save(); ctx.scale(1, 0.85); ctx.arc(0, 0, s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(BUD, a)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(BUD_D, a)); ctx.set_line_width(s * 0.05); ctx.stroke()
    for k in range(5):
        an = -math.pi / 2 + (k - 2) * 0.55
        ctx.new_path(); ctx.save(); ctx.rotate(an + math.pi / 2); ctx.scale(0.55, 1)
        ctx.arc(0, -s * 0.1, s * 0.7, math.pi * 1.05, math.pi * 1.95); ctx.restore()
        ctx.set_source_rgba(*hexc(BUD_D, 0.8 * a)); ctx.set_line_width(s * 0.05); ctx.stroke()
    ctx.restore()
    face(ctx, x, y + s * 0.15, s * 0.6, gt, "sleep")

def leaf(ctx, x, y, s, ang, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.new_path(); ctx.move_to(-s, 0); ctx.curve_to(-s * 0.4, -s * 0.6, s * 0.4, -s * 0.6, s, 0)
    ctx.curve_to(s * 0.4, s * 0.6, -s * 0.4, s * 0.6, -s, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(LEAF, a)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(LEAF_D, a)); ctx.set_line_width(s * 0.08); ctx.stroke()
    ctx.move_to(-s * 0.85, 0); ctx.line_to(s * 0.85, 0); ctx.stroke()
    ctx.restore()

def stem_icon(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, s); ctx.curve_to(-s * 0.2, s * 0.3, s * 0.2, -s * 0.3, 0, -s)
    ctx.set_source_rgba(*hexc(LEAF_D, a)); ctx.set_line_width(s * 0.22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()

def root_icon(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(*hexc(VINE, a)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(s * 0.16); ctx.move_to(0, -s); ctx.line_to(0, s * 0.2); ctx.stroke()
    ctx.set_line_width(s * 0.1)
    for dx in (-1, 1):
        ctx.move_to(0, -s * 0.2); ctx.curve_to(dx * s * 0.3, 0, dx * s * 0.6, s * 0.3, dx * s * 0.7, s * 0.9); ctx.stroke()
        ctx.move_to(0, s * 0.1); ctx.curve_to(dx * s * 0.2, s * 0.4, dx * s * 0.25, s * 0.7, dx * s * 0.3, s); ctx.stroke()
    ctx.restore()

def cross(ctx, x, y, s, a):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY2, 0.85)); ctx.fill()
    ctx.set_source_rgba(*hexc(RED)); ctx.set_line_width(s * 0.16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(0, 0, s, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(-s * 0.7, s * 0.7); ctx.line_to(s * 0.7, -s * 0.7); ctx.stroke()
    ctx.restore()

def no_icons(ctx, gt, a=1.0):
    """Ikon daun, batang, akar dicoret — melayang di sekitar bunga."""
    if a <= 0: return
    pos = [(170, 470, "daun"), (760, 470, "batang"), (790, 1075, "akar")]
    for k, (x, y, kind) in enumerate(pos):
        yy = y + 10 * math.sin(gt * 3 + k * 2)
        ctx.push_group()
        ctx.new_path(); ctx.arc(x, yy, 78, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY2, 0.9)); ctx.fill()
        if kind == "daun": leaf(ctx, x, yy, 50, -0.6)
        elif kind == "batang": stem_icon(ctx, x, yy, 48)
        else: root_icon(ctx, x, yy, 50)
        ctx.set_source_rgba(*hexc(RED)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.arc(x, yy, 78, 0, 2 * math.pi); ctx.stroke()
        ctx.move_to(x - 55, yy + 55); ctx.line_to(x + 55, yy - 55); ctx.stroke()
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)

def hook_scene(ctx, gt, icons=1.0):
    rafflesia(ctx, 465, 800, 290, gt, 1.0, "smug")
    no_icons(ctx, gt, icons)

def tree(ctx, x, y, s, gt, ph=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.03 * math.sin(gt * 1.5 + ph))
    ctx.rectangle(-s * 0.1, -s * 0.2, s * 0.2, s * 0.9); ctx.set_source_rgba(*hexc(VINE_D)); ctx.fill()
    for (dx, dy, r, c) in [(-0.35, -0.45, 0.42, LEAF_D), (0.35, -0.45, 0.42, LEAF_D), (0, -0.8, 0.5, LEAF), (-0.2, -0.35, 0.35, LEAF), (0.25, -0.3, 0.33, LEAF)]:
        ctx.new_path(); ctx.arc(dx * s, dy * s, r * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.restore()

def fly(ctx, x, y, s, gt, ph=0.0):
    flap = 0.5 + 0.5 * math.sin(gt * 40 + ph)
    ctx.save(); ctx.translate(x, y)
    for dx in (-1, 1):
        ctx.save(); ctx.translate(dx * s * 0.2, -s * 0.35); ctx.rotate(dx * (0.5 + 0.5 * flap)); ctx.scale(0.55, 1)
        ctx.new_path(); ctx.arc(0, -s * 0.35, s * 0.45, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.65); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.scale(0.8, 1); ctx.new_path(); ctx.arc(0, 0, s * 0.5, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#3A3F5C")); ctx.fill()
    for ex in (-1, 1):
        ctx.new_path(); ctx.arc(ex * s * 0.2, -s * 0.28, s * 0.18, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(RED)); ctx.fill()
    ctx.restore()

def stink(ctx, x, y, gt, a=1.0, n=5, spread=320):
    if a <= 0: return
    for k in range(n):
        u = (gt * 0.45 + k / n) % 1
        bx = x + (k - (n - 1) / 2) * spread / max(1, n - 1)
        ctx.new_path()
        for j in range(0, 31):
            v = j / 30
            px = bx + 22 * math.sin(v * 9 + gt * 3 + k); py = y - 60 - 300 * u - 160 * v
            (ctx.move_to if j == 0 else ctx.line_to)(px, py)
        ctx.set_source_rgba(*hexc(STINK, a * 0.9 * math.sin(math.pi * u))); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def vine(ctx, gt, y=1060, a=1.0):
    ctx.new_path()
    for j in range(-20, 1001, 20):
        py = y + 30 * math.sin(j / 120 + 0.5)
        (ctx.move_to if j == -20 else ctx.line_to)(j, py)
    ctx.set_source_rgba(*hexc(VINE_D, a)); ctx.set_line_width(46); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(VINE, a)); ctx.set_line_width(32); ctx.stroke()
    for k, j in enumerate([60, 230, 720, 880]):
        py = y + 30 * math.sin(j / 120 + 0.5)
        leaf(ctx, j, py - 50 + 6 * math.sin(gt * 2 + k), 48, -0.9 + 0.15 * math.sin(gt * 2 + k) + (k % 2) * 1.8, a)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    a2 = prog(t, B2 - 0.2, B2 + 0.4) if B2 < 100 else 0
    for k, (x, y, s) in enumerate([(90, 1150, 190), (850, 1150, 200), (250, 1180, 150), (690, 1185, 150)]):
        g = ease_back(prog(t, B2 - 0.2 + 0.1 * k, B2 + 0.3 + 0.1 * k)) if B2 < 100 else 0
        if g > 0:
            ctx.save(); ctx.translate(x, y); ctx.scale(g, g); tree(ctx, 0, 0, s, gt, k); ctx.restore()
    s = 250 * ease_back(prog(t, 0.0, 0.6)) * (1 - 0.18 * ease_in_out(a2))
    rafflesia(ctx, 465, 760 + 10 * math.sin(gt * 2), s, gt, 1.0, "happy")
    pill(ctx, "RAFFLESIA", 465, 470, 60, PINK, ease_back(prog(t, 0.4, 0.8)), rot=-0.04 * math.sin(gt * 2))
    pill(ctx, "SUMATRA", 250, 1060, 44, GREEN, ease_back(prog(t, B2 + 0.2, B2 + 0.6)) if B2 < 100 else 0, rot=-0.06)
    pill(ctx, "KALIMANTAN", 680, 1060, 44, GREEN, ease_back(prog(t, B2 + 0.5, B2 + 0.9)) if B2 < 100 else 0, rot=0.05)

def s3(ctx, t, gt):
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    sh = 1 - 0.12 * ease_in_out(a2)
    fx = 465 - 120 * ease_in_out(a2)
    rafflesia(ctx, fx, 740, 270 * sh, gt, 1.0, "smug")
    # penggaris ±1 meter
    g = ease_out(prog(t, 0.3, 1.0))
    half = 290 * sh * g
    if g > 0:
        y = 1070
        ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(fx - half, y); ctx.line_to(fx + half, y); ctx.stroke()
        for dx in (-1, 1):
            ctx.move_to(fx + dx * half, y - 30); ctx.line_to(fx + dx * half, y + 30); ctx.stroke()
            ctx.move_to(fx + dx * (half - 30), y - 22); ctx.line_to(fx + dx * half, y); ctx.line_to(fx + dx * (half - 30), y + 22); ctx.stroke()
        pill(ctx, "± 1 METER", fx, 1150, 46, YELLOW, ease_back(prog(t, 0.8, 1.2)))
    # pemberat 11 kg
    if a2 > 0:
        wy = 520 + 260 * ease_out(a2) + 6 * math.sin(gt * 3); wx = 760; s = 100 * ease_back(a2)
        ctx.save(); ctx.translate(wx, wy)
        ctx.new_path(); ctx.arc(0, -s * 0.75, s * 0.35, math.pi, 2 * math.pi); ctx.set_source_rgba(*hexc("#8A93B0")); ctx.set_line_width(s * 0.18); ctx.stroke()
        ctx.move_to(-s * 0.6, -s * 0.6); ctx.line_to(s * 0.6, -s * 0.6); ctx.line_to(s * 0.85, s * 0.6); ctx.line_to(-s * 0.85, s * 0.6); ctx.close_path()
        ctx.set_source_rgba(*hexc("#5C6688")); ctx.fill()
        ctx.restore()
        label(ctx, "11 kg", wx, wy + 25, 58, WHITE, a2)

def s4(ctx, t, gt):
    vine(ctx, gt)
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    rafflesia(ctx, 465, 800, 230, gt, 1.0, "shock" if a2 < 0.5 else "smug")
    if a2 <= 0:
        label(ctx, "?", 170, 640 + 12 * math.sin(gt * 5), 130, YELLOW, prog(t, 0.2, 0.6))
        label(ctx, "?", 770, 600 + 12 * math.sin(gt * 5 + 1.5), 100, PINK, prog(t, 0.4, 0.8))
    else:
        # nutrisi mengalir dari tanaman merambat ke bunga
        for k in range(10):
            u = (gt * 0.5 + k / 10) % 1
            side = -1 if k % 2 else 1
            x = 465 + side * 440 * (1 - u); y = 1060 + 30 * math.sin(x / 120 + 0.5)
            if u > 0.85: y -= (u - 0.85) / 0.15 * 120
            ctx.new_path(); ctx.arc(x, y, 14, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(GREEN, a2 * min(1, (1 - u) * 6))); ctx.fill()
        pill(ctx, "PARASIT", 465, 470, 60, YELLOW, ease_back(a2), rot=0.05 * math.sin(gt * 3))

def s5(ctx, t, gt):
    rafflesia(ctx, 465, 860, 260, gt, 1.0, "smug")
    stink(ctx, 465, 760, gt, prog(t, 0.2, 0.8) * (1 - 0.5 * (prog(t, B2 - 0.3, B2 + 0.3) if B2 < 100 else 0)))
    a2 = prog(t, B2 - 0.3, B2 + 0.3) if B2 < 100 else 0
    for k in range(4):
        ang = gt * (1.4 + 0.2 * k) + k * 1.7
        r = 360 - 30 * k
        x = 465 + r * math.cos(ang); y = 720 + 230 * math.sin(ang * 1.3)
        ez = ease_out(a2)
        x = x * ez + (-100 if k % 2 else 1100) * (1 - ez); y = y * ez + 500 * (1 - ez)
        if a2 > 0: fly(ctx, x, y, 75, gt, k)
    pill(ctx, "BAU BANGKAI!", 465, 470, 54, GREEN, ease_back(prog(t, 0.6, 1.0)) * (1 - a2), rot=-0.05)

def s6(ctx, t, gt):
    a2 = prog(t, B2 - 0.2, B2 + 0.6) if B2 < 100 else 0
    grow = ease_out(prog(t, 0.0, max(0.5, (B2 if B2 < 100 else 3) - 0.2)))
    if a2 < 1:
        bud(ctx, 465, 850, (70 + 120 * grow) * (1 - a2 * 0.6), gt, 1 - a2)
    if a2 > 0:
        rafflesia(ctx, 465, 820, 270 * ease_back(a2), gt, ease_out(a2), "happy")
    # kalender bulan
    ca = ease_back(prog(t, 0.3, 0.7)) * (1 - a2)
    if ca > 0:
        ctx.save(); ctx.translate(780, 560); ctx.scale(ca, ca); ctx.rotate(0.06 * math.sin(gt * 2))
        rounded_rect(ctx, -90, -80, 180, 170, 24); ctx.set_source_rgba(1, 1, 1); ctx.fill()
        rounded_rect(ctx, -90, -80, 180, 55, 24); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
        ctx.rectangle(-90, -45, 180, 20); ctx.fill()
        n = int(1 + (gt * 3) % 9)
        set_font(ctx, 70); txt = str(n); e = ctx.text_extents(txt)
        ctx.move_to(-e.x_advance / 2, 70); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
        ctx.restore()
        label(ctx, "BULAN", 780, 700, 40, WHITE, ca)
    pill(ctx, "± 7 HARI", 465, 470, 56, YELLOW, ease_back(prog(t, B2 + 0.4, B2 + 0.8)) if B2 < 100 else 0, rot=-0.05)

def s7(ctx, t, gt):
    hook_scene(ctx, gt, icons=prog(t, B2, B2 + 0.3) if B2 < 100 else 0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Bunga terbesar di dunia ternyata nggak punya daun, batang, atau akar! 🌺

Namanya Rafflesia, tumbuh di hutan Sumatra dan Kalimantan. Lebarnya bisa sekitar 1 meter dan beratnya sampai 11 kg. Guinness World Records mencatat satu bunga di Sumatra Barat (2020) lebarnya 111 cm! 😮

Tanpa daun, dia nggak bisa bikin makanan sendiri. Jadi Rafflesia hidup sebagai parasit, numpang di tanaman merambat. Pas mekar, baunya kayak daging busuk, buat memanggil lalat yang membantu penyerbukan. 🪰

🧠 Fakta bonus: kuncupnya butuh berbulan-bulan untuk tumbuh, tapi bunganya cuma mekar sekitar seminggu.

💡 Tips: Rafflesia termasuk bunga langka. Kalau ketemu di hutan, cukup difoto, jangan dipetik atau diinjak ya!

👉 Kamu pernah lihat Rafflesia langsung? Cerita di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta bunga 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #rekordunia #rafflesia #faktaindonesia #tumbuhan"""
