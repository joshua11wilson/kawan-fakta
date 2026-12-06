"""Episode 013 — Mammoth masih hidup saat Piramida Giza dibangun.
Sumber: Britannica "Great Pyramid of Giza" & World History Encyclopedia "Great Pyramid of Giza" (dibangun untuk
firaun Khufu, Dinasti ke-4, sekitar 2560 SM, ±4.500 tahun lalu); National Geographic "Last woolly mammoths"
& Science News "The last woolly mammoths offer new clues to why the species went extinct" (Dalén dkk., Cell 2024:
populasi mammoth berbulu terakhir terisolasi di Pulau Wrangel, Samudra Arktik lepas pantai Siberia, dan punah
sekitar 4.000 tahun lalu); WorldAtlas "Did Woolly Mammoths Still Roam Parts Of Earth When The Great Pyramids
Were Built?" (ya — mammoth Wrangel bertahan ratusan tahun setelah Piramida Agung selesai).
"""
from kf_lib import *

TITLE = "Mammoth Masih Hidup Saat Piramida Dibangun?"
SLUG = "013-mammoth-piramida"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sejarah"

LINES = [
 "Waktu Piramida Giza dibangun, mammoth ternyata masih hidup?",
 "Kedengarannya mustahil, tapi beneran! Mammoth berbulu belum punah saat itu.",
 "Piramida Agung Giza dibangun sekitar empat ribu lima ratus tahun lalu, di Mesir.",
 "Sementara itu, sekelompok mammoth bertahan di Pulau Wrangel, pulau terpencil di Samudra Arktik.",
 "Mereka baru punah sekitar empat ribu tahun lalu, ratusan tahun setelah piramida berdiri!",
 "Jadi, mammoth sempat hidup sezaman dengan para firaun Mesir!",
 "Kirim ke temanmu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.6, 4.4, 4.4, 5.0, 4.8, 3.8, 3.8]

TEXTS = [
 [(0, ["Saat *piramida* dibangun,", "*mammoth* masih hidup?"])],
 [(0, ["Kedengarannya", "*mustahil...*"]), (0.4, ["Tapi mammoth", "*belum* *punah!*"])],
 [(0, ["*Piramida* *Agung* Giza"]), (0.45, ["Dibangun ±*4.500*", "*tahun* lalu"])],
 [(0, ["Mammoth terakhir di", "*Pulau* *Wrangel*"]), (0.5, ["Pulau terpencil di", "Samudra *Arktik*"])],
 [(0, ["Baru *punah* ±*4.000*", "*tahun* lalu"]), (0.5, ["*Ratusan* *tahun* setelah", "piramida berdiri!"])],
 [(0, ["Mammoth *sezaman*", "dengan *firaun!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Jadi, saat *piramida*", "dibangun, *mammoth...*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta sejarah!"

FUR = "#9C6B3E"; FUR_D = "#6E4524"; FUR_L = "#C08A55"; TUSK = "#FFF6E0"
SAND = "#F2C46D"; SAND_D = "#C9963F"; SAND_L = "#FBE3A8"
ICE = "#DDF3FF"; SEA = "#2E7FB8"; SEA_D = "#1F5C8C"
GOLD = "#FFC83D"; LAPIS = "#2F5FD0"; SKIN = "#C68B59"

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
    blink = (gt % 3.1) < 0.12
    if blink:
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(r * 0.5)
        ctx.move_to(x - r, y); ctx.line_to(x + r, y); ctx.stroke(); return
    rr = r * (1.15 if mood == "shock" else 1.0)
    ctx.arc(x, y, rr, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    ctx.arc(x + rr * 0.3, y - rr * 0.35, rr * 0.35, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()

def mammoth(ctx, x, y, s, gt, d=1, mood="happy", a=1.0, walk=0.0):
    """Mammoth berbulu kartun. (x,y) = pusat badan, s = skala (~1 = lebar ±300px), d = arah hadap (1 kanan, -1 kiri)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(d * s, s)
    ctx.push_group()
    # kaki
    for i, lx in enumerate((-95, -45, 40, 90)):
        sw = 10 * math.sin(gt * 6 + i * 1.6) * walk
        col = FUR_D if i in (1, 3) else FUR
        rounded_rect(ctx, lx - 24 + sw, 40, 48, 120, 18); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        rounded_rect(ctx, lx - 26 + sw, 140, 52, 22, 10); ctx.set_source_rgba(*hexc("#4A2E18")); ctx.fill()
    # badan + punuk
    ctx.save(); ctx.scale(1.0, 0.72); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(FUR)); ctx.fill()
    ctx.arc(55, -80, 85, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(FUR)); ctx.fill()
    # bulu (garis-garis) di badan
    ctx.set_source_rgba(*hexc(FUR_D)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):
        bx = -120 + k * 26; sway = 6 * math.sin(gt * 3 + k)
        ctx.move_to(bx, 30); ctx.line_to(bx + sway, 95); ctx.stroke()
    for k in range(5):
        bx = -100 + k * 40
        ctx.move_to(bx, -60); ctx.curve_to(bx + 10, -40, bx - 8, -20, bx + 4, 0); ctx.stroke()
    # ekor
    ctx.move_to(-148, -10); ctx.curve_to(-180, 10, -175, 40, -165, 60 + 5 * math.sin(gt * 4))
    ctx.set_line_width(10); ctx.stroke()
    # kepala
    hx, hy = 150, -70
    ctx.arc(hx, hy, 95, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(FUR_L)); ctx.fill()
    ctx.arc(hx - 20, hy - 70, 45, 0, 2 * math.pi); ctx.fill()   # kubah kepala
    # telinga kecil
    ctx.save(); ctx.translate(hx - 70, hy - 10); ctx.scale(0.7, 1.0)
    ctx.arc(0, 0, 38, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(*hexc(FUR_D)); ctx.fill()
    # gading
    for off, col in ((12, "#E9DFC6"), (0, TUSK)):
        ctx.move_to(hx + 40 - off, hy + 50)
        ctx.curve_to(hx + 140 - off, hy + 170, hx + 230 - off, hy + 90, hx + 205 - off, hy + 10)
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(26 - off); ctx.stroke()
    # belalai (melambai)
    wv = 18 * math.sin(gt * 2.5)
    ctx.move_to(hx + 70, hy + 10)
    ctx.curve_to(hx + 120, hy + 80, hx + 90 + wv, hy + 170, hx + 130 + wv, hy + 220)
    ctx.set_source_rgba(*hexc(FUR_L)); ctx.set_line_width(46); ctx.stroke()
    ctx.set_source_rgba(*hexc(FUR_D)); ctx.set_line_width(4)
    for k in range(4):
        yy = hy + 70 + k * 35
        ctx.move_to(hx + 92 + wv * k / 4, yy); ctx.line_to(hx + 120 + wv * k / 4, yy + 4); ctx.stroke()
    # mata & pipi
    eye(ctx, hx + 35, hy - 20, 13, gt, mood)
    ctx.arc(hx + 30, hy + 22, 16, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.5); ctx.fill()
    if mood == "shock":
        ctx.arc(hx + 62, hy + 40, 10, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()

def pyramid(ctx, x, y, w, a=1.0, build=1.0, face=True, gt=0.0):
    """Piramida: (x,y) = tengah alas, w = lebar alas. build 0..1 = tinggi tumpukan terbangun."""
    if a <= 0: return
    h = w * 0.62
    ctx.save(); ctx.push_group()
    # clip sesuai tinggi terbangun
    ctx.rectangle(x - w, y - h * build - 2, 2 * w, h * build + 4); ctx.clip()
    ctx.move_to(x - w / 2, y); ctx.line_to(x, y - h); ctx.line_to(x + w / 2, y); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND)); ctx.fill()
    ctx.move_to(x, y - h); ctx.line_to(x + w / 2, y); ctx.line_to(x + w * 0.08, y); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND_D)); ctx.fill()
    # garis-garis blok
    ctx.set_source_rgba(*hexc(SAND_D, 0.7)); ctx.set_line_width(3)
    for k in range(1, 8):
        yy = y - h * k / 8; half = (w / 2) * (1 - k / 8)
        ctx.move_to(x - half, yy); ctx.line_to(x + half, yy); ctx.stroke()
    ctx.reset_clip()
    if face and build > 0.75:
        fy = y - h * 0.42
        eye(ctx, x - w * 0.08, fy, w * 0.025, gt + 1.3)
        eye(ctx, x + w * 0.06, fy, w * 0.025, gt + 1.3)
        ctx.arc(x - w * 0.01, fy + w * 0.04, w * 0.04, 0.15 * math.pi, 0.85 * math.pi)
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(w * 0.012); ctx.stroke()
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()

def sun(ctx, x, y, r, gt, a=1.0):
    for k in range(12):
        ang = k * math.pi / 6 + gt * 0.4
        ctx.move_to(x + r * 1.2 * math.cos(ang), y + r * 1.2 * math.sin(ang))
        ctx.line_to(x + r * 1.55 * math.cos(ang), y + r * 1.55 * math.sin(ang))
        ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()

def ground(ctx, y, col=SAND_D, a=0.6):
    ctx.rectangle(40, y, W - 230, 14); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def question(ctx, gt, a):
    label(ctx, "?", 470, 560 + 12 * math.sin(gt * 5 + 1.5), 130, YELLOW, a)
    label(ctx, "?", 560, 470 + 12 * math.sin(gt * 5), 90, PINK, a)

def hook_scene(ctx, gt, extra=1.0):
    ground(ctx, 1060)
    pyramid(ctx, 230, 1060, 380, gt=gt)
    mammoth(ctx, 720, 1060 - 162 * 0.8 + 4 * math.sin(gt * 2.2), 0.8, gt, d=-1, mood="happy")
    label(ctx, "PIRAMIDA", 230, 1120, 42, WHITE, 1)
    label(ctx, "MAMMOTH", 700, 1120, 42, WHITE, 1)
    question(ctx, gt, extra)

def pharaoh(ctx, x, y, s, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # badan
    rounded_rect(ctx, -110, 120, 220, 200, 60); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    rounded_rect(ctx, -120, 120, 240, 60, 30); ctx.set_source_rgba(*hexc(GOLD)); ctx.fill()
    for k in range(5):
        ctx.rectangle(-110 + k * 48, 135, 24, 30); ctx.set_source_rgba(*hexc(LAPIS)); ctx.fill()
    # nemes (penutup kepala bergaris)
    ctx.move_to(-150, 170); ctx.curve_to(-160, -40, -120, -150, 0, -150)
    ctx.curve_to(120, -150, 160, -40, 150, 170); ctx.close_path()
    ctx.set_source_rgba(*hexc(GOLD)); ctx.fill_preserve(); ctx.save(); ctx.clip()
    for k in range(10):
        ctx.rectangle(-170, -150 + k * 34, 340, 15); ctx.set_source_rgba(*hexc(LAPIS)); ctx.fill()
    ctx.restore()
    # wajah
    ctx.arc(0, 10, 92, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
    rounded_rect(ctx, -96, -90, 192, 40, 16); ctx.set_source_rgba(*hexc(GOLD)); ctx.fill()
    # ular kobra kecil (uraeus)
    ctx.arc(0, -98, 16, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(GOLD)); ctx.fill()
    for ex in (-34, 34):
        eye(ctx, ex, 0, 12, gt + 0.4)
        ctx.move_to(ex + 14, 0); ctx.line_to(ex + 34, -4)   # celak
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(0, 30, 28, 0.15 * math.pi, 0.85 * math.pi); ctx.set_line_width(7); ctx.stroke()
    for ex in (-58, 58):
        ctx.arc(ex, 35, 14, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.5); ctx.fill()
    # jenggot firaun
    rounded_rect(ctx, -14, 95, 28, 55, 10); ctx.set_source_rgba(*hexc(LAPIS)); ctx.fill()
    ctx.restore()

def heart(ctx, x, y, s, col=PINK):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 30); ctx.curve_to(-70, -20, -40, -80, 0, -40); ctx.curve_to(40, -80, 70, -20, 0, 30)
    ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    cx = 470
    mood = "shock" if t < 1.0 else "happy"
    mammoth(ctx, cx, 860 + 8 * math.sin(gt * 2), 1.0, gt, d=1, mood=mood, walk=1.0)
    a1 = ease_back(prog(t, 0.2, 0.6))
    pill(ctx, "PUNAH?", 270, 470, 50, PINK, a1, rot=-0.08)
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    if a2 > 0:
        ctx.save(); ctx.translate(270, 470); ctx.set_source_rgba(*hexc(WHITE)); ctx.set_line_width(10)
        k = a2; ctx.move_to(-120, -40); ctx.line_to(-120 + 240 * k, -40 + 80 * k); ctx.stroke(); ctx.restore()
        pill(ctx, "MASIH HIDUP!", 680, 470, 46, GREEN, ease_back(a2), rot=0.05 + 0.03 * math.sin(gt * 3))
        for k in range(8):
            ang = k * math.pi / 4 + gt * 0.8
            rr = 360 + 20 * math.sin(gt * 4 + k)
            draw_drop(ctx, cx + rr * math.cos(ang), 860 + rr * 0.8 * math.sin(ang), 10, a2 * 0.8, YELLOW)

def s3(ctx, t, gt):
    sun(ctx, 790, 520, 60, gt)
    ground(ctx, 1110)
    b = ease_in_out(prog(t, 0.0, 2.2))
    pyramid(ctx, 440, 1110, 620, build=0.15 + 0.85 * b, gt=gt)
    # balok yang naik
    if b < 1:
        by = 1100 - 360 * b + 10 * math.sin(gt * 8)
        rounded_rect(ctx, 120, by - 50, 90, 50, 8); ctx.set_source_rgba(*hexc(SAND_L)); ctx.fill()
    label(ctx, "MESIR", 440, 1180, 44, WHITE, prog(t, 0.3, 0.8))
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    pill(ctx, "±4.500 TAHUN LALU", 440, 460, 44, YELLOW, ease_back(a2), rot=-0.03 + 0.02 * math.sin(gt * 3))

def s4(ctx, t, gt):
    # laut Arktik + pulau es
    rounded_rect(ctx, 60, 470, W - 270, 700, 60); ctx.set_source_rgba(*hexc(SEA)); ctx.fill()
    for k in range(5):
        yy = 530 + k * 130; ph = gt * 2 + k
        ctx.move_to(90, yy)
        for xx in range(90, W - 230, 40):
            ctx.line_to(xx, yy + 8 * math.sin(xx / 40 + ph))
        ctx.set_source_rgba(*hexc(SEA_D)); ctx.set_line_width(5); ctx.stroke()
    zoom = ease_back(prog(t, 0.0, 0.6))
    ctx.save(); ctx.translate(440, 850); ctx.scale(zoom, zoom)
    ctx.save(); ctx.scale(1.0, 0.5); ctx.arc(0, 120, 300, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(ICE)); ctx.fill()
    ctx.save(); ctx.scale(1.0, 0.5); ctx.arc(0, 140, 300, 0, math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#A9D6EE")); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    mammoth(ctx, 440, 790 + 5 * math.sin(gt * 2), 0.62 * zoom, gt, d=1)
    label(ctx, "PULAU WRANGEL", 440, 1110, 44, WHITE, prog(t, 0.4, 0.9))
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    for k in range(10):
        u = (gt * 0.25 + k / 10) % 1
        snowflake(ctx, 100 + (k * 83) % 700, 480 + 650 * u, 14, gt + k)
    pill(ctx, "SAMUDRA ARKTIK", 440, 430, 42, CYAN, ease_back(a2), rot=0.03 * math.sin(gt * 3))

def timeline(ctx, t, gt, a2):
    y = 1000; x0, x1 = 110, 830
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(x1 + 30, y); ctx.line_to(x1 - 10, y - 24); ctx.line_to(x1 - 10, y + 24); ctx.close_path(); ctx.fill()
    label(ctx, "DULU", x0 + 30, y + 60, 34, WHITE, 1)
    label(ctx, "KINI", x1 - 20, y + 60, 34, WHITE, 1)
    px, mx = 300, 600
    for xx, col in ((px, SAND), (mx, FUR_L)):
        ctx.arc(xx, y, 18, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    pyramid(ctx, px, y - 30, 280, face=False, gt=gt)
    label(ctx, "4.500", px, y + 70, 46, YELLOW, 1)
    return y, px, mx

def s5(ctx, t, gt):
    a1 = ease_back(prog(t, 0.0, 0.5))
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    y, px, mx = timeline(ctx, t, gt, a2)
    mammoth(ctx, mx + 20, y - 30 - 162 * 0.55 + 4 * math.sin(gt * 2), 0.55 * a1, gt, d=-1)
    label(ctx, "4.000", mx, y + 70, 46, PINK, a1)
    label(ctx, "TAHUN LALU", 450, y + 140, 40, WHITE, a1)
    if a2 > 0:
        k = ease_in_out(a2); by = 640
        ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(px, by); ctx.line_to(px + (mx - px) * k, by); ctx.stroke()
        ctx.move_to(px, by); ctx.line_to(px, by + 40); ctx.stroke()
        if k > 0.95:
            ctx.move_to(mx, by); ctx.line_to(mx, by + 40); ctx.stroke()
        pill(ctx, "±500 TAHUN!", (px + mx) / 2, 560, 46, YELLOW, ease_back(a2), rot=0.03 * math.sin(gt * 3))

def s6(ctx, t, gt):
    a = ease_back(prog(t, 0.0, 0.5))
    pharaoh(ctx, 250, 790 + 6 * math.sin(gt * 2.4), 0.95 * a, gt)
    mammoth(ctx, 650, 860 + 6 * math.sin(gt * 2.4 + 1), 0.72 * a, gt, d=-1)
    hs = 1 + 0.15 * math.sin(gt * 6)
    heart(ctx, 450, 560, hs * ease_back(prog(t, 0.5, 0.9)))
    pill(ctx, "SEZAMAN!", 450, 1180, 48, YELLOW, ease_back(prog(t, 0.7, 1.1)), rot=-0.04)

def s7(ctx, t, gt):
    hook_scene(ctx, gt, extra=prog(t, B2, B2 + 0.3) if B2 < 100 else 0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Waktu Piramida Giza dibangun, MAMMOTH ternyata masih hidup! 🦣

Kedengarannya mustahil, tapi ini fakta sejarah. 😮

Piramida Agung Giza dibangun untuk Firaun Khufu sekitar 2560 SM, kira-kira 4.500 tahun lalu. Sementara itu, sekelompok mammoth berbulu terakhir masih bertahan di Pulau Wrangel, pulau terpencil di Samudra Arktik dekat Siberia. 🧊

🧠 Fakta bonus: mammoth Wrangel baru benar-benar punah sekitar 4.000 tahun lalu, ratusan tahun SETELAH Piramida Agung berdiri. Jadi mammoth sempat hidup sezaman dengan para firaun Mesir!

💡 Ingat: "zaman purba" itu nggak selalu sejauh yang kita bayangkan. Sejarah manusia dan hewan purba ternyata sempat tumpang tindih. ⏳

👉 Fakta sejarah apa lagi yang bikin kamu kaget? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta sejarah 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #sejarah #mammoth #piramida #faktasejarah"""
