"""kawan.fakta — membangun satu video dari file episode.

Pemakaian:  python3 build.py episodes/ep002_xxx.py
Hasil di out/<SLUG>/ :  fakta-sains-<SLUG>.mp4, caption.txt, cek.jpg (lembar kontak untuk dicek)

Langkah: narasi (Edge TTS) -> durasi adegan mengikuti narasi -> render adegan paralel -> musik -> mixing.
"""
import sys, os, json, math, subprocess, importlib.util, asyncio, multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kf_lib as L

PROXY_CA = "/root/.ccr/ca-bundle.crt"

def load_ep(path):
    spec = importlib.util.spec_from_file_location("episode", path)
    ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
    return ep

def run(cmd):
    subprocess.run(cmd, check=True)

def make_vo(ep, out):
    import certifi
    if os.path.exists(PROXY_CA):
        certifi.where = lambda: PROXY_CA
    import edge_tts
    voice = getattr(ep, "VOICE", "id-ID-ArdiNeural"); rate = getattr(ep, "RATE", "+15%")
    async def go():
        for i, line in enumerate(ep.LINES):
            await edge_tts.Communicate(line, voice, rate=rate).save(f"{out}/raw{i}.mp3")
    asyncio.run(go())
    durs = []
    for i in range(len(ep.LINES)):
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/raw{i}.mp3", "-af",
             "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
             "-ar", "44100", "-ac", "2", f"{out}/vo{i}.wav"])
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{out}/vo{i}.wav"],
                                 capture_output=True, text=True).stdout)
        durs.append(d)
    return durs

LEAD = 0.25

def frame(ep, i, t, gt, durs, vods, total):
    import cairo
    fn = ep.SCENES[i]; dur = durs[i]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, L.W, L.H); ctx = cairo.Context(surf)
    L.background(ctx, gt)
    blocks = ep.TEXTS[i]
    starts = [LEAD + f * vods[i] for f, _ in blocks]
    if i == 0: starts[0] = 0.0  # hook tampil sejak frame pertama
    ep.B2 = starts[1] if len(starts) > 1 else 1e9
    ctx.push_group(); fn(ctx, t, gt)
    for k, (f, lines) in enumerate(blocks):
        st = starts[k]; en = starts[k + 1] if k + 1 < len(blocks) else 1e9
        if t < st - 0.05 or t > en: continue
        ctx.push_group()
        size = 66 if max(len(l.replace("*", "")) for l in lines) < 26 else 60
        t0 = st - 0.05
        if i == 0 and k == 0:
            # HOOK: teks pembuka langsung tampil penuh di frame pertama, lebih besar
            size = 76 if max(len(l.replace("*", "")) for l in lines) < 24 else 68
            t0 = -5.0
        L.rich_lines(ctx, lines, 1430, size, t, t0, per=0.09)
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint_with_alpha(1 - L.prog(t, en - 0.15, en))
    if i == len(ep.SCENES) - 1 and getattr(ep, "SEND_CTA", ""):
        L.send_pill(ctx, ep.SEND_CTA, 1225, L.prog(t, 0.6, 1.0), gt)
    content = ctx.pop_group()
    a_in = 1.0 if i == 0 else L.prog(t, 0, 0.2)
    a_out = 1.0 if i == len(ep.SCENES) - 1 else 1 - L.prog(t, dur - 0.2, dur)
    ctx.set_source(content); ctx.paint_with_alpha(min(a_in, a_out))
    L.header(ctx, gt, total)
    return surf

def render_scene(args):
    ep_path, i, durs, vods, out = args
    ep = load_ep(ep_path); total = sum(durs); start = sum(durs[:i])
    tmp = f"{out}/scene{i}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{L.W}x{L.H}", "-r", str(L.FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(int(round(durs[i] * L.FPS))):
        t = f / L.FPS
        p.stdin.write(bytes(frame(ep, i, t, start + t, durs, vods, total).get_data()))
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError(f"render scene {i} gagal")
    os.replace(tmp, f"{out}/scene{i}.mp4")

def make_music(total, bounds, path):
    import numpy as np, wave
    SR = 44100; t = np.arange(int(SR * total)) / SR; out = np.zeros_like(t)
    midi = lambda n: 440 * 2 ** ((n - 69) / 12)
    beat = 60 / 100; bar = beat * 4
    chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
    for i in range(int(total / bar) + 1):
        ch = chords[i % 4]; s0 = i * bar; m = (t >= s0) & (t < s0 + bar + 0.5); tt = t[m] - s0
        env = np.minimum(1, tt / 0.6) * np.exp(-np.maximum(0, tt - bar) * 6)
        for n in ch:
            f = midi(n); out[m] += 0.035 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt + 0.3))
    step = beat / 2
    for k in range(int(total / step)):
        s0 = k * step; ch = chords[int(s0 // bar) % 4]
        n = ch[[0, 1, 2, 1][k % 4]] + 12 + (12 if k % 8 == 6 else 0)
        f = midi(n); m = (t >= s0) & (t < s0 + 0.8); tt = t[m] - s0
        out[m] += 0.07 * np.exp(-tt * 7) * (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 3 * f * tt))
    for k in range(int(total / beat)):
        s0 = k * beat; m = (t >= s0) & (t < s0 + 0.25); tt = t[m] - s0
        out[m] += 0.12 * np.exp(-tt * 18) * np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt)
    rng = np.random.default_rng(1)
    for s0 in bounds:
        a, b = s0 - 0.35, s0 + 0.25; m = (t >= a) & (t < b); tt = (t[m] - a) / (b - a)
        noise = np.convolve(rng.standard_normal(m.sum()), np.ones(12) / 12, mode="same")
        out[m] += 0.25 * np.sin(np.pi * tt) ** 2 * noise
    out *= np.minimum(1, t / 0.3) * np.minimum(1, (total - t) / 1.2)
    out = out / np.max(np.abs(out)) * 0.8
    st = np.repeat((out * 32767).astype(np.int16)[:, None], 2, axis=1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())

def contact_sheet(ep, durs, vods, out):
    from PIL import Image
    total = sum(durs); ims = []
    for i in range(len(ep.SCENES)):
        start = sum(durs[:i])
        for frac in (0.3, 0.85):
            t = durs[i] * frac
            f"{out}/_s.png"
            frame(ep, i, t, start + t, durs, vods, total).write_to_png(f"{out}/_s.png")
            ims.append(Image.open(f"{out}/_s.png").convert("RGB").resize((216, 384)))
    cols = 7; rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (216 * cols, 384 * rows))
    for k, im in enumerate(ims): sheet.paste(im, ((k % cols) * 216, (k // cols) * 384))
    sheet.save(f"{out}/cek.jpg", quality=85); os.remove(f"{out}/_s.png")

def make_story(ep, durs, vods, out):
    """Gambar Instagram Story 1080x1920 (JPEG) dari adegan pembuka + label VIDEO BARU & ajakan nonton."""
    import cairo
    from PIL import Image
    total = sum(durs); t = durs[0] * 0.9
    surf = frame(ep, 0, t, t, durs, vods, total)
    ctx = cairo.Context(surf)
    # tutup header video (area atas tertutup UI Story) dengan gradasi latar
    ctx.save(); ctx.rectangle(0, 0, L.W, 285); ctx.clip(); L.background(ctx, t); ctx.restore()
    # label VIDEO BARU
    L.set_font(ctx, 58); lbl = "VIDEO BARU!"; e = ctx.text_extents(lbl)
    w = e.x_advance + 90; x = (L.W - w) / 2
    ctx.save(); ctx.translate(L.W / 2, 345); ctx.rotate(-0.04); ctx.translate(-L.W / 2, -345)
    L.rounded_rect(ctx, x, 300, w, 92, 46); ctx.set_source_rgba(*L.hexc(L.PINK)); ctx.fill()
    ctx.move_to(x + 45, 365); ctx.set_source_rgba(*L.hexc(L.NAVY1)); ctx.show_text(lbl)
    ctx.restore()
    # ajakan nonton (di atas area balasan Story)
    L.set_font(ctx, 44); cta = "Tonton jawabannya di profil!"; e = ctx.text_extents(cta)
    w = e.x_advance + 150; x = (L.W - w) / 2; y = 1620
    L.rounded_rect(ctx, x, y, w, 96, 48); ctx.set_source_rgba(*L.hexc(L.YELLOW)); ctx.fill()
    px, py = x + 62, y + 48  # ikon play
    ctx.arc(px, py, 26, 0, 2 * math.pi); ctx.set_source_rgba(*L.hexc(L.NAVY1)); ctx.fill()
    ctx.move_to(px - 8, py - 13); ctx.line_to(px + 14, py); ctx.line_to(px - 8, py + 13); ctx.close_path()
    ctx.set_source_rgba(*L.hexc(L.YELLOW)); ctx.fill()
    ctx.move_to(x + 110, y + 63); ctx.set_source_rgba(*L.hexc(L.NAVY1)); ctx.show_text(cta)
    surf.write_to_png(f"{out}/_story.png")
    Image.open(f"{out}/_story.png").convert("RGB").save(f"{out}/story-{ep.SLUG}.jpg", quality=90)
    os.remove(f"{out}/_story.png")

def main():
    ep_path = os.path.abspath(sys.argv[1]); ep = load_ep(ep_path)
    out = os.path.join(HERE, "out", ep.SLUG); os.makedirs(out, exist_ok=True)
    assert len(ep.LINES) == len(ep.SCENES) == len(ep.TEXTS), "LINES, SCENES dan TEXTS harus sama panjang"
    print("1/5 narasi..."); vods = make_vo(ep, out)
    mins = getattr(ep, "MIN_DUR", [3.5] * len(ep.SCENES))
    durs = [round(max(d + 0.55, m) * L.FPS) / L.FPS for d, m in zip(vods, mins)]
    total = sum(durs); print(f"   durasi total {total:.1f} dtk:", [round(d, 2) for d in durs])
    if not 30 <= total <= 50: print("   PERINGATAN: durasi di luar 30–50 detik, ringkas/tambah narasi.")
    elif total > 36: print("   PERINGATAN: target 30–35 detik (retensi lebih tinggi) — ringkas narasi bila bisa.")
    if "--sheet" in sys.argv:
        contact_sheet(ep, durs, vods, out); make_story(ep, durs, vods, out)
        print("lembar kontak:", f"{out}/cek.jpg", "| story:", f"{out}/story-{ep.SLUG}.jpg"); return
    print("2/5 render adegan...")
    with mp.Pool(max(1, os.cpu_count() or 1)) as pool:
        pool.map(render_scene, [(ep_path, i, durs, vods, out) for i in range(len(ep.SCENES))])
    print("3/5 musik..."); bounds = [sum(durs[:i]) for i in range(1, len(durs))]
    make_music(total, bounds, f"{out}/musik.wav")
    print("4/5 mixing...")
    with open(f"{out}/list.txt", "w") as f:
        for i in range(len(ep.SCENES)): f.write(f"file 'scene{i}.mp4'\n")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt", "-c", "copy", f"{out}/visual.mp4"])
    starts = [0] + bounds
    inputs = ["-i", f"{out}/visual.mp4", "-i", f"{out}/musik.wav"]; filt = ["[1:a]volume=0.22[m]"]; labels = ["[m]"]
    for i, st in enumerate(starts):
        inputs += ["-i", f"{out}/vo{i}.wav"]; d = int((st + LEAD) * 1000)
        filt.append(f"[{i + 2}:a]adelay={d}|{d},volume=1.5[v{i}]"); labels.append(f"[v{i}]")
    filt.append("".join(labels) + f"amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
    final = f"{out}/fakta-sains-{ep.SLUG}.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[a]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final])
    open(f"{out}/caption.txt", "w").write(ep.CAPTION)
    print("5/5 lembar kontak & gambar Story..."); contact_sheet(ep, durs, vods, out); make_story(ep, durs, vods, out)
    print("SELESAI:", final)

if __name__ == "__main__":
    main()
