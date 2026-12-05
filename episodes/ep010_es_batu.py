"""Episode 010 — Kenapa es batu mengapung.
Sumber: Lumen Learning CHEM101 "The Structure of Ice" (kebanyakan zat: padatan lebih padat dari cairannya, air
berbeda; ikatan hidrogen membentuk jaringan heksagonal dengan ruang kosong; massa jenis 0 °C cair 0,9998 vs es
0,9168 g/cm3 → volume bertambah ±9%; air paling padat ±4 °C; kolam/danau membeku dari permukaan, air tetap cair di
bawah es sehingga ikan bisa bertahan); WorldAtlas "Why Does Ice Float" (solids umumnya lebih padat, air pengecualian;
ruang kosong di cincin heksagonal; es ±917 kg/m3, 8–9% kurang padat; ±91,7% es di air tawar berada di bawah
permukaan; ikan & hewan air bertahan di air cair di bawah es); Penn State MATSE 81 (struktur heksagonal teratur
kurang padat dari air cair; zat lain seperti argon padat tenggelam); Britannica "Why does water freeze from the top
down" (massa jenis naik sampai 4 °C, air mendekati 0 °C naik ke atas).
"""
from kf_lib import *

TITLE = "Kenapa Es Batu Bisa Mengapung?"
SLUG = "010-es-batu"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sains sehari-hari"

LINES = [
 "Kenapa es batu, bisa mengapung di air?",
 "Padahal, kebanyakan benda jadi lebih padat saat membeku. Air, justru kebalikannya!",
 "Saat membeku, molekul air membentuk pola segi enam, yang banyak ruang kosongnya.",
 "Volumenya bertambah sekitar sembilan persen, jadi es lebih ringan dari air.",
 "Makanya, danau membeku dari atas, dan ikan tetap bisa hidup di air bawahnya.",
 "Tapi, sekitar sembilan puluh persen bagian es, tetap ada di bawah permukaan air.",
 "Kirim ke temanmu, dan follow ya. Jadi, kalau ada yang nanya,",
]
MIN_DUR = [3.2, 4.4, 4.4, 4.2, 4.4, 4.2, 4.0]

TEXTS = [
 [(0, ["Kenapa *es* *batu*", "bisa *mengapung?*"])],
 [(0, ["Kebanyakan benda", "*lebih* *padat* saat beku"]), (0.55, ["Air justru", "*kebalikannya!*"])],
 [(0, ["Molekul air bentuk", "pola *segi* *enam*"]), (0.55, ["Banyak *ruang* *kosong!*"])],
 [(0, ["Volume es *bertambah*", "sekitar *9%*"]), (0.5, ["Es jadi *lebih* *ringan*", "dari air!"])],
 [(0, ["Danau membeku", "dari *atas*"]), (0.5, ["*Ikan* tetap hidup", "di *bawahnya!*"])],
 [(0, ["Tapi, *±90%* bagian es"]), (0.4, ["tetap di *bawah*", "*permukaan* air!"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Jadi, kenapa *es* *batu*", "bisa *mengapung?*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta es teh!"

ICE = "#DDF5FB"; ICE_D = "#9ED8E8"; WATER = "#2F8FD8"; WATER_D = "#1C5FA8"
OIL = "#B565A7"; OIL_D = "#7E3F74"; FISH = "#FF9F43"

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
    blink = (gt % 3.1) < 0.12
    for ex in (-0.28, 0.28):
        if blink:
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s)
            ctx.move_to(x + (ex - 0.08) * s, y); ctx.line_to(x + (ex + 0.08) * s, y); ctx.stroke()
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

def cube(ctx, x, y, s, gt, mood="happy", rot=0.0, col=ICE, col_d=ICE_D, a=1.0):
    """Kubus kartun (es batu). (x,y)=pusat, s=sisi."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.push_group()
    d = 0.18 * s
    # sisi atas & kanan (efek 3D)
    ctx.move_to(-s / 2, -s / 2); ctx.line_to(-s / 2 + d, -s / 2 - d); ctx.line_to(s / 2 + d, -s / 2 - d)
    ctx.line_to(s / 2, -s / 2); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.move_to(s / 2, -s / 2); ctx.line_to(s / 2 + d, -s / 2 - d); ctx.line_to(s / 2 + d, s / 2 - d)
    ctx.line_to(s / 2, s / 2); ctx.close_path(); ctx.set_source_rgba(*hexc(col_d)); ctx.fill()
    rounded_rect(ctx, -s / 2, -s / 2, s, s, 0.1 * s); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(0.035 * s); ctx.stroke()
    # kilap
    ctx.move_to(-s / 2 + 0.14 * s, -s / 2 + 0.16 * s); ctx.line_to(-s / 2 + 0.14 * s, -s / 2 + 0.45 * s)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    face(ctx, 0.04 * s, 0.02 * s, 0.75 * s, gt, mood)
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()

def water_top(gt, x0, x1, y, amp=8, n=24, ph=0.0):
    return [(x0 + (x1 - x0) * k / n, y + amp * math.sin(gt * 3 + k * 0.8 + ph)) for k in range(n + 1)]

def glass(ctx, cx, top, bottom, w, level, gt, liquid=WATER, inner=None, inner_args=None, under_a=0.5):
    """Gelas berisi cairan. inner(ctx) digambar di antara cairan dan lapisan bawah-air (agar tampak terendam)."""
    x0, x1 = cx - w / 2, cx + w / 2
    # badan gelas
    rounded_rect(ctx, x0, top, w, bottom - top, 30); ctx.set_source_rgba(*hexc(WHITE, 0.12)); ctx.fill()
    pts = water_top(gt, x0 + 8, x1 - 8, level)
    def liquid_path():
        ctx.move_to(x0 + 8, bottom - 8)
        for (px, py) in pts: ctx.line_to(px, py)
        ctx.line_to(x1 - 8, bottom - 8); ctx.close_path()
    ctx.save(); rounded_rect(ctx, x0 + 8, top, w - 16, bottom - top - 8, 24); ctx.clip()
    liquid_path(); ctx.set_source_rgba(*hexc(liquid, 0.85)); ctx.fill()
    ctx.restore()
    if inner: inner(*inner_args)
    # lapisan cairan di depan benda (bagian terendam jadi kebiruan)
    ctx.save(); rounded_rect(ctx, x0 + 8, top, w - 16, bottom - top - 8, 24); ctx.clip()
    liquid_path(); ctx.set_source_rgba(*hexc(liquid, under_a)); ctx.fill()
    ctx.move_to(*pts[0])
    for (px, py) in pts[1:]: ctx.line_to(px, py)
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    rounded_rect(ctx, x0, top, w, bottom - top, 30)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(x0 + 30, top + 40); ctx.line_to(x0 + 30, bottom - 60)
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def h2o(ctx, x, y, r, ang, a=1.0):
    for s in (-1, 1):
        aa = ang + s * 0.92
        ctx.arc(x + math.cos(aa) * r * 1.05, y + math.sin(aa) * r * 1.05, r * 0.55, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    ctx.arc(x - r * 0.3, y - r * 0.3, r * 0.25, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.fill()

def sparkles(ctx, gt, cx, cy, rad, n=6, a=1.0, col=CYAN):
    for k in range(n):
        ang = k * 2 * math.pi / n + gt * 0.6
        px = cx + rad * math.cos(ang); py = cy + rad * 0.8 * math.sin(ang)
        sz = 14 + 8 * math.sin(gt * 5 + k)
        ctx.move_to(px, py - sz); ctx.line_to(px + sz * 0.3, py - sz * 0.3); ctx.line_to(px + sz, py)
        ctx.line_to(px + sz * 0.3, py + sz * 0.3); ctx.line_to(px, py + sz); ctx.line_to(px - sz * 0.3, py + sz * 0.3)
        ctx.line_to(px - sz, py); ctx.line_to(px - sz * 0.3, py - sz * 0.3); ctx.close_path()
        ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def fish(ctx, x, y, s, gt, dirn=1, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(dirn * s, s)
    ctx.push_group()
    wag = 0.25 * math.sin(gt * 8)
    ctx.move_to(-0.55, 0); ctx.line_to(-1.0, -0.4 + wag); ctx.line_to(-1.0, 0.4 + wag); ctx.close_path()
    ctx.set_source_rgba(*hexc(FISH)); ctx.fill()
    ctx.save(); ctx.scale(1, 0.62); ctx.arc(0, 0, 0.65, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(FISH)); ctx.fill()
    ctx.move_to(-0.1, -0.38); ctx.line_to(0.15, -0.62); ctx.line_to(0.3, -0.35); ctx.close_path(); ctx.fill()
    ctx.arc(0.3, -0.08, 0.12, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.arc(0.33, -0.08, 0.06, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
    ctx.arc(0.42, 0.12, 0.12, 0.1 * math.pi, 0.8 * math.pi); ctx.set_line_width(0.05); ctx.stroke()
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()

def snow(ctx, gt, x0, x1, y0, y1, n=8, a=1.0):
    for k in range(n):
        u = (gt * 0.25 + k / n) % 1
        x = x0 + (x1 - x0) * ((k * 0.37) % 1) + 20 * math.sin(gt * 2 + k)
        y = y0 + (y1 - y0) * u
        snowflake(ctx, x, y, 16, gt + k)
        ctx.set_source_rgba(1, 1, 1, 0.85 * a * min(1, (1 - u) * 4)); ctx.set_line_width(4); ctx.stroke()

def hook_scene(ctx, gt, extra=1.0, mood="happy"):
    sparkles(ctx, gt, W / 2 - 40, 800, 360, 7, 0.8)
    cx = W / 2 - 40
    bob = 10 * math.sin(gt * 2.2)
    def ins():
        cube(ctx, cx, 680 + bob, 230, gt, mood, rot=0.06 * math.sin(gt * 1.7))
    glass(ctx, cx, 470, 1150, 520, 590, gt, inner=ins, inner_args=(), under_a=0.32)
    label(ctx, "?", 160, 560 + 12 * math.sin(gt * 5 + 1.5), 130, YELLOW, extra)
    label(ctx, "?", 790, 520 + 12 * math.sin(gt * 5), 100, PINK, extra)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    # kiri: benda lain (padatnya tenggelam); kanan: es mengapung
    lx, rx = 280, 680
    sink = ease_in_out(prog(t, 0.3, 1.8))
    def ins_l():
        cube(ctx, lx, 700 + sink * 300, 150, gt, "sad", col=OIL, col_d=OIL_D)
    glass(ctx, lx, 560, 1140, 340, 640, gt, liquid=OIL, inner=ins_l, inner_args=(), under_a=0.35)
    label(ctx, "ZAT LAIN", lx, 500, 48, WHITE, 1)
    # panah turun
    ctx.save(); ctx.translate(lx + 200, 820 + 15 * math.sin(gt * 4))
    ctx.move_to(0, -60); ctx.line_to(0, 40); ctx.set_source_rgba(*hexc(PINK)); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-28, 20); ctx.line_to(0, 60); ctx.line_to(28, 20); ctx.close_path(); ctx.fill(); ctx.restore()
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0
    bob = 8 * math.sin(gt * 2.2)
    def ins_r():
        cube(ctx, rx, 720 + bob, 150, gt, "happy", rot=0.06 * math.sin(gt * 1.7))
    glass(ctx, rx, 560, 1140, 340, 660, gt, inner=ins_r, inner_args=(), under_a=0.32)
    label(ctx, "AIR", rx, 500, 48, CYAN, 1)
    pill(ctx, "KEBALIKANNYA!", W / 2 - 40, 420, 50, YELLOW, ease_back(a2), rot=-0.04 + 0.03 * math.sin(gt * 3))

def hex_vertices(cx, cy, R, cols, rows):
    pts = set(); centers = []
    dx = R * math.sqrt(3); dy = R * 1.5
    for r in range(rows):
        for c in range(cols):
            x = cx + (c - (cols - 1) / 2) * dx + (dx / 2 if r % 2 else 0)
            y = cy + (r - (rows - 1) / 2) * dy
            centers.append((x, y))
            for k in range(6):
                a = math.pi / 6 + k * math.pi / 3
                pts.add((round(x + R * math.cos(a)), round(y + R * math.sin(a))))
    return sorted(pts), centers

HEX_PTS, HEX_CENTERS = hex_vertices(440, 800, 120, 3, 3)
_rng = random.Random(7)
JUMBLE = [(440 + _rng.uniform(-260, 260), 800 + _rng.uniform(-230, 230), _rng.uniform(0, 6.28)) for _ in HEX_PTS]

def s3(ctx, t, gt):
    p = ease_in_out(prog(t, 0.5, 2.0))
    # ikatan heksagonal (muncul saat tersusun)
    if p > 0.6:
        a = prog(p, 0.6, 1.0)
        for (hx, hy) in HEX_CENTERS:
            hexagon(ctx, hx, hy, 120)
            ctx.set_source_rgba(*hexc(CYAN, 0.7 * a)); ctx.set_line_width(5); ctx.set_dash([14, 12]); ctx.stroke()
        ctx.set_dash([])
    # ruang kosong berkilau
    a2 = prog(t, B2, B2 + 0.4) if B2 < 100 else 0
    if a2 > 0:
        for k, (hx, hy) in enumerate(HEX_CENTERS):
            r = 55 + 6 * math.sin(gt * 4 + k)
            ctx.arc(hx, hy, r, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(YELLOW, 0.22 * a2)); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc(YELLOW, 0.9 * a2)); ctx.set_line_width(4); ctx.set_dash([8, 8]); ctx.stroke()
            ctx.set_dash([])
    for k, ((vx, vy), (jx, jy, ja)) in enumerate(zip(HEX_PTS, JUMBLE)):
        jx2 = jx + 25 * math.sin(gt * 3 + k); jy2 = jy + 25 * math.cos(gt * 2.6 + k * 1.3)
        x = jx2 + (vx - jx2) * p; y = jy2 + (vy - jy2) * p
        ang = ja + gt * 2 * (1 - p) - math.pi / 2 * p
        h2o(ctx, x, y, 26, ang)
    pill(ctx, "BEKU", 820, 470, 44, CYAN, ease_back(prog(t, 0.4, 0.8)), rot=0.05 * math.sin(gt * 3))
    snowflake(ctx, 820, 600, 40, gt * 0.8); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); ctx.stroke()

def s4(ctx, t, gt):
    # balok air (kiri) vs balok es (kanan) dengan massa sama
    base = 1080
    lx, rx, w = 280, 650, 260
    h_w = 380; grow = ease_in_out(prog(t, 0.4, 1.6)); h_i = h_w * (1 + 0.09 * grow) + 40 * grow
    # air
    rounded_rect(ctx, lx - w / 2, base - h_w, w, h_w, 24); ctx.set_source_rgba(*hexc(WATER)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); ctx.stroke()
    face(ctx, lx, base - h_w / 2, 170, gt, "happy")
    label(ctx, "AIR", lx, base + 80, 50, CYAN, 1)
    # es
    rounded_rect(ctx, rx - w / 2, base - h_i, w, h_i, 24); ctx.set_source_rgba(*hexc(ICE)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(rx - w / 2 + 30, base - h_i + 40); ctx.line_to(rx - w / 2 + 30, base - h_i + 140)
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    face(ctx, rx, base - h_i / 2, 170, gt, "happy")
    label(ctx, "ES", rx, base + 80, 50, WHITE, 1)
    # garis tinggi semula
    ctx.move_to(lx - w / 2, base - h_w); ctx.line_to(rx + w / 2 + 20, base - h_w)
    ctx.set_source_rgba(*hexc(YELLOW, 0.8)); ctx.set_line_width(4); ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])
    pill(ctx, "+9%", rx + 120, base - h_i - 30, 62, YELLOW, ease_back(prog(t, 1.2, 1.6)), rot=0.08)
    a2 = prog(t, B2, B2 + 0.4) if B2 < 100 else 0
    if a2 > 0:
        # bulu ringan melayang di atas es
        for k in range(3):
            u = (gt * 0.4 + k / 3) % 1
            ctx.arc(rx - 80 + k * 80, base - h_i - 40 - u * 140, 12, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, a2 * (1 - u)); ctx.fill()
        pill(ctx, "LEBIH RINGAN", W / 2 - 40, 450, 46, GREEN, ease_back(a2), rot=-0.04)

def s5(ctx, t, gt):
    x0, x1 = 90, 850; surf_y = 640; bottom = 1150
    # langit dingin + salju
    snow(ctx, gt, x0, x1, 400, surf_y - 20, 9)
    # air danau
    rounded_rect(ctx, x0, surf_y, x1 - x0, bottom - surf_y, 30)
    ctx.set_source_rgba(*hexc(WATER_D)); ctx.fill()
    # lapisan es tumbuh dari atas
    th = 30 + 90 * ease_in_out(prog(t, 0.3, 1.8))
    rounded_rect(ctx, x0, surf_y - 20, x1 - x0, th, 20); ctx.set_source_rgba(*hexc(ICE)); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(5); ctx.stroke()
    for k in range(5):
        cx = x0 + 80 + k * 150
        ctx.move_to(cx, surf_y - 10); ctx.line_to(cx + 50, surf_y - 10 + th * 0.5)
        ctx.set_source_rgba(*hexc(ICE_D)); ctx.set_line_width(4); ctx.stroke()
    pill(ctx, "ES", x0 + 120, surf_y - 60, 40, CYAN, ease_back(prog(t, 0.6, 1.0)))
    label(ctx, "4°C", x1 - 130, bottom - 40, 48, CYAN, 0.9)
    # ikan
    a2 = prog(t, B2 - 0.2, B2 + 0.3) if B2 < 100 else 0.0
    a_f = max(0.35, a2)
    for k, (fy, sp, ph) in enumerate(((880, 90, 0.0), (1010, 70, 2.0), (950, 110, 4.0))):
        xx = 470 + 270 * math.sin(gt * sp / 300 + ph)
        dirn = 1 if math.cos(gt * sp / 300 + ph) > 0 else -1
        fish(ctx, xx, fy + 12 * math.sin(gt * 3 + k), 70, gt + k, dirn, a_f)
    for k in range(4):
        u = (gt * 0.5 + k / 4) % 1
        ctx.arc(250 + k * 140, 1080 - u * 280, 8, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - u) * a2); ctx.set_line_width(3); ctx.stroke()

def s6(ctx, t, gt):
    x0, x1 = 60, 880; sea = 640; bottom = 1160
    cx = 460; bob = 8 * math.sin(gt * 1.8)
    # gunung es: puncak kecil, badan besar di bawah
    def berg(alpha):
        ctx.save(); ctx.translate(cx, sea + bob)
        ctx.move_to(-90, 0); ctx.line_to(-40, -110); ctx.line_to(10, -70); ctx.line_to(60, -130); ctx.line_to(110, 0)
        ctx.line_to(230, 120); ctx.line_to(260, 300); ctx.line_to(160, 470); ctx.line_to(-60, 480)
        ctx.line_to(-240, 360); ctx.line_to(-270, 160); ctx.line_to(-180, 60); ctx.close_path()
        ctx.set_source_rgba(*hexc(ICE, alpha)); ctx.fill_preserve()
        ctx.set_source_rgba(1, 1, 1, alpha); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
    rounded_rect(ctx, x0, sea, x1 - x0, bottom - sea, 30); ctx.set_source_rgba(*hexc(WATER_D)); ctx.fill()
    berg(1.0)
    ctx.save(); ctx.rectangle(x0, sea + bob, x1 - x0, bottom); ctx.clip()
    rounded_rect(ctx, x0, sea, x1 - x0, bottom - sea, 30); ctx.set_source_rgba(*hexc(WATER, 0.45)); ctx.fill()
    ctx.restore()
    face(ctx, cx + 10, sea + 230 + bob, 200, gt, "shock" if t > B2 else "happy")
    # garis permukaan
    pts = water_top(gt, x0, x1, sea, amp=6)
    ctx.move_to(*pts[0])
    for p_ in pts[1:]: ctx.line_to(*p_)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); ctx.stroke()
    # bracket bawah air
    ctx.move_to(720, sea + 20); ctx.line_to(740, sea + 20); ctx.line_to(740, sea + 480 + bob); ctx.line_to(720, sea + 480 + bob)
    ctx.set_source_rgba(*hexc(YELLOW, prog(t, 0.6, 1.0))); ctx.set_line_width(6); ctx.stroke()
    # tanda ±10% / ±90%
    pill(ctx, "±10%", 760, sea - 70, 42, WHITE, ease_back(prog(t, 0.3, 0.7)))
    a2 = prog(t, B2 - 0.3, B2 + 0.2) if B2 < 100 else 0
    pill(ctx, "±90%", 770, sea + 260, 54, YELLOW, ease_back(max(prog(t, 0.6, 1.0), a2)), rot=0.05 * math.sin(gt * 3))

def s7(ctx, t, gt):
    hook_scene(ctx, gt, extra=prog(t, B2, B2 + 0.3) if B2 < 100 else 0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Kenapa es batu bisa MENGAPUNG di air? 🧊

Kebanyakan zat jadi lebih padat saat membeku, jadi padatannya tenggelam di cairannya sendiri. Air justru kebalikannya! 😮

Saat membeku, molekul air saling terikat lewat ikatan hidrogen dan membentuk pola segi enam yang punya banyak ruang kosong. Akibatnya volume es bertambah sekitar 9%, sehingga es lebih ringan (kurang padat) daripada air. 💧

🧠 Fakta bonus: air paling padat di suhu sekitar 4°C. Karena itu danau membeku dari permukaan, sementara air di bawah es tetap cair, dan ikan bisa bertahan sepanjang musim dingin. 🐟

💡 Tahu nggak? Sekitar 90% bagian es yang mengapung justru ada di bawah permukaan air. Pantas disebut "puncak gunung es"!

👉 Kamu tim es batu banyak atau sedikit di es teh? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman pecinta es teh 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #esbatu #sainsseharihari #fisika"""
