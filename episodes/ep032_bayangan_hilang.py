"""Episode 032 — "Kota tanpa bayangan": saat kulminasi utama matahari persis di atas kepala, bayangan benda tegak seolah hilang.
Terkenal di Tugu Khatulistiwa Pontianak (21-23 Maret & 21-23 September), tapi semua kota di Indonesia mengalaminya 2x setahun.
Sumber:
- BMKG (15 Feb 2024): matahari di zenit, bayangan "menghilang" karena bertumpuk dengan bendanya; kulminasi utama di wilayah Indonesia
  "terjadi dua kali dalam setahun"; tanggal tiap kota tergantung lintangnya (posisi semu matahari 23,5 LU - 23,5 LS).
- detikEdu (7 Okt 2025, mengutip BMKG): Pontianak 20 Mar & 23 Sep 2025; Jakarta 8-9 Okt 2025; berlangsung sekitar 1-2 menit.
- detikKalimantan (2025), RRI (2026), Jakarta Post (2012): Tugu Khatulistiwa, 21-23 Maret & 21-23 September.
- Bishop Museum & NASA Night Sky Network: hanya terjadi di daerah tropis, dua hari "zero shadow" per tahun.
Indonesia terletak di 6 LU - 11 LS, seluruhnya di dalam daerah tropis.
"""
from kf_lib import *

TITLE = "Kota Mana yang Bayangannya Bisa Hilang?"
SLUG = "032-bayangan-hilang"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Indonesia"

LINES = [
 "Kota mana, yang bayangannya bisa hilang?",
 "Pontianak, kota di garis khatulistiwa! Pas siang bolong, bayangan tugunya seolah lenyap.",
 "Kok bisa? Karena matahari persis di atas kepala, jadi bayangannya jatuh tepat di bawah benda.",
 "Di sana, kejadiannya dua kali setahun, sekitar Maret, dan September.",
 "Tapi ternyata, bukan cuma Pontianak! Semua kota di Indonesia kebagian, cuma tanggalnya beda.",
 "Kalau di Eropa? Nggak pernah! Ini cuma terjadi di daerah tropis.",
 "Kirim ke teman sekotamu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.2, 5.0, 5.0, 4.0, 5.0, 4.4, 4.0]

TEXTS = [
 [(0, ["Kota mana yang", "*bayangannya* hilang?"])],
 [(0, ["*Pontianak,* kota di", "garis khatulistiwa!"]), (0.47, ["Siang bolong, bayangan", "tugunya *seolah* *lenyap*"])],
 [(0, ["Kok bisa?"]), (0.17, ["Matahari *persis*", "*di* *atas* *kepala,*", "bayangan jatuh di bawah"])],
 [(0, ["Terjadi *2* *kali* setahun"]), (0.5, ["sekitar *Maret*", "dan *September*"])],
 [(0, ["Ternyata bukan", "cuma Pontianak!"]), (0.4, ["*Semua* *kota* di Indonesia", "kebagian, beda tanggal"])],
 [(0, ["Kalau di Eropa?", "*Nggak* *pernah!*"]), (0.47, ["Cuma terjadi di", "daerah *tropis*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.66, ["Kota mana yang", "*bayangannya* hilang?"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman sekotamu!"

SKY = "#8FDCF2"; GRASS = "#8CCB5E"; GRASS_D = "#6FAE45"; SAND = "#F2D79B"; SKIN = "#F2B98A"; HAIR = "#3A2418"; BLACK = "#2B2B3A"
SUNC = "#FFC531"; ORANGE = "#FF9F43"; RED = "#FF5C5C"; PAPER = "#FFF8E7"; SEA = "#4FA8DA"
PX, PY, PW, PH = 90, 400, 840, 740   # panel
GY = 1010                            # garis kaki

# ---------- gambar ----------
def ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def fs(ctx, col, lw=8):
    ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def txt(ctx, s, x, y, size, col=NAVY1):
    set_font(ctx, size); e = ctx.text_extents(s)
    ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.set_source_rgba(*hexc(col)); ctx.show_text(s)

def pill(ctx, s, x, y, size, bg, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(rot)
    set_font(ctx, size); w = ctx.text_extents(s).x_advance + size * 0.9; h = size * 1.55
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); fs(ctx, bg, 6)
    txt(ctx, s, 0, 0, size); ctx.restore()

def panel_begin(ctx, gt):
    ctx.save(); rounded_rect(ctx, PX, PY, PW, PH, 50); ctx.clip()
    g = cairo.LinearGradient(0, PY, 0, GY); g.add_color_stop_rgba(0, *hexc("#5CC4EA")); g.add_color_stop_rgba(1, *hexc("#CFF3FB"))
    ctx.set_source(g); ctx.paint()
    for i, (cx, cy, s) in enumerate(((240, 640, 1.0), (790, 700, 0.8))):
        x = cx + 18 * math.sin(gt * 0.6 + i * 2)
        ctx.set_source_rgba(1, 1, 1, 0.85)
        for dx, r in ((-48, 28), (0, 42), (48, 30)): ell(ctx, x + dx * s, cy - (r - 28) * s * 0.6, r * s, r * s); ctx.fill()
    ell(ctx, 510, 1290, 760, 360); ctx.set_source_rgba(*hexc(GRASS)); ctx.fill()
    ell(ctx, 510, GY + 22, 400, 72); ctx.set_source_rgba(*hexc(SAND)); ctx.fill()

def panel_end(ctx):
    ctx.restore(); rounded_rect(ctx, PX, PY, PW, PH, 50); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(10); ctx.stroke()

def sun(ctx, x, y, r, gt, face=True):
    ctx.save(); ctx.translate(x, y)
    for k in range(12):
        ang = k * math.pi / 6 + gt * 0.5; l = r * (1.42 + 0.07 * math.sin(gt * 5 + k))
        ctx.new_path(); ctx.move_to(r * 1.17 * math.cos(ang), r * 1.17 * math.sin(ang)); ctx.line_to(l * math.cos(ang), l * math.sin(ang))
        ctx.set_source_rgba(*hexc(ORANGE)); ctx.set_line_width(r * 0.15); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ell(ctx, 0, 0, r, r); fs(ctx, SUNC, 7)
    if face:
        for sd in (-1, 1):
            ell(ctx, sd * r * .33, -r * .08, r * .1, r * .14); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ell(ctx, sd * r * .58, r * .2, r * .13, r * .08); ctx.set_source_rgba(*hexc(PINK, .7)); ctx.fill()
        ctx.new_path(); ctx.arc(0, r * .12, r * .26, .12 * math.pi, .88 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(r * .08); ctx.stroke()
    ctx.restore()

def shadow(ctx, x, y, a, w=46, full=330):
    """a = posisi matahari (-1 kiri .. 0 tepat di atas .. 1 kanan)."""
    L_ = -a * full
    ell(ctx, x + L_ / 2, y + 6, w + abs(L_) / 2, 20 if abs(L_) > 5 else 13)
    ctx.set_source_rgba(*hexc("#3B3A55", 0.62)); ctx.fill()

def kid(ctx, x, y, s, gt, mood="happy", shirt=CYAN, look=(0, 0), point=False, hair=HAIR, scarf=False):
    """Anak berdiri, (x,y) = telapak kaki; tinggi +-430*s."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); bob = 4 * math.sin(gt * 4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        for w, c in ((40, NAVY1), (26, SKIN)):
            ctx.new_path(); ctx.move_to(sd * 30, -90); ctx.line_to(sd * 30, -14); ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(w); ctx.stroke()
        rounded_rect(ctx, sd * 36 - 34, -24, 68, 30, 14); fs(ctx, RED, 6)
    ctx.translate(0, bob)
    for sd in (-1, 1):
        up = point and sd > 0
        hx, hy = (sd * 118, -300 + 10 * math.sin(gt * 7)) if up else (sd * 100, -128 + 6 * math.sin(gt * 4 + sd))
        for w, c in ((42, NAVY1), (28, SKIN)):
            ctx.new_path(); ctx.move_to(sd * 58, -212); ctx.line_to(hx, hy); ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(w); ctx.stroke()
    rounded_rect(ctx, -66, -138, 132, 66, 18); fs(ctx, "#4A5BB0")
    rounded_rect(ctx, -70, -244, 140, 130, 36); fs(ctx, shirt)
    ell(ctx, 0, -330, 98, 94); fs(ctx, SKIN)
    ctx.new_path(); ctx.arc(0, -334, 100, 1.04 * math.pi, 1.96 * math.pi); ctx.curve_to(60, -385, 30, -372, 5, -388); ctx.curve_to(-30, -366, -70, -372, -98, -346); ctx.close_path(); fs(ctx, hair, 7)
    if scarf:
        rounded_rect(ctx, -80, -256, 160, 40, 20); fs(ctx, RED, 6); rounded_rect(ctx, 20, -240, 38, 92, 12); fs(ctx, RED, 6)
    blink = 0.12 if (gt % 2.7) > 2.58 else 1.0
    for sd in (-1, 1):
        big = 1.25 if mood == "shock" else 1.0
        ell(ctx, sd * 38, -322, 17 * big, 21 * blink * big); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        if blink == 1.0: ell(ctx, sd * 38 + 5 + 6 * look[0], -329 + 8 * look[1], 6.5, 6.5); ctx.set_source_rgba(1, 1, 1); ctx.fill()
        ell(ctx, sd * 66, -292, 15, 9); ctx.set_source_rgba(*hexc(PINK, .7)); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(8)
    if mood == "shock": ell(ctx, 0, -276, 13, 17); ctx.fill()
    elif mood == "sad": ctx.new_path(); ctx.arc(0, -262, 20, 1.15 * math.pi, 1.85 * math.pi); ctx.stroke()
    else: ctx.new_path(); ctx.arc(0, -296, 26, .15 * math.pi, .85 * math.pi); ctx.stroke()
    ctx.restore()

def tugu(ctx, x, y, s, gt):
    """Tugu khatulistiwa versi kartun: empat tiang hitam + lingkaran & panah."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for tx, h in ((-72, 250), (72, 250), (-27, 345), (27, 345)):
        rounded_rect(ctx, tx - 16, -h, 32, h, 8); fs(ctx, BLACK, 5)
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(40); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(0, -400, 78, 0, 2 * math.pi); ctx.set_line_width(38); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -400, 78, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(24); ctx.stroke()
    ctx.new_path()
    for p in ((-165, -412), (95, -412), (95, -440), (165, -400), (95, -360), (95, -388), (-165, -388)): ctx.line_to(*p)
    ctx.close_path(); fs(ctx, PAPER, 6)
    for sd in (-1, 1):
        ell(ctx, sd * 25, -205, 11, 15); ctx.set_source_rgba(1, 1, 1); ctx.fill()
        ell(ctx, sd * 25 + 2, -203, 5, 8); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    rounded_rect(ctx, -120, -18, 240, 30, 10); fs(ctx, "#B8BED2", 6)
    ctx.restore()

def sunpos(a): return 510 + 330 * a, 505 + 110 * a * a

def stage(ctx, gt, a, mood):
    panel_begin(ctx, gt)
    sx, sy = sunpos(a); sun(ctx, sx, sy, 66, gt)
    shadow(ctx, 510, GY, a)
    kid(ctx, 510, GY, 0.9, gt, mood, CYAN, (0, 1) )
    panel_end(ctx)
    pill(ctx, "?", 800, 800 + 10 * math.sin(gt * 3), 90, YELLOW, 1.0, 0.12 * math.sin(gt * 2.5))

# ---------- adegan ----------
def s1(ctx, t, gt):
    a = -0.85 * (1 - ease_in_out(prog(t, 0.35, 2.1)))
    stage(ctx, gt, a, "happy" if t < 1.9 else "shock")

def s2(ctx, t, gt):
    tt = t - B2
    a = 0.85 - 0.25 * prog(t, 0, B2) - 0.6 * ease_in_out(prog(tt, 0.1, 1.5))
    panel_begin(ctx, gt)
    sx, sy = sunpos(a); sun(ctx, sx, sy - 25, 58, gt)
    # garis khatulistiwa
    ctx.new_path(); ctx.move_to(80, GY + 62); ctx.line_to(940, GY + 62); ctx.set_source_rgba(*hexc(RED)); ctx.set_line_width(9); ctx.set_dash([34, 20], -gt * 50); ctx.stroke(); ctx.set_dash([])
    shadow(ctx, 510, GY, a, 105, 420)
    tugu(ctx, 510, GY, 0.92, gt)
    panel_end(ctx)
    pill(ctx, "PONTIANAK", 510, 1110, 58, YELLOW, ease_back(prog(t, 0.1, 0.5)), -0.015)
    pill(ctx, "0°", 205, GY - 20, 54, RED, ease_back(prog(t, 0.5, 0.9)))

def s3(ctx, t, gt):
    tt = t - B2
    a = 0.8 * (1 - ease_in_out(prog(tt, 0.0, 1.1)))
    panel_begin(ctx, gt)
    sx, sy = sunpos(a)
    k = prog(tt, 1.0, 1.4)
    if k > 0:   # sinar tegak lurus
        for i, dx in enumerate((-150, -100, 100, 150)):
            y0 = 600; y1 = 600 + (GY - 620) * k
            ctx.new_path(); ctx.move_to(510 + dx, y0); ctx.line_to(510 + dx, y1); ctx.set_source_rgba(*hexc(ORANGE, .95)); ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_dash([30, 26], -gt * 120); ctx.stroke(); ctx.set_dash([])
            if k >= 1:
                ctx.new_path(); ctx.move_to(510 + dx - 20, y1 - 12); ctx.line_to(510 + dx + 20, y1 - 12); ctx.line_to(510 + dx, y1 + 18); ctx.close_path(); ctx.set_source_rgba(*hexc(ORANGE)); ctx.fill()
    sun(ctx, sx, sy - 10, 64, gt)
    shadow(ctx, 510, GY, a, 52)
    kid(ctx, 510, GY, 0.86, gt, "shock" if a < 0.1 else "happy", CYAN, (0, -1))
    panel_end(ctx)
    if tt > 0: pill(ctx, "bayangannya di sini", 510, 1092, 46, YELLOW, ease_back(prog(t, 3.6, 4.0)), 0.01 * math.sin(gt * 3))

def calcard(ctx, x, y, month, col, a, gt, ph):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.03 * math.sin(gt * 3 + ph)); ctx.scale(a, a)
    rounded_rect(ctx, -190, -215, 380, 430, 34); fs(ctx, PAPER)
    rounded_rect(ctx, -190, -215, 380, 110, 34); fs(ctx, col)
    set_font(ctx, 54); txt(ctx, month, 0, -160, 54)
    for k in (-110, 110): rounded_rect(ctx, k - 13, -245, 26, 60, 13); fs(ctx, "#C9CFE3", 5)
    sun(ctx, 0, 55, 78, gt); ctx.restore()

def s4(ctx, t, gt):
    tt = t - B2
    # angka 2x besar, lalu dua kalender
    k = ease_in_out(prog(tt, -0.25, 0.15))
    a = ease_back(prog(t, 0, 0.4))
    ctx.save(); ctx.translate(510, 790 - 265 * k); ctx.scale(a * (1 - 0.5 * k), a * (1 - 0.5 * k)); ctx.rotate(0.03 * math.sin(gt * 3))
    ell(ctx, 0, 0, 225, 225); fs(ctx, YELLOW, 12); txt(ctx, "2×", 0, -18, 220); txt(ctx, "setahun", 0, 112, 66); ctx.restore()
    calcard(ctx, 300, 920, "MARET", CYAN, ease_back(prog(tt, 0.15, 0.5)), gt, 0)
    calcard(ctx, 720, 920, "SEPTEMBER", PINK, ease_back(prog(tt, 0.7, 1.05)), gt, 2)

def s5(ctx, t, gt):
    tt = t - B2
    cities = (("MEDAN", GREEN, 285, 750), ("JAKARTA", CYAN, 735, 750), ("MAKASSAR", PINK, 285, 1140), ("JAYAPURA", YELLOW, 735, 1140))
    for i, (n, c, x, y) in enumerate(cities):
        st = 0.1 + i * 0.22
        a = ease_back(prog(t, st, st + 0.35))
        if a <= 0: continue
        ctx.save(); ctx.translate(x, y - 170); ctx.scale(a, a); ctx.translate(-x, -(y - 170))
        ctx.save(); rounded_rect(ctx, x - 205, y - 355, 410, 360, 34); ctx.clip()
        ctx.set_source_rgba(*hexc(SKY)); ctx.paint(); ell(ctx, x, y + 40, 330, 110); ctx.set_source_rgba(*hexc(GRASS)); ctx.fill()
        sa = 0.8 * (1 - ease_in_out(prog(tt, 0.1 + i * 0.35, 0.8 + i * 0.35)))
        sun(ctx, x + 145 * sa, y - 300 + 25 * sa, 30, gt, False)
        shadow(ctx, x, y - 42, sa, 24, 150)
        kid(ctx, x, y - 42, 0.5, gt + i, "shock" if sa < .05 else "happy", c, (0, 1), hair=(HAIR, "#22222E", "#5A3420", "#22222E")[i])
        ctx.restore()
        rounded_rect(ctx, x - 205, y - 355, 410, 360, 34); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(8); ctx.stroke()
        pill(ctx, n, x, y - 4, 40, c, 1.0)
        b = ease_back(prog(tt, 0.7 + i * 0.35, 1.0 + i * 0.35))
        if b > 0:   # kalender mini, tanggal beda-beda
            ctx.save(); ctx.translate(x + 140, y - 165); ctx.scale(b, b); ctx.rotate(0.08 * math.sin(gt * 4 + i))
            rounded_rect(ctx, -48, -48, 96, 100, 12); fs(ctx, PAPER, 6); rounded_rect(ctx, -48, -48, 96, 28, 10); fs(ctx, RED, 5)
            for r in range(3):
                for q in range(4):
                    hot = (r * 4 + q) == (1, 10, 7, 4)[i]
                    ell(ctx, -30 + q * 20, -4 + r * 20, 8 if hot else 5, 8 if hot else 5); ctx.set_source_rgba(*hexc(RED if hot else "#B8BED2")); ctx.fill()
            ctx.restore()
        ctx.restore()

def s6(ctx, t, gt):
    tt = t - B2
    k = ease_in_out(prog(tt, -0.25, 0.1))
    if k < 1:   # Eropa: matahari rendah, bayangan selalu ada
        ctx.push_group(); panel_begin(ctx, gt)
        sa = 0.8 + 0.06 * math.sin(gt * 1.5)
        sx, sy = sunpos(sa); sun(ctx, sx - 15, sy + 60, 58, gt)
        shadow(ctx, 560, GY, sa, 46, 400); kid(ctx, 560, GY, 0.9, gt, "sad", PURPLE, (-1, 1), hair="#C98A3A", scarf=True)
        panel_end(ctx); pill(ctx, "EROPA", 290, 490, 62, WHITE, ease_back(prog(t, 0.05, 0.4)), -0.04)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - k)
    if k > 0:   # bola bumi & pita tropis
        ctx.push_group(); cx, cy, R = 430, 785, 300
        ell(ctx, cx, cy, R, R); fs(ctx, SEA, 12)
        ctx.save(); ell(ctx, cx, cy, R - 6, R - 6); ctx.clip()
        h = R * math.sin(math.radians(23.5))
        ctx.rectangle(cx - R, cy - h, 2 * R, 2 * h); ctx.set_source_rgba(*hexc(YELLOW, 0.75 + 0.2 * math.sin(gt * 5))); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5)
        for m in (0.35, 0.75): ell(ctx, cx, cy, R * m, R); ctx.stroke()
        for yy in (-h, h):
            ctx.move_to(cx - R, cy + yy); ctx.line_to(cx + R, cy + yy); ctx.set_source_rgba(*hexc(RED)); ctx.set_line_width(7); ctx.set_dash([22, 14], gt * 30); ctx.stroke(); ctx.set_dash([])
        ctx.restore(); txt(ctx, "TROPIS", cx, cy - 48, 88)
        pill(ctx, "Indonesia ada di sini!", cx, cy + 52, 40, GREEN, ease_back(prog(tt, 0.6, 1.0)))
        sun(ctx, 835, cy + 105 * math.sin(gt * 1.8), 62, gt)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(k)

def s7(ctx, t, gt):
    a = -0.85 * ease_in_out(prog(t, 1.2, 3.8))
    stage(ctx, gt, a, "happy")

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Kota mana yang bayangannya bisa HILANG? ☀️👤

Jawaban paling terkenal: Pontianak! Kota ini dilewati garis khatulistiwa, dan sekitar 21–23 Maret serta 21–23 September, bayangan Tugu Khatulistiwa seolah lenyap pas tengah hari.

Kok bisa? Matahari lagi persis di atas kepala, jadi bayangan jatuh tepat di bawah bendanya. Namanya kulminasi utama, alias hari tanpa bayangan.

Tapi ternyata bukan cuma Pontianak! Semua kota di Indonesia kebagian dua kali setahun, cuma tanggalnya beda-beda tergantung letak lintangnya. Sedangkan di Eropa nggak pernah, karena ini cuma terjadi di daerah tropis 🌏

💡 Tips: momennya cuma sekitar 1–2 menit, jadi cek jadwal kotamu di situs BMKG ya!

👉 Kamu dari kota mana? Pernah lihat bayanganmu hilang? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman sekotamu 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #pontianak #indonesia #haritanpabayangan #faktasains"""
