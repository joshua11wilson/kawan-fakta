"""Episode 026 — "Umur Korea": dulu di Korea Selatan bayi dihitung 1 tahun saat lahir, dan semua orang bertambah
umur bersamaan setiap 1 Januari, sehingga bayi lahir 31 Desember sudah "2 tahun" keesokan harinya.
Sejak Juni 2023 (UU berlaku 28 Juni 2023) Korea Selatan resmi memakai umur internasional untuk urusan hukum dan
administrasi, sehingga warga "mendadak" 1–2 tahun lebih muda. Dulu orang Korea bisa punya 3 umur berbeda.
Sumber:
- Fortune (9 Des 2022): "deems children one year old from the moment they are born"; "adds another year each New Year's
  Day or Jan. 1"; "starting in June 2023 ... officially scrapped across all 'judicial and administrative areas'";
  "they may have three different ages."
- FOX 13 / LiveNOW (28 Jun 2023): "a baby is 1 year old when they are born"; "on January 1, everyone turns a year older";
  "a baby born on December 31 could be 2 years old by the next day"; "a person in South Korea could be three different ages."
- SCMP / AFP: "a baby born on December 31 would be considered two years old the next day on January 1 in Korean age";
  "everyone will officially become a year or two younger".
Catatan: "umur tahun" (year age) masih dipakai untuk wajib militer, usia minum, tahun sekolah — tidak diklaim sebaliknya.
"""
from kf_lib import *

TITLE = "Bayi Baru Lahir, Besoknya Umur 2 Tahun?"
SLUG = "026-umur-korea"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "budaya unik dunia"

LINES = [
 "Bayi baru lahir, besoknya udah umur dua tahun? Kok bisa?",
 "Ini cara hitung umur tradisional di Korea Selatan.",
 "Begitu lahir, bayi langsung satu tahun. Lalu tiap satu Januari, semua orang nambah umur barengan.",
 "Jadi, bayi yang lahir tiga puluh satu Desember, besoknya udah dua tahun!",
 "Tapi sejak Juni dua ribu dua puluh tiga, Korea resmi pakai umur internasional. Semua mendadak lebih muda!",
 "Bonusnya, dulu orang Korea bisa punya tiga umur sekaligus!",
 "Kirim ke teman yang pengin awet muda, dan follow ya. Soalnya di Korea dulu,",
]
MIN_DUR = [3.6, 3.2, 5.0, 4.4, 5.2, 3.8, 4.4]

TEXTS = [
 [(0, ["Baru lahir,", "besoknya *2* *tahun?*"]), (0.62, ["*Kok* *bisa?*"])],
 [(0, ["Cara hitung umur", "tradisional *Korea*"])],
 [(0, ["Lahir langsung", "*1* *tahun*"]), (0.4, ["Tiap *1* *Januari*,", "semua *nambah* *umur!*"])],
 [(0, ["Lahir", "*31* *Desember*"]), (0.5, ["Besoknya udah", "*2* *tahun!*"])],
 [(0, ["Sejak *Juni* *2023*:", "umur *internasional*"]), (0.6, ["Semua mendadak", "lebih *muda!*"])],
 [(0, ["Dulu bisa punya", "*3* *umur* sekaligus!"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["Baru lahir,", "besoknya *2* *tahun?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman yang awet muda!"

ORANGE = "#FF9F1C"; RED = "#FF4D4D"; SKIN = "#FFD3A8"; SKIN_D = "#E8A877"; HAIR = "#3B2A20"; GREY = "#9AA3C7"
CAKE = "#F7B6C8"; CAKE_D = "#D97A97"; CREAM = "#FFF6E8"; PAPER = "#FFFFFF"

# ---------- gambar ----------
def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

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

def badge(ctx, txt, x, y, r, a, col=YELLOW, fg=NAVY1):
    """Lingkaran angka umur."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(r * 0.1); ctx.stroke()
    set_font(ctx, r * (1.1 if len(txt) < 2 else 0.85)); e = ctx.text_extents(txt)
    ctx.move_to(-e.x_advance / 2 - e.x_bearing * 0, r * 0.38); ctx.set_source_rgba(*hexc(fg)); ctx.show_text(txt)
    ctx.restore()

def face(ctx, x, y, s, mood="happy"):
    ctx.set_source_rgba(*hexc(NAVY1))
    for sd in (-1, 1):
        if mood == "sleep":
            ctx.set_line_width(0.06 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
            ctx.arc(x + sd * 0.3 * s, y - 0.12 * s, 0.1 * s, 0.1 * math.pi, 0.9 * math.pi); ctx.stroke(); continue
        ctx.new_path(); ctx.arc(x + sd * 0.3 * s, y - 0.1 * s, 0.1 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.3 * s + 0.035 * s, y - 0.14 * s, 0.035 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1); ctx.fill(); ctx.set_source_rgba(*hexc(NAVY1))
    ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    if mood == "shock":
        ellipse(ctx, x, y + 0.25 * s, 0.11 * s, 0.14 * s); ctx.fill()
    else:
        ctx.arc(x, y + 0.08 * s, 0.2 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(PINK, 0.6))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 0.5 * s, y + 0.12 * s, 0.1 * s, 0.06 * s); ctx.fill()

def baby(ctx, x, y, s, gt, a=1.0, mood="happy"):
    """Bayi berbedong: kepala bulat + selimut cyan."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y + 6 * math.sin(gt * 2.4)); ctx.rotate(0.05 * math.sin(gt * 1.8)); ctx.scale(s * a, s * a)
    # bedong
    ctx.new_path(); ctx.move_to(-120, 40); ctx.curve_to(-140, 220, 140, 220, 120, 40); ctx.curve_to(80, 10, -80, 10, -120, 40)
    ctx.set_source_rgba(*hexc(CYAN)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.move_to(-110, 70); ctx.curve_to(-30, 120, 30, 120, 110, 70)
    ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(10); ctx.stroke()
    # kepala
    ctx.new_path(); ctx.arc(0, -40, 110, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(6); ctx.stroke()
    # jambul
    ctx.new_path(); ctx.move_to(-10, -150); ctx.curve_to(10, -185, 45, -170, 25, -145)
    ctx.set_source_rgba(*hexc(HAIR)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    face(ctx, 0, -30, 120, mood)
    ctx.restore()

def person(ctx, x, y, s, gt, a=1.0, kind="adult", mood="happy", ph=0.0):
    """Orang kartun: kid / adult / grandpa (kepala + badan)."""
    if a <= 0: return
    body = {"kid": GREEN, "adult": PURPLE, "grandpa": ORANGE}[kind]
    ctx.save(); ctx.translate(x, y + 5 * math.sin(gt * 2.2 + ph)); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -80, 40, 160, 170, 60); ctx.set_source_rgba(*hexc(body)); ctx.fill()
    ctx.new_path(); ctx.arc(0, -40, 90, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(5); ctx.stroke()
    if kind == "grandpa":
        ctx.set_source_rgba(*hexc(WHITE))
        for sd in (-1, 1):
            ellipse(ctx, sd * 80, -60, 22, 30); ctx.fill()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(5)
        for sd in (-1, 1):
            ctx.new_path(); ctx.arc(sd * 30, -48, 22, 0, 2 * math.pi); ctx.stroke()
        ctx.new_path(); ctx.move_to(-8, -48); ctx.line_to(8, -48); ctx.stroke()
    else:
        ctx.new_path(); ctx.arc(0, -55, 92, math.pi * 1.05, math.pi * 1.95)
        ctx.curve_to(70, -110, -70, -110, -88, -75); ctx.close_path()
        ctx.set_source_rgba(*hexc(HAIR)); ctx.fill()
    face(ctx, 0, -30, 100, mood)
    ctx.restore()

def cake(ctx, x, y, s, gt, a=1.0, candles=1):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    ellipse(ctx, 0, 90, 170, 30); ctx.set_source_rgba(*hexc(WHITE, 0.9)); ctx.fill()
    rounded_rect(ctx, -140, -20, 280, 110, 20); ctx.set_source_rgba(*hexc(CAKE)); ctx.fill()
    ctx.new_path(); ctx.move_to(-140, 0)
    for k in range(8):
        xx = -140 + k * 40
        ctx.curve_to(xx + 10, 30, xx + 30, 30, xx + 40, 0)
    ctx.line_to(140, -20); ctx.line_to(-140, -20); ctx.close_path(); ctx.set_source_rgba(*hexc(CREAM)); ctx.fill()
    for k in range(candles):
        cx = (k - (candles - 1) / 2) * 60
        rounded_rect(ctx, cx - 10, -90, 20, 72, 6); ctx.set_source_rgba(*hexc(CYAN if k % 2 else YELLOW)); ctx.fill()
        fl = 1 + 0.15 * math.sin(gt * 10 + k)
        ctx.save(); ctx.translate(cx, -100); ctx.scale(1, fl)
        ctx.new_path(); ctx.move_to(0, -30); ctx.curve_to(16, -10, 12, 10, 0, 10); ctx.curve_to(-12, 10, -16, -10, 0, -30)
        ctx.set_source_rgba(*hexc(ORANGE)); ctx.fill(); ctx.restore()
    ctx.restore()

def calendar(ctx, x, y, s, a, day, month, col=RED, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -110, -120, 220, 240, 24); ctx.set_source_rgba(*hexc(PAPER)); ctx.fill()
    rounded_rect(ctx, -110, -120, 220, 70, 24); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.rectangle(-110, -80, 220, 30); ctx.fill()
    set_font(ctx, 40); e = ctx.text_extents(month); ctx.move_to(-e.x_advance / 2, -70); ctx.set_source_rgba(*hexc(WHITE)); ctx.show_text(month)
    set_font(ctx, 110 if len(day) <= 2 else 70); e = ctx.text_extents(day)
    ctx.move_to(-e.x_advance / 2 - e.x_bearing, 75); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(day)
    ctx.set_source_rgba(*hexc(NAVY1))
    for sd in (-1, 1):
        rounded_rect(ctx, sd * 55 - 8, -140, 16, 40, 8); ctx.fill()
    ctx.restore()

def arrow(ctx, x1, y1, x2, y2, a, col=YELLOW):
    if a <= 0: return
    ctx.set_source_rgba(*hexc(col, a)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    xe = x1 + (x2 - x1) * a; ye = y1 + (y2 - y1) * a
    ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(xe, ye); ctx.stroke()
    ang = math.atan2(y2 - y1, x2 - x1)
    ctx.new_path(); ctx.move_to(xe + 22 * math.cos(ang), ye + 22 * math.sin(ang))
    ctx.line_to(xe + 28 * math.cos(ang + 2.4), ye + 28 * math.sin(ang + 2.4))
    ctx.line_to(xe + 28 * math.cos(ang - 2.4), ye + 28 * math.sin(ang - 2.4)); ctx.close_path(); ctx.fill()

def hook_scene(ctx, gt):
    calendar(ctx, 250, 560, 0.85, 1.0, "31", "DES", rot=-0.08)
    calendar(ctx, 830, 560, 0.85, 1.0, "1", "JAN", col=CYAN, rot=0.08)
    arrow(ctx, 380, 560, 700, 560, 1.0)
    baby(ctx, 540, 900, 1.15, gt, 1.0, "shock")
    p = 1 + 0.06 * math.sin(gt * 5)
    badge(ctx, "2", 760, 760, 70 * p, 1.0, YELLOW)
    label(ctx, "?", 870, 760 + 8 * math.sin(gt * 3), 130, YELLOW, 1.0)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)
    b = B2 if B2 < 100 else 2.2
    for k in range(3):
        a = ease_back(prog(t, b + 0.1 * k, b + 0.4 + 0.1 * k))
        label(ctx, "?", [300, 540, 780][k], 1150 + 6 * math.sin(gt * 4 + k), 90, [PINK, CYAN, GREEN][k], a)

def s2(ctx, t, gt):
    # papan "umur Korea" dengan sempoa angka berputar
    a0 = ease_back(prog(t, 0.0, 0.45))
    if a0 > 0:
        ctx.save(); ctx.translate(540, 760); ctx.scale(a0, a0)
        rounded_rect(ctx, -330, -260, 660, 520, 40); ctx.set_source_rgba(*hexc(NAVY2)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(10); ctx.stroke()
        ctx.restore()
    pill(ctx, "KOREA SELATAN", 540, 540, 52, CYAN, ease_back(prog(t, 0.2, 0.6)), rot=-0.03)
    for k, (kind, px) in enumerate([("kid", 330), ("adult", 540), ("grandpa", 750)]):
        person(ctx, px, 800, 0.85, gt, ease_back(prog(t, 0.4 + 0.15 * k, 0.8 + 0.15 * k)), kind, ph=k)
    pill(ctx, "UMUR KOREA", 540, 1100, 62, YELLOW, ease_back(prog(t, 1.0, 1.4)), rot=0.03)

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    a0 = 1 - prog(t, b - 0.3, b)
    if a0 > 0:
        ctx.save(); ctx.push_group()
        baby(ctx, 380, 820, 1.05, gt, ease_back(prog(t, 0.0, 0.45)), "happy")
        cake(ctx, 790, 900, 0.9, gt, ease_back(prog(t, 0.4, 0.8)), 1)
        badge(ctx, "1", 520, 640, 72, ease_back(prog(t, 0.7, 1.1)))
        pill(ctx, "LAHIR = 1 TAHUN", 540, 1130, 50, PINK, ease_back(prog(t, 0.9, 1.3)), rot=-0.03)
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a0); ctx.restore()
    a1 = prog(t, b - 0.3, b)
    if a1 > 0:
        tt = t - b
        ctx.save(); ctx.push_group()
        calendar(ctx, 540, 520, 0.8, ease_back(prog(tt, -0.2, 0.3)), "1", "JAN", col=CYAN)
        ages = [("1", "2"), ("9", "10"), ("29", "30"), ("70", "71")]
        bump = ease_back(prog(tt, 1.0, 1.4))
        for k, (kind, px) in enumerate([("baby", 180), ("kid", 420), ("adult", 660), ("grandpa", 900)]):
            if kind == "baby": baby(ctx, px, 900, 0.7, gt, 1.0, "happy")
            else: person(ctx, px, 900, 0.72, gt, 1.0, kind, ph=k)
            txt = ages[k][1] if tt > 1.0 else ages[k][0]
            badge(ctx, txt, px, 740, 50 * (1 + 0.25 * (1 - abs(2 * prog(tt, 1.0, 1.4) - 1)) * (tt > 1.0)), 1.0)
            label(ctx, "+1", px + 60, 690 - 40 * bump, 52, GREEN, bump * (1 - prog(tt, 2.4, 2.8)))
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a1); ctx.restore()

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    flip = prog(t, b - 0.2, b + 0.2)
    if flip < 0.5:
        calendar(ctx, 540, 560, 1.0, ease_back(prog(t, 0.0, 0.4)) * (1 - 2 * flip) + (0.001 if flip > 0 else 0), "31", "DES")
    else:
        calendar(ctx, 540, 560, 1.0, (2 * flip - 1), "1", "JAN", col=CYAN)
    baby(ctx, 400, 960, 0.95, gt, ease_back(prog(t, 0.3, 0.7)), "happy" if t < b else "shock")
    txt = "1" if t < b else "2"
    pulse = 1 + 0.3 * (1 - prog(t, b, b + 0.5)) * (t >= b)
    badge(ctx, txt, 720, 930, 80 * pulse, ease_back(prog(t, 0.5, 0.9)))
    pill(ctx, "BARU SEHARI!", 720, 1080, 46, PINK, ease_back(prog(t, b + 0.3, b + 0.7)), rot=-0.04)

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 2.6
    pill(ctx, "JUNI 2023", 540, 500, 60, YELLOW, ease_back(prog(t, 0.0, 0.4)), rot=-0.03)
    pill(ctx, "UMUR INTERNASIONAL", 540, 610, 46, CYAN, ease_back(prog(t, 0.4, 0.8)), rot=0.02)
    tt = t - b
    rows = [("kid", 270, "10", "9", "-1"), ("adult", 540, "30", "28", "-2"), ("grandpa", 810, "71", "70", "-1")]
    for k, (kind, px, old, new, d) in enumerate(rows):
        person(ctx, px, 920, 0.8, gt, ease_back(prog(t, 0.6 + 0.15 * k, 1.0 + 0.15 * k)), kind,
               "shock" if 0 < tt < 0.8 else "happy", ph=k)
        sw = tt > 0.2 + 0.2 * k
        badge(ctx, new if sw else old, px, 760, 50, ease_back(prog(t, 0.8 + 0.15 * k, 1.2 + 0.15 * k)), GREEN if sw else YELLOW)
        label(ctx, d, px + 75, 720, 50, PINK, ease_back(prog(tt, 0.2 + 0.2 * k, 0.5 + 0.2 * k)))
    a = ease_back(prog(tt, 0.9, 1.3))
    if a > 0:
        for k in range(6):
            ang = gt * 1.5 + k * 1.05
            ctx.set_source_rgba(*hexc([YELLOW, PINK, CYAN][k % 3], 0.8 * a))
            ctx.new_path(); ctx.arc(540 + 380 * math.cos(ang), 900 + 230 * math.sin(ang), 12, 0, 2 * math.pi); ctx.fill()
        pill(ctx, "LEBIH MUDA!", 540, 1130, 56, PINK, a, rot=-0.03)

def s6(ctx, t, gt):
    person(ctx, 540, 640, 1.05, gt, ease_back(prog(t, 0.0, 0.4)), "adult", "shock")
    items = [("UMUR KOREA", "25", YELLOW), ("UMUR TAHUN", "24", CYAN), ("INTERNASIONAL", "23", GREEN)]
    for k, (nm, n, col) in enumerate(items):
        a = ease_back(prog(t, 0.5 + 0.3 * k, 0.9 + 0.3 * k))
        y = 900 + 105 * k
        pill(ctx, nm, 470, y, 42, col, a, rot=0.015 * math.sin(gt * 2 + k))
        badge(ctx, n, 800, y, 44, a, col)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Bayi baru lahir, besoknya udah umur 2 tahun? Ini beneran pernah terjadi di Korea Selatan! 👶🎂

Dulu Korea Selatan punya cara hitung umur tradisional yang disebut "umur Korea". Begitu lahir, bayi langsung dihitung 1 tahun. Lalu setiap tanggal 1 Januari, semua orang nambah umur barengan, bukan pas hari ulang tahun. Jadi bayi yang lahir 31 Desember, besoknya sudah "2 tahun"! 📅

🇰🇷 Sejak Juni 2023, Korea Selatan resmi memakai umur internasional untuk urusan hukum dan administrasi. Hasilnya, warga Korea mendadak 1 sampai 2 tahun lebih muda!

🤯 Fakta bonus: dulu satu orang Korea bisa punya 3 umur sekaligus: umur Korea, umur internasional, dan "umur tahun" (yang masih dipakai untuk beberapa hal, seperti wajib militer).

👉 Kalau pakai umur Korea, kamu jadi umur berapa? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang pengin awet muda 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #korea #budaya #faktadunia #korsel"""
