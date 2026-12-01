"""Episode 003 — Bayi punya tulang lebih banyak dari orang dewasa.
Sumber: Cleveland Clinic (8 Feb 2024, "How Many Bones Does a Baby Have?": 275–300 tulang, dewasa 206,
tulang rawan -> osifikasi, tulang kecil menyatu, ubun-ubun menutup dalam 1–2 tahun pertama);
Britannica One Good Fact ("about 300 bones", menyatu jadi 206); Healthline (±300, rawan diganti tulang,
menyatu sampai dewasa awal); KlikDokter (alasan tulang bayi lebih banyak).
"""
from kf_lib import *

TITLE = "Bayi Punya Tulang Lebih Banyak dari Kamu!"
SLUG = "003-tulang-bayi"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tubuh manusia"

LINES = [
 "Bayi punya tulang, lebih banyak dari kamu!",
 "Bayi lahir dengan sekitar tiga ratus tulang, sedangkan orang dewasa, cuma dua ratus enam.",
 "Soalnya, banyak tulang bayi masih berupa tulang rawan, yang lentur.",
 "Seiring tumbuh, tulang rawan mengeras, dan tulang-tulang kecil menyatu, jadi tulang besar.",
 "Contohnya ubun-ubun, celah lembut di kepala bayi, yang menutup dalam satu sampai dua tahun.",
 "Jadi, tulangnya nggak hilang, cuma bergabung!",
 "Kirim ke teman yang punya adik bayi, dan follow ya. Karena ternyata,",
]
MIN_DUR = [3.2, 4.8, 4.0, 4.6, 5.0, 3.6, 4.6]

TEXTS = [
 [(0, ["Bayi punya tulang", "*lebih* *banyak* dari kamu!"])],
 [(0, ["Bayi: *±300* tulang"]), (0.55, ["Orang dewasa:", "cuma *206* tulang"])],
 [(0, ["Banyak tulang bayi masih", "*tulang* *rawan*"]), (0.55, ["yang *lentur*"])],
 [(0, ["Tulang rawan *mengeras*"]), (0.45, ["Tulang kecil *menyatu*", "jadi *tulang* *besar*"])],
 [(0, ["Contoh: *ubun-ubun*", "celah di kepala bayi"]), (0.55, ["*Menutup* dalam", "*1–2* *tahun*"])],
 [(0, ["Tulangnya *nggak* *hilang,*", "cuma *bergabung!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["Karena *ternyata...*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke yang punya bayi!"

SKIN = "#FFC9A3"; SKIN_D = "#E59B72"; BONE = "#FFF4DC"; BONE_D = "#C9B48A"; CART = "#7FD8F0"; HAIR = "#5A3A22"

# ---------- gambar ----------
def bone(ctx, x, y, length, rot, a=1.0, col=BONE, edge=BONE_D, wob=0.0, th=1.0):
    """Tulang kartun: batang + dua bonggol di tiap ujung. wob = lengkungan (tulang rawan)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    h = length / 2; r = length * 0.13 * th; bw = length * 0.09 * th
    def shape():
        ctx.new_path()
        ctx.move_to(-h, -bw); ctx.curve_to(-h / 3, -bw + wob, h / 3, -bw + wob, h, -bw)
        ctx.line_to(h, bw); ctx.curve_to(h / 3, bw + wob, -h / 3, bw + wob, -h, bw); ctx.close_path()
        for sx in (-h, h):
            for sy in (-r * 0.75, r * 0.75):
                ctx.new_sub_path(); ctx.arc(sx, sy, r, 0, 2 * math.pi)
    ctx.push_group()
    shape(); ctx.set_source_rgba(*hexc(edge)); ctx.set_line_width(max(4, length * 0.04)); ctx.stroke()
    shape(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

def eyes_mouth(ctx, mood, a=1.0):
    ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "happy":
        ctx.set_line_width(0.07)
        for ex in (-0.32, 0.32):
            ctx.arc(ex, 0.0, 0.1, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
        ctx.arc(0, 0.2, 0.16, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    else:
        for ex in (-0.32, 0.32):
            ctx.set_source_rgba(1, 1, 1, a); ctx.arc(ex, 0, 0.13, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.arc(ex, 0.02, 0.07, 0, 2 * math.pi); ctx.fill()
        ctx.arc(0, 0.32, 0.09, 0, 2 * math.pi); ctx.fill()
    for ex in (-0.48, 0.48):
        ctx.arc(ex, 0.2, 0.08, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.5 * a); ctx.fill()

def baby(ctx, cx, cy, s, gt, mood="happy", a=1.0):
    ctx.save(); ctx.translate(cx, cy + 6 * math.sin(gt * 4)); ctx.scale(s, s)
    # badan (baju bayi)
    rounded_rect(ctx, -0.6, 0.75, 1.2, 1.0, 0.45); ctx.set_source_rgba(*hexc(CYAN, a)); ctx.fill()
    ctx.arc(0, 1.15, 0.12, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    # tangan melambai
    for sgn in (-1, 1):
        ctx.save(); ctx.translate(sgn * 0.6, 0.95); ctx.rotate(sgn * (-0.9 + 0.25 * math.sin(gt * 6 + sgn)))
        ctx.arc(0, -0.3, 0.17, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill()
        ctx.restore()
    # kepala
    ctx.arc(0, 0, 0.85, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKIN_D, a)); ctx.set_line_width(0.04); ctx.stroke()
    for sgn in (-1, 1):
        ctx.arc(sgn * 0.85, 0.05, 0.16, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill()
    # jambul
    ctx.set_source_rgba(*hexc(HAIR, a)); ctx.set_line_width(0.07)
    ctx.move_to(0, -0.82); ctx.curve_to(0.05, -1.1, 0.3, -1.1, 0.25, -0.92); ctx.stroke()
    ctx.save(); ctx.translate(0, 0.05); eyes_mouth(ctx, mood, a); ctx.restore()
    ctx.restore()

def adult(ctx, cx, cy, s, gt, mood="happy", a=1.0):
    ctx.save(); ctx.translate(cx, cy + 4 * math.sin(gt * 3 + 1)); ctx.scale(s, s)
    rounded_rect(ctx, -0.7, 0.7, 1.4, 2.0, 0.5); ctx.set_source_rgba(*hexc(PURPLE, a)); ctx.fill()
    for sgn in (-1, 1):
        rounded_rect(ctx, sgn * 0.7 - 0.17 + sgn * 0.05, 0.85, 0.34, 1.2, 0.17); ctx.set_source_rgba(*hexc(PURPLE, a)); ctx.fill()
        ctx.arc(sgn * 0.75, 2.1, 0.17, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill()
    ctx.arc(0, 0, 0.7, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill()
    ctx.arc(0, -0.12, 0.74, math.pi * 1.02, math.pi * 1.98); ctx.close_path(); ctx.set_source_rgba(*hexc(HAIR, a)); ctx.fill()
    ctx.save(); ctx.translate(0, 0.08); ctx.scale(0.85, 0.85); eyes_mouth(ctx, mood, a); ctx.restore()
    ctx.restore()

def label(ctx, txt, x, y, size, col, a):
    if a <= 0: return
    set_font(ctx, size); e = ctx.text_extents(txt)
    ctx.move_to(x - e.x_advance / 2, y); ctx.text_path(txt)
    ctx.set_source_rgba(*hexc(NAVY1, 0.9 * a)); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def sparkle(ctx, x, y, r, a, col=YELLOW):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, -r); ctx.curve_to(0, 0, 0, 0, r, 0); ctx.curve_to(0, 0, 0, 0, 0, r)
    ctx.curve_to(0, 0, 0, 0, -r, 0); ctx.curve_to(0, 0, 0, 0, 0, -r); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def confetti(ctx, gt, a, seed=4, y0=420, h=700):
    if a <= 0: return
    random.seed(seed)
    for i in range(24):
        ph = (gt * 0.5 + random.random()) % 1
        ctx.arc(random.random() * (W - 150) + 40, y0 + ph * h, 7, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(random.choice([YELLOW, CYAN, PINK, GREEN]), (1 - ph) * a)); ctx.fill()

def floating_bones(ctx, cx, cy, gt, n, rad, a, size=46, seed=7):
    random.seed(seed)
    for k in range(n):
        ang = k * 2 * math.pi / n + gt * 0.5
        rr = rad + 18 * math.sin(gt * 2 + k)
        bone(ctx, cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.8, size, ang + gt + random.random() * 3, a)

def skull_top(ctx, cx, cy, s, gap, gt, a=1.0):
    """Kepala bayi dari atas: 4 lempeng tulang + celah ubun-ubun (gap 1 = terbuka, 0 = menutup)."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.save(); ctx.scale(0.85, 1.0); ctx.arc(0, 0, 1.08, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill()
    g = 0.02 + 0.07 * gap
    for sx in (-1, 1):
        for sy in (-1, 1):
            ctx.save()
            ctx.translate(sx * g, sy * g * 1.4)
            ctx.save(); ctx.scale(0.85, 1.0); ctx.arc(0, 0, 0.98, 0, 2 * math.pi); ctx.restore()
            ctx.clip()
            ctx.rectangle(0 if sx > 0 else -2, 0 if sy > 0 else -2, 2, 2); ctx.clip()
            # potong sudut tengah (ubun-ubun berbentuk belah ketupat)
            d = 0.06 + 0.34 * gap
            ctx.move_to(0, sy * d * 1.3); ctx.line_to(sx * d, 0); ctx.line_to(sx * 3, 0); ctx.line_to(sx * 3, sy * 3)
            ctx.line_to(0, sy * 3); ctx.close_path()
            ctx.set_source_rgba(*hexc(BONE, a)); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc(BONE_D, a)); ctx.set_line_width(0.025); ctx.stroke()
            ctx.restore()
    if gap > 0.05:
        d = 0.06 + 0.34 * gap
        ctx.move_to(0, -d * 1.3); ctx.line_to(d, 0); ctx.line_to(0, d * 1.3); ctx.line_to(-d, 0); ctx.close_path()
        ctx.set_source_rgba(1, 0.6, 0.7, (0.5 + 0.2 * math.sin(gt * 5)) * a); ctx.fill()
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, a, col=WHITE):
    if a <= 0: return
    ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(col, a))
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x1, y1); ctx.line_to(x1 - 34 * math.cos(ang - 0.5), y1 - 34 * math.sin(ang - 0.5))
    ctx.move_to(x1, y1); ctx.line_to(x1 - 34 * math.cos(ang + 0.5), y1 - 34 * math.sin(ang + 0.5)); ctx.stroke()

# ---------- adegan ----------
def s1(ctx, t, gt):
    # hook: visual penuh sejak t=0 (tanpa pop-in)
    floating_bones(ctx, 300, 760, gt, 10, 250, 0.95, 48)
    baby(ctx, 300, 720, 150, gt, "happy")
    adult(ctx, 790, 620, 140, gt, "shock")
    label(ctx, "?", 930, 470 + 12 * math.sin(gt * 5), 120, YELLOW, 1)
    label(ctx, "!", 660, 480 + 12 * math.sin(gt * 5 + 1), 110, PINK, 1)

def s2(ctx, t, gt):
    floating_bones(ctx, 300, 720, gt, 10, 230, 0.9, 40)
    baby(ctx, 300, 690, 135, gt, "happy")
    n1 = int(300 * ease_out(prog(t, 0.2, 1.4)))
    label(ctx, f"±{n1}", 300, 1080, 110, YELLOW, prog(t, 0.1, 0.4))
    ra = prog(t, B2 - 0.2, B2 + 0.2)
    adult(ctx, 790, 600, 130, gt, "shock" if ra > 0.5 else "happy", a=0.35 + 0.65 * ra)
    n2 = int(206 * ease_out(prog(t, B2, B2 + 1.0)))
    label(ctx, f"{n2}", 790, 1080, 110, CYAN, ra)
    if ra > 0:
        ctx.save(); ctx.translate(W / 2 - 20, 1045); ctx.scale(ease_back(ra), ease_back(ra))
        label(ctx, ">", 0, 0, 100, WHITE, 1); ctx.restore()

def s3(ctx, t, gt):
    a = ease_back(prog(t, 0, 0.5))
    lent = prog(t, B2 - 0.2, B2 + 0.3)
    wob = 60 * lent * math.sin(gt * 5)
    ctx.save(); ctx.translate(W / 2 - 40, 740); ctx.scale(a, a)
    bone(ctx, 0, 0, 560, -0.15, 1, col=CART, edge="#3FA7C4", wob=wob)
    ctx.restore()
    label(ctx, "tulang rawan", W / 2 - 40, 520, 64, CYAN, prog(t, 0.4, 0.8))
    if lent > 0:
        for k, sgn in enumerate((-1, 1)):
            arrow(ctx, W / 2 - 40 + sgn * 120, 960, W / 2 - 40 + sgn * 120, 960 + 70 * math.sin(gt * 5) * sgn * 0.0 + 0.1, 0)
        label(ctx, "lentur ~", W / 2 - 40, 1030, 58, YELLOW, lent)

def s4(ctx, t, gt):
    # tulang rawan (biru) mengeras jadi tulang (krem), lalu dua tulang kecil menyatu
    harden = prog(t, 0.3, 1.2)
    merge = ease_in_out(prog(t, B2 + 0.1, B2 + 1.3))
    gap = 170 * (1 - merge)
    L1 = 300 + 140 * merge
    def mix(c1, c2, f):
        a = hexc(c1); b = hexc(c2)
        return "#%02X%02X%02X" % tuple(int(255 * (a[i] + (b[i] - a[i]) * f)) for i in range(3))
    col = mix(CART, BONE, harden); edge = mix("#3FA7C4", BONE_D, harden)
    if merge < 0.98:
        bone(ctx, W / 2 - 40 - 150 - gap, 740, 280, 0, 1, col, edge)
        bone(ctx, W / 2 - 40 + 150 + gap, 740, 280, 0, 1, col, edge)
        if merge > 0.6:
            bone(ctx, W / 2 - 40, 740, L1 + 160, 0, (merge - 0.6) / 0.4, col, edge, th=0.85)
    else:
        bone(ctx, W / 2 - 40, 740, 600 + 10 * math.sin(gt * 4), 0, 1, col, edge, th=0.85)
    if merge > 0.9:
        for k in range(5):
            ph = (gt * 0.8 + k * 0.2) % 1
            sparkle(ctx, W / 2 - 40 + (k - 2) * 120, 600 - 40 * ph, 26, (1 - ph) * prog(t, B2 + 1.2, B2 + 1.5))
    label(ctx, "mengeras", W / 2 - 40, 540, 60, YELLOW, prog(t, 0.6, 1.0) * (1 - prog(t, B2 - 0.2, B2)))
    label(ctx, "menyatu!", W / 2 - 40, 540, 66, GREEN, prog(t, B2 + 1.1, B2 + 1.4))
    if merge < 0.9 and t > B2:
        arrow(ctx, 160, 940, 330, 940, prog(t, B2, B2 + 0.3), YELLOW)
        arrow(ctx, 760, 940, 590, 940, prog(t, B2, B2 + 0.3), YELLOW)

def s5(ctx, t, gt):
    a = ease_back(prog(t, 0, 0.5))
    close = ease_in_out(prog(t, B2 + 0.2, B2 + 2.0))
    skull_top(ctx, 400, 760, 300 * a + 1, 1 - close, gt)
    la = prog(t, 0.6, 1.0)
    if la > 0 and close < 0.6:
        arrow(ctx, 820, 600, 470, 740, la * (1 - close / 0.6), YELLOW)
        label(ctx, "ubun-ubun", 840, 560, 54, YELLOW, la * (1 - close / 0.6))
    # kalender 1–2 tahun
    ca = ease_back(prog(t, B2, B2 + 0.4))
    if ca > 0:
        ctx.save(); ctx.translate(850, 900); ctx.scale(ca, ca)
        rounded_rect(ctx, -110, -100, 220, 200, 26); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
        rounded_rect(ctx, -110, -100, 220, 60, 26); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
        ctx.rectangle(-110, -60, 220, 20); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
        set_font(ctx, 64); txt = "1–2"; e = ctx.text_extents(txt)
        ctx.move_to(-e.x_advance / 2, 38); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
        set_font(ctx, 30); txt = "tahun"; e = ctx.text_extents(txt)
        ctx.move_to(-e.x_advance / 2, 82); ctx.show_text(txt)
        ctx.restore()
    if close > 0.95:
        sparkle(ctx, 400, 760, 40 + 6 * math.sin(gt * 8), 1, GREEN)

def s6(ctx, t, gt):
    # banyak tulang kecil berkumpul jadi satu tulang besar
    g = ease_in_out(prog(t, 0.3, 1.8))
    random.seed(11)
    for k in range(8):
        ang = k * 2 * math.pi / 8
        sx = W / 2 - 40 + 360 * math.cos(ang); sy = 760 + 300 * math.sin(ang)
        x = sx + (W / 2 - 40 - sx) * g; y = sy + (760 - sy) * g
        bone(ctx, x, y, 120, ang + gt * 0.8 * (1 - g), 1 - prog(g, 0.75, 1.0))
    ba = prog(t, 1.4, 1.9)
    if ba > 0:
        ctx.save(); ctx.translate(W / 2 - 40, 760); ctx.scale(0.6 + 0.4 * ease_back(ba), 0.6 + 0.4 * ease_back(ba))
        bone(ctx, 0, 0, 520, -0.12 + 0.05 * math.sin(gt * 3), ba)
        ctx.restore()
    for k in range(6):
        ph = (gt * 0.7 + k / 6) % 1
        sparkle(ctx, 200 + (k * 137) % 640, 1000 - 400 * ph, 22, (1 - ph) * ba, [YELLOW, CYAN, PINK][k % 3])
    label(ctx, "+  +  +  =", W / 2 - 40, 520, 60, WHITE, prog(t, 0.2, 0.5) * (1 - ba))

def s7(ctx, t, gt):
    # kembali mirip frame pembuka (loop)
    floating_bones(ctx, 300, 760, gt, 10, 250, 0.95, 48)
    baby(ctx, 300, 720, 150, gt, "happy")
    adult(ctx, 790, 620, 140, gt, "happy" if t < B2 else "shock")
    confetti(ctx, gt, prog(t, 0.2, 0.7) * (1 - prog(t, B2, B2 + 0.4)), y0=420, h=650)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Bayi punya tulang lebih banyak dari kamu! 👶🦴

Bayi lahir dengan sekitar 300 tulang (sumber medis menyebut 275–300), sedangkan orang dewasa cuma punya 206. Ke mana sisanya?

Banyak tulang bayi masih berupa tulang rawan yang lentur. Seiring tumbuh, tulang rawan itu mengeras (osifikasi) dan tulang-tulang kecil menyatu jadi tulang yang lebih besar. Jadi tulangnya nggak hilang, cuma bergabung! 🤯

🧠 Contohnya ubun-ubun: celah lembut di antara tulang tengkorak bayi, yang biasanya menutup dalam 1–2 tahun pertama. Proses penyatuan tulang ini terus berjalan sampai setelah pubertas.

👉 Kamu baru tahu atau udah tahu dari dulu? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang punya adik bayi 👶

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #tubuhmanusia #tulang #bayi #faktatubuh"""
