"""Episode 004 — Arti "QR" di QR code + asal-usulnya.
Sumber: IEEE Spectrum ("How a Board Game and Skyscrapers Inspired the Development of the QR Code":
dibuat Masahiro Hara, Denso Wave, 1994, terinspirasi papan Go); ETHW / IEEE Milestone "QR (Quick Response)
Code, 1994" (QR = Quick Response, untuk pelacakan suku cadang otomotif, pola penanda posisi di 3 sudut
memungkinkan pembacaan cepat dari segala arah); Wikipedia "Masahiro Hara"; Keyence "What is a QR code?"
(koreksi galat level H memulihkan ±30% data yang rusak); EPO European Inventor Award 2014 (Hara & tim).
"""
from kf_lib import *

TITLE = "Huruf QR di QR Code Ternyata Artinya Ini!"
SLUG = "004-qr-code"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Teknologi"

LINES = [
 "Huruf QR di QR code, artinya apa sih?",
 "Jawabannya, Quick Response, alias respons cepat. Lahir di Jepang, tahun sembilan belas sembilan puluh empat.",
 "Awalnya buat melacak suku cadang mobil, karena barcode biasa, datanya terlalu sedikit.",
 "Penemunya, Masahiro Hara, dapat ide dari papan permainan Go, batu hitam putih di atas kotak-kotak.",
 "Tiga kotak di pojoknya, bikin kode bisa dipindai cepat, dari arah mana aja!",
 "Bahkan, QR code level tertinggi, tetap terbaca walau rusak sampai tiga puluh persen!",
 "Kirim ke teman yang hobi scan QR, dan follow ya. Jadi kalau ada yang nanya,",
]
MIN_DUR = [3.0, 5.0, 4.4, 5.0, 4.2, 4.4, 4.4]

TEXTS = [
 [(0, ["Huruf *QR* di QR code,", "artinya *apa* *sih?*"])],
 [(0, ["*Q*uick *R*esponse", "= *respons* *cepat*"]), (0.5, ["Lahir di *Jepang,*", "tahun *1994*"])],
 [(0, ["Awalnya buat lacak", "*suku* *cadang* *mobil*"]), (0.5, ["Data di barcode", "*terlalu* *sedikit*"])],
 [(0, ["Penemu: *Masahiro* *Hara*"]), (0.45, ["Idenya dari", "papan permainan *Go*"])],
 [(0, ["*3* *kotak* di pojok"]), (0.4, ["Bisa dipindai *cepat*", "dari *arah* *mana* *aja!*"])],
 [(0, ["Level tertinggi tetap", "*terbaca* walau rusak"]), (0.5, ["sampai *30%!*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.6, ["Jadi kalau ada", "yang *nanya...*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke teman hobi scan QR!"

DARK = "#16204A"; QWHITE = "#FFFFFF"; CARC = "#FF8A5B"; WOOD = "#E9B872"; WOOD_D = "#B9864A"

# pola modul 21x21 (Versi 1) — pola dekoratif, tidak menyandikan data apa pun
N = 21
random.seed(42)
_RAND = [[random.random() < 0.48 for _ in range(N)] for _ in range(N)]

def _finder_cell(r, c):
    for (r0, c0) in ((0, 0), (0, N - 7), (N - 7, 0)):
        if r0 <= r < r0 + 7 and c0 <= c < c0 + 7:
            rr, cc = r - r0, c - c0
            return True, (rr in (0, 6) or cc in (0, 6) or (2 <= rr <= 4 and 2 <= cc <= 4))
    for (r0, c0) in ((0, 0), (0, N - 8), (N - 8, 0)):  # pemisah putih
        if r0 <= r < r0 + 8 and c0 <= c < c0 + 8:
            return True, False
    return False, False

def module_on(r, c):
    f, v = _finder_cell(r, c)
    if f: return v
    if r == 6: return c % 2 == 0
    if c == 6: return r % 2 == 0
    return _RAND[r][c]

def qr(ctx, cx, cy, size, gt, a=1.0, face=True, mood="happy", reveal=1.0, hl=0.0, bite=0.0, wob=True):
    """QR code kartun. reveal 0..1 = modul muncul bertahap; hl = sorot 3 kotak pojok; bite = bagian rusak (0..1)."""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy + (6 * math.sin(gt * 3) if wob else 0))
    ctx.push_group()
    q = size / (N + 4); half = size / 2
    rounded_rect(ctx, -half, -half, size, size, q * 1.6); ctx.set_source_rgba(*hexc(QWHITE)); ctx.fill()
    for r in range(N):
        for c in range(N):
            if not module_on(r, c): continue
            if reveal < 1 and ((r * 7 + c * 13) % 29) / 29 > reveal and not _finder_cell(r, c)[0]: continue
            ctx.rectangle(-half + (c + 2) * q, -half + (r + 2) * q, q + 0.6, q + 0.6)
    ctx.set_source_rgba(*hexc(DARK)); ctx.fill()
    if hl > 0:
        for (r0, c0) in ((0, 0), (0, N - 7), (N - 7, 0)):
            x = -half + (c0 + 2) * q; y = -half + (r0 + 2) * q
            p = 1 + 0.08 * math.sin(gt * 8)
            ctx.save(); ctx.translate(x + 3.5 * q, y + 3.5 * q); ctx.scale(p, p)
            rounded_rect(ctx, -4.2 * q, -4.2 * q, 8.4 * q, 8.4 * q, q * 1.2)
            ctx.set_source_rgba(*hexc(YELLOW, hl)); ctx.set_line_width(q * 0.9); ctx.stroke()
            ctx.restore()
    if bite > 0:
        # sobekan di sudut kanan bawah (area data)
        ctx.set_operator(cairo.OPERATOR_CLEAR)
        R = size * 0.42 * bite
        ctx.move_to(half + 10, half + 10)
        for k in range(9):
            ang = math.pi + k * (math.pi / 2) / 8
            rr = R * (1 + 0.18 * (1 if k % 2 else -1))
            ctx.line_to(half + rr * math.cos(ang), half + rr * math.sin(ang))
        ctx.close_path(); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
    if face:
        fw = size * 0.36; fh = size * 0.28
        rounded_rect(ctx, -fw / 2, -fh / 2 + q, fw, fh, q * 1.5); ctx.set_source_rgba(*hexc(QWHITE)); ctx.fill()
        s = fh
        ctx.save(); ctx.translate(0, q); ctx.scale(s, s)
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        if mood == "happy":
            ctx.set_line_width(0.07)
            for ex in (-0.22, 0.22):
                ctx.arc(ex, -0.05, 0.08, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
            ctx.arc(0, 0.08, 0.13, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
        else:
            for ex in (-0.22, 0.22):
                ctx.set_source_rgba(*hexc(NAVY1)); ctx.arc(ex, -0.06, 0.09, 0, 2 * math.pi); ctx.fill()
                ctx.set_source_rgba(1, 1, 1); ctx.arc(ex + 0.03, -0.09, 0.03, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.arc(0, 0.2, 0.07, 0, 2 * math.pi); ctx.fill()
        for ex in (-0.36, 0.36):
            ctx.arc(ex, 0.1, 0.06, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.6); ctx.fill()
        ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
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

def aim(x, y, tx=W / 2 - 40, ty=760):
    return math.atan2(tx - x, -(ty - y))

def phone(ctx, x, y, s, rot, a=1.0, beam=0.0, gt=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if beam > 0:
        ctx.move_to(-0.35, -1.0); ctx.line_to(-1.1, -3.0); ctx.line_to(1.1, -3.0); ctx.line_to(0.35, -1.0); ctx.close_path()
        ctx.set_source_rgba(*hexc(CYAN, 0.25 * beam * a)); ctx.fill()
    rounded_rect(ctx, -0.55, -1.0, 1.1, 2.0, 0.18); ctx.set_source_rgba(*hexc(PURPLE, a)); ctx.fill()
    rounded_rect(ctx, -0.45, -0.85, 0.9, 1.6, 0.1); ctx.set_source_rgba(*hexc(NAVY2, a)); ctx.fill()
    ctx.arc(0, 0.88, 0.05, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.restore()

def barcode(ctx, cx, cy, w, h, a=1.0):
    if a <= 0: return
    rounded_rect(ctx, cx - w / 2 - 20, cy - h / 2 - 20, w + 40, h + 40, 14); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    random.seed(9); x = cx - w / 2
    while x < cx + w / 2 - 4:
        bw = random.choice([4, 4, 8, 12]); ctx.rectangle(x, cy - h / 2, bw, h)
        x += bw + random.choice([4, 6, 8])
    ctx.set_source_rgba(*hexc(DARK, a)); ctx.fill()

def gear(ctx, cx, cy, r, rot, col, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    n = 10
    for k in range(n):
        ctx.save(); ctx.rotate(k * 2 * math.pi / n); ctx.rectangle(-r * 0.16, -r * 1.22, r * 0.32, r * 0.4); ctx.restore()
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.arc(0, 0, r * 0.38, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY2, a)); ctx.fill()
    ctx.restore()

def car(ctx, cx, cy, s, gt, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    rounded_rect(ctx, -1.2, -0.2, 2.4, 0.7, 0.25); ctx.set_source_rgba(*hexc(CARC, a)); ctx.fill()
    rounded_rect(ctx, -0.7, -0.65, 1.3, 0.6, 0.25); ctx.set_source_rgba(*hexc(CARC, a)); ctx.fill()
    rounded_rect(ctx, -0.55, -0.55, 0.5, 0.38, 0.08); ctx.set_source_rgba(*hexc(CYAN, a)); ctx.fill()
    rounded_rect(ctx, 0.02, -0.55, 0.48, 0.38, 0.08); ctx.fill()
    for wx in (-0.7, 0.7):
        ctx.save(); ctx.translate(wx, 0.5); ctx.rotate(gt * 4)
        ctx.arc(0, 0, 0.27, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.fill()
        ctx.rectangle(-0.04, -0.2, 0.08, 0.4); ctx.set_source_rgba(0.8, 0.8, 0.8, a); ctx.fill()
        ctx.restore()
    ctx.restore()

def go_board(ctx, cx, cy, size, gt, a=1.0, stones=1.0, morph=0.0):
    if a <= 0: return
    half = size / 2; n = 9; step = size / (n + 1)
    ctx.save(); ctx.translate(cx, cy)
    rounded_rect(ctx, -half, -half, size, size, 26)
    ctx.set_source_rgba(*hexc(WOOD, a * (1 - morph))); ctx.fill()
    ctx.set_source_rgba(*hexc(WOOD_D, a * (1 - morph))); ctx.set_line_width(4)
    for k in range(1, n + 1):
        ctx.move_to(-half + k * step, -half + step); ctx.line_to(-half + k * step, half - step)
        ctx.move_to(-half + step, -half + k * step); ctx.line_to(half - step, -half + k * step)
    ctx.stroke()
    random.seed(3); cells = [(i, j) for i in range(1, n + 1) for j in range(1, n + 1)]
    random.shuffle(cells)
    for idx, (i, j) in enumerate(cells[:34]):
        sa = prog(stones * 34, idx, idx + 1)
        if sa <= 0: continue
        black = idx % 2 == 0
        x = -half + i * step; y = -half + j * step
        rr = step * 0.42 * ease_back(sa)
        # morph: batu bulat -> kotak modul QR
        if morph > 0:
            sq = step * 0.5
            rounded_rect(ctx, x - sq, y - sq, 2 * sq, 2 * sq, rr * (1 - morph) + 1)
        else:
            ctx.arc(x, y, rr, 0, 2 * math.pi)
        if black:
            ctx.set_source_rgba(*hexc(DARK, a)); ctx.fill()
        else:
            ctx.set_source_rgba(1, 1, 1, a * (1 - morph)); ctx.fill()
    ctx.restore()

def inventor(ctx, cx, cy, s, gt, a=1.0):
    """Tokoh penemu generik (kartun sederhana, bukan potret)."""
    ctx.save(); ctx.translate(cx, cy + 4 * math.sin(gt * 3)); ctx.scale(s, s)
    rounded_rect(ctx, -0.7, 0.7, 1.4, 1.6, 0.5); ctx.set_source_rgba(*hexc(CYAN, a)); ctx.fill()
    ctx.arc(0, 0, 0.7, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#F5C9A0", a)); ctx.fill()
    ctx.arc(0, -0.1, 0.74, math.pi * 1.02, math.pi * 1.98); ctx.close_path(); ctx.set_source_rgba(*hexc("#2B2B3A", a)); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.set_line_width(0.05)
    for ex in (-0.26, 0.26):
        ctx.arc(ex, 0.05, 0.16, 0, 2 * math.pi); ctx.stroke()
        ctx.arc(ex, 0.05, 0.05, 0, 2 * math.pi); ctx.fill()
    ctx.move_to(-0.1, 0.05); ctx.line_to(0.1, 0.05); ctx.stroke()
    ctx.arc(0, 0.3, 0.14, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    ctx.restore()

def bulb(ctx, x, y, r, a, gt):
    if a <= 0: return
    for k in range(8):
        ang = k * math.pi / 4 + gt
        ctx.move_to(x + r * 1.3 * math.cos(ang), y + r * 1.3 * math.sin(ang))
        ctx.line_to(x + r * 1.7 * math.cos(ang), y + r * 1.7 * math.sin(ang))
    ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    rounded_rect(ctx, x - r * 0.45, y + r * 0.8, r * 0.9, r * 0.5, 6); ctx.set_source_rgba(0.75, 0.75, 0.8, a); ctx.fill()

# ---------- adegan ----------
def s1(ctx, t, gt):
    # hook: visual penuh sejak t=0
    qr(ctx, W / 2 - 40, 760, 560, gt, mood="shock")
    label(ctx, "?", 870, 520 + 12 * math.sin(gt * 5), 140, YELLOW, 1)
    label(ctx, "?", 150, 600 + 12 * math.sin(gt * 5 + 1.5), 110, PINK, 1)
    phone(ctx, 885, 1060, 70, aim(885, 1060) + 0.08 * math.sin(gt * 3), 1, beam=0.8)

def s2(ctx, t, gt):
    qr(ctx, W / 2 - 40, 640, 380, gt, mood="happy")
    a1 = ease_back(prog(t, 0.2, 0.6))
    if a1 > 0:
        ctx.save(); ctx.translate(W / 2 - 40, 1000); ctx.scale(a1, a1)
        set_font(ctx, 84)
        parts = [("Q", YELLOW), ("uick ", WHITE), ("R", YELLOW), ("esponse", WHITE)]
        tw = sum(ctx.text_extents(p)[4] for p, _ in parts); x = -tw / 2
        for p, col in parts:
            ctx.move_to(x, 0); ctx.text_path(p)
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(10); ctx.stroke_preserve()
            ctx.set_source_rgba(*hexc(col)); ctx.fill(); x += ctx.text_extents(p)[4]
        ctx.restore()
    for k in range(3):
        lightning(ctx, 140 + k * 30, 420 + 20 * math.sin(gt * 6 + k), 60, prog(t, 0.6, 0.9) * 0.9)
    ya = ease_back(prog(t, B2, B2 + 0.4))
    if ya > 0:
        ctx.save(); ctx.translate(820, 430); ctx.scale(ya, ya); ctx.rotate(0.08 * math.sin(gt * 3))
        rounded_rect(ctx, -110, -60, 220, 120, 26); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
        set_font(ctx, 66); e = ctx.text_extents("1994"); ctx.move_to(-e.x_advance / 2, 24)
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text("1994")
        ctx.restore()

def s3(ctx, t, gt):
    # mobil + roda gigi (suku cadang) -> barcode kekecilan
    ca = ease_back(prog(t, 0, 0.5))
    ctx.save(); ctx.translate(W / 2 - 40, 0); ctx.scale(ca, 1); ctx.translate(-(W / 2 - 40), 0)
    car(ctx, W / 2 - 40 + 15 * math.sin(gt * 2), 560, 170, gt)
    ctx.restore()
    gear(ctx, 230, 800, 70, gt * 1.5, YELLOW, prog(t, 0.3, 0.7))
    gear(ctx, 380, 860, 50, -gt * 2, GREEN, prog(t, 0.45, 0.85))
    gear(ctx, 700, 820, 60, gt * 1.8, CYAN, prog(t, 0.6, 1.0))
    ba = ease_back(prog(t, B2, B2 + 0.4))
    if ba > 0:
        ctx.save(); ctx.translate(W / 2 - 40, 1040); ctx.scale(ba, ba)
        barcode(ctx, 0, 0, 300, 110)
        ctx.restore()
        label(ctx, "kurang muat!", W / 2 - 40, 1170 + 6 * math.sin(gt * 6), 50, PINK, ba)

def s4(ctx, t, gt):
    inventor(ctx, 200, 560, 105, gt)
    bulb(ctx, 200, 380, 34, prog(t, B2 - 0.2, B2 + 0.2) * (0.8 + 0.2 * math.sin(gt * 8)), gt)
    ga = ease_back(prog(t, 0.2, 0.6))
    ctx.save(); ctx.translate(650, 800); ctx.scale(ga, ga)
    stones = prog(t, B2, B2 + 1.6)
    go_board(ctx, 0, 0, 480, gt, 1, stones=max(stones, 0.25))
    ctx.restore()
    label(ctx, "papan Go", 650, 500, 56, YELLOW, prog(t, B2, B2 + 0.4))

def s5(ctx, t, gt):
    rot = 0.25 * math.sin(gt * 1.6) * prog(t, B2, B2 + 0.6) + prog(t, B2, B2 + 3.0) * 2 * math.pi * 0.25
    ctx.save(); ctx.translate(W / 2 - 40, 760); ctx.rotate(rot); ctx.translate(-(W / 2 - 40), -760)
    qr(ctx, W / 2 - 40, 760, 520, gt, mood="happy", hl=prog(t, 0.3, 0.7), wob=False)
    ctx.restore()
    pa = prog(t, B2, B2 + 0.4)
    for k, (px, py) in enumerate(((140, 470), (880, 1100), (140, 1100))):
        pr = aim(px, py)
        ph = prog(t, B2 + k * 0.5, B2 + k * 0.5 + 0.4)
        phone(ctx, px, py, 70, pr, ph, beam=ph, gt=gt)
    for k in range(4):
        ph = (gt * 1.2 + k / 4) % 1
        sparkle(ctx, 880 - 30 * k, 450 + 60 * k - 50 * ph, 22, (1 - ph) * pa, [YELLOW, CYAN, PINK, GREEN][k])

def s6(ctx, t, gt):
    bite = ease_back(prog(t, 0.3, 0.8))
    qr(ctx, W / 2 - 40, 740, 520, gt, mood="happy" if t > B2 else "shock", bite=min(bite, 1.0))
    # remah sobekan berjatuhan
    for k in range(6):
        ph = prog(t, 0.4 + k * 0.05, 1.6 + k * 0.05)
        if 0 < ph < 1:
            ctx.rectangle(640 + k * 25, 900 + ph * 300 + k * 10, 20, 20)
            ctx.set_source_rgba(1, 1, 1, 1 - ph); ctx.fill()
    ca = ease_back(prog(t, B2, B2 + 0.4))
    if ca > 0:
        ctx.save(); ctx.translate(830, 470); ctx.scale(ca, ca)
        ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(GREEN)); ctx.fill()
        ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-35, 2); ctx.line_to(-8, 30); ctx.line_to(40, -28); ctx.stroke()
        ctx.restore()
        label(ctx, "30%", 230, 1080, 100, YELLOW, ca)

def s7(ctx, t, gt):
    # kembali mirip frame pembuka (loop)
    qr(ctx, W / 2 - 40, 760, 560, gt, mood="happy" if t < B2 else "shock")
    phone(ctx, 885, 1060, 70, aim(885, 1060) + 0.08 * math.sin(gt * 3), 1, beam=0.8)
    confetti(ctx, gt, prog(t, 0.2, 0.7) * (1 - prog(t, B2, B2 + 0.4)), y0=420, h=650)
    label(ctx, "?", 870, 520 + 12 * math.sin(gt * 5), 140, YELLOW, prog(t, B2, B2 + 0.3))

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Huruf QR di QR code artinya apa sih? 🤔📱

QR adalah singkatan dari Quick Response alias "respons cepat". QR code diciptakan tahun 1994 di Jepang oleh Masahiro Hara dan tim di Denso Wave.

Awalnya dipakai untuk melacak suku cadang mobil di pabrik, karena barcode biasa cuma muat sedikit data. Idenya datang dari papan permainan Go: batu hitam dan putih di atas petak-petak! ⚫⚪

🧠 Tiga kotak besar di pojoknya adalah penanda posisi, jadi kode bisa dipindai cepat dari arah mana aja. Bonusnya, QR code dengan tingkat koreksi kesalahan tertinggi tetap bisa terbaca walau sekitar 30% bagiannya rusak! 🤯

👉 Kamu sehari bisa scan QR berapa kali? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke teman yang hobi scan QR 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktateknologi #qrcode #teknologi #jepang #sejarahteknologi"""
