"""Episode 015 — Kenapa minyak nggak hilang cuma pakai air, dan bagaimana sabun bekerja.
Sumber: Britannica "How Does Soap Work?" (molekul sabun punya ujung hidrofilik yang suka air dan ekor hidrofobik
yang suka minyak/lemak; ekor menempel ke minyak, molekul-molekul mengepung kotoran membentuk misel yang bisa
terbawa air saat dibilas); OpenStax Organic Chemistry 27.2 "Soap" (sabun dibuat dengan menghidrolisis lemak/minyak
memakai basa seperti NaOH — saponifikasi; ekor hidrokarbon larut dalam minyak, kepala karboksilat ionik menghadap
air, membentuk misel yang membungkus minyak lalu terbilas); Popular Science "How does soap keep you clean? A chemist
explains" & TeachEngineering "Oil and Water: Washing Up with Surfactants" (minyak dan air tidak bercampur sehingga
air saja tidak bisa mengangkat minyak; surfaktan menjembatani keduanya).
"""
from kf_lib import *

TITLE = "Kenapa Minyak Nggak Hilang Cuma Pakai Air?"
SLUG = "015-sabun-minyak"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sains sehari-hari"

LINES = [
 "Kenapa minyak di piring, nggak hilang kalau cuma dibilas air?",
 "Soalnya, minyak dan air nggak bisa bercampur. Airnya cuma lewat!",
 "Untung ada sabun! Molekulnya punya kepala yang suka air, dan ekor yang suka minyak.",
 "Ekornya menancap ke minyak, sampai minyaknya terbungkus jadi bola kecil, namanya misel.",
 "Ternyata, misel bisa tersebar di air, jadi minyaknya ikut terbilas!",
 "Uniknya, sabun sendiri dibuat dari minyak atau lemak, yang direaksikan dengan basa!",
 "Kirim ke temanmu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.4, 4.0, 4.8, 4.8, 4.2, 4.4, 3.8]

TEXTS = [
 [(0, ["Minyak *nggak* *hilang*", "cuma pakai *air?*"])],
 [(0, ["Minyak & air", "*nggak* *bercampur!*"]), (0.55, ["Air cuma *lewat*,", "minyak tetap *nempel*"])],
 [(0, ["Molekul *sabun* punya", "*kepala* suka air"]), (0.55, ["dan *ekor* yang", "suka *minyak*"])],
 [(0, ["Ekornya *menancap*", "ke minyak"]), (0.45, ["Minyak terbungkus jadi", "bola *misel*"])],
 [(0, ["*Misel* bisa", "tersebar di *air*"]), (0.5, ["Minyak ikut", "*terbilas!*"])],
 [(0, ["Sabun dibuat dari", "*minyak* atau *lemak!*"]), (0.5, ["Minyak + *basa*", "= *sabun*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Jadi, kenapa *minyak*", "nggak hilang pakai *air?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke partner cuci piring!"

OIL = "#F5B82E"; OIL_D = "#C9861A"; PLATE = "#F4F6FB"; PLATE_D = "#BFC8DA"; WATER = "#4FC3F7"
SOAP = "#B39DDB"; SOAP_D = "#7E57C2"; HEAD = CYAN; TAIL = PINK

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
            ctx.arc(x + ex * s, y, 0.09 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ctx.arc(x + (ex + 0.03) * s, y - 0.03 * s, 0.03 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "shock":
        ctx.arc(x, y + 0.25 * s, 0.08 * s, 0, 2 * math.pi); ctx.fill()
    elif mood == "smug":
        ctx.move_to(x - 0.15 * s, y + 0.2 * s); ctx.curve_to(x - 0.05 * s, y + 0.28 * s, x + 0.1 * s, y + 0.24 * s, x + 0.2 * s, y + 0.12 * s); ctx.stroke()
    else:
        ctx.arc(x, y + 0.14 * s, 0.13 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.45, 0.45):
        ctx.arc(x + ex * s, y + 0.16 * s, 0.07 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55); ctx.fill()

def plate(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.42)
    ctx.arc(0, 0, s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLATE_D)); ctx.fill()
    ctx.arc(0, -14, s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLATE)); ctx.fill()
    ctx.arc(0, -14, s * 0.68, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#E3E8F2")); ctx.fill()
    ctx.restore()

def oil_blob(ctx, x, y, r, gt, mood="smug", a=1.0, sx=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.new_path()
    n = 40
    for k in range(n + 1):
        ang = 2 * math.pi * k / n
        rr = r * (1 + 0.06 * math.sin(3 * ang + gt * 3) + 0.04 * math.sin(5 * ang - gt * 2))
        px, py = rr * math.cos(ang) * sx, rr * math.sin(ang) * 0.8
        (ctx.move_to if k == 0 else ctx.line_to)(px, py)
    ctx.close_path()
    ctx.set_source_rgba(*hexc(OIL, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(OIL_D, a)); ctx.set_line_width(max(3, r * 0.05)); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.6); ctx.arc(-r * 0.35, -r * 0.6, r * 0.18, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.fill()
    if mood:
        ctx.push_group(); face(ctx, 0, -r * 0.05, r * 0.75, gt, mood); g = ctx.pop_group()
        ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()

def soap_mol(ctx, hx, hy, ang, L, a=1.0, hr=16, gt=0.0, ph=0.0):
    """Molekul sabun: kepala (suka air) di (hx,hy), ekor zigzag ke arah ang sepanjang L."""
    if a <= 0: return
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(ang)
    n = 6; seg = L / n
    ctx.move_to(0, 0)
    for k in range(1, n + 1):
        ctx.line_to(k * seg, (hr * 0.45) * (1 if k % 2 else -1) + 3 * math.sin(gt * 6 + ph + k))
    ctx.set_source_rgba(*hexc(TAIL, a)); ctx.set_line_width(max(4, hr * 0.42)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    ctx.arc(0, 0, hr, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(HEAD, a)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.set_line_width(max(2, hr * 0.15)); ctx.stroke()
    ctx.restore()

def micelle(ctx, x, y, R, gt, a=1.0, gather=1.0, n=16, mood="shock", spin=0.0):
    """Bola minyak dikepung molekul sabun (ekor menghadap ke dalam). gather 0..1 = molekul berdatangan."""
    oil_blob(ctx, x, y, R, gt, mood, a)
    g = ease_out(gather)
    for k in range(n):
        ang = 2 * math.pi * k / n + spin
        far = R + 30 + (1 - g) * (260 + 60 * math.sin(k * 2.3))
        hx = x + far * math.cos(ang); hy = y + far * math.sin(ang) * 0.85
        soap_mol(ctx, hx, hy, ang + math.pi + (1 - g) * 0.8 * math.sin(k), R * 0.55 + 20, a * min(1, gather * 3), hr=R * 0.16 + 6, gt=gt, ph=k)

def bubble(ctx, x, y, r, a):
    if a <= 0: return
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.75 * a); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.18, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.fill()

def soap_bar(ctx, x, y, s, gt, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    rounded_rect(ctx, -s, -0.55 * s + 18, 2 * s, 1.1 * s, 0.35 * s); ctx.set_source_rgba(*hexc(SOAP_D)); ctx.fill()
    rounded_rect(ctx, -s, -0.55 * s, 2 * s, 1.1 * s, 0.35 * s); ctx.set_source_rgba(*hexc(SOAP)); ctx.fill()
    rounded_rect(ctx, -0.8 * s, -0.4 * s, 0.7 * s, 0.18 * s, 0.09 * s); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    face(ctx, 0, 0.0, 0.55 * s, gt, "happy")
    ctx.restore()
    for k in range(5):
        u = (gt * 0.45 + k / 5) % 1
        bubble(ctx, x - 0.8 * s + k * 0.4 * s + 15 * math.sin(gt * 2 + k), y - 0.6 * s - 220 * u, 14 + 12 * (k % 3), a * (1 - u))

def falling_water(ctx, gt, x0, x1, ytop, ybot, a=1.0, n=7):
    for k in range(n):
        u = (gt * 0.9 + k / n) % 1
        x = x0 + (x1 - x0) * ((k * 0.37) % 1)
        draw_drop(ctx, x, ytop + (ybot - ytop) * u, 18, a * min(1, (1 - u) * 4), WATER)

def question(ctx, gt, a):
    label(ctx, "?", 160, 560 + 12 * math.sin(gt * 5 + 1.5), 130, YELLOW, a)
    label(ctx, "?", 790, 520 + 12 * math.sin(gt * 5), 100, PINK, a)

def hook_scene(ctx, gt, extra=1.0):
    plate(ctx, 465, 930, 330)
    oil_blob(ctx, 465, 870, 150, gt, "smug", sx=1.25)
    # air dibilas: tetes jatuh lalu terpental ke samping
    for k in range(8):
        u = (gt * 0.8 + k / 8) % 1
        side = -1 if k % 2 else 1
        if u < 0.5:
            x = 465 + side * (60 + 25 * (k % 3)); y = 450 + 760 * u
        else:
            v = (u - 0.5) * 2
            x = 465 + side * (60 + 25 * (k % 3) + 300 * v); y = 830 - 160 * v + 360 * v * v
        draw_drop(ctx, x, y, 20, min(1, (1 - u) * 3), WATER)
    question(ctx, gt, extra)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    a2 = prog(t, B2 - 0.2, B2 + 0.4) if B2 < 100 else 0
    # gelas berisi air + minyak di atas
    gx, gy, gw, gh = 300, 520, 300, 560
    gs = ease_back(prog(t, 0.0, 0.5))
    ctx.save(); ctx.translate(gx, gy + gh / 2); ctx.scale(gs * (1 - 0.35 * ease_in_out(a2)), gs * (1 - 0.35 * ease_in_out(a2)))
    ctx.translate(-gx - (-120 * ease_in_out(a2) / max(0.01, gs)), -gy - gh / 2)
    x0 = gx - gw / 2
    wave = 10 * math.sin(gt * 3)
    rounded_rect(ctx, x0 + 12, gy + 200, gw - 24, gh - 212, 30); ctx.set_source_rgba(*hexc(WATER, 0.75)); ctx.fill()
    ctx.rectangle(x0 + 12, gy + 120 + wave * 0.3, gw - 24, 80); ctx.set_source_rgba(*hexc(OIL, 0.95)); ctx.fill()
    ctx.move_to(x0 + 12, gy + 200); ctx.line_to(x0 + gw - 12, gy + 200)
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(5); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
    rounded_rect(ctx, x0, gy, gw, gh, 36); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(10); ctx.stroke()
    label(ctx, "MINYAK", gx, gy + 175, 40, NAVY1 if False else WHITE, 1)
    label(ctx, "AIR", gx, gy + 400, 48, WHITE, 1)
    ctx.restore()
    pill(ctx, "NGGAK CAMPUR!", 680, 640, 44, PINK, ease_back(prog(t, 0.5, 0.9)) * (1 - a2), rot=0.06)
    if a2 > 0:
        plate(ctx, 620, 1000, 230)
        oil_blob(ctx, 620, 950, 105, gt, "smug", a2, sx=1.2)
        for k in range(6):
            u = (gt * 1.0 + k / 6) % 1
            side = -1 if k % 2 else 1
            if u < 0.5:
                x = 620 + side * 40; y = 480 + 860 * u
            else:
                v = (u - 0.5) * 2; x = 620 + side * (40 + 220 * v); y = 910 - 100 * v + 300 * v * v
            draw_drop(ctx, x, y, 16, a2 * min(1, (1 - u) * 3), WATER)
        pill(ctx, "CUMA LEWAT", 620, 1160, 40, CYAN, ease_back(a2), rot=-0.04)

def s3(ctx, t, gt):
    a1 = ease_back(prog(t, 0.0, 0.5))
    soap_bar(ctx, 240, 560, 110, gt, a1, rot=-0.1 + 0.05 * math.sin(gt * 2))
    # molekul raksasa
    m = ease_back(prog(t, 0.4, 0.9))
    cx, cy = 280, 900
    soap_mol(ctx, cx, cy, -0.05 + 0.04 * math.sin(gt * 2), 470 * m, 1 if m > 0 else 0, hr=70 * m + 1, gt=gt)
    if m > 0:
        ctx.save(); ctx.translate(cx, cy); face(ctx, 0, -5, 60, gt, "happy"); ctx.restore()
    hl = 0.5 + 0.5 * math.sin(gt * 6)
    la = prog(t, 0.8, 1.2)
    label(ctx, "KEPALA", cx, cy - 110, 46, HEAD, la)
    label(ctx, "suka air", cx, cy + 135, 38, WHITE, la)
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    label(ctx, "EKOR", 560, cy - 90, 50, TAIL, a2)
    label(ctx, "suka minyak", 560, cy + 120, 38, WHITE, a2)
    if a2 > 0:
        oil_blob(ctx, 830, cy + 10, 70, gt, "shock", a2)
        for k in range(3):
            draw_drop(ctx, 300 + k * 60, 1080 + 8 * math.sin(gt * 4 + k), 14, la * 0.9, WATER)
    else:
        for k in range(3):
            draw_drop(ctx, 300 + k * 60, 1080 + 8 * math.sin(gt * 4 + k), 14, la * 0.9, WATER)

def s4(ctx, t, gt):
    cx, cy = 465, 820
    gather = prog(t, 0.2, (B2 + 0.4) if B2 < 100 else 2.5)
    micelle(ctx, cx, cy, 150, gt, 1.0, gather, n=18, mood="shock", spin=0.15 * math.sin(gt * 0.8))
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    if a2 > 0:
        ctx.new_path(); ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.85)
        ctx.arc(0, 0, 395 + 10 * math.sin(gt * 4), 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(YELLOW, 0.9 * a2)); ctx.set_line_width(8); ctx.set_dash([24, 18], gt * 40); ctx.stroke(); ctx.set_dash([])
        pill(ctx, "MISEL", cx, 1170, 54, YELLOW, ease_back(a2), rot=0.04 * math.sin(gt * 3))

def s5(ctx, t, gt):
    # aliran air ke kanan bawah, misel-misel ikut hanyut
    for k in range(5):
        yy = 560 + k * 140
        ctx.new_path()
        for j in range(0, 961, 20):
            y = yy + 18 * math.sin(j / 70 - gt * 4 + k)
            (ctx.move_to if j == 0 else ctx.line_to)(j, y)
        ctx.set_source_rgba(*hexc(WATER, 0.35)); ctx.set_line_width(10); ctx.stroke()
    a2 = prog(t, B2 - 0.2, B2 + 0.4) if B2 < 100 else 0
    speed = 60 + 200 * a2
    pos = [(0.0, 650, 80), (0.33, 900, 70), (0.66, 760, 90), (0.15, 1080, 60), (0.8, 1000, 66)]
    for k, (ph, y, R) in enumerate(pos):
        x = ((ph * 1100 + gt * speed) % 1250) - 160
        micelle(ctx, x, y + 15 * math.sin(gt * 2 + k), R, gt + k, 1.0, 1.0, n=12, mood="happy", spin=gt * 0.5 + k)
    for k in range(6):
        u = (gt * 0.4 + k / 6) % 1
        bubble(ctx, 100 + k * 150, 1150 - 650 * u, 16 + 8 * (k % 3), (1 - u) * 0.8)
    pill(ctx, "TERBILAS!", 465, 470, 56, GREEN, ease_back(a2), rot=-0.05)

def flask(ctx, x, y, s, gt, a):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.move_to(-0.25 * s, -s); ctx.line_to(-0.25 * s, -0.35 * s); ctx.line_to(-0.8 * s, 0.6 * s)
    ctx.curve_to(-0.85 * s, 0.75 * s, -0.75 * s, 0.8 * s, -0.6 * s, 0.8 * s); ctx.line_to(0.6 * s, 0.8 * s)
    ctx.curve_to(0.75 * s, 0.8 * s, 0.85 * s, 0.75 * s, 0.8 * s, 0.6 * s); ctx.line_to(0.25 * s, -0.35 * s); ctx.line_to(0.25 * s, -s)
    ctx.close_path(); ctx.set_source_rgba(*hexc(CYAN, 0.25)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(-0.55 * s, 0.2 * s); ctx.line_to(0.55 * s, 0.2 * s); ctx.line_to(0.8 * s, 0.6 * s)
    ctx.curve_to(0.85 * s, 0.75 * s, 0.75 * s, 0.8 * s, 0.6 * s, 0.8 * s); ctx.line_to(-0.6 * s, 0.8 * s)
    ctx.curve_to(-0.75 * s, 0.8 * s, -0.85 * s, 0.75 * s, -0.8 * s, 0.6 * s); ctx.close_path()
    ctx.set_source_rgba(*hexc(GREEN, 0.85)); ctx.fill()
    for k in range(3):
        u = (gt * 0.7 + k / 3) % 1
        ctx.new_path(); ctx.arc(-0.2 * s + k * 0.2 * s, 0.6 * s - 0.5 * s * u, 0.06 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - u)); ctx.fill()
    ctx.restore()

def s6(ctx, t, gt):
    a1 = ease_back(prog(t, 0.1, 0.5))
    oil_blob(ctx, 230, 700 + 8 * math.sin(gt * 2.5), 95 * a1 + 1, gt, "happy", 1 if a1 > 0 else 0)
    label(ctx, "MINYAK/LEMAK", 230, 860, 36, OIL, prog(t, 0.4, 0.8))
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    label(ctx, "+", 465, 730, 110, WHITE, a2)
    flask(ctx, 700, 690 + 8 * math.sin(gt * 2.5 + 1), 120, gt, ease_back(a2))
    label(ctx, "BASA", 700, 860, 40, GREEN, a2)
    a3 = prog(t, B2 + 0.6, B2 + 1.0) if B2 < 100 else 0
    if a3 > 0:
        ctx.save(); ctx.translate(465, 950)
        ctx.move_to(0, -20); ctx.line_to(0, 40); ctx.set_source_rgba(*hexc(YELLOW, a3)); ctx.set_line_width(14); ctx.stroke()
        ctx.move_to(-30, 30); ctx.line_to(0, 70); ctx.line_to(30, 30); ctx.close_path(); ctx.fill(); ctx.restore()
        soap_bar(ctx, 465, 1110, 95, gt, ease_back(a3), rot=0.04 * math.sin(gt * 3))

def s7(ctx, t, gt):
    hook_scene(ctx, gt, extra=prog(t, B2, B2 + 0.3) if B2 < 100 else 0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Kenapa minyak di piring nggak hilang kalau cuma dibilas air? 🍽️

Soalnya minyak dan air nggak bisa bercampur. Airnya cuma lewat, minyaknya tetap nempel! 😮

Di sinilah sabun beraksi. Molekul sabun punya "kepala" yang suka air dan "ekor" yang suka minyak. Ekornya menancap ke minyak, banyak molekul mengepung, sampai minyaknya terbungkus jadi bola kecil bernama MISEL. Misel ini bisa tersebar di air, jadi minyaknya ikut terbilas. 🫧

🧠 Fakta bonus: sabun sendiri dibuat dari minyak atau lemak yang direaksikan dengan basa. Prosesnya disebut saponifikasi!

💡 Tips: gosok sabun beberapa saat sebelum dibilas, biar molekulnya sempat membungkus minyak.

👉 Di rumahmu, siapa yang paling sering kebagian cuci piring? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke partner cuci piringmu 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #sabun #sainsseharihari #kimia"""
