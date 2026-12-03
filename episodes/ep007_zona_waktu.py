"""Episode 007 — Negara dengan zona waktu terbanyak ternyata Prancis.
Sumber: timeanddate.com "Which Country Has the Most Time Zones?" (Prancis 12 zona; Rusia 11, UTC+2 Kaliningrad
s/d UTC+12 Kamchatka; AS 11; Cina hanya 1 zona walau secara geografis ±5; Indonesia 3);
Guinness World Records "Country with the most time zones" (Prancis; Tahiti/Polinesia Prancis UTC-10 s/d
Wallis & Futuna UTC+12; wilayah seberang laut); Wikipedia "List of time zones by country" (Prancis 12, 13 dgn
klaim Antartika; daftar: UTC-10 Polinesia Prancis ... UTC+12 Wallis & Futuna; Rusia 11; AS 11; Cina UTC+8 saja;
Indonesia UTC+7/+8/+9 = WIB/WITA/WIT). Selisih ujung barat-timur: -10 ke +12 = 22 jam.
"""
from kf_lib import *

TITLE = "Negara dengan Zona Waktu Terbanyak? Bukan Rusia!"
SLUG = "007-zona-waktu"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Geografi & Negara"

LINES = [
 "Negara dengan zona waktu terbanyak di dunia, coba tebak? Bukan Rusia!",
 "Rusia sebelas, Amerika juga sebelas. Juaranya ternyata, Prancis!",
 "Prancis punya dua belas zona waktu! Padahal luasnya jauh di bawah Rusia.",
 "Rahasianya, wilayah seberang lautnya tersebar, dari Karibia, Samudra Hindia, sampai Pasifik.",
 "Makanya, beda jam antarwilayah Prancis, bisa sampai dua puluh dua jam!",
 "Sebaliknya, Cina yang luas, cuma satu zona waktu. Indonesia, tiga.",
 "Kirim ke temanmu, follow ya. Jadi, negara dengan zona waktu terbanyak,",
]
MIN_DUR = [3.6, 4.0, 4.0, 4.6, 4.0, 4.4, 4.4]

TEXTS = [
 [(0, ["Zona waktu *terbanyak?*", "*Bukan* Rusia!"])],
 [(0, ["Rusia *11,*", "Amerika *11*"]), (0.5, ["Juaranya...", "*PRANCIS!*"])],
 [(0, ["Prancis punya", "*12* zona waktu!"]), (0.5, ["padahal jauh", "lebih *kecil* dari Rusia"])],
 [(0, ["Rahasianya:", "wilayah *seberang laut*"]), (0.4, ["*Karibia,* *Samudra Hindia,*", "sampai *Pasifik!*"])],
 [(0, ["Beda jamnya", "bisa sampai..."]), (0.45, ["*22* *JAM!*"])],
 [(0, ["*Cina* yang luas:", "cuma *1* zona waktu!"]), (0.55, ["*Indonesia?*", "*3:* WIB, WITA, WIT"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Jadi, zona waktu", "*terbanyak?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman yang suka jalan!"

BLUE = "#3B8FE0"; BLUE_D = "#2A6DB5"; LAND = "#7ED36A"; LAND_D = "#5BB04C"
FR_BLUE = "#2F5BD3"; FR_RED = "#EF4B5A"; RU = "#E3E8F2"; GREY_D = "#AEB8CC"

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

def clock(ctx, x, y, r, hour, minute=0, rim=YELLOW, a=1.0, mood=None):
    """Jam dinding kartun; jarum menunjuk hour:minute."""
    if a <= 0 or r <= 1: return
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, r * 0.06, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1, 0.5 * a)); ctx.fill()
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(rim, a)); ctx.fill()
    ctx.arc(0, 0, r * 0.82, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FFFDF5", a)); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(12):
        ang = k * math.pi / 6
        r0 = r * (0.62 if k % 3 == 0 else 0.68)
        ctx.move_to(r0 * math.sin(ang), -r0 * math.cos(ang)); ctx.line_to(r * 0.74 * math.sin(ang), -r * 0.74 * math.cos(ang))
        ctx.set_source_rgba(*hexc(NAVY2, a)); ctx.set_line_width(r * (0.06 if k % 3 == 0 else 0.035)); ctx.stroke()
    if mood:
        face(ctx, 0, r * 0.3, r * 0.42, mood, a)
    ha = (hour % 12 + minute / 60) * math.pi / 6; ma = minute * math.pi / 30
    ctx.move_to(0, 0); ctx.line_to(r * 0.38 * math.sin(ha), -r * 0.38 * math.cos(ha))
    ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.set_line_width(r * 0.09); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(r * 0.58 * math.sin(ma), -r * 0.58 * math.cos(ma))
    ctx.set_source_rgba(*hexc(PINK, a)); ctx.set_line_width(r * 0.06); ctx.stroke()
    ctx.arc(0, 0, r * 0.07, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.fill()
    ctx.restore()

def globe(ctx, x, y, r, gt, mood="happy", a=1.0, spin=0.25):
    """Bola dunia kartun berwajah dengan benua blob yang berputar."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r * 1.08, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CYAN, 0.18 * a)); ctx.fill()
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(BLUE, a)); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    off = (gt * spin) % 2.0
    blobs = [(-0.6, -0.45, 0.42, 0.3), (-0.35, 0.2, 0.25, 0.42), (0.35, -0.35, 0.5, 0.28),
             (0.55, 0.25, 0.3, 0.25), (0.95, -0.05, 0.22, 0.35), (-0.95, 0.5, 0.3, 0.2)]
    for (bx, by, bw, bh) in blobs:
        for shift in (0, -2.0, 2.0):
            cx = (bx + off + shift)
            if abs(cx) > 1.6: continue
            ctx.save(); ctx.translate(cx * r, by * r); ctx.scale(bw * r, bh * r)
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(*hexc(LAND, a)); ctx.fill()
    ctx.new_path(); ctx.restore()
    # bayangan kanan bawah
    ctx.save(); ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.clip(); ctx.new_path()
    ctx.arc(-r * 0.35, -r * 0.35, r * 1.25, 0, 2 * math.pi); ctx.rectangle(-2 * r, -2 * r, 4 * r, 4 * r)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.set_source_rgba(*hexc(NAVY1, 0.22 * a)); ctx.fill()
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING); ctx.restore()
    ctx.arc(-r * 0.45, -r * 0.5, r * 0.14, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.fill()
    face(ctx, 0, r * 0.12, r * 0.55, mood, a)
    ctx.restore()

def flag(ctx, x, y, w, cols, a=1.0, gt=0.0, vertical=True):
    """Bendera tiga warna sederhana berkibar (vertical=Prancis, horizontal=Rusia)."""
    if a <= 0: return
    h = w * 0.66
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(-w / 2 - 14, -h / 2, 10, h * 2.1); ctx.set_source_rgba(*hexc(GREY_D, a)); ctx.fill()
    n = len(cols); steps = 12
    for i in range(n):
        for j in range(steps):
            if vertical:
                x0 = -w / 2 + w * (i * steps + j) / (n * steps); x1 = x0 + w / (n * steps) + 1
                dy = 8 * math.sin(gt * 5 + x0 * 0.03) * (x0 + w / 2) / w
                ctx.rectangle(x0, -h / 2 + dy, x1 - x0, h)
            else:
                x0 = -w / 2 + w * j / steps; x1 = x0 + w / steps + 1
                dy = 8 * math.sin(gt * 5 + x0 * 0.03) * (x0 + w / 2) / w
                ctx.rectangle(x0, -h / 2 + i * h / n + dy, x1 - x0, h / n + 1)
            ctx.set_source_rgba(*hexc(cols[i], a)); ctx.fill()
    ctx.restore()

def crown(ctx, x, y, s, a):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-1, 0.5); ctx.line_to(-1, -0.4); ctx.line_to(-0.5, 0.05); ctx.line_to(0, -0.6)
    ctx.line_to(0.5, 0.05); ctx.line_to(1, -0.4); ctx.line_to(1, 0.5); ctx.close_path()
    ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    for k, cx in enumerate((-0.5, 0, 0.5)):
        ctx.arc(cx, 0.22, 0.12, 0, 2 * math.pi); ctx.set_source_rgba(*hexc([PINK, CYAN, GREEN][k], a)); ctx.fill()
    ctx.restore()

def pin(ctx, x, y, s, col, a):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.curve_to(-0.6, -0.7, -0.7, -1.0, -0.7, -1.3)
    ctx.arc(0, -1.3, 0.7, math.pi, 0); ctx.curve_to(0.7, -1.0, 0.6, -0.7, 0, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.arc(0, -1.3, 0.28, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.restore()

def hook_scene(ctx, gt, mood, qmarks=1.0):
    """Komposisi pembuka/penutup: bola dunia dikelilingi jam-jam berbeda."""
    globe(ctx, W / 2 - 40, 780, 220, gt, mood)
    hrs = [(1, 0), (4, 30), (7, 0), (9, 15), (11, 45), (2, 0)]
    cols = [YELLOW, PINK, CYAN, GREEN, PURPLE, YELLOW]
    for k in range(6):
        ang = gt * 0.5 + k * math.pi / 3
        cx = W / 2 - 40 + 340 * math.cos(ang); cy = 780 + 262 * math.sin(ang)
        clock(ctx, cx, cy, 62, hrs[k][0], hrs[k][1] + int(gt * 20) % 60, cols[k])
    label(ctx, "?", 880, 470 + 12 * math.sin(gt * 5), 130, YELLOW, qmarks)
    label(ctx, "?", 120, 520 + 12 * math.sin(gt * 5 + 1.5), 100, PINK, qmarks)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt, "shock")
    # coret "Rusia" (bendera Rusia dengan tanda silang) - tampil sejak awal
    flag(ctx, 800, 1110, 150, [RU, FR_BLUE, FR_RED], 1, gt, vertical=False)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); ctx.set_source_rgba(*hexc(PINK))
    ctx.move_to(720, 1050); ctx.line_to(880, 1170); ctx.move_to(880, 1050); ctx.line_to(720, 1170); ctx.stroke()

def s2(ctx, t, gt):
    # podium: Rusia & Amerika kiri-kanan, Prancis tengah naik
    a1 = ease_back(prog(t, 0.0, 0.4)); a2 = ease_back(prog(t, 0.6, 1.0))
    ctx.rectangle(80, 1120, 820, 8); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
    for (x, a, txt, col) in ((210, a1, "RUSIA", CYAN), (720, a2, "AMERIKA", GREEN)):
        if a <= 0: continue
        hgt = 260 * a
        rounded_rect(ctx, x - 110, 1120 - hgt, 220, hgt, 18); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        label(ctx, "11", x, 1120 - hgt + 110, 90, WHITE, 1)
        pill(ctx, txt, x, 1120 - hgt - 50, 40, YELLOW, 1)
    g = ease_back(prog(t, B2, B2 + 0.45))
    if t >= B2 and g > 0.05:
        hgt = 420 * g
        rounded_rect(ctx, W / 2 - 40 - 110, 1120 - hgt, 220, hgt, 18); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        label(ctx, "12", W / 2 - 40, 1120 - hgt + 130, 110, WHITE, prog(g, 0.6, 0.9))
        flag(ctx, W / 2 - 30, 1120 - hgt - 110, 170, [FR_BLUE, WHITE, FR_RED], 1, gt)
        crown(ctx, W / 2 - 40, 1120 - hgt - 250 + 6 * math.sin(gt * 4), 70, prog(t, B2 + 0.3, B2 + 0.6))
        for k in range(5):
            sparkle(ctx, 200 + k * 150, 520 + 30 * math.sin(gt * 3 + k), 24, prog(t, B2 + 0.2, B2 + 0.5) * (0.6 + 0.4 * math.sin(gt * 7 + k)),
                    [YELLOW, PINK, CYAN, GREEN, PURPLE][k])

def s3(ctx, t, gt):
    flag(ctx, W / 2 - 30, 560, 240, [FR_BLUE, WHITE, FR_RED], 1, gt)
    cols = [YELLOW, PINK, CYAN, GREEN]
    for k in range(12):
        row, col = divmod(k, 6)
        x = 150 + col * 140; y = 820 + row * 150
        ca = ease_back(prog(t, 0.1 + k * 0.12, 0.4 + k * 0.12))
        clock(ctx, x, y + 5 * math.sin(gt * 4 + k), 55 * ca, k, 0, cols[k % 4], 1)
    pill(ctx, "12 ZONA!", 780, 470, 50, YELLOW, ease_back(prog(t, 1.6, 2.0)), rot=0.08 * math.sin(gt * 3))

def s4(ctx, t, gt):
    globe(ctx, W / 2 - 40, 790, 250, gt, "happy", spin=0.12)
    spots = [(-170, -60, "Karibia", PINK, B2 + 0.2), (90, 90, "Samudra Hindia", GREEN, B2 + 0.9), (170, -120, "Pasifik", YELLOW, B2 + 1.6)]
    for (dx, dy, txt, col, tt) in spots:
        p = ease_back(prog(t, tt, tt + 0.35))
        pin(ctx, W / 2 - 40 + dx, 790 + dy - 8 * abs(math.sin(gt * 4 + dx)), 55 * max(p, 0.01), col, 1 if p > 0 else 0)
    # bendera kecil berkeliling sejak awal
    for k in range(3):
        ang = gt * 0.8 + k * 2 * math.pi / 3
        flag(ctx, W / 2 - 40 + 340 * math.cos(ang), 790 + 300 * math.sin(ang), 90, [FR_BLUE, WHITE, FR_RED], 1, gt)
    pill(ctx, "wilayah seberang laut", W / 2 - 40, 450, 44, CYAN, ease_back(prog(t, 0.2, 0.6)))

def s5(ctx, t, gt):
    lx, rx, cy = 250, 700, 760
    clock(ctx, lx, cy, 150, 8, 0, CYAN, 1, mood="happy")
    clock(ctx, rx, cy, 150, 6, 0, PINK, 1, mood="shock" if t > B2 else "happy")
    label(ctx, "Polinesia", lx, cy + 220, 46, CYAN, 1)
    label(ctx, "Prancis", lx, cy + 275, 46, CYAN, 1)
    label(ctx, "Wallis &", rx, cy + 220, 46, PINK, 1)
    label(ctx, "Futuna", rx, cy + 275, 46, PINK, 1)
    pill(ctx, "08.00", lx, cy - 210, 44, WHITE, 1)
    pill(ctx, "06.00 besok", rx, cy - 210, 44, WHITE, 1)
    b = ease_back(prog(t, B2, B2 + 0.4))
    if b > 0:
        pill(ctx, "22 JAM", W / 2 - 25, cy + 30, 70 * b, YELLOW, 1, rot=0.06 * math.sin(gt * 4))

def s6(ctx, t, gt):
    fa = 1 - prog(t, B2 - 0.3, B2)
    if fa > 0:
        flag(ctx, W / 2 - 40, 560, 220, ["#E0303A", "#E0303A", "#E0303A"], fa, gt)
        ctx.save(); ctx.translate(W / 2 - 140, 520); sparkle(ctx, 0, 0, 30, fa, YELLOW); ctx.restore()
        clock(ctx, W / 2 - 40, 920, 170, 8, int(gt * 30) % 60, YELLOW, fa, mood="happy")
        label(ctx, "CINA: 1 zona", W / 2 - 40, 1160, 56, YELLOW, fa)
    ia = prog(t, B2 - 0.1, B2 + 0.2)
    if ia > 0:
        flag(ctx, W / 2 - 30, 520, 220, ["#E0303A", WHITE], ia, gt, vertical=False)
        for k, (nm, h, col) in enumerate((("WIB", 7, CYAN), ("WITA", 8, GREEN), ("WIT", 9, PINK))):
            ca = ease_back(prog(t, B2 + 0.1 + k * 0.3, B2 + 0.5 + k * 0.3))
            x = 210 + k * 250
            clock(ctx, x, 880 + 6 * math.sin(gt * 4 + k), 105 * max(ca, 0.01), h, 0, col, 1 if ca > 0 else 0, mood="happy")
            label(ctx, nm, x, 1060, 56, col, prog(t, B2 + 0.3 + k * 0.3, B2 + 0.6 + k * 0.3))

def s7(ctx, t, gt):
    hook_scene(ctx, gt, "happy" if t < B2 else "shock", qmarks=prog(t, B2, B2 + 0.3))

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Negara dengan zona waktu terbanyak di dunia? Bukan Rusia, bukan Amerika... tapi PRANCIS! 🇫🇷🕐

Rusia punya 11 zona waktu, Amerika Serikat juga 11. Prancis? 12 zona waktu! 🤯

Rahasianya ada di wilayah seberang lautnya yang tersebar di seluruh dunia: Guadeloupe & Martinik di Karibia, Guyana Prancis di Amerika Selatan, Réunion & Mayotte di Samudra Hindia, sampai Polinesia Prancis, Kaledonia Baru, dan Wallis & Futuna di Pasifik.

Makanya, Polinesia Prancis (UTC−10) dan Wallis & Futuna (UTC+12) selisih jamnya sampai 22 jam! ⏰

🧠 Fakta bonus: Cina yang luasnya hampir sebesar Eropa cuma pakai SATU zona waktu resmi. Indonesia punya tiga: WIB, WITA, dan WIT.

👉 Kamu tinggal di zona WIB, WITA, atau WIT? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang suka jalan-jalan 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #geografi #zonawaktu #prancis #faktadunia #pengetahuanumum"""
