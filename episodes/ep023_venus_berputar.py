"""Episode 023 — Venus butuh ±243 hari Bumi untuk sekali berputar pada porosnya, tapi hanya ±225 hari untuk sekali
mengelilingi Matahari. Venus juga berputar terbalik (retrograde), jadi Matahari terbit dari barat.
Sumber:
- NASA Science "Venus: Facts": "your 'day' would be 243 Earth days long – longer even than a Venus year";
  orbit "takes only 225 Earth days"; "Venus spins slowly in the opposite direction from most planets";
  Matahari "would rise in the west and set in the east".
- NASA Space Place "All About Venus": "It takes about 243 Earth days to spin around just once";
  "It takes 225 Earth days for Venus to go all the way around the Sun"; "the Sun rises in the west and sets in the east".
- Britannica "Venus (planet)": rotasi "about 243 Earth days ... with respect to the stars" (retrograde);
  tahun Venus 224,7 hari Bumi; pengamat di permukaan "would see the Sun rise in the west and set in the east".
Klaim dibuat aman: memakai "sekali berputar pada porosnya" (rotasi sideris 243 hari), BUKAN "satu hari matahari"
(sunrise ke sunrise ±117 hari, lebih pendek dari setahun). Angka dibulatkan "sekitar".
"""
from kf_lib import *

TITLE = "Planet yang Berputar Sekali Lebih Lama dari Setahun?"
SLUG = "023-venus-berputar"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "luar angkasa"

LINES = [
 "Ada planet, yang berputar sekali aja, lebih lama dari setahunnya sendiri!",
 "Namanya Venus, tetangga Bumi. Dan muternya, super lambat.",
 "Venus butuh sekitar 243 hari Bumi, buat sekali berputar pada porosnya.",
 "Padahal, buat mengelilingi Matahari, dia cuma butuh 225 hari.",
 "Ternyata, satu putaran Venus, lebih lama dari satu tahunnya!",
 "Bonusnya, Venus berputar terbalik. Di sana, Matahari terbit dari barat!",
 "Kirim ke teman pecinta luar angkasa, dan follow ya. Soalnya, beneran,",
]
MIN_DUR = [4.0, 4.0, 4.6, 4.4, 4.2, 5.0, 4.6]

TEXTS = [
 [(0, ["Berputar sekali", "lebih lama dari *setahun?*"])],
 [(0, ["Namanya *Venus!*"]), (0.5, ["Muternya", "*super* *lambat*"])],
 [(0, ["Sekali *berputar:*", "*±243* hari Bumi"])],
 [(0, ["Keliling *Matahari:*", "cuma *±225* hari"])],
 [(0, ["*243* > *225*"]), (0.45, ["Putarannya lebih lama", "dari *tahunnya!*"])],
 [(0, ["Venus berputar", "*terbalik!*"]), (0.5, ["Matahari terbit", "dari *barat!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["Berputar sekali", "lebih lama dari *setahun?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman suka antariksa!"

VEN = "#F2B45A"; VEN_D = "#D98E3A"; VEN_L = "#FFD98A"; EARTH = "#3E8EDE"; LAND = "#5DBB63"
SUN = "#FFC93C"; SUN_D = "#FF9F1C"; RED = "#FF4D4D"; ROCK = "#C9763A"; ROCK_D = "#9C5426"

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
        if mood == "sleepy":
            ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.new_path(); ctx.arc(x + sd * 0.32 * s, y - 0.12 * s, 0.1 * s, 0.1 * math.pi, 0.9 * math.pi); ctx.stroke()
            continue
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s, y - 0.1 * s, 0.11 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s + 0.04 * s, y - 0.14 * s, 0.04 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1); ctx.fill(); ctx.set_source_rgba(*hexc(NAVY1))
    ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    if mood == "shock":
        ellipse(ctx, x, y + 0.25 * s, 0.12 * s, 0.15 * s); ctx.fill()
    elif mood == "sleepy":
        ellipse(ctx, x, y + 0.22 * s, 0.08 * s, 0.06 * s); ctx.fill()
    else:
        ctx.arc(x, y + 0.08 * s, 0.22 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(PINK, 0.6))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 0.5 * s, y + 0.12 * s, 0.1 * s, 0.06 * s); ctx.fill()

def venus(ctx, x, y, r, gt, a=1.0, mood="happy", spin=0.0):
    """Planet Venus kartun: bola oranye-kuning dengan pita awan yang bergeser (menunjukkan putaran)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    rg = cairo.RadialGradient(0, 0, r * 0.8, 0, 0, r * 1.45)
    rg.add_color_stop_rgba(0, *hexc(VEN_L, 0.35)); rg.add_color_stop_rgba(1, *hexc(VEN_L, 0))
    ctx.set_source(rg); ctx.new_path(); ctx.arc(0, 0, r * 1.45, 0, 2 * math.pi); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(VEN)); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    for k, (yy, hh, col) in enumerate([(-0.62, 0.16, VEN_L), (-0.25, 0.12, VEN_D), (0.38, 0.14, VEN_L), (0.7, 0.12, VEN_D)]):
        off = ((spin * (1 + 0.2 * k)) % 2.0) - 1.0
        for dx in (-2, 0, 2):
            rounded_rect(ctx, (off + dx - 0.7) * r, yy * r, 1.2 * r, hh * r, hh * r / 2)
            ctx.set_source_rgba(*hexc(col, 0.7)); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(VEN_D)); ctx.set_line_width(r * 0.05); ctx.stroke()
    face(ctx, 0, r * 0.05, r * 0.7, mood)
    ctx.restore()

def earth(ctx, x, y, r, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(EARTH)); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.set_source_rgba(*hexc(LAND))
    ellipse(ctx, -0.35 * r, -0.3 * r, 0.4 * r, 0.3 * r); ctx.fill()
    ellipse(ctx, 0.4 * r, 0.35 * r, 0.35 * r, 0.25 * r); ctx.fill()
    ctx.restore()
    face(ctx, 0, r * 0.05, r * 0.7)
    ctx.restore()

def sun(ctx, x, y, r, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.set_source_rgba(*hexc(SUN_D, 0.9))
    for k in range(12):
        ang = k * math.pi / 6 + gt * 0.4
        ctx.save(); ctx.rotate(ang); ctx.new_path()
        ctx.move_to(r * 1.05, -r * 0.14); ctx.line_to(r * 1.45 + 6 * math.sin(gt * 4 + k), 0); ctx.line_to(r * 1.05, r * 0.14)
        ctx.close_path(); ctx.fill(); ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SUN)); ctx.fill()
    face(ctx, 0, r * 0.05, r * 0.6)
    ctx.restore()

def spin_arrow(ctx, x, y, R, gt, a=1.0, col=CYAN, speed=0.6, reverse=False, lw=16):
    """Panah melengkung mengitari planet (menandakan putaran)."""
    if a <= 0: return
    d = -1 if reverse else 1
    base = d * gt * speed
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32)
    ctx.set_source_rgba(*hexc(col, a)); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a0 = base; a1 = base + d * 1.4 * math.pi
    ctx.new_path()
    if d > 0: ctx.arc(0, 0, R, a0, a1)
    else: ctx.arc_negative(0, 0, R, a0, a1)
    ctx.stroke()
    hx = R * math.cos(a1); hy = R * math.sin(a1)
    tang = a1 + d * math.pi / 2
    ctx.restore()
    hy *= 0.32
    ang = math.atan2(math.sin(tang) * 0.32, math.cos(tang))
    ctx.save(); ctx.translate(x + hx, y + hy); ctx.rotate(ang)
    ctx.new_path(); ctx.move_to(30, 0); ctx.line_to(-14, -24); ctx.line_to(-14, 24); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def calendar(ctx, x, y, s, txt, sub, a, gt, col=PINK, ph=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y + 6 * math.sin(gt * 2.5 + ph)); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -110, -100, 220, 210, 24); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    rounded_rect(ctx, -110, -100, 220, 62, 24); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.rectangle(-110, -60, 220, 22); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1))
    for sd in (-1, 1):
        rounded_rect(ctx, sd * 55 - 8, -122, 16, 44, 8); ctx.fill()
    set_font(ctx, 78); e = ctx.text_extents(txt)
    ctx.move_to(-e.x_advance / 2, 50); ctx.show_text(txt)
    set_font(ctx, 30); e = ctx.text_extents(sub)
    ctx.move_to(-e.x_advance / 2, 92); ctx.show_text(sub)
    ctx.restore()

def hook_scene(ctx, gt):
    venus(ctx, 540, 760, 250, gt, mood="happy", spin=gt * 0.25)
    spin_arrow(ctx, 540, 760, 360, gt, 1.0, CYAN, speed=0.5, reverse=True)
    calendar(ctx, 870, 470, 0.8, "1", "TAHUN", 1.0, gt, PINK)
    label(ctx, "?", 190, 520, 180, YELLOW, 1.0)
    label(ctx, "?", 900, 1080, 120, CYAN, 1.0)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    venus(ctx, 620, 760, 230, gt, ease_back(prog(t, 0.0, 0.45)), mood="sleepy" if t > b else "happy", spin=gt * 0.08)
    earth(ctx, 210, 540, 95, gt, ease_back(prog(t, 0.3, 0.7)))
    label(ctx, "BUMI", 210, 700, 44, CYAN, ease_back(prog(t, 0.4, 0.8)))
    label(ctx, "VENUS", 620, 1090, 56, YELLOW, ease_back(prog(t, 0.2, 0.6)))
    a2 = ease_back(prog(t, b, b + 0.4))
    if a2 > 0:
        # siput kecil = lambat
        for k in range(3):
            zx = 860 + 30 * k; zy = 520 - 40 * k - 10 * math.sin(gt * 2 + k)
            label(ctx, "z", zx, zy, 50 + 14 * k, WHITE, a2 * 0.9)
        pill(ctx, "LAMBAT!", 300, 1000, 56, PINK, a2, rot=-0.06 + 0.02 * math.sin(gt * 3))

def counter(t, a, b, n):
    return int(round(n * ease_in_out(prog(t, a, b))))

def s3(ctx, t, gt):
    venus(ctx, 540, 720, 220, gt, ease_back(prog(t, 0.0, 0.4)), mood="sleepy", spin=gt * 0.06)
    spin_arrow(ctx, 540, 720, 320, gt, ease_back(prog(t, 0.3, 0.7)), CYAN, speed=0.25, reverse=True)
    n = counter(t, 0.6, 3.4, 243)
    calendar(ctx, 540, 1090, 0.75, str(n), "HARI BUMI", ease_back(prog(t, 0.4, 0.8)), gt, CYAN)
    # Bumi kecil berputar cepat di pojok, pembanding
    earth(ctx, 180, 460, 60, gt, ease_back(prog(t, 0.8, 1.2)))
    spin_arrow(ctx, 180, 460, 90, gt, ease_back(prog(t, 0.8, 1.2)), GREEN, speed=3.0, lw=8)

def s4(ctx, t, gt):
    cx, cy = 540, 760
    sun(ctx, cx, cy, 100, gt, ease_back(prog(t, 0.0, 0.4)))
    a = ease_back(prog(t, 0.2, 0.6))
    if a > 0:
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.72)
        ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(6); ctx.set_dash([18, 16])
        ctx.new_path(); ctx.arc(0, 0, 380, 0, 2 * math.pi); ctx.stroke(); ctx.set_dash([])
        ctx.restore()
    ang = -math.pi / 2 + 2 * math.pi * ease_in_out(prog(t, 0.5, 3.6))
    vx = cx + 380 * math.cos(ang); vy = cy + 380 * 0.72 * math.sin(ang)
    venus(ctx, vx, vy, 85, gt, a, mood="happy", spin=gt * 0.06)
    n = counter(t, 0.5, 3.6, 225)
    pill(ctx, f"{n} HARI", 540, 1120, 70, YELLOW, ease_back(prog(t, 0.4, 0.8)), rot=-0.03)

def bar(ctx, x, ybase, w, h, col, a, txt, sub):
    if a <= 0: return
    hh = h * a
    rounded_rect(ctx, x - w / 2, ybase - hh, w, hh, 24); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    label(ctx, txt, x, ybase - hh - 30, 76, WHITE, min(1, a * 1.3))
    label(ctx, sub, x, ybase + 64, 44, col, min(1, a * 1.3))

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    yb = 1060
    bar(ctx, 330, yb, 210, 520, CYAN, ease_out(prog(t, 0.1, 1.0)), "243", "PUTAR")
    bar(ctx, 750, yb, 210, 481, PINK, ease_out(prog(t, 0.4, 1.3)), "225", "TAHUN")
    ab = ease_back(prog(t, b, b + 0.4))
    if ab > 0:
        venus(ctx, 540, 400 - 8 * math.sin(gt * 3), 75, gt, ab, mood="shock", spin=gt * 0.1)
        label(ctx, "!", 650, 440, 140, YELLOW, ab)

def s6(ctx, t, gt):
    b = B2 if B2 < 100 else 2.4
    # cakrawala Venus: tanah berbatu oranye
    rise = ease_in_out(prog(t, b - 0.4, b + 1.6))
    sx = 230; sy = 980 - 330 * rise
    a0 = 1 - prog(t, b - 0.3, b)
    if a0 > 0:
        venus(ctx, 540, 720, 210, gt, a0 * ease_back(prog(t, 0.0, 0.4)), mood="happy", spin=-gt * 0.5)
        spin_arrow(ctx, 540, 720, 310, gt, a0, PINK, speed=0.8, reverse=True)
        pill(ctx, "TERBALIK!", 540, 1080, 64, PINK, a0 * ease_back(prog(t, 0.5, 0.9)), rot=0.04)
    a1 = prog(t, b - 0.3, b)
    if a1 > 0:
        ctx.save(); ctx.push_group()
        sun(ctx, sx, sy, 95, gt, 1.0)
        ctx.new_path(); ctx.move_to(0, 960)
        for k in range(12):
            ctx.line_to(k * 100, 960 - 30 * math.sin(k * 1.7))
        ctx.line_to(1080, 960); ctx.line_to(1080, 1180); ctx.line_to(0, 1180); ctx.close_path()
        ctx.set_source_rgba(*hexc(ROCK)); ctx.fill()
        ctx.rectangle(0, 1100, 1080, 80); ctx.set_source_rgba(*hexc(ROCK_D)); ctx.fill()
        # kompas arah
        pill(ctx, "BARAT", 230, 1060, 54, YELLOW, 1.0)
        pill(ctx, "TIMUR", 830, 1060, 54, WHITE, 1.0)
        # panah naik di sisi barat
        ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(400, 900); ctx.line_to(400, 640 - 10 * math.sin(gt * 4)); ctx.stroke()
        ctx.new_path(); ctx.move_to(400, 600 - 10 * math.sin(gt * 4)); ctx.line_to(370, 650); ctx.line_to(430, 650); ctx.close_path(); ctx.fill()
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a1); ctx.restore()

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Ada planet yang berputar sekali aja lebih lama dari setahunnya sendiri! 🪐

Namanya Venus, tetangga Bumi. Venus butuh sekitar 243 hari Bumi untuk sekali berputar pada porosnya, padahal untuk mengelilingi Matahari cuma butuh sekitar 225 hari. Jadi satu putarannya lebih lama dari satu tahunnya! 🔄

🧠 Fakta bonus: Venus berputar terbalik dibanding kebanyakan planet. Kalau kamu berdiri di sana (dan bisa melihat menembus awannya yang tebal), Matahari terbit dari barat dan terbenam di timur! 🌅

💡 Tips: Venus adalah planet paling terang di langit malam setelah Bulan, sering kelihatan dekat cakrawala setelah Matahari terbenam atau sebelum terbit.

👉 Kalau kamu bisa tinggal di Venus, mau lihat matahari terbit dari barat nggak? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta luar angkasa 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #venus #luarangkasa #astronomi"""
