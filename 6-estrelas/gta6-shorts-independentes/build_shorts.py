"""Shorts independentes (6 Estrelas), com a voz do usuário.
A = 'GTA quase nasceu como jogo de polícia'  -> estilo ARQUIVO ANTIGO (sépia + grão + cartões de papel; a cor volta quando a história vira crime)
B = '800 milhões em 24 horas'               -> estilo CONTADOR (números animados, barras comparativas, painel inferior)
Uso: python3 build_shorts.py A|B"""
import re, sys, os, unicodedata, math, random, subprocess
sys.path.insert(0, "/home/user/AI-For-Beginners/6-estrelas/_motor")
from ref_short import *
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); R = "/tmp/6e3/rad"; UP = "/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340"
WHT = (255, 255, 255); PAPER = (236, 226, 200); INK = (38, 30, 24); GRN = (60, 220, 130); REDC = (232, 36, 36)
KEY = sys.argv[1] if len(sys.argv) > 1 else "A"
CFG = dict(A=dict(voice=f"{UP}/db3c1d9f-gta_quase_policia.wav", dur=55.9, tr=f"{HERE}/transcricao_A.txt", work="/tmp/6e3/work_shA", out="/tmp/6e3/out/short_gta_policia.mp4"),
           B=dict(voice=f"{UP}/b3c600c6-gta_v_800_milhoes.wav", dur=48.7, tr=f"{HERE}/transcricao_B.txt", work="/tmp/6e3/work_shB", out="/tmp/6e3/out/short_gta_800milhoes.mp4"))[KEY]
DUR = CFG["dur"]; WORK = CFG["work"]; os.makedirs(WORK, exist_ok=True)
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
CH = []
for l in open(CFG["tr"]):
    m = re.match(r"\[\s*([\d.]+)-\s*([\d.]+)\]\s*(.*)", l)
    if m: CH.append((float(m[1]), float(m[2]), norm(m[3])))
def at(ph):
    p = norm(ph)
    for a, b, t in CH:
        i = t.find(p)
        if i >= 0: return a + (b - a) * i / max(1, len(t))
    raise SystemExit("âncora não achada: " + ph)
ease = lambda x: 1 - (1 - max(0.0, min(1.0, x))) ** 3

# ------------------------------------------------------------------ roteiro de cenas
if KEY == "A":
    EV = [  # (âncora, clip, ss, evento)
        (0.0, "y_suv_centro", 4, dict(kind="big", lines=[("GTA QUASE NASCEU", WHT, 118), ("COMO JOGO", GOLD, 150), ("DE POLÍCIA", GOLD, 150)], y=930)),
        ("Antes de se chamar", "y_ferrovia", 6, dict(kind="paper", title="ANTES DO GTA", big="RACE'N'CHASE", small="DMA Design · Escócia", chip=("CONFIRMADO", GRN, "documento de design"))),
        ("O documento de design", "y_r32", 14, dict(kind="paper", title="DOCUMENTO DE DESIGN", big="MARÇO DE 1995", small="corrida e perseguição · vista de cima", chip=("CONFIRMADO", GRN, "publicado em 2011"))),
        ("jogaria como policial", "y_orla_6est", 4, dict(kind="big", lines=[("VOCÊ JOGARIA", WHT, 130), ("COMO POLICIAL", GOLD, 140)], y=980)),
        ("Só que o projeto atrasou", "y_r32", 6, dict(kind="big", lines=[("MAS O PROJETO", WHT, 120), ("ATRASOU", REDC, 190)], y=1000)),
        ("Era pra sair", "y_cacajato", 5, dict(kind="paper", title="PREVISTO", big="JULHO DE 1996", small="depois de ~18 meses", chip=None)),
        ("Acabou levando", "y_suv_centro", 14, dict(kind="count", n=30, pre="ACABOU LEVANDO QUASE", post="MESES", y=1000)),
        ("Se você gosta de bastidores", "y_ferrovia", 15, dict(kind="cta", txt="SE INSCREVE NO CANAL", sub="a virada vem agora")),
        ("Segundo relatos do Making", "y_suv_centro", 18, dict(kind="big", lines=[("SEGUNDO O", WHT, 120), ("MAKING OF", GOLD, 160)], y=980, chip=("REPORTADO", GOLD, "relatos do making of"))),
        ("E essa dificuldade", "y_orla_6est", 14, dict(kind="big", lines=[("A IDEIA VIROU", WHT, 120), ("O LADO DO CRIME", GOLD, 120)], y=1000, color=True)),
        ("no jogo que chegou", "y_r32", 15, dict(kind="paper", title="O JOGO CHEGOU EM", big="1997", small="PC e PlayStation", chip=("CONFIRMADO", GRN, "lançamento"), color=True)),
        ("Qual o jogo da Rockstar", "y_ferrovia", 22, dict(kind="big", lines=[("QUAL JOGO DA", WHT, 120), ("ROCKSTAR MAIS", WHT, 120), ("MUDOU?", GOLD, 190)], y=900, color=True)),
        ("Comenta aqui", "y_suv_centro", 22, dict(kind="big", lines=[("COMENTA", GOLD, 220), ("AQUI EMBAIXO", WHT, 110)], y=1000, color=True)),
    ]
else:
    EV = [
        (0.0, "y_banco_cofre", 5, dict(kind="count", n=800, pre="UM JOGO FATUROU", post="MILHÕES DE DÓLARES EM 1 DIA", y=1000, big=True, money=True)),
        ("Foi GTA V", "y_supercarros", 6, dict(kind="big", lines=[("GTA V", GOLD, 240), ("SETEMBRO DE 2013", WHT, 100)], y=980)),
        ("A Take Two confirmou", "y_banco_fuga", 7, dict(kind="count", n=800, pre="24 HORAS", post="MILHÕES DE DÓLARES", y=1000, money=True, chip=("CONFIRMADO", GRN, "Take-Two"))),
        ("1 bilhão de dólares", "y_carro_forte", 5, dict(kind="count", n=1000, pre="3 DIAS", post="MILHÕES · US$ 1 BILHÃO", y=1000, money=True, chip=("CONFIRMADO", GRN, "Take-Two"))),
        ("Para ter noção", "y_ferrovia", 4, dict(kind="bars")),
        ("O Guinness reconheceu", "y_lombank", 6, dict(kind="big", lines=[("MAIOR RECEITA EM", WHT, 100), ("24 HORAS", GOLD, 200)], y=980, chip=("CONFIRMADO", GRN, "Guinness"))),
        ("contou 6 recordes", "y_lancha_ilha", 7, dict(kind="count", n=6, pre="GUINNESS CONTOU", post="RECORDES MUNDIAIS", y=1000, big=True)),
        ("Se você gosta de ver", "y_r32", 6, dict(kind="cta", txt="SE INSCREVE NO CANAL", sub="tem mais um detalhe agora")),
        ("O Guinness também estimou", "y_suv_centro", 6, dict(kind="count", n=11.2, pre="ESTIMATIVA NO 1º DIA", post="MILHÕES DE CÓPIAS", y=960, dec=True, chip=("REPORTADO", GOLD, "Guinness"), stamp="UNIDADES NÃO CONFIRMADAS")),
        ("Você acha que GTA 6", "y_ferrovia", 10, dict(kind="big", lines=[("GTA 6 BATE", WHT, 170), ("ESSE RECORDE?", GOLD, 150)], y=960)),
        ("Comenta aqui", "y_banco_fuga", 18, dict(kind="big", lines=[("COMENTA", GOLD, 220), ("AQUI EMBAIXO", WHT, 110)], y=1000)),
    ]
# resolve âncoras
ST = [(0.0 if isinstance(a, float) else at(a)) for a, *_ in EV]
SEGS = [(ST[i], (ST[i + 1] if i + 1 < len(ST) else DUR), EV[i][1], EV[i][2], EV[i][3]) for i in range(len(EV))]
print([round(s[0], 1) for s in SEGS])

# ------------------------------------------------------------------ vídeo de fundo
def seg(i, t0, t1, c, ss, ev):
    out = f"{WORK}/s{i:02d}.mp4"; d = t1 - t0
    if os.path.exists(out) and os.path.getsize(out) > 1000: return out
    x = f"(in_w-{W})*(0.30+0.40*{'t' if i % 2 == 0 else f'({d:.2f}-t)'}/{d:.2f})"
    if KEY == "A" and not ev.get("color"):
        g = "colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131,eq=contrast=1.18:brightness='-0.03+0.035*sin(41*t)':eval=frame,noise=alls=28:allf=t,vignette=PI/4.2"
    elif KEY == "A": g = "eq=contrast=1.08:saturation=1.28,vignette=PI/6"
    else: g = "eq=contrast=1.08:saturation=1.1,colorbalance=bs=0.05,vignette=PI/6"
    vf = f"scale=-2:2150:flags=lanczos,crop={W}:{H}:x='{x}':y='(in_h-out_h)*0.5',{g},setsar=1,fps={FPS}"
    sh(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", f"{R}/{c}.mp4", "-t", f"{d:.3f}", "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out])
    return out

# ------------------------------------------------------------------ camada gráfica
def fit(d, s, sz, maxw=W - 90):
    f = FA(sz)
    while d.textlength(s, font=f) > maxw and sz > 30: sz -= 4; f = FA(sz)
    return f
def chip(d, txt, col, sub, y, tl):
    col = col[:3]; al = ease(tl / 0.25); f = FA(54); w = d.textlength(txt, font=f) + 70
    d.rounded_rectangle([W / 2 - w / 2, y, W / 2 + w / 2, y + 84], radius=14, fill=(14, 15, 20, int(235 * al)), outline=col + (int(255 * al),), width=5)
    d.text((W / 2, y + 42), txt, font=f, fill=col + (int(255 * al),), anchor="mm")
    if sub: d.text((W / 2, y + 112), sub, font=FA(34), fill=(255, 255, 255, int(220 * al)), anchor="mm")

def layer(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if KEY == "A":
        rnd = random.Random(int(t * 30))
        for _ in range(2):
            if rnd.random() < 0.35: x = rnd.randint(0, W); d.line([x, 0, x + rnd.randint(-3, 3), H], fill=(255, 255, 255, rnd.randint(30, 70)), width=1)
    d.rectangle([0, 0, int(W * t / DUR), 10], fill=GOLD)
    for (a, b, c, ss, ev) in SEGS:
        if not (a <= t < b): continue
        tl = t - a; y = ev.get("y", 1000); k = ev["kind"]
        if ev.get("chip"): chip(d, ev["chip"][0], ev["chip"][1], ev["chip"][2], 330, tl)
        if k == "big":
            for j, (ln, col, sz) in enumerate(ev["lines"]):
                p = ease((tl - j * 0.16) / 0.22); f = fit(d, ln, int(sz * (0.8 + 0.2 * p))); off = int((1 - p) * 80) * (1 if j % 2 == 0 else -1)
                stroke_text(d, (W / 2, y + j * (ev["lines"][0][2] + 22) + off), ln, f, col[:3] + (int(255 * p),), stroke=11)
        elif k == "paper":
            p = ease(tl / 0.3); rot = 0; y0 = 760 + int((1 - p) * 120)
            d.rectangle([90, y0, W - 90, y0 + 520], fill=PAPER + (int(250 * p),), outline=INK + (int(255 * p),), width=6)
            d.rectangle([90, y0, W - 90, y0 + 74], fill=INK + (int(255 * p),)); d.text((W / 2, y0 + 38), ev["title"], font=FA(46), fill=PAPER + (int(255 * p),), anchor="mm")
            f = fit(d, ev["big"], 200, W - 220); d.text((W / 2, y0 + 270), ev["big"], font=f, fill=INK + (int(255 * ease((tl - 0.15) / 0.3)),), anchor="mm")
            d.text((W / 2, y0 + 440), ev["small"], font=FA(44), fill=(90, 70, 50, int(255 * ease((tl - 0.4) / 0.3))), anchor="mm")
        elif k == "count":
            v = ev["n"] * ease(tl / 1.1); txt = (f"{v:.1f}".replace(".", ",") if ev.get("dec") else f"{int(round(v)):,}".replace(",", ".")); txt = ("US$ " if ev.get("money") and not ev.get("big") and False else "") + txt
            al = ease(tl / 0.2); stroke_text(d, (W / 2, y - 150), ev["pre"], fit(d, ev["pre"], 80), WHT[:3] + (int(255 * al),), stroke=9)
            stroke_text(d, (W / 2, y + 40), txt, fit(d, txt, 330 if ev.get("big") else 300), (GOLD[:3] + (int(255 * al),)), stroke=14)
            stroke_text(d, (W / 2, y + 250), ev["post"], fit(d, ev["post"], 68), WHT[:3] + (int(255 * al),), stroke=9)
            if ev.get("stamp"):
                pp = ease((tl - 1.2) / 0.25); f = FA(56); w = d.textlength(ev["stamp"], font=f) + 60
                d.rectangle([W / 2 - w / 2, y + 380, W / 2 + w / 2, y + 470], outline=REDC + (int(255 * pp),), width=7); d.text((W / 2, y + 425), ev["stamp"], font=f, fill=REDC + (int(255 * pp),), anchor="mm")
        elif k == "cta":
            p = ease(tl / 0.3); pulse = 1 + 0.04 * math.sin(tl * 9); f = FA(int(110 * pulse)); w = d.textlength(ev["txt"], font=f)
            d.rounded_rectangle([W / 2 - w / 2 - 50, 880, W / 2 + w / 2 + 50, 1070], radius=30, fill=(222, 28, 28, int(245 * p)))
            d.text((W / 2, 975), ev["txt"], font=f, fill=(255, 255, 255, int(255 * p)), anchor="mm"); stroke_text(d, (W / 2, 1160), ev["sub"].upper(), FA(60), WHT[:3] + (int(230 * ease((tl - 0.3) / 0.3)),), stroke=8)
        elif k == "bars":
            p0 = ease(tl / 0.9); p1 = ease((tl - 0.9) / 0.9)
            d.rectangle([60, 760, W - 60, 1450], fill=(8, 12, 18, 215), outline=GOLD[:3] + (255,), width=4)
            d.text((W / 2, 820), "24 HORAS · RECEITA", font=FA(54), fill=WHT[:3] + (255,), anchor="mm")
            for row, (nm, val, col, pp) in enumerate([("CALL OF DUTY: BLACK OPS II · 2012", 500, (150, 160, 175), p0), ("GTA V · 2013", 800, GOLD[:3], p1)]):
                yy = 930 + row * 250; d.text((90, yy - 50), nm, font=FA(38), fill=WHT[:3] + (int(255 * min(1, pp * 3)),), anchor="lm")
                bw = (W - 220) * (val / 800) * pp; d.rectangle([90, yy, 90 + bw, yy + 110], fill=col + (255,))
                if pp > 0.05: d.text((100 + bw, yy + 55), f"{int(val * pp)} MI", font=FA(70), fill=INK + (255,) if bw > 380 else WHT[:3] + (255,), anchor="lm") if bw > 380 else d.text((90 + bw + 14, yy + 55), f"{int(val * pp)} MI", font=FA(70), fill=WHT[:3] + (255,), anchor="lm")
            d.text((W / 2, 1400), "recorde anterior × recorde novo", font=FA(36), fill=(185, 190, 200, 255), anchor="mm")
    d.text((W / 2, H - 70), "Imagens ilustrativas · acervo do curso", font=FA(34), fill=(255, 255, 255, 190), anchor="mm")
    return im

def main():
    segs = [seg(i, *s) for i, s in enumerate(SEGS)]
    open(f"{WORK}/list.txt", "w").write("".join(f"file '{p}'\n" for p in segs))
    sh(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/list.txt", "-c", "copy", f"{WORK}/base.mp4"])
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/base.mp4", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=1:format=auto,format=yuv420p[o]", "-map", "[o]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-maxrate", "8M", "-bufsize", "16M", f"{WORK}/video.mp4"], stdin=subprocess.PIPE)
    for k in range(int(DUR * FPS)): p.stdin.write(layer(k / FPS).tobytes())
    p.stdin.close(); p.wait()
    N = int(DUR * SR) + SR; V = np.zeros(N); v = load_wav_mono(CFG["voice"]); V[:min(len(v), N)] = v[:N]; V *= 10 ** (-3 / 20)
    vr = float(np.sqrt(np.mean(V[np.abs(V) > 0.01] ** 2)))
    bed = lofi_bed(DUR, bpm=78 if KEY == "A" else 112); bed = bed[:N] if len(bed) >= N else np.pad(bed, (0, N - len(bed)))
    bed = bed / (np.sqrt(np.mean(bed ** 2)) + 1e-9) * vr * 0.11; bed = duck(bed, voice_env(V), 0.5, atk=0.12, rel=0.5)
    n = int(DUR * SR); bed[n - int(1.2 * SR):n] *= np.linspace(1, 0, int(1.2 * SR)); fx = np.zeros(N)
    for i, s in enumerate(SEGS):
        if s[0] > 0.05: place(fx, whoosh(0.28, i) * vr * 0.10, max(0, s[0] - 0.16)); place(fx, click(i) * vr * 0.10, s[0] + 0.1)
    L = V[:n] + bed[:n] + fx[:n]; write_wav_stereo(f"{WORK}/mix_raw.wav", L, L)
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", f"{WORK}/mix.wav"])
    os.makedirs(os.path.dirname(CFG["out"]), exist_ok=True)
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/video.mp4", "-i", f"{WORK}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", CFG["out"]])
    print("ok", CFG["out"])
if __name__ == "__main__": main()
