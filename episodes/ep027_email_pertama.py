"""Episode 027 — "Email Pertama": tahun 1971 Ray Tomlinson (BBN, Cambridge, Massachusetts) mengirim email jaringan
pertama lewat ARPANET, ke komputer di ruangan yang sama (keyboard ~10 kaki / ~3 m terpisah). Isinya ia sendiri lupa;
kemungkinan ketikan asal seperti "QWERTYUIOP". Ia juga yang memilih tanda @ untuk memisahkan nama pengguna dan komputer (host).
Sumber:
- Guinness World Records "First email": "In 1971, Ray Tomlinson ... sent the first ever email."; "QWERTYUIOP";
  "decided to use the @ symbol to seperate the recipient's name from their location."
- NPR (7 Mar 2016): "The keyboards were about 10 feet apart."; "The first email is completely forgettable ... And, therefore,
  forgotten."; "ARPANET, the newborn computer network"; @ = user "at" host, "the only preposition on the keyboard".
- Centre for Computing History: "sent from one computer to another computer sitting right beside it"; "something like
  QWERTYUIOP"; "traveled via ARPANET, ... the precursor to the Internet."
- CS Monitor (7 Mar 2016): "between two computers in his office ... using ARPANET".
"""
from kf_lib import *

TITLE = "Email Pertama di Dunia, Isinya Apa?"
SLUG = "027-email-pertama"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "teknologi"

LINES = [
 "Email pertama di dunia, isinya apa coba?",
 "Ternyata, pengirimnya sendiri lupa!",
 "Tahun sembilan belas tujuh puluh satu, insinyur Ray Tomlinson ngetes kirim pesan lewat ARPANET, cikal bakal internet.",
 "Tujuannya? Komputer di ruangan yang sama, cuma sekitar tiga meter!",
 "Isinya kemungkinan cuma ketikan asal, deretan huruf paling atas di keyboard!",
 "Bonusnya, dia juga yang milih tanda et, buat misahin nama pengguna dan komputernya.",
 "Kirim ke teman yang masih rajin email, dan follow ya. Jadi kalau ada yang nanya,",
]
MIN_DUR = [3.4, 3.0, 5.2, 4.2, 4.4, 4.6, 4.4]

TEXTS = [
 [(0, ["Email *pertama*", "di dunia, isinya *apa?*"])],
 [(0, ["Pengirimnya", "sendiri *lupa!*"])],
 [(0, ["Tahun *1971*,", "*Ray* *Tomlinson*"]), (0.5, ["Lewat *ARPANET*,", "cikal bakal *internet*"])],
 [(0, ["Tujuannya komputer", "di *ruangan* *sama!*"]), (0.55, ["Cuma sekitar", "*3* *meter!*"])],
 [(0, ["Isinya mungkin", "cuma ketikan *asal*"]), (0.45, ["*QWERTYUIOP*", "baris atas keyboard"])],
 [(0, ["Dia juga yang", "pilih tanda *@*"]), (0.5, ["Pisahkan *nama*", "& *komputer*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["Email *pertama*", "di dunia, isinya *apa?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman yang suka email!"

ORANGE = "#FF9F1C"; RED = "#FF4D4D"; SKIN = "#FFD3A8"; SKIN_D = "#E8A877"; HAIR = "#3B2A20"
BEIGE = "#E9DFC7"; BEIGE_D = "#B9AC8C"; SCREEN = "#12301F"; PHOS = "#7CFF9B"; PAPER = "#FFFFFF"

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

def face(ctx, x, y, s, mood="happy"):
    ctx.set_source_rgba(*hexc(NAVY1))
    for sd in (-1, 1):
        ctx.new_path(); ctx.arc(x + sd * 0.3 * s, y - 0.1 * s, 0.1 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.3 * s + 0.035 * s, y - 0.14 * s, 0.035 * s, 0, 2 * math.pi)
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

def engineer(ctx, x, y, s, gt, a=1.0, mood="happy", scratch=False):
    """Insinyur kartun generik: kemeja ungu, kacamata."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y + 5 * math.sin(gt * 2.2)); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -85, 40, 170, 170, 60); ctx.set_source_rgba(*hexc(PURPLE)); ctx.fill()
    ctx.new_path(); ctx.move_to(-25, 45); ctx.line_to(0, 90); ctx.line_to(25, 45); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    ctx.new_path(); ctx.arc(0, -40, 90, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -55, 92, math.pi * 1.05, math.pi * 1.95)
    ctx.curve_to(70, -110, -70, -110, -88, -75); ctx.close_path(); ctx.set_source_rgba(*hexc(HAIR)); ctx.fill()
    face(ctx, 0, -30, 100, mood)
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(5)
    for sd in (-1, 1):
        ctx.new_path(); ctx.arc(sd * 30, -42, 24, 0, 2 * math.pi); ctx.stroke()
    ctx.new_path(); ctx.move_to(-6, -42); ctx.line_to(6, -42); ctx.stroke()
    if scratch:
        wob = 10 * math.sin(gt * 12)
        ctx.save(); ctx.translate(95, -95 + wob)
        ctx.new_path(); ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(SKIN_D)); ctx.stroke(); ctx.restore()
        rounded_rect(ctx, 70, -70 + wob, 40, 120, 20); ctx.set_source_rgba(*hexc(PURPLE)); ctx.fill()
    ctx.restore()

def computer(ctx, x, y, s, gt, a=1.0, text="", cursor=True, mood=None, fs=38):
    """Komputer terminal jadul: monitor krem + layar hijau + keyboard."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -150, -150, 300, 240, 26); ctx.set_source_rgba(*hexc(BEIGE)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(6); ctx.stroke()
    rounded_rect(ctx, -120, -122, 240, 170, 16); ctx.set_source_rgba(*hexc(SCREEN)); ctx.fill()
    rounded_rect(ctx, -40, 90, 80, 30, 6); ctx.set_source_rgba(*hexc(BEIGE_D)); ctx.fill()
    rounded_rect(ctx, -170, 120, 340, 60, 14); ctx.set_source_rgba(*hexc(BEIGE)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgba(*hexc(BEIGE_D))
    for r in range(2):
        for k in range(9):
            rounded_rect(ctx, -150 + k * 34, 130 + r * 24, 26, 18, 4); ctx.fill()
    if mood:
        ctx.save(); face(ctx, 0, -40, 110, mood); ctx.restore()
        # recolor not needed: face drawn in navy on green screen looks fine
    if text:
        set_font(ctx, fs); ctx.set_source_rgba(*hexc(PHOS)); ctx.move_to(-105, -20); ctx.show_text(text)
    if cursor and (gt * 2) % 1 < 0.5:
        set_font(ctx, fs); e = ctx.text_extents(text) if text else None
        cx = -105 + (e.x_advance if e else 0) + 4
        ctx.rectangle(cx, -52, 18, 36); ctx.set_source_rgba(*hexc(PHOS)); ctx.fill()
    ctx.restore()

def envelope(ctx, x, y, s, a=1.0, rot=0.0, mark="?", col=YELLOW):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -110, -70, 220, 140, 14); ctx.set_source_rgba(*hexc(PAPER)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.move_to(-108, -66); ctx.line_to(0, 10); ctx.line_to(108, -66); ctx.stroke()
    if mark:
        ctx.new_path(); ctx.arc(70, 40, 34, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        set_font(ctx, 46); e = ctx.text_extents(mark); ctx.move_to(70 - e.x_advance / 2, 56)
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(mark)
    ctx.restore()

def arrow2(ctx, x1, x2, y, a, col=YELLOW):
    """Panah dua arah (pengukur jarak)."""
    if a <= 0: return
    cx = (x1 + x2) / 2; h = (x2 - x1) / 2 * a
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(cx - h, y); ctx.line_to(cx + h, y); ctx.stroke()
    for sd in (-1, 1):
        xe = cx + sd * h
        ctx.new_path(); ctx.move_to(xe + sd * 22, y); ctx.line_to(xe - sd * 8, y - 22); ctx.line_to(xe - sd * 8, y + 22)
        ctx.close_path(); ctx.fill()

def at_sign(ctx, x, y, size, a, col=YELLOW, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    set_font(ctx, size); e = ctx.text_extents("@")
    ctx.move_to(-e.x_advance / 2 - e.x_bearing * 0, size * 0.33); ctx.text_path("@")
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(14); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()

def hook_scene(ctx, gt):
    computer(ctx, 260, 700, 0.95, gt, 1.0, "")
    computer(ctx, 820, 700, 0.95, gt, 1.0, "")
    # amplop terbang bolak-balik di atas kedua komputer
    u = 0.5 + 0.5 * math.sin(gt * 1.6)
    ex = 300 + 480 * u; ey = 430 - 60 * math.sin(u * math.pi)
    envelope(ctx, ex, ey, 0.85, 1.0, rot=0.1 * math.sin(gt * 3))
    for k in range(3):
        label(ctx, "?", [300, 540, 780][k], 1060 + 8 * math.sin(gt * 4 + k), 110, [PINK, CYAN, GREEN][k], 1.0)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    engineer(ctx, 360, 820, 1.25, gt, ease_back(prog(t, 0.0, 0.4)), "confused", scratch=True)
    op = ease_back(prog(t, 0.3, 0.7))
    envelope(ctx, 790, 620, 1.0, op, rot=0.08 * math.sin(gt * 2), mark="?", col=PINK)
    for k in range(3):
        a = ease_back(prog(t, 0.6 + 0.15 * k, 0.9 + 0.15 * k))
        label(ctx, "?", 700 + 90 * k, 480 - 30 * k + 8 * math.sin(gt * 3 + k), 80 + 15 * k, YELLOW, a)
    pill(ctx, "LUPA!", 790, 1100, 66, PINK, ease_back(prog(t, 1.0, 1.4)), rot=-0.05)

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.4
    pill(ctx, "1971", 540, 470, 72, YELLOW, ease_back(prog(t, 0.0, 0.4)), rot=-0.03)
    engineer(ctx, 330, 860, 0.95, gt, ease_back(prog(t, 0.2, 0.6)), "happy")
    computer(ctx, 760, 820, 0.8, gt, ease_back(prog(t, 0.4, 0.8)), "TEST")
    # jaringan ARPANET muncul di kalimat kedua
    tt = t - b
    na = ease_back(prog(tt, 0.0, 0.5))
    if na > 0:
        nodes = [(180, 600), (360, 560), (540, 620), (720, 570), (900, 610)]
        ctx.set_source_rgba(*hexc(CYAN, 0.8 * na)); ctx.set_line_width(8)
        for i in range(len(nodes) - 1):
            ctx.new_path(); ctx.move_to(*nodes[i]); ctx.line_to(*nodes[i + 1]); ctx.stroke()
        for i, (nx, ny) in enumerate(nodes):
            p = 1 + 0.2 * math.sin(gt * 4 + i)
            ctx.new_path(); ctx.arc(nx, ny, 20 * p * na, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(GREEN)); ctx.fill()
        pulse = (gt * 0.6) % 1
        px = 180 + 720 * pulse
        ctx.new_path(); ctx.arc(px, 590 + 20 * math.sin(pulse * 12), 12 * na, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        pill(ctx, "ARPANET", 540, 1120, 58, CYAN, na, rot=0.03)

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    computer(ctx, 250, 760, 0.85, gt, ease_back(prog(t, 0.0, 0.4)), "")
    computer(ctx, 830, 760, 0.85, gt, ease_back(prog(t, 0.2, 0.6)), "")
    fly = ease_in_out(prog(t, 0.6, 1.8))
    if t > 0.5:
        envelope(ctx, 300 + 480 * fly, 520 - 90 * math.sin(fly * math.pi), 0.75, 1.0, rot=0.15 * math.sin(gt * 4))
    a = ease_back(prog(t, b - 0.1, b + 0.4))
    arrow2(ctx, 330, 750, 1020, a)
    pill(ctx, "± 3 METER", 540, 1110, 58, YELLOW, a, rot=-0.03)

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    typed = int(max(0, min(10, (t - b + 0.2) / 0.12))) if t > b - 0.2 else 0
    computer(ctx, 540, 640, 1.2, gt, ease_back(prog(t, 0.0, 0.4)), "QWERTYUIOP"[:typed], fs=26)
    # keyboard besar: baris atas QWERTYUIOP menyala satu-satu
    keys = "QWERTYUIOP"
    ka = ease_back(prog(t, 0.3, 0.7))
    typed = int(max(0, min(10, (t - b + 0.2) / 0.12))) if t > b - 0.2 else 0
    if ka > 0:
        ctx.save(); ctx.translate(540, 1010); ctx.scale(ka, ka)
        rounded_rect(ctx, -450, -70, 900, 150, 24); ctx.set_source_rgba(*hexc(BEIGE)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(6); ctx.stroke()
        for k, ch in enumerate(keys):
            kx = -420 + k * 85; on = k < typed
            dy = 6 if (on and k == typed - 1) else 0
            rounded_rect(ctx, kx, -52 + dy, 72, 72, 12)
            ctx.set_source_rgba(*hexc(YELLOW if on else WHITE)); ctx.fill()
            set_font(ctx, 40); e = ctx.text_extents(ch)
            ctx.move_to(kx + 36 - e.x_advance / 2, -2 + dy); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(ch)
        for k in range(10):
            rounded_rect(ctx, -400 + k * 85, 30, 72, 30, 8); ctx.set_source_rgba(*hexc(BEIGE_D)); ctx.fill()
        ctx.restore()

def s6(ctx, t, gt):
    b = B2 if B2 < 100 else 2.3
    p = 1 + 0.05 * math.sin(gt * 4)
    at_sign(ctx, 540, 700, 360 * p, ease_back(prog(t, 0.0, 0.5)), YELLOW, rot=0.05 * math.sin(gt * 2))
    tt = t - b
    pill(ctx, "nama", 300, 1080, 60, CYAN, ease_back(prog(tt, 0.0, 0.4)), rot=-0.03)
    at_sign(ctx, 540, 1070, 110, ease_back(prog(tt, 0.2, 0.6)), YELLOW)
    pill(ctx, "komputer", 790, 1080, 60, GREEN, ease_back(prog(tt, 0.4, 0.8)), rot=0.03)
    for k in range(6):
        ang = gt * 1.3 + k * 1.05
        ctx.set_source_rgba(*hexc([YELLOW, PINK, CYAN][k % 3], 0.8))
        ctx.new_path(); ctx.arc(540 + 330 * math.cos(ang), 700 + 230 * math.sin(ang), 12, 0, 2 * math.pi); ctx.fill()

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Email pertama di dunia, isinya apa? Jawabannya bikin kaget: pengirimnya sendiri lupa! 📧🤔

Tahun 1971, insinyur Ray Tomlinson ngetes kirim pesan lewat ARPANET, jaringan komputer cikal bakal internet. Tujuannya? Komputer lain di ruangan yang sama, jarak keyboard-nya cuma sekitar 3 meter! 💻➡️💻

Isinya? Tomlinson bilang email pertama itu "sangat mudah dilupakan", makanya dia lupa. Kemungkinan cuma ketikan asal, seperti "QWERTYUIOP", deretan huruf paling atas di keyboard ⌨️

🤯 Fakta bonus: Tomlinson juga yang memilih tanda @ untuk memisahkan nama pengguna dan nama komputernya. Alasannya, tanda itu jarang dipakai dan artinya "at" (di).

👉 Kamu masih sering pakai email atau udah pindah ke chat? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang masih rajin email 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #teknologi #sejarahinternet #email #faktateknologi"""
