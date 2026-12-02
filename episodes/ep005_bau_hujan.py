"""Episode 005 — Bau hujan (petrikor) itu sebenarnya bau apa?
Sumber: CSIRO "The smell of rain: how our scientists invented a new word" (Isabel Bear & Richard Thomas,
CSIRO Australia, Nature 1964, istilah 'petrichor'); Smithsonian Magazine "What Makes Rain Smell So Good?"
(geosmin dibuat bakteri tanah actinomycetes/Streptomyces; hidung manusia sangat peka terhadap geosmin);
Wikipedia "Petrichor" & "Geosmin"; MIT News 2015 "Rainfall can release aerosols" (Joung & Buie, Nature
Communications: tetes hujan menjebak gelembung udara kecil di permukaan tanah yang pecah dan melontarkan
aerosol pembawa aroma; aerosol paling banyak saat hujan ringan-sedang, lebih sedikit saat hujan deras);
Science News "Raindrops kick up soil chemicals".
"""
from kf_lib import *

TITLE = "Bau Hujan Itu Sebenarnya Bau Apa?"
SLUG = "005-bau-hujan"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Bumi & Cuaca"

LINES = [
 "Bau khas pas hujan turun, sebenarnya bau apa sih?",
 "Namanya petrikor! Istilah buatan dua ilmuwan Australia.",
 "Sumber utamanya, geosmin, zat yang dibuat bakteri kecil di dalam tanah.",
 "Pas tetes hujan jatuh ke tanah, gelembung udara kecil pecah, dan aromanya terlempar ke udara.",
 "Dan ternyata, hidung kita super peka sama geosmin. Sedikit aja, langsung kecium!",
 "Uniknya, hujan ringan malah melepas aroma lebih banyak, daripada hujan deras.",
 "Kirim ke teman yang suka bau hujan, dan follow ya. Jadi kalau ada yang nanya,",
]
MIN_DUR = [3.0, 4.2, 4.4, 5.0, 4.4, 4.4, 4.4]

TEXTS = [
 [(0, ["Bau *hujan* itu,", "sebenarnya bau *apa?*"])],
 [(0, ["Namanya *petrikor!*"]), (0.45, ["Istilah buatan ilmuwan", "*Australia,* tahun *1964*"])],
 [(0, ["Sumbernya: *geosmin*"]), (0.4, ["dibuat *bakteri*", "di dalam *tanah*"])],
 [(0, ["Tetes hujan jatuh", "ke *tanah...*"]), (0.4, ["*gelembung* kecil *pecah,*", "aromanya *terlempar!*"])],
 [(0, ["Hidung kita", "*super* *peka!*"]), (0.5, ["Sedikit aja,", "langsung *kecium!*"])],
 [(0, ["Hujan *ringan* melepas", "aroma *lebih* *banyak*"]), (0.5, ["daripada hujan *deras!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["Jadi kalau ada", "yang *nanya...*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman pecinta hujan!"

CLOUD = "#DDE6FF"; CLOUD_D = "#AFC0EE"; SOIL = "#8B5A3C"; SOIL_D = "#6A4029"; GRASS = "#6CC24A"
SKIN = "#F5C9A0"; AROMA = "#C9F27A"

# ---------- gambar ----------
def face(ctx, x, y, s, mood="happy", a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "happy":
        ctx.set_line_width(0.08)
        for ex in (-0.3, 0.3):
            ctx.arc(ex, 0, 0.11, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
        ctx.arc(0, 0.12, 0.16, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    elif mood == "sniff":
        ctx.set_line_width(0.08)
        for ex in (-0.3, 0.3):
            ctx.move_to(ex - 0.1, 0); ctx.line_to(ex + 0.1, 0); ctx.stroke()
        ctx.arc(0, 0.22, 0.07, 0, 2 * math.pi); ctx.fill()
    else:  # shock / bingung
        for ex in (-0.3, 0.3):
            ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.arc(ex, -0.02, 0.12, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, a); ctx.arc(ex + 0.04, -0.06, 0.04, 0, 2 * math.pi); ctx.fill()
        ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.arc(0, 0.25, 0.08, 0, 2 * math.pi); ctx.fill()
    for ex in (-0.5, 0.5):
        ctx.arc(ex, 0.15, 0.08, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55 * a); ctx.fill()
    ctx.restore()

def cloud(ctx, cx, cy, s, gt, mood="happy", a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy + 8 * math.sin(gt * 2)); ctx.scale(s, s)
    puffs = [(-0.75, 0.1, 0.45), (-0.3, -0.2, 0.6), (0.3, -0.25, 0.55), (0.78, 0.08, 0.42), (0, 0.18, 0.5)]
    for (x, y, r) in puffs:
        ctx.arc(x, y + 0.06, r, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc(CLOUD_D, a)); ctx.fill()
    for (x, y, r) in puffs:
        ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc(CLOUD, a)); ctx.fill()
    face(ctx, 0, 0.05, 0.75, mood, a)
    ctx.restore()

def ground(ctx, y, a=1.0, x0=0, x1=W, grass=True):
    if a <= 0: return
    ctx.rectangle(x0, y, x1 - x0, 1250 - y); ctx.set_source_rgba(*hexc(SOIL, a)); ctx.fill()
    random.seed(11)
    for _ in range(int((x1 - x0) / 30)):
        ctx.arc(random.uniform(x0 + 10, x1 - 10), random.uniform(y + 30, 1230), random.uniform(5, 12), 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(SOIL_D, a)); ctx.fill()
    if grass:
        ctx.set_source_rgba(*hexc(GRASS, a))
        x = x0
        while x < x1:
            ctx.move_to(x, y + 4); ctx.line_to(x + 9, y - 22); ctx.line_to(x + 18, y + 4); ctx.close_path()
            x += 20
        ctx.fill()
        ctx.rectangle(x0, y, x1 - x0, 10); ctx.fill()

def raindrops(ctx, gt, a, x0, x1, ytop, ybot, n=14, speed=1.3, seed=5):
    if a <= 0: return
    random.seed(seed)
    for _ in range(n):
        x = random.uniform(x0, x1); ph = (gt * speed + random.random()) % 1
        y = ytop + ph * (ybot - ytop)
        draw_drop(ctx, x, y, 16, a)

def aroma(ctx, x, y, h, gt, a, col=AROMA, ph=0.0):
    """Garis aroma bergelombang naik."""
    if a <= 0: return
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12)
    for k in range(3):
        xx = x + (k - 1) * 40
        ctx.move_to(xx, y)
        for i in range(1, 21):
            yy = y - h * i / 20
            ctx.line_to(xx + 14 * math.sin(i * 0.7 - gt * 5 + k + ph), yy)
        ctx.set_source_rgba(*hexc(col, a * 0.8)); ctx.stroke()
    ctx.restore()

def geosmin(ctx, x, y, r, a, rot=0.0):
    """Molekul geosmin kartun: dua cincin heksagon menyatu."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    dx = r * math.sqrt(3) / 2
    for cx in (-dx, dx):
        ctx.new_sub_path()
        for k in range(6):
            ang = math.pi / 6 + k * math.pi / 3
            px, py = cx + r * math.cos(ang), r * math.sin(ang)
            (ctx.move_to if k == 0 else ctx.line_to)(px, py)
        ctx.close_path()
    ctx.set_source_rgba(*hexc(GREEN, a * 0.35)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(GREEN, a)); ctx.set_line_width(max(3, r * 0.18)); ctx.stroke()
    ctx.arc(dx * 2.0, -r * 0.6, r * 0.22, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    ctx.restore()

def bacteria(ctx, x, y, s, gt, a=1.0, col=GREEN, mood="happy"):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.15 * math.sin(gt * 3 + x)); ctx.scale(s, s)
    # bentuk lonjong bercabang (filamen Streptomyces disederhanakan)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(col, a))
    ctx.set_line_width(0.22)
    ctx.move_to(0.6, 0); ctx.curve_to(1.0, -0.3, 1.2, 0.2, 1.5, -0.1); ctx.stroke()
    ctx.move_to(-0.6, 0.1); ctx.curve_to(-1.0, 0.4, -1.2, -0.1, -1.45, 0.2); ctx.stroke()
    ctx.save(); ctx.scale(1.0, 0.7); ctx.arc(0, 0, 0.75, 0, 2 * math.pi); ctx.restore()
    ctx.fill()
    face(ctx, 0, 0, 0.6, mood, a)
    ctx.restore()

def nose(ctx, cx, cy, s, gt, a=1.0, sniff=0.0):
    if a <= 0: return
    p = 1 + 0.05 * sniff * math.sin(gt * 14)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s * p, s)
    ctx.move_to(-0.15, -1.2)
    ctx.curve_to(-0.25, -0.4, -0.55, -0.1, -0.75, 0.25)
    ctx.curve_to(-0.95, 0.6, -0.6, 0.85, -0.3, 0.75)
    ctx.curve_to(-0.15, 0.95, 0.15, 0.95, 0.3, 0.75)
    ctx.curve_to(0.6, 0.85, 0.95, 0.6, 0.75, 0.25)
    ctx.curve_to(0.55, -0.1, 0.25, -0.4, 0.15, -1.2)
    ctx.close_path()
    ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#D99C74", a)); ctx.set_line_width(0.06); ctx.stroke()
    for ex in (-0.32, 0.32):
        ctx.save(); ctx.translate(ex, 0.62); ctx.scale(1.0, 0.55 + 0.25 * sniff * (0.5 + 0.5 * math.sin(gt * 14)))
        ctx.arc(0, 0, 0.14, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc("#7A4A33", a)); ctx.fill()
    ctx.arc(0.25, -0.2, 0.09, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.fill()
    ctx.restore()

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

def scientist(ctx, cx, cy, s, gt, a=1.0, hair="#2B2B3A", coat=WHITE, long_hair=False):
    """Tokoh ilmuwan generik (kartun sederhana, bukan potret)."""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy + 4 * math.sin(gt * 3 + cx)); ctx.scale(s, s)
    rounded_rect(ctx, -0.7, 0.7, 1.4, 1.5, 0.5); ctx.set_source_rgba(*hexc(coat, a)); ctx.fill()
    ctx.move_to(0, 0.75); ctx.line_to(0, 2.1); ctx.set_source_rgba(*hexc(CLOUD_D, a)); ctx.set_line_width(0.05); ctx.stroke()
    if long_hair:
        rounded_rect(ctx, -0.8, -0.3, 1.6, 1.2, 0.4); ctx.set_source_rgba(*hexc(hair, a)); ctx.fill()
    ctx.arc(0, 0, 0.7, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN, a)); ctx.fill()
    ctx.arc(0, -0.1, 0.74, math.pi * 1.02, math.pi * 1.98); ctx.close_path(); ctx.set_source_rgba(*hexc(hair, a)); ctx.fill()
    face(ctx, 0, 0.1, 0.7, "happy", a)
    ctx.restore()

def flask(ctx, x, y, s, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-0.18, -1); ctx.line_to(-0.18, -0.3); ctx.line_to(-0.7, 0.6); ctx.line_to(0.7, 0.6)
    ctx.line_to(0.18, -0.3); ctx.line_to(0.18, -1); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(0.07); ctx.stroke()
    ctx.move_to(-0.48, 0.25); ctx.line_to(0.48, 0.25); ctx.line_to(0.66, 0.56); ctx.line_to(-0.66, 0.56); ctx.close_path()
    ctx.set_source_rgba(*hexc(CYAN, a)); ctx.fill()
    for k in range(3):
        ph = (gt * 0.8 + k / 3) % 1
        ctx.arc(-0.1 + k * 0.1, -0.2 - ph * 0.9, 0.06 + 0.04 * ph, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(AROMA, a * (1 - ph))); ctx.fill()
    ctx.restore()

def sparkle(ctx, x, y, r, a, col=YELLOW):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, -r); ctx.curve_to(0, 0, 0, 0, r, 0); ctx.curve_to(0, 0, 0, 0, 0, r)
    ctx.curve_to(0, 0, 0, 0, -r, 0); ctx.curve_to(0, 0, 0, 0, 0, -r); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def rain_scene(ctx, gt, mood, qmarks=1.0, aroma_a=1.0):
    """Komposisi pembuka/penutup: awan, hujan, tanah, aroma, hidung."""
    ground(ctx, 1040)
    raindrops(ctx, gt, 1, 230, 700, 600, 1040, n=12)
    cloud(ctx, W / 2 - 70, 520, 230, gt, mood)
    for k, x in enumerate((300, 640)):
        aroma(ctx, x, 1030, 260, gt, aroma_a, ph=k)
    nose(ctx, 860, 860, 90, gt, 1, sniff=1)
    label(ctx, "?", 880, 470 + 12 * math.sin(gt * 5), 140, YELLOW, qmarks)
    label(ctx, "?", 140, 560 + 12 * math.sin(gt * 5 + 1.5), 110, PINK, qmarks)

# ---------- adegan ----------
def s1(ctx, t, gt):
    # hook: visual penuh sejak t=0
    rain_scene(ctx, gt, "shock")

def s2(ctx, t, gt):
    a1 = ease_back(prog(t, 0.0, 0.5))
    if a1 > 0:
        ctx.save(); ctx.translate(W / 2 - 40, 560); ctx.scale(a1, a1); ctx.rotate(0.03 * math.sin(gt * 3))
        label(ctx, "PETRIKOR", 0, 0, 130, YELLOW, 1)
        ctx.restore()
    for k in range(5):
        sparkle(ctx, 140 + k * 180, 420 + 25 * math.sin(gt * 3 + k), 20, prog(t, 0.3, 0.7) * (0.6 + 0.4 * math.sin(gt * 6 + k)),
                [YELLOW, CYAN, PINK, GREEN, YELLOW][k])
    ca = 1 - prog(t, B2 - 0.6, B2 - 0.2)
    if ca > 0:
        cloud(ctx, W / 2 - 40, 820, 170, gt, "happy", ca)
        raindrops(ctx, gt, ca, 330, 670, 920, 1180, n=6, seed=3)
    sa = ease_back(prog(t, B2 - 0.3, B2 + 0.2))
    scientist(ctx, 300, 820, 95 * sa, gt, 1 if sa > 0 else 0, hair="#5A3A2A", long_hair=True)
    scientist(ctx, 640, 820, 95 * ease_back(prog(t, B2 - 0.1, B2 + 0.4)), gt, 1 if prog(t, B2 - 0.1, B2 + 0.4) > 0 else 0)
    flask(ctx, 470, 1010, 90, gt, prog(t, B2, B2 + 0.4))
    pill(ctx, "1964", 840, 760, 60, PINK, ease_back(prog(t, B2 + 0.3, B2 + 0.7)), rot=0.08 * math.sin(gt * 3))

def s3(ctx, t, gt):
    # potongan tanah, bakteri membuat geosmin
    ground(ctx, 520, 1, 60, W - 160)
    for k, (bx, by) in enumerate(((240, 760), (560, 900), (780, 700), (380, 1080))):
        ba = ease_back(prog(t, 0.1 + k * 0.15, 0.5 + k * 0.15))
        bacteria(ctx, bx, by, 70 * ba, gt, 1 if ba > 0 else 0, [GREEN, CYAN, YELLOW, PINK][k])
    ga = prog(t, 0.3, 0.8)
    for k in range(7):
        ph = (gt * 0.35 + k / 7) % 1
        x = 160 + (k * 131) % 700 + 20 * math.sin(gt * 2 + k)
        y = 1100 - ph * 750
        geosmin(ctx, x, y, 26, ga * min(1, (1 - ph) * 2.5), rot=gt + k)
    ma = ease_back(prog(t, 0.0, 0.4))
    if ma > 0:
        ctx.save(); ctx.translate(820, 430); ctx.scale(ma, ma)
        rounded_rect(ctx, -150, -55, 300, 110, 30); ctx.set_source_rgba(*hexc(NAVY1, 0.85)); ctx.fill()
        geosmin(ctx, -80, 0, 30, 1, rot=0.2 * math.sin(gt * 2))
        set_font(ctx, 44); ctx.move_to(-20, 15); ctx.set_source_rgba(*hexc(GREEN)); ctx.show_text("geosmin")
        ctx.restore()
    label(ctx, "bakteri tanah", 450, 640, 50, WHITE, prog(t, B2, B2 + 0.4))

def s4(ctx, t, gt):
    # tetes hujan jatuh -> gelembung di tanah pecah -> aerosol terlempar
    ground(ctx, 900)
    T = max(B2, 1.2)
    fall = ease_in_out(prog(t, 0.0, T * 0.8))
    if t < T * 0.8 + 0.1:
        draw_drop(ctx, W / 2 - 40, 380 + fall * 470, 70, 1)
    # cipratan
    sp = prog(t, T * 0.8, T * 0.8 + 0.6)
    if 0 < sp < 1:
        for k in range(8):
            ang = math.pi + (k + 0.5) * math.pi / 8
            r = 40 + sp * 180
            draw_drop(ctx, W / 2 - 40 + r * math.cos(ang), 880 + r * math.sin(ang) * 0.6, 16, 1 - sp)
    # gelembung naik dari pori tanah lalu pecah
    for k in range(6):
        bx = 230 + k * 120
        st = T * 0.75 + k * 0.12
        ph = prog(t, st, st + 1.2)
        if 0 < ph < 1:
            y = 1080 - ph * 190
            ctx.arc(bx, y, 18 + 10 * ph, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill_preserve()
            ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(4); ctx.stroke()
        pp = prog(t, st + 1.2, st + 2.6)
        if 0 < pp < 1:
            for j in range(6):
                ang = -math.pi / 2 + (j - 2.5) * 0.35
                r = 30 + pp * 320
                geosmin(ctx, bx + r * math.cos(ang) * 0.6, 890 + r * math.sin(ang), 18, 1 - pp * 0.7, rot=gt * 2 + j)
            ctx.arc(bx, 890, 20 + pp * 40, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - pp)); ctx.set_line_width(5); ctx.stroke()
    label(ctx, "POP!", 300, 700 + 8 * math.sin(gt * 8), 70, YELLOW, prog(t, T + 0.8, T + 1.1) * (1 - prog(t, T + 2.6, T + 3.0)))
    label(ctx, "POP!", 760, 640 + 8 * math.sin(gt * 8 + 1), 60, CYAN, prog(t, T + 1.2, T + 1.5) * (1 - prog(t, T + 2.8, T + 3.2)))

def s5(ctx, t, gt):
    nose(ctx, W / 2 - 40, 720, 210, gt, 1, sniff=prog(t, 0.2, 0.6))
    # molekul tersedot ke lubang hidung
    for k in range(9):
        ph = (gt * 0.6 + k / 9) % 1
        sx = 120 + (k * 97) % 760; sy = 1150
        tx, ty = W / 2 - 40 + (-70 if k % 2 else 70), 860
        x = sx + (tx - sx) * ease_in_out(ph); y = sy + (ty - sy) * ease_in_out(ph)
        geosmin(ctx, x, y, 16, prog(t, 0.2, 0.6) * (1 - ph ** 3), rot=gt * 2 + k)
    ea = ease_back(prog(t, B2, B2 + 0.4))
    if ea > 0:
        label(ctx, "!", 790, 520 + 10 * math.sin(gt * 6), 180 * ea, YELLOW, 1)
        for k in range(4):
            sparkle(ctx, 210 + k * 30, 480 + k * 90, 26, ea * (0.6 + 0.4 * math.sin(gt * 7 + k)), [YELLOW, CYAN, PINK, GREEN][k])

def s6(ctx, t, gt):
    # hujan ringan vs deras
    ca = ease_back(prog(t, 0.0, 0.4))
    midx = (W - 150) / 2 + 30
    ctx.save(); ctx.rectangle(40, 380, midx - 60, 870); ctx.clip()
    ground(ctx, 1000, 1, 40, midx - 20)
    raindrops(ctx, gt, 1, 90, midx - 70, 560, 1000, n=4, speed=0.9, seed=2)
    cloud(ctx, (40 + midx - 20) / 2, 500, 120 * max(ca, 0.01), gt, "happy")
    for x in (150, 260, 370):
        aroma(ctx, x, 990, 300 * prog(t, 0.4, 1.4), gt, 1, ph=x)
    ctx.restore()
    ctx.save(); ctx.rectangle(midx + 20, 380, W - 150 - midx - 20 + 110, 870); ctx.clip()
    ground(ctx, 1000, 1, midx + 20, W - 40)
    raindrops(ctx, gt, 1, midx + 40, W - 80, 560, 1000, n=26, speed=2.2, seed=8)
    cloud(ctx, (midx + 20 + W - 40) / 2, 500, 120 * max(ca, 0.01), gt, "shock")
    aroma(ctx, (midx + 20 + W - 40) / 2, 990, 110 * prog(t, 0.4, 1.4), gt, 0.6)
    ctx.restore()
    ctx.move_to(midx, 400); ctx.line_to(midx, 1230); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(4); ctx.stroke()
    pill(ctx, "ringan", (40 + midx - 20) / 2, 1180, 46, GREEN, ease_back(prog(t, 0.2, 0.6)))
    pill(ctx, "deras", (midx + 20 + W - 40) / 2, 1180, 46, CYAN, ease_back(prog(t, 0.3, 0.7)))
    wa = ease_back(prog(t, B2, B2 + 0.4))
    if wa > 0:
        ctx.save(); ctx.translate(250, 420); ctx.scale(wa, wa)
        ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-22, 2); ctx.line_to(-5, 20); ctx.line_to(25, -18); ctx.stroke()
        ctx.restore()

def s7(ctx, t, gt):
    # kembali mirip frame pembuka (loop)
    rain_scene(ctx, gt, "happy" if t < B2 else "shock", qmarks=prog(t, B2, B2 + 0.3))

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Bau khas pas hujan turun itu sebenarnya bau apa sih? 🌧️👃

Namanya PETRIKOR (petrichor)! Istilah ini dibuat dua ilmuwan Australia, Isabel Joy Bear dan Richard Thomas, tahun 1964.

Sumber utama aromanya adalah geosmin, zat yang dibuat bakteri kecil di dalam tanah. Saat tetes hujan jatuh ke tanah, gelembung-gelembung udara kecil terjebak lalu pecah, dan melontarkan partikel super halus pembawa aroma ke udara. 💨

🧠 Hidung manusia super peka terhadap geosmin, jadi walau kadarnya sedikit banget, kita langsung bisa menciumnya! Uniknya lagi, penelitian MIT menemukan hujan ringan melepas aroma lebih banyak daripada hujan deras. 🤯

👉 Kamu suka bau hujan nggak? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang suka bau hujan 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #hujan #petrikor #cuaca #musimhujan"""
