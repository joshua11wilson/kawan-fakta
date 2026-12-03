"""Episode 006 — Microwave ditemukan gara-gara cokelat meleleh.
Sumber: APS News "October 8, 1945: First Patent for Microwave" (Percy Spencer, Raytheon, magnetron radar,
batang permen/cokelat di saku meleleh, popcorn meletus, telur meledak, paten diajukan 8 Okt 1945,
Radarange hampir 6 kaki / >300 kg; Spencer putus sekolah kelas 5); Lemelson-MIT "Percy Spencer"
(cokelat di saku meleleh dekat magnetron, popcorn, paten 8 Okt 1945, Radarange ±6 kaki & ±750 pon,
putus sekolah dasar umur 12, belajar sendiri); History.com "How the Microwave Oven Was Invented by Accident"
(candy bar meleleh, popcorn & telur, Radarange ±6 kaki, 750 pon, pendidikan formal hanya sampai sekolah dasar);
Guinness World Records "First microwave" (cokelat meleleh dekat magnetron, Raytheon).
"""
from kf_lib import *

TITLE = "Microwave Ditemukan Gara-Gara Cokelat Meleleh!"
SLUG = "006-microwave"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Penemuan & Penemu"

LINES = [
 "Microwave ditemukan, gara-gara cokelat meleleh! Kok bisa?",
 "Percy Spencer, insinyur Amerika, lagi kerja di dekat magnetron, alat radar.",
 "Tiba-tiba, cokelat di sakunya, meleleh sendiri!",
 "Dia coba jagung, langsung jadi popcorn! Telur juga dicoba, eh, meledak!",
 "Tahun 1945 dipatenkan. Microwave pertamanya setinggi orang dewasa, beratnya 300 kilo lebih!",
 "Uniknya, Spencer putus sekolah sejak SD, dan belajar sains sendiri.",
 "Kirim ke temanmu, dan follow ya. Jadi, kenapa microwave bisa ada?",
]
MIN_DUR = [3.2, 4.4, 3.6, 4.6, 4.6, 4.0, 4.4]

TEXTS = [
 [(0, ["*Microwave* ditemukan", "gara-gara *cokelat?*"])],
 [(0, ["Percy *Spencer,*", "insinyur *Amerika*"]), (0.45, ["kerja di dekat", "*magnetron,* alat *radar*"])],
 [(0, ["Tiba-tiba...", "cokelat di *sakunya*"]), (0.45, ["*MELELEH!*"])],
 [(0, ["Coba *jagung:*", "jadi *popcorn!*"]), (0.55, ["Coba *telur:*", "eh, *meledak!*"])],
 [(0, ["*1945:* dipatenkan!"]), (0.32, ["Microwave pertama:", "setinggi *orang dewasa,*", "berat *300 kg* lebih!"])],
 [(0, ["Spencer *putus*", "*sekolah* sejak *SD*"]), (0.5, ["tapi belajar sains", "*sendiri!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.55, ["Jadi, kenapa", "*microwave* bisa ada?"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman hobi microwave!"

SKIN = "#F5C9A0"; GREY = "#E3E8F2"; GREY_D = "#AEB8CC"; CHOC = "#7B4A2E"; CHOC_L = "#9C6240"
COPPER = "#D98C4A"; COPPER_D = "#A8652F"; JEANS = "#3E6FB5"; JEANS_D = "#2C5390"; CORN = "#FFC93C"

# ---------- gambar ----------
def face(ctx, x, y, s, mood="happy", a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "happy":
        ctx.set_line_width(0.08)
        for ex in (-0.3, 0.3):
            ctx.arc(ex, 0, 0.11, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
        ctx.arc(0, 0.12, 0.16, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    else:  # shock
        for ex in (-0.3, 0.3):
            ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.arc(ex, -0.02, 0.12, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, a); ctx.arc(ex + 0.04, -0.06, 0.04, 0, 2 * math.pi); ctx.fill()
        ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.arc(0, 0.25, 0.08, 0, 2 * math.pi); ctx.fill()
    for ex in (-0.5, 0.5):
        ctx.arc(ex, 0.15, 0.08, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55 * a); ctx.fill()
    ctx.restore()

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

def sparkle(ctx, x, y, r, a, col=YELLOW):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, -r); ctx.curve_to(0, 0, 0, 0, r, 0); ctx.curve_to(0, 0, 0, 0, 0, r)
    ctx.curve_to(0, 0, 0, 0, -r, 0); ctx.curve_to(0, 0, 0, 0, 0, -r); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def microwave(ctx, cx, cy, s, gt, mood="happy", glow=0.0, a=1.0):
    """Microwave kartun berwajah (wajah di jendela)."""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy + 6 * math.sin(gt * 2.5)); ctx.scale(s, s)
    for fx in (-0.95, 0.95):  # kaki
        rounded_rect(ctx, fx - 0.12, 0.7, 0.24, 0.16, 0.05); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.fill()
    rounded_rect(ctx, -1.2, -0.75 + 0.05, 2.4, 1.5, 0.18); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.fill()
    rounded_rect(ctx, -1.2, -0.75, 2.4, 1.5, 0.18); ctx.set_source_rgba(*hexc(GREY, a)); ctx.fill()
    # jendela
    rounded_rect(ctx, -1.05, -0.58, 1.5, 1.16, 0.12)
    ctx.set_source_rgba(*hexc("#8FD9E6", a)); ctx.fill_preserve()
    if glow > 0:
        ctx.set_source_rgba(*hexc(YELLOW, a * glow * (0.55 + 0.25 * math.sin(gt * 8)))); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY2, a)); ctx.set_line_width(0.06); ctx.stroke()
    ctx.move_to(-0.95, -0.45); ctx.line_to(-0.75, -0.45); ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.set_line_width(0.05); ctx.stroke()
    face(ctx, -0.3, 0.0, 0.65, mood, a)
    # panel kanan
    rounded_rect(ctx, 0.58, -0.58, 0.48, 0.3, 0.06); ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.fill()
    set_font(ctx, 0.17); ctx.move_to(0.63, -0.37); ctx.set_source_rgba(*hexc(GREEN, a)); ctx.show_text("0:30")
    for k in range(2):
        ctx.arc(0.82, -0.05 + k * 0.32, 0.12, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.fill()
        ang = gt * 2 + k
        ctx.move_to(0.82, -0.05 + k * 0.32); ctx.line_to(0.82 + 0.09 * math.cos(ang), -0.05 + k * 0.32 + 0.09 * math.sin(ang))
        ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.set_line_width(0.04); ctx.stroke()
    rounded_rect(ctx, 0.62, 0.5, 0.4, 0.1, 0.05); ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    ctx.restore()

def chocolate(ctx, x, y, s, melt=0.0, a=1.0, rot=0.0, gt=0.0):
    """Batang cokelat setengah terbungkus, bisa meleleh (tetesan turun)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    sag = 0.12 * melt
    # cokelat
    ctx.move_to(-0.8, -0.4 + sag); ctx.curve_to(-0.4, -0.4 + sag * 2, 0.0, -0.4 + sag * 1.5, 0.2, -0.4)
    ctx.line_to(0.2, 0.4); ctx.line_to(-0.8, 0.4 + sag * 0.5); ctx.close_path()
    ctx.set_source_rgba(*hexc(CHOC, a)); ctx.fill()
    for i in range(3):
        for j in range(2):
            rounded_rect(ctx, -0.74 + i * 0.32, -0.32 + j * 0.36 + sag * (1.2 - i * 0.4), 0.26, 0.28, 0.05)
            ctx.set_source_rgba(*hexc(CHOC_L, a * (1 - 0.6 * melt))); ctx.fill()
    # tetesan
    if melt > 0:
        for k, (dx, ln) in enumerate(((-0.65, 0.7), (-0.35, 0.45), (-0.05, 0.85))):
            L = ln * melt * (0.85 + 0.15 * math.sin(gt * 3 + k))
            ctx.move_to(dx - 0.09, 0.38); ctx.line_to(dx - 0.07, 0.38 + L)
            ctx.arc(dx, 0.38 + L, 0.07, math.pi, 0); ctx.line_to(dx + 0.09, 0.38); ctx.close_path()
            ctx.set_source_rgba(*hexc(CHOC, a)); ctx.fill()
    # bungkus
    rounded_rect(ctx, 0.15, -0.46, 0.75, 0.92, 0.06); ctx.set_source_rgba(*hexc(PURPLE, a)); ctx.fill()
    ctx.move_to(0.15, -0.46)
    for k in range(5):
        ctx.line_to(0.08 if k % 2 == 0 else 0.15, -0.46 + (k + 1) * 0.184)
    ctx.line_to(0.15, 0.46); ctx.close_path(); ctx.fill()
    ctx.rectangle(0.15, -0.1, 0.75, 0.2); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.restore()

def magnetron(ctx, x, y, s, gt, a=1.0):
    """Magnetron kartun: silinder tembaga bersirip."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(12):
        ang = k * math.pi / 6 + 0.1 * math.sin(gt)
        ctx.save(); ctx.rotate(ang)
        rounded_rect(ctx, 0.5, -0.08, 0.42, 0.16, 0.05); ctx.set_source_rgba(*hexc(COPPER_D, a)); ctx.fill()
        ctx.restore()
    ctx.arc(0, 0, 0.62, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(COPPER, a)); ctx.fill()
    ctx.arc(0, 0, 0.3, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.fill()
    ctx.arc(0, 0, 0.12 + 0.03 * math.sin(gt * 8), 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CYAN, a)); ctx.fill()
    ctx.arc(-0.22, -0.3, 0.1, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.4 * a); ctx.fill()
    ctx.restore()

def waves(ctx, x0, y, x1, gt, a, col=YELLOW, amp=22, n=3, gap=60):
    """Gelombang mikro bergerak dari x0 ke x1."""
    if a <= 0: return
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9)
    for k in range(n):
        yy = y + (k - (n - 1) / 2) * gap
        steps = 40
        for i in range(steps + 1):
            xx = x0 + (x1 - x0) * i / steps
            py = yy + amp * math.sin(i * 0.9 - gt * 9 + k)
            (ctx.move_to if i == 0 else ctx.line_to)(xx, py)
        ctx.set_source_rgba(*hexc(col, a * 0.85)); ctx.stroke()
    ctx.restore()

def scientist(ctx, cx, cy, s, gt, a=1.0, hair="#4A3426", coat=WHITE, mood="happy"):
    """Tokoh insinyur generik (kartun sederhana, bukan potret)."""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy + 4 * math.sin(gt * 3 + cx)); ctx.scale(s, s)
    rounded_rect(ctx, -0.7, 0.7, 1.4, 1.5, 0.5); ctx.set_source_rgba(*hexc(coat, a)); ctx.fill()
    ctx.move_to(0, 0.75); ctx.line_to(0, 2.1); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.set_line_width(0.05); ctx.stroke()
    ctx.arc(0, 0, 0.7, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill()
    ctx.arc(0, -0.1, 0.74, math.pi * 1.02, math.pi * 1.98); ctx.close_path(); ctx.set_source_rgba(*hexc(hair, a)); ctx.fill()
    face(ctx, 0, 0.1, 0.7, mood, a)
    ctx.restore()

def pocket(ctx, x, y, s, a=1.0):
    """Saku celana jins besar."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-1.3, -1.0, 2.6, 2.4); ctx.set_source_rgba(*hexc(JEANS_D, a)); ctx.fill()
    ctx.move_to(-1.0, -0.6); ctx.line_to(1.0, -0.6); ctx.line_to(1.0, 0.7); ctx.line_to(0, 1.2); ctx.line_to(-1.0, 0.7); ctx.close_path()
    ctx.set_source_rgba(*hexc(JEANS, a)); ctx.fill()
    ctx.set_dash([0.08, 0.06]); ctx.set_line_width(0.035); ctx.set_source_rgba(*hexc(YELLOW, a * 0.9))
    ctx.move_to(-0.92, -0.52); ctx.line_to(0.92, -0.52); ctx.line_to(0.92, 0.65); ctx.line_to(0, 1.1); ctx.line_to(-0.92, 0.65); ctx.close_path(); ctx.stroke()
    ctx.set_dash([]); ctx.restore()

def kernel(ctx, x, y, r, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.move_to(0, -r * 1.2); ctx.curve_to(r * 1.1, -r * 0.6, r * 0.9, r * 0.9, 0, r)
    ctx.curve_to(-r * 0.9, r * 0.9, -r * 1.1, -r * 0.6, 0, -r * 1.2); ctx.close_path()
    ctx.set_source_rgba(*hexc(CORN, a)); ctx.fill()
    ctx.arc(0, r * 0.55, r * 0.3, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.fill()
    ctx.restore()

def popcorn(ctx, x, y, r, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    for (dx, dy, rr) in ((0, 0, 0.6), (-0.55, -0.2, 0.45), (0.55, -0.25, 0.45), (0.1, -0.6, 0.45), (-0.3, 0.4, 0.4), (0.4, 0.35, 0.4)):
        ctx.arc(dx * r, dy * r, rr * r, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc("#FFF8E6", a)); ctx.fill()
    ctx.arc(0.1 * r, 0.1 * r, 0.22 * r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORN, a)); ctx.fill()
    ctx.restore()

def egg(ctx, x, y, s, gt, wob=0.0, a=1.0, mood="happy"):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob * 0.15 * math.sin(gt * 30)); ctx.scale(s, s)
    ctx.save(); ctx.scale(0.8, 1.0); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#FFF4E0", a)); ctx.fill()
    face(ctx, 0, 0.15, 0.7, mood, a)
    ctx.restore()

def egg_burst(ctx, x, y, s, p):
    if p <= 0 or p >= 1: return
    for k in range(10):
        ang = k * 2 * math.pi / 10 + 0.3
        r = s * (0.3 + 2.4 * ease_out(p))
        ctx.save(); ctx.translate(x + r * math.cos(ang), y + r * math.sin(ang) * 0.8); ctx.rotate(ang + p * 5)
        ctx.move_to(-s * 0.25, 0); ctx.line_to(0, -s * 0.3); ctx.line_to(s * 0.25, 0); ctx.close_path()
        ctx.set_source_rgba(*hexc("#FFF4E0", 1 - p)); ctx.fill(); ctx.restore()
    for k in range(6):
        ang = k * 2 * math.pi / 6
        r = s * 1.6 * ease_out(p)
        ctx.arc(x + r * math.cos(ang), y + r * math.sin(ang), s * 0.25 * (1 - p * 0.5), 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(YELLOW, 1 - p)); ctx.fill()

def radarange(ctx, x, ytop, ybot, w, gt, a=1.0):
    """Lemari microwave pertama yang tinggi (kartun generik)."""
    if a <= 0: return
    h = ybot - ytop
    rounded_rect(ctx, x - w / 2 + 8, ytop + 8, w, h, 24); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.fill()
    rounded_rect(ctx, x - w / 2, ytop, w, h, 24); ctx.set_source_rgba(*hexc(GREY, a)); ctx.fill()
    rounded_rect(ctx, x - w / 2 + 30, ytop + 40, w - 60, h * 0.22, 14); ctx.set_source_rgba(*hexc(NAVY2, a)); ctx.fill()
    for k in range(4):
        ctx.arc(x - w / 2 + 70 + k * (w - 140) / 3, ytop + 40 + h * 0.11, 16, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc([GREEN, YELLOW, PINK, CYAN][k], a * (0.6 + 0.4 * math.sin(gt * 5 + k)))); ctx.fill()
    wy = ytop + h * 0.32
    rounded_rect(ctx, x - w / 2 + 30, wy, w - 60, h * 0.3, 16); ctx.set_source_rgba(*hexc("#8FD9E6", a)); ctx.fill()
    face(ctx, x, wy + h * 0.15, 90, "shock", a)
    for k in range(5):
        yy = ytop + h * 0.68 + k * h * 0.055
        ctx.rectangle(x - w / 2 + 40, yy, w - 80, 10); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.fill()

def person(ctx, x, ytop, ybot, gt, a=1.0):
    """Siluet orang dewasa kartun setinggi ytop..ybot."""
    if a <= 0: return
    h = ybot - ytop; hr = h * 0.085
    ctx.save(); ctx.translate(x, 0)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*hexc(JEANS, a)); ctx.set_line_width(h * 0.07)
    for dx in (-0.04, 0.04):
        ctx.move_to(dx * h, ytop + h * 0.55); ctx.line_to(dx * h * 1.3, ybot - h * 0.03); ctx.stroke()
    rounded_rect(ctx, -h * 0.11, ytop + hr * 2.1, h * 0.22, h * 0.4, h * 0.06); ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(SKIN, a)); ctx.set_line_width(h * 0.045)
    sw = 0.05 * math.sin(gt * 4)
    ctx.move_to(-h * 0.1, ytop + hr * 2.4); ctx.line_to(-h * 0.17, ytop + h * (0.48 + sw)); ctx.stroke()
    ctx.move_to(h * 0.1, ytop + hr * 2.4); ctx.line_to(h * 0.2, ytop + h * 0.3); ctx.stroke()
    ctx.arc(0, ytop + hr, hr, 0, 2 * math.pi); ctx.fill()
    ctx.arc(0, ytop + hr * 0.9, hr * 1.04, math.pi * 1.05, math.pi * 1.95); ctx.close_path(); ctx.set_source_rgba(*hexc("#3A2A20", a)); ctx.fill()
    face(ctx, 0, ytop + hr * 1.1, hr * 0.9, "shock", a)
    ctx.restore()

def paper(ctx, x, y, s, a, gt):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.05 + 0.03 * math.sin(gt * 2)); ctx.scale(s, s)
    rounded_rect(ctx, -1, -1.3, 2, 2.6, 0.12); ctx.set_source_rgba(*hexc("#FFFDF5", a)); ctx.fill()
    set_font(ctx, 0.32); e = ctx.text_extents("PATEN"); ctx.move_to(-e.x_advance / 2, -0.85)
    ctx.set_source_rgba(*hexc(NAVY2, a)); ctx.show_text("PATEN")
    for k in range(6):
        ctx.rectangle(-0.75, -0.6 + k * 0.25, 1.5 if k % 3 else 1.1, 0.07); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.fill()
    ctx.restore()

def stamp(ctx, x, y, s, p):
    if p <= 0: return
    sc = 1 + 1.5 * (1 - ease_out(p))
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.25); ctx.scale(s * sc, s * sc)
    rounded_rect(ctx, -1.1, -0.42, 2.2, 0.84, 0.15)
    ctx.set_source_rgba(*hexc(PINK, p)); ctx.set_line_width(0.1); ctx.stroke()
    set_font(ctx, 0.55); e = ctx.text_extents("1945"); ctx.move_to(-e.x_advance / 2, 0.2); ctx.show_text("1945")
    ctx.restore()

def book(ctx, x, y, w, h, col, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rounded_rect(ctx, -w / 2, -h / 2, w, h, 10); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.rectangle(-w / 2 + 12, -h / 2 + 10, w - 24, 10); ctx.set_source_rgba(1, 1, 1, 0.7 * a); ctx.fill()
    ctx.rectangle(-w / 2 + 12, h / 2 - 20, w - 24, 10); ctx.fill()
    ctx.restore()

def bulb(ctx, x, y, s, a, on, gt):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if on > 0:
        for k in range(8):
            ang = k * math.pi / 4 + gt
            ctx.move_to(1.2 * math.cos(ang), 1.2 * math.sin(ang) - 0.2); ctx.line_to(1.6 * math.cos(ang), 1.6 * math.sin(ang) - 0.2)
        ctx.set_source_rgba(*hexc(YELLOW, a * on)); ctx.set_line_width(0.12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(0, -0.2, 0.85, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW if on > 0.5 else "#FFF4C0", a)); ctx.fill()
    rounded_rect(ctx, -0.4, 0.55, 0.8, 0.5, 0.1); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.fill()
    ctx.restore()

def hook_scene(ctx, gt, mood, qmarks=1.0):
    """Komposisi pembuka/penutup: cokelat meleleh di atas microwave."""
    microwave(ctx, W / 2 - 60, 900, 210, gt, mood, glow=0.6)
    chocolate(ctx, W / 2 - 60, 560, 170, melt=0.75, a=1, rot=0.06 * math.sin(gt * 2), gt=gt)
    for k in range(3):
        ph = (gt * 0.9 + k / 3) % 1
        draw_drop(ctx, W / 2 - 160 + k * 70, 650 + ph * 80, 12, 1 - ph, col=CHOC)
    waves(ctx, 120, 1150, 830, gt, 0.7, amp=16, n=1)
    label(ctx, "?", 860, 520 + 12 * math.sin(gt * 5), 140, YELLOW, qmarks)
    label(ctx, "?", 140, 600 + 12 * math.sin(gt * 5 + 1.5), 110, PINK, qmarks)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt, "shock")

def s2(ctx, t, gt):
    sa = ease_back(prog(t, 0.0, 0.45))
    scientist(ctx, 260, 640, 130 * max(sa, 0.01), gt, 1)
    pill(ctx, "Percy Spencer", 260, 1000, 50, YELLOW, ease_back(prog(t, 0.3, 0.7)))
    ma = ease_back(prog(t, B2 - 0.3, B2 + 0.2))
    magnetron(ctx, 700, 700, 120 * max(ma, 0.01), gt, 1 if ma > 0 else 0)
    waves(ctx, 700, 1000, 880, gt, prog(t, B2, B2 + 0.4), amp=14, n=1)
    waves(ctx, 450, 700, 560, gt, prog(t, B2, B2 + 0.4), amp=18, n=3, gap=50)
    label(ctx, "magnetron", 700, 920, 50, COPPER, prog(t, B2, B2 + 0.4))
    pill(ctx, "RADAR", 700, 1080, 44, CYAN, ease_back(prog(t, B2 + 0.3, B2 + 0.7)), rot=0.06 * math.sin(gt * 3))

def s3(ctx, t, gt):
    magnetron(ctx, 150, 520, 70, gt)
    waves(ctx, 210, 560, 420, gt, 1, amp=16, n=3, gap=45)
    pocket(ctx, W / 2 + 10, 820, 230)
    m = ease_in_out(prog(t, B2 - 0.4, B2 + 1.0))
    chocolate(ctx, W / 2 - 10, 620, 190, melt=m, rot=-0.25 + 0.03 * math.sin(gt * 3), gt=gt)
    if m > 0.3:
        for k in range(3):
            ph = (gt * 0.8 + k / 3) % 1
            draw_drop(ctx, W / 2 - 120 + k * 90, 760 + ph * 300, 16, (1 - ph) * prog(m, 0.3, 0.6), col=CHOC)
    for k in range(4):
        sparkle(ctx, 280 + k * 170, 1120 + 15 * math.sin(gt * 4 + k), 24, prog(t, B2, B2 + 0.3) * (0.6 + 0.4 * math.sin(gt * 7 + k)),
                [YELLOW, PINK, CYAN, GREEN][k])

def s4(ctx, t, gt):
    magnetron(ctx, 150, 560, 80, gt)
    waves(ctx, 220, 600, 820, gt, 0.8, amp=14, n=2, gap=50)
    # jagung -> popcorn (bagian 1)
    a1 = 1 - prog(t, B2 - 0.3, B2)
    if a1 > 0:
        for k in range(5):
            x = 260 + k * 130; y = 960
            pt = 0.5 + k * 0.25
            if t < pt:
                kernel(ctx, x, y - 10 * abs(math.sin(gt * 9 + k)), 30, a1, rot=0.3 * math.sin(gt * 7 + k))
            else:
                p = prog(t, pt, pt + 0.5)
                popcorn(ctx, x, y - 160 * math.sin(p * math.pi) * (1 - p * 0.3), 55 * ease_back(min(1, p * 1.6)), a1, rot=k)
                label(ctx, "POP!", x, y - 160, 46, YELLOW, (1 - p) * a1)
    # telur meledak (bagian 2)
    a2 = prog(t, B2 - 0.1, B2 + 0.2)
    if a2 > 0:
        bt = B2 + 1.2
        if t < bt:
            egg(ctx, W / 2 - 40, 930, 130, gt, wob=prog(t, B2 + 0.3, bt), a=a2, mood="happy" if t < B2 + 0.6 else "shock")
        egg_burst(ctx, W / 2 - 40, 930, 130, prog(t, bt, bt + 1.0))
        bb = ease_back(prog(t, bt, bt + 0.3))
        if bb > 0:
            label(ctx, "DUAR!", W / 2 - 40, 760 + 8 * math.sin(gt * 9), 120 * bb, PINK, 1)

def s5(ctx, t, gt):
    pa = 1 - prog(t, B2 - 0.3, B2)
    paper(ctx, W / 2 - 60, 780, 170 * max(0.01, ease_back(prog(t, 0, 0.4))), pa, gt)
    stamp(ctx, W / 2 + 10, 900, 110, prog(t, 0.4, 0.8) * pa)
    if t > B2 - 0.2:
        g = ease_back(prog(t, B2 - 0.2, B2 + 0.4))
        ytop = 1180 - 760 * g
        radarange(ctx, 600, ytop, 1180, 300, gt, 1)
        person(ctx, 270, 1180 - 740 * ease_back(prog(t, B2, B2 + 0.5)), 1180, gt, 1 if t > B2 else 0)
        ctx.rectangle(80, 1180, 820, 8); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
        pill(ctx, "300+ kg", 790, 470, 52, PINK, ease_back(prog(t, B2 + 1.5, B2 + 1.9)), rot=0.08 * math.sin(gt * 3))

def s6(ctx, t, gt):
    cols = [PINK, CYAN, GREEN, PURPLE, YELLOW]
    for k in range(5):
        ba = ease_back(prog(t, 0.1 + k * 0.1, 0.5 + k * 0.1))
        book(ctx, 640, 1140 - k * 62, 300 - k * 14, 56, cols[k], 1 if ba > 0 else 0, rot=0.05 * math.sin(k * 2.1))
    scientist(ctx, 290, 720, 120, gt, 1, mood="happy")
    book(ctx, 290, 1000, 170, 120, CYAN, 1, rot=-0.1 + 0.05 * math.sin(gt * 3))
    on = prog(t, B2, B2 + 0.3)
    bulb(ctx, 290, 470, 70 * max(0.01, ease_back(prog(t, B2 - 0.2, B2 + 0.2))), 1 if t > B2 - 0.2 else 0, on, gt)
    for k in range(4):
        sparkle(ctx, 560 + k * 80, 560 + 40 * math.sin(gt * 3 + k), 22, on * (0.6 + 0.4 * math.sin(gt * 7 + k)), [YELLOW, CYAN, PINK, GREEN][k])

def s7(ctx, t, gt):
    hook_scene(ctx, gt, "happy" if t < B2 else "shock", qmarks=prog(t, B2, B2 + 0.3))

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Microwave ditemukan gara-gara cokelat meleleh? Beneran! 🍫⚡

Percy Spencer, insinyur di perusahaan Raytheon (Amerika), bekerja dengan magnetron, alat pembuat gelombang mikro untuk radar. Suatu hari, cokelat di sakunya meleleh sendiri saat dia berada di dekat alat itu! 🤯

Penasaran, dia menaruh biji jagung di dekat magnetron, dan jagungnya meletus jadi popcorn 🍿. Dia juga mencoba telur, dan telurnya malah meledak! 🥚💥

Paten "memasak dengan gelombang mikro" diajukan tahun 1945. Microwave komersial pertamanya, Radarange, tingginya hampir setinggi orang dewasa dan beratnya lebih dari 300 kg!

🧠 Fakta bonus: Spencer putus sekolah sejak SD, lalu belajar sains dan matematika secara otodidak.

👉 Kamu paling sering pakai microwave buat apa? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang hobi pakai microwave 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #penemuan #sejarah #microwave #faktasains #popcorn"""
