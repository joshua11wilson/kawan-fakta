"""Episode 018 — Bambu bisa tumbuh puluhan cm sehari, dan bambu itu rumput, bukan pohon.
Sumber: Britannica "bamboo" (subfamili Bambusoideae, rumput mirip pohon dari famili Poaceae; beberapa spesies tumbuh
hingga 30 cm per hari; batang dari 10–15 cm pada spesies terkecil hingga >40 m pada yang terbesar);
Discover Wildlife "It can grow a mighty 91cm a day" (dalam kondisi optimal beberapa spesies tumbuh 91 cm sehari;
sel-sel cepat mengembang menyerap air dan memanjang sehingga ruas terbentuk cepat; Dendrocalamus giganteus hingga 30 m).
Klaim di video dibuat aman: "puluhan senti sehari" (≥30 cm, didukung kedua sumber) dan "puluhan meter" (30–40 m).
Padi (Oryza) juga anggota famili Poaceae (rumput-rumputan).
"""
from kf_lib import *

TITLE = "Tanaman Apa yang Tumbuh Puluhan Senti Sehari?"
SLUG = "018-bambu"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tumbuhan"

LINES = [
 "Tanaman apa yang bisa tumbuh puluhan senti, cuma dalam sehari?",
 "Jawabannya bambu. Dan kejutannya, bambu itu bukan pohon, tapi rumput!",
 "Iya, bambu satu keluarga sama rumput di halaman rumahmu, dan juga padi.",
 "Rahasianya, sel-sel di batangnya cepat menyerap air, lalu memanjang, ruas demi ruas.",
 "Hasilnya, bambu raksasa bisa tumbuh puluhan meter, kira-kira setinggi gedung sepuluh lantai!",
 "Kirim ke temanmu pecinta tanaman, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [4.6, 4.6, 4.8, 5.0, 5.2, 4.2]

TEXTS = [
 [(0, ["Tumbuh *puluhan* *cm*", "dalam *sehari?*"])],
 [(0, ["Ini *bambu!*", "Bukan *pohon...*"]), (0.55, ["...tapi *rumput!*"])],
 [(0, ["Satu *keluarga*", "dengan *rumput*"]), (0.55, ["...dan juga *padi!*"])],
 [(0, ["Sel batang", "*menyerap* *air*"]), (0.5, ["lalu *memanjang,*", "ruas demi *ruas*"])],
 [(0, ["Bisa setinggi", "*puluhan* *meter!*"]), (0.5, ["Setinggi gedung", "*10* *lantai!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Tumbuh *puluhan* *cm*", "dalam *sehari?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta tanaman!"

BAM = "#8BC34A"; BAM_D = "#4E7A23"; BAM_L = "#C5E58A"; LEAF = "#5FB33A"; SOIL = "#6B4426"; SOIL_D = "#4A2E18"
RICE = "#E8C547"; BRICK = "#5C6BC0"; WIN = "#FFE9A8"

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
    blink = ((gt + 0.7) % 3.3) < 0.12
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ex in (-0.3, 0.3):
        if blink:
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.07 * s); ctx.new_path()
            ctx.move_to(x + (ex - 0.09) * s, y); ctx.line_to(x + (ex + 0.09) * s, y); ctx.stroke()
        else:
            ctx.new_path(); ctx.arc(x + ex * s, y, 0.1 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ctx.new_path(); ctx.arc(x + (ex + 0.035) * s, y - 0.035 * s, 0.035 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.06 * s); ctx.new_path()
    if mood == "shock":
        ctx.arc(x, y + 0.28 * s, 0.09 * s, 0, 2 * math.pi); ctx.fill()
    elif mood == "proud":
        ctx.arc(x, y + 0.12 * s, 0.17 * s, 0.1 * math.pi, 0.9 * math.pi); ctx.close_path(); ctx.fill()
    else:
        ctx.arc(x, y + 0.15 * s, 0.14 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.5, 0.5):
        ctx.new_path(); ctx.arc(x + ex * s, y + 0.18 * s, 0.08 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55); ctx.fill()

def leaf(ctx, x, y, L, ang, col=LEAF):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.new_path(); ctx.move_to(0, 0)
    ctx.curve_to(L * 0.3, -L * 0.18, L * 0.75, -L * 0.12, L, 0)
    ctx.curve_to(L * 0.75, L * 0.12, L * 0.3, L * 0.18, 0, 0)
    ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.move_to(0, 0); ctx.line_to(L * 0.9, 0); ctx.set_source_rgba(*hexc(BAM_D, 0.5)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def bamboo(ctx, x, base, h, w, gt, mood="happy", seg=150, face_on=True, sway=1.0, leaves=True):
    """Batang bambu dari base (bawah) setinggi h; wajah di dekat puncak. Kembalikan (x_puncak, y_puncak)."""
    if h <= 2: return x, base
    sw = 0.012 * sway * math.sin(gt * 1.6)
    ctx.save(); ctx.translate(x, base); ctx.rotate(sw)
    rounded_rect(ctx, -w / 2, -h, w, h, w * 0.35)
    ctx.set_source_rgba(*hexc(BAM)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(BAM_D)); ctx.set_line_width(max(3, w * 0.06)); ctx.stroke()
    ctx.rectangle(-w * 0.28, -h + w * 0.2, w * 0.14, h - w * 0.4); ctx.set_source_rgba(*hexc(BAM_L, 0.7)); ctx.fill()
    # ruas
    yv = -seg
    while yv > -h + seg * 0.35:
        rounded_rect(ctx, -w * 0.58, yv - w * 0.07, w * 1.16, w * 0.14, w * 0.07)
        ctx.set_source_rgba(*hexc(BAM_D)); ctx.fill()
        yv -= seg
    if leaves and h > seg * 0.8:
        for k, (yy, side) in enumerate([(-seg * 1.0, 1), (-seg * 2.0, -1), (-seg * 3.0, 1)]):
            if -yy < h - seg * 0.3:
                a0 = (0.35 + 0.08 * math.sin(gt * 2 + k)) * side
                leaf(ctx, side * w * 0.5, yy, w * 1.4, -a0 if side > 0 else math.pi + a0)
                leaf(ctx, side * w * 0.5, yy, w * 1.1, -a0 * 0.3 if side > 0 else math.pi + a0 * 0.3, BAM)
    if face_on and h > w * 1.4:
        face(ctx, 0, -h + w * 0.75, w * 0.62, gt, mood)
    ctx.restore()
    return x + h * math.sin(sw), base - h * math.cos(sw)

def ground(ctx, y, x0=0, x1=W):
    rounded_rect(ctx, x0 - 20, y, x1 - x0 + 40, 70, 30); ctx.set_source_rgba(*hexc(SOIL)); ctx.fill()
    ctx.rectangle(x0, y + 30, x1 - x0, 6); ctx.set_source_rgba(*hexc(SOIL_D)); ctx.fill()

def ruler(ctx, x, top, bot, a, gt):
    if a <= 0: return
    ctx.save(); ctx.translate(x, 0)
    rounded_rect(ctx, -34, top, 68, bot - top, 10); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.set_line_width(4)
    n = 10
    for k in range(n + 1):
        yy = bot - (bot - top) * k / n
        ctx.move_to(-34, yy); ctx.line_to(-34 + (30 if k % 5 == 0 else 16), yy); ctx.stroke()
    ctx.restore()

def sun_moon(ctx, x, y, r, ph, a=1.0):
    """ph 0..1: siang (matahari) -> malam (bulan), untuk menandai 'sehari'."""
    if a <= 0: return
    ang = math.pi * (1 - ph)
    sx, sy = x + math.cos(ang) * r, y - math.sin(ang) * r * 0.55
    ctx.new_path(); ctx.arc(sx, sy, 42, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(YELLOW, 0.6 * a)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(8):
        an = k * math.pi / 4
        ctx.move_to(sx + math.cos(an) * 56, sy + math.sin(an) * 56); ctx.line_to(sx + math.cos(an) * 72, sy + math.sin(an) * 72); ctx.stroke()

def arrow(ctx, x, y, s, col, a):
    if a <= 0: return
    ctx.new_path(); ctx.move_to(x, y - s); ctx.line_to(x + s * 0.8, y); ctx.line_to(x + s * 0.32, y)
    ctx.line_to(x + s * 0.32, y + s); ctx.line_to(x - s * 0.32, y + s); ctx.line_to(x - s * 0.32, y)
    ctx.line_to(x - s * 0.8, y); ctx.close_path()
    ctx.set_source_rgba(*hexc(NAVY1, 0.8 * a)); ctx.set_line_width(8); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def clock(ctx, x, y, r, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PINK)); ctx.set_line_width(r * 0.12); ctx.stroke()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ang, L, lw in ((gt * 6, 0.75, 0.07), (gt * 0.5, 0.5, 0.1)):
        ctx.set_line_width(r * lw); ctx.move_to(0, 0); ctx.line_to(math.sin(ang) * r * L, -math.cos(ang) * r * L); ctx.stroke()
    set_font(ctx, r * 0.42); e = ctx.text_extents("24j"); ctx.move_to(-e.x_advance / 2, r * 1.55)
    ctx.set_source_rgba(*hexc(WHITE)); ctx.show_text("24j")
    ctx.restore()

def hook_scene(ctx, gt, t=0.0):
    ground(ctx, 1150, 120, 820)
    h = 560 + 40 * math.sin(gt * 2.2)
    bamboo(ctx, 400, 1150, h, 110, gt, "shock", seg=135)
    ruler(ctx, 600, 520, 1150, 1.0, gt)
    for k in range(3):
        u = (gt * 0.9 + k / 3) % 1
        yy = 1120 - 560 * u
        arrow(ctx, 520, yy, 36, GREEN, math.sin(math.pi * u))
    clock(ctx, 780, 640, 80, gt)

def grass_tuft(ctx, x, base, s, gt, col=GREEN, n=7):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        off = (k - (n - 1) / 2) * s * 0.16
        sway = math.sin(gt * 2.5 + k) * s * 0.06
        hh = s * (0.8 + 0.25 * math.sin(k * 1.7))
        ctx.new_path(); ctx.move_to(x + off, base)
        ctx.curve_to(x + off, base - hh * 0.5, x + off * 1.6 + sway, base - hh * 0.8, x + off * 2 + sway, base - hh)
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(s * 0.07); ctx.stroke()

def rice(ctx, x, base, s, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.scale(a, a); ctx.translate(-x, -base)
    grass_tuft(ctx, x, base, s, gt, LEAF, 6)
    for k, side in enumerate((-1, 1)):
        bx = x + side * s * 0.1; tx = x + side * s * 0.45 + math.sin(gt * 2 + k) * 8; ty = base - s * 0.95
        ctx.new_path(); ctx.move_to(bx, base - s * 0.3); ctx.curve_to(bx, base - s * 0.9, tx - side * 20, ty - 40, tx, ty)
        ctx.set_source_rgba(*hexc(BAM_D)); ctx.set_line_width(6); ctx.stroke()
        for j in range(6):
            v = j / 6; gx = bx + (tx - bx) * (0.5 + v * 0.5); gy = (base - s * 0.75) + (ty - (base - s * 0.75)) * v
            ctx.new_path(); ctx.save(); ctx.translate(gx + side * 10, gy); ctx.rotate(side * 0.6); ctx.scale(1, 0.55)
            ctx.arc(0, 0, 15, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(*hexc(RICE)); ctx.fill()
    ctx.restore()

def building(ctx, x, base, w, floors, fh, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.scale(1, a)
    rounded_rect(ctx, -w / 2, -floors * fh - 10, w, floors * fh + 10, 10); ctx.set_source_rgba(*hexc(BRICK)); ctx.fill()
    for f in range(floors):
        for c in range(3):
            ctx.rectangle(-w / 2 + 16 + c * (w - 32) / 3, -(f + 1) * fh + 8, (w - 32) / 3 - 12, fh - 20)
            ctx.set_source_rgba(*hexc(WIN, 0.9)); ctx.fill()
    ctx.restore()

def cell(ctx, x, y, w, h, water, a=1.0):
    if a <= 0: return
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, w * 0.3)
    ctx.set_source_rgba(*hexc(BAM_L, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(BAM_D, a)); ctx.set_line_width(5); ctx.stroke()
    if water > 0:
        rounded_rect(ctx, x - w * 0.32, y - h / 2 + h * 0.12, w * 0.64, (h * 0.76) * water, w * 0.2)
        ctx.set_source_rgba(*hexc(CYAN, 0.75 * a)); ctx.fill()

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt, t)

def s2(ctx, t, gt):
    b = B2 if B2 < 100 else 2.5
    ground(ctx, 1150, 80, 860)
    bamboo(ctx, 300, 1150, 600, 110, gt, "happy", seg=140)
    # pohon dicoret
    a1 = ease_back(prog(t, 0.3, 0.8)) * (1 - ease_in_out(prog(t, b - 0.3, b + 0.1)))
    if a1 > 0.01:
        ctx.save(); ctx.translate(670, 860); ctx.scale(a1, a1)
        ctx.rectangle(-26, 0, 52, 260); ctx.set_source_rgba(*hexc(SOIL)); ctx.fill()
        for (dx, dy, r) in ((0, -60, 120), (-80, 10, 85), (80, 10, 85)):
            ctx.new_path(); ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(LEAF)); ctx.fill()
        cr = prog(t, 1.0, 1.5)
        if cr > 0:
            ctx.set_source_rgba(*hexc("#FF4D4D")); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(-150, -170); ctx.line_to(-150 + 300 * cr, -170 + 400 * cr); ctx.stroke()
            ctx.move_to(150, -170); ctx.line_to(150 - 300 * cr, -170 + 400 * cr); ctx.stroke()
        ctx.restore()
    pill(ctx, "BUKAN POHON", 670, 520, 46, PINK, ease_back(prog(t, 0.8, 1.2)) * (1 - prog(t, b - 0.2, b)), rot=-0.04)
    a2 = prog(t, b - 0.1, b + 0.4)
    if a2 > 0:
        grass_tuft(ctx, 670, 1150, 280 * ease_back(a2), gt, GREEN, 9)
        pill(ctx, "RUMPUT!", 670, 560, 60, GREEN, ease_back(a2), rot=0.05 * math.sin(gt * 3))

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.5
    ground(ctx, 1150, 60, 880)
    bamboo(ctx, 465, 1150, 620, 100, gt, "proud", seg=140)
    g = ease_back(prog(t, 0.2, 0.7))
    if g > 0:
        ctx.save(); ctx.translate(210, 1150); ctx.scale(g, g); ctx.translate(-210, -1150)
        grass_tuft(ctx, 210, 1150, 220, gt, GREEN, 9); ctx.restore()
        pill(ctx, "RUMPUT", 210, 860, 42, GREEN, g, rot=-0.05)
    r = ease_back(prog(t, b - 0.1, b + 0.4))
    rice(ctx, 720, 1150, 300, gt, r)
    pill(ctx, "PADI", 720, 780, 46, YELLOW, r, rot=0.05)
    # tanda keluarga: lengkung hati di atas
    fa = prog(t, 0.6, 1.0)
    if fa > 0:
        ctx.set_source_rgba(*hexc(PINK, fa)); ctx.set_line_width(8); ctx.set_dash([18, 14])
        ctx.new_path(); ctx.move_to(210, 820); ctx.curve_to(260, 420, 670, 420, 720, 740 if r > 0 else 820); ctx.stroke(); ctx.set_dash([])

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.5
    # tabung sel besar di kiri, bambu tumbuh di kanan
    ground(ctx, 1150, 560, 900)
    grow = ease_in_out(prog(t, 0.2, b + 2.2))
    h = 180 + 520 * grow
    bamboo(ctx, 730, 1150, h, 100, gt, "happy", seg=130, leaves=True)
    for k in range(4):
        u = (gt * 1.1 + k / 4) % 1
        draw_drop(ctx, 730 + (k - 1.5) * 50, 1220 - 120 * u, 16, math.sin(math.pi * u))
    # sel-sel: menyerap air (fase 1), memanjang (fase 2)
    wa = prog(t, 0.3, max(0.8, b - 0.2))
    el = ease_back(prog(t, b, b + 0.8)) if B2 < 100 else 0
    for k in range(3):
        cx = 170 + k * 130
        hh = 150 + 170 * el
        cell(ctx, cx, 1100 - hh / 2, 100, hh, clamp(wa * 1.2 - k * 0.1), ease_back(prog(t, 0.05 * k, 0.4 + 0.05 * k)))
    for k in range(3):
        u = (gt * 1.3 + k / 3) % 1
        draw_drop(ctx, 300 + (k - 1) * 130, 560 + 300 * u, 18, (1 - el) * math.sin(math.pi * u))
    if el > 0:
        arrow(ctx, 300, 650 + 10 * math.sin(gt * 6), 50, YELLOW, el)

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 2.5
    ground(ctx, 1180, 40, 900)
    hmax = 760
    grow = ease_out(prog(t, 0.0, 1.2))
    bamboo(ctx, 260, 1180, 300 + (hmax - 300) * grow, 70, gt, "proud", seg=110)
    bamboo(ctx, 150, 1180, 260 + 360 * grow, 50, gt + 1, "happy", seg=95, face_on=False)
    fl = ease_out(prog(t, b - 0.2, b + 0.6))
    building(ctx, 640, 1180, 220, 10, 70, fl)
    if fl > 0.9:
        set_font(ctx, 40)
        label(ctx, "10 LANTAI", 640, 1240 - 0 * fl, 40, WIN, 1.0)
    pill(ctx, "PULUHAN METER!", 630, 370, 46, YELLOW, ease_back(prog(t, 0.6, 1.0)), rot=0.04 * math.sin(gt * 2))

def s6(ctx, t, gt):
    hook_scene(ctx, gt, t)

SCENES = [s1, s2, s3, s4, s5, s6]

CAPTION = """Tanaman apa yang bisa tumbuh puluhan senti cuma dalam sehari? Jawabannya: bambu! 🎋

Kejutannya, bambu itu bukan pohon, tapi RUMPUT. Bambu termasuk famili Poaceae alias rumput-rumputan, satu keluarga dengan rumput di halaman rumah dan padi. 🌾

Rahasia tumbuh cepatnya: sel-sel di batang bambu cepat menyerap air lalu memanjang, jadi ruas demi ruas terbentuk dengan cepat. Beberapa jenis bambu bisa tumbuh puluhan sentimeter dalam sehari! 💧

🧠 Fakta bonus: bambu raksasa bisa setinggi puluhan meter, kira-kira setinggi gedung 10 lantai.

💡 Tips: lain kali lihat rumpun bambu, coba perhatikan ruas-ruasnya. Itu "jejak" pertumbuhan super cepatnya!

👉 Di dekat rumahmu ada pohon, eh, rumpun bambu nggak? Cerita di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta tanaman 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #faktatumbuhan #bambu #tanaman"""
