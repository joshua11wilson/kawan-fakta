"""Episode 020 — Arab Saudi: negara seluas >2 juta km² tanpa satu pun sungai permanen.
Sumber:
- WorldAtlas "Are There Any Rivers In Saudi Arabia?": "Saudi Arabia has no permanent rivers within its border";
  wadi = lembah/dasar sungai kering yang berisi air terutama saat musim hujan; luas ±830.000 mil² (≈2,15 juta km²);
  "the country is the largest maker of desalinated water in the world".
- Wikipedia "List of countries and dependencies without rivers": 17 negara tanpa sungai alami permanen, sebagian punya
  aliran musiman seperti wadi; Arab Saudi termasuk (mengutip Oxford Business Group: "The Kingdom has no rivers...").
- Al Jazeera (12 Mar 2026) "How much of the Gulf's water comes from desalination plants?": negara Teluk "deserts with no
  permanent rivers", punya wadi yang berair saat hujan langka; Arab Saudi "produces more desalinated water than any other
  country"; air tanah memenuhi 79% kebutuhan air totalnya.
- Arab News (14 Jun 2026) & Gulf News (Jan 2025): Arab Saudi produsen air desalinasi terbesar di dunia.
Klaim dibuat aman: "lebih dari 2 juta km²", "tanpa sungai permanen", TIDAK mengklaim "negara terbesar tanpa sungai" dan
TIDAK menyebut persentase air minum.
"""
from kf_lib import *

TITLE = "Negara Luas Tanpa Satu Pun Sungai?"
SLUG = "020-negara-tanpa-sungai"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Geografi & negara"

LINES = [
 "Negara mana yang luas banget, tapi nggak punya satu pun sungai?",
 "Jawabannya Arab Saudi. Luasnya lebih dari dua juta kilometer persegi, tanpa sungai permanen.",
 "Yang ada cuma wadi, lembah kering yang baru berair, pas hujan turun.",
 "Terus, airnya dari mana? Dari air tanah, dan air laut yang diolah jadi tawar.",
 "Ternyata, Arab Saudi adalah penghasil air desalinasi, terbesar di dunia!",
 "Kirim ke teman pecinta peta, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [4.6, 5.2, 5.0, 5.0, 4.8, 4.2]

TEXTS = [
 [(0, ["Negara luas,", "tapi *tanpa* *sungai?*"])],
 [(0, ["Ini *Arab* *Saudi!*"]), (0.42, ["Luas *>2* *juta* *km²,*", "*tanpa* sungai permanen"])],
 [(0, ["Cuma ada *wadi*"]), (0.4, ["Lembah *kering,*", "berair saat *hujan*"])],
 [(0, ["Airnya dari *mana?*"]), (0.4, ["*Air* *tanah* &", "*air* *laut* diolah"])],
 [(0, ["Penghasil air", "*desalinasi*", "*terbesar* di *dunia!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Negara luas,", "tapi *tanpa* *sungai?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta peta!"

SAND = "#F2C46D"; SAND_D = "#D9A04A"; SAND_L = "#FFE0A0"; RED = "#FF4D4D"; WATER = "#4DB6F0"
TRUNK = "#8A5A35"; LEAF = "#5DBB63"; SOIL = "#A9713F"; ROCK = "#7A5232"; FACT = "#C9D3E6"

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

def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def cross(ctx, x, y, s, a, lw=22):
    if a <= 0: return
    ctx.set_source_rgba(*hexc(RED, a)); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x - s, y - s); ctx.line_to(x + s, y + s); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + s, y - s); ctx.line_to(x - s, y + s); ctx.stroke()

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

def sun(ctx, x, y, r, gt, mood="happy"):
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.rotate(gt * 0.4)
    ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(10):
        a = k * math.pi / 5; l = r * (1.35 + 0.08 * math.sin(gt * 4 + k))
        ctx.new_path(); ctx.move_to(math.cos(a) * r * 1.15, math.sin(a) * r * 1.15)
        ctx.line_to(math.cos(a) * l, math.sin(a) * l); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FFB23F")); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r * 0.86, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    face(ctx, 0, 0, r, mood)
    ctx.restore()

def dunes(ctx, gt, y0=980):
    # dua lapis bukit pasir, sampai y≈1200
    ctx.new_path(); ctx.move_to(0, y0 - 40)
    ctx.curve_to(220, y0 - 180, 420, y0 - 60, 560, y0 - 90); ctx.curve_to(760, y0 - 130, 900, y0 - 220, 1080, y0 - 120)
    ctx.line_to(1080, 1210); ctx.line_to(0, 1210); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND_D)); ctx.fill()
    ctx.new_path(); ctx.move_to(0, y0 + 40)
    ctx.curve_to(260, y0 - 50, 520, y0 + 60, 700, y0 + 10); ctx.curve_to(860, y0 - 30, 980, y0 - 10, 1080, y0 + 20)
    ctx.line_to(1080, 1210); ctx.line_to(0, 1210); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND)); ctx.fill()
    ctx.set_source_rgba(*hexc(SAND_L, 0.7)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (px, py) in enumerate(((160, y0 + 90), (420, y0 + 130), (760, y0 + 100), (930, y0 + 150))):
        dx = 10 * math.sin(gt * 1.5 + i)
        ctx.new_path(); ctx.move_to(px - 50 + dx, py); ctx.curve_to(px - 20 + dx, py - 14, px + 20 + dx, py - 14, px + 50 + dx, py); ctx.stroke()

def palm(ctx, x, y, s, gt):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sway = 0.05 * math.sin(gt * 1.8)
    ctx.rotate(sway)
    ctx.new_path(); ctx.move_to(-16, 0); ctx.curve_to(-10, -120, 10, -220, 20, -300); ctx.line_to(40, -300)
    ctx.curve_to(30, -220, 18, -120, 16, 0); ctx.close_path(); ctx.set_source_rgba(*hexc(TRUNK)); ctx.fill()
    ctx.set_source_rgba(*hexc(LEAF))
    for k in range(6):
        ang = -math.pi / 2 + (k - 2.5) * 0.5 + 0.06 * math.sin(gt * 2 + k)
        ctx.save(); ctx.translate(30, -300); ctx.rotate(ang)
        ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(60, -30, 130, -10, 170, 40); ctx.curve_to(120, 10, 60, 10, 0, 0)
        ctx.fill(); ctx.restore()
    ctx.set_source_rgba(*hexc("#8A4B2A"))
    for dx, dy in ((14, -285), (40, -282), (27, -270)):
        ctx.new_path(); ctx.arc(dx, dy, 12, 0, 2 * math.pi); ctx.fill()
    ctx.restore()

def river_icon(ctx, x, y, s, a, gt, col=WATER):
    """Ikon sungai: tiga garis gelombang biru."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    ctx.new_path(); ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY2, 0.95)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        yy = k * 40; ph = gt * 4
        ctx.new_path(); ctx.move_to(-70, yy)
        for i in range(1, 15):
            xx = -70 + i * 10; ctx.line_to(xx, yy + 10 * math.sin(xx / 18 + ph))
        ctx.stroke()
    ctx.restore()

def cracks(ctx, x0, x1, y, a):
    ctx.set_source_rgba(*hexc(ROCK, a)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, cx in enumerate(range(int(x0) + 30, int(x1) - 20, 70)):
        sd = 1 if i % 2 else -1
        ctx.new_path(); ctx.move_to(cx, y); ctx.line_to(cx + 14 * sd, y + 18); ctx.line_to(cx + 4 * sd, y + 34); ctx.stroke()

def hook_scene(ctx, gt):
    sun(ctx, 830, 520, 95, gt, mood="shock")
    dunes(ctx, gt)
    palm(ctx, 170, 1060, 0.95, gt)
    # dasar sungai kering
    ctx.new_path(); ctx.move_to(330, 1110); ctx.curve_to(480, 1060, 660, 1160, 860, 1090)
    ctx.set_source_rgba(*hexc(SOIL)); ctx.set_line_width(46); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    river_icon(ctx, 470, 640, 1.0 + 0.03 * math.sin(gt * 3), 1.0, gt)
    cross(ctx, 470, 640, 95, 1.0, 22)

def well(ctx, x, y, s, gt, a):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    # lapisan tanah + air tanah
    rounded_rect(ctx, -200, 0, 400, 260, 30); ctx.set_source_rgba(*hexc(SOIL)); ctx.fill()
    rounded_rect(ctx, -200, 150, 400, 110, 30); ctx.set_source_rgba(*hexc(WATER)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6)
    for k in range(3):
        xx = -150 + k * 120 + 15 * math.sin(gt * 2 + k)
        ctx.new_path(); ctx.move_to(xx, 200); ctx.curve_to(xx + 20, 190, xx + 40, 210, xx + 60, 200); ctx.stroke()
    ctx.new_path(); ctx.move_to(-200, 0); ctx.curve_to(-100, -60, 60, -30, 200, -70); ctx.line_to(200, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND)); ctx.fill()
    # pipa sumur
    ctx.rectangle(-14, -120, 28, 300); ctx.set_source_rgba(*hexc(FACT)); ctx.fill()
    rounded_rect(ctx, -50, -150, 100, 40, 12); ctx.set_source_rgba(*hexc(FACT)); ctx.fill()
    for k in range(3):
        py = 170 - ((gt * 160 + k * 100) % 300)
        ctx.new_path(); ctx.arc(0, py, 9, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WATER)); ctx.fill()
    ctx.restore()

def plant(ctx, x, y, s, gt, a):
    """Laut -> pabrik desalinasi -> tetes air tawar."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    # laut
    ctx.new_path(); ctx.move_to(-210, 120)
    for i in range(0, 15):
        xx = -210 + i * 15; ctx.line_to(xx, 120 + 10 * math.sin(xx / 20 + gt * 3))
    ctx.line_to(0, 260); ctx.line_to(-210, 260); ctx.close_path(); ctx.set_source_rgba(*hexc("#2F7FD1")); ctx.fill()
    # pabrik
    rounded_rect(ctx, -40, -40, 200, 300, 20); ctx.set_source_rgba(*hexc(FACT)); ctx.fill()
    rounded_rect(ctx, 0, -120, 46, 90, 8); ctx.fill()
    for k in range(3):
        py = -140 - ((gt * 50 + k * 40) % 120)
        ctx.new_path(); ctx.arc(23 + 10 * math.sin(gt * 2 + k), py, 16 + k * 3, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    for r in range(2):
        for c in range(2):
            rounded_rect(ctx, -10 + c * 90, 10 + r * 90, 60, 50, 8); ctx.set_source_rgba(*hexc(NAVY2)); ctx.fill()
    # pipa laut -> pabrik
    ctx.set_source_rgba(*hexc(FACT)); ctx.set_line_width(22); ctx.new_path(); ctx.move_to(-120, 170); ctx.line_to(-40, 170); ctx.stroke()
    ctx.restore()

def drop_char(ctx, x, y, r, a, gt, crown=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.move_to(0, -r * 1.6)
    ctx.curve_to(r * 0.6, -r * 0.8, r, -r * 0.3, r, r * 0.15); ctx.arc(0, r * 0.15, r, 0, math.pi)
    ctx.curve_to(-r, -r * 0.3, -r * 0.6, -r * 0.8, 0, -r * 1.6); ctx.close_path()
    ctx.set_source_rgba(*hexc(WATER)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(r * 0.08); ctx.stroke()
    ellipse(ctx, -r * 0.45, -r * 0.35, r * 0.13, r * 0.28); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    face(ctx, 0, r * 0.25, r * 0.8)
    if crown > 0:
        ctx.save(); ctx.translate(0, -r * 1.55); ctx.scale(crown, crown)
        ctx.new_path(); ctx.move_to(-r * 0.6, 0); ctx.line_to(-r * 0.6, -r * 0.55); ctx.line_to(-r * 0.3, -r * 0.25)
        ctx.line_to(0, -r * 0.7); ctx.line_to(r * 0.3, -r * 0.25); ctx.line_to(r * 0.6, -r * 0.55); ctx.line_to(r * 0.6, 0)
        ctx.close_path(); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
    ctx.restore()

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    b = B2 if B2 < 100 else 2.4
    sun(ctx, 860, 470, 70, gt)
    dunes(ctx, gt)
    palm(ctx, 150, 1060, 0.8, gt)
    a1 = ease_back(prog(t, 0.1, 0.5)) * (1 - prog(t, b - 0.2, b))
    pill(ctx, "ARAB SAUDI", 540, 640, 70, YELLOW, a1, rot=-0.04 + 0.02 * math.sin(gt * 3))
    a2 = ease_back(prog(t, b - 0.1, b + 0.4))
    if a2 > 0:
        pill(ctx, ">2 JUTA km²", 540, 520, 60, CYAN, a2, rot=0.03 * math.sin(gt * 2.5))
        river_icon(ctx, 540, 790, 0.95, ease_back(prog(t, b + 0.3, b + 0.7)), gt)
        cross(ctx, 540, 790, 90, prog(t, b + 0.6, b + 0.9), 20)

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    # penampang wadi: lembah berbentuk V lebar di antara tebing pasir
    ctx.new_path(); ctx.move_to(60, 680); ctx.line_to(330, 690); ctx.curve_to(420, 700, 450, 1010, 540, 1010)
    ctx.curve_to(630, 1010, 660, 700, 750, 690); ctx.line_to(1020, 680); ctx.line_to(1020, 1180); ctx.line_to(60, 1180); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND)); ctx.fill()
    ctx.new_path(); ctx.move_to(60, 1180); ctx.line_to(60, 1120); ctx.line_to(1020, 1120); ctx.line_to(1020, 1180); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND_D)); ctx.fill()
    fill = ease_in_out(prog(t, b + 1.2, b + 2.3))
    cracks(ctx, 470, 620, 1000, 1 - fill)
    if fill > 0:
        lvl = 1010 - 170 * fill
        ctx.save(); ctx.new_path(); ctx.move_to(330, 690); ctx.curve_to(420, 700, 450, 1010, 540, 1010)
        ctx.curve_to(630, 1010, 660, 700, 750, 690); ctx.close_path(); ctx.clip()
        ctx.rectangle(300, lvl + 6 * math.sin(gt * 3), 480, 400); ctx.set_source_rgba(*hexc(WATER, 0.95)); ctx.fill()
        ctx.restore()
    # awan + hujan
    ca = ease_back(prog(t, b + 0.7, b + 1.1))
    if ca > 0:
        for cx in (400, 680):
            ctx.save(); ctx.translate(cx + 15 * math.sin(gt * 1.5), 470); ctx.scale(ca, ca)
            for dx, dy, r in ((-60, 10, 55), (0, -20, 70), (60, 10, 55)):
                ctx.new_path(); ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(FACT)); ctx.fill()
            ctx.restore()
        ctx.set_source_rgba(*hexc(WATER, ca)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(10):
            rx = 330 + k * 45; ry = 540 + ((gt * 500 + k * 73) % 300)
            ctx.new_path(); ctx.move_to(rx, ry); ctx.line_to(rx - 8, ry + 30); ctx.stroke()
    else:
        sun(ctx, 860, 480, 70, gt)
    pill(ctx, "WADI", 200, 610, 64, YELLOW, ease_back(prog(t, 0.1, 0.5)), rot=0.04 * math.sin(gt * 2))

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    qa = ease_back(prog(t, 0.1, 0.5)) * (1 - prog(t, b - 0.2, b))
    if qa > 0:
        drop_char(ctx, 540, 800, 120, qa, gt)
        label(ctx, "?", 760, 620, 170, CYAN, qa)
        label(ctx, "?", 320, 660, 120, PINK, qa)
    a1 = ease_back(prog(t, b - 0.1, b + 0.4)); a2 = ease_back(prog(t, b + 0.5, b + 1.0))
    well(ctx, 300, 830, 0.95, gt, a1)
    pill(ctx, "AIR TANAH", 300, 1150, 44, CYAN, a1)
    plant(ctx, 740, 800, 0.95, gt, a2)
    pill(ctx, "AIR LAUT", 720, 1150, 44, CYAN, a2)

def s5(ctx, t, gt):
    # podium juara + tetes air bermahkota + pabrik desalinasi
    pa = ease_back(prog(t, 0.0, 0.4))
    ctx.save(); ctx.translate(540, 1150); ctx.scale(pa, pa)
    rounded_rect(ctx, -170, -230, 340, 230, 18); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    rounded_rect(ctx, -440, -130, 250, 130, 18); ctx.set_source_rgba(*hexc(FACT)); ctx.fill()
    rounded_rect(ctx, 190, -90, 250, 90, 18); ctx.set_source_rgba(*hexc("#E0A36B")); ctx.fill()
    set_font(ctx, 130); e = ctx.text_extents("1")
    ctx.move_to(-e.x_advance / 2, -70); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text("1")
    ctx.restore()
    jump = abs(math.sin(gt * 3)) * 25
    drop_char(ctx, 540, 820 - jump, 115, ease_back(prog(t, 0.2, 0.6)), gt, crown=ease_back(prog(t, 0.8, 1.2)))
    pill(ctx, "#1 DUNIA", 540, 470, 64, PINK, ease_back(prog(t, 1.0, 1.4)), rot=-0.04 + 0.02 * math.sin(gt * 3))
    # konfeti
    ca = prog(t, 1.0, 1.4)
    if ca > 0:
        for k in range(18):
            px = 120 + (k * 53) % 840; py = 420 + ((gt * 160 + k * 97) % 560)
            col = (YELLOW, CYAN, PINK, GREEN)[k % 4]
            ctx.save(); ctx.translate(px, py); ctx.rotate(gt * 3 + k)
            ctx.rectangle(-9, -5, 18, 10); ctx.set_source_rgba(*hexc(col, ca)); ctx.fill(); ctx.restore()

def s6(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6]

CAPTION = """Negara mana yang luas banget, tapi nggak punya satu pun sungai? Jawabannya: Arab Saudi! 🏜️

Luasnya lebih dari 2 juta kilometer persegi, tapi nggak ada satu pun sungai permanen. Yang ada cuma wadi, yaitu lembah kering yang baru berair saat hujan turun. 🌧️

Terus airnya dari mana? Dari air tanah di bawah gurun, dan dari air laut yang diolah jadi air tawar lewat desalinasi. 💧

🧠 Fakta bonus: Arab Saudi adalah penghasil air desalinasi terbesar di dunia! Dan di dunia ada sekitar 17 negara yang nggak punya sungai permanen.

💡 Tips: lain kali minum air, ingat, di beberapa negara air tawar itu harus "dibuat" dari air laut.

👉 Coba tebak, negara mana lagi yang nggak punya sungai? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta peta 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #geografi #arabsaudi #faktadunia #pengetahuanumum"""
