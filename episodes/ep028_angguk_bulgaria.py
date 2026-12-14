"""Episode 028 — "Angguk di Bulgaria": di Bulgaria, mengangguk (kepala naik-turun) berarti "tidak",
sedangkan menggeleng (kepala ke kiri-kanan) berarti "ya" — kebalikan dari kebanyakan negara. Turis sering bingung,
terutama saat memesan di restoran atau toko.
Sumber:
- BNR (Radio Nasional Bulgaria), "7 Bulgarian idiosyncrasies that are puzzling to foreigners": "In Bulgaria, nodding
  means "no", and shaking your head from side to side means "yes"."; foreigners "may find they are at sea when they
  see us answering their questions."
- Culture Trip, "Why Do Bulgarians Shake Their Heads to Say Yes?": Bulgarians are "one of the few peoples around the
  world who shake their heads for saying 'yes' and nod for 'no'."
- In Your Pocket Sofia, "Moving to Bulgaria: culture shock": "shaking your head means 'yes' and nodding means 'no'."
  "It can cause great confusion, especially when you are asking for items in a restaurant or shop."
- Wikipedia "Head shake": menggeleng untuk "tidak" umum di sebagian besar dunia.
Asal-usulnya (legenda zaman Ottoman, dll.) TIDAK dipakai karena belum terbukti.
"""
from kf_lib import *

TITLE = "Di Bulgaria, Mengangguk Artinya Tidak!"
SLUG = "028-angguk-bulgaria"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "budaya unik dunia"

LINES = [
 "Di Bulgaria, ngangguk itu artinya nggak!",
 "Terus geleng-geleng? Justru artinya iya!",
 "Bulgaria itu negara di Eropa Timur. Di sana, kode kepala buat iya dan nggak, kebalikan dari kebanyakan negara.",
 "Bayangin kamu di restoran, nanya, ada pizza? Pelayannya geleng-geleng.",
 "Eits, itu bukan nolak, ternyata artinya ada! Pantas, turis sering salah paham.",
 "Jadi kalau ke sana dan ragu, mending tanya pakai kata-kata aja.",
 "Kirim ke teman yang suka jalan-jalan, dan follow ya. Inget,",
]
MIN_DUR = [3.2, 3.0, 5.6, 4.2, 4.4, 3.8, 3.8]

TEXTS = [
 [(0, ["Di *Bulgaria*,", "ngangguk = *NGGAK!*"])],
 [(0, ["Geleng-geleng", "artinya *IYA!*"])],
 [(0, ["*Bulgaria*,", "negara di *Eropa* *Timur*"]), (0.45, ["*Kebalikan* dari", "kebanyakan negara!"])],
 [(0, ["\"Ada *pizza?*\""]), (0.5, ["Pelayannya", "*geleng-geleng...*"])],
 [(0, ["Artinya *ADA!*"]), (0.45, ["Turis sering", "*salah* *paham*"])],
 [(0, ["Kalau ragu,", "tanya pakai *kata-kata*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["Di *Bulgaria*,", "ngangguk = *NGGAK!*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman yang suka jalan!"

RED = "#FF4D4D"; SKIN = "#FFD3A8"; SKIN_D = "#E8A877"; HAIR = "#3B2A20"; ORANGE = "#FF9F1C"
BG_WHITE = "#FFFFFF"; BG_GREEN = "#00966E"; BG_RED = "#D62612"; CRUST = "#E9A84C"; CHEESE = "#FFD54A"

# ---------- gambar ----------
def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def pill(ctx, txt, x, y, size, bg, a, rot=0.0, fg=NAVY1):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(rot)
    set_font(ctx, size); e = ctx.text_extents(txt)
    w = e.x_advance + size * 0.9; h = size * 1.55
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, size * 0.36); ctx.set_source_rgba(*hexc(fg)); ctx.show_text(txt)
    ctx.restore()

def label(ctx, txt, x, y, size, col, a):
    if a <= 0: return
    set_font(ctx, size); e = ctx.text_extents(txt)
    ctx.move_to(x - e.x_advance / 2, y); ctx.text_path(txt)
    ctx.set_source_rgba(*hexc(NAVY1, 0.9 * a)); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def face(ctx, x, y, s, mood="happy", look=0.0):
    ctx.set_source_rgba(*hexc(NAVY1))
    for sd in (-1, 1):
        ctx.new_path(); ctx.arc(x + sd * 0.3 * s + look * 0.06 * s, y - 0.1 * s, 0.1 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.3 * s + look * 0.06 * s + 0.035 * s, y - 0.14 * s, 0.035 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1); ctx.fill(); ctx.set_source_rgba(*hexc(NAVY1))
    ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    if mood == "shock":
        ellipse(ctx, x, y + 0.25 * s, 0.11 * s, 0.14 * s); ctx.fill()
    elif mood == "confused":
        ctx.move_to(x - 0.18 * s, y + 0.25 * s); ctx.curve_to(x - 0.05 * s, y + 0.15 * s, x + 0.05 * s, y + 0.35 * s, x + 0.18 * s, y + 0.22 * s); ctx.stroke()
    else:
        ctx.arc(x, y + 0.08 * s, 0.2 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(PINK, 0.6))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 0.5 * s, y + 0.12 * s, 0.1 * s, 0.06 * s); ctx.fill()

def person(ctx, x, y, s, gt, a=1.0, mood="happy", shirt=CYAN, nod=0.0, shake=0.0, apron=False, hat=False):
    """Orang kartun generik. nod: geser kepala naik-turun (px), shake: geser/putar kiri-kanan."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -85, 40, 170, 170, 60); ctx.set_source_rgba(*hexc(shirt)); ctx.fill()
    if apron:
        rounded_rect(ctx, -55, 70, 110, 140, 20); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    ctx.save(); ctx.translate(shake, nod); ctx.rotate(shake * 0.004)
    ctx.new_path(); ctx.arc(0, -40, 90, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(5); ctx.stroke()
    if hat:
        rounded_rect(ctx, -70, -175, 140, 70, 30); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
        rounded_rect(ctx, -80, -125, 160, 30, 10); ctx.fill()
    else:
        ctx.new_path(); ctx.arc(0, -55, 92, math.pi * 1.05, math.pi * 1.95)
        ctx.curve_to(70, -110, -70, -110, -88, -75); ctx.close_path(); ctx.set_source_rgba(*hexc(HAIR)); ctx.fill()
    face(ctx, shake * 0.25, -30 + nod * 0.2, 100, mood, look=shake / 40.0)
    ctx.restore()
    ctx.restore()

def motion_marks(ctx, x, y, vertical, a, gt):
    """Garis gerak melengkung di sisi kepala."""
    if a <= 0: return
    ctx.set_source_rgba(*hexc(WHITE, 0.85 * a)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    w = 1 + 0.08 * math.sin(gt * 10)
    for sd in (-1, 1):
        ctx.new_path()
        if vertical:
            ctx.arc(x + sd * 150 * w, y, 60, math.pi * (0.75 if sd < 0 else -0.25), math.pi * (1.25 if sd < 0 else 0.25))
        else:
            ctx.arc(x + sd * 70, y - 175 * w, 50, math.pi * 1.15, math.pi * 1.85)
        ctx.stroke()

def badge(ctx, x, y, r, ok, a, gt):
    """Lingkaran centang (hijau) atau silang (merah)."""
    if a <= 0: return
    p = 1 + 0.05 * math.sin(gt * 5)
    ctx.save(); ctx.translate(x, y); ctx.scale(a * p, a * p)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(GREEN if ok else RED)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(8); ctx.stroke()
    ctx.set_source_rgba(*hexc(WHITE)); ctx.set_line_width(r * 0.22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path()
    if ok:
        ctx.move_to(-r * 0.45, 0); ctx.line_to(-r * 0.1, r * 0.35); ctx.line_to(r * 0.5, -r * 0.35)
    else:
        ctx.move_to(-r * 0.4, -r * 0.4); ctx.line_to(r * 0.4, r * 0.4); ctx.move_to(r * 0.4, -r * 0.4); ctx.line_to(-r * 0.4, r * 0.4)
    ctx.stroke(); ctx.restore()

def flag_bg(ctx, x, y, w, h, a, gt, rot=0.0):
    """Bendera tiga warna putih-hijau-merah (Bulgaria) melambai."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    ctx.set_source_rgba(*hexc("#8A6A4A")); rounded_rect(ctx, -w / 2 - 22, -h / 2 - 10, 14, h * 2, 6); ctx.fill()
    n = 24
    for k, col in enumerate([BG_WHITE, BG_GREEN, BG_RED]):
        ctx.new_path()
        for i in range(n + 1):
            u = i / n; xx = -w / 2 + w * u; yy = -h / 2 + k * h / 3 + 10 * u * math.sin(gt * 4 - u * 5)
            (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
        for i in range(n, -1, -1):
            u = i / n; xx = -w / 2 + w * u; yy = -h / 2 + (k + 1) * h / 3 + 10 * u * math.sin(gt * 4 - u * 5)
            ctx.line_to(xx, yy)
        ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.restore()

def globe_map(ctx, x, y, r, a, gt):
    """Bola dunia sederhana dengan titik penanda Eropa Timur."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#2E86DE")); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(8); ctx.stroke()
    ctx.set_source_rgba(*hexc(GREEN))
    for (bx, by, rx, ry) in [(-0.25, -0.35, 0.35, 0.22), (-0.1, 0.25, 0.22, 0.38), (0.4, -0.2, 0.3, 0.25), (0.45, 0.45, 0.18, 0.14)]:
        ellipse(ctx, bx * r, by * r, rx * r, ry * r); ctx.fill()
    pulse = 1 + 0.25 * math.sin(gt * 6)
    ctx.new_path(); ctx.arc(0.05 * r, -0.3 * r, 22 * pulse, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(RED)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(WHITE)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def pizza(ctx, x, y, r, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CRUST)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, r * 0.82, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CHEESE)); ctx.fill()
    ctx.set_source_rgba(*hexc(RED))
    for k in range(6):
        ang = k * 1.05 + 0.3; rr = r * (0.5 if k % 2 else 0.3)
        ctx.new_path(); ctx.arc(rr * math.cos(ang), rr * math.sin(ang), r * 0.13, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1, 0.5)); ctx.set_line_width(4)
    for k in range(3):
        ang = k * math.pi / 3
        ctx.new_path(); ctx.move_to(-r * 0.82 * math.cos(ang), -r * 0.82 * math.sin(ang)); ctx.line_to(r * 0.82 * math.cos(ang), r * 0.82 * math.sin(ang)); ctx.stroke()
    ctx.restore()

def bubble(ctx, x, y, w, h, a, tail=-1, col=WHITE):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    rounded_rect(ctx, -w / 2, -h / 2, w, h, 36); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.new_path(); ctx.move_to(tail * w * 0.2 - 25, h / 2 - 2); ctx.line_to(tail * w * 0.32, h / 2 + 50); ctx.line_to(tail * w * 0.2 + 25, h / 2 - 2)
    ctx.close_path(); ctx.fill(); ctx.restore()

def nod_amt(gt, speed=7.0, amp=28):
    return amp * math.sin(gt * speed)

def hook_scene(ctx, gt):
    # kepala besar mengangguk + lencana silang merah: "ngangguk = nggak"
    flag_bg(ctx, 860, 450, 200, 130, 1.0, gt, rot=0.05)
    person(ctx, 470, 790, 1.7, gt, 1.0, "happy", CYAN, nod=nod_amt(gt))
    motion_marks(ctx, 470, 720, True, 1.0, gt)
    badge(ctx, 860, 780, 95, False, 1.0, gt)
    pill(ctx, "ANGGUK", 860, 940, 50, YELLOW, 1.0, rot=0.04)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    person(ctx, 470, 830, 1.7, gt, ease_back(prog(t, 0.0, 0.4)), "happy", PINK, shake=40 * math.sin(gt * 7))
    motion_marks(ctx, 470, 760, False, prog(t, 0.3, 0.6), gt)
    badge(ctx, 860, 820, 95, True, ease_back(prog(t, 0.4, 0.8)), gt)
    pill(ctx, "GELENG", 860, 980, 50, YELLOW, ease_back(prog(t, 0.6, 1.0)), rot=-0.04)
    for k in range(5):
        a = prog(t, 0.8 + 0.1 * k, 1.1 + 0.1 * k)
        ang = gt * 1.2 + k * 1.25
        ctx.new_path(); ctx.arc(470 + 300 * math.cos(ang), 760 + 260 * math.sin(ang), 12 * a, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc([YELLOW, GREEN, CYAN][k % 3], 0.8)); ctx.fill()

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.6
    globe_map(ctx, 540, 660 - 60 * ease_in_out(prog(t, b - 0.3, b + 0.3)), 230, ease_back(prog(t, 0.0, 0.5)), gt)
    flag_bg(ctx, 330, 1020, 200, 130, ease_back(prog(t, 0.6, 1.0)) * (1 - prog(t, b - 0.3, b)), gt)
    pill(ctx, "EROPA TIMUR", 740, 1040, 54, YELLOW, ease_back(prog(t, 0.9, 1.3)) * (1 - prog(t, b - 0.3, b)), rot=-0.03)
    # kalimat kedua: tanda kebalikan — dua lencana yang bertukar
    tt = t - b; a = ease_back(prog(tt, 0.0, 0.5))
    if a > 0:
        sw = ease_in_out(prog(tt, 0.8, 1.6))
        x1 = 300 + 480 * sw; x2 = 780 - 480 * sw
        badge(ctx, x1, 1000 - 80 * math.sin(sw * math.pi), 80, True, a, gt)
        badge(ctx, x2, 1000 + 80 * math.sin(sw * math.pi), 80, False, a, gt)

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    # meja restoran
    rounded_rect(ctx, 120, 1000, 840, 40, 16); ctx.set_source_rgba(*hexc("#8A6A4A")); ctx.fill()
    person(ctx, 290, 830, 1.05, gt, ease_back(prog(t, 0.0, 0.4)), "happy", CYAN)
    bubble(ctx, 300, 470, 300, 150, ease_back(prog(t, 0.3, 0.7)), tail=-1)
    pizza(ctx, 270, 470, 55, ease_back(prog(t, 0.5, 0.9)), rot=gt * 0.5)
    label(ctx, "?", 375, 500, 90, PINK, ease_back(prog(t, 0.6, 1.0)))
    tt = t - b
    shk = 40 * math.sin(gt * 8) if tt > 0 else 0
    person(ctx, 790, 820, 1.05, gt, ease_back(prog(t, 0.2, 0.6)), "happy", PURPLE, shake=shk, apron=True, hat=True)
    pill(ctx, "geleng-geleng", 790, 1110, 48, YELLOW, ease_back(prog(tt, 0.1, 0.5)), rot=0.03)

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    rounded_rect(ctx, 120, 1000, 840, 40, 16); ctx.set_source_rgba(*hexc("#8A6A4A")); ctx.fill()
    tt = t - b
    mood = "happy" if tt < 0 else "confused"
    person(ctx, 290, 830, 1.05, gt, 1.0, mood, CYAN)
    person(ctx, 790, 820, 1.05, gt, 1.0, "happy", PURPLE, shake=40 * math.sin(gt * 8) * (1 - prog(t, 0.6, 1.0)), apron=True, hat=True)
    # pizza datang ke meja
    fly = ease_in_out(prog(t, 0.2, 1.1))
    pizza(ctx, 700 - 170 * fly, 620 + 330 * fly, 90, ease_back(prog(t, 0.0, 0.3)), rot=0.2 * math.sin(gt * 2))
    badge(ctx, 540, 470, 75, True, ease_back(prog(t, 0.8, 1.2)), gt)
    if tt > 0:
        for k in range(3):
            label(ctx, "?", 200 + 90 * k, 560 - 25 * k + 8 * math.sin(gt * 4 + k), 80 + 12 * k, [PINK, YELLOW, CYAN][k], ease_back(prog(tt, 0.1 * k, 0.4 + 0.1 * k)))

def s6(ctx, t, gt):
    person(ctx, 540, 900, 1.3, gt, ease_back(prog(t, 0.0, 0.4)), "happy", CYAN)
    bubble(ctx, 330, 520, 300, 150, ease_back(prog(t, 0.3, 0.7)), tail=1, col=GREEN)
    set_font(ctx, 64)
    a1 = ease_back(prog(t, 0.3, 0.7))
    if a1 > 0:
        ctx.save(); ctx.translate(330, 520); ctx.scale(a1, a1); e = ctx.text_extents("\"Da!\"")
        ctx.move_to(-e.x_advance / 2, 22); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text("\"Da!\""); ctx.restore()
    bubble(ctx, 760, 470, 300, 150, ease_back(prog(t, 0.8, 1.2)), tail=-1, col=PINK)
    a2 = ease_back(prog(t, 0.8, 1.2))
    if a2 > 0:
        ctx.save(); ctx.translate(760, 470); ctx.scale(a2, a2); e = ctx.text_extents("\"Ne!\"")
        ctx.move_to(-e.x_advance / 2, 22); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text("\"Ne!\""); ctx.restore()
    pill(ctx, "Da = Ya", 330, 680, 44, WHITE, ease_back(prog(t, 1.2, 1.6)), rot=-0.03)
    pill(ctx, "Ne = Tidak", 770, 640, 44, WHITE, ease_back(prog(t, 1.4, 1.8)), rot=0.03)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Di Bulgaria, ngangguk itu artinya NGGAK! Dan geleng-geleng justru artinya IYA 🤯🇧🇬

Bulgaria adalah negara di Eropa Timur. Di sana, kode kepala untuk "iya" dan "nggak" kebalikan dari kebanyakan negara di dunia: kepala naik-turun berarti "tidak", kepala ke kiri-kanan berarti "ya".

Bayangin kamu nanya "ada pizza?" di restoran, terus pelayannya geleng-geleng. Itu bukan nolak, artinya ADA! 🍕 Nggak heran turis yang baru datang sering salah paham, apalagi pas pesan makanan atau belanja.

💡 Tips: kalau ke sana dan ragu, pakai kata-kata aja. "Da" artinya ya, "Ne" artinya tidak.

👉 Kalau kamu di Bulgaria, kira-kira bakal sering salah paham nggak? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang suka jalan-jalan 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #budaya #bulgaria #faktadunia #traveling"""
