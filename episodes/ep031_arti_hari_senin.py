"""Episode 031 — "Arti hari Senin": nama hari Senin–Kamis diserap dari bahasa Arab yang artinya hari kedua, ketiga, keempat,
kelima; hari pertamanya Ahad. "Minggu" justru dari bahasa Portugis "domingo", jejak kedatangan Portugis abad ke-16.
Sumber:
- Univ. of Wisconsin, Ayo Membaca: "The names of the days of the week in Indonesian are borrowed from Arabic, except for Minggu."
- Madinah Arabic & Duolingo Blog: al-ahad "the first/one", al-ithnayn dari angka dua, ath-thulatha tiga, al-arbi'a empat, al-khamis lima.
- BiblioAsia (Perpustakaan Nasional Singapura, 2023): "minggu (domingo; 'Sunday')", jendela < janela, sepatu < sapato, meja < mesa.
- detikpedia (2026): "asal kata hari Minggu berasal dari bahasa Portugis, yakni Domingo", terserap saat Portugis masuk Nusantara abad ke-16.
- Seasia (2025): minggu < domingo, jendela < janela, sepatu < sapato, meja < mesa.
Asal "Sabtu" TIDAK dibahas (BiblioAsia mengaitkannya dengan sábado, sumber lain bahasa Arab).
"""
from kf_lib import *

TITLE = "Hari Senin Sebenarnya Artinya Apa?"
SLUG = "031-arti-hari-senin"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "bahasa & kata"

LINES = [
 "Hari Senin, sebenarnya artinya apa?",
 "Dari bahasa Arab, artinya kedua! Selasa ketiga, Rabu keempat, Kamis kelima.",
 "Terus, yang pertama mana? Ahad! Artinya, satu.",
 "Tapi, kok kita sering bilang Minggu? Ternyata, dari bahasa Portugis, Domingo!",
 "Kata ini terserap, pas bangsa Portugis datang ke Nusantara, di abad keenam belas.",
 "Jendela, sepatu, dan meja, juga dari bahasa Portugis!",
 "Kirim ke teman yang malas hari Senin, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.0, 5.0, 4.2, 5.0, 4.6, 4.4, 4.0]

TEXTS = [
 [(0, ["Hari *SENIN*", "artinya apa?"])],
 [(0, ["Dari bahasa Arab,", "artinya *kedua!*"]), (0.46, ["Selasa, Rabu, Kamis:", "*ketiga* sampai *kelima*"])],
 [(0, ["Terus yang", "*pertama* mana?"]), (0.46, ["*Ahad!* Artinya", "*satu!*"])],
 [(0, ["Kok kita sering", "bilang *Minggu?*"]), (0.5, ["Dari bahasa Portugis:", "*Domingo!*"])],
 [(0, ["Terserap saat *Portugis*", "datang ke Nusantara"]), (0.66, ["...di abad", "*ke-16*"])],
 [(0, ["*Jendela,* *sepatu,* *meja*"]), (0.5, ["juga dari", "bahasa *Portugis!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.66, ["Hari *SENIN*", "artinya apa?"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman anti Senin!"

RED = "#FF5C5C"; PAPER = "#FFF8E7"; GREY = "#C9CFE3"; WOOD = "#B9783F"; WOOD_D = "#8A5529"; SEA = "#2C7FB8"; SEA_L = "#4FA8DA"; SKY = "#BDEBFF"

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
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    txt(ctx, s, 0, 0, size); ctx.restore()

def calendar(ctx, x, y, s, gt, label, col=RED, mood="happy", a=1.0, rot=0.0, look=0.0):
    """Kalender sobek berwajah. s = setengah lebar."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a * s / 250, a * s / 250)
    # kaki & tangan
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        for w, c in ((30, NAVY1), (16, PAPER)):
            ctx.new_path(); ctx.move_to(sd * 90, 250); ctx.line_to(sd * 90, 315); ctx.line_to(sd * 125, 318)
            ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(w); ctx.stroke()
            hy = 40 - 70 * (0.5 + 0.5 * math.sin(gt * 5)) if sd > 0 else 150
            ctx.new_path(); ctx.move_to(sd * 245, 90); ctx.curve_to(sd * 290, 100, sd * 315, hy + 50, sd * 325, hy)
            ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(w); ctx.stroke()
    rounded_rect(ctx, -238, -228, 500, 490, 36); fs(ctx, GREY)
    rounded_rect(ctx, -250, -250, 500, 500, 36); fs(ctx, PAPER)
    rounded_rect(ctx, -250, -250, 500, 165, 36); fs(ctx, col)
    txt(ctx, label, 0, -160, 92, WHITE)
    for k in range(4):
        rounded_rect(ctx, -180 + k * 108, -290, 34, 78, 17); fs(ctx, GREY, 6)
    blink = 0.12 if (gt % 2.9) > 2.78 else 1.0
    for sd in (-1, 1):
        ell(ctx, sd * 90, 30, 33, 40 * blink); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        if blink == 1.0:
            ell(ctx, sd * 90 + 9 + 8 * look, 15, 12, 12); ctx.set_source_rgba(1, 1, 1); ctx.fill()
        ell(ctx, sd * 160, 95, 32, 19); ctx.set_source_rgba(*hexc(PINK, 0.6)); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(13)
    if mood == "shock": ell(ctx, 0, 135, 26, 32); ctx.fill()
    else: ctx.new_path(); ctx.arc(0, 90, 48, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    ctx.restore()

def card(ctx, x, y, w, h, day, num, col, a, rot=0.0, hot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a * (1 + 0.06 * hot), a * (1 + 0.06 * hot))
    rounded_rect(ctx, -w / 2, -h / 2, w, h, 30); fs(ctx, PAPER)
    rounded_rect(ctx, -w / 2, -h / 2, w, 100, 30); fs(ctx, col)
    txt(ctx, day, 0, -h / 2 + 50, 56)
    txt(ctx, num, 0, 50, 165); ctx.restore()

def hook_scene(ctx, gt):
    ell(ctx, 490, 1172, 330, 32); ctx.set_source_rgba(*hexc(NAVY1, 0.45)); ctx.fill()
    calendar(ctx, 480, 830, 270, gt, "SENIN", RED, "happy", rot=0.025 * math.sin(gt * 2.4), look=0.5)
    pill(ctx, "?", 860, 560 + 12 * math.sin(gt * 3), 120, YELLOW, 1.0, 0.1 * math.sin(gt * 2.5))
    pill(ctx, "?", 160, 530 + 12 * math.sin(gt * 3 + 2), 80, CYAN, 1.0, -0.15)

# ---------- adegan ----------
def s1(ctx, t, gt): hook_scene(ctx, gt)

def s2(ctx, t, gt):
    tt = t - B2
    k = ease_in_out(prog(tt, -0.3, 0.2))
    z = 1.35 - 0.35 * k
    card(ctx, 510 - 210 * k, 800 - 170 * k, 360 * z, 330 * z if k < 1 else 330, "SENIN", "2", YELLOW, ease_back(prog(t, 0.05, 0.45)), 0.02 * math.sin(gt * 3))
    vd = max(0.1, (B2 - 0.25) / 0.46 * 0.54)   # sisa narasi
    for i, (d, n, c, x, y) in enumerate((("SELASA", "3", CYAN, 720, 630), ("RABU", "4", PINK, 300, 1010), ("KAMIS", "5", GREEN, 720, 1010))):
        st = 0.05 + i * vd * 0.33
        card(ctx, x, y, 360, 330, d, n, c, ease_back(prog(tt, st, st + 0.35)), 0.02 * math.sin(gt * 3 + i + 1))

def s3(ctx, t, gt):
    tt = t - B2
    for i, (d, n, c) in enumerate((("SENIN", "2", YELLOW), ("SELASA", "3", CYAN), ("RABU", "4", PINK), ("KAMIS", "5", GREEN))):
        ctx.save(); ctx.translate(205 + i * 210, 1095); ctx.scale(0.52, 0.52)
        card(ctx, 0, 0, 360, 330, d, n, c, ease_back(prog(t, 0.05 * i, 0.35 + 0.05 * i))); ctx.restore()
    # slot kosong nomor 1 -> Ahad
    a = ease_back(prog(t, 0.2, 0.6))
    if a > 0 and tt < 0.15:
        ctx.save(); ctx.translate(520, 700); ctx.scale(a, a)
        rounded_rect(ctx, -230, -215, 460, 430, 40); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(WHITE, 0.8)); ctx.set_line_width(9); ctx.set_dash([34, 22], gt * 60); ctx.stroke(); ctx.set_dash([])
        txt(ctx, "?", 0, 10 + 8 * math.sin(gt * 5), 240, WHITE); ctx.restore()
    b = ease_back(prog(tt, 0.0, 0.4))
    if b > 0:
        ctx.save(); ctx.translate(520, 700)
        for k in range(12):
            ang = k * math.pi / 6 + gt * 0.4
            ctx.new_path(); ctx.move_to(290 * math.cos(ang), 270 * math.sin(ang)); ctx.line_to(345 * math.cos(ang), 320 * math.sin(ang))
            ctx.set_source_rgba(*hexc(YELLOW, min(1, b))); ctx.set_line_width(13); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.scale(1.2, 1.2); card(ctx, 0, 0, 360, 330, "AHAD", "1", RED, b, 0.03 * math.sin(gt * 4)); ctx.restore()

def s4(ctx, t, gt):
    tt = t - B2
    k = ease_in_out(prog(tt, -0.1, 0.4))
    calendar(ctx, 500, 800 + 130 * k, 250 - 70 * k, gt, "MINGGU", PURPLE, "shock" if tt < 0 else "happy", ease_back(prog(t, 0, 0.4)), 0.02 * math.sin(gt * 2.5))
    if tt > 0:
        a = ease_back(prog(tt, 0.25, 0.65))
        pill(ctx, "DOMINGO", 500, 480, 105, YELLOW, a, -0.03 + 0.015 * math.sin(gt * 3))
        b = prog(tt, 0.6, 0.9)
        if b > 0:
            ctx.save(); ctx.translate(500, 610 + 8 * math.sin(gt * 6)); ctx.scale(b, b); ctx.new_path()
            for p in ((-18, -34), (18, -34), (18, 6), (44, 6), (0, 46), (-44, 6), (-18, 6)): ctx.line_to(*p)
            ctx.close_path(); fs(ctx, CYAN, 6); ctx.restore()

def ship(ctx, x, y, s, gt):
    ctx.save(); ctx.translate(x, y + 12 * math.sin(gt * 2)); ctx.rotate(0.04 * math.sin(gt * 1.7)); ctx.scale(s, s)
    for mx, mh in ((-110, 330), (70, 390)):
        ctx.rectangle(mx - 8, -mh, 16, mh); fs(ctx, WOOD_D, 5)
    for mx, top, h, w in ((-110, -305, 190, 95), (70, -365, 240, 115)):
        puff = 22 + 7 * math.sin(gt * 3)
        ctx.new_path(); ctx.move_to(mx - w, top); ctx.line_to(mx + w, top)
        ctx.curve_to(mx + w + puff * 2, top + h * .4, mx + w + puff, top + h * .8, mx + w, top + h)
        ctx.line_to(mx - w, top + h); ctx.curve_to(mx - w + puff, top + h * .8, mx - w + puff * 1.6, top + h * .4, mx - w, top); ctx.close_path(); fs(ctx, PAPER)
        ctx.rectangle(mx - w + 30, top + h * .42, 2 * w - 20, 16); ctx.set_source_rgba(*hexc(CYAN)); ctx.fill()
    for mx, mh in ((-110, 330), (70, 390)):
        f = 10 * math.sin(gt * 6)
        ctx.new_path(); ctx.move_to(mx, -mh - 46); ctx.line_to(mx + 70, -mh - 28 + f); ctx.line_to(mx, -mh - 6); ctx.close_path(); fs(ctx, YELLOW, 5)
    ctx.new_path(); ctx.move_to(-270, -95); ctx.line_to(-170, -95); ctx.line_to(-160, -30); ctx.line_to(170, -30); ctx.line_to(190, -70); ctx.line_to(290, -70)
    ctx.curve_to(260, 60, 200, 120, 150, 130); ctx.line_to(-170, 130); ctx.curve_to(-230, 90, -260, 10, -270, -95); ctx.close_path(); fs(ctx, WOOD)
    for sd in (-70, 50):
        ell(ctx, sd, 30, 17, 21); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        ell(ctx, sd + 5, 22, 6, 6); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.new_path(); ctx.arc(-10, 48, 26, 0.12 * math.pi, 0.88 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def s5(ctx, t, gt):
    tt = t - B2; a = prog(t, 0, 0.3)
    ctx.push_group()
    ctx.save(); rounded_rect(ctx, 90, 400, 840, 770, 50); ctx.clip()
    ctx.set_source_rgba(*hexc("#FFB98A")); ctx.paint()
    ell(ctx, 260, 610, 80, 80); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    # pulau tujuan
    ell(ctx, 900, 985, 190, 85); fs(ctx, "#F3D08B")
    ctx.new_path(); ctx.move_to(845, 915); ctx.curve_to(830, 830, 840, 770, 870, 720); ctx.set_source_rgba(*hexc(WOOD_D)); ctx.set_line_width(22); ctx.stroke()
    for ang in (-2.9, -2.3, -1.3, -0.5, 0.25):
        ctx.save(); ctx.translate(870, 720); ctx.rotate(ang + 0.05 * math.sin(gt * 2)); ell(ctx, 55, 0, 62, 17); fs(ctx, GREEN, 5); ctx.restore()
    for j, (yy, c) in enumerate(((965, SEA_L), (1040, SEA))):
        if j == 1: ship(ctx, 230 + 190 * ease_out(prog(t, 0, 4.5)), 950, 0.92, gt)
        ctx.new_path(); ctx.move_to(80, 1180)
        for i in range(0, 861, 10): ctx.line_to(80 + i, yy + 12 * math.sin(i * 0.03 + gt * (2.5 + j)))
        ctx.line_to(940, 1180); ctx.close_path(); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.restore()
    rounded_rect(ctx, 90, 400, 840, 770, 50); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(10); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    pill(ctx, "ABAD KE-16", 510, 1110, 66, YELLOW, ease_back(prog(tt, 0.0, 0.4)), -0.02)

def s6(ctx, t, gt):
    total = (B2 - 0.25) / 0.5
    st = [0.25 + total * f for f in (0.02, 0.18, 0.36)]
    pos = [(290, 590), (730, 590), (510, 960)]
    lab = ["janela", "sapato", "mesa"]; cols = [CYAN, PINK, GREEN]
    for i in range(3):
        a = ease_back(prog(t, st[i], st[i] + 0.4))
        if a <= 0: continue
        x, y = pos[i]
        ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(0.03 * math.sin(gt * 3 + i * 2))
        if i == 0:
            rounded_rect(ctx, -115, -135, 230, 250, 14); fs(ctx, WOOD)
            for sx in (-1, 1):
                for sy in (-1, 1):
                    rounded_rect(ctx, sx * 49 - 42, -10 + sy * 56 - 48, 84, 96, 6); fs(ctx, SKY, 6)
            rounded_rect(ctx, -135, 108, 270, 30, 10); fs(ctx, WOOD_D)
        elif i == 1:
            ctx.new_path(); ctx.move_to(-130, -95); ctx.line_to(-25, -95); ctx.curve_to(-5, -20, 60, -5, 115, 15); ctx.curve_to(150, 30, 150, 70, 145, 85); ctx.line_to(-135, 85); ctx.close_path(); fs(ctx, RED)
            rounded_rect(ctx, -145, 78, 300, 36, 16); fs(ctx, PAPER)
            ctx.set_source_rgba(1, 1, 1); ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for k in range(3):
                ctx.new_path(); ctx.move_to(-42 + k * 33, -42 + k * 21); ctx.line_to(-10 + k * 33, -66 + k * 22); ctx.stroke()
        else:
            for sx in (-125, 97): rounded_rect(ctx, sx, -40, 30, 150, 8); fs(ctx, WOOD_D)
            rounded_rect(ctx, -175, -75, 350, 48, 16); fs(ctx, WOOD)
            rounded_rect(ctx, -32, -128, 64, 54, 12); fs(ctx, CYAN, 6)
        ctx.restore()
        pill(ctx, lab[i], x, y + 190, 58, cols[i], ease_back(prog(t, st[i] + 0.2, st[i] + 0.55)))

def s7(ctx, t, gt): hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Hari SENIN sebenarnya artinya apa? 📅

Ternyata artinya "kedua"! Nama hari kita banyak diserap dari bahasa Arab, dan urutannya pakai angka: Senin (kedua), Selasa (ketiga), Rabu (keempat), Kamis (kelima). Yang pertama? Ahad, artinya satu atau pertama.

Terus kenapa kita lebih sering bilang Minggu? Karena kata itu datang dari jalur lain: bahasa Portugis "domingo", yang terserap saat bangsa Portugis datang ke Nusantara di abad ke-16 ⛵

💡 Bonus: jendela (janela), sepatu (sapato), dan meja (mesa) juga serapan dari bahasa Portugis!

👉 Kamu tim bilang "Minggu" atau "Ahad"? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang malas hari Senin 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #bahasaindonesia #asalkata #senin #sejarah"""
