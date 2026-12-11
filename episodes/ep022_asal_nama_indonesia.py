"""Episode 022 — Nama "Indonesia" pertama kali muncul tahun 1850, dari dua peneliti Inggris (Britania), bukan dari orang Indonesia.
Sumber:
- Detik Edu "Sejarah Nama Indonesia, dari Kepulauan hingga Negara" (18 Agu 2024, mengutip R.E. Elson, The Idea of Indonesia):
  George Windsor Earl, "pelancong dan pengamat sosial asal Inggris", mengusulkan "Indunesia" lalu menggantinya dengan
  "Malayunesians"; "Kata Indonesia pertama kali diperkenalkan oleh James Richardson Logan" dalam The Ethnology of the
  Indian Archipelago (1850); masa kolonial disebut Nederlandsch-Indie (Hindia Belanda); Adolf Bastian memakai kata itu
  dalam bukunya Indonesien oder die Inseln des Malayischen Archipel.
- Seasia (12 Mar 2026) "Did you know the name Indonesia was created by British researchers": muncul 1850 di Journal of the
  Indian Archipelago and Eastern Asia; Earl mengusulkan Indunesia & Malayunesia dan "personally preferred Malayunesia";
  Logan, rekan Earl & editor jurnal, mengubah ejaan jadi Indonesia; dari Yunani "indos, meaning India, and nesos, meaning island".
- Wikipedia "James Richardson Logan" & "George Windsor Earl": Earl (Inggris) membuat istilah "Indu-nesians" pada 1850;
  Logan mempopulerkan nama Indonesia.
- Etymonline "Indonesia": 1850, dari Indo- 'India' + Yunani nēsos 'pulau'.
- Culture Trip: Logan "a Scottish scholar" mengganti 'u' menjadi 'o'.
Klaim dibuat aman: "dua peneliti Inggris" (Britania), TIDAK menyebut Logan murid Earl, TIDAK mengklaim tanggal pasti,
TIDAK menyebut Ki Hajar Dewantara (tidak terverifikasi 2 sumber dalam run ini).
"""
from kf_lib import *

TITLE = "Siapa yang Pertama Bikin Nama Indonesia?"
SLUG = "022-asal-nama-indonesia"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Indonesia"

LINES = [
 "Siapa sih, yang pertama kali bikin nama Indonesia?",
 "Ternyata, bukan orang Indonesia! Tapi dua peneliti Inggris, tahun 1850.",
 "Indo artinya Hindia, nesos itu bahasa Yunani, artinya pulau. Jadi, kepulauan Hindia.",
 "Awalnya, George Earl mengusulkan Indunesia, tapi dia sendiri, malah lebih suka Malayunesia.",
 "Rekannya, James Logan, yang memakai nama Indonesia. Padahal waktu itu, negeri kita masih disebut Hindia Belanda!",
 "Kirim ke teman yang cinta Indonesia, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.8, 5.0, 5.6, 5.6, 6.2, 4.4]

TEXTS = [
 [(0, ["Siapa yang bikin", "nama *Indonesia?*"])],
 [(0, ["*Bukan* orang", "Indonesia!"]), (0.42, ["Dua peneliti *Inggris,*", "tahun *1850*"])],
 [(0, ["*Indo* = Hindia", "*Nesos* = pulau"]), (0.6, ["*Kepulauan* *Hindia*"])],
 [(0, ["Earl usul *Indunesia,*"]), (0.5, ["tapi lebih suka", "*Malayunesia!*"])],
 [(0, ["Logan pakai", "*Indonesia*"]), (0.48, ["Saat itu masih", "*Hindia* *Belanda!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.55, ["Siapa yang bikin", "nama *Indonesia?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman cinta Indonesia!"

SEA = "#2F7FD1"; SEA_L = "#4DB6F0"; LAND = "#5DBB63"; LAND_D = "#3E9446"; RED = "#FF4D4D"
PAPER = "#F6E7C1"; PAPER_D = "#D9C08A"; SKIN = "#F2C29B"; HAIR = "#6B4A2E"; COAT = "#3A3F6B"; FACT = "#C9D3E6"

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

def cross(ctx, x, y, s, a, lw=20):
    if a <= 0: return
    ctx.set_source_rgba(*hexc(RED, a)); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x - s, y - s * 0.4); ctx.line_to(x + s, y + s * 0.4); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + s, y - s * 0.4); ctx.line_to(x - s, y + s * 0.4); ctx.stroke()

def face(ctx, x, y, s, mood="happy"):
    ctx.set_source_rgba(*hexc(NAVY1))
    for sd in (-1, 1):
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s, y - 0.1 * s, 0.11 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s + 0.04 * s, y - 0.14 * s, 0.04 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1); ctx.fill(); ctx.set_source_rgba(*hexc(NAVY1))
    ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    if mood == "shock":
        ellipse(ctx, x, y + 0.25 * s, 0.12 * s, 0.15 * s); ctx.fill()
    else:
        ctx.arc(x, y + 0.08 * s, 0.22 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(PINK, 0.6))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 0.5 * s, y + 0.12 * s, 0.1 * s, 0.06 * s); ctx.fill()

# pulau-pulau bergaya kartun (bukan peta akurat): (x, y, rx, ry, rot)
ISLANDS = [(-330, -20, 120, 42, 0.55), (-150, 40, 135, 26, 0.08), (-90, -70, 95, 70, 0.0),
           (60, -40, 40, 75, 0.3), (110, 50, 70, 16, 0.0), (250, -20, 34, 22, 0.0), (330, 20, 110, 50, 0.1)]

def islands(ctx, x, y, s, gt, a=1.0, faces=True):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -470, -190, 940, 360, 60); ctx.set_source_rgba(*hexc(SEA)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(6):
        wx = -400 + (k * 157) % 800 + 12 * math.sin(gt * 1.6 + k); wy = -150 + (k * 71) % 300
        ctx.new_path(); ctx.move_to(wx, wy); ctx.curve_to(wx + 12, wy - 8, wx + 24, wy + 8, wx + 36, wy); ctx.stroke()
    for i, (ix, iy, rx, ry, rot) in enumerate(ISLANDS):
        bob = 4 * math.sin(gt * 2 + i)
        ctx.save(); ctx.translate(ix, iy + bob); ctx.rotate(rot)
        ellipse(ctx, 0, 6, rx + 8, ry + 8); ctx.set_source_rgba(*hexc("#F2D28B")); ctx.fill()
        ellipse(ctx, 0, 0, rx, ry); ctx.set_source_rgba(*hexc(LAND)); ctx.fill()
        ellipse(ctx, -rx * 0.25, -ry * 0.3, rx * 0.4, ry * 0.3); ctx.set_source_rgba(*hexc(GREEN, 0.6)); ctx.fill()
        ctx.restore()
        if faces and rx >= 95:
            face(ctx, ix, iy + bob, min(rx, ry) * 0.55 + 6)
    ctx.restore()

def name_tag(ctx, txt, x, y, size, a, gt, bg=YELLOW, rot=0.0):
    """Papan nama kertas dengan tali."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot + 0.03 * math.sin(gt * 2)); ctx.scale(a, a)
    set_font(ctx, size); e = ctx.text_extents(txt)
    w = e.x_advance + size * 1.0; h = size * 1.7
    rounded_rect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 22); ctx.set_source_rgba(*hexc(NAVY1, 0.5)); ctx.fill()
    rounded_rect(ctx, -w / 2, -h / 2, w, h, 22); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, size * 0.36); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
    ctx.restore()

def scholar(ctx, x, y, s, gt, a=1.0, hat=True, glasses=False, mood="happy", ph=0.0):
    """Peneliti abad ke-19: jas, kerah, cambang; topi tinggi opsional."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y + 6 * math.sin(gt * 2.5 + ph)); ctx.scale(s * a, s * a)
    # badan
    ctx.new_path(); ctx.move_to(-120, 230); ctx.curve_to(-120, 110, -80, 80, 0, 80); ctx.curve_to(80, 80, 120, 110, 120, 230)
    ctx.close_path(); ctx.set_source_rgba(*hexc(COAT)); ctx.fill()
    ctx.new_path(); ctx.move_to(-35, 82); ctx.line_to(0, 160); ctx.line_to(35, 82); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.new_path(); ctx.move_to(-22, 92); ctx.line_to(22, 92); ctx.line_to(0, 112); ctx.close_path()
    ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
    # kepala
    ctx.new_path(); ctx.arc(0, 0, 90, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
    ctx.set_source_rgba(*hexc(HAIR))
    for sd in (-1, 1):  # cambang tipis
        ellipse(ctx, sd * 84, 8, 12, 34); ctx.fill()
    face(ctx, 0, 10, 70, mood)
    ctx.set_source_rgba(*hexc(HAIR))  # kumis
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd * 17, 30); ctx.rotate(sd * 0.25); ellipse(ctx, 0, 0, 20, 8); ctx.fill(); ctx.restore()
    if glasses:
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(6)
        for sd in (-1, 1):
            ctx.new_path(); ctx.arc(sd * 22, 3, 20, 0, 2 * math.pi); ctx.stroke()
        ctx.new_path(); ctx.move_to(-2, 3); ctx.line_to(2, 3); ctx.stroke()
    if hat:
        rounded_rect(ctx, -110, -82, 220, 24, 10); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        rounded_rect(ctx, -68, -200, 136, 128, 14); ctx.fill()
        ctx.rectangle(-68, -100, 136, 18); ctx.set_source_rgba(*hexc(PURPLE)); ctx.fill()
    else:
        ctx.new_path(); ctx.arc(0, -20, 88, math.pi * 1.1, math.pi * 1.9); ctx.close_path()
        ctx.set_source_rgba(*hexc(HAIR)); ctx.fill()
    ctx.restore()

def bubble(ctx, txt, x, y, size, a, tail=-1, bg=WHITE):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    set_font(ctx, size); e = ctx.text_extents(txt)
    w = e.x_advance + size * 1.0; h = size * 1.8
    ctx.new_path(); ctx.move_to(tail * 40, h / 2 - 4); ctx.line_to(tail * 90, h / 2 + 60); ctx.line_to(tail * 100, h / 2 - 4); ctx.close_path()
    ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.fill()
    ctx.move_to(-e.x_advance / 2, size * 0.36); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
    ctx.restore()

def hook_scene(ctx, gt):
    islands(ctx, 540, 900, 1.0, gt)
    name_tag(ctx, "INDONESIA", 540, 560, 96, 1.0, gt, rot=-0.03)
    label(ctx, "?", 905, 470, 200, CYAN, 1.0)
    label(ctx, "?", 170, 500, 140, PINK, 1.0)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    a0 = 1 - prog(t, b - 0.25, b)
    if a0 > 0:
        islands(ctx, 540, 860, 0.9, gt, faces=False)
        name_tag(ctx, "INDONESIA", 540, 640, 84, a0, gt)
        cross(ctx, 540, 640, 300, ease_back(prog(t, 0.6, 1.0)) * a0, 26)
        label(ctx, "BUKAN ORANG INDONESIA", 540, 1120, 52, PINK, ease_back(prog(t, 0.5, 0.9)) * a0)
    a1 = ease_back(prog(t, b - 0.1, b + 0.4)); a2 = ease_back(prog(t, b + 0.2, b + 0.7))
    scholar(ctx, 330, 820, 1.05, gt, a1, hat=True)
    scholar(ctx, 750, 840, 1.05, gt, a2, hat=False, glasses=True, ph=1.3)
    pill(ctx, "1850", 540, 470, 96, YELLOW, ease_back(prog(t, b + 0.5, b + 1.0)), rot=-0.05 + 0.02 * math.sin(gt * 3))

def word_block(ctx, txt, x, y, size, bg, a, gt, ph=0.0):
    pill(ctx, txt, x, y + 8 * math.sin(gt * 3 + ph), size, bg, a)

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 3.0
    split = 1 - ease_in_out(prog(t, b - 0.3, b + 0.3))  # 1 = terpisah, 0 = bergabung
    aI = ease_back(prog(t, 0.0, 0.4)); aN = ease_back(prog(t, 0.9, 1.3))
    # INDO + NESOS
    word_block(ctx, "INDO", 540 - 230 * split - 150 * (1 - split), 560, 80, CYAN, aI, gt)
    word_block(ctx, "NESOS", 540 + 230 * split + 150 * (1 - split), 560, 80, PINK, aN, gt, 1.0)
    if split > 0.05:
        label(ctx, "+", 540, 590, 110, WHITE, min(aI, aN) * split)
        # arti di bawah tiap kata
        ctx.save(); ctx.translate(0, 0)
        label(ctx, "Hindia", 310, 700, 54, WHITE, aI * split)
        label(ctx, "pulau", 770, 700, 54, WHITE, aN * split)
        ctx.restore()
        # ikon pulau kecil
        if aN > 0:
            ctx.save(); ctx.translate(770, 880); ctx.scale(aN * split, aN * split)
            ellipse(ctx, 0, 40, 170, 40); ctx.set_source_rgba(*hexc(SEA)); ctx.fill()
            ellipse(ctx, 0, 20, 110, 40); ctx.set_source_rgba(*hexc("#F2D28B")); ctx.fill()
            ellipse(ctx, 0, 10, 90, 32); ctx.set_source_rgba(*hexc(LAND)); ctx.fill()
            face(ctx, 0, 8, 40)
            ctx.restore()
        if aI > 0:
            ctx.save(); ctx.translate(310, 880); ctx.scale(aI * split, aI * split)
            # peta-kompas sederhana menunjuk "timur"
            ctx.new_path(); ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY2)); ctx.fill_preserve()
            ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(6); ctx.stroke()
            ctx.rotate(0.3 * math.sin(gt * 2))
            ctx.new_path(); ctx.move_to(0, -85); ctx.line_to(22, 0); ctx.line_to(0, 85); ctx.line_to(-22, 0); ctx.close_path()
            ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
            ctx.restore()
    ja = 1 - split
    if ja > 0:
        islands(ctx, 540, 930, 0.95 * (0.6 + 0.4 * ja), gt, a=ja)
        label(ctx, "= KEPULAUAN HINDIA", 540, 720, 60, YELLOW, ja)

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.8
    scholar(ctx, 300, 900, 1.15, gt, ease_back(prog(t, 0.0, 0.4)), hat=True)
    a1 = ease_back(prog(t, 0.4, 0.8))
    bubble(ctx, "Indunesia?", 660, 520, 62, a1 * (1 - 0.35 * prog(t, b, b + 0.4)), tail=-1)
    cross(ctx, 660, 520, 200, ease_back(prog(t, b + 0.2, b + 0.6)) * 0.9, 18)
    a2 = ease_back(prog(t, b + 0.6, b + 1.1))
    if a2 > 0:
        bubble(ctx, "Malayunesia!", 660, 800, 64, a2, tail=-1, bg=YELLOW)
        for k in range(3):  # hati kecil melayang
            hx = 560 + 90 * k; hy = 1130 - ((gt * 80 + k * 50) % 160)
            ctx.save(); ctx.translate(hx, hy); ctx.scale(a2, a2)
            ctx.new_path(); ctx.move_to(0, 18); ctx.curve_to(-40, -10, -18, -38, 0, -18); ctx.curve_to(18, -38, 40, -10, 0, 18)
            ctx.set_source_rgba(*hexc(PINK, 0.9)); ctx.fill(); ctx.restore()
    label(ctx, "EARL", 300, 1175, 52, CYAN, ease_back(prog(t, 0.3, 0.7)))

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 3.0
    a0 = 1 - prog(t, b - 0.25, b)
    if a0 > 0:
        scholar(ctx, 300, 900, 1.15, gt, ease_back(prog(t, 0.0, 0.4)) * a0, hat=False, glasses=True)
        bubble(ctx, "INDONESIA!", 690, 600, 70, ease_back(prog(t, 0.5, 0.9)) * a0, tail=-1, bg=YELLOW)
        label(ctx, "LOGAN", 300, 1175, 52, CYAN, ease_back(prog(t, 0.3, 0.7)) * a0)
    a1 = ease_back(prog(t, b - 0.1, b + 0.4))
    if a1 > 0:
        islands(ctx, 540, 900, 0.95, gt, a=a1)
        # papan nama kolonial di atas peta
        name_tag(ctx, "HINDIA BELANDA", 540, 600, 76, ease_back(prog(t, b + 0.2, b + 0.6)), gt, bg=FACT, rot=0.04)
        label(ctx, "!", 930, 520, 180, PINK, ease_back(prog(t, b + 0.5, b + 0.9)))

def s6(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6]

CAPTION = """Siapa sih yang pertama kali bikin nama Indonesia? Jawabannya bikin kaget: bukan orang Indonesia! 🇮🇩

Nama "Indonesia" pertama kali muncul tahun 1850, dari dua peneliti Inggris, George Windsor Earl dan James Richardson Logan, di Journal of the Indian Archipelago and Eastern Asia. 📜

Artinya? Indo = Hindia, nesos = bahasa Yunani untuk pulau. Jadi Indonesia = kepulauan Hindia. 🏝️

🧠 Fakta bonus: Earl awalnya mengusulkan "Indunesia", tapi dia sendiri lebih suka "Malayunesia". Rekannya, Logan, yang memakai nama Indonesia. Padahal saat itu negeri kita masih disebut Hindia Belanda!

💡 Tips: nama ini lalu makin dikenal lewat buku etnolog Jerman Adolf Bastian, sebelum akhirnya dipakai para pejuang kemerdekaan kita.

👉 Kalau dulu jadi "Malayunesia", kira-kira gimana ya? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang cinta Indonesia 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #sejarah #sejarahindonesia #indonesia #pengetahuanumum"""
