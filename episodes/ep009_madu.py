"""Episode 009 — Madu bisa awet sampai ribuan tahun.
Sumber: Smithsonian Magazine "The Science Behind Honey's Eternal Shelf Life" (pot madu ribuan tahun di makam
Mesir kuno masih awet; gula higroskopis & kadar air sangat rendah membuat mikroba "tercekik"; pH 3–4,5;
enzim glucose oxidase dari lebah menghasilkan asam glukonat & hidrogen peroksida; lebah mengeringkan nektar
dengan mengepakkan sayap; "selama tutupnya rapat dan tidak ditambah air, madu tidak akan basi");
WSU Ask Dr. Universe "Does honey last forever?" (madu Mesir ribuan tahun; air tidak cukup untuk mikroba;
madu bersifat asam; sedikit hidrogen peroksida; lebah mengipaskan sayap, nektar ±70% air → madu ±18%;
kadar air terlalu tinggi → madu bisa berfermentasi & rusak; kristal itu normal, bukan tanda basi);
Live Science "Does honey ever go bad?" (osmosis menarik air dari sel mikroba; glucose oxidase → hidrogen peroksida).
"""
from kf_lib import *

TITLE = "Makanan yang Awet Ribuan Tahun? Madu!"
SLUG = "009-madu"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Makanan"

LINES = [
 "Makanan apa yang bisa awet, sampai ribuan tahun?",
 "Jawabannya, madu! Di makam Mesir kuno, ditemukan pot madu berumur ribuan tahun, yang masih awet.",
 "Rahasianya, airnya sangat sedikit. Lebah mengeringkan nektar, dengan mengipaskan sayapnya.",
 "Gulanya yang pekat, menyedot air dari kuman, sampai kumannya nggak bisa hidup.",
 "Madu juga asam, dan mengandung sedikit hidrogen peroksida, dari enzim lebah.",
 "Tapi, tutup rapat ya. Kalau kemasukan air, madu bisa berfermentasi, dan rusak.",
 "Kirim ke temanmu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.4, 4.4, 4.2, 4.0, 4.2, 4.2, 4.0]

TEXTS = [
 [(0, ["Makanan yang", "awet *ribuan* *tahun?*"])],
 [(0, ["Jawabannya:", "*MADU!*"]), (0.4, ["Pot madu di *makam*", "*Mesir* kuno masih *awet*"])],
 [(0, ["Rahasianya:", "*sedikit* *air*"]), (0.45, ["Lebah *kipaskan* *sayap*", "keringkan *nektar*"])],
 [(0, ["Gula pekat", "*sedot* *air* dari kuman"]), (0.55, ["Kuman *nggak* *bisa*", "*hidup!*"])],
 [(0, ["Madu itu *asam*"]), (0.3, ["+ sedikit *hidrogen*", "*peroksida* dari lebah"])],
 [(0, ["Tapi *tutup* *rapat* ya!"]), (0.4, ["Kemasukan *air* =", "bisa *fermentasi*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Jadi, makanan yang", "awet *ribuan* *tahun?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta madu!"

HONEY = "#F5A623"; HONEY_D = "#C77C0E"; HONEY_L = "#FFD27A"
GLASS = "#BFE9F2"; LID = "#E0303A"; LID_D = "#A81F28"
SAND = "#E8C07A"; SAND_D = "#C99D56"; GERM = "#8BC34A"; GERM_D = "#5E8C2C"

# ---------- gambar ----------
def label(ctx, txt, x, y, size, col, a):
    if a <= 0: return
    set_font(ctx, size); e = ctx.text_extents(txt)
    ctx.move_to(x - e.x_advance / 2, y); ctx.text_path(txt)
    ctx.set_source_rgba(*hexc(NAVY1, 0.9 * a)); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def pill(ctx, txt, x, y, size, bg, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(rot)
    set_font(ctx, size); e = ctx.text_extents(txt)
    w = e.x_advance + size * 0.9; h = size * 1.55
    rounded_rect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, size * 0.36); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
    ctx.restore()

def face(ctx, x, y, s, gt, mood="happy"):
    ctx.set_source_rgba(*hexc(NAVY1))
    blink = (gt % 3.1) < 0.12
    for ex in (-0.28, 0.28):
        if blink:
            ctx.set_line_width(0.05 * s); ctx.move_to(x + (ex - 0.08) * s, y); ctx.line_to(x + (ex + 0.08) * s, y); ctx.stroke()
        else:
            r = 0.09 if mood != "shock" else 0.07
            ctx.arc(x + ex * s, y, r * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ctx.arc(x + (ex + 0.03) * s, y - 0.03 * s, 0.03 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "shock":
        ctx.arc(x, y + 0.25 * s, 0.08 * s, 0, 2 * math.pi); ctx.fill()
    elif mood == "sad":
        ctx.arc(x, y + 0.36 * s, 0.12 * s, 1.15 * math.pi, 1.85 * math.pi); ctx.stroke()
    else:
        ctx.arc(x, y + 0.14 * s, 0.13 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.45, 0.45):
        ctx.arc(x + ex * s, y + 0.16 * s, 0.07 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55); ctx.fill()

def jar(ctx, x, y, s, gt, mood="happy", lid=1.0, level=0.8, label_txt="MADU", wet=0.0):
    """Toples madu kartun. (x,y)=pusat toples. lid 0..1 = tutup terpasang (0 = terbuka di samping)."""
    ctx.save(); ctx.translate(x, y)
    w, h = 1.3 * s, 1.5 * s
    # badan kaca
    rounded_rect(ctx, -w / 2, -h / 2, w, h, 0.25 * s)
    ctx.set_source_rgba(*hexc(GLASS, 0.35)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(WHITE, 0.9)); ctx.set_line_width(0.05 * s); ctx.stroke()
    # isi madu
    top = h / 2 - h * level
    ctx.save(); rounded_rect(ctx, -w / 2 + 0.05 * s, -h / 2 + 0.05 * s, w - 0.1 * s, h - 0.1 * s, 0.2 * s); ctx.clip()
    ctx.move_to(-w / 2, h / 2)
    ctx.line_to(-w / 2, top)
    for k in range(0, 21):
        xx = -w / 2 + w * k / 20
        ctx.line_to(xx, top + 0.03 * s * math.sin(gt * 3 + k * 0.7))
    ctx.line_to(w / 2, h / 2); ctx.close_path()
    col = HONEY if wet <= 0 else HONEY_L
    ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.restore()
    # kilap
    ctx.move_to(-w / 2 + 0.15 * s, -h / 2 + 0.25 * s); ctx.line_to(-w / 2 + 0.15 * s, h / 2 - 0.35 * s)
    ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(0.08 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # leher
    rounded_rect(ctx, -w * 0.4, -h / 2 - 0.12 * s, w * 0.8, 0.16 * s, 0.05 * s)
    ctx.set_source_rgba(*hexc(GLASS, 0.6)); ctx.fill()
    # label
    lw, lh = w * 0.8, 0.42 * s
    rounded_rect(ctx, -lw / 2, 0.12 * s, lw, lh, 0.08 * s); ctx.set_source_rgba(1, 0.97, 0.88); ctx.fill()
    set_font(ctx, 0.22 * s); e = ctx.text_extents(label_txt)
    ctx.move_to(-e.x_advance / 2, 0.12 * s + lh / 2 + 0.08 * s); ctx.set_source_rgba(*hexc(HONEY_D)); ctx.show_text(label_txt)
    # wajah
    face(ctx, 0, -0.22 * s, s, gt, mood)
    ctx.restore()
    # tutup
    if True:
        ly = y - h / 2 - 0.2 * s - (1 - lid) * 0.35 * s
        lx = x + (1 - lid) * 1.05 * s
        ctx.save(); ctx.translate(lx, ly); ctx.rotate((1 - lid) * 0.6)
        rounded_rect(ctx, -w * 0.47, -0.14 * s, w * 0.94, 0.3 * s, 0.08 * s)
        ctx.set_source_rgba(*hexc(LID)); ctx.fill()
        for k in range(-4, 5):
            ctx.move_to(k * w * 0.1, -0.1 * s); ctx.line_to(k * w * 0.1, 0.12 * s)
            ctx.set_source_rgba(*hexc(LID_D)); ctx.set_line_width(0.03 * s); ctx.stroke()
        ctx.restore()

def bee(ctx, x, y, s, gt, flap=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # sayap (mengepak)
    f = 0.5 + 0.5 * math.sin(gt * 40 * flap)
    for k in (-1, 1):
        ctx.save(); ctx.translate(-0.05, -0.35); ctx.rotate(k * (0.3 + 0.5 * f)); ctx.scale(0.32, 0.5)
        ctx.arc(0, -0.8, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(CYAN, 0.8)); ctx.set_line_width(0.04); ctx.stroke()
    # badan
    ctx.save(); ctx.scale(1.0, 0.72); ctx.arc(0, 0, 0.6, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    ctx.save(); ctx.scale(1.0, 0.72); ctx.arc(0, 0, 0.6, 0, 2 * math.pi); ctx.restore(); ctx.clip()
    for sx in (-0.15, 0.15, 0.45):
        ctx.rectangle(sx - 0.07, -0.6, 0.14, 1.2)
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill(); ctx.reset_clip()
    # sengat
    ctx.move_to(0.58, -0.05); ctx.line_to(0.78, 0); ctx.line_to(0.58, 0.07); ctx.close_path()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    # kepala
    ctx.arc(-0.65, -0.05, 0.3, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY2)); ctx.fill()
    for ax in (-0.75, -0.6):
        ctx.move_to(ax, -0.3); ctx.line_to(ax - 0.12, -0.55)
        ctx.set_source_rgba(*hexc(NAVY2)); ctx.set_line_width(0.05); ctx.stroke()
        ctx.arc(ax - 0.12, -0.57, 0.05, 0, 2 * math.pi); ctx.fill()
    ctx.arc(-0.73, -0.1, 0.08, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.arc(-0.75, -0.1, 0.04, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    ctx.arc(-0.68, 0.05, 0.1, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgba(1, 1, 1)
    ctx.set_line_width(0.04); ctx.stroke()
    ctx.restore()

def germ(ctx, x, y, r, gt, a=1.0, mood="evil", shrink=0.0):
    if a <= 0 or r <= 1: return
    rr = r * (1 - 0.45 * shrink)
    ctx.save(); ctx.translate(x, y)
    col = GERM if shrink < 0.5 else "#A9B98F"
    # duri
    for k in range(10):
        ang = k * 2 * math.pi / 10 + 0.2 * math.sin(gt * 3)
        ctx.move_to(math.cos(ang) * rr * 0.9, math.sin(ang) * rr * 0.9)
        ctx.line_to(math.cos(ang) * rr * 1.35, math.sin(ang) * rr * 1.35)
        ctx.set_source_rgba(*hexc(GERM_D, a)); ctx.set_line_width(rr * 0.12); ctx.stroke()
        ctx.arc(math.cos(ang) * rr * 1.4, math.sin(ang) * rr * 1.4, rr * 0.11, 0, 2 * math.pi); ctx.fill()
    ctx.move_to(rr, 0)
    for k in range(1, 41):
        ang = k * 2 * math.pi / 40
        rad = rr * (1 + 0.06 * math.sin(ang * 6 + gt * 4)) * (1 - 0.25 * shrink * abs(math.sin(ang * 3)))
        ctx.line_to(math.cos(ang) * rad, math.sin(ang) * rad)
    ctx.close_path(); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    # wajah
    ctx.set_source_rgba(*hexc(NAVY1, a))
    for ex in (-0.32, 0.32):
        ctx.arc(ex * rr, -0.1 * rr, 0.12 * rr, 0, 2 * math.pi); ctx.fill()
    ctx.set_line_width(rr * 0.09); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "evil":
        for ex in (-1, 1):
            ctx.move_to(ex * 0.5 * rr, -0.4 * rr); ctx.line_to(ex * 0.15 * rr, -0.25 * rr); ctx.stroke()
        ctx.arc(0, 0.15 * rr, 0.25 * rr, 0.1 * math.pi, 0.9 * math.pi); ctx.stroke()
    else:
        ctx.arc(0, 0.5 * rr, 0.22 * rr, 1.15 * math.pi, 1.85 * math.pi); ctx.stroke()
    ctx.restore()

def water(ctx, x, y, r, a=1.0):
    if a <= 0: return
    draw_drop(ctx, x, y, r, a, CYAN)
    ctx.arc(x - r * 0.35, y - r * 0.2, r * 0.18, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.fill()

def pyramid(ctx, x, y, s, a=1.0):
    ctx.move_to(x - s, y); ctx.line_to(x, y - s * 0.95); ctx.line_to(x + s, y); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND, a)); ctx.fill()
    ctx.move_to(x, y - s * 0.95); ctx.line_to(x + s, y); ctx.line_to(x + s * 0.15, y); ctx.close_path()
    ctx.set_source_rgba(*hexc(SAND_D, a)); ctx.fill()
    for k in range(1, 5):
        yy = y - s * 0.95 * k / 5; hw = s * (1 - k / 5)
        ctx.move_to(x - hw, yy); ctx.line_to(x + hw, yy)
        ctx.set_source_rgba(*hexc(SAND_D, 0.6 * a)); ctx.set_line_width(4); ctx.stroke()

def sparkles(ctx, gt, cx, cy, rad, n=6, a=1.0, col=YELLOW):
    for k in range(n):
        ang = k * 2 * math.pi / n + gt * 0.6
        px = cx + rad * math.cos(ang); py = cy + rad * 0.8 * math.sin(ang)
        sz = 14 + 8 * math.sin(gt * 5 + k)
        ctx.move_to(px, py - sz); ctx.line_to(px + sz * 0.3, py - sz * 0.3); ctx.line_to(px + sz, py)
        ctx.line_to(px + sz * 0.3, py + sz * 0.3); ctx.line_to(px, py + sz); ctx.line_to(px - sz * 0.3, py + sz * 0.3)
        ctx.line_to(px - sz, py); ctx.line_to(px - sz * 0.3, py - sz * 0.3); ctx.close_path()
        ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def calendar(ctx, x, y, s, txt, a=1.0, rot=0.0):
    """Jam pasir (simbol waktu yang sangat lama)."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a * s / 100, a * s / 100)
    for yy in (-105, 105):
        rounded_rect(ctx, -70, yy - 12, 140, 24, 10); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
    ctx.move_to(-55, -93); ctx.curve_to(-55, -30, -8, -15, -8, 0); ctx.curve_to(-8, 15, -55, 30, -55, 93)
    ctx.line_to(55, 93); ctx.curve_to(55, 30, 8, 15, 8, 0); ctx.curve_to(8, -15, 55, -30, 55, -93); ctx.close_path()
    ctx.set_source_rgba(*hexc(GLASS, 0.45)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-38, -60); ctx.curve_to(-30, -30, -8, -18, 0, -8); ctx.curve_to(8, -18, 30, -30, 38, -60); ctx.close_path()
    ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    ctx.move_to(-48, 90); ctx.curve_to(-30, 45, 30, 45, 48, 90); ctx.close_path(); ctx.fill()
    ctx.move_to(0, -5); ctx.line_to(0, 60); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(YELLOW)); ctx.stroke()
    ctx.restore()

def hook_scene(ctx, gt, mood, extra=1.0):
    sparkles(ctx, gt, W / 2 - 40, 760, 330, 7, 0.9)
    jar(ctx, W / 2 - 40, 790 + 12 * math.sin(gt * 2), 300, gt, mood)
    calendar(ctx, 810, 520 + 10 * math.sin(gt * 3), 95, "3.000+", extra, rot=0.08 * math.sin(gt * 2))
    label(ctx, "?", 130, 520 + 12 * math.sin(gt * 5 + 1.5), 120, PINK, extra)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt, "happy")

def s2(ctx, t, gt):
    p = ease_in_out(prog(t, B2 - 0.3, B2 + 0.4)) if B2 < 100 else 0
    # sebelum B2: toples besar + pil MADU!; setelah B2: piramida + toples kuno
    if p < 1:
        a = 1 - p
        sparkles(ctx, gt, W / 2 - 40, 760, 330, 7, 0.9 * a)
        ctx.push_group()
        jar(ctx, W / 2 - 40, 800 + 10 * math.sin(gt * 2), 280, gt, "happy")
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)
        pill(ctx, "MADU!", W / 2 - 40, 400, 64, YELLOW, ease_back(prog(t, 0.1, 0.5)) * a, rot=0.05 * math.sin(gt * 3))
    if p > 0:
        ctx.push_group()
        # padang pasir
        ctx.move_to(0, 1060)
        for k in range(0, W + 60, 60): ctx.line_to(k, 1060 + 14 * math.sin(k * 0.015 + 1))
        ctx.line_to(W, 1220); ctx.line_to(0, 1220); ctx.close_path(); ctx.set_source_rgba(*hexc(SAND)); ctx.fill()
        pyramid(ctx, 300, 1070, 260)
        pyramid(ctx, 640, 1070, 180)
        # toples kuno (tanah liat) dengan madu
        ox, oy = 700, 900 + 6 * math.sin(gt * 2)
        ctx.save(); ctx.translate(ox, oy)
        ctx.move_to(-60, -110); ctx.curve_to(-140, -40, -140, 110, -60, 130)
        ctx.line_to(60, 130); ctx.curve_to(140, 110, 140, -40, 60, -110); ctx.close_path()
        ctx.set_source_rgba(*hexc("#B5673A")); ctx.fill()
        rounded_rect(ctx, -70, -140, 140, 40, 12); ctx.set_source_rgba(*hexc("#8E4C27")); ctx.fill()
        ctx.save(); ctx.translate(0, -140); ctx.scale(1, 0.3); ctx.arc(0, 0, 58, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(HONEY)); ctx.fill()
        ctx.move_to(50, -138); ctx.curve_to(62, -120, 70, -100, 66, -80)
        ctx.set_source_rgba(*hexc(HONEY)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        for k in range(3):
            ctx.move_to(-110, -20 + k * 45); ctx.line_to(110, -20 + k * 45)
            ctx.set_source_rgba(*hexc("#8E4C27")); ctx.set_line_width(5); ctx.stroke()
        face(ctx, 0, 30, 170, gt, "happy")
        ctx.restore()
        sparkles(ctx, gt, ox, oy, 190, 5, 1.0)
        calendar(ctx, 300, 500 + 8 * math.sin(gt * 3), 90, "3.000+", ease_back(prog(t, B2, B2 + 0.5)), rot=-0.06)
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(p)

def s3(ctx, t, gt):
    cx, cy = W / 2 - 40, 820
    # bunga/sarang: sel heksagon nektar
    for (hx, hy) in ((-1, 0), (0, 0), (1, 0), (-0.5, 0.87), (0.5, 0.87)):
        x = cx + hx * 170; y = cy + hy * 170
        hexagon(ctx, x, y, 95)
        ctx.set_source_rgba(*hexc(HONEY_D)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(10); ctx.stroke()
        ctx.arc(x, y, 60, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(HONEY, 0.9)); ctx.fill()
    # uap air naik
    k2 = prog(t, B2, B2 + 0.4) if B2 < 100 else 0
    for k in range(8):
        u = (gt * 0.5 + k * 0.125) % 1
        x = cx - 260 + k * 75 + 15 * math.sin(gt * 3 + k)
        y = cy - 60 - u * 360
        water(ctx, x, y, 16 * (1 - 0.5 * u), (0.35 + 0.65 * k2) * (1 - u))
    # lebah mengipas
    bee(ctx, cx - 210, 470 + 15 * math.sin(gt * 3), 110, gt)
    bee(ctx, cx + 230, 520 + 15 * math.sin(gt * 3 + 1.3), 95, gt + 0.3)
    pill(ctx, "air ±18%", 790, 1120, 40, CYAN, ease_back(prog(t, B2 + 0.4, B2 + 0.8)) if B2 < 100 else 0)

def s4(ctx, t, gt):
    cx, cy = W / 2 - 40, 790
    jar(ctx, cx, cy + 8 * math.sin(gt * 2), 250, gt, "happy")
    after = B2 < 100 and t > B2
    for k, (gx, gy) in enumerate(((180, 500), (760, 560), (150, 1020), (790, 1040))):
        ph = gt * 2 + k
        sh = prog(t, B2 - 0.2, B2 + 0.6) if B2 < 100 else 0
        x = gx + 10 * math.sin(ph); y = gy + 10 * math.cos(ph)
        germ(ctx, x, y, 62, gt, 1.0, "sad" if sh > 0.3 else "evil", sh)
        # tetes air ditarik dari kuman ke toples
        u = (gt * 0.8 + k * 0.25) % 1
        wx = x + (cx - x) * u; wy = y + (cy - y) * u
        water(ctx, wx, wy, 16 * (1 - u * 0.6), 0.9 * (1 - u))
    if after:
        pill(ctx, "kering!", 640, 400, 46, PINK, ease_back(prog(t, B2, B2 + 0.4)), rot=0.06 * math.sin(gt * 3))

def s5(ctx, t, gt):
    cx, cy = 330, 820
    jar(ctx, cx, cy + 8 * math.sin(gt * 2), 230, gt, "happy")
    # pH meter
    mx, my = 760, 600
    rounded_rect(ctx, mx - 140, my - 150, 280, 300, 30); ctx.set_source_rgba(*hexc(NAVY2)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(6); ctx.stroke()
    rounded_rect(ctx, mx - 115, my - 120, 230, 90, 14); ctx.set_source_rgba(*hexc(GREEN)); ctx.fill()
    ph = 3.0 + 1.0 * (0.5 + 0.5 * math.sin(gt * 1.5))
    set_font(ctx, 50); txt = f"pH {ph:.1f}".replace(".", ","); e = ctx.text_extents(txt)
    ctx.move_to(mx - e.x_advance / 2, my - 55); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(txt)
    label(ctx, "ASAM", mx, my + 60, 46, YELLOW, 1)
    ctx.move_to(mx, my + 150); ctx.line_to(mx, my + 330)
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(14); ctx.stroke()
    # H2O2 dari enzim lebah
    a2 = prog(t, B2, B2 + 0.4) if B2 < 100 else 0
    if a2 > 0:
        bee(ctx, 530, 420 + 12 * math.sin(gt * 3), 80, gt)
        for k in range(3):
            u = (gt * 0.45 + k / 3) % 1
            x = 470 - u * 140; y = 440 + u * 110 + 15 * math.sin(gt * 3 + k)
            pill(ctx, "H2O2", x, y, 36, CYAN, a2 * min(1, (1 - u) * 3))

def s6(ctx, t, gt):
    cx, cy = W / 2 - 40, 820
    open_ = B2 < 100 and t > B2
    lid = 1.0 - ease_in_out(prog(t, B2, B2 + 0.5)) if B2 < 100 else 1.0
    jar(ctx, cx, cy, 260, gt, "shock" if open_ else "happy", lid=lid, wet=prog(t, B2 + 0.6, B2 + 1.2) if B2 < 100 else 0)
    if not open_:
        # gembok / centang aman
        pill(ctx, "RAPAT = AWET", cx, 400, 48, GREEN, ease_back(prog(t, 0.1, 0.5)))
    else:
        a = prog(t, B2 + 0.3, B2 + 0.6)
        for k in range(5):
            u = (gt * 0.9 + k * 0.2) % 1
            water(ctx, cx - 120 + k * 60, 380 + u * 260, 20, a * (1 - u * 0.3))
        # gelembung fermentasi
        f = prog(t, B2 + 0.8, B2 + 1.3)
        for k in range(7):
            u = (gt * 0.7 + k * 0.14) % 1
            ctx.arc(cx - 150 + k * 50, cy + 160 - u * 220, 9 + (k % 3) * 4, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.8 * f * (1 - u)); ctx.set_line_width(4); ctx.stroke()
        germ(ctx, 170, 1050, 48, gt, f, "evil")
        germ(ctx, 760, 1010, 42, gt + 1, f, "evil")

def s7(ctx, t, gt):
    hook_scene(ctx, gt, "happy", extra=prog(t, B2, B2 + 0.3) if B2 < 100 else 0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Makanan apa yang bisa awet sampai RIBUAN tahun? Jawabannya: MADU! 🍯

Arkeolog menemukan pot berisi madu di makam Mesir kuno, umurnya ribuan tahun, dan madunya masih awet. 🏺

Rahasianya: kadar air madu sangat rendah (sekitar 18%). Lebah mengeringkan nektar dengan mengipaskan sayapnya. Gula yang sangat pekat menyedot air dari kuman, jadi kuman nggak bisa hidup. Madu juga asam (pH sekitar 3–4,5) dan mengandung sedikit hidrogen peroksida dari enzim lebah. 🐝

🧠 Fakta bonus: madu yang mengkristal BUKAN berarti basi. Itu proses alami, cukup rendam toplesnya di air hangat supaya cair lagi.

💡 Tips: simpan madu dalam wadah tertutup rapat dan pakai sendok kering. Kalau kemasukan air, madu bisa berfermentasi dan rusak.

👉 Kamu biasanya makan madu pakai apa? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta madu 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktamakanan #madu #lebah #faktasains"""
