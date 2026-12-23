"""Montagem: Justice e a trilha de GTA 6 (6 Estrelas). Anton; só clipes do acervo do curso."""
import sys, os, subprocess, hashlib
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ThreadPoolExecutor
from lib_av import SR, lp, load_wav_mono, voice_env, duck, place, write_wav_stereo, t_axis, whoosh

W, H, FPS = 1920, 1080, 30
LIB = "/tmp/6e3/rad"
SRCS = {"aero": f"{LIB}/r_aerobarco_pantano.mp4", "ponte": f"{LIB}/r_ponte_keys.mp4", "pier": f"{LIB}/r_pier_amanhecer.mp4",
        "marina": f"{LIB}/r_marina_noite.mp4", "mans": f"{LIB}/r_mansoes_canal.mp4", "estrada": f"{LIB}/r_estrada_lake.mp4",
        "passarela": f"{LIB}/r_passarela_pantano.mp4"}
VOICE = "/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340/d56340fa-gta6_justice_trilha_score_longo.wav"
WORK = "/tmp/6e3/work_justice"; os.makedirs(WORK, exist_ok=True)
OUT = "/tmp/6e3/out/video_justice.mp4"
MODE = sys.argv[1] if len(sys.argv) > 1 else "all"
fr = lambda t: int(round(t * FPS))
FONT_B = "/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
FONT_R = FONT_B
WHITE = (255, 255, 255, 255); GREY = (184, 188, 198, 255); GOLD = (255, 197, 61, 255); RED = (230, 90, 80, 255); BOX = (0, 0, 0, 178)
def F(sz, bold=True): return ImageFont.truetype(FONT_B if bold else FONT_R, sz)

VOICE_END = 340.28; END_SCREEN = 20.0; TOTAL = VOICE_END + END_SCREEN

S = []
def C(t0, t1, src, ss, **o): S.append((t0, t1, "clip", dict(src=src, ss=float(ss), **o)))
def X(t0, t1, kind, **o): S.append((t0, t1, kind, o))
SRCS.update({"inc": f"{LIB}/r_incendio_estrada.mp4", "jet": f"{LIB}/r_jetski_keys.mp4", "temp": f"{LIB}/r_tempestade_praia.mp4",
             "trilha": f"{LIB}/r_trilha_floresta.mp4", "pantano": f"{LIB}/r_pantano_agua.mp4"})
C(0.00, 3.30, "inc", 2); C(3.30, 6.40, "jet", 2); C(6.40, 11.40, "marina", 6); C(11.40, 17.20, "ponte", 3)
C(17.20, 24.30, "estrada", 5); C(24.30, 31.00, "aero", 4)
X(31.00, 37.50, "title")
C(37.50, 47.00, "pier", 3); C(47.00, 54.50, "mans", 2); C(54.50, 62.40, "ponte", 14)
X(62.40, 89.00, "albums")
X(89.00, 101.00, "quem")
C(101.00, 112.80, "aero", 10)
X(112.80, 121.30, "doisanos")
C(121.30, 128.40, "passarela", 3); C(128.40, 135.80, "mans", 10); C(135.80, 138.40, "marina", 14)
X(138.40, 156.00, "modular")
C(156.00, 165.80, "temp", 4)
X(165.80, 177.30, "anos25")
X(177.30, 189.00, "rockstar")
X(189.00, 201.60, "sistema")
C(201.60, 209.50, "pantano", 8); C(209.50, 217.00, "estrada", 12)
X(217.00, 235.00, "faixas")
X(235.00, 248.80, "contagens")
X(248.80, 264.00, "daft")
X(264.00, 273.00, "ultima")
C(273.00, 283.70, "pantano", 3)
X(283.70, 311.00, "resumo")
C(311.00, 322.00, "aero", 18)
X(322.00, 331.00, "pergunta")
C(331.00, VOICE_END, "passarela", 14)
X(VOICE_END, TOTAL, "end")

# ---------------------------------------------------------------- overlays
OV = []
def canvas(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def save_ov(im, a, b):
    p = f"{WORK}/ov_{hashlib.md5((str(a) + str(b)).encode()).hexdigest()[:10]}.png"; im.save(p); OV.append(dict(png=p, a=a, b=b))
def chapter(txt, a, dur=2.6):
    im = canvas(); d = ImageDraw.Draw(im); f = F(46); w = d.textlength(txt, font=f)
    d.rectangle([70, 930, 78, 990], fill=GOLD); d.rectangle([78, 930, 78 + w + 40, 990], fill=BOX)
    d.text((98, 960), txt, font=f, fill=WHITE, anchor="lm"); save_ov(im, a, a + dur)
def lower(txt, a, dur=3.4):
    im = canvas(); d = ImageDraw.Draw(im); f = F(30, bold=False); w = d.textlength(txt, font=f)
    d.rectangle([70, 1000, 70 + w + 32, 1046], fill=BOX); d.text((86, 1023), txt, font=f, fill=GREY, anchor="lm"); save_ov(im, a, a + dur)
def center_text(txt, a, b, y=150, size=56):
    im = canvas(); d = ImageDraw.Draw(im); f = F(size); w = d.textlength(txt, font=f)
    d.rectangle([W / 2 - w / 2 - 30, y - 44, W / 2 + w / 2 + 30, y + 44], fill=BOX)
    d.text((W / 2, y), txt, font=f, fill=WHITE, anchor="mm"); save_ov(im, a, b)

lower("Imagens ilustrativas do jogo · acervo do curso", 0.4, 4.6)
chapter("O DESAFIO", 121.4)
lower("REPORTADO · entrevistas citadas por vários veículos", 102.4, 5.0)
lower("Imagens ilustrativas do jogo · acervo do curso", 311.4, 4.0)

# ---------------------------------------------------------------- gráficos
def still(src, t):
    p = f"{WORK}/still_{src}_{t:.1f}.png"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", SRCS[src], "-frames:v", "1", "-vf", f"scale={W}:{H}", p], check=True)
    return Image.open(p).convert("RGB")
def bgimg(spec, dim=0.30, blur=18):
    im = still(spec[0], spec[1]).filter(ImageFilter.GaussianBlur(blur)); return Image.eval(im, lambda v: int(v * dim))
def wrap(d, txt, f, maxw):
    out, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out

BG = {"title": ("aero", 14.0), "albums": ("marina", 12.0), "quem": ("pier", 6.0), "doisanos": ("ponte", 10.0), "modular": ("estrada", 8.0),
      "anos25": ("aero", 20.0), "rockstar": ("mans", 8.0), "sistema": ("marina", 16.0), "faixas": ("estrada", 14.0), "contagens": ("pier", 10.0),
      "daft": ("ponte", 18.0), "ultima": ("aero", 24.0), "resumo": ("mans", 12.0), "pergunta": ("ponte", 20.0)}
CON = (60, 190, 120, 255); REP = (255, 197, 61, 255); NAO = (230, 90, 80, 255)

def m_frames(kind, n, o):
    base = (bgimg(BG[kind]) if kind in BG else Image.new("RGB", (W, H), (12, 13, 18))).convert("RGBA")
    for k in range(n):
        t = k / FPS; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        a = lambda delay: max(0.0, min(1.0, (t - delay) / 0.35))
        def col(c, al): return (c[0], c[1], c[2], int(255 * al))
        def head(txt, al=None, y=130):
            al = a(0.1) if al is None else al
            d.text((W / 2, y), txt, font=F(86), fill=col(WHITE, al), anchor="mm")
            d.rectangle([W / 2 - 90, y + 62, W / 2 + 90, y + 68], fill=col(GOLD, al))
        def chip(txt, cx, y, al, c=GOLD, sz=40):
            f = F(sz); w = d.textlength(txt, font=f) + 48
            d.rectangle([cx - w / 2, y - 34, cx + w / 2, y + 34], fill=(20, 21, 28, int(235 * al)), outline=col(c, al), width=3)
            d.text((cx, y + 2), txt, font=f, fill=col(c, al), anchor="mm")
        def line(txt, y, al, c=WHITE, sz=62, x=W / 2, anchor="mm"):
            f = F(sz)
            while d.textlength(txt, font=f) > 1640 and sz > 30: sz -= 2; f = F(sz)
            d.text((x, y), txt, font=f, fill=col(c, al), anchor=anchor)
        def panel(x0, y0, x1, y1, al, c=(80, 84, 94)):
            d.rectangle([x0, y0, x1, y1], fill=(24, 26, 34, int(232 * al)), outline=col(c, al), width=3)
        if kind == "title":
            for i, ln in enumerate(["COMO A JUSTICE FEZ A TRILHA", "DE GTA 6"]): d.text((W / 2, 340 + i * 120), ln, font=F(104), fill=col(WHITE, a(0.1)), anchor="mm")
            d.rectangle([W / 2 - 90, 560, W / 2 + 90, 566], fill=col(GOLD, a(0.1)))
            line("A MÚSICA QUE REAGE AO JOGADOR", 680, a(1.2), GOLD, 56)
            line("O QUE FOI CONFIRMADO · O QUE FOI REPORTADO · O QUE NINGUÉM SABE", 800, a(2.4), GREY, 38)
        elif kind == "albums":
            head("DOIS LANÇAMENTOS, DUAS FUNÇÕES")
            for i, (x0, nm, sub, dt, dl) in enumerate([(160, "THE ALBUM", "34 faixas originais", "19 DE NOVEMBRO", 6.0), (1000, "ORIGINAL SCORE", "assinado pela Justice", "11 DE DEZEMBRO", 18.4)]):
                al = a(dl); panel(x0, 290, x0 + 760, 800, al, GOLD if i else (80, 84, 94))
                d.text((x0 + 380, 400), nm, font=F(70), fill=col(WHITE, al), anchor="mm")
                d.text((x0 + 380, 520), sub, font=F(48), fill=col(GREY, al), anchor="mm")
                d.text((x0 + 380, 620), dt, font=F(54), fill=col(GOLD, al), anchor="mm")
                d.text((x0 + 380, 730), "músicas e canções" if i == 0 else "trilha que acompanha o jogo", font=F(40), fill=col(GREY, al), anchor="mm")
            chip("CONFIRMADO · Rockstar", W / 2, 920, a(8.0), CON)
        elif kind == "quem":
            head("JUSTICE")
            line("dupla francesa de música eletrônica", 330, a(0.6), WHITE, 58)
            line("GASPARD AUGÉ  ·  XAVIER DE ROSNAY", 470, a(4.4), GOLD, 74)
            line("apresentados pela Rockstar como vencedores do Grammy", 610, a(8.4), WHITE, 50)
            chip("CONFIRMADO · Rockstar", W / 2, 780, a(9.0), CON)
        elif kind == "doisanos":
            head("QUANTO TEMPO DE TRABALHO?")
            line("CERCA DE DOIS ANOS", 450, a(0.6), WHITE, 120)
            line("em segredo, segundo reportagens", 590, a(1.4), GREY, 52)
            chip("REPORTADO", W / 2 - 230, 760, a(2.2), REP); chip("A Rockstar não detalhou prazos", W / 2 + 190, 760, a(5.4), NAO, 36)
        elif kind == "modular":
            head("MÚSICA MODULAR")
            items = [("Não sabem quantas horas gravaram", 2.9), ("Sequências de loops", 9.2), ("Você não ouve o mesmo loop duas vezes", 13.9)]
            for i, (tx, dl) in enumerate(items):
                al = a(dl); y = 340 + i * 150; panel(220, y - 55, 1700, y + 55, al)
                d.rectangle([220, y - 55, 232, y + 55], fill=col(GOLD, al)); line(tx, y, al, WHITE, 58, x=270, anchor="lm")
            chip("REPORTADO · BBC, via Mixmag Asia", W / 2, 880, a(3.2), REP)
        elif kind == "anos25":
            head("MAIS MÚSICA DO QUE EM 25 ANOS?")
            line("Gaspard Augé fez essa comparação", 380, a(1.0), WHITE, 58)
            line("EM TOM DE BRINCADEIRA", 520, a(3.6), GOLD, 90)
            line("Não é uma contagem oficial", 660, a(6.2), GREY, 56)
            chip("REPORTADO", W / 2 - 160, 820, a(7.0), REP); chip("NÃO OFICIAL", W / 2 + 160, 820, a(7.6), NAO)
        elif kind == "rockstar":
            head("A DESCRIÇÃO OFICIAL")
            line("Composições ajustadas dinamicamente", 340, a(2.4), WHITE, 66)
            line("às formas de o jogador interagir", 450, a(5.2), WHITE, 66)
            line("com Vice City e Leonida", 560, a(7.6), GOLD, 66)
            line("ao longo da história de Jason e Lucia", 670, a(9.6), WHITE, 56)
            chip("CONFIRMADO · Rockstar", W / 2, 840, a(2.4), CON)
        elif kind == "sistema":
            head("COMO O JOGO ESCOLHE CADA TRECHO?")
            line("A Rockstar não explicou", 420, a(2.6), WHITE, 100)
            line("Quem promete mostrar o mecanismo por dentro", 580, a(7.4), GREY, 52)
            line("está inventando", 660, a(10.6), GREY, 52)
            chip("NÃO VERIFICADO", W / 2, 820, a(3.4), NAO)
        elif kind == "faixas":
            head("ORIGINAL SCORE · 30 FAIXAS + BÔNUS DIGITAIS")
            for i, (tx, dl) in enumerate([("Starting from Zero (feat. Michael McDonald)", 4.8), ("Ambulance Ride", 10.0), ("Speedboat Sunset", 11.6)]):
                al = a(dl); y = 330 + i * 120; panel(300, y - 46, 1620, y + 46, al); line(tx, y, al, WHITE, 54)
            line("SINGLES ANTES DO ÁLBUM", 740, a(14.4), GOLD, 46)
            line("Flower in a Hurricane  ·  Pusher", 820, a(15.6), WHITE, 56)
            chip("CONFIRMADO · Rockstar", W / 2, 940, a(0.6), CON, 34)
        elif kind == "contagens":
            head("QUANTAS FAIXAS, AFINAL?")
            for i, (tx, dl) in enumerate([("30", 3.8), ("50", 5.0), ("51", 6.2)]):
                al = a(dl); x = W / 2 - 360 + i * 360; d.text((x, 450), tx, font=F(190), fill=col(WHITE, al), anchor="mm")
            line("as fontes não batem entre si", 640, a(7.4), GREY, 54)
            line("Eu fico com o número da página da Rockstar", 740, a(10.8), WHITE, 56)
            chip("NÃO VERIFICADO", W / 2 - 200, 880, a(7.6), NAO); chip("CONFIRMADO: 30 + bônus", W / 2 + 200, 880, a(11.4), CON, 36)
        elif kind == "daft":
            head("O BOATO DO DAFT PUNK")
            line("A trilha teria sido recusada pelo Daft Punk?", 380, a(3.0), WHITE, 60)
            line("A DUPLA DISSE QUE É FALSO", 560, a(8.8), GOLD, 96)
            chip("REPORTADO · entrevista à GQ", W / 2, 760, a(9.4), REP)
        elif kind == "ultima":
            head("PRIMEIRA E ÚLTIMA")
            line("Xavier de Rosnay disse que esta é provavelmente", 380, a(2.2), WHITE, 58)
            line("a primeira e a última trilha de videogame", 480, a(4.6), WHITE, 58)
            line("que a Justice vai fazer", 580, a(6.8), GOLD, 66)
            chip("REPORTADO", W / 2, 760, a(7.6), REP)
        elif kind == "resumo":
            head("O QUE SABEMOS E O QUE NÃO")
            cols = [("CONFIRMADO", CON, 0.8, ["Lançamento do Original Score", "Descrição oficial da Rockstar", "Faixas que ela nomeou"]),
                    ("REPORTADO", REP, 8.4, ["Trabalho modular", "Tempo de produção", "Brincadeira dos 25 anos", "Desmentido sobre Daft Punk"]),
                    ("NÃO SABEMOS", NAO, 17.9, ["Como o jogo escolhe cada trecho", "Quantas horas de música existem", "Contagem final de faixas"])]
            for i, (nm, c, dl, its) in enumerate(cols):
                x0 = 120 + i * 590; al = a(dl); panel(x0, 280, x0 + 560, 880, al, c)
                d.text((x0 + 280, 340), nm, font=F(58), fill=col(c, al), anchor="mm")
                for j, it in enumerate(its):
                    for q, ln in enumerate(wrap(d, it, F(40), 500)): d.text((x0 + 30, 440 + j * 105 + q * 46), ln, font=F(40), fill=col(WHITE, a(dl + 0.7 + j * 1.0)), anchor="lm")
        elif kind == "pergunta":
            head("E VOCÊ?")
            line("Já percebeu a música mudar", 380, a(1.0), WHITE, 84)
            line("durante uma missão ou perseguição?", 500, a(3.0), WHITE, 84)
            line("EM QUAL MOMENTO? CONTE NOS COMENTÁRIOS", 700, a(6.6), GOLD, 62)
        out_ = base.copy(); out_.alpha_composite(im); yield out_.convert("RGB")

def fix_frames(frames):
    return frames

def render_frames(frames, out):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for im in frames: p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()

GRADE = "eq=contrast=1.04:saturation=1.02"
def make_seg(i):
    t0, t1, kind, o = SEGS[i]; n = fr(t1) - fr(t0); d = n / FPS; out = f"{WORK}/seg_{i:03d}.mp4"
    if os.path.exists(out) and os.path.getsize(out) > 1000: return out
    if kind == "clip":
        chain = [f"fps={FPS}", f"scale={W}:{H}:flags=lanczos", "setsar=1", GRADE]
        mine = [e for e in OV if e["b"] > t0 + 0.01 and e["a"] < t1 - 0.01]
        inputs = ["-ss", f"{o['ss']:.3f}", "-i", SRCS[o["src"]]]
        fc = "[0:v]" + ",".join(chain) + "[v0]"; cur = "v0"
        for k, e in enumerate(mine):
            inputs += ["-loop", "1", "-t", f"{d:.3f}", "-i", e["png"]]
            a = max(0, e["a"] - t0); b = min(d, e["b"] - t0)
            fc += f";[{cur}][{k + 1}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})':format=auto[o{k}]"; cur = f"o{k}"
        fc += f";[{cur}]format=yuv420p[vout]"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y"] + inputs + ["-frames:v", str(n), "-filter_complex", fc, "-map", "[vout]", "-an",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), out], check=True)
        return out
    if kind == "end":
        bg = Image.new("RGB", (W, H), (12, 13, 18)); dr = ImageDraw.Draw(bg, "RGBA")
        dr.text((W / 2, 150), "OBRIGADO POR ASSISTIR", font=F(56), fill=WHITE, anchor="mm")
        dr.text((W / 2, 215), "6 ESTRELAS", font=F(34), fill=GOLD, anchor="mm")
        dr.rounded_rectangle([160, 330, 1060, 840], radius=20, outline=(255, 255, 255, 60), width=3)
        dr.ellipse([1340, 420, 1700, 780], outline=(255, 255, 255, 60), width=3)
        frames = (bg for _ in range(n))
    else:
        mine = [e for e in OV if e["b"] > t0 + 0.01 and e["a"] < t1 - 0.01]
        lays = [(Image.open(e["png"]), e["a"], e["b"]) for e in mine]
        def gen():
            for k, im in enumerate(m_frames(kind, n, o)):
                tt = t0 + k / FPS
                if lays:
                    im = im.convert("RGBA")
                    for L, a, b in lays:
                        if a <= tt <= b: im.alpha_composite(L)
                    im = im.convert("RGB")
                yield im
        frames = gen()
    render_frames(frames, out); return out

SEGS = sorted(S, key=lambda s: s[0])
def check():
    prev = 0.0; bad = []
    for t0, t1, k, o in SEGS:
        if abs(t0 - prev) > 0.02: bad.append((round(prev, 2), round(t0, 2), k))
        prev = t1
    print("segmentos", len(SEGS), "fim", round(prev, 2), "descontinuidades", bad); return not bad

def build_video():
    with ThreadPoolExecutor(2) as ex: outs = list(ex.map(make_seg, range(len(SEGS))))
    with open(f"{WORK}/list.txt", "w") as f:
        for o_ in outs: f.write(f"file '{o_}'\n")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/list.txt", "-c", "copy", f"{WORK}/video_all.mp4"], check=True)
    print("vídeo ok")

def soft_pad(dur, freqs, seed=0):
    t = t_axis(dur); out = np.zeros_like(t); rng = np.random.default_rng(seed)
    for f in freqs:
        for dt in (-0.0025, 0.0, 0.003):
            out += np.sin(2 * np.pi * f * (1 + dt) * t + rng.uniform(0, 6.28)) / (len(freqs) * 3)
            out += 0.25 * np.sin(2 * np.pi * 2 * f * (1 + dt) * t) / (len(freqs) * 3)
    env = np.minimum(t / 2.5, 1) * np.minimum((dur - t) / 2.5, 1)
    return lp(out, 1400) * env * (0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t))

def build_audio():
    N = int(TOTAL * SR) + SR
    V = np.zeros(N); v = load_wav_mono(VOICE); V[:len(v)] = v; V *= 10 ** (-3 / 20)
    env = voice_env(V)
    chords = [[110.0, 164.81, 220.0, 261.63], [87.31, 130.81, 174.61, 220.0], [130.81, 196.0, 261.63, 329.63], [98.0, 146.83, 196.0, 246.94]]
    music = np.zeros(N); t = 0.0; k = 0
    while t < TOTAL: place(music, soft_pad(9.0, chords[k % 4], seed=k), t); t += 8.0; k += 1
    vr = float(np.sqrt(np.mean(V[np.abs(V) > 0.01] ** 2))); mr = float(np.sqrt(np.mean(music ** 2)))
    music = music / (mr + 1e-9) * vr * 0.07
    music = duck(music, env, 0.45, atk=0.15, rel=0.6)
    music[int((TOTAL - 4) * SR):int(TOTAL * SR)] *= np.linspace(1, 0, int(4 * SR)); music[int(TOTAL * SR):] = 0
    for t0_, t1_, k_, o_ in SEGS:
        if k_ != 'clip' and t0_ > 1: place(music, whoosh(0.6) * vr * 0.10, t0_ - 0.2)
    n = int(TOTAL * SR); L = V[:n] + music[:n]
    write_wav_stereo(f"{WORK}/mix_raw.wav", L, L); write_wav_stereo(f"{WORK}/trilha.wav", music[:n] * 4, music[:n] * 4)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", f"{WORK}/mix.wav"], check=True)
    print("áudio ok")

if __name__ == "__main__":
    if not check(): sys.exit(1)
    if MODE in ("video", "all"): build_video()
    if MODE in ("audio", "all"): build_audio()
    if MODE == "all":
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/video_all.mp4", "-i", f"{WORK}/mix.wav", "-map", "0:v", "-map", "1:a",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-maxrate", "8M", "-bufsize", "16M", "-threads", "4",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True)
        print("final ok")
