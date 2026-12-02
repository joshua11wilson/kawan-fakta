"""kawan.fakta — gambar FUN FACT untuk post feed Instagram (1080x1350, 4:5, JPEG).

Pemakaian:  python3 funfact.py funfacts/<SLUG>.json
Isi JSON:
{
  "episode": "episodes/ep004_qr_code.py",   # ilustrasi diambil dari adegan episode ini
  "scene": 0,                               # indeks adegan (0 = adegan pembuka)
  "t": 1.5,                                 # detik di dalam adegan
  "lines": ["Pembuat QR code", "*nggak* *menagih* royalti", "paten, jadi *gratis!*"],  # maks 4 baris, ±24 karakter
  "caption": "...",
  "sources": ["..."]
}
Hasil: funfacts/funfact-<SLUG>.jpg
"""
import sys, os, json, math
import cairo
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kf_lib as L
from build import load_ep

FW, FH = 1080, 1350
CROP_Y, CROP_H = 400, 720   # potongan area visual video (y 400–1120)
VIS_Y = 150                 # posisi potongan di gambar post

def main():
    jpath = os.path.abspath(sys.argv[1]); cfg = json.load(open(jpath))
    slug = os.path.splitext(os.path.basename(jpath))[0]
    ep = load_ep(os.path.join(HERE, cfg["episode"]))
    ep.B2 = 0.0
    # 1) render visual adegan (tanpa teks) di kanvas video
    vs = cairo.ImageSurface(cairo.FORMAT_ARGB32, L.W, L.H); vc = cairo.Context(vs)
    L.background(vc, cfg.get("t", 1.5))
    ep.SCENES[cfg.get("scene", 0)](vc, cfg.get("t", 1.5), cfg.get("t", 1.5))
    # 2) kanvas post
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, FH)
    g.add_color_stop_rgb(0, *L.hexc(L.NAVY2)[:3]); g.add_color_stop_rgb(1, *L.hexc(L.NAVY1)[:3])
    c.rectangle(0, 0, FW, FH); c.set_source(g); c.fill()
    c.save(); c.rectangle(0, VIS_Y, FW, CROP_H); c.clip()
    c.set_source_surface(vs, 0, VIS_Y - CROP_Y); c.paint(); c.restore()
    # gradasi halus di tepi bawah visual
    gg = cairo.LinearGradient(0, VIS_Y + CROP_H - 120, 0, VIS_Y + CROP_H)
    gg.add_color_stop_rgba(0, *L.hexc(L.NAVY1)[:3], 0); gg.add_color_stop_rgba(1, *L.hexc(L.NAVY1)[:3], 1)
    c.rectangle(0, VIS_Y + CROP_H - 120, FW, 120); c.set_source(gg); c.fill()
    c.rectangle(0, VIS_Y + CROP_H, FW, FH); c.set_source_rgb(*L.hexc(L.NAVY1)[:3]); c.fill()
    # label FUN FACT
    L.set_font(c, 56); lbl = "FUN FACT!"; e = c.text_extents(lbl)
    w = e.x_advance + 100; x = (FW - w) / 2
    c.save(); c.translate(FW / 2, 95); c.rotate(-0.03); c.translate(-FW / 2, -95)
    L.rounded_rect(c, x, 50, w, 90, 45); c.set_source_rgba(*L.hexc(L.YELLOW)); c.fill()
    c.move_to(x + 50, 113); c.set_source_rgba(*L.hexc(L.NAVY1)); c.show_text(lbl)
    c.restore()
    # teks fakta
    lines = cfg["lines"]; assert len(lines) <= 4, "maks 4 baris"
    longest = max(len(l.replace("*", "")) for l in lines)
    size = 64 if longest <= 22 else (58 if longest <= 26 else 52)
    L.rich_lines(c, lines, VIS_Y + CROP_H + 150 + (4 - len(lines)) * 20, size, 99, 0, per=0.0)
    # footer
    L.set_font(c, 34); ft = "@kawan.fakta  •  Fakta Sains Harian"; e = c.text_extents(ft)
    c.move_to((FW - e.x_advance) / 2, FH - 45); c.set_source_rgba(1, 1, 1, 0.7); c.show_text(ft)
    out = os.path.join(os.path.dirname(jpath), f"funfact-{slug}.jpg")
    tmp = out + ".png"; s.write_to_png(tmp)
    Image.open(tmp).convert("RGB").save(out, quality=92); os.remove(tmp)
    print("gambar:", out)

if __name__ == "__main__":
    main()
