"""Motor de Shorts no estilo das referências: gameplay 16:9 centralizado sobre fundo espelhado
desfocado, legenda 2-3 palavras com pop-in, setas vermelhas, cartões, SFX discretos e batida lo-fi."""
import sys, os, subprocess, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from lib_av import SR, load_wav_mono, voice_env, duck, place, write_wav_stereo

W, H, FPS = 1080, 1920, 30
ANTON = "/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
FA = lambda s: ImageFont.truetype(ANTON, s)
GOLD = (255, 210, 0, 255); WHITE = (255, 255, 255, 255); RED = (232, 36, 36, 255); GREY = (185, 190, 200, 255)
BLACK = (0, 0, 0, 255)
GRADE = "eq=saturation=1.15:contrast=1.05,unsharp=5:5:0.6"


def sh(cmd): subprocess.run(cmd, check=True)


def full_clip(src, ss, dur, out, xfrac=0.5):
    """gameplay em tela inteira: vertical entra direto; 16:9 é recortado (xfrac = posição horizontal do recorte 0..1)."""
    n = int(round(dur * FPS))
    vf = f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{xfrac}:(ih-{H})/2,{GRADE},format=yuv420p"
    sh(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", src, "-vf", vf, "-frames:v", str(n), "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), out])


def band_clip(src, ss, dur, out, with_fg=True, dark=0.0):
    n = int(round(dur * FPS))
    if with_fg:
        fc = f"[0:v]fps={FPS},split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=30:4,eq=brightness={-dark}:saturation=1.3[bg];[b]scale=1080:-2,{GRADE}[fg];[bg][fg]overlay=0:(H-h)/2,format=yuv420p[o]"
    else:
        fc = f"[0:v]fps={FPS},scale=-2:{H},crop={W}:{H},boxblur=30:4,eq=brightness={-dark}:saturation=1.3[bg];[bg]format=yuv420p[o]"
    sh(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", src, "-filter_complex", fc, "-map", "[o]", "-frames:v", str(n), "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), out])


def stroke_text(d, xy, s, f, fill, stroke=9, anchor="mm", shadow=True):
    if shadow: d.text((xy[0] + 5, xy[1] + 8), s, font=f, fill=(0, 0, 0, 150), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=BLACK)


def block_img(words, keys, size=108, y=1500):
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = FA(size)
    while d.textlength(" ".join(words), font=f) > 900 and size > 50:
        size -= 4; f = FA(size)
    ws = [d.textlength(w + " ", font=f) for w in words]; x = (W - sum(ws) + d.textlength(" ", font=f)) / 2
    for w, wd in zip(words, ws):
        stroke_text(d, (x, 130), w, f, GOLD if w.upper().strip(",.?!:;") in keys else WHITE, anchor="lm"); x += wd
    return im


def make_blocks(caps):
    """caps: (t0,t1,text,keys) -> blocos de 2-3 palavras com tempo proporcional aos caracteres."""
    out = []
    for t0, t1, txt, keys in caps:
        ks = {k.upper().strip(",.?!:;") for k in keys}
        words = txt.upper().split(); groups = []; i = 0
        while i < len(words):
            n = 3 if len(words) - i != 4 else 2
            if len(words) - i == 2: n = 2
            if len(words) - i == 1: n = 1
            groups.append(words[i:i + n]); i += n
        tot = sum(len(" ".join(g)) + 2 for g in groups); t = t0
        for g in groups:
            dt = (t1 - t0) * (len(" ".join(g)) + 2) / tot
            out.append((t, t + dt, g, ks)); t += dt
    return out


def curved_arrow(p0, p1, bend=0.25, w=26):
    """seta vermelha curva com contorno preto grosso."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2; dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    c = (mx - dy * bend, my + dx * bend)
    pts = [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1]) for t in np.linspace(0, 1, 40)]
    a = math.atan2(p1[1] - pts[-4][1], p1[0] - pts[-4][0]); L = 110
    tip = p1; b1 = (tip[0] - L * math.cos(a - .45), tip[1] - L * math.sin(a - .45)); b2 = (tip[0] - L * math.cos(a + .45), tip[1] - L * math.sin(a + .45))
    base = (tip[0] - L * .8 * math.cos(a), tip[1] - L * .8 * math.sin(a)); line = pts[:-4] + [base]
    for col, ww, ex in ((BLACK, w + 16, 7), (RED, w, 0)):
        d.line(line, fill=col, width=ww, joint="curve")
        d.polygon([tip, b1, b2], fill=col, outline=BLACK if col == RED else None)
        if ex: d.line([tip, b1, b2, tip], fill=BLACK, width=14, joint="curve")
    return im


def hook_img(lines):
    """título de gancho no topo: lista de (texto, cor, tamanho)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 150
    for s, col, sz in lines:
        stroke_text(d, (W / 2, y + sz / 2), s, FA(sz), col, stroke=11); y += sz + 8
    return im


def stamp(txt, col=GOLD, y=470):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = FA(52)
    w = d.textlength(txt, font=f) + 80
    d.rounded_rectangle([W / 2 - w / 2, y - 46, W / 2 + w / 2, y + 46], radius=14, fill=(14, 15, 20, 235), outline=col, width=5)
    d.text((W / 2, y + 2), txt, font=f, fill=col, anchor="mm"); return im


def card_layer(spec, tl):
    """spec: dict(kind='rows'/'two', stamp=(txt,col), rows=[(head, sub, delay, hi)], foot=(txt, delay)); tl = tempo desde o início do cartão."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    a = lambda dl: max(0.0, min(1.0, (tl - dl) / 0.25))
    col = lambda c, al: (c[0], c[1], c[2], int(255 * al))
    txt, sc = spec["stamp"]; al = a(0.1); f = FA(60); w = d.textlength(txt, font=f) + 80
    d.rounded_rectangle([W / 2 - w / 2, 470 - 46, W / 2 + w / 2, 470 + 46], radius=14, fill=(14, 15, 20, int(235 * al)), outline=col(sc, al), width=5)
    d.text((W / 2, 472), txt, font=f, fill=col(sc, al), anchor="mm")
    if spec["kind"] == "rows":
        n = len(spec["rows"]); y0 = spec.get("y0", 640); step = spec.get("step", 200)
        for i, (hd, sub, dl, hi) in enumerate(spec["rows"]):
            al = a(dl); y = y0 + i * step + (1 - al) * 26
            d.rounded_rectangle([90, y - 88, W - 90, y + 88], radius=16, fill=(24, 26, 34, int(215 * al)), outline=col(GOLD if hi else (120, 124, 134, 255), al), width=4 if hi else 2)
            hs = 74; hf = FA(hs)
            while d.textlength(hd, font=hf) > W - 90 - 135 - 40 and hs > 40: hs -= 4; hf = FA(hs)
            d.text((135, y - (28 if sub else 0)), hd, font=hf, fill=col(GOLD if hi else WHITE, al), anchor="lm")
            if sub: d.text((135, y + 44), sub, font=FA(46), fill=col((225, 228, 235, 255), al), anchor="lm")
    else:
        (t1, d1), (t2, d2) = spec["two"]
        for j, (tx, dl) in enumerate(((t1, d1), (t2, d2))):
            al = a(dl); x0 = 70 + j * 470; y = 760
            d.rounded_rectangle([x0, y - 130, x0 + 450, y + 130], radius=16, fill=(24, 26, 34, int(215 * al)), outline=col(GOLD if j == 0 else WHITE, al), width=4)
            d.text((x0 + 225, y + 4), tx, font=FA(76), fill=col(WHITE, al), anchor="mm")
    if spec.get("foot"):
        ft, dl = spec["foot"]; d.text((W / 2, spec.get("fy", 1040)), ft, font=FA(46), fill=col(GREY, a(dl)), anchor="mm")
    return im


def whoosh(dur=0.28, seed=0):
    rng = np.random.default_rng(seed); n = int(dur * SR); x = rng.standard_normal(n)
    out = np.zeros(n); step = 480
    for i in range(0, n, step):
        k = int(np.interp(i / n, [0, 0.55, 1], [60, 6, 40])) + 1
        seg = np.convolve(x[max(0, i - k):i + step], np.ones(k) / k, mode="same")[-(min(step, n - i)):] if False else None
    # versão simples e estável: ruído com média móvel variável por blocos
    for i in range(0, n, step):
        k = int(np.interp(i / n, [0, 0.55, 1], [70, 5, 45])) + 1
        lo = max(0, i - k); seg = np.convolve(x[lo:i + step], np.ones(k) / k, mode="full")[(i - lo):(i - lo) + min(step, n - i)]
        out[i:i + len(seg)] = seg
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 1.6
    out = out * env; return out / (np.max(np.abs(out)) + 1e-9)


def click(seed=0):
    n = int(0.03 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 180) * 0.8


def lofi_bed(dur, bpm=84):
    N = int(dur * SR) + SR; bed = np.zeros(N); beat = 60.0 / bpm; t = 0.0; k = 0
    rng = np.random.default_rng(3)
    chords = [[110.0, 164.81, 220.0, 261.63], [87.31, 130.81, 174.61, 220.0], [130.81, 196.0, 261.63, 329.63], [98.0, 146.83, 196.0, 246.94]]
    while t < dur:
        i = int(t * SR); m = int(0.22 * SR); tt = np.arange(m) / SR
        if k % 2 == 0: place(bed, np.sin(2 * np.pi * (55 + 40 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * 1.0, t)  # bumbo
        hat = rng.standard_normal(int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR * 90) * 0.18
        place(bed, hat, t + beat / 2)
        if k % 4 == 0:
            ch = chords[(k // 4) % 4]; mm = int(beat * 4 * SR); t2 = np.arange(mm) / SR
            pad = sum(np.sin(2 * np.pi * f * t2) for f in ch) / len(ch) * np.minimum(1, t2 * 6) * np.minimum(1, (beat * 4 - t2) * 4) * 0.7
            place(bed, pad, t)
        t += beat; k += 1
    return bed


def build(cfg):
    WORK = cfg["work"]; os.makedirs(WORK, exist_ok=True); DUR = cfg["dur"]
    segs = []; sfx = []
    for i, s in enumerate(cfg["segs"]):
        t0, t1, kind = s[0], s[1], s[2]; out = f"{WORK}/seg_{i:02d}.mp4"
        if kind == "full": full_clip(s[3], s[4], t1 - t0, out)
        elif kind == "clip": band_clip(s[3], s[4], t1 - t0, out)
        else: band_clip(s[3], s[4], t1 - t0, out, with_fg=False, dark=0.12)
        segs.append(out); sfx.append((t0, "whoosh"))
    with open(f"{WORK}/list.txt", "w") as f:
        for o in segs: f.write(f"file '{o}'\n")
    sh(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/list.txt", "-c", "copy", f"{WORK}/base.mp4"])

    blocks = make_blocks(cfg["caps"]); bcache = {}
    cards = [(s[0], s[1], s[5]) for s in cfg["segs"] if s[2] == "card"]
    arrows = [(a0, a1, curved_arrow(p0, p1, bd)) for a0, a1, p0, p1, bd in cfg.get("arrows", [])]
    hooks = [(a0, a1, hook_img(lines)) for a0, a1, lines in cfg.get("hooks", [])]
    stamps = [(a0, a1, stamp(tx, c)) for a0, a1, tx, c in cfg.get("stamps", [])]
    for a0, _, _ in arrows: sfx.append((a0, "whoosh"))
    for c0, c1, spec in cards:
        for r in spec.get("rows", []): sfx.append((c0 + 0.25 + r[2], "click"))
        for key in ("two",):
            if key in spec: sfx += [(c0 + 0.25 + spec[key][0][1], "click"), (c0 + 0.25 + spec[key][1][1], "click")]

    def frames():
        empty = bytes(W * H * 4); n = int(round(DUR * FPS))
        for fidx in range(n):
            t = fidx / FPS; layers = []
            for a0, a1, im in hooks:
                if a0 <= t < a1: layers.append(im)
            for a0, a1, im in stamps:
                if a0 <= t < a1: layers.append(im)
            for a0, a1, im in arrows:
                if a0 <= t < a1:
                    pop = max(0.0, 1 - (t - a0) / 0.18)
                    layers.append(im if pop <= 0 else im)
            for c0, c1, spec in cards:
                if c0 <= t < c1: layers.append(card_layer(spec, t - c0))
            for bi, (b0, b1, g, ks) in enumerate(blocks):
                if b0 <= t < b1:
                    if bi not in bcache: bcache[bi] = block_img(g, ks)
                    base = bcache[bi]; k = max(0.0, 1 - (t - b0) / 0.12); sc = 1 + 0.10 * k
                    bl = base if k <= 0 else base.resize((int(base.width * sc), int(base.height * sc)), Image.BILINEAR)
                    full = Image.new("RGBA", (W, H), (0, 0, 0, 0)); full.alpha_composite(bl.crop((max(0, (bl.width - W) // 2), 0, max(0, (bl.width - W) // 2) + min(W, bl.width), bl.height)) if bl.width > W else bl,
                                                                                  (max(0, (W - bl.width) // 2), cfg.get("cap_y", 1490) - bl.height // 2))
                    layers.append(full)
            if not layers: yield empty; continue
            c = layers[0].copy()
            for l in layers[1:]: c.alpha_composite(l)
            yield c.tobytes()

    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/base.mp4", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=1:format=auto,format=yuv420p[o]", "-map", "[o]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-maxrate", "8M", "-bufsize", "16M", "-r", str(FPS), f"{WORK}/video.mp4"], stdin=subprocess.PIPE)
    for fr in frames(): p.stdin.write(fr)
    p.stdin.close(); p.wait()

    N = int(DUR * SR) + SR
    V = np.zeros(N); v = load_wav_mono(cfg["voice"]); V[:min(len(v), N)] = v[:N]; V *= 10 ** (-3 / 20)
    vr = float(np.sqrt(np.mean(V[np.abs(V) > 0.01] ** 2)))
    bed = lofi_bed(DUR); bed = bed[:N] if len(bed) >= N else np.pad(bed, (0, N - len(bed)))
    bed = bed / (np.sqrt(np.mean(bed ** 2)) + 1e-9) * vr * 0.11
    bed = duck(bed, voice_env(V), 0.5, atk=0.12, rel=0.5)
    n = int(DUR * SR); bed[n - int(1.2 * SR):n] *= np.linspace(1, 0, int(1.2 * SR))
    fx = np.zeros(N)
    for i, (t, kind) in enumerate(sfx):
        if t < 0.05 and kind == "whoosh": continue
        if kind == "whoosh": place(fx, whoosh(0.28, i) * vr * 0.10, max(0, t - 0.16))
        else: place(fx, click(i) * vr * 0.12, t)
    L = V[:n] + bed[:n] + fx[:n]
    write_wav_stereo(f"{WORK}/mix_raw.wav", L, L)
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", f"{WORK}/mix.wav"])
    os.makedirs(os.path.dirname(cfg["out"]), exist_ok=True)
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/video.mp4", "-i", f"{WORK}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
        "-movflags", "+faststart", cfg["out"]])
    print("ok", cfg["out"])
