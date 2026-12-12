"""Episode 025 — Tanaman ternyata mengeluarkan bunyi saat stres (kehausan atau batangnya dipotong).
Studi Khait, Lewin-Epstein dkk., Cell (30 Maret 2023), "Sounds emitted by plants under stress are airborne and informative".
Sumber:
- Natural History Museum London, "Plants emit ultrasonic popping sounds when stressed" (Apr 2023): "Tomato and tobacco
  plants make rapid popping sounds in response to dehydration and having their stems cut"; "too high for human ears";
  "stressed plants emitted 30-50 pops per hour, much more frequently than unstressed plants"; "A bit like bubble wrap
  being popped"; algoritme bisa "differentiate between unstressed plants, thirsty plants and cut plants".
- EurekAlert (rilis Tel Aviv University): "too high for our ears to detect"; "around 30–50 of these clicks per hour ...
  unstressed plants emit far fewer sounds"; "A bit like bubble-wrap being popped"; bisa membedakan dehidrasi vs dipotong.
- Scientific American, "Stressed Plants 'Cry'—and Some Animals Can Probably Hear Them": ±20–100 kHz (ultrasonik);
  tanaman stres "up to roughly 35 sounds per hour" vs sehat "about one sound per hour"; "very short clicks".
Klaim dibuat aman: "puluhan kali per jam" (sumber 30–50 / ±35), tidak menyebut tanaman "merasa sakit" atau sengaja
berteriak, mekanisme (gelembung udara/kavitasi) hanya disebut "diduga" di caption.
"""
from kf_lib import *

TITLE = "Tanaman Bisa Bersuara Saat Kehausan?"
SLUG = "025-tanaman-bersuara"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "tumbuhan"

LINES = [
 "Tanaman bisa bersuara, saat kehausan? Ini beneran, lho!",
 "Peneliti merekam tomat dan tembakau, yang kekurangan air, atau batangnya dipotong.",
 "Ternyata, mereka mengeluarkan bunyi klik, mirip plastik gelembung yang dipencet!",
 "Tapi nadanya ultrasonik, terlalu tinggi buat telinga manusia.",
 "Tanaman yang stres, bisa berbunyi puluhan kali per jam. Yang sehat, jauh lebih jarang.",
 "Bonusnya, komputer bisa menebak dari bunyinya, tanaman itu kehausan, atau habis dipotong!",
 "Kirim ke teman yang suka lupa nyiram, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.8, 4.4, 4.6, 4.0, 5.0, 4.6, 4.4]

TEXTS = [
 [(0, ["Tanaman bisa", "*bersuara?*"]), (0.5, ["Ini *beneran,*", "lho!"])],
 [(0, ["*Tomat* & *tembakau*"]), (0.4, ["Kurang *air* atau", "batang *dipotong*"])],
 [(0, ["Keluar bunyi *klik!*"]), (0.5, ["Mirip *plastik*", "*gelembung* dipencet"])],
 [(0, ["Nadanya *ultrasonik*"]), (0.4, ["Terlalu tinggi buat", "*telinga* manusia"])],
 [(0, ["Tanaman stres:", "*puluhan* bunyi/jam"]), (0.55, ["Yang sehat:", "jauh lebih *jarang*"])],
 [(0, ["*Komputer* bisa", "menebak"]), (0.45, ["Tanaman *haus*", "atau *dipotong?*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.62, ["Tanaman bisa", "*bersuara?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman lupa nyiram!"

LEAF = "#5BC236"; LEAF_D = "#2E7D32"; LEAF_DRY = "#B5A642"; POT = "#E07A4F"; POT_D = "#B4532A"
TOMATO = "#FF4D4D"; SOIL = "#6D4C41"; RED = "#FF4D4D"; ORANGE = "#FF9F1C"; GREY = "#C9D1E8"

# ---------- gambar ----------
def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def label(ctx, txt, x, y, size, col, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    set_font(ctx, size); e = ctx.text_extents(txt)
    ctx.move_to(-e.x_advance / 2, size * 0.35); ctx.text_path(txt)
    ctx.set_source_rgba(*hexc(NAVY1, 0.9 * a)); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.restore()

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
        if mood == "sad":
            ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.new_path(); ctx.move_to(x + sd * 0.45 * s, y - 0.24 * s); ctx.line_to(x + sd * 0.2 * s, y - 0.34 * s); ctx.stroke()
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s, y - 0.1 * s, 0.11 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s + 0.04 * s, y - 0.14 * s, 0.04 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1); ctx.fill(); ctx.set_source_rgba(*hexc(NAVY1))
    ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    if mood == "shock":
        ellipse(ctx, x, y + 0.25 * s, 0.12 * s, 0.15 * s); ctx.fill()
    elif mood == "sad":
        ctx.arc(x, y + 0.38 * s, 0.2 * s, 1.2 * math.pi, 1.8 * math.pi); ctx.stroke()
    else:
        ctx.arc(x, y + 0.08 * s, 0.22 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(PINK, 0.6))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 0.5 * s, y + 0.12 * s, 0.1 * s, 0.06 * s); ctx.fill()

def leaf(ctx, x, y, L, ang, col, wl=0.42):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.new_path(); ctx.move_to(0, 0)
    ctx.curve_to(L * 0.3, -L * wl, L * 0.8, -L * wl * 0.7, L, 0)
    ctx.curve_to(L * 0.8, L * wl * 0.7, L * 0.3, L * wl, 0, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(LEAF_D)); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(L * 0.85, 0); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def pot(ctx, x, y, s, mood, dry=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-120, -40); ctx.line_to(120, -40); ctx.line_to(90, 150); ctx.line_to(-90, 150); ctx.close_path()
    ctx.set_source_rgba(*hexc(POT)); ctx.fill()
    rounded_rect(ctx, -140, -80, 280, 60, 14); ctx.set_source_rgba(*hexc(POT_D)); ctx.fill()
    ellipse(ctx, 0, -78, 125, 18); ctx.set_source_rgba(*hexc(SOIL if dry < 0.5 else "#A1887F")); ctx.fill()
    if dry > 0:  # retakan tanah kering
        ctx.set_source_rgba(*hexc(NAVY1, dry)); ctx.set_line_width(4)
        for cx in (-70, 10, 70):
            ctx.new_path(); ctx.move_to(cx - 18, -82); ctx.line_to(cx, -74); ctx.line_to(cx + 14, -84); ctx.stroke()
    face(ctx, 0, 45, 120, mood)
    ctx.restore()

def tomato_plant(ctx, x, y, s, gt, a=1.0, mood="happy", wilt=0.0, cut=0.0):
    """Tanaman tomat dalam pot. y = posisi bibir pot. wilt 0..1 = layu; cut = batang terpotong."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    sway = 0.04 * math.sin(gt * 2.0) * (1 - 0.5 * wilt)
    col = LEAF if wilt < 0.5 else LEAF_DRY
    ctx.save(); ctx.rotate(sway)
    off = 40 if cut > 0 else 0
    ctx.translate(0, -off * cut); ctx.rotate(-0.25 * cut)
    ctx.new_path(); ctx.move_to(0, -80); ctx.curve_to(10, -200, -10, -300, 0, -400 + 60 * wilt)
    ctx.set_source_rgba(*hexc(LEAF_D)); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for k, (ly, sd) in enumerate([(-160, -1), (-220, 1), (-290, -1), (-340, 1)]):
        ang = (math.pi if sd < 0 else 0) + sd * (-0.5 + 1.1 * wilt) * (1 if sd > 0 else -1)
        ang = (math.pi + 0.5 - 1.1 * wilt) if sd < 0 else (-0.5 + 1.1 * wilt)
        leaf(ctx, 0, ly + 30 * wilt, 120 - 10 * k, ang + 0.05 * math.sin(gt * 2.5 + k), col)
    for (tx, ty) in [(-60, -240), (55, -300)]:
        ty2 = ty + 40 * wilt
        ctx.new_path(); ctx.arc(tx, ty2, 34, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(TOMATO)); ctx.fill()
        ctx.set_source_rgba(*hexc(LEAF_D)); ctx.new_path(); ctx.arc(tx, ty2 - 30, 10, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(tx - 10, ty2 - 10, 8, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.restore()
    if cut > 0:  # tunggul batang
        ctx.new_path(); ctx.move_to(0, -80); ctx.line_to(0, -120)
        ctx.set_source_rgba(*hexc(LEAF_D)); ctx.set_line_width(22); ctx.stroke()
    ctx.restore()
    pot(ctx, x, y + 80 * s * a, s * a, mood, dry=wilt)

def tobacco_plant(ctx, x, y, s, gt, a=1.0, mood="happy", cut=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    ctx.save(); ctx.rotate(0.04 * math.sin(gt * 2.2 + 1))
    ctx.translate(-40 * cut, -150 * cut); ctx.rotate(-0.9 * cut); ctx.translate(0, 150 * cut)
    ctx.new_path(); ctx.move_to(0, -80); ctx.line_to(0, -400)
    ctx.set_source_rgba(*hexc(LEAF_D)); ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for k, (ly, sd, L) in enumerate([(-150, -1, 170), (-200, 1, 165), (-270, -1, 140), (-320, 1, 130)]):
        ang = (math.pi + 0.35) if sd < 0 else -0.35
        leaf(ctx, 0, ly, L, ang + 0.05 * math.sin(gt * 2.4 + k), "#7FD15A", wl=0.55)
    for k in range(3):  # bunga tembakau
        fx = -30 + 30 * k; fy = -420 - 10 * (k % 2)
        ctx.new_path(); ctx.arc(fx, fy, 18, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
    ctx.restore()
    if cut > 0:
        ctx.new_path(); ctx.move_to(0, -80); ctx.line_to(0, -120)
        ctx.set_source_rgba(*hexc(LEAF_D)); ctx.set_line_width(20); ctx.stroke()
    ctx.restore()
    pot(ctx, x, y + 80 * s * a, s * a, mood)

def click_burst(ctx, x, y, r, a, txt="KLIK!", rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    ctx.new_path(); n = 12
    for k in range(2 * n + 1):
        ang = math.pi * k / n; rr = r if k % 2 == 0 else r * 0.68
        ctx.line_to(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    set_font(ctx, r * 0.42); e = ctx.text_extents(txt)
    ctx.move_to(-e.x_advance / 2, r * 0.15); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
    ctx.restore()

def waves(ctx, x, y, gt, a=1.0, n=3, col=CYAN, dirn=1, base=60):
    if a <= 0: return
    ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        ph = (gt * 1.2 + k / n) % 1.0
        rr = base + 110 * ph
        ctx.set_source_rgba(*hexc(col, a * (1 - ph)))
        c = 0 if dirn > 0 else math.pi
        ctx.new_path(); ctx.arc(x, y, rr, c - 0.6, c + 0.6); ctx.stroke()

def mic(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    ctx.set_source_rgba(*hexc(GREY)); ctx.set_line_width(14)
    ctx.new_path(); ctx.move_to(0, 70); ctx.line_to(0, 200); ctx.stroke()
    rounded_rect(ctx, -70, 190, 140, 24, 12); ctx.fill()
    rounded_rect(ctx, -50, -110, 100, 180, 50); ctx.set_source_rgba(*hexc(PURPLE)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5)
    for k in range(4):
        yy = -80 + 30 * k; ctx.new_path(); ctx.move_to(-40, yy); ctx.line_to(40, yy); ctx.stroke()
    ctx.restore()

def bubble_wrap(ctx, x, y, w, h, t_pop, gt, a=1.0):
    """Lembar plastik gelembung; gelembung pecah satu per satu mengikuti t_pop (0..1)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    rounded_rect(ctx, -w / 2, -h / 2, w, h, 24); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
    cols, rows = 6, 3; r = 34; idx = 0
    order = [3, 10, 0, 14, 7, 16, 5, 12, 1, 9, 17, 4, 13, 8, 2, 15, 6, 11]
    for j in range(rows):
        for i in range(cols):
            bx = -w / 2 + w * (i + 0.5) / cols; by = -h / 2 + h * (j + 0.5) / rows
            popped = order.index(idx) / len(order) < t_pop
            if popped:
                ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(4)
                ctx.new_path(); ctx.move_to(bx - 20, by - 6); ctx.line_to(bx - 4, by + 8); ctx.line_to(bx + 6, by - 8); ctx.line_to(bx + 20, by + 6); ctx.stroke()
            else:
                ctx.new_path(); ctx.arc(bx, by, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CYAN, 0.45)); ctx.fill_preserve()
                ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(4); ctx.stroke()
                ctx.new_path(); ctx.arc(bx - 10, by - 10, 8, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
            idx += 1
    ctx.restore()

def ear(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    ctx.new_path(); ctx.move_to(-60, 160)
    ctx.curve_to(-140, 60, -140, -150, 10, -170)
    ctx.curve_to(150, -180, 150, 10, 60, 70)
    ctx.curve_to(20, 110, 30, 170, -20, 180); ctx.close_path()
    ctx.set_source_rgba(*hexc("#F5C6A5")); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#C98B6B")); ctx.set_line_width(10); ctx.stroke()
    ctx.new_path(); ctx.move_to(-40, 80); ctx.curve_to(-90, 0, -60, -110, 20, -110)
    ctx.curve_to(90, -110, 90, -10, 30, 20); ctx.curve_to(0, 40, 10, 70, -10, 90); ctx.stroke()
    ctx.restore()

def cross(ctx, x, y, r, a):
    if a <= 0: return
    ctx.set_source_rgba(*hexc(RED, a)); ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x - r * a, y - r * a); ctx.line_to(x + r * a, y + r * a); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + r * a, y - r * a); ctx.line_to(x - r * a, y + r * a); ctx.stroke()

def scissors(ctx, x, y, s, open_, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    for sd in (-1, 1):
        ctx.save(); ctx.rotate(sd * 0.35 * open_)
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(-150, sd * 14); ctx.line_to(-150, 0); ctx.close_path()
        ctx.set_source_rgba(*hexc(GREY)); ctx.fill()
        ctx.new_path(); ctx.arc(45, sd * 32, 26, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(ORANGE)); ctx.set_line_width(14); ctx.stroke()
        ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, 8, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    ctx.restore()

def laptop(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -260, -200, 520, 330, 24); ctx.set_source_rgba(*hexc(GREY)); ctx.fill()
    rounded_rect(ctx, -235, -178, 470, 285, 12); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    ctx.new_path(); ctx.move_to(-300, 140); ctx.line_to(300, 140); ctx.line_to(330, 180); ctx.line_to(-330, 180); ctx.close_path()
    ctx.set_source_rgba(*hexc(GREY)); ctx.fill()
    ctx.restore()

def hook_scene(ctx, gt):
    tomato_plant(ctx, 380, 820, 1.05, gt, 1.0, "sad", wilt=0.8)
    mic(ctx, 810, 760, 1.0)
    waves(ctx, 560, 640, gt, 1.0, dirn=1, base=50)
    for k, (bx, by, r) in enumerate([(640, 470, 85), (200, 460, 70)]):
        pulse = 0.85 + 0.15 * abs(math.sin(gt * 4 + k * 1.6))
        click_burst(ctx, bx, by, r * pulse, 1.0, rot=0.15 * math.sin(gt * 2 + k))
    label(ctx, "?", 870, 480 + 8 * math.sin(gt * 3), 150, YELLOW, 1.0)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    tt = t - b
    cutp = ease_in_out(prog(tt, 0.8, 1.2))
    dry = ease_in_out(prog(tt, 0.1, 0.8))
    tomato_plant(ctx, 290, 860, 0.9, gt, ease_back(prog(t, 0.0, 0.45)), "sad" if dry > 0.5 else "happy", wilt=dry)
    tobacco_plant(ctx, 790, 860, 0.9, gt, ease_back(prog(t, 0.2, 0.65)), "shock" if cutp > 0.5 else "happy", cut=cutp)
    pill(ctx, "TOMAT", 290, 1130, 46, PINK, ease_back(prog(t, 0.4, 0.8)), rot=-0.03)
    pill(ctx, "TEMBAKAU", 790, 1130, 46, GREEN, ease_back(prog(t, 0.6, 1.0)), rot=0.03)
    if tt > 0:
        ad = ease_back(prog(tt, 0.0, 0.4))
        draw_drop(ctx, 290, 420, 46 * ad, ad)
        cross(ctx, 290, 430, 55, ad)
        so = 1 - prog(tt, 2.6, 3.0)
        scissors(ctx, 900 - 60 * prog(tt, 0.3, 0.8), 640, 0.9, abs(math.cos(gt * 6)) if tt < 1.0 else 0.0,
                 ease_back(prog(tt, 0.3, 0.7)) * so)

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    a0 = 1 - prog(t, b - 0.3, b)
    if a0 > 0:
        ctx.save(); ctx.push_group()
        tomato_plant(ctx, 330, 860, 0.95, gt, ease_back(prog(t, 0.0, 0.4)), "shock", wilt=0.7)
        mic(ctx, 820, 780, 0.95, ease_back(prog(t, 0.2, 0.6)))
        waves(ctx, 560, 650, gt, 1.0, dirn=1, base=50)
        for k, (bx, by, st) in enumerate([(600, 460, 0.4), (160, 470, 0.9), (700, 1010, 1.4)]):
            ph = (t - st) % 1.2
            a = ease_back(prog(ph, 0.0, 0.25)) * (1 - prog(ph, 0.8, 1.1)) if t > st else 0
            click_burst(ctx, bx, by, 80, a, rot=0.2 * (k - 1))
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a0); ctx.restore()
    a1 = prog(t, b - 0.3, b)
    if a1 > 0:
        tt = t - b
        ctx.save(); ctx.push_group()
        bubble_wrap(ctx, 540, 820, 760, 420, prog(tt, 0.2, 2.4), gt, 1.0)
        # jari memencet
        fx = 540 + 220 * math.sin(tt * 2.6); fy = 600 + 20 * abs(math.sin(tt * 8))
        rounded_rect(ctx, fx - 40, fy - 200, 80, 220, 40); ctx.set_source_rgba(*hexc("#F5C6A5")); ctx.fill()
        rounded_rect(ctx, fx - 26, fy - 10, 52, 30, 12); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a1); ctx.restore()
        for k in range(3):
            ph = (tt - 0.3 * k) % 0.9
            if tt > 0.3 * k:
                click_burst(ctx, [250, 830, 540][k], [1080, 1070, 520][k], 62, ease_back(prog(ph, 0, 0.2)) * (1 - prog(ph, 0.6, 0.85)), "POP!")

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    # skala frekuensi
    ab = ease_back(prog(t, 0.0, 0.4))
    if ab > 0:
        ctx.save(); ctx.translate(250, 0)
        rounded_rect(ctx, -30, 420, 60, 680, 30); ctx.set_source_rgba(1, 1, 1, 0.2 * ab); ctx.fill()
        lvl = ease_in_out(prog(t, 0.3, 1.3))
        hgt = 640 * lvl
        rounded_rect(ctx, -30, 1100 - hgt, 60, hgt, 30); ctx.set_source_rgba(*hexc(CYAN, ab)); ctx.fill()
        # batas pendengaran manusia
        ctx.set_source_rgba(*hexc(YELLOW, ab)); ctx.set_line_width(8)
        ctx.set_dash([20, 14]); ctx.new_path(); ctx.move_to(-60, 820); ctx.line_to(820, 820); ctx.stroke(); ctx.set_dash([])
        ctx.restore()
        pill(ctx, "BATAS TELINGA", 640, 870, 40, YELLOW, ab)
        pill(ctx, "ULTRASONIK", 640, 470, 52, CYAN, ease_back(prog(t, 1.0, 1.4)), rot=-0.03)
        waves(ctx, 250, 520, gt, prog(t, 1.0, 1.4), dirn=1, base=40, col=CYAN)
    a2 = ease_back(prog(t, b, b + 0.4))
    ear(ctx, 700, 1000, 0.6, a2)
    cross(ctx, 820, 960, 60, ease_back(prog(t, b + 0.3, b + 0.7)))

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 2.6
    tomato_plant(ctx, 300, 860, 0.75, gt, ease_back(prog(t, 0.0, 0.4)), "sad", wilt=0.8)
    # bunyi klik banyak
    for k in range(8):
        st = 0.4 + 0.25 * k
        ph = (t - st) % 1.0
        if t > st:
            a = ease_back(prog(ph, 0, 0.2)) * (1 - prog(ph, 0.5, 0.8))
            px, py = [(130, 470), (470, 450), (160, 640), (450, 650), (300, 380), (120, 820), (480, 830), (300, 380)][k]
            click_burst(ctx, px, py, 48, a, rot=0.3 * math.sin(k))
    tt = t - b
    tomato_plant(ctx, 790, 860, 0.75, gt, ease_back(prog(tt, 0.0, 0.4)) if tt > 0 else 0, "happy", wilt=0.0)
    if tt > 0:
        ph = tt % 3.0
        click_burst(ctx, 900, 470, 44, ease_back(prog(ph, 1.0, 1.2)) * (1 - prog(ph, 1.6, 1.9)), rot=0.2)
    pill(ctx, "STRES", 300, 1110, 48, PINK, ease_back(prog(t, 0.3, 0.7)), rot=-0.03)
    if tt > 0:
        pill(ctx, "SEHAT", 790, 1110, 48, GREEN, ease_back(prog(tt, 0.2, 0.6)), rot=0.03)

def s6(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    laptop(ctx, 540, 760, 1.0, ease_back(prog(t, 0.0, 0.4)))
    # gelombang suara di layar
    a = prog(t, 0.3, 0.6)
    if a > 0:
        ctx.set_source_rgba(*hexc(CYAN, a)); ctx.set_line_width(6); ctx.new_path()
        for i in range(90):
            x = 330 + i * 4.6
            amp = 70 * math.exp(-((i % 30) - 6) ** 2 / 18) * math.sin(i * 1.7 + gt * 8)
            if i == 0: ctx.move_to(x, 650 + amp)
            else: ctx.line_to(x, 650 + amp)
        ctx.stroke()
    pill(ctx, "AI", 540, 520, 44, PURPLE, ease_back(prog(t, 0.5, 0.9)), fg=WHITE)
    tt = t - b
    if tt > 0:
        sel = int(tt / 1.0) % 2
        for k, (txt, col, x) in enumerate([("HAUS", CYAN, 420), ("DIPOTONG", ORANGE, 680)]):
            a2 = ease_back(prog(tt, 0.1 * k, 0.4 + 0.1 * k))
            pill(ctx, txt, x, 790, 40, col if sel == k else GREY, a2)
        draw_drop(ctx, 220, 1020, 36, ease_back(prog(tt, 0.2, 0.6)))
        scissors(ctx, 900, 1030, 0.6, abs(math.cos(gt * 5)), ease_back(prog(tt, 0.3, 0.7)))

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Tanaman bisa bersuara saat kehausan? Ini beneran, lho! 🌱🔊

Peneliti dari Tel Aviv University merekam tanaman tomat dan tembakau yang kekurangan air atau batangnya dipotong. Ternyata tanaman itu mengeluarkan bunyi klik pendek, mirip plastik gelembung yang dipencet! Bunyinya diduga berasal dari gelembung udara yang terbentuk dan pecah di pembuluh batang. 🫧

👂 Tapi nadanya ultrasonik, terlalu tinggi untuk telinga manusia. Tanaman yang stres bisa berbunyi puluhan kali per jam, sedangkan tanaman sehat jauh lebih jarang.

🤖 Fakta bonus: dengan bantuan komputer, peneliti bisa menebak dari bunyinya apakah tanaman itu kehausan atau habis dipotong!

👉 Tanaman di rumahmu kira-kira lagi "ngomong" apa? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang suka lupa nyiram 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #tanaman #faktatumbuhan #sains"""
