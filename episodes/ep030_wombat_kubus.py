"""Episode 030 — "Wombat pup-nya kubus": wombat adalah satu-satunya hewan yang diketahui menghasilkan kotoran berbentuk
kubus. Bentuknya dibuat di bagian ujung usus besar (bukan karena lubang anusnya kotak): dinding usus punya 2 bagian kaku
dan 2 bagian lentur, berkontraksi sambil kotorannya mengering.
Alasan "kenapa kubus" masih DUGAAN (biar nggak gampang menggelinding saat dipakai sebagai penanda) -> narasi memakai kata "diduga".
Sumber:
- Univ. of Tasmania (2021): "two stiff and two more flexible regions around the circumference of the wombat intestine";
  "within the last 17 per cent of the colon"; "unique in the animal kingdom"; kotoran ditaruh "around a rock or a log"; Ig Nobel 2019.
- Smithsonian Magazine (2021): "may poop up to 100 cubes a day"; "The rigid and elastic parts contract at different speeds,
  which creates the cube shape and corners"; "Scientists suspect ... to mark its territory on rocks and logs."
- PBS NOVA (2018): "Wombats are the only known animals that poop in cubes"; "no complete consensus on why".
- SBS/The Conversation (2016): "80 to 100 cubes per night"; "not because the wombat has a square-shaped anus".
- UGA Today (2025): Ig Nobel Fisika 2019; kotoran dipakai untuk komunikasi lewat bau.
"""
from kf_lib import *

TITLE = "Hewan Apa yang Pup-nya Berbentuk Kubus?"
SLUG = "030-wombat-kubus"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "hewan"

LINES = [
 "Hewan apa, yang pup-nya berbentuk kubus?",
 "Jawabannya wombat, si gembul dari Australia! Sehari, bisa sampai seratus kubus.",
 "Tapi tenang, lubang pantatnya nggak kotak, kok. Rahasianya, ada di ususnya!",
 "Dinding ususnya punya bagian kaku, dan bagian lentur. Pas meremas, hasilnya bersudut.",
 "Buat apa? Diduga, biar nggak gampang menggelinding, pas ditaruh di batu sebagai penanda.",
 "Ternyata, riset ini sampai menang Ig Nobel, penghargaan buat penelitian kocak!",
 "Kirim ke teman yang suka hewan, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.2, 4.6, 4.4, 5.0, 5.0, 4.4, 4.0]

TEXTS = [
 [(0, ["Hewan apa yang", "pup-nya *KUBUS?*"])],
 [(0, ["Jawabannya", "*wombat!*"]), (0.56, ["Sehari bisa sampai", "*100* *kubus!*"])],
 [(0, ["Lubang pantatnya", "*nggak* *kotak,* kok"]), (0.6, ["Rahasianya ada", "di *ususnya!*"])],
 [(0, ["Dinding ususnya ada", "yang *kaku* & *lentur*"]), (0.58, ["Pas meremas,", "jadi *bersudut!*"])],
 [(0, ["Diduga, biar *nggak*", "*gampang* *menggelinding*"]), (0.6, ["...pas ditaruh di batu", "sebagai *penanda*"])],
 [(0, ["Risetnya sampai", "menang *Ig* *Nobel!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.64, ["Hewan apa yang", "pup-nya *KUBUS?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman yang suka hewan!"

FUR = "#A98467"; FUR_D = "#83624A"; FUR_L = "#D3B496"; NOSE = "#3A2A2A"
POO = "#9A6A3C"; POO_T = "#C08D57"; POO_D = "#6F4825"; ROCK = "#8C97B5"; ROCK_D = "#66708F"; RED = "#FF5C5C"

# ---------- gambar ----------
def ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def fs(ctx, col, lw=7, a=1.0):
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.set_line_width(lw); ctx.stroke()

def pill(ctx, txt, x, y, size, bg, a, rot=0.0, fg=NAVY1):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(rot)
    set_font(ctx, size); e = ctx.text_extents(txt); w = e.x_advance + size * 0.9; h = size * 1.55
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, size * 0.36); ctx.set_source_rgba(*hexc(fg)); ctx.show_text(txt)
    ctx.restore()

def cube(ctx, x, y, s, a=1.0, rot=0.0, face=False):
    """Kubus kotoran isometrik; (x, y) = pusat, s = panjang rusuk."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    c, h = s * 0.866, s * 0.5
    lw = max(3, s * 0.06)
    for pts, col in (([(0, -s), (c, -h), (0, 0), (-c, -h)], POO_T), ([(-c, -h), (0, 0), (0, s), (-c, h)], POO), ([(c, -h), (0, 0), (0, s), (c, h)], POO_D)):
        ctx.new_path(); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.close_path(); fs(ctx, col, lw)
    ctx.restore()

def wombat(ctx, x, y, s, gt, a=1.0, mood="happy", look=0.0):
    """Wombat gembul duduk menghadap depan. s = jari-jari badan; kaki di y + s."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a * s, a * s)
    lw = 7 / s
    br = 0.015 * math.sin(gt * 3)
    for sd in (-1, 1):
        ell(ctx, sd * 0.58, 0.92, 0.3, 0.17); fs(ctx, FUR_D, lw)
    ell(ctx, 0, 0.32, 0.98 + br, 0.72 - br); fs(ctx, FUR, lw)
    ell(ctx, 0, 0.5, 0.58, 0.45); ctx.set_source_rgba(*hexc(FUR_L)); ctx.fill()
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd * 0.72, 0.42); ctx.rotate(sd * 0.35); ell(ctx, 0, 0, 0.17, 0.34); fs(ctx, FUR_D, lw); ctx.restore()
    ctx.translate(0, 0.02 * math.sin(gt * 3 + 1)); ctx.rotate(0.03 * math.sin(gt * 2))
    for sd in (-1, 1):
        ell(ctx, sd * 0.52, -0.86, 0.19, 0.21); fs(ctx, FUR_D, lw)
        ell(ctx, sd * 0.52, -0.84, 0.1, 0.11); ctx.set_source_rgba(*hexc(PINK, 0.7)); ctx.fill()
    ell(ctx, 0, -0.42, 0.8, 0.6); fs(ctx, FUR, lw)
    ell(ctx, 0, -0.22, 0.45, 0.33); ctx.set_source_rgba(*hexc(FUR_L)); ctx.fill()
    blink = 0.12 if (gt % 2.9) > 2.78 else 1.0
    for sd in (-1, 1):
        ell(ctx, sd * 0.43, -0.54, 0.1, 0.115 * blink); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        if blink == 1.0:
            ell(ctx, sd * 0.43 + 0.03 + 0.03 * look, -0.58, 0.036, 0.036); ctx.set_source_rgba(1, 1, 1); ctx.fill()
        ell(ctx, sd * 0.6, -0.3, 0.1, 0.06); ctx.set_source_rgba(*hexc(PINK, 0.6)); ctx.fill()
    ell(ctx, 0, -0.38, 0.22, 0.145); ctx.set_source_rgba(*hexc(NOSE)); ctx.fill()
    ell(ctx, -0.07, -0.43, 0.05, 0.028); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.set_source_rgba(*hexc(NOSE)); ctx.set_line_width(0.035); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "shock":
        ell(ctx, 0, -0.1, 0.07, 0.085); ctx.fill()
    else:
        for sd in (-1, 1):
            ctx.new_path(); ctx.arc(sd * 0.09, -0.19, 0.09, 0.1 * math.pi, 0.9 * math.pi); ctx.stroke()
    ctx.restore()

def rock(ctx, x, y, w, h):
    """Batu dengan puncak datar di y."""
    ctx.new_path(); ctx.move_to(x - w * 0.36, y); ctx.line_to(x + w * 0.36, y)
    ctx.curve_to(x + w * 0.48, y + h * 0.1, x + w * 0.56, y + h * 0.7, x + w * 0.6, y + h)
    ctx.line_to(x - w * 0.6, y + h); ctx.curve_to(x - w * 0.56, y + h * 0.6, x - w * 0.48, y + h * 0.1, x - w * 0.36, y); ctx.close_path(); fs(ctx, ROCK)
    ctx.set_source_rgba(*hexc(ROCK_D)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - w * 0.2, y + h * 0.35); ctx.line_to(x - w * 0.05, y + h * 0.5); ctx.line_to(x - w * 0.12, y + h * 0.7); ctx.stroke()
    ctx.move_to(x + w * 0.22, y + h * 0.3); ctx.line_to(x + w * 0.3, y + h * 0.48); ctx.stroke()

def mark(ctx, x, y, r, a, ok):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); fs(ctx, GREEN if ok else RED, 6)
    ctx.set_source_rgba(1, 1, 1); ctx.set_line_width(r * 0.26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if ok: ctx.move_to(-r * 0.42, 0); ctx.line_to(-r * 0.1, r * 0.35); ctx.line_to(r * 0.45, -r * 0.35)
    else:
        q = r * 0.38; ctx.move_to(-q, -q); ctx.line_to(q, q); ctx.move_to(q, -q); ctx.line_to(-q, q)
    ctx.stroke(); ctx.restore()

def sparkle(ctx, x, y, r, a, col=YELLOW):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.new_path()
    for k in range(8):
        rr = r if k % 2 == 0 else r * 0.35; ang = k * math.pi / 4
        ctx.line_to(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()

def squircle(ctx, x, y, r, m):
    """m=0 lingkaran, m=1 kotak bersudut agak bulat."""
    n = 2 + 7 * m; ctx.new_path()
    for k in range(120):
        th = k * 2 * math.pi / 120; c, s = math.cos(th), math.sin(th)
        ctx.line_to(x + r * math.copysign(abs(c) ** (2 / n), c), y + r * math.copysign(abs(s) ** (2 / n), s))
    ctx.close_path()

def hook_scene(ctx, gt):
    ell(ctx, 520, 1120, 430, 40); ctx.set_source_rgba(*hexc(NAVY1, 0.45)); ctx.fill()
    wombat(ctx, 410, 840, 270, gt, 1.0, "happy", 1.0)
    cube(ctx, 800, 1030, 84); cube(ctx, 800, 900 + 5 * math.sin(gt * 4), 84)
    for k in range(3):
        sparkle(ctx, 800 + 120 * math.cos(gt * 1.2 + k * 2.1), 780 + 50 * math.sin(gt * 1.2 + k * 2.1), 24, 0.9, [YELLOW, CYAN, PINK][k])
    pill(ctx, "?", 830, 560 + 10 * math.sin(gt * 3), 110, YELLOW, 1.0, rot=0.08 * math.sin(gt * 2.5))

# ---------- adegan ----------
def s1(ctx, t, gt): hook_scene(ctx, gt)

def s2(ctx, t, gt):
    tt = t - B2
    sl = ease_in_out(prog(tt, -0.2, 0.4))
    wombat(ctx, 540 - 170 * sl, 800, 290 - 50 * sl, gt, ease_back(prog(t, 0.0, 0.4)), "happy", sl)
    pill(ctx, "AUSTRALIA", 540, 415, 60, CYAN, ease_back(prog(t, 0.7, 1.1)) * (1 - prog(tt, -0.2, 0.1)), rot=-0.03)
    # tumpukan kubus berjatuhan
    k = 0
    for row in range(5):
        for col in range(5 - row):
            q = prog(tt, 0.1 + 0.07 * k, 0.45 + 0.07 * k); k += 1
            if q <= 0: continue
            px = 600 + row * 38 + col * 76; py = 1060 - row * 66
            cube(ctx, px, py - 500 * (1 - q * q), 42, min(1, q * 4))
    pill(ctx, "±100/HARI", 770, 600, 62, YELLOW, ease_back(prog(tt, 0.8, 1.2)), rot=0.04)

def gut(ctx, a, gt, x0=180, x1=830, flow=True):
    """Usus berkelok tebal; kotoran bulat di awal berubah jadi kubus di ujung."""
    if a <= 0: return
    pts = []
    for i in range(241):
        u = i / 240
        pts.append((505 + 300 * math.sin(u * 5 * math.pi + math.pi / 2) * (0.97), 520 + 560 * u))
    n = max(2, int(len(pts) * a))
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, col in ((112, NAVY1), (96, "#FF9DB8"), (62, "#FFC4D4")):
        ctx.new_path()
        for p in pts[:n]: ctx.line_to(*p)
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(w); ctx.stroke()
    if flow and a >= 1:
        for k in range(11):
            u = ((k / 11) + gt * 0.05) % 1.0
            px, py = pts[int(u * 240)]
            if u < 0.83:
                ell(ctx, px, py, 25, 22); fs(ctx, POO, 4)
            else: cube(ctx, px, py, 33)

def s3(ctx, t, gt):
    tt = t - B2
    a1 = ease_back(prog(t, 0.0, 0.4)) * (1 - prog(tt, -0.25, 0.0))
    wombat(ctx, 390, 820, 250, gt, a1, "shock", 1.0)
    if a1 > 0:
        ctx.save(); ctx.translate(815, 780 + 8 * math.sin(gt * 3)); z = a1 * ease_back(prog(t, 0.4, 0.8)); ctx.scale(max(z, .001), max(z, .001))
        rounded_rect(ctx, -95, -95, 190, 190, 22); fs(ctx, PURPLE); ctx.restore()
        mark(ctx, 900, 690, 60, a1 * ease_back(prog(t, 0.9, 1.2)), False)
    gut(ctx, ease_in_out(prog(tt, 0.0, 0.7)), gt)

def s4(ctx, t, gt):
    """Penampang usus: 2 bagian kaku (cyan) + 2 bagian lentur (pink), meremas -> isi jadi kotak."""
    tt = t - B2; a = ease_back(prog(t, 0.0, 0.4))
    m = ease_in_out(prog(tt, 0.0, 1.3))
    sq = 0.05 * (0.5 + 0.5 * math.sin(gt * 7)) * (1.0 if tt > 0 else 0.3)
    cx, cy, r = 500, 790, 265
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(a, .001) * (1 - sq), max(a, .001) * (1 - sq)); ctx.translate(-cx, -cy)
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(112); ctx.stroke()
    for k in range(4):
        c = k * math.pi / 2
        stiff = k % 2 == 0
        ctx.new_path(); ctx.arc(cx, cy, r, c - math.pi / 4 + 0.02, c + math.pi / 4 - 0.02)
        ctx.set_source_rgba(*hexc(CYAN if stiff else PINK)); ctx.set_line_width(96 if stiff else 96); ctx.stroke()
    ctx.new_path(); ctx.arc(cx, cy, r - 50, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#5A2E45")); ctx.fill()
    squircle(ctx, cx, cy, 160 - 18 * m, m); fs(ctx, POO, 8)
    for dx, dy in ((-60, -40), (45, -65), (60, 50), (-35, 65), (0, 5)):
        ell(ctx, cx + dx, cy + dy, 14, 10); ctx.set_source_rgba(*hexc(POO_D)); ctx.fill()
    ctx.restore()
    # panah meremas
    if tt > 0:
        for k in range(4):
            ang = k * math.pi / 2 + math.pi / 4; d = 400 - 28 * (0.5 + 0.5 * math.sin(gt * 7))
            ctx.save(); ctx.translate(cx + d * math.cos(ang), cy + d * math.sin(ang)); ctx.rotate(ang + math.pi)
            z = ease_back(prog(tt, 0, 0.3)); ctx.scale(max(z, .001), max(z, .001)); ctx.new_path()
            for p in ((-34, -15), (4, -15), (4, -36), (42, 0), (4, 36), (4, 15), (-34, 15)): ctx.line_to(*p)
            ctx.close_path(); fs(ctx, YELLOW, 5); ctx.restore()
    pill(ctx, "KAKU", 850, 790, 52, CYAN, ease_back(prog(t, 1.0, 1.4)))
    pill(ctx, "LENTUR", 500, 490, 52, PINK, ease_back(prog(t, 1.8, 2.2)))

def s5(ctx, t, gt):
    tt = t - B2; a = ease_back(prog(t, 0.0, 0.4))
    ctx.save(); ctx.translate(540, 900); ctx.scale(max(a, .001), max(a, .001)); ctx.translate(-540, -900)
    # kiri: bola menggelinding jatuh; kanan: kubus diam
    rock(ctx, 300, 860, 330, 260)
    p = (max(0, t - 1.3) % 2.2) if t > 1.3 else 0.0
    if p < 0.6: bx, by = 290 + 160 * (p / 0.6) ** 2, 806
    else: q = p - 0.6; bx, by = 450 + 260 * q, min(1066, 806 + 900 * q * q)
    fade = 1 - prog(p, 1.1, 1.4)
    ctx.save(); ctx.translate(bx, by); ctx.rotate((bx - 290) / 52)
    ell(ctx, 0, 0, 52, 52); fs(ctx, POO, 6, fade)
    for dx, dy in ((-18, -15), (18, 10), (-8, 22)):
        ell(ctx, dx, dy, 8, 6); ctx.set_source_rgba(*hexc(POO_D, fade)); ctx.fill()
    ctx.restore()
    rock(ctx, 780, 860, 330, 260)
    cube(ctx, 780, 800, 66, 1.0, 0.03 * math.sin(gt * 9) * (1 - prog(t, 1.5, 2.5)))
    ctx.restore()
    mark(ctx, 300, 620, 58, ease_back(prog(t, 1.9, 2.2)), False)
    mark(ctx, 780, 620, 58, ease_back(prog(t, 2.2, 2.5)), True)
    # gelombang bau sebagai penanda
    if tt > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9)
        for sd in (-1, 1):
            for j in range(2):
                ctx.new_path(); x = 780 + sd * (95 + 42 * j)
                for i in range(16):
                    ctx.line_to(x + 11 * math.sin(i * 0.6 + gt * 5), 845 - i * 7)
                ctx.set_source_rgba(*hexc(GREEN, prog(tt, 0.15 * j, 0.15 * j + 0.3) * 0.9)); ctx.stroke()
        pill(ctx, "INI WILAYAHKU!", 560, 480, 56, YELLOW, ease_back(prog(tt, 0.3, 0.7)), rot=-0.03)

def s6(ctx, t, gt):
    wombat(ctx, 360, 840, 250, gt, ease_back(prog(t, 0.0, 0.4)), "happy", 1.0)
    a = ease_back(prog(t, 0.3, 0.8))
    if a > 0:
        ctx.save(); ctx.translate(790, 860); ctx.rotate(0.04 * math.sin(gt * 3)); ctx.scale(a, a)
        ctx.set_line_width(22)
        for sd in (-1, 1):
            ctx.new_path(); ctx.arc(sd * 118, -95, 48, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(34); ctx.stroke_preserve()
            ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(20); ctx.stroke()
        rounded_rect(ctx, -22, 40, 44, 110, 8); fs(ctx, "#E0A92E")
        rounded_rect(ctx, -95, 140, 190, 60, 14); fs(ctx, PURPLE)
        ctx.new_path(); ctx.move_to(-125, -170); ctx.line_to(125, -170); ctx.curve_to(120, -20, 70, 60, 0, 70); ctx.curve_to(-70, 60, -120, -20, -125, -170); ctx.close_path(); fs(ctx, YELLOW)
        cube(ctx, 0, -65, 52)
        cube(ctx, 0, -225 + 8 * math.sin(gt * 4), 60)
        ctx.restore()
    for k in range(26):
        q = (t * 0.45 + k * 0.137) % 1.0
        ctx.save(); ctx.translate(110 + (k * 173) % 850, 420 + 750 * q); ctx.rotate(gt * 3 + k)
        ctx.rectangle(-10, -6, 20, 12); ctx.set_source_rgba(*hexc([YELLOW, CYAN, PINK, GREEN][k % 4], prog(t, 0.6, 1.0) * (1 - q) * 0.9)); ctx.fill(); ctx.restore()
    pill(ctx, "IG NOBEL 2019", 540, 470, 62, CYAN, ease_back(prog(t, 1.0, 1.4)), rot=-0.03)

def s7(ctx, t, gt): hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Hewan apa yang pup-nya berbentuk KUBUS? 🧊💩

Jawabannya wombat, si gembul dari Australia! Dalam sehari, wombat bisa menghasilkan sampai sekitar 100 kubus kecil, dan sejauh ini dia satu-satunya hewan yang diketahui punya kotoran berbentuk kubus.

Bukan karena lubangnya kotak, ya 😆 Rahasianya ada di ujung ususnya: dindingnya punya bagian yang kaku dan bagian yang lentur. Saat usus meremas sambil kotorannya mengering, terbentuklah sisi datar dan sudut-sudutnya.

Buat apa? Wombat biasa menaruh kotorannya di tempat menonjol seperti batu atau batang kayu sebagai penanda. Ilmuwan menduga bentuk kubus bikin kotorannya nggak gampang menggelinding, tapi alasan pastinya masih diteliti.

💡 Bonus: riset soal ini menang Ig Nobel Fisika 2019, penghargaan untuk penelitian yang bikin ketawa dulu, baru mikir!

👉 Hewan apa lagi yang menurutmu paling aneh? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang suka hewan 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #wombat #faktahewan #faktasains #australia"""
