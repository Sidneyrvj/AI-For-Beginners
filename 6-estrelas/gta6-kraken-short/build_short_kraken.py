"""Short v2 (estilo referência + Anton): Xbox suspendeu jogadores por conquista de GTA 6."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw
import build_snap as B
from lib_av import SR, load_wav_mono, voice_env, duck, place, write_wav_stereo

W, H, FPS = 1080, 1920, 30
VOICE = "/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340/e53d054f-short_gta6_naufragio_tentaculos_kodiak_queen.wav"
LIB = "/tmp/6e3/radv"
WORK = "/tmp/6e3/work_kraken"; os.makedirs(WORK, exist_ok=True)
OUT = "/tmp/6e3/out/short_kraken.mp4"
DUR = 45.3
fr = lambda t: int(round(t * FPS))
WHITE, GREY, GOLD = B.WHITE, B.GREY, B.GOLD
RED = (230, 90, 80, 255)
from PIL import ImageFont
ANTON = "/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
class _B: pass
def FA(sz, bold=True): return ImageFont.truetype(ANTON, sz)
B.F = FA
RAD = "/tmp/6e3/rad"

# (t0, t1, tipo, arg, entrada): tipo "clip" ou "card"
def cuts(t0, t1, clips, durs):
    res = []; t = t0
    for i, ((c, ss), d_) in enumerate(zip(clips, durs)):
        e = t1 if i == len(clips) - 1 else t + d_
        res.append((t, e, "rclip", c, ss, i)); t = e
    return res
CARDBG = {"cv": ("k_polvo.mp4", 3), "kodiak": ("k_kraken.mp4", 20), "poster": ("k_polvo.mp4", 10), "nao": ("k_kraken.mp4", 24)}
SEG = (cuts(0.0, 15.5, [("k_kraken.mp4", 25), ("k_polvo.mp4", 5), ("k_polvo.mp4", 12), ("k_kraken.mp4", 28), ("k_polvo.mp4", 0)], [3.1, 2.6, 3.4, 3.0, 3.4])
       + [(15.5, 21.4, "card", "cv", None, 0), (21.4, 27.3, "card", "kodiak", None, 0), (27.3, 32.4, "card", "poster", None, 0), (32.4, 40.3, "card", "nao", None, 0)]
       + cuts(40.3, DUR, [("k_kraken.mp4", 22), ("k_polvo.mp4", 8)], [2.6, 2.4]))
CAP = [
    (0.10, 7.60, "No fundo do mar de GTA 6, tem um naufrágio cercado por tentáculos gigantes, e as fontes nem concordam sobre o que ele é.", ["naufrágio", "tentáculos", "nem"]),
    (8.30, 12.80, "Ele fica ao sul de Vice City, bem longe da costa, segundo guias de jogadores.", ["sul", "guias"]),
    (13.20, 15.40, "Você mergulha e dá de cara com a estrutura.", ["mergulha"]),
    (15.65, 17.40, "Algumas fontes chamam de criatura.", ["criatura."]),
    (17.85, 21.00, "Outras dizem que é uma estrutura, quase uma escultura de metal.", ["escultura"]),
    (21.75, 26.90, "Um guia aponta que ele lembra o Kodiak Queen, um naufrágio de verdade nas Ilhas Virgens Britânicas.", ["Kodiak", "Queen,"]),
    (27.50, 32.10, "E tem mais uma pista: uma criatura roxa já aparecia no pôster oficial do mapa da Rockstar.", ["roxa", "pôster"]),
    (32.70, 37.45, "Mas, até agora, ninguém mostrou um encontro confirmado, e ele não tem função conhecida no jogo.", ["ninguém", "confirmado,"]),
    (38.05, 40.10, "A Rockstar também não explicou.", ["não"]),
    (40.45, 43.10, "Criatura ou escultura? Qual é a sua teoria?", ["Criatura", "escultura?"]),
    (43.60, 45.10, "Conta nos comentários.", ["comentários."]),
]

def caption(txt, keys):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = B.F(92)
    txt = txt.upper(); lines = B.wrap(d, txt, f, 960); y = 1480 - (len(lines) * 104) // 2
    kk = [k.upper().strip(",.?") for k in keys]
    for ln in lines:
        words = ln.split(); widths = [d.textlength(w + " ", font=f) for w in words]
        x = (W - sum(widths) + d.textlength(" ", font=f)) / 2
        for w, wd in zip(words, widths):
            d.text((x, y), w, font=f, fill=GOLD if w.upper().strip(",.?") in kk else WHITE, stroke_width=7, stroke_fill=(0, 0, 0)); x += wd
        y += 104
    return im

def top_tag():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 1830), "Imagens ilustrativas · acervo do curso", font=B.F(26, False), fill=(200, 200, 200, 200), anchor="mm")
    return im

def label(text, sub=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    h = 100 if sub is None else 140
    d.rectangle([90, 410, W - 90, 410 + h], fill=(10, 11, 16, 225)); d.rectangle([90, 410, 98, 410 + h], fill=GOLD)
    d.text((125, 450), text, font=B.F(30), fill=GOLD, anchor="lm")
    if sub: d.text((125, 500), sub, font=B.F(32, False), fill=WHITE, anchor="lm")
    return im

from PIL import ImageFilter
def bgcard():
    p = f"{WORK}/bgstill.png"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "12", "-i", f"{LIB}/marina.mp4", "-frames:v", "1", p], check=True)
    im = Image.open(p).convert("RGB").filter(ImageFilter.GaussianBlur(22))
    return Image.eval(im, lambda v: int(v * 0.30)).convert("RGBA")

def card_frames(kind, n):
    base = bgcard()
    for k in range(n):
        t = k / FPS; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        a = lambda delay: max(0.0, min(1.0, (t - delay) / 0.35))
        col = lambda c, al: (c[0], c[1], c[2], int(255 * al))
        def chip(txt, y, al, c=GOLD):
            f = B.F(40); w = d.textlength(txt, font=f) + 70
            d.rectangle([W / 2 - w / 2, y - 38, W / 2 + w / 2, y + 38], outline=col(c, al), width=3, fill=(12, 13, 18, int(200 * al)))
            d.text((W / 2, y), txt, font=f, fill=col(c, al), anchor="mm")
        def row(y, head, sub, al, hi=False):
            d.rectangle([100, y - 85, W - 100, y + 85], fill=(28, 30, 38, int(200 * al)), outline=col(GOLD if hi else (90, 94, 104), al), width=3 if hi else 2)
            d.text((140, y - 22 if sub else y), head, font=B.F(50), fill=col(GOLD if hi else WHITE, al), anchor="lm")
            if sub: d.text((140, y + 36), sub, font=B.F(38, False), fill=col(WHITE, al), anchor="lm")
        def two(y, a1, a2, hi=None):
            for j, (txt, al_) in enumerate([a1, a2]):
                x0 = 80 + j * 450
                d.rectangle([x0, y - 120, x0 + 450 - 20, y + 120], fill=(28, 30, 38, int(200 * al_)), outline=col(GOLD if hi == j else (110, 114, 124), al_), width=3)
                d.text((x0 + 215, y), txt, font=B.F(66), fill=col(WHITE, al_), anchor="mm")
        if kind == "cv":
            chip("REPORTADO · FONTES DIVERGEM", 470, a(0.2))
            two(760, ("CRIATURA?", a(0.3)), ("ESCULTURA?", a(2.0)))
            d.text((W / 2, 1000), "Sem consenso entre os guias", font=B.F(40, False), fill=col(GREY, a(3.8)), anchor="mm")
        elif kind == "kodiak":
            chip("UM GUIA APONTA", 470, a(0.2), GOLD)
            row(760, "KODIAK QUEEN", "naufrágio real · Ilhas Virgens Britânicas", a(0.4), hi=True)
            d.text((W / 2, 1000), "Semelhança citada por um guia, sem confirmação", font=B.F(36, False), fill=col(GREY, a(2.4)), anchor="mm")
        elif kind == "poster":
            chip("REPORTADO", 470, a(0.2))
            row(760, "PÔSTER OFICIAL DO MAPA", "criatura roxa no pôster da Rockstar", a(0.4), hi=True)
            d.text((W / 2, 1000), "Ligação com o naufrágio não confirmada", font=B.F(36, False), fill=col(GREY, a(2.8)), anchor="mm")
        elif kind == "nao":
            chip("NÃO CONFIRMADO", 470, a(0.2), RED)
            for i, (h, dl) in enumerate([("Encontro com criatura", 0.4), ("Função no jogo", 2.8), ("Explicação da Rockstar", 5.4)]):
                row(700 + i * 200, h, None, a(dl))
        yield im

def render_seg(i):
    t0, t1, typ, arg, ss, k_ = SEG[i]; n = fr(t1) - fr(t0); out = f"{WORK}/seg_{i:02d}.mp4"
    if typ == "rclip":
        zi = "z='min(zoom+0.0009\\,1.10)'"; zo = "z='if(eq(on\\,1)\\,1.10\\,max(zoom-0.0009\\,1.0))'"
        xs = ["x='iw/2-(iw/zoom/2)'", "x='iw/2-(iw/zoom/2)+on*0.35'", "x='iw/2-(iw/zoom/2)-on*0.35'", "x='iw/2-(iw/zoom/2)'"]
        z = zi if k_ % 2 == 0 else zo
        vf = (f"fps={FPS},scale=-2:{H},crop={W}:{H},zoompan={z}:d=1:{xs[k_ % 4]}:y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},{B.GRADE},noise=alls=6:allf=t,format=yuv420p")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", f"{RAD}/{arg}", "-frames:v", str(n), "-vf", vf,
                        "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), out], check=True)
    elif typ == "clip":
        vf = f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},{B.GRADE},format=yuv420p"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", f"{LIB}/{arg}", "-frames:v", str(n), "-vf", vf,
                        "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), out], check=True)
    else:
        bg, bss = CARDBG[arg]
        fc = f"[0:v]fps={FPS},scale=-2:{H},crop={W}:{H},boxblur=20:2,eq=brightness=-0.22:saturation=0.95,noise=alls=5:allf=t,format=yuv420p[b];[b][1:v]overlay=shortest=1:format=auto,format=yuv420p[o]"
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(bss), "-i", f"{RAD}/{bg}", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-filter_complex", fc, "-map", "[o]", "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", out], stdin=subprocess.PIPE)
        for im in card_frames(arg, n): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()
    return out

outs = [render_seg(i) for i in range(len(SEG))]
with open(f"{WORK}/list.txt", "w") as f:
    for o in outs: f.write(f"file '{o}'\n")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/list.txt", "-c", "copy", f"{WORK}/base.mp4"], check=True)

ov = [(top_tag(), 0.0, DUR)]
ov += [(caption(t, k), a, b) for a, b, t, k in CAP]
inputs = ["-i", f"{WORK}/base.mp4"]; chain = []; cur = "0:v"
for i, (im, a, b) in enumerate(ov):
    p = f"{WORK}/ov_{i}.png"; im.save(p); inputs += ["-loop", "1", "-t", f"{DUR:.2f}", "-i", p]
    chain.append(f"[{cur}][{i + 1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})':format=auto[v{i}]"); cur = f"v{i}"
chain.append(f"[{cur}]format=yuv420p[vout]")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y"] + inputs + ["-filter_complex", ";".join(chain), "-map", "[vout]", "-an",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", str(FPS), f"{WORK}/video.mp4"], check=True)

N = int(DUR * SR) + SR
V = np.zeros(N); v = load_wav_mono(VOICE); V[:len(v)] = v; V *= 10 ** (-3 / 20)
music = np.zeros(N); chords = [[110.0, 164.81, 220.0, 261.63], [87.31, 130.81, 174.61, 220.0], [130.81, 196.0, 261.63, 329.63], [98.0, 146.83, 196.0, 246.94]]
for k in range(9): place(music, B.soft_pad(8.0, chords[k % 4], seed=k), k * 6.5)
vr = float(np.sqrt(np.mean(V[np.abs(V) > 0.01] ** 2))); music = music / (np.sqrt(np.mean(music ** 2)) + 1e-9) * vr * 0.07
music = duck(music, voice_env(V), 0.45, atk=0.15, rel=0.6)
n = int(DUR * SR); music[n - int(2 * SR):n] *= np.linspace(1, 0, int(2 * SR))
L = V[:n] + music[:n]
write_wav_stereo(f"{WORK}/mix_raw.wav", L, L)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", f"{WORK}/mix.wav"], check=True)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/video.mp4", "-i", f"{WORK}/mix.wav", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True)
print("short xbox ok")
