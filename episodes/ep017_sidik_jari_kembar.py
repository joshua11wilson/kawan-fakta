"""Episode 017 — Kembar identik punya DNA hampir sama, tapi sidik jarinya beda.
Sumber: Live Science "Do identical twins have identical fingerprints?" (tidak identik; sidik jari terbentuk antara
minggu 13–19 perkembangan janin; posisi janin, akses nutrisi, panjang tali pusar ikut berpengaruh; cukup beda untuk
identifikasi unik; bekas luka/luka bakar bisa mengubah detail); Healthline "Do identical twins have the same
fingerprints?" (miskonsepsi; pola diset minggu 13–19; faktor: nutrisi, panjang tali pusar, aliran darah, tekanan darah,
posisi di rahim, laju pertumbuhan jari; pola bisa mirip tapi detail kecil beda); HowStuffWorks "Why Even Identical Twins
Have Different Fingerprints" (berasal dari satu sel telur; posisi di rahim, gesekan dengan dinding rahim/tali pusar;
sidik jari tetap seumur hidup kecuali penyakit kulit berat, luka bakar, atau bekas luka).
"""
from kf_lib import *
import random

TITLE = "Kembar Identik, Kenapa Sidik Jarinya Beda?"
SLUG = "017-sidik-jari-kembar"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tubuh manusia"

LINES = [
 "Kembar identik, DNA-nya hampir sama persis. Tapi, sidik jarinya ternyata beda!",
 "Kok bisa? Padahal mereka berasal dari satu sel telur yang sama.",
 "Ternyata, sidik jari terbentuk di dalam kandungan, sekitar minggu ketiga belas sampai sembilan belas.",
 "Posisi bayi, dan panjang tali pusarnya beda. Aliran darah juga ikut membentuk garis di ujung jari.",
 "Makanya, polanya sekilas mirip, tapi detail garisnya pasti beda!",
 "Bonus, sidik jari nggak berubah seumur hidup, kecuali ada luka parah.",
 "Kirim ke temanmu yang kembar, dan follow ya. Jadi, ingat,",
]
MIN_DUR = [4.2, 3.8, 4.6, 5.0, 4.0, 4.0, 3.6]

TEXTS = [
 [(0, ["Kembar *identik,*", "sidik jarinya *beda!*"])],
 [(0, ["Kok *bisa?*"]), (0.35, ["Dari *satu* sel telur,", "DNA hampir *sama*"])],
 [(0, ["Sidik jari terbentuk", "di *kandungan*"]), (0.45, ["Sekitar minggu", "ke-*13* sampai *19*"])],
 [(0, ["*Posisi* bayi &", "*tali pusar* beda"]), (0.5, ["*Aliran darah* juga", "ikut *membentuk*"])],
 [(0, ["Polanya sekilas *mirip...*"]), (0.4, ["...tapi *detail* garisnya", "pasti *beda!*"])],
 [(0, ["*Bonus:* sidik jari", "*nggak berubah*"]), (0.5, ["seumur *hidup,*", "kecuali luka *parah*"])],
 [(0, ["*Kirim* ke teman", "& *follow* ya!"]), (0.5, ["Kembar *identik,*", "sidik jarinya *beda!*"])],
]
B2 = 0.0
SEND_CTA = "Kirim ke temanmu yang kembar!"

SKIN = "#F2C29B"; SKIN_D = "#C98B62"; RIDGE = "#A0583C"; HAIR = "#3B2A20"; RED = "#FF4D4D"
WOMB = "#3A1F4D"; CORD = "#E07A9A"; EGG = "#FBE3C8"; EGG_D = "#D9A97A"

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
    blink = ((gt + 1.3) % 3.1) < 0.12
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ex in (-0.28, 0.28):
        if blink or mood == "calm":
            ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.06 * s); ctx.new_path()
            if mood == "calm":
                ctx.arc(x + ex * s, y - 0.02 * s, 0.09 * s, 0.1 * math.pi, 0.9 * math.pi)
            else:
                ctx.move_to(x + (ex - 0.08) * s, y); ctx.line_to(x + (ex + 0.08) * s, y)
            ctx.stroke()
        else:
            ctx.new_path(); ctx.arc(x + ex * s, y, 0.09 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
            ctx.arc(x + (ex + 0.03) * s, y - 0.03 * s, 0.03 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.set_line_width(0.05 * s); ctx.new_path()
    if mood == "shock":
        ctx.arc(x, y + 0.25 * s, 0.08 * s, 0, 2 * math.pi); ctx.fill()
    elif mood == "smug":
        ctx.move_to(x - 0.15 * s, y + 0.2 * s); ctx.curve_to(x - 0.05 * s, y + 0.28 * s, x + 0.1 * s, y + 0.24 * s, x + 0.2 * s, y + 0.12 * s); ctx.stroke()
    else:
        ctx.arc(x, y + 0.14 * s, 0.13 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.45, 0.45):
        ctx.new_path(); ctx.arc(x + ex * s, y + 0.16 * s, 0.07 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.55, 0.55); ctx.fill()

def fingerprint(ctx, x, y, r, variant=0, reveal=1.0, a=1.0, rot=0.0):
    """Sidik jari kartun: lengkung konsentris dengan putus-putus yang berbeda per varian."""
    if a <= 0 or r <= 1: return
    ctx.push_group()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.save(); ctx.scale(0.78, 1); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve(); ctx.clip()
    rng = random.Random(variant * 31 + 7)
    cx = (0.06 if variant % 2 else -0.04) * r; cy = 0.08 * r
    n = 15; gap = r * 0.088
    shown = n * clamp(reveal)
    ctx.set_source_rgba(*hexc(RIDGE)); ctx.set_line_width(r * 0.036); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(1, n + 1):
        if k > shown + 1: break
        frac = clamp(shown - (k - 1))
        rx = k * gap * 0.82; ry = k * gap
        # pola dasar sama (lengkung), tapi titik putus acak per varian
        breaks = sorted(rng.uniform(0, 2 * math.pi) for _ in range(rng.choice([1, 2, 2, 3])))
        segs = []; prev = breaks[-1] - 2 * math.pi + 0.25
        for b in breaks:
            segs.append((prev, b)); prev = b + 0.22 + rng.uniform(0, 0.12)
        for (a0, a1) in segs:
            a1 = a0 + (a1 - a0) * frac
            if a1 <= a0: continue
            ctx.new_path(); ctx.save(); ctx.translate(cx, cy); ctx.scale(rx / ry, 1); ctx.arc(0, 0, ry, a0, a1); ctx.restore(); ctx.stroke()
    ctx.restore()
    # garis tepi
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.save(); ctx.scale(0.78, 1); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(r * 0.05); ctx.stroke()
    ctx.restore()
    g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(a)

def bubble(ctx, x, y, r, variant, gt, a=1.0, tail=(0, 1), reveal=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    tx, ty = tail
    ctx.new_path(); ctx.move_to(-r * 0.2, r * 0.8); ctx.line_to(tx * r * 0.5, r * 1.25); ctx.line_to(r * 0.2, r * 0.8); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.fill()
    ctx.restore()
    fingerprint(ctx, x, y, r * 0.82 * a, variant, reveal, 1.0, 0.05 * math.sin(gt * 1.5 + variant))

def twin(ctx, x, y, s, gt, shirt, mood="happy", side=1, bob=0.0):
    yy = y + bob
    # badan
    rounded_rect(ctx, x - 0.6 * s, yy + 0.62 * s, 1.2 * s, 1.0 * s, 0.4 * s)
    ctx.set_source_rgba(*hexc(shirt)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(NAVY1, 0.35)); ctx.set_line_width(0.05 * s); ctx.stroke()
    # lengan terangkat
    hx = x + side * 1.0 * s; hy = yy - 0.05 * s + 0.06 * s * math.sin(gt * 4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x + side * 0.45 * s, yy + 0.85 * s); ctx.line_to(hx, hy + 0.15 * s)
    ctx.set_source_rgba(*hexc(shirt)); ctx.set_line_width(0.3 * s); ctx.stroke()
    for k in range(4):
        fx = hx + (k - 1.5) * 0.1 * s
        ctx.move_to(fx, hy); ctx.line_to(fx, hy - 0.2 * s - (0.04 * s if k in (1, 2) else 0))
        ctx.set_source_rgba(*hexc(SKIN)); ctx.set_line_width(0.1 * s); ctx.stroke()
    ctx.new_path(); ctx.arc(hx, hy + 0.05 * s, 0.19 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill()
    # kepala
    ctx.new_path(); ctx.arc(x, yy, 0.7 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(0.05 * s); ctx.stroke()
    ctx.new_path(); ctx.arc(x, yy, 0.72 * s, math.pi * 1.08, math.pi * 1.92); ctx.close_path(); ctx.set_source_rgba(*hexc(HAIR)); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 0.05 * s, yy - 0.68 * s); ctx.curve_to(x + 0.05 * s, yy - 1.05 * s, x + 0.3 * s, yy - 0.95 * s, x + 0.22 * s, yy - 0.78 * s)
    ctx.set_source_rgba(*hexc(HAIR)); ctx.set_line_width(0.1 * s); ctx.stroke()
    face(ctx, x, yy + 0.1 * s, 0.55 * s, gt, mood)
    return hx, hy

def neq(ctx, x, y, s, a, gt):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y + 6 * math.sin(gt * 4)); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(RED)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1); ctx.set_line_width(s * 0.18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dy in (-0.25, 0.25):
        ctx.move_to(-s * 0.5, dy * s); ctx.line_to(s * 0.5, dy * s); ctx.stroke()
    ctx.move_to(s * 0.3, -s * 0.6); ctx.line_to(-s * 0.3, s * 0.6); ctx.stroke()
    ctx.restore()

def hook_scene(ctx, gt):
    twin(ctx, 280, 930, 150, gt, YELLOW, "shock", -1, 8 * math.sin(gt * 2))
    twin(ctx, 650, 930, 150, gt, CYAN, "shock", 1, 8 * math.sin(gt * 2 + 1))
    bubble(ctx, 245, 560, 150, 1, gt, 1.0, (-0.6, 1))
    bubble(ctx, 685, 560, 150, 2, gt, 1.0, (0.6, 1))
    neq(ctx, 465, 560, 62, 1.0, gt)

def helix(ctx, x, y, w, h, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    N = 40
    for k in range(0, N + 1, 4):
        v = k / N; py = -h / 2 + h * v; ph = v * 4 * math.pi + gt * 2
        ctx.move_to(-w / 2 * math.sin(ph), py); ctx.line_to(w / 2 * math.sin(ph), py)
        ctx.set_source_rgba(*hexc(WHITE, 0.7)); ctx.set_line_width(6); ctx.stroke()
    for sgn, col in ((1, PINK), (-1, CYAN)):
        ctx.new_path()
        for k in range(N + 1):
            v = k / N; py = -h / 2 + h * v; ph = v * 4 * math.pi + gt * 2
            (ctx.move_to if k == 0 else ctx.line_to)(sgn * w / 2 * math.sin(ph), py)
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()

def egg(ctx, x, y, r, gt, a=1.0):
    if a <= 0 or r <= 1: return
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(EGG, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(EGG_D, a)); ctx.set_line_width(r * 0.05); ctx.stroke()
    ctx.new_path(); ctx.arc(x + r * 0.15, y - r * 0.1, r * 0.3, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PINK, 0.6 * a)); ctx.fill()

def womb(ctx, x, y, r, gt, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WOMB, 0.95)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PINK)); ctx.set_line_width(20); ctx.stroke()
    for k in range(8):
        u = (gt * 0.15 + k / 8) % 1; an = k * 2.3
        ctx.new_path(); ctx.arc(math.cos(an) * r * 0.7 * u, math.sin(an) * r * 0.7 * u - 20 * u, 10, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.25 * math.sin(math.pi * u)); ctx.fill()
    ctx.restore()

def fetus(ctx, x, y, s, gt, rot=0.0):
    """Janin kartun meringkuk; mengembalikan titik pusar (koordinat layar)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot + 0.05 * math.sin(gt * 1.5))
    ctx.new_path(); ctx.save(); ctx.translate(0.05 * s, 0.4 * s); ctx.scale(0.75, 1); ctx.arc(0, 0, 0.6 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(0.05 * s); ctx.stroke()
    ctx.new_path(); ctx.save(); ctx.translate(0.3 * s, 0.85 * s); ctx.scale(1, 0.6); ctx.arc(0, 0, 0.3 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(SKIN_D)); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -0.4 * s, 0.55 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.stroke()
    face(ctx, 0.05 * s, -0.35 * s, 0.42 * s, gt, "calm")
    ctx.new_path(); ctx.arc(0.42 * s, 0.05 * s, 0.14 * s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(0.04 * s); ctx.stroke()
    ctx.restore()
    c, sn = math.cos(rot), math.sin(rot); nx, ny = -0.15 * s, 0.45 * s
    return x + nx * c - ny * sn, y + nx * sn + ny * c

def cord(ctx, x0, y0, x1, y1, gt, waves=3, a=1.0, blood=0.0):
    pts = []
    for j in range(41):
        v = j / 40; px = x0 + (x1 - x0) * v; py = y0 + (y1 - y0) * v
        dx, dy = (y1 - y0), -(x1 - x0); L = math.hypot(dx, dy) or 1
        off = 22 * math.sin(v * waves * 2 * math.pi + gt * 3)
        pts.append((px + dx / L * off, py + dy / L * off))
    ctx.new_path()
    for j, (px, py) in enumerate(pts): (ctx.move_to if j == 0 else ctx.line_to)(px, py)
    ctx.set_source_rgba(*hexc(CORD, a)); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if blood > 0:
        for k in range(5):
            u = (gt * 0.6 + k / 5) % 1; px, py = pts[int(u * 40)]
            ctx.new_path(); ctx.arc(px, py, 10, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(RED, blood)); ctx.fill()

def calendar(ctx, x, y, n, a, gt):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(0.05 * math.sin(gt * 2))
    rounded_rect(ctx, -95, -85, 190, 180, 24); ctx.set_source_rgba(1, 1, 1); ctx.fill()
    rounded_rect(ctx, -95, -85, 190, 58, 24); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
    ctx.rectangle(-95, -50, 190, 22); ctx.fill()
    set_font(ctx, 30); t = "MINGGU"; e = ctx.text_extents(t); ctx.move_to(-e.x_advance / 2, -45); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(t)
    set_font(ctx, 80); t = str(n); e = ctx.text_extents(t); ctx.move_to(-e.x_advance / 2, 70); ctx.show_text(t)
    ctx.restore()

def ring(ctx, x, y, r, a, gt, col=YELLOW):
    if a <= 0: return
    rr = r * (1 + 0.08 * math.sin(gt * 6))
    ctx.new_path(); ctx.arc(x, y, rr, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.set_line_width(10); ctx.stroke()

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)

def s2(ctx, t, gt):
    b = B2 if B2 < 100 else 1.5
    a2 = prog(t, b + 1.1, b + 1.6)
    sp = ease_in_out(prog(t, b + 0.5, b + 1.3))
    if a2 < 1:
        r = 170 * ease_back(prog(t, 0.0, 0.5)) * (1 - a2)
        egg(ctx, 465 - 120 * sp, 760, r * (1 - 0.3 * sp), gt)
        if sp > 0: egg(ctx, 465 + 120 * sp, 760, r * (1 - 0.3 * sp), gt)
        pill(ctx, "1 SEL TELUR", 465, 500, 52, PINK, ease_back(prog(t, b - 0.1, b + 0.3)) * (1 - a2), rot=-0.04)
        label(ctx, "?", 740, 620 + 10 * math.sin(gt * 5), 120, YELLOW, prog(t, 0.0, 0.3) * (1 - prog(t, b - 0.2, b)))
    if a2 > 0:
        g = ease_back(a2)
        ctx.save(); ctx.translate(465, 0); ctx.scale(g, 1); ctx.translate(-465, 0)
        twin(ctx, 250, 820, 120, gt, YELLOW, "happy", -1, 6 * math.sin(gt * 2))
        twin(ctx, 680, 820, 120, gt, CYAN, "happy", 1, 6 * math.sin(gt * 2 + 1))
        ctx.restore()
        helix(ctx, 465, 780, 110, 300, gt, g)
        pill(ctx, "DNA ≈ SAMA", 465, 520, 52, YELLOW, ease_back(prog(t, b + 1.4, b + 1.8)), rot=0.04 * math.sin(gt * 2))

def s3(ctx, t, gt):
    womb(ctx, 330, 800, 240, gt, ease_back(prog(t, 0.0, 0.5)))
    nx, ny = fetus(ctx, 330, 800, 150 * ease_back(prog(t, 0.1, 0.6)) + 1, gt, 0.0)
    # zoom ujung jari
    za = ease_back(prog(t, 0.6, 1.1))
    if za > 0:
        hx, hy = 330 + 0.42 * 150, 800 + 0.05 * 150
        ctx.set_source_rgba(*hexc(WHITE, 0.6 * za)); ctx.set_line_width(5); ctx.set_dash([14, 12])
        ctx.move_to(hx, hy); ctx.line_to(720, 640); ctx.stroke(); ctx.set_dash([])
        bubble(ctx, 735, 600, 150, 3, gt, za, (-0.8, 1), reveal=prog(t, 0.9, (B2 if B2 < 100 else 3) + 1.5))
    if B2 < 100:
        n = 13 + int(6 * prog(t, B2 + 0.2, B2 + 1.6))
        calendar(ctx, 740, 1010, n, ease_back(prog(t, B2 - 0.1, B2 + 0.3)), gt)

def s4(ctx, t, gt):
    womb(ctx, 465, 800, 340, gt)
    a2 = prog(t, B2 - 0.2, B2 + 0.4) if B2 < 100 else 0
    px, py = 465, 500
    n1 = fetus(ctx, 330, 860, 120, gt, -0.5)
    n2 = fetus(ctx, 610, 760, 120, gt, 2.4)
    cord(ctx, n1[0], n1[1], px - 30, py + 20, gt, 3, 1.0, a2)
    cord(ctx, n2[0], n2[1], px + 30, py + 20, gt, 1.5, 1.0, a2)
    ctx.new_path(); ctx.save(); ctx.translate(px, py); ctx.scale(1.6, 0.6); ctx.arc(0, 0, 60, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#C2416B")); ctx.fill()
    pill(ctx, "POSISI", 210, 640, 44, GREEN, ease_back(prog(t, 0.2, 0.6)), rot=-0.08)
    pill(ctx, "TALI PUSAR", 700, 1080, 44, PINK, ease_back(prog(t, 0.8, 1.2)), rot=0.05)
    pill(ctx, "ALIRAN DARAH", 465, 410, 46, YELLOW, ease_back(a2), rot=0.04 * math.sin(gt * 3))

def s5(ctx, t, gt):
    a2 = prog(t, B2 - 0.2, B2 + 0.4) if B2 < 100 else 0
    g = ease_back(prog(t, 0.0, 0.5))
    fingerprint(ctx, 265, 760, 200 * g, 1, 1.0, 1.0, -0.04)
    fingerprint(ctx, 665, 760, 200 * g, 2, 1.0, 1.0, 0.04)
    pill(ctx, "MIRIP?", 465, 470, 56, CYAN, ease_back(prog(t, 0.4, 0.8)) * (1 - a2))
    if a2 > 0:
        for k, (x, y) in enumerate([(230, 690), (320, 860), (700, 680), (610, 880)]):
            ring(ctx, x, y, 60 * ease_back(prog(t, B2 + 0.1 * k, B2 + 0.3 + 0.1 * k)), a2, gt + k, YELLOW if k < 2 else PINK)
        neq(ctx, 465, 760, 55, ease_back(a2), gt)
        pill(ctx, "BEDA!", 465, 470, 60, RED, ease_back(prog(t, B2 + 0.2, B2 + 0.6)), rot=-0.05, fg=WHITE)

def bandage(ctx, x, y, s, a, rot):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    rounded_rect(ctx, -s, -s * 0.32, 2 * s, s * 0.64, s * 0.32); ctx.set_source_rgba(*hexc("#E8B48A")); ctx.fill()
    rounded_rect(ctx, -s * 0.35, -s * 0.32, s * 0.7, s * 0.64, s * 0.08); ctx.set_source_rgba(*hexc("#F7D9BC")); ctx.fill()
    for dx in (-0.6, 0.6):
        for dy in (-0.1, 0.1):
            ctx.new_path(); ctx.arc(dx * s, dy * s, s * 0.04, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKIN_D)); ctx.fill()
    ctx.restore()

def s6(ctx, t, gt):
    a2 = prog(t, B2 - 0.2, B2 + 0.4) if B2 < 100 else 0
    fingerprint(ctx, 465, 760, 230 * ease_back(prog(t, 0.0, 0.5)), 4, 1.0, 1.0, 0.04 * math.sin(gt * 1.5))
    age = int(80 * prog(t, 0.3, max(1.0, (B2 if B2 < 100 else 3) + 0.8)))
    pill(ctx, f"UMUR {age}", 760, 470, 46, CYAN, ease_back(prog(t, 0.2, 0.6)), rot=0.05)
    pill(ctx, "TETAP SAMA", 230, 1060, 46, GREEN, ease_back(prog(t, 0.8, 1.2)), rot=-0.05)
    bandage(ctx, 660, 1000, 90, ease_back(prog(t, B2 + 0.4, B2 + 0.8)) if B2 < 100 else 0, -0.5)
    pill(ctx, "LUKA PARAH", 680, 1120, 40, RED, ease_back(prog(t, B2 + 0.6, B2 + 1.0)) if B2 < 100 else 0, rot=0.04, fg=WHITE)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]

CAPTION = """Kembar identik, DNA-nya hampir sama persis. Tapi sidik jarinya ternyata beda! 👯

Kembar identik berasal dari satu sel telur yang membelah dua. Tapi sidik jari bukan cuma ditentukan gen. Sidik jari terbentuk di dalam kandungan, sekitar minggu ke-13 sampai ke-19. Saat itu, posisi bayi di rahim, panjang tali pusar, aliran darah, sampai asupan nutrisi ikut "mencetak" garis-garis di ujung jari. 🤰

Makanya, pola sidik jari kembar identik bisa sekilas mirip, tapi detail kecilnya (jarak garis, percabangan, ujung garis) pasti beda, cukup beda untuk membedakan keduanya. 🔍

🧠 Fakta bonus: sidik jari nggak berubah seumur hidup, kecuali kena luka bakar, bekas luka parah, atau penyakit kulit berat.

💡 Tips: coba tempel jarimu ke kaca, terus bandingin sama jari temanmu. Polanya loop, lengkung, atau pusaran?

👉 Kamu punya saudara kembar, atau kenal orang yang kembar? Cerita di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Kirim ke temanmu yang kembar 📲

#faktaunik #tahukahkamu #faktamenarik #edukasi #kawanfakta #faktasains #tubuhmanusia #kembar #sidikjari"""
