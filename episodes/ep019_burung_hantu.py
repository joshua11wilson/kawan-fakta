"""Episode 019 — Burung hantu nggak bisa melirik: bola matanya tidak bisa bergerak, jadi kepalanya yang berputar.
Sumber: Univ. of Illinois Vet Med Wildlife Blog "Owl Oddities" (2024): mata burung hantu berbentuk tabung, terpasang di
rongga tengkorak, tidak bergerak di rongganya seperti mata manusia; karena itu kepalanya bisa berputar 270 derajat;
"anggapan 360 derajat adalah miskonsepsi umum".
National Geographic "How Owls Twist Their Heads Almost 360 Degrees" (2013): rongga mata tetap sehingga bola mata tidak
bisa berputar; burung hantu bisa memutar leher maksimal 270 derajat tanpa merusak pembuluh darah.
Ask Dr. Universe (Washington State University, 2018): burung hantu tidak bisa banyak menggerakkan bola matanya; sebagian
bisa menoleh 270 derajat.
Klaim dibuat aman: "sampai 270 derajat" (tanpa menyebut arah), "bukan 360, itu mitos".
"""
from kf_lib import *

TITLE = "Burung Apa yang Matanya Nggak Bisa Melirik?"
SLUG = "019-burung-hantu"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Hewan"

LINES = [
 "Burung apa yang matanya, nggak bisa melirik sama sekali?",
 "Jawabannya burung hantu. Bola matanya nggak bisa bergerak di rongganya.",
 "Soalnya, matanya bukan bulat kayak bola, tapi berbentuk tabung, terkunci di tengkoraknya.",
 "Terus, gimana caranya lihat ke samping? Gampang, dia putar kepalanya!",
 "Ternyata, burung hantu bisa menoleh sampai dua ratus tujuh puluh derajat. Bukan tiga ratus enam puluh ya, itu mitos!",
 "Kirim ke teman yang suka burung hantu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [4.2, 4.6, 5.0, 4.6, 5.2, 4.2]

TEXTS = [
 [(0, ["Matanya *nggak* *bisa*", "*melirik!*"])],
 [(0, ["Ini *burung* *hantu!*"]), (0.45, ["Bola matanya", "*nggak* *bergerak*"])],
 [(0, ["Bukan *bulat...*"]), (0.4, ["...tapi *tabung,*", "*terkunci* di tengkorak"])],
 [(0, ["Mau lihat ke *samping?*"]), (0.5, ["*Putar* *kepala!*"])],
 [(0, ["Bisa menoleh", "sampai *270°!*"]), (0.55, ["*360°?* Itu *mitos!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Matanya *nggak* *bisa*", "*melirik!*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta burung!"

OWL = "#A0715A"; OWL_D = "#6E4A39"; OWL_L = "#E8C9A6"; DISC = "#F3E2C7"; BEAK = "#FFB23F"
BRANCH = "#6B4426"; BRANCH_D = "#4A2E18"; IRIS = "#FFC93C"; RED = "#FF4D4D"; SKULL = "#EDE7DA"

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

def branch(ctx, x0, x1, y):
    rounded_rect(ctx, x0, y, x1 - x0, 44, 22); ctx.set_source_rgba(*hexc(BRANCH)); ctx.fill()
    ctx.rectangle(x0 + 20, y + 26, x1 - x0 - 40, 6); ctx.set_source_rgba(*hexc(BRANCH_D)); ctx.fill()
    for lx, s in ((x0 + 40, 1), (x1 - 60, -1)):
        ctx.save(); ctx.translate(lx, y + 4); ctx.rotate(-0.5 * s)
        ellipse(ctx, 0, -26, 18, 34); ctx.set_source_rgba(*hexc(GREEN)); ctx.fill(); ctx.restore()

def owl_eye(ctx, x, y, r, gt, sx=1.0):
    ellipse(ctx, x, y, r * sx, r); ctx.set_source_rgba(*hexc(IRIS)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(r * 0.12); ctx.stroke()
    blink = ((gt + 0.4) % 3.7) < 0.12
    if blink:
        ctx.set_source_rgba(*hexc(OWL_D)); ellipse(ctx, x, y, r * sx * 1.02, r * 1.02); ctx.fill()
        return
    ellipse(ctx, x, y, r * 0.55 * sx, r * 0.55); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()  # pupil selalu di tengah
    ellipse(ctx, x + r * 0.2 * sx, y - r * 0.22, r * 0.17 * sx, r * 0.17); ctx.set_source_rgba(1, 1, 1); ctx.fill()

def owl(ctx, x, y, s, gt, turn=0.0, mood="happy", bob=1.0):
    """Burung hantu, (x, y) = titik kaki di dahan, s = skala (~1 = tinggi 560 px). turn = rotasi kepala (radian)."""
    ctx.save(); ctx.translate(x, y + 4 * bob * math.sin(gt * 2.4)); ctx.scale(s, s)
    # kaki
    ctx.set_source_rgba(*hexc(BEAK))
    for fx in (-50, 50):
        for k in (-1, 0, 1):
            rounded_rect(ctx, fx + k * 16 - 7, -18, 14, 34, 7); ctx.fill()
    # badan
    ellipse(ctx, 0, -170, 165, 185); ctx.set_source_rgba(*hexc(OWL)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(OWL_D)); ctx.set_line_width(8); ctx.stroke()
    ellipse(ctx, 0, -140, 105, 130); ctx.set_source_rgba(*hexc(OWL_L)); ctx.fill()
    ctx.set_source_rgba(*hexc(OWL, 0.8)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for row in range(3):
        for c in range(3 - row % 2):
            vx = (c - (2 - row % 2) / 2) * 50; vy = -200 + row * 55
            ctx.new_path(); ctx.move_to(vx - 14, vy); ctx.line_to(vx, vy + 12); ctx.line_to(vx + 14, vy); ctx.stroke()
    # sayap
    flap = 0.05 * math.sin(gt * 3)
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd * 140, -220); ctx.rotate(sd * (0.18 + flap))
        ellipse(ctx, 0, 70, 52, 120); ctx.set_source_rgba(*hexc(OWL_D)); ctx.fill(); ctx.restore()
    # kepala
    hy = -400; hr = 175
    for sd in (-1, 1):  # jumbai telinga (ikut kepala sedikit)
        ex = sd * 110 * math.cos(turn) if abs(math.cos(turn)) > 0.15 else sd * 20
        ctx.new_path(); ctx.move_to(ex - 40, hy - 120); ctx.line_to(ex + sd * 40, hy - 215); ctx.line_to(ex + 45, hy - 110)
        ctx.close_path(); ctx.set_source_rgba(*hexc(OWL_D)); ctx.fill()
    ctx.new_path(); ctx.arc(0, hy, hr, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(OWL)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(OWL_D)); ctx.set_line_width(8); ctx.stroke()
    c = math.cos(turn); off = math.sin(turn) * hr * 0.55
    if c > -0.01:
        ctx.save(); ctx.new_path(); ctx.arc(0, hy, hr - 4, 0, 2 * math.pi); ctx.clip()
        sx = 0.35 + 0.65 * c
        for sd in (-1, 1):  # piringan wajah
            ellipse(ctx, off + sd * 70 * sx, hy - 5, 88 * sx, 92); ctx.set_source_rgba(*hexc(DISC)); ctx.fill()
        for sd in (-1, 1):
            owl_eye(ctx, off + sd * 70 * sx, hy - 10, 58, gt, sx)
        ctx.new_path(); ctx.move_to(off - 18 * sx, hy + 50); ctx.line_to(off + 18 * sx, hy + 50); ctx.line_to(off, hy + 95)
        ctx.close_path(); ctx.set_source_rgba(*hexc(BEAK)); ctx.fill()
        if mood == "shock":
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(7)
            for sd in (-1, 1):
                ctx.save(); ctx.translate(off + sd * 70 * sx, hy - 30); ctx.scale(sx, 1)
                ctx.new_path(); ctx.arc(0, 0, 92, math.pi * 1.3, math.pi * 1.7); ctx.restore(); ctx.stroke()
        ctx.restore()
    else:  # bagian belakang kepala
        ctx.save(); ctx.new_path(); ctx.arc(0, hy, hr - 4, 0, 2 * math.pi); ctx.clip()
        ctx.set_source_rgba(*hexc(OWL_D, 0.7)); ctx.set_line_width(7)
        for k in range(4):
            yy = hy - 90 + k * 50
            ctx.new_path(); ctx.move_to(-60 + off * 0.3, yy); ctx.curve_to(-20, yy + 20, 20, yy + 20, 60 + off * 0.3, yy); ctx.stroke()
        ctx.restore()
    ctx.restore()

def cross(ctx, x, y, s, a, lw=22):
    if a <= 0: return
    ctx.set_source_rgba(*hexc(RED, a)); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x - s, y - s); ctx.line_to(x + s, y + s); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + s, y - s); ctx.line_to(x - s, y + s); ctx.stroke()

def side_arrow(ctx, x, y, s, d, col, a):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(d, 1)
    ctx.new_path(); ctx.move_to(s, 0); ctx.line_to(0, -s * 0.7); ctx.line_to(0, -s * 0.3); ctx.line_to(-s, -s * 0.3)
    ctx.line_to(-s, s * 0.3); ctx.line_to(0, s * 0.3); ctx.line_to(0, s * 0.7); ctx.close_path()
    ctx.set_source_rgba(*hexc(NAVY1, 0.8 * a)); ctx.set_line_width(8); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def hook_scene(ctx, gt):
    branch(ctx, 140, 940, 1130)
    owl(ctx, 540, 1130, 1.0, gt, turn=0.0, mood="shock")
    # panah lirik kiri-kanan dicoret
    for d, xx in ((-1, 215), (1, 865)):
        side_arrow(ctx, xx + d * 6 * math.sin(gt * 5), 720, 62, d, CYAN, 1.0)
        cross(ctx, xx, 720, 46, 1.0, 16)

def gauge(ctx, x, y, r, deg, a, gt):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY2, 0.9)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r - 18, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.set_line_width(26); ctx.stroke()
    if deg > 0:
        ctx.new_path(); ctx.arc(0, 0, r - 18, -math.pi / 2, -math.pi / 2 + math.radians(deg))
        ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    txt = "%d°" % round(deg); set_font(ctx, r * 0.42); e = ctx.text_extents(txt)
    ctx.move_to(-e.x_advance / 2 - e.x_bearing, r * 0.15); ctx.set_source_rgba(*hexc(WHITE)); ctx.show_text(txt)
    ctx.restore()

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    branch(ctx, 140, 940, 1130)
    owl(ctx, 540, 1130, 1.0, gt, mood="happy")
    pill(ctx, "BURUNG HANTU", 540, 445, 48, YELLOW, ease_back(prog(t, 0.2, 0.6)) * (1 - prog(t, b - 0.2, b)), rot=-0.04)
    a = ease_back(prog(t, b - 0.1, b + 0.4))
    if a > 0:
        # lup / sorotan ke mata + pil "DIAM"
        for sd in (-1, 1):
            ctx.new_path(); ctx.arc(540 + sd * 70, 720, 80 + 8 * math.sin(gt * 6), 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(PINK, a)); ctx.set_line_width(10); ctx.set_dash([20, 12]); ctx.stroke(); ctx.set_dash([])
        pill(ctx, "BOLA MATA DIAM", 540, 445, 48, PINK, a, rot=0.04 * math.sin(gt * 3))
        for d, xx in ((-1, 215), (1, 865)):
            side_arrow(ctx, xx, 720, 56, d, CYAN, a); cross(ctx, xx, 720, 42, a, 14)

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    # kiri: bola mata bulat (kita) ; kanan: mata tabung (burung hantu) di tengkorak
    a1 = ease_back(prog(t, 0.0, 0.5))
    if a1 > 0:
        ctx.save(); ctx.translate(290, 760); ctx.scale(a1, a1)
        ctx.new_path(); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(10); ctx.stroke()
        lx = 40 * math.sin(gt * 2.5)
        ctx.new_path(); ctx.arc(lx, 0, 62, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CYAN)); ctx.fill()
        ctx.new_path(); ctx.arc(lx, 0, 30, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        ctx.restore()
        pill(ctx, "BOLA (KITA)", 290, 1010, 40, CYAN, a1)
        if t > b - 0.1: cross(ctx, 290, 760, 120, prog(t, b - 0.1, b + 0.2) * 0.85, 20)
    a2 = ease_back(prog(t, b - 0.1, b + 0.5))
    if a2 > 0:
        ctx.save(); ctx.translate(790, 760); ctx.scale(a2, a2)
        # tengkorak (siluet sederhana)
        ellipse(ctx, 0, 0, 200, 230); ctx.set_source_rgba(*hexc(SKULL)); ctx.fill()
        # mata tabung: lensa di depan (kiri), tabung melebar ke belakang
        ctx.new_path(); ctx.move_to(-150, -60); ctx.line_to(-30, -60); ctx.curve_to(60, -60, 120, -150, 150, -120)
        ctx.curve_to(185, -60, 185, 60, 150, 120); ctx.curve_to(120, 150, 60, 60, -30, 60); ctx.line_to(-150, 60); ctx.close_path()
        ctx.set_source_rgba(*hexc(IRIS)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(9); ctx.stroke()
        ellipse(ctx, -150, 0, 22, 60); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        # gembok
        lk = 1 + 0.06 * math.sin(gt * 6)
        ctx.save(); ctx.translate(60, 175); ctx.scale(lk, lk)
        ctx.new_path(); ctx.arc(0, -40, 32, math.pi, 0); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(14); ctx.stroke()
        rounded_rect(ctx, -48, -42, 96, 78, 14); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        ctx.new_path(); ctx.arc(0, -10, 10, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        ctx.restore()
        ctx.restore()
        pill(ctx, "TABUNG (BURUNG HANTU)", 760, 1080, 38, YELLOW, a2, rot=0.03 * math.sin(gt * 2))

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    branch(ctx, 140, 940, 1130)
    tw = ease_in_out(prog(t, b - 0.3, b + 0.7))
    turn = tw * math.radians(75) * math.sin(gt * 2.2) if tw > 0 else 0.0
    owl(ctx, 540, 1130, 1.0, gt, turn=turn, mood="happy")
    qa = ease_back(prog(t, 0.2, 0.6)) * (1 - prog(t, b - 0.2, b))
    if qa > 0: label(ctx, "?", 860, 520, 150, CYAN, qa)
    if tw > 0:
        ctx.set_source_rgba(*hexc(YELLOW, tw)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.arc(540, 720, 250, math.pi * 1.15, math.pi * 1.85); ctx.stroke()
        for ang, d in ((math.pi * 1.15, -1), (math.pi * 1.85, 1)):
            px, py = 540 + 250 * math.cos(ang), 720 + 250 * math.sin(ang)
            ctx.new_path(); ctx.arc(px, py, 20, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, tw)); ctx.fill()
        pill(ctx, "PUTAR!", 540, 400, 56, YELLOW, ease_back(tw), rot=0.05 * math.sin(gt * 3))

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 2.6
    branch(ctx, 60, 620, 1130)
    sp = ease_in_out(prog(t, 0.3, b - 0.3))
    deg = 270 * sp
    owl(ctx, 330, 1130, 0.82, gt, turn=math.radians(deg))
    gauge(ctx, 800, 640, 170, deg, ease_back(prog(t, 0.0, 0.4)), gt)
    m = ease_back(prog(t, b - 0.1, b + 0.4))
    if m > 0:
        pill(ctx, "360°", 800, 960, 64, PINK, m)
        cross(ctx, 800, 960, 62, m * 0.8, 9)
        pill(ctx, "MITOS!", 800, 1080, 46, YELLOW, m, rot=0.05 * math.sin(gt * 3))

def s6(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6]

CAPTION = """Burung apa yang matanya nggak bisa melirik sama sekali? Jawabannya: burung hantu! 🦉

Bola mata burung hantu nggak bisa bergerak di rongganya seperti mata kita. Matanya bukan bulat kayak bola, tapi berbentuk tabung dan terkunci di tengkoraknya. 👀

Terus gimana caranya lihat ke samping? Dia memutar kepalanya! Burung hantu bisa menoleh sampai sekitar 270 derajat. 🔄

🧠 Fakta bonus: banyak yang bilang burung hantu bisa memutar kepala 360 derajat. Itu mitos! Batasnya sekitar 270 derajat.

💡 Tips: kalau lihat burung hantu menoleh jauh banget, ingat, itu karena matanya nggak bisa melirik.

👉 Kamu pernah lihat burung hantu langsung nggak? Cerita di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta burung 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktahewan #burunghantu #hewanunik #faktasains"""
