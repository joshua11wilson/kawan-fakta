"""kawan.fakta — pustaka gambar & animasi (Cairo). Dipakai oleh build.py dan file episode."""
import cairo, math, random, subprocess, sys, os, json

W, H, FPS = 1080, 1920, 30
FONT = "Poppins"

# ---------- helpers ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else (1.0 if t >= a else 0.0)
def ease_out(x): return 1 - (1 - x) ** 3
def ease_in_out(x): return 3 * x * x - 2 * x * x * x
def ease_back(x):
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

YELLOW = "#FFD54A"; CYAN = "#4DD0E1"; PINK = "#FF7AA2"; GREEN = "#9BE564"
WHITE = "#FFFFFF"; NAVY1 = "#0B1026"; NAVY2 = "#1D2A5C"; PURPLE = "#B565A7"

random.seed(7)
STARS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(2, 6), random.uniform(10, 40), random.uniform(0, 6.28)) for _ in range(45)]

def background(ctx, gt):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc(NAVY2)); g.add_color_stop_rgba(1, *hexc(NAVY1))
    ctx.set_source(g); ctx.paint()
    # soft glow
    rg = cairo.RadialGradient(W / 2, 800, 50, W / 2, 800, 800)
    rg.add_color_stop_rgba(0, *hexc("#3B4FA8", 0.35)); rg.add_color_stop_rgba(1, *hexc("#3B4FA8", 0))
    ctx.set_source(rg); ctx.paint()
    for (x, y, r, sp, ph) in STARS:
        yy = (y - gt * sp) % H
        ctx.set_source_rgba(1, 1, 1, 0.10 + 0.08 * math.sin(gt * 2 + ph))
        ctx.arc(x + 10 * math.sin(gt * 0.7 + ph), yy, r, 0, 2 * math.pi); ctx.fill()

def rounded_rect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()

def set_font(ctx, size, bold=True):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def header(ctx, gt, total):
    set_font(ctx, 38)
    label = "FAKTA SAINS HARIAN"
    ext = ctx.text_extents(label)
    pw = ext.x_advance + 80; px = (W - pw) / 2; py = 150
    rounded_rect(ctx, px, py, pw, 76, 38); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.move_to(px + 40, py + 52); ctx.show_text(label)
    # progress bar
    bw = 520; bx = (W - bw) / 2; by = 258
    rounded_rect(ctx, bx, by, bw, 10, 5); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
    rounded_rect(ctx, bx, by, max(10, bw * gt / total), 10, 5); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()

def rich_lines(ctx, lines, cy, size, t, t0, per=0.09, color=WHITE, hl=YELLOW, line_gap=1.28):
    """lines: list of strings; words wrapped in *..* are highlighted. words pop in one by one."""
    set_font(ctx, size)
    space = ctx.text_extents(" ").x_advance
    total_h = len(lines) * size * line_gap
    y = cy - total_h / 2 + size
    idx = 0
    for line in lines:
        words = line.split(" ")
        widths = []
        for w in words:
            widths.append(ctx.text_extents(w.replace("*", "")).x_advance)
        lw = sum(widths) + space * (len(words) - 1)
        x = (W - lw) / 2
        for w, ww in zip(words, widths):
            p = prog(t, t0 + idx * per, t0 + idx * per + 0.35)
            if p > 0:
                s = 0.6 + 0.4 * ease_back(p)
                core = w.rstrip(",.!?:;")
                is_hl = core.startswith("*") and core.endswith("*") and len(core) > 1
                txt = w.replace("*", "")
                ctx.save()
                ctx.translate(x + ww / 2, y - size * 0.35 + (1 - ease_out(p)) * 30)
                ctx.scale(s, s)
                ctx.move_to(-ww / 2, size * 0.35)
                ctx.text_path(txt)
                ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                ctx.set_source_rgba(*hexc(NAVY1, 0.9 * p)); ctx.set_line_width(14); ctx.stroke_preserve()
                ctx.set_source_rgba(*hexc(hl if is_hl else color, p)); ctx.fill()
                ctx.restore()
            x += ww + space
            idx += 1
        y += size * line_gap
    return idx

# ---------- illustrations ----------
def onion_path(ctx):
    ctx.move_to(0, -1.15)
    ctx.curve_to(0.15, -0.75, 1.0, -0.55, 0.95, 0.15)
    ctx.curve_to(0.92, 0.75, 0.45, 0.98, 0, 0.98)
    ctx.curve_to(-0.45, 0.98, -0.92, 0.75, -0.95, 0.15)
    ctx.curve_to(-1.0, -0.55, -0.15, -0.75, 0, -1.15)
    ctx.close_path()

def draw_onion(ctx, cx, cy, s, gt, mood="cry", tears=0.0, alpha=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    # sprout
    ctx.set_line_width(0.07); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx, ang in ((-0.05, -0.35), (0.05, 0.3)):
        ctx.move_to(dx, -1.05)
        ctx.curve_to(dx + ang * 0.3, -1.35, dx + ang * 0.8, -1.45 + 0.03 * math.sin(gt * 3), dx + ang * 1.1, -1.6)
        ctx.set_source_rgba(*hexc(GREEN, alpha)); ctx.stroke()
    # roots
    ctx.set_line_width(0.03)
    for i in range(-3, 4):
        ctx.move_to(i * 0.05, 0.96); ctx.line_to(i * 0.09, 1.12 + 0.03 * (i % 2))
        ctx.set_source_rgba(*hexc("#E8D9B5", alpha)); ctx.stroke()
    onion_path(ctx)
    rg = cairo.RadialGradient(-0.3, -0.2, 0.05, 0, 0.1, 1.2)
    rg.add_color_stop_rgba(0, *hexc("#E3A6D8", alpha)); rg.add_color_stop_rgba(1, *hexc("#7E3274", alpha))
    ctx.set_source(rg); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#5A1F53", alpha)); ctx.set_line_width(0.035); ctx.stroke()
    # stripes
    ctx.set_line_width(0.025)
    for k in (-0.55, -0.2, 0.2, 0.55):
        ctx.move_to(k * 0.15, -0.95); ctx.curve_to(k * 1.3, -0.4, k * 1.3, 0.5, k * 0.5, 0.93)
        ctx.set_source_rgba(1, 1, 1, 0.22 * alpha); ctx.stroke()
    # face
    for ex in (-0.32, 0.32):
        if mood == "happy":
            ctx.set_line_width(0.06); ctx.set_source_rgba(*hexc(NAVY1, alpha))
            ctx.arc(ex, 0.08, 0.1, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
        else:
            ctx.set_source_rgba(1, 1, 1, alpha); ctx.arc(ex, 0.05, 0.16, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(*hexc(NAVY1, alpha)); ctx.arc(ex + 0.02, 0.09, 0.08, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, alpha); ctx.arc(ex + 0.05, 0.06, 0.025, 0, 2 * math.pi); ctx.fill()
            # sad brows
            ctx.set_line_width(0.04); ctx.set_source_rgba(*hexc("#4A1544", alpha))
            sgn = 1 if ex < 0 else -1
            ctx.move_to(ex - 0.13, -0.15 - 0.06 * sgn); ctx.line_to(ex + 0.13, -0.15 + 0.06 * sgn); ctx.stroke()
    ctx.set_line_width(0.05); ctx.set_source_rgba(*hexc("#4A1544", alpha))
    if mood == "happy":
        ctx.arc(0, 0.3, 0.16, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    else:
        ctx.arc(0, 0.5, 0.14, 1.15 * math.pi, 1.85 * math.pi); ctx.stroke()
    # tears
    if tears > 0:
        for i, ex in enumerate((-0.42, 0.42)):
            for j in range(3):
                ph = (gt * 1.2 + j / 3 + i * 0.17) % 1.0
                ty = 0.2 + ph * 0.9; tx = ex + (0.08 if ex > 0 else -0.08) * ph
                a = tears * alpha * (1 - ph)
                draw_drop(ctx, tx, ty, 0.07, a)
    ctx.restore()

def draw_drop(ctx, x, y, r, a, col=CYAN):
    ctx.move_to(x, y - r * 2)
    ctx.curve_to(x + r * 0.3, y - r * 1.2, x + r, y - r * 0.6, x + r, y)
    ctx.arc(x, y, r, 0, math.pi)
    ctx.curve_to(x - r, y - r * 0.6, x - r * 0.3, y - r * 1.2, x, y - r * 2)
    ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def draw_knife(ctx, x, y, s, ang=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    # blade (edge pointing down), handle on the right
    ctx.move_to(-1.6, 0.0); ctx.line_to(0.3, -0.05); ctx.line_to(0.3, -0.45); ctx.curve_to(-0.6, -0.45, -1.3, -0.3, -1.6, 0.0); ctx.close_path()
    lg = cairo.LinearGradient(0, -0.45, 0, 0)
    lg.add_color_stop_rgba(0, *hexc("#F2F5FA")); lg.add_color_stop_rgba(1, *hexc("#9AA6B8"))
    ctx.set_source(lg); ctx.fill()
    rounded_rect(ctx, 0.3, -0.42, 1.0, 0.34, 0.12); ctx.set_source_rgba(*hexc("#6D4C41")); ctx.fill()
    for rx in (0.55, 0.95):
        ctx.arc(rx, -0.25, 0.04, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#D7CCC8")); ctx.fill()
    ctx.restore()

def hexagon(ctx, x, y, r):
    for k in range(6):
        a = math.pi / 6 + k * math.pi / 3
        (ctx.move_to if k == 0 else ctx.line_to)(x + r * math.cos(a), y + r * math.sin(a))
    ctx.close_path()

random.seed(11)
CELLS = []
_r = 62
for row in range(-6, 7):
    for col in range(-6, 7):
        x = col * _r * math.sqrt(3) + (row % 2) * _r * math.sqrt(3) / 2
        y = row * _r * 1.5
        if x * x + y * y < 340 ** 2:
            CELLS.append((x, y, random.uniform(0, 1)))

def draw_enzyme(ctx, x, y, r, a, rot=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.move_to(0, 0); ctx.arc(0, 0, r, 0.45, 2 * math.pi - 0.45); ctx.close_path()
    ctx.set_source_rgba(*hexc(CYAN, a)); ctx.fill()
    ctx.restore()

def draw_sulfur(ctx, x, y, r, a):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    set_font(ctx, r * 1.2); e = ctx.text_extents("S")
    ctx.move_to(x - e.x_advance / 2, y + r * 0.42); ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.show_text("S")

def draw_gas_puff(ctx, x, y, r, a):
    rg = cairo.RadialGradient(x, y, 0, x, y, r)
    rg.add_color_stop_rgba(0, *hexc("#C6F36B", 0.55 * a)); rg.add_color_stop_rgba(1, *hexc("#C6F36B", 0))
    ctx.set_source(rg); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()

def eye_path(ctx, cx, cy, w, h):
    ctx.move_to(cx - w, cy)
    ctx.curve_to(cx - w * 0.5, cy - h * 1.3, cx + w * 0.5, cy - h * 1.3, cx + w, cy)
    ctx.curve_to(cx + w * 0.5, cy + h * 1.3, cx - w * 0.5, cy + h * 1.3, cx - w, cy)
    ctx.close_path()

def draw_eye(ctx, cx, cy, w, h, red=0.0, open_=1.0, look=(0, 0)):
    hh = h * max(0.08, open_)
    ctx.save()
    eye_path(ctx, cx, cy, w, hh); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve()
    ctx.clip()
    # veins
    if red > 0:
        ctx.set_line_width(4)
        random.seed(3)
        for _ in range(10):
            side = random.choice((-1, 1)); y0 = cy + random.uniform(-hh * 0.5, hh * 0.5)
            ctx.move_to(cx + side * w, y0)
            x1 = cx + side * w * random.uniform(0.45, 0.6); ctx.curve_to(cx + side * w * 0.8, y0 + random.uniform(-20, 20), x1, y0 + random.uniform(-30, 30), x1, y0 + random.uniform(-20, 20))
            ctx.set_source_rgba(0.9, 0.15, 0.2, 0.7 * red); ctx.stroke()
        rg = cairo.RadialGradient(cx, cy, w * 0.3, cx, cy, w)
        rg.add_color_stop_rgba(0, 1, 0.3, 0.3, 0); rg.add_color_stop_rgba(1, 1, 0.3, 0.35, 0.45 * red)
        ctx.set_source(rg); ctx.paint()
    ix, iy = cx + look[0], cy + look[1]
    ir = h * 0.62
    rg = cairo.RadialGradient(ix, iy, ir * 0.2, ix, iy, ir)
    rg.add_color_stop_rgba(0, *hexc("#7ED6A8")); rg.add_color_stop_rgba(1, *hexc("#2E7D62"))
    ctx.set_source(rg); ctx.arc(ix, iy, ir, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc(NAVY1)); ctx.arc(ix, iy, ir * 0.45, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.arc(ix + ir * 0.3, iy - ir * 0.3, ir * 0.16, 0, 2 * math.pi); ctx.fill()
    ctx.restore()
    eye_path(ctx, cx, cy, w, hh); ctx.set_line_width(10); ctx.set_source_rgba(*hexc("#F3C9A8")); ctx.stroke()
    # lashes
    ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc("#F3C9A8"))
    for k in range(-3, 4):
        t = k / 4
        x = cx + t * w * 0.85; y = cy - hh * 1.3 * (1 - t * t) * 0.75
        ctx.move_to(x, y); ctx.line_to(x + t * 25, y - 34); ctx.stroke()

def lightning(ctx, x, y, s, a):
    pts = [(0, 0), (0.4, 0.9), (0.1, 0.95), (0.55, 2.0), (-0.1, 0.8), (0.2, 0.75), (-0.2, 0)]
    ctx.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]: ctx.line_to(x + px * s, y + py * s)
    ctx.close_path(); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()

def snowflake(ctx, x, y, r, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_line_width(r * 0.14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(CYAN))
    for k in range(6):
        ctx.save(); ctx.rotate(k * math.pi / 3)
        ctx.move_to(0, 0); ctx.line_to(0, -r); ctx.stroke()
        ctx.move_to(0, -r * 0.6); ctx.line_to(-r * 0.25, -r * 0.85); ctx.stroke()
        ctx.move_to(0, -r * 0.6); ctx.line_to(r * 0.25, -r * 0.85); ctx.stroke()
        ctx.restore()
    ctx.restore()


# ---------- karakter & objek tambahan ----------
def draw_onion2(ctx, cx, cy, s, gt, mood, tears=0.0):
    if mood != "evil":
        return draw_onion(ctx, cx, cy, s, gt, mood=mood, tears=tears)
    draw_onion(ctx, cx, cy, s, gt, mood="happy")  # body, then repaint face
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    # cover happy face
    ctx.arc(0, 0.22, 0.5, 0, 2 * math.pi)
    rg = cairo.RadialGradient(-0.3, -0.2, 0.05, 0, 0.1, 1.2)
    rg.add_color_stop_rgba(0, *hexc("#E3A6D8")); rg.add_color_stop_rgba(1, *hexc("#7E3274"))
    ctx.set_source(rg); ctx.fill()
    for ex in (-0.3, 0.3):
        sgn = -1 if ex < 0 else 1
        ctx.move_to(ex - 0.14, 0.02); ctx.line_to(ex + 0.14, 0.02); ctx.curve_to(ex + 0.1, 0.16, ex - 0.1, 0.16, ex - 0.14, 0.02)
        ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        ctx.arc(ex + 0.02 * -sgn, 0.07, 0.05, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(NAVY1)); ctx.fill()
        ctx.set_line_width(0.06); ctx.set_source_rgba(*hexc("#4A1544"))
        ctx.move_to(ex - 0.16 * sgn, -0.16); ctx.line_to(ex + 0.16 * sgn, -0.02); ctx.stroke()
    ctx.set_line_width(0.05); ctx.set_source_rgba(*hexc("#4A1544"))
    ctx.move_to(-0.2, 0.36); ctx.curve_to(-0.05, 0.48, 0.15, 0.44, 0.25, 0.3); ctx.stroke()
    ctx.restore()

def board(ctx, cx, cy, w):
    rounded_rect(ctx, cx - w / 2, cy, w, 46, 22); ctx.set_source_rgba(*hexc("#C9935F")); ctx.fill()
    rounded_rect(ctx, cx - w / 2, cy + 30, w, 16, 8); ctx.set_source_rgba(*hexc("#8D6239")); ctx.fill()

def cell_box(ctx, cx, cy, w, h, gt, split=0.0, mix=0.0):
    """split: 0 intact wall, 1 burst. mix: particles move together."""
    rounded_rect(ctx, cx - w / 2, cy - h / 2, w, h, 70)
    ctx.set_source_rgba(*hexc("#D9A3CF", 0.25)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#D9A3CF")); ctx.set_line_width(10); ctx.stroke()
    # middle wall
    if split < 1:
        a = 1 - split
        gap = split * 120
        ctx.set_line_width(12); ctx.set_source_rgba(*hexc("#D9A3CF", a))
        ctx.move_to(cx, cy - h / 2 + 20); ctx.line_to(cx, cy - gap); ctx.stroke()
        ctx.move_to(cx, cy + gap); ctx.line_to(cx, cy + h / 2 - 20); ctx.stroke()
    random.seed(21)
    for i in range(12):
        left = i % 2 == 0
        bx = cx + (-1 if left else 1) * random.uniform(70, w / 2 - 70)
        by = cy + random.uniform(-h / 2 + 70, h / 2 - 70)
        tx = cx + random.uniform(-w / 2 + 70, w / 2 - 70)
        ty = cy + random.uniform(-h / 2 + 70, h / 2 - 70)
        m = ease_in_out(mix)
        x = bx + (tx - bx) * m + 14 * math.sin(gt * 3 + i); y = by + (ty - by) * m + 14 * math.cos(gt * 2.5 + i)
        if left: draw_enzyme(ctx, x, y, 32, 1, gt * 2 + i)
        else: draw_sulfur(ctx, x, y, 28, 1)

def shield(ctx, cx, cy, s, a):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.move_to(0, -1); ctx.curve_to(0.5, -0.8, 0.8, -0.85, 0.9, -0.8); ctx.curve_to(0.9, 0.1, 0.6, 0.7, 0, 1)
    ctx.curve_to(-0.6, 0.7, -0.9, 0.1, -0.9, -0.8); ctx.curve_to(-0.8, -0.85, -0.5, -0.8, 0, -1); ctx.close_path()
    ctx.set_source_rgba(*hexc(YELLOW, a * 0.25)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.set_line_width(0.06); ctx.stroke()
    ctx.restore()

def bug(ctx, x, y, s, a, gt):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_width(0.08); ctx.set_source_rgba(*hexc("#8BC34A", a))
    for k in (-1, 1):
        for j in (-0.3, 0, 0.3):
            ctx.move_to(0.3 * k, j); ctx.line_to(0.7 * k, j + 0.2 * math.sin(gt * 12 + j * 5)); ctx.stroke()
    ctx.arc(0, 0, 0.45, 0, 2 * math.pi); ctx.fill()
    ctx.arc(0, -0.55, 0.25, 0, 2 * math.pi); ctx.fill()
    for k in (-1, 1):
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(0.1 * k, -0.6, 0.08, 0, 2 * math.pi); ctx.fill()
        ctx.set_source_rgba(*hexc(CYAN, a)); draw_drop(ctx, 0.1 * k, -0.35, 0.05, a)
        ctx.set_source_rgba(*hexc("#8BC34A", a))
    ctx.restore()

def garlic(ctx, cx, cy, s, gt):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    onion_path(ctx)
    rg = cairo.RadialGradient(-0.3, -0.2, 0.05, 0, 0.1, 1.2)
    rg.add_color_stop_rgba(0, *hexc("#FFFFFF")); rg.add_color_stop_rgba(1, *hexc("#D8CDBA"))
    ctx.set_source(rg); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("#9C8F78")); ctx.set_line_width(0.035); ctx.stroke()
    ctx.set_line_width(0.03)
    for k in (-0.5, 0, 0.5):
        ctx.move_to(k * 0.2, -0.9); ctx.curve_to(k * 1.4, -0.3, k * 1.4, 0.5, k * 0.6, 0.95)
        ctx.set_source_rgba(*hexc("#B8AB92")); ctx.stroke()
    ctx.set_line_width(0.06); ctx.set_source_rgba(*hexc(NAVY1))
    for ex in (-0.3, 0.3):
        ctx.arc(ex, 0.1, 0.1, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
    ctx.arc(0, 0.32, 0.16, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    for ex in (-0.5, 0.5):
        ctx.arc(ex, 0.3, 0.09, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.5, 0.6, 0.5); ctx.fill()
    ctx.restore()


# ---------- ajakan kirim (send CTA) ----------
def send_pill(ctx, text, cy, a=1.0, gt=0.0):
    """Pil kuning berisi ikon pesawat kertas + teks ajakan kirim ke teman."""
    if a <= 0: return
    set_font(ctx, 46)
    tw = ctx.text_extents(text).x_advance
    w = tw + 150; h = 92; x = (W - w) / 2; y = cy - h / 2
    s = 0.85 + 0.15 * ease_back(min(1, a)) + 0.02 * math.sin(gt * 6)
    ctx.save(); ctx.translate(W / 2, cy); ctx.scale(s, s); ctx.translate(-W / 2, -cy)
    rounded_rect(ctx, x, y, w, h, h / 2); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    px, py = x + 62, cy
    ctx.move_to(px - 30, py + 2); ctx.line_to(px + 32, py - 24); ctx.line_to(px + 10, py + 26); ctx.line_to(px + 2, py + 6); ctx.close_path()
    ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.fill()
    ctx.move_to(px + 2, py + 6); ctx.line_to(px + 32, py - 24); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.stroke()
    ctx.move_to(x + 110, cy + 16); ctx.set_source_rgba(*hexc(NAVY1, a)); ctx.show_text(text)
    ctx.restore()
