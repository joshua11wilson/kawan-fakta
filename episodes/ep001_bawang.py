"""Episode 001 — Kenapa motong bawang bikin nangis? (CONTOH REFERENSI)"""
from kf_lib import *

TITLE = "Kenapa Motong Bawang Bikin Nangis?"
SLUG = "001-bawang"
VOICE = "id-ID-ArdiNeural"

LINES = [
 "Lagi asyik masak, motong bawang, eh... air mata ngalir sendiri. Padahal nggak sedih?",
 "Tenang, bukan salahmu. Kamu masuk ke jebakan si bawang!",
 "Di setiap selnya, bawang menyimpan dua bahan rahasia secara terpisah: enzim, dan senyawa sulfur.",
 "Begitu dipotong, sel pecah. Keduanya bercampur, jadi gas yang langsung terbang ke matamu.",
 "Mata merasa diserang, lalu banjir air mata untuk mengusirnya. Ternyata, ini senjata bawang melawan hewan pemakan!",
 "Bonus: bawang putih jarang bikin nangis, karena nggak punya enzim pembuat gas ini.",
 "Tipsnya: dinginkan bawang dulu, dan pakai pisau tajam. Follow untuk fakta seru setiap hari!",
]

# minimum durasi tiap adegan (detik); durasi akhir = max(narasi + 0.55, minimum)
MIN_DUR = [3.5, 3.8, 4.5, 5.4, 5.5, 4.5, 5.6]

# teks di layar per adegan: (fraksi waktu narasi saat blok muncul, [baris]); *kata* = sorotan kuning
TEXTS = [
 [(0, ["Lagi asyik masak,", "motong *bawang...*"]), (0.45, ["air mata *ngalir* sendiri.", "Padahal *nggak* *sedih?*"])],
 [(0, ["Tenang,", "bukan salahmu."]), (0.4, ["Kamu masuk *jebakan*", "si *bawang!*"])],
 [(0, ["Di setiap *sel* bawang", "ada dua *bahan* *rahasia*"]), (0.5, ["disimpan *terpisah:*", "*enzim* & *sulfur*"])],
 [(0, ["Dipotong,", "sel *pecah!*"]), (0.3, ["Keduanya *bercampur*", "jadi *gas,* lalu terbang", "ke *matamu*"])],
 [(0, ["Mata merasa *diserang*,", "lalu *banjir* air mata"]), (0.47, ["Ini *senjata* bawang", "melawan *hewan* *pemakan!*"])],
 [(0, ["*Bawang* *putih*", "jarang bikin nangis"]), (0.5, ["karena nggak punya", "*enzim* *pembuat* *gas*"])],
 [(0, ["*Dinginkan* bawang &", "pakai *pisau* *tajam*"]), (0.55, ["Follow untuk *fakta* *seru*", "*setiap* *hari!*"])],
]

B2 = 0.0  # diisi build.py: waktu mulai blok teks ke-2 pada adegan yang sedang dirender

# ---------- scenes ----------
def a1(ctx, t, gt):
    p = ease_out(prog(t, 0, 0.6))
    draw_eye(ctx, W / 2, 560, 250 * p + 1, 110, red=0.5 * prog(t, B2, B2 + 1.0), open_=0.75, look=(0, 25))
    ta = prog(t, B2, B2 + 0.4)
    for j in range(3):
        for side in (-1, 1):
            ph = (gt * 0.7 + j / 3 + (0.15 if side > 0 else 0)) % 1.0
            draw_drop(ctx, W / 2 + side * (230 + 10 * ph), 620 + ph * 260, 22, ta * (1 - ph * 0.8))
    po = ease_back(prog(t, 0.3, 0.9))
    board(ctx, W / 2, 1080, 520)
    draw_onion2(ctx, W / 2, 960 + 6 * math.sin(gt * 3), 115 * po, gt, "happy")

def a2(ctx, t, gt):
    t = t - (B2 - 0.9)
    turn = prog(t, 0.9, 1.1)
    pulse = prog(t, 1.0, 1.4) * (0.5 + 0.5 * math.sin(gt * 6))
    rg = cairo.RadialGradient(W / 2, 760, 100, W / 2, 760, 900)
    rg.add_color_stop_rgba(0, 1, 0.2, 0.3, 0); rg.add_color_stop_rgba(1, 1, 0.2, 0.3, 0.28 * pulse)
    ctx.set_source(rg); ctx.paint()
    z = 1 + 0.25 * ease_out(prog(t, 0, 1.0)) + (0.04 * math.sin(gt * 20) * (1 - prog(t, 1.0, 1.5)) if t > 1.0 else 0)
    draw_onion2(ctx, W / 2, 790, 240 * z, gt, "evil" if turn >= 1 else "happy")
    sp = ease_back(prog(t, 1.4, 1.8))
    if sp > 0:
        ctx.save(); ctx.translate(W / 2 + 230, 450); ctx.rotate(-0.18); ctx.scale(sp * 1.0, sp * 1.0)
        set_font(ctx, 64); lbl = "JEBAKAN!"; e = ctx.text_extents(lbl)
        rounded_rect(ctx, -e.x_advance / 2 - 30, -58, e.x_advance + 60, 92, 18)
        ctx.set_source_rgba(*hexc("#FF4D6D")); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(-e.x_advance / 2, 12); ctx.set_source_rgba(*hexc("#FF4D6D")); ctx.show_text(lbl)
        ctx.restore()

def a3(ctx, t, gt):
    p = ease_back(prog(t, 0, 0.6))
    ctx.save(); ctx.translate(W / 2, 760); ctx.scale(p, p); ctx.translate(-W / 2, -760)
    cell_box(ctx, W / 2, 760, 760, 560, gt)
    ctx.restore()
    la = prog(t, 1.0, 1.4)
    if la > 0:
        set_font(ctx, 46)
        for lbl, x, col in (("ENZIM", W / 2 - 190, CYAN), ("SULFUR", W / 2 + 190, YELLOW)):
            e = ctx.text_extents(lbl); ctx.set_source_rgba(*hexc(col, la)); ctx.move_to(x - e.x_advance / 2, 1110); ctx.show_text(lbl)
    set_font(ctx, 34, False); lbl = "sel bawang"; e = ctx.text_extents(lbl)
    ctx.set_source_rgba(1, 1, 1, 0.7 * p); ctx.move_to(W / 2 - e.x_advance / 2, 455); ctx.show_text(lbl)

def a4(ctx, t, gt):
    # 0-1.2 slash, 1.2-2.6 burst & mix, 2.6-6 gas rises to eye at top
    shift = ease_in_out(prog(t, 2.4, 3.4))
    cy = 760 + shift * 330; sc = 1 - 0.45 * shift
    ctx.save(); ctx.translate(W / 2, cy); ctx.scale(sc, sc); ctx.translate(-W / 2, -760)
    cell_box(ctx, W / 2, 760, 760, 560, gt, split=prog(t, 0.8, 1.4), mix=prog(t, 1.2, 2.6))
    ctx.restore()
    sl = prog(t, 0.3, 0.8)
    if 0 < sl and t < 1.3:
        a = 1 - prog(t, 0.9, 1.3)
        x0, y0, x1, y1 = 80, 380, 1000, 1140
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(18)
        ctx.move_to(x0, y0); ctx.line_to(x0 + (x1 - x0) * sl, y0 + (y1 - y0) * sl)
        ctx.set_source_rgba(1, 1, 1, a); ctx.stroke()
        draw_knife(ctx, x0 + (x1 - x0) * sl, y0 + (y1 - y0) * sl, 150, math.atan2(y1 - y0, x1 - x0) + math.pi)
    ea = prog(t, 2.8, 3.4)
    if ea > 0:
        draw_eye(ctx, W / 2, 470, 210 * ease_out(ea) + 1, 95, red=0.6 * prog(t, 4.5, 5.6), open_=1 - 0.3 * prog(t, 4.5, 5.6), look=(0, 25))
        random.seed(9)
        for i in range(18):
            st = 2.8 + random.uniform(0, 1.6); dur = random.uniform(1.6, 2.2); ph = random.uniform(0, 6.28)
            pp = (t - st) / dur
            if pp <= 0: continue
            pp = pp % 1.0
            y = 1030 - pp * 480; x = W / 2 + math.sin(pp * 5 + ph) * 100 * (0.4 + pp)
            draw_gas_puff(ctx, x, y, 45 + 45 * pp, math.sin(pp * math.pi))

def a5(ctx, t, gt):
    t0 = t; t = t - (B2 - 2.7)
    part2 = ease_in_out(prog(t, 2.6, 3.2))
    if part2 < 1:
        ctx.push_group()
        draw_eye(ctx, W / 2, 720, 330, 150, red=0.8 * prog(t0, 0, 0.8), open_=0.6 + 0.05 * math.sin(gt * 9), look=(0, 0))
        za = prog(t0, 0.1, 0.3) * (0.7 + 0.3 * math.sin(gt * 30)) * (1 - prog(t0, 2.5, 3.0))
        if za > 0: lightning(ctx, 140, 470, 110, za); lightning(ctx, W - 220, 460, 110, za)
        for j in range(4):
            for side in (-1, 1):
                ph = (gt * 0.9 + j / 4 + (0.12 if side > 0 else 0)) % 1.0
                draw_drop(ctx, W / 2 + side * (300 + 10 * ph), 790 + ph * 380, 28, 1 - ph * 0.8)
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(1 - part2)
    if part2 > 0:
        sp = ease_back(prog(t, 2.8, 3.4))
        shield(ctx, W / 2, 760, 330 * sp + 1, part2)
        draw_onion2(ctx, W / 2, 790, 170 * sp + 1, gt, "evil")
        ba = prog(t, 3.4, 3.8)
        bx = W / 2 + 380 + 30 * prog(t, 3.8, 5.5) * 3
        bug(ctx, min(bx, W + 200), 1020, 70, ba, gt)
        for k in range(3):
            ph = (gt * 1.3 + k / 3) % 1
            draw_gas_puff(ctx, W / 2 + 230 + ph * 130, 940 + 40 * math.sin(ph * 6), 50, ba * math.sin(ph * math.pi))

def a6(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.5))
    ctx.save(); ctx.translate(W / 2, 740); ctx.scale(p, p)
    rounded_rect(ctx, -420, -300, 840, 600, 48)
    ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(YELLOW, 0.8)); ctx.set_line_width(4); ctx.stroke()
    set_font(ctx, 54); lbl = "TIPS ANTI NANGIS"; e = ctx.text_extents(lbl)
    ctx.set_source_rgba(*hexc(YELLOW)); ctx.move_to(-e.x_advance / 2, -205); ctx.show_text(lbl)
    for k, (st, y, t1, t2) in enumerate(((0.5, -60, "Dinginkan bawang", "±30 menit di kulkas"), (1.4, 150, "Pakai pisau tajam", "lebih sedikit sel yang pecah"))):
        a = prog(t, st, st + 0.4)
        if a <= 0: continue
        ctx.save(); ctx.translate(-300, y); ctx.scale(ease_back(a), ease_back(a))
        if k == 0: snowflake(ctx, 0, 0, 62, gt * 0.8)
        else: draw_knife(ctx, 25, 15, 52, -0.6)
        ctx.restore()
        set_font(ctx, 44); ctx.set_source_rgba(1, 1, 1, a); ctx.move_to(-200, y - 15); ctx.show_text(t1)
        set_font(ctx, 36, False); ctx.move_to(-200, y + 35); ctx.show_text(t2)
    ctx.restore()
    if t > 2.3:
        draw_onion2(ctx, W / 2 + 330, 1080 + 8 * math.sin(gt * 4), 75 * ease_back(prog(t, 2.3, 2.7)), gt, "happy")

def a_bonus(ctx, t, gt):
    p = ease_back(prog(t, 0, 0.5))
    sp = ease_back(prog(t, 0.2, 0.6))
    ctx.save(); ctx.translate(W / 2, 440); ctx.rotate(-0.05); ctx.scale(sp, sp)
    set_font(ctx, 60); lbl = "FAKTA BONUS"; e = ctx.text_extents(lbl)
    rounded_rect(ctx, -e.x_advance / 2 - 30, -56, e.x_advance + 60, 88, 44); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
    ctx.move_to(-e.x_advance / 2, 12); ctx.set_source_rgba(*hexc(NAVY1)); ctx.show_text(lbl)
    ctx.restore()
    draw_onion2(ctx, 300, 820, 130 * p + 1, gt, "evil")
    for k in range(3):
        ph = (gt * 0.8 + k / 3) % 1
        draw_gas_puff(ctx, 300 + 40 * math.sin(ph * 6), 640 - ph * 160, 50, p * math.sin(ph * math.pi))
    garlic(ctx, W - 300, 820 + 8 * math.sin(gt * 3), 130 * p + 1, gt)
    ea = prog(t, B2, B2 + 0.4)
    if ea > 0:
        x, y = W - 300, 1060
        draw_enzyme(ctx, x, y, 44, ea, 0.0)
        ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc("#FF4D6D", ea))
        r = 62 * ease_back(ea)
        ctx.move_to(x - r, y - r); ctx.line_to(x + r, y + r); ctx.move_to(x + r, y - r); ctx.line_to(x - r, y + r); ctx.stroke()
        draw_enzyme(ctx, 300, 1060, 44, ea, 0.0)
        set_font(ctx, 34, False); ctx.set_source_rgba(1, 1, 1, 0.8 * ea)
        for lbl, xx in (("punya enzim", 300), ("tanpa enzim", W - 300)):
            e = ctx.text_extents(lbl); ctx.move_to(xx - e.x_advance / 2, 1160); ctx.show_text(lbl)


SCENES = [a1, a2, a3, a4, a5, a_bonus, a6]

CAPTION = """Pernah nangis waktu motong bawang, padahal lagi nggak sedih? 😭🧅

Ternyata itu JEBAKAN si bawang! Di dalam selnya, bawang menyimpan enzim dan senyawa sulfur secara terpisah. Begitu dipotong, sel pecah, keduanya bercampur dan berubah jadi gas yang langsung terbang ke matamu. Mata pun banjir air mata untuk mengusirnya. Ini senjata alami bawang melawan hewan pemakan! 🛡️

🧄 Fakta bonus: bawang putih jarang bikin nangis, karena nggak punya enzim pembuat gas ini.

💡 Tips anti nangis: dinginkan bawang dulu di kulkas & pakai pisau yang tajam ❄️🔪

👉 Kamu tim nangis atau tim kebal? Tulis di kolom komentar!

✨ FOLLOW @kawan.fakta biar nggak ketinggalan fakta sains seru setiap hari! Simpan & bagikan video ini ke teman yang suka masak 🍳

#faktasains #faktaunik #sainsseharihari #tahukahkamu #edukasi #bawang #kawanfakta #faktamenarik #belajarsains #reelsindonesia"""
