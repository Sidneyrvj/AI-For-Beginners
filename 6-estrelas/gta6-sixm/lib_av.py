import numpy as np, subprocess, wave, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SR = 48000
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FC = "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"
GOLD = (255, 197, 61, 255); MAGENTA = (255, 46, 136, 255); CYAN = (24, 224, 224, 255)
RED = (229, 38, 46, 255); WHITE = (255, 255, 255, 255); YEL = (255, 230, 0, 255); DARK = (11, 13, 23, 255)

# ------------------------------------------------------------------ gráficos (PIL)
def font(path, size): return ImageFont.truetype(path, size)

def star_poly(cx, cy, r, rot=-math.pi/2):
    pts = []
    for i in range(10):
        a = rot + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts

def draw_stars(d, x, y, r, n_total, n_fill, gap=1.15):
    for i in range(n_total):
        cx = x + i * (2 * r * gap) + r
        fill = GOLD if i < n_fill else (70, 70, 85, 255)
        d.polygon(star_poly(cx, y + r, r), fill=fill, outline=(255, 255, 255, 90))

def text_outline(d, xy, text, f, fill, stroke=6, anchor="la", sc=(0, 0, 0, 255)):
    d.text(xy, text, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sc)

def wrap(d, text, f, maxw):
    words = text.split(); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def caption_img(text, W, H, size, y_center, keys=(), maxw=None, stroke=7):
    """legenda com palavras-chave em amarelo; devolve RGBA W×H"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(FB, size); maxw = maxw or int(W * 0.9)
    lines = wrap(d, text, f, maxw)
    lh = int(size * 1.22); y = y_center - (len(lines) * lh) // 2
    keyl = [k.lower().strip(".,:;…!?") for k in keys]
    for ln in lines:
        words = ln.split(); widths = [d.textlength(w + " ", font=f) for w in words]
        x = (W - sum(widths) + d.textlength(" ", font=f)) / 2
        for w, wd in zip(words, widths):
            col = YEL if w.lower().strip(".,:;…!?\"'") in keyl else WHITE
            text_outline(d, (x, y), w, f, col, stroke=stroke)
            x += wd
        y += lh
    return im

def rank_card_frames(num_txt, title, stars, W=1920, H=1080, fps=30, dur=1.3, gold=False, label=None):
    """sequência de frames (PIL RGB) do rank card; estrelas acendem uma a uma"""
    frames = []; n = int(round(dur * fps))
    for i in range(n):
        t = i / fps
        im = Image.new("RGB", (W, H), (11, 13, 23)); d = ImageDraw.Draw(im, "RGBA")
        # fundo com faixas neon
        for k in range(0, W, 24):
            d.line([(k, 0), (k - 300, H)], fill=(255, 46, 136, 14), width=2)
        d.rectangle([0, H * 0.18, W, H * 0.82], fill=(0, 0, 0, 110))
        slide = min(1.0, t / 0.18); off = int((1 - slide) * 140)
        fn = font(FB, 300 if not gold else 330)
        col = GOLD
        text_outline(d, (W * 0.5 + off, H * 0.37), num_txt, fn, col, stroke=10, anchor="mm")
        ft = font(FB, 70)
        text_outline(d, (W * 0.5 - off, H * 0.60), title, ft, WHITE, stroke=6, anchor="mm")
        if label:
            text_outline(d, (W * 0.5, H * 0.24), label, font(FB, 42), CYAN, stroke=4, anchor="mm")
        r = 52 if not gold else 60
        total = 6; sw = total * 2 * r * 1.15
        x0 = (W - sw) / 2
        lit = 0
        for s in range(stars):
            if t >= 0.30 + s * (0.55 / max(stars, 1) if not gold else 0.30):
                lit += 1
        draw_stars(d, x0, H * 0.70, r, total, lit)
        frames.append(im)
    return frames

def save_png(im, path): im.save(path)

# ------------------------------------------------------------------ áudio sintético
def t_axis(dur): return np.arange(int(dur * SR)) / SR

def sine(f, dur, ph=0.0): return np.sin(2 * np.pi * f * t_axis(dur) + ph)

def lp(x, fc):
    a = math.exp(-2 * math.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    # filtro de um polo (vetorizado por blocos simples)
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x)

def hp(x, fc): return x - lp(x, fc)

def noise(dur, seed=0): return np.random.default_rng(seed).standard_normal(int(dur * SR)).astype(np.float64)

def env_ad(n, a, d):  # ataque/decay exponencial
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1.0) * np.exp(-t / max(d, 1e-4))

def sub_drop(dur=1.4):
    t = t_axis(dur); f = 38 + 70 * np.exp(-t * 5.5)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * env_ad(len(t), 0.003, 0.55) * 0.9 + lp(noise(dur, 1), 220) * env_ad(len(t), 0.002, 0.18) * 0.7)

def hit(dur=1.6, f0=52):
    t = t_axis(dur)
    return (np.sin(2 * np.pi * f0 * t * (1 + 0.5 * np.exp(-t * 9))) * env_ad(len(t), 0.002, 0.6) * 0.9
            + lp(noise(dur, 2), 900) * env_ad(len(t), 0.001, 0.12) * 0.8)

def riser(dur, f_lo=180, f_hi=1400):
    t = t_axis(dur); k = t / dur
    f = f_lo * (f_hi / f_lo) ** k; ph = 2 * np.pi * np.cumsum(f) / SR
    n = hp(noise(dur, 3), 500) * (0.15 + 0.85 * k ** 2)
    return (np.sin(ph) * 0.35 * k + n * 0.5) * (k ** 1.6)

def whoosh(dur=0.7, up=True):
    t = t_axis(dur); k = t / dur
    sh = np.sin(np.pi * k) ** 2
    n = noise(dur, 4)
    fc = 300 + 5000 * (k if up else 1 - k)
    out = np.zeros_like(n); blk = 480
    for i in range(0, len(n), blk):
        seg = n[i:i + blk]; out[i:i + blk] = lp(seg, fc[min(i, len(fc) - 1)])
    return out * sh * 1.6

def tick(f=1900, dur=0.07):
    t = t_axis(dur); return np.sin(2 * np.pi * f * t) * np.exp(-t * 55) * 0.6

def glitch(dur=0.2):
    n = noise(dur, 5); t = t_axis(dur)
    g = (np.sign(np.sin(2 * np.pi * 38 * t)) * 0.5 + 0.5)
    return hp(n, 1500) * g * np.exp(-t * 8) * 0.6

def pop(dur=0.12):
    t = t_axis(dur); return np.sin(2 * np.pi * 740 * t * (1 + 0.6 * np.exp(-t * 30))) * np.exp(-t * 28) * 0.45

def kick(dur=0.35):
    t = t_axis(dur); f = 48 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 0.95

def hat(dur=0.08):
    t = t_axis(dur); return hp(noise(dur, 6), 6000) * np.exp(-t * 45) * 0.4

def snare(dur=0.2):
    t = t_axis(dur); return (hp(noise(dur, 7), 1500) * np.exp(-t * 20) * 0.6 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 28) * 0.4)

def pad(dur, freqs, vol=0.25, bright=900, lfo=0.15, seed=0):
    t = t_axis(dur); out = np.zeros_like(t)
    rng = np.random.default_rng(seed)
    for f in freqs:
        for dt in (-0.004, 0.0, 0.005):
            ph0 = rng.uniform(0, 2 * np.pi)
            saw = 2 * ((f * (1 + dt) * t + ph0 / (2 * np.pi)) % 1.0) - 1
            out += saw / (len(freqs) * 3)
    out = lp(out, bright) * (0.65 + 0.35 * np.sin(2 * np.pi * lfo * t + 1))
    a = np.minimum(t / min(2.0, dur / 3), 1) * np.minimum((dur - t) / min(2.0, dur / 3), 1)
    return out * a * vol

def drone(dur, f=55, vol=0.3):
    t = t_axis(dur)
    x = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.003 * t) + 0.25 * np.sin(2 * np.pi * f * 3.01 * t))
    x = x * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * t))
    a = np.minimum(t / 1.5, 1) * np.minimum((dur - t) / 1.5, 1)
    return x * a * vol

def pulse_bass(dur, bpm, f=55, vol=0.3, pattern=(1, 0, 0.6, 0, 1, 0, 0.6, 0.5)):
    out = np.zeros(int(dur * SR)); step = 60 / bpm / 2
    for i in range(int(dur / step)):
        v = pattern[i % len(pattern)]
        if v:
            n = int(step * 1.6 * SR); t = np.arange(n) / SR
            note = np.sin(2 * np.pi * f * t) * np.exp(-t * 4.5) * v
            s = int(i * step * SR); e = min(s + n, len(out)); out[s:e] += note[:e - s] * vol
    return out

def place(buf, x, t0, gain=1.0):
    s = int(round(t0 * SR))
    if s >= len(buf): return
    if s < 0: x = x[-s:]; s = 0
    e = min(s + len(x), len(buf)); buf[s:e] += x[:e - s] * gain

def fade(x, fi=0.0, fo=0.0):
    y = x.copy(); n = len(y)
    if fi: m = min(int(fi * SR), n); y[:m] *= np.linspace(0, 1, m)
    if fo: m = min(int(fo * SR), n); y[-m:] *= np.linspace(1, 0, m)
    return y

def load_wav_mono(path, sr=SR):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)

def load_clip_audio(src, ss, dur, sr=SR):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(ss), "-t", str(dur), "-i", src, "-vn", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.float32).astype(np.float64)
    return a.reshape(-1, 2)

def voice_env(v, win=0.06):
    from scipy.signal import lfilter
    a = math.exp(-1 / (win * SR))
    e = np.sqrt(np.maximum(lfilter([1 - a], [1, -a], v ** 2), 0))
    e = np.concatenate([e[int(win * SR / 2):], np.zeros(int(win * SR / 2))])
    e = e / (np.percentile(e, 95) + 1e-9)
    return np.clip(e, 0, 1)

def duck(music, env, depth=0.7, atk=0.05, rel=0.35):
    # suaviza o envelope (ataque/decay) e aplica ganho
    g = 1 - depth * env; out = np.zeros_like(g); cur = 1.0
    ka = math.exp(-1 / (atk * SR)); kr = math.exp(-1 / (rel * SR))
    for i in range(0, len(g), 48):
        tgt = g[i]
        cur = tgt + (cur - tgt) * (ka if tgt < cur else kr)
        out[i:i + 48] = cur
    return music * out

def write_wav_stereo(path, L, R):
    y = np.stack([L, R], axis=1); y = np.clip(y, -1, 1)
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
