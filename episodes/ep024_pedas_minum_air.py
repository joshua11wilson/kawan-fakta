"""Episode 024 — Kepedasan lalu minum air ternyata kurang membantu: kapsaisin (zat pedas cabai) tidak larut di air.
Kapsaisin memicu reseptor panas di mulut sehingga otak mengira mulut terbakar, padahal suhunya tidak naik.
Susu lebih ampuh karena protein kasein membungkus kapsaisin dan membawanya menjauh dari reseptor.
Sumber:
- Cleveland Clinic "Can Milk Relieve the Pain From Spicy Food?": "Capsaicin doesn't dissolve in water", water "won't do
  much overall"; "Milk contains a protein called casein, which can break down capsaicin."
- The Conversation "Why doesn't water help with spicy food? What about milk or beer?": "receptors in the mouth reacting to
  capsaicin ... sending a signal to the brain that something is very hot"; "Capsaicin doesn't actually physically heat up
  your mouth"; "capsaicin is a hydrophobic molecule"; casein "will readily wrap up and encapsulate capsaicin molecules and
  assist in carrying them away from the receptor".
- The Conversation "Explainer: why chilli burns, and milk helps soothe the pain": "Capsaicin doesn't dissolve in water, so
  water won't help much"; taste = 5 rasa dasar; sensasi cabai "is actually a pain reaction".
- Popular Science "Spiciness isn't a taste, and more burning facts about the mysterious sensation".
Klaim dibuat aman: "nggak banyak membantu" (bukan "memperparah"); tidak memakai klaim lemak susu (sumber tidak sepakat).
"""
from kf_lib import *

TITLE = "Kenapa Kepedasan Malah Jangan Minum Air?"
SLUG = "024-pedas-minum-air"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "makanan"

LINES = [
 "Kepedasan, terus langsung minum air? Ternyata, itu nggak banyak membantu!",
 "Biang pedasnya cabai, namanya kapsaisin.",
 "Kapsaisin menipu sensor panas di mulut, jadi otak mengira mulutmu kebakaran.",
 "Padahal, mulutmu nggak panas beneran. Dan kapsaisin, nggak larut di air.",
 "Ternyata, yang lebih ampuh itu susu! Protein kasein, membungkus kapsaisin, lalu membawanya pergi.",
 "Bonusnya, pedas itu bukan rasa, tapi sinyal panas dan nyeri!",
 "Kirim ke teman yang doyan pedas, dan follow ya. Soalnya, kalau lagi,",
]
MIN_DUR = [4.0, 3.4, 4.6, 4.6, 5.0, 4.2, 4.4]

TEXTS = [
 [(0, ["Kepedasan?", "Minum *air?*"]), (0.5, ["Ternyata kurang", "*membantu!*"])],
 [(0, ["Biang pedasnya:", "*kapsaisin*"])],
 [(0, ["Menipu *sensor* *panas*", "di mulut"]), (0.45, ["Otak mengira", "mulut *kebakaran!*"])],
 [(0, ["Mulut *nggak* panas", "beneran"]), (0.45, ["Kapsaisin *nggak*", "*larut* di air!"])],
 [(0, ["Lebih ampuh:", "*susu!*"]), (0.4, ["Protein *kasein*", "membungkus kapsaisin"])],
 [(0, ["Pedas itu", "*bukan* rasa!"]), (0.45, ["Tapi sinyal", "*panas* & *nyeri*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["Kepedasan?", "Minum *air?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman doyan pedas!"

RED = "#FF4D4D"; RED_D = "#C62828"; STEM = "#4CAF50"; STEM_D = "#2E7D32"; ORANGE = "#FF9F1C"
WATER = "#7FD8F5"; MILK = "#F5F7FF"; TONGUE = "#FF8FA3"; TONGUE_D = "#E0607A"; CAPS = "#FF7A1A"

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
        if mood in ("hot", "relief"):
            ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
            if mood == "hot":
                ctx.move_to(x + sd * 0.42 * s, y - 0.22 * s); ctx.line_to(x + sd * 0.24 * s, y - 0.12 * s)
                ctx.line_to(x + sd * 0.42 * s, y - 0.02 * s)
            else:
                ctx.arc(x + sd * 0.32 * s, y - 0.1 * s, 0.1 * s, 1.1 * math.pi, 1.9 * math.pi)
            ctx.stroke(); continue
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s, y - 0.1 * s, 0.11 * s, 0, 2 * math.pi); ctx.fill()
        ctx.new_path(); ctx.arc(x + sd * 0.32 * s + 0.04 * s, y - 0.14 * s, 0.04 * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1); ctx.fill(); ctx.set_source_rgba(*hexc(NAVY1))
    ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    if mood in ("shock", "hot"):
        ellipse(ctx, x, y + 0.25 * s, 0.13 * s, 0.16 * s); ctx.fill()
    elif mood == "evil":
        ctx.move_to(x - 0.22 * s, y + 0.18 * s); ctx.curve_to(x - 0.1 * s, y + 0.32 * s, x + 0.1 * s, y + 0.32 * s, x + 0.22 * s, y + 0.14 * s); ctx.stroke()
    else:
        ctx.arc(x, y + 0.08 * s, 0.22 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(PINK, 0.6))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 0.5 * s, y + 0.12 * s, 0.1 * s, 0.06 * s); ctx.fill()

def flame(ctx, x, y, s, gt, a=1.0, ph=0.0):
    if a <= 0: return
    fl = 1 + 0.12 * math.sin(gt * 9 + ph)
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a * fl)
    for col, k in ((ORANGE, 1.0), (YELLOW, 0.55)):
        ctx.new_path(); ctx.move_to(0, -60 * k)
        ctx.curve_to(30 * k, -25 * k, 34 * k, 10 * k, 0, 22 * k)
        ctx.curve_to(-34 * k, 10 * k, -30 * k, -25 * k, 0, -60 * k)
        ctx.set_source_rgba(*hexc(col, 0.95)); ctx.fill()
    ctx.restore()

def chili(ctx, x, y, s, gt, a=1.0, mood="evil", rot=0.0):
    """Cabai merah kartun (vertikal, ujung di bawah)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot + 0.06 * math.sin(gt * 2.2)); ctx.scale(s * a, s * a)
    ctx.new_path(); ctx.move_to(-70, -120)
    ctx.curve_to(-110, 0, -60, 160, 30, 230)
    ctx.curve_to(50, 160, 100, 40, 70, -120)
    ctx.curve_to(40, -150, -40, -150, -70, -120); ctx.close_path()
    ctx.set_source_rgba(*hexc(RED)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(RED_D)); ctx.set_line_width(8); ctx.stroke()
    ctx.new_path(); ctx.move_to(-40, -90); ctx.curve_to(-60, -20, -40, 60, -15, 110)
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # tangkai
    ctx.set_source_rgba(*hexc(STEM)); ellipse(ctx, 0, -138, 78, 26); ctx.fill()
    ctx.new_path(); ctx.move_to(0, -150); ctx.curve_to(0, -200, 30, -220, 60, -225)
    ctx.set_source_rgba(*hexc(STEM_D)); ctx.set_line_width(20); ctx.stroke()
    face(ctx, 0, -40, 110, mood)
    ctx.restore()

def capsaicin(ctx, x, y, r, a=1.0, gt=0.0):
    """Molekul kapsaisin: bola oranye bertanduk kecil, wajah usil."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.set_source_rgba(*hexc(RED_D))
    for sd in (-1, 1):
        ctx.new_path(); ctx.move_to(sd * 0.35 * r, -0.8 * r); ctx.line_to(sd * 0.75 * r, -1.25 * r); ctx.line_to(sd * 0.75 * r, -0.55 * r); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CAPS)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(RED_D)); ctx.set_line_width(r * 0.1); ctx.stroke()
    face(ctx, 0, 0.05 * r, 0.75 * r, "evil")
    ctx.restore()

def glass(ctx, x, y, s, gt, a=1.0, fill=WATER, level=0.7, mood=None):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    top_w, bot_w, h = 170, 130, 250
    def path():
        ctx.new_path(); ctx.move_to(-top_w / 2, -h / 2); ctx.line_to(top_w / 2, -h / 2)
        ctx.line_to(bot_w / 2, h / 2); ctx.line_to(-bot_w / 2, h / 2); ctx.close_path()
    path(); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill_preserve(); ctx.save(); ctx.clip()
    ly = h / 2 - h * level
    ctx.new_path(); ctx.move_to(-top_w, ly)
    for k in range(9):
        xx = -top_w + k * top_w / 4
        ctx.line_to(xx, ly + 6 * math.sin(gt * 4 + k))
    ctx.line_to(top_w, h); ctx.line_to(-top_w, h); ctx.close_path()
    ctx.set_source_rgba(*hexc(fill, 0.95)); ctx.fill(); ctx.restore()
    path(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(8); ctx.stroke()
    if mood: face(ctx, 0, 40, 70, mood)
    ctx.restore()

def milk_carton(ctx, x, y, s, gt, a=1.0, mood="happy"):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y + 6 * math.sin(gt * 2.4)); ctx.scale(s * a, s * a)
    ctx.new_path(); ctx.move_to(-100, -110); ctx.line_to(0, -190); ctx.line_to(100, -110); ctx.close_path()
    ctx.set_source_rgba(*hexc(CYAN)); ctx.fill()
    rounded_rect(ctx, -30, -215, 60, 34, 8); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    rounded_rect(ctx, -100, -112, 200, 290, 18); ctx.set_source_rgba(*hexc(MILK)); ctx.fill()
    rounded_rect(ctx, -100, 60, 200, 70, 0); ctx.set_source_rgba(*hexc(CYAN)); ctx.fill()
    set_font(ctx, 46); e = ctx.text_extents("SUSU"); ctx.move_to(-e.x_advance / 2, 112)
    ctx.set_source_rgba(*hexc(WHITE)); ctx.show_text("SUSU")
    face(ctx, 0, -20, 90, mood)
    ctx.restore()

def casein(ctx, x, y, r, a=1.0, gt=0.0, ph=0.0):
    """Kasein: gumpalan putih seperti selimut."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path()
    n = 10
    for k in range(n + 1):
        ang = 2 * math.pi * k / n
        rr = r * (1 + 0.12 * math.sin(gt * 5 + k * 1.9 + ph))
        if k == 0: ctx.move_to(rr, 0)
        else: ctx.line_to(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); ctx.set_source_rgba(*hexc(MILK, 0.6)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(CYAN)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def tongue(ctx, x, y, s, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    ctx.new_path(); ctx.move_to(-230, -120); ctx.curve_to(-260, 120, -120, 230, 0, 230)
    ctx.curve_to(120, 230, 260, 120, 230, -120); ctx.close_path()
    ctx.set_source_rgba(*hexc(TONGUE)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(TONGUE_D)); ctx.set_line_width(10); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, -100); ctx.line_to(0, 140); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()

def sensor(ctx, x, y, r, a, on=0.0, gt=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    if on > 0:
        ctx.new_path(); ctx.arc(0, 0, r * (1.6 + 0.2 * math.sin(gt * 10)), 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(YELLOW, 0.45 * on)); ctx.fill()
    ctx.new_path(); ctx.move_to(-r, r * 0.6); ctx.line_to(-r, -r * 0.2); ctx.arc(0, -r * 0.2, r, math.pi, 2 * math.pi)
    ctx.line_to(r, r * 0.6); ctx.line_to(r * 0.45, r * 0.6); ctx.line_to(r * 0.45, 0); ctx.arc_negative(0, 0, r * 0.45, 0, math.pi)
    ctx.line_to(-r * 0.45, r * 0.6); ctx.close_path()
    ctx.set_source_rgba(*hexc(PURPLE)); ctx.fill()
    ctx.restore()

def brain(ctx, x, y, s, gt, a=1.0, mood="shock"):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    ctx.set_source_rgba(*hexc(PINK))
    for (bx, by, br) in [(-60, -20, 70), (0, -50, 75), (60, -20, 70), (-40, 30, 65), (40, 30, 65)]:
        ctx.new_path(); ctx.arc(bx, by, br, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc("#D9578A")); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (sx, sy) in [(-80, -40), (50, -70), (70, 30), (-60, 50)]:
        ctx.new_path(); ctx.arc(sx, sy, 22, 0.2 * math.pi, 1.1 * math.pi); ctx.stroke()
    face(ctx, 0, 10, 90, mood)
    ctx.restore()

def hook_scene(ctx, gt):
    for k, (fx, fy, fs) in enumerate([(300, 470, 1.3), (430, 420, 1.0), (240, 600, 0.9)]):
        flame(ctx, fx, fy, fs, gt, 1.0, ph=k * 1.7)
    chili(ctx, 360, 790, 1.15, gt, 1.0, "hot", rot=-0.18)
    glass(ctx, 790, 880, 1.15, gt, 1.0, WATER, 0.7, "happy")
    label(ctx, "?", 800, 620 + 8 * math.sin(gt * 3), 170, YELLOW, 1.0)
    for k in range(3):
        dy = ((gt * 120 + k * 60) % 180)
        draw_drop(ctx, 650 + 40 * k, 560 + dy, 16, 1 - dy / 180)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)
    b = B2 if B2 < 100 else 2.0
    a = ease_back(prog(t, b, b + 0.4))
    if a > 0:
        ctx.set_source_rgba(*hexc(RED, a)); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(680, 760); ctx.line_to(900, 1010); ctx.stroke()
        ctx.new_path(); ctx.move_to(900, 760); ctx.line_to(680, 1010); ctx.stroke()

def s2(ctx, t, gt):
    chili(ctx, 540, 720, 1.25, gt, ease_back(prog(t, 0.0, 0.45)), "evil")
    for k in range(5):
        a = ease_back(prog(t, 0.6 + 0.15 * k, 1.0 + 0.15 * k))
        px, py = [(230, 520), (860, 520), (200, 830), (880, 830), (860, 1030)][k]
        capsaicin(ctx, px + 10 * math.sin(gt * 3 + k), py + 12 * math.cos(gt * 2.5 + k), 52, a, gt)
    pill(ctx, "KAPSAISIN", 540, 1130, 60, YELLOW, ease_back(prog(t, 1.0, 1.4)), rot=-0.03)

def s3(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    tongue(ctx, 540, 1000, 0.85, gt, ease_back(prog(t, 0.0, 0.4)))
    on = prog(t, 0.9, 1.3)
    for k, sx in enumerate((400, 540, 680)):
        sensor(ctx, sx, 960, 34, ease_back(prog(t, 0.2 + 0.1 * k, 0.6 + 0.1 * k)), on, gt)
        dy = 120 * (1 - ease_in_out(prog(t, 0.5 + 0.1 * k, 1.1 + 0.1 * k)))
        capsaicin(ctx, sx, 905 - dy, 34, ease_back(prog(t, 0.4 + 0.1 * k, 0.7 + 0.1 * k)), gt)
    pill(ctx, "SENSOR PANAS", 540, 1180, 48, PURPLE, ease_back(prog(t, 0.3, 0.7)), fg=WHITE)
    a2 = ease_back(prog(t, b, b + 0.4))
    if a2 > 0:
        ctx.new_path(); lightning(ctx, 520, 650, 110, a2)
        brain(ctx, 540, 500, 0.95, gt, a2, "hot")
        for k, fx in enumerate((380, 700)):
            flame(ctx, fx, 470, 0.9, gt, a2, ph=k)
        label(ctx, "PANAS!", 840, 640, 64, ORANGE, a2)

def thermo(ctx, x, y, s, a, level, gt):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    rounded_rect(ctx, -32, -220, 64, 260, 32); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 70, 58, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc(RED)); ctx.new_path(); ctx.arc(0, 70, 42, 0, 2 * math.pi); ctx.fill()
    hh = 200 * level
    rounded_rect(ctx, -16, 40 - hh, 32, hh + 20, 16); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(5)
    for k in range(5):
        yy = -180 + k * 45; ctx.new_path(); ctx.move_to(14, yy); ctx.line_to(30, yy); ctx.stroke()
    ctx.restore()

def s4(ctx, t, gt):
    b = B2 if B2 < 100 else 2.2
    a0 = 1 - prog(t, b - 0.3, b)
    if a0 > 0:
        ctx.save(); ctx.push_group()
        thermo(ctx, 360, 780, 1.3, ease_back(prog(t, 0.0, 0.4)), 0.38 + 0.02 * math.sin(gt * 3), gt)
        capsaicin(ctx, 700, 700 + 10 * math.sin(gt * 3), 90, ease_back(prog(t, 0.3, 0.7)), gt)
        pill(ctx, "SUHU NORMAL", 540, 1100, 56, GREEN, ease_back(prog(t, 0.5, 0.9)), rot=0.03)
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a0); ctx.restore()
    a1 = prog(t, b - 0.3, b)
    if a1 > 0:
        ctx.save(); ctx.push_group()
        # air di gelas besar, kapsaisin memantul & tidak larut
        rounded_rect(ctx, 220, 560, 640, 560, 40); ctx.set_source_rgba(*hexc(WATER, 0.35)); ctx.fill()
        rounded_rect(ctx, 220, 560, 640, 560, 40); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(8); ctx.stroke()
        tt = t - b
        for k in range(10):
            draw_drop(ctx, 260 + (k * 67) % 580, 1100 - ((tt * 140 + k * 70) % 520), 14, 0.7)
        for k, (cx, cy) in enumerate([(380, 720), (560, 820), (720, 700), (460, 960), (680, 960)]):
            jig = 14 * math.sin(gt * 6 + k * 1.3)
            capsaicin(ctx, cx + jig, cy - jig * 0.5, 46, 1.0, gt)
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a1); ctx.restore()
        pill(ctx, "NGGAK LARUT!", 540, 1180, 58, PINK, ease_back(prog(t, b + 0.2, b + 0.6)), rot=-0.04)

def s5(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    milk_carton(ctx, 270, 700, 1.05, gt, ease_back(prog(t, 0.0, 0.45)), "happy")
    pill(ctx, "LEBIH AMPUH!", 270, 1010, 46, YELLOW, ease_back(prog(t, 0.4, 0.8)), rot=-0.05)
    tt = t - b
    for k, (cx, cy) in enumerate([(720, 560), (860, 760), (700, 930)]):
        wrap = ease_in_out(prog(tt, 0.1 + 0.3 * k, 0.6 + 0.3 * k))
        away = ease_in_out(prog(tt, 2.6 + 0.15 * k, 3.6 + 0.15 * k))
        x = cx + 500 * away; y = cy - 120 * away
        capsaicin(ctx, x, y, 44, 1.0, gt)
        if tt > 0:
            casein(ctx, x, y, 68, wrap, gt, ph=k)
    pill(ctx, "KASEIN", 760, 1130, 58, CYAN, ease_back(prog(t, b, b + 0.4)), rot=0.03)

def s6(ctx, t, gt):
    b = B2 if B2 < 100 else 2.0
    tastes = ["MANIS", "ASIN", "ASAM", "PAHIT", "UMAMI"]
    for k, nm in enumerate(tastes):
        a = ease_back(prog(t, 0.1 + 0.12 * k, 0.5 + 0.12 * k))
        pill(ctx, nm, 300, 520 + 100 * k, 46, GREEN, a, rot=0.02 * math.sin(gt * 2 + k))
    ap = ease_back(prog(t, 0.8, 1.2))
    pill(ctx, "PEDAS", 760, 620, 60, RED, ap, fg=WHITE)
    ax = prog(t, 1.2, 1.5)
    if ax > 0:
        ctx.set_source_rgba(*hexc(YELLOW, ax)); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(610, 660); ctx.line_to(610 + 300 * ax, 660 - 80 * ax); ctx.stroke()
    a2 = ease_back(prog(t, b, b + 0.4))
    if a2 > 0:
        flame(ctx, 690, 900, 1.3, gt, a2)
        ctx.new_path(); lightning(ctx, 850, 800, 90, a2)
        pill(ctx, "PANAS + NYERI", 760, 1090, 48, ORANGE, a2, rot=-0.03)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Kepedasan, terus langsung minum air? Ternyata itu nggak banyak membantu! 🌶️💧

Biang pedasnya cabai namanya kapsaisin. Zat ini menipu sensor panas di mulut, jadi otak mengira mulutmu kebakaran, padahal suhunya nggak naik sama sekali. Masalahnya, kapsaisin nggak larut di air, jadi air cuma bikin adem sebentar. 🔥

🥛 Yang lebih ampuh: susu! Protein kasein di susu membungkus kapsaisin lalu membawanya menjauh dari sensor di mulut.

🧠 Fakta bonus: pedas itu bukan rasa! Rasa dasar cuma manis, asin, asam, pahit, dan umami. Pedas adalah sinyal panas dan nyeri.

👉 Kamu tim minum air, susu, atau es teh manis kalau kepedasan? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang doyan pedas 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #pedas #cabai #faktamakanan"""
