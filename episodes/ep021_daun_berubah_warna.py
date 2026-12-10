"""Episode 021 — Warna kuning/oranye daun musim gugur sudah ada di daun sejak awal, tertutup hijau klorofil.
Sumber:
- Britannica "Why Do Leaves Change Colour in the Fall?": klorofil terurai sehingga "reveal other leaf pigments that were
  masked by the green, such as yellow and orange carotenoids"; penguraian klorofil disertai penumpukan antosianin.
- UW–Madison Extension "Leaf Color Change in Autumn": "Carotenoids are present in leaves throughout the growing season";
  "The shortening days and cooler temperatures of autumn signal plants to begin a process" (pembongkaran klorofil);
  antosianin "made by plants midway through the autumn disassembly process"; nutrien dipindah ke batang & akar.
- USDA "Why Do Leaves Change Color in the Fall?": karotenoid "a natural component of healthy leaves during the growing
  season"; "Autumn's shorter days and colder temperatures"; antosianin "develop in late summer and fall".
- Harvard Forest "The Process of Leaf Color Change": "active synthesis of anthocyanin pigments just before the leaves fall";
  sebagian karotenoid tetap tertinggal setelah klorofil hilang; pohon menyerap kembali nitrogen.
Klaim dibuat aman: merah "baru dibuat menjelang gugur" (tidak mengklaim semua pohon); tidak menyebut angka.
"""
from kf_lib import *

TITLE = "Warna Kuning Daun Ternyata Sudah Ada dari Awal?"
SLUG = "021-daun-berubah-warna"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tumbuhan"

LINES = [
 "Daun kuning di musim gugur, warnanya sebenarnya datang dari mana?",
 "Ternyata, warna kuning dan oranye itu, udah ada di daun sejak awal!",
 "Selama musim panas, warna hijau klorofil, menutupi warna itu.",
 "Pas hari makin pendek dan dingin, klorofil mulai terurai, dan hijaunya memudar.",
 "Hijau hilang, dan kuning oranye pun, akhirnya kelihatan!",
 "Kalau merah? Justru baru dibuat, menjelang daun gugur.",
 "Kirim ke teman pecinta alam, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [4.2, 4.6, 4.4, 5.2, 4.2, 4.0, 4.4]

TEXTS = [
 [(0, ["Daun kuning,", "warnanya *dari* *mana?*"])],
 [(0, ["Kuning & oranye", "*udah* *ada* *sejak* *awal!*"])],
 [(0, ["Ditutupi", "*hijau* *klorofil*"])],
 [(0, ["Hari *pendek* &", "makin *dingin*"]), (0.45, ["Klorofil *terurai,*", "hijau *memudar*"])],
 [(0, ["Kuning & oranye", "akhirnya *kelihatan!*"])],
 [(0, ["Kalau *merah?*"]), (0.4, ["*Baru* *dibuat*", "menjelang *gugur*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Daun kuning,", "warnanya *dari* *mana?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta alam!"

LEAF_G = "#4CAF50"; LEAF_GD = "#2E7D32"; LEAF_Y = "#FFC93C"; LEAF_O = "#FF8A3D"; LEAF_R = "#E53950"
TRUNK = "#8A5A35"; FACT = "#C9D3E6"

# ---------- gambar ----------
def mix(c1, c2, f):
    a = hexc(c1); b = hexc(c2)
    return tuple(a[i] + (b[i] - a[i]) * f for i in range(3))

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

def face(ctx, x, y, s, mood="happy"):
    ctx.set_source_rgba(*hexc(NAVY1))
    for sd in (-1, 1):
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s, y - 0.1 * s, 0.11 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s + 0.04 * s, y - 0.14 * s, 0.04 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1); ctx.fill(); ctx.set_source_rgba(*hexc(NAVY1))
    ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    if mood == "shock":
        ellipse(ctx, x, y + 0.25 * s, 0.12 * s, 0.15 * s); ctx.fill()
    elif mood == "sleepy":
        ctx.move_to(x - 0.15 * s, y + 0.25 * s); ctx.line_to(x + 0.15 * s, y + 0.25 * s); ctx.stroke()
    else:
        ctx.arc(x, y + 0.08 * s, 0.22 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(PINK, 0.6))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 0.5 * s, y + 0.12 * s, 0.1 * s, 0.06 * s); ctx.fill()

def leaf_path(ctx, s):
    ctx.new_path(); ctx.move_to(0, -s)
    ctx.curve_to(0.75 * s, -0.7 * s, 0.8 * s, 0.35 * s, 0, 0.85 * s)
    ctx.curve_to(-0.8 * s, 0.35 * s, -0.75 * s, -0.7 * s, 0, -s); ctx.close_path()

def veins(ctx, s, col_alpha=0.35):
    ctx.set_source_rgba(0, 0, 0, col_alpha * 0.5); ctx.set_line_width(0.03 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -0.85 * s); ctx.line_to(0, 0.8 * s); ctx.stroke()
    for k in range(3):
        yy = -0.45 * s + k * 0.35 * s
        for sd in (-1, 1):
            ctx.new_path(); ctx.move_to(0, yy + 0.12 * s); ctx.line_to(sd * 0.38 * s, yy - 0.08 * s); ctx.stroke()

def leaf(ctx, x, y, s, gt, green=1.0, base="yellow", mood="happy", a=1.0, rot=0.0, dots=False, face_on=True):
    """Daun berwajah. green=1 → tertutup hijau penuh; green=0 → warna dasar (kuning/oranye/merah) terlihat."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    # tangkai
    ctx.set_source_rgba(*hexc(TRUNK)); ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, 0.8 * s); ctx.curve_to(0.05 * s, 1.0 * s, -0.05 * s, 1.1 * s, 0.06 * s, 1.22 * s); ctx.stroke()
    # warna dasar
    leaf_path(ctx, s)
    if base == "red":
        ctx.set_source_rgba(*hexc(LEAF_R))
    else:
        g = cairo.LinearGradient(0, -s, 0, s); g.add_color_stop_rgb(0, *hexc(LEAF_Y)[:3]); g.add_color_stop_rgb(1, *hexc(LEAF_O)[:3])
        ctx.set_source(g)
    ctx.fill_preserve(); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s); ctx.stroke()
    # bintik pigmen kuning/oranye (karotenoid)
    if dots:
        for k in range(14):
            px = (math.sin(k * 2.3) * 0.42) * s; py = (-0.6 + (k * 0.37) % 1.3) * s
            ctx.new_path(); ctx.arc(px, py, 0.05 * s * (1 + 0.15 * math.sin(gt * 4 + k)), 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(LEAF_O if k % 2 else "#FFF176")); ctx.fill()
    # lapisan hijau klorofil
    if green > 0:
        leaf_path(ctx, s); ctx.set_source_rgba(*hexc(LEAF_G, green)); ctx.fill()
    veins(ctx, s)
    leaf_path(ctx, s); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s); ctx.stroke()
    if face_on:
        face(ctx, 0, 0.05 * s, 0.45 * s, mood)
    ctx.restore()

def falling(ctx, gt, cols, a=1.0, n=7, y0=380, y1=1180):
    for k in range(n):
        px = 90 + (k * 151) % 820 + 40 * math.sin(gt * 1.6 + k)
        py = y0 + ((gt * 110 + k * 137) % (y1 - y0))
        col = cols[k % len(cols)]
        ctx.save(); ctx.translate(px, py); ctx.rotate(math.sin(gt * 2 + k) * 0.8); ctx.scale(a, a)
        leaf_path(ctx, 28); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        ctx.restore()

def sparkle(ctx, x, y, r, a, col=YELLOW):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.move_to(0, -r)
    for k in range(4):
        ang = k * math.pi / 2
        ctx.line_to(math.cos(ang + math.pi / 4) * r * 0.25, math.sin(ang + math.pi / 4) * r * 0.25 - 0)
        ctx.line_to(math.cos(ang + math.pi / 2) * r, math.sin(ang + math.pi / 2) * r)
    ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()

def sun(ctx, x, y, r, gt, col=YELLOW):
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.rotate(gt * 0.4)
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(10):
        a = k * math.pi / 5; l = r * (1.35 + 0.08 * math.sin(gt * 4 + k))
        ctx.new_path(); ctx.move_to(math.cos(a) * r * 1.15, math.sin(a) * r * 1.15); ctx.line_to(math.cos(a) * l, math.sin(a) * l); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    face(ctx, 0, 0, r)
    ctx.restore()

def thermo(ctx, x, y, s, level, a):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -26, -200, 52, 230, 26); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.new_path(); ctx.arc(0, 40, 48, 0, 2 * math.pi); ctx.fill()
    col = mix(PINK, CYAN, 1 - level)
    ctx.set_source_rgb(*col)
    ctx.new_path(); ctx.arc(0, 40, 36, 0, 2 * math.pi); ctx.fill()
    h = 40 + 170 * level
    rounded_rect(ctx, -14, 30 - h, 28, h, 14); ctx.fill()
    ctx.restore()

def hook_scene(ctx, gt):
    falling(ctx, gt, (LEAF_Y, LEAF_O, LEAF_R))
    leaf(ctx, 540, 760, 300, gt, green=0.0, mood="shock", rot=0.06 * math.sin(gt * 2))
    label(ctx, "?", 860, 560, 170, CYAN, 1.0)
    label(ctx, "?", 220, 620, 120, PINK, 1.0)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    # daun hijau; kaca pembesar memperlihatkan kuning/oranye di dalamnya
    rot = 0.05 * math.sin(gt * 2)
    leaf(ctx, 540, 760, 300, gt, green=1.0, mood="happy", rot=rot, face_on=True)
    ma = ease_back(prog(t, 0.6, 1.1))
    if ma > 0:
        mx = 540 + 110 * math.sin(gt * 1.2); my = 700 + 50 * math.cos(gt * 1.5)
        ctx.save(); ctx.new_path(); ctx.arc(mx, my, 135 * ma, 0, 2 * math.pi); ctx.clip()
        leaf(ctx, 540, 760, 300, gt, green=0.0, rot=rot, dots=True, face_on=False)
        ctx.restore()
        ctx.save(); ctx.translate(mx, my); ctx.scale(ma, ma)
        ctx.new_path(); ctx.arc(0, 0, 135, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(FACT)); ctx.set_line_width(22); ctx.stroke()
        ctx.set_line_width(34); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(100, 100); ctx.line_to(200, 200); ctx.set_source_rgba(*hexc(TRUNK)); ctx.stroke()
        ctx.restore()
    pill(ctx, "KAROTENOID", 540, 420, 58, YELLOW, ease_back(prog(t, 1.4, 1.8)), rot=-0.03 + 0.02 * math.sin(gt * 3))

def s3(ctx, t, gt):
    # musim panas: matahari, daun hijau; selimut hijau menutup bintik kuning
    sun(ctx, 790, 480, 66, gt)
    cover = ease_in_out(prog(t, 0.6, 1.8))
    leaf(ctx, 520, 800, 290, gt, green=cover, rot=0.05 * math.sin(gt * 2), dots=True)
    pill(ctx, "KLOROFIL", 520, 1150, 54, GREEN, ease_back(prog(t, 1.4, 1.8)), rot=0.03 * math.sin(gt * 2.5))

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.4
    # matahari turun, termometer turun, daun memudar dari hijau ke kuning
    sy = 460 + 160 * ease_in_out(prog(t, 0.2, 2.0))
    sun(ctx, 800, sy, 60 - 12 * prog(t, 0.2, 2.0), gt, col="#FFC94A")
    thermo(ctx, 190, 820, 1.0, 1 - 0.8 * ease_in_out(prog(t, 0.4, 2.0)), ease_back(prog(t, 0.1, 0.5)))
    fade = 1 - ease_in_out(prog(t, b + 0.2, b + 2.4))
    mood = "sleepy" if fade > 0.3 else "happy"
    leaf(ctx, 580, 800, 280, gt, green=fade, mood=mood, rot=0.05 * math.sin(gt * 2))
    for k in range(6):
        rot = gt * 0.8 + k
        px = 330 + (k * 137) % 600; py = 420 + ((gt * 90 + k * 120) % 700)
        sa = prog(t, 0.8, 1.3)
        if sa > 0:
            ctx.save(); ctx.translate(px, py); ctx.scale(sa, sa); snowflake(ctx, 0, 0, 22, rot); ctx.restore()

def s5(ctx, t, gt):
    # pohon berdaun kuning-oranye + daun karakter gembira + kilau
    ctx.set_source_rgba(*hexc(TRUNK)); rounded_rect(ctx, 830, 800, 70, 380, 20); ctx.fill()
    for k, (dx, dy, r) in enumerate(((865, 720, 140), (770, 760, 95), (930, 780, 90), (840, 610, 105), (900, 640, 95))):
        ctx.new_path(); ctx.arc(dx + 6 * math.sin(gt * 2 + k), dy, r, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc((LEAF_O, LEAF_Y, LEAF_Y, LEAF_O, LEAF_Y)[k])); ctx.fill()
    jump = abs(math.sin(gt * 3)) * 25
    leaf(ctx, 380, 820 - jump, 260, gt, green=0.0, mood="happy", rot=0.08 * math.sin(gt * 2))
    for k in range(5):
        sparkle(ctx, 180 + k * 160, 470 + 60 * math.sin(k * 1.7), 34, ease_back(prog(t, 0.3 + k * 0.12, 0.6 + k * 0.12)) * (0.8 + 0.2 * math.sin(gt * 5 + k)))
    pill(ctx, "TERNYATA!", 380, 1140, 56, PINK, ease_back(prog(t, 0.6, 1.0)), rot=-0.04 + 0.02 * math.sin(gt * 3))

def s6(ctx, t, gt):
    b = B2 if B2 < 100 else 1.6
    leaf(ctx, 300, 820, 200, gt, green=0.0, mood="happy", rot=-0.1 + 0.05 * math.sin(gt * 2))
    qa = 1 - prog(t, b - 0.2, b)
    label(ctx, "?", 760, 760, 200, LEAF_R, ease_back(prog(t, 0.1, 0.5)) * qa)
    ra = ease_back(prog(t, b, b + 0.5))
    leaf(ctx, 760, 800, 230, gt, green=0.0, base="red", mood="happy", rot=0.1 + 0.05 * math.sin(gt * 2.4), a=ra)
    for k in range(4):
        ang = k * math.pi / 2 + gt
        sparkle(ctx, 760 + math.cos(ang) * 260, 760 + math.sin(ang) * 260, 30, ra)
    pill(ctx, "BARU!", 760, 470, 60, LEAF_R, ease_back(prog(t, b + 0.4, b + 0.8)), rot=0.04 * math.sin(gt * 3), fg=WHITE)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Daun kuning di musim gugur, warnanya sebenarnya datang dari mana? 🍂

Ternyata warna kuning dan oranye itu udah ada di daun sejak awal! Namanya karotenoid. Selama musim panas, warnanya ketutupan hijau klorofil yang jauh lebih banyak. 🌿

Pas hari makin pendek dan suhu makin dingin, klorofil mulai terurai dan hijaunya memudar. Akhirnya kuning dan oranye yang tadinya "ngumpet" pun kelihatan! 🍁

🧠 Fakta bonus: warna merah beda cerita. Pigmen merah (antosianin) justru baru dibuat menjelang daun gugur.

💡 Tips: sebelum daun gugur, pohon menarik kembali nutrisi dari daunnya, lalu menyimpannya di batang dan akar untuk tahun depan.

👉 Kamu lebih suka daun kuning, oranye, atau merah? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta alam 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #tumbuhan #musimgugur #daun"""
