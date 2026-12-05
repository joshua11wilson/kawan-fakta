"""Episode 011 — Kenapa kilat kelihatan duluan, baru guntur terdengar.
Sumber: UCAR SciEd "Thunder and Lightning" (petir & guntur terjadi kira-kira bersamaan, kilat terlihat duluan karena
cahaya jauh lebih cepat dari suara; satu sambaran memanaskan udara sampai ±30.000 °C; guntur = suara udara yang
mengembang sangat cepat); NWS weather.gov "Lightning Science: Thunder" (udara di kanal petir bisa mencapai 50.000 °F,
5 kali lebih panas dari permukaan Matahari; pemanasan cepat → udara mengembang lalu menyusut → gelombang suara =
guntur; hitung detik antara kilat & guntur lalu bagi 5 = jarak dalam mil; guntur terdengar hingga ±10 mil; bila
mendengar guntur, kemungkinan sudah dalam jangkauan sambaran); NOAA JetStream "Determining distance to
thunderstorm" (suara ±1 mil per 5 detik = 1 km per 3 detik; guntur akibat pemuaian cepat udara super panas;
bila terdengar guntur, petir bisa menyambar lokasimu); NOAA NESDIS "How far away is lightning?" (±5 detik per mil).
"""
from kf_lib import *

TITLE = "Kenapa Kilat Duluan, Baru Guntur Terdengar?"
SLUG = "011-petir-guntur"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Bumi & cuaca"

LINES = [
 "Kenapa kilat kelihatan duluan, baru gunturnya kedengeran?",
 "Padahal, kilat dan guntur sebenarnya terjadi hampir bersamaan!",
 "Kilat memanaskan udara sampai sekitar tiga puluh ribu derajat, lima kali panasnya permukaan Matahari.",
 "Udaranya langsung mengembang super cepat, dan meledak jadi suara. Itulah guntur!",
 "Tapi, cahaya jauh lebih cepat dari suara. Suara butuh sekitar tiga detik, untuk menempuh satu kilometer.",
 "Jadi, hitung detiknya, lalu bagi tiga. Hasilnya, jarak petir dalam kilometer!",
 "Kirim ke temanmu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.4, 3.8, 5.0, 4.4, 5.2, 4.4, 3.8]

TEXTS = [
 [(0, ["Kenapa *kilat* duluan,", "baru *guntur?*"])],
 [(0, ["Kilat & guntur terjadi", "*hampir* *bersamaan!*"])],
 [(0, ["Udara dipanaskan", "sampai *±30.000°C*"]), (0.55, ["*5x* lebih panas dari", "permukaan *Matahari!*"])],
 [(0, ["Udara *mengembang*", "super cepat"]), (0.5, ["*BOOM!* Itulah", "*guntur!*"])],
 [(0, ["Cahaya jauh *lebih* *cepat*", "dari suara"]), (0.45, ["Suara: *±3* *detik*", "per *1* *km*"])],
 [(0, ["Hitung *detiknya*,", "lalu *bagi* *3*"]), (0.5, ["= jarak petir", "dalam *km!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Jadi, kenapa *kilat*", "duluan, baru *guntur?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman yang takut petir!"

CLOUD = "#AEB8D6"; CLOUD_D = "#7C88AE"; SUN = "#FFB347"; SKIN = "#FFCF9E"; SOUND = PINK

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

def face(ctx, x, y, s, gt, mood="happy"):
    blink = (gt % 3.3) < 0.12
    for ex in (-0.28, 0.28):
        if blink:
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s)
            ctx.move_to(x + (ex - 0.08) * s, y); ctx.line_to(x + (ex + 0.08) * s, y); ctx.stroke()
        else:
            r = 0.09 if mood != "shock" else 0.075
            ctx.arc(x + ex * s, y, r * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ctx.arc(x + (ex + 0.03) * s, y - 0.03 * s, 0.03 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "shock":
        ctx.save(); ctx.translate(x, y + 0.27 * s); ctx.scale(1, 1.3); ctx.arc(0, 0, 0.08 * s, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    else:
        ctx.arc(x, y + 0.14 * s, 0.13 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.45, 0.45):
        ctx.arc(x + ex * s, y + 0.16 * s, 0.07 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55); ctx.fill()

def cloud(ctx, x, y, s, gt, mood="happy", a=1.0):
    """Awan mendung kartun. (x,y)=pusat, s=lebar kira-kira."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s / 400, s / 400)
    ctx.push_group()
    blobs = [(-130, 30, 90), (-60, -40, 110), (50, -60, 120), (140, 10, 95), (0, 40, 120)]
    for (bx, by, br) in blobs:
        ctx.arc(bx, by + 14, br, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CLOUD_D)); ctx.fill()
    for (bx, by, br) in blobs:
        ctx.arc(bx, by, br, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CLOUD)); ctx.fill()
    ctx.arc(-70, -70, 34, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    face(ctx, 0, 10, 160, gt, mood)
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()

BOLT = [(0, 0), (-40, 120), (20, 130), (-50, 280), (10, 290), (-60, 440)]

def bolt(ctx, x, y, sc, a, glow=1.0, width=26):
    if a <= 0: return
    pts = [(x + px * sc, y + py * sc) for (px, py) in BOLT]
    for lw, col, al in ((width * 3.2, YELLOW, 0.18 * glow), (width * 1.9, YELLOW, 0.35 * glow), (width, WHITE, 1.0)):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_source_rgba(*hexc(col, al * a)); ctx.set_line_width(lw * sc)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def flash_on(gt, period=1.6):
    u = gt % period
    return 1.0 if u < 0.18 or 0.28 < u < 0.4 else 0.25

def waves(ctx, x, y, gt, n=3, rmax=260, col=SOUND, a=1.0, speed=0.7, ang0=-0.6, ang1=0.6):
    for k in range(n):
        u = (gt * speed + k / n) % 1
        r = 40 + u * rmax
        ctx.arc(x, y, r, ang0, ang1)
        ctx.set_source_rgba(*hexc(col, a * (1 - u))); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def kid(ctx, x, y, s, gt, mood="happy", cover=0.0):
    """Anak kartun (kepala + badan). cover>0 = tangan menutup telinga."""
    ctx.save(); ctx.translate(x, y)
    rounded_rect(ctx, -0.55 * s, 0.75 * s, 1.1 * s, 0.9 * s, 0.35 * s); ctx.set_source_rgba(*hexc(CYAN)); ctx.fill()
    ctx.arc(0, 0, 0.8 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
    ctx.arc(0, -0.15 * s, 0.82 * s, math.pi * 1.05, math.pi * 1.95); ctx.close_path()
    ctx.set_source_rgba(*hexc("#3B2A20")); ctx.fill()
    for ex in (-0.8, 0.8):
        ctx.arc(ex * s, 0.05 * s, 0.17 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
    face(ctx, 0, 0.1 * s, 0.9 * s, gt, mood)
    if cover > 0:
        for ex in (-1, 1):
            ctx.arc(ex * 0.82 * s, (0.05 + 0.6 * (1 - cover)) * s, 0.24 * s, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc(NAVY1, 0.4)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def rain(ctx, gt, x0, x1, y0, y1, n=12, a=0.6):
    for k in range(n):
        u = (gt * 1.2 + k * 0.37) % 1
        x = x0 + (x1 - x0) * ((k * 0.61) % 1) - u * 30
        y = y0 + (y1 - y0) * u
        ctx.move_to(x, y); ctx.line_to(x - 12, y + 40)
        ctx.set_source_rgba(*hexc(CYAN, a * (1 - u * 0.5))); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def sun(ctx, x, y, r, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    for k in range(10):
        ang = k * math.pi / 5 + gt * 0.6
        ctx.move_to(math.cos(ang) * r * 1.15, math.sin(ang) * r * 1.15)
        ctx.line_to(math.cos(ang) * r * 1.45, math.sin(ang) * r * 1.45)
        ctx.set_source_rgba(*hexc(SUN)); ctx.set_line_width(r * 0.14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SUN)); ctx.fill()
    face(ctx, 0, 0, r * 1.1, gt, "happy")
    ctx.restore()

def thermo(ctx, x, top, bottom, level, gt):
    w = 70
    rounded_rect(ctx, x - w / 2, top, w, bottom - top, w / 2); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.arc(x, bottom, 70, 0, 2 * math.pi); ctx.fill()
    h = (bottom - top - 40) * level
    rounded_rect(ctx, x - 20, bottom - h, 40, h + 10, 20); ctx.set_source_rgba(*hexc("#FF5A5F")); ctx.fill()
    ctx.arc(x, bottom, 52, 0, 2 * math.pi); ctx.fill()
    for k in range(6):
        yy = top + 50 + k * (bottom - top - 100) / 5
        ctx.move_to(x + w / 2 - 4, yy); ctx.line_to(x + w / 2 + 22, yy)
        ctx.set_source_rgba(*hexc(NAVY2)); ctx.set_line_width(5); ctx.stroke()

def hook_scene(ctx, gt, extra=1.0):
    fl = flash_on(gt)
    if fl > 0.9:
        ctx.rectangle(0, 330, W, 900); ctx.set_source_rgba(1, 1, 0.8, 0.07); ctx.fill()
    rain(ctx, gt, 120, 820, 640, 1180, 12, 0.45)
    bolt(ctx, 330, 650, 1.0, 1.0, glow=fl)
    cloud(ctx, 330 + 8 * math.sin(gt * 1.3), 560, 420, gt, "happy")
    # anak di kanan bawah mendengar
    kid(ctx, 700, 960 + 6 * math.sin(gt * 2), 120, gt, "shock")
    waves(ctx, 640, 960, gt, 3, 200, SOUND, 0.9, 0.6, math.pi * 0.8, math.pi * 1.2)
    label(ctx, "?", 800, 640 + 12 * math.sin(gt * 5), 120, YELLOW, extra)
    label(ctx, "?", 610, 700 + 12 * math.sin(gt * 5 + 1.5), 90, PINK, extra)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    fl = flash_on(gt, 1.4)
    cloud(ctx, W / 2 - 40, 540, 460, gt, "happy")
    bolt(ctx, W / 2 - 40, 640, 0.72, 1.0, glow=fl)
    # kilat & BOOM muncul bersamaan
    a = ease_back(prog(t, 0.3, 0.7))
    pill(ctx, "KILAT", 210, 860, 50, YELLOW, a, rot=-0.06)
    pill(ctx, "BOOM!", 720, 860, 56, PINK, a, rot=0.06 + 0.03 * math.sin(gt * 6))
    waves(ctx, W / 2 - 60, 1000, gt, 3, 300, SOUND, 0.6, 0.8, -math.pi, 0)
    # jam: waktu sama
    ca = ease_back(prog(t, 0.8, 1.2))
    if ca > 0:
        ctx.save(); ctx.translate(W / 2 - 40, 1110); ctx.scale(ca, ca)
        ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(8)
        ctx.move_to(0, 0); ctx.line_to(0, -48); ctx.stroke()
        ang = gt * 3
        ctx.move_to(0, 0); ctx.line_to(36 * math.sin(ang), -36 * math.cos(ang)); ctx.stroke()
        ctx.restore()

def s3(ctx, t, gt):
    fl = flash_on(gt, 1.2)
    bolt(ctx, 300, 430, 1.55, 1.0, glow=fl, width=30)
    lvl = ease_in_out(prog(t, 0.3, 2.2))
    thermo(ctx, 650, 460, 980, lvl, gt)
    deg = int(30000 * lvl / 1000) * 1000
    pill(ctx, f"{deg:,}°C".replace(",", "."), 650, 410, 50, "#FF5A5F", 1.0, fg=WHITE)
    # matahari kecil + x5
    a2 = ease_back(prog(t, B2 - 0.2, B2 + 0.3)) if B2 < 100 else 0
    sun(ctx, 830, 1110, 60, gt, a2)
    pill(ctx, "x5", 680, 1130, 60, YELLOW, a2, rot=-0.08 + 0.03 * math.sin(gt * 4))
    for k in range(5):
        u = (gt * 0.6 + k / 5) % 1
        ctx.arc(300 + 70 * math.sin(k * 2.1 + gt), 1050 - u * 500, 10, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(SUN, 0.8 * (1 - u))); ctx.fill()

def s4(ctx, t, gt):
    cx, cy = W / 2 - 40, 800
    fl = flash_on(gt, 1.3)
    # partikel udara terdorong keluar
    burst = ease_out(prog(t, 0.2, 1.4))
    rng = random.Random(11)
    for k in range(26):
        ang = rng.uniform(0, 2 * math.pi); d0 = rng.uniform(40, 120)
        d = d0 + burst * rng.uniform(180, 300) + 10 * math.sin(gt * 4 + k)
        x = cx + math.cos(ang) * d; y = cy + math.sin(ang) * d * 0.9
        ctx.arc(x, y, 18, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CYAN, 0.85)); ctx.fill()
        ctx.move_to(x - math.cos(ang) * 40, y - math.sin(ang) * 36); ctx.line_to(x - math.cos(ang) * 22, y - math.sin(ang) * 20)
        ctx.set_source_rgba(1, 1, 1, 0.6 * burst); ctx.set_line_width(5); ctx.stroke()
    bolt(ctx, cx + 30, 480, 1.4, 1.0, glow=fl, width=26)
    # gelombang suara (guntur)
    a2 = prog(t, B2 - 0.2, B2 + 0.2) if B2 < 100 else 0
    if a2 > 0:
        for k in range(3):
            u = (gt * 0.7 + k / 3) % 1
            ctx.arc(cx, cy, 120 + u * 330, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(SOUND, a2 * (1 - u))); ctx.set_line_width(14); ctx.stroke()
    pill(ctx, "BOOM!", cx, 1150, 80, PINK, ease_back(a2), rot=-0.05 + 0.04 * math.sin(gt * 7))
    pill(ctx, "MENGEMBANG", 720, 450, 40, CYAN, ease_back(prog(t, 0.5, 0.9)), rot=0.05)

def s5(ctx, t, gt):
    # balapan: cahaya vs suara
    x0, x1 = 120, 860
    cloud(ctx, 190, 500, 260, gt, "happy")
    bolt(ctx, 190, 560, 0.55, 1.0, glow=flash_on(gt, 1.2), width=26)
    kid(ctx, 800, 520, 70, gt, "happy")
    for (ly, col, name) in ((760, YELLOW, "CAHAYA"), (980, SOUND, "SUARA")):
        ctx.move_to(x0, ly + 50); ctx.line_to(x1, ly + 50)
        ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(6); ctx.set_dash([18, 14]); ctx.stroke(); ctx.set_dash([])
        label(ctx, name, x0 + 110, ly + 115, 42, col, 1)
    # cahaya: langsung sampai, berkedip di garis finis
    u = (t * 2.5) % 1
    lx = x0 + (x1 - x0) * min(1, u * 4)
    ctx.move_to(x0, 760); ctx.line_to(lx, 760)
    ctx.set_source_rgba(*hexc(YELLOW, 0.9)); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    lightning(ctx, lx - 10, 715, 40, 1.0)
    # suara: merayap pelan
    sp = ease_in_out(prog(t, 0.3, 4.6))
    sx = x0 + 40 + (x1 - x0 - 120) * sp
    waves(ctx, sx - 40, 980, gt, 3, 70, SOUND, 1.0, 1.2, -0.7, 0.7)
    ctx.arc(sx - 40, 980, 18, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SOUND)); ctx.fill()
    a2 = ease_back(prog(t, B2 - 0.2, B2 + 0.3)) if B2 < 100 else 0
    pill(ctx, "1 km = ±3 detik", W / 2 - 40, 1185, 46, PINK, a2, rot=-0.03)
    pill(ctx, "KILAT!", 700, 680, 36, YELLOW, ease_back(prog(t, 0.2, 0.5)))

def s6(ctx, t, gt):
    # stopwatch menghitung 1..6 lalu 6 : 3 = 2 km
    cx, cy = 300, 760
    n = min(6, int(t / 0.42) + 1)
    pulse = 1 + 0.06 * max(0, 1 - ((t / 0.42) % 1) * 4) if n < 6 else 1
    ctx.save(); ctx.translate(cx, cy); ctx.scale(pulse, pulse)
    rounded_rect(ctx, -30, -235, 60, 50, 12); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.arc(0, 0, 190, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.arc(0, 0, 160, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY2)); ctx.fill()
    ctx.arc(0, 0, 160, -math.pi / 2, -math.pi / 2 + 2 * math.pi * n / 6)
    ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(18); ctx.stroke()
    ctx.restore()
    label(ctx, str(n), cx, cy + 60, 170, YELLOW, 1)
    label(ctx, "detik", cx, cy + 260, 50, WHITE, 1)
    a2 = ease_back(prog(t, B2 - 0.3, B2 + 0.2)) if B2 < 100 else 0
    pill(ctx, "6 : 3", 690, 730, 64, WHITE, ease_back(prog(t, 1.6, 2.0)), rot=0.04)
    pill(ctx, "= 2 km", 690, 875, 70, YELLOW, a2, rot=-0.05 + 0.03 * math.sin(gt * 4))
    cloud(ctx, 720, 440, 220, gt, "happy")
    bolt(ctx, 720, 495, 0.35, 1.0, glow=flash_on(gt, 1.5), width=26)
    kid(ctx, 700, 1065 + 5 * math.sin(gt * 2), 80, gt, "happy")

def s7(ctx, t, gt):
    hook_scene(ctx, gt, extra=prog(t, B2, B2 + 0.3) if B2 < 100 else 0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Kenapa kilat kelihatan DULUAN, baru gunturnya kedengeran? ⚡

Padahal kilat dan guntur sebenarnya terjadi hampir bersamaan! 😮

Satu sambaran petir bisa memanaskan udara di sekitarnya sampai sekitar 30.000°C, kira-kira 5 kali lebih panas dari permukaan Matahari. Udara itu langsung mengembang super cepat dan menghasilkan gelombang suara: itulah guntur! 💥

Tapi cahaya jauh lebih cepat dari suara. Cahaya kilat sampai ke mata kita hampir seketika, sedangkan suara guntur butuh sekitar 3 detik untuk menempuh 1 km. 🏃

🧠 Trik: hitung detik antara kilat dan guntur, lalu bagi 3. Hasilnya = perkiraan jarak petir dalam kilometer!

💡 Tips: kalau kamu sudah bisa mendengar guntur, petir sudah cukup dekat untuk menyambar. Segera masuk ke dalam gedung ya!

👉 Kamu pernah ngitung jarak petir? Berapa detik paling dekat yang pernah kamu hitung? Tulis di komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang takut petir 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #petir #cuaca #fisika"""
