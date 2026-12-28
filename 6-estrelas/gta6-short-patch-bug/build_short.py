"""Short 'Missão duplicada' — estilo CINÉTICO: tela cheia 9:16 em movimento, texto grande por palavra, sem voz (texto + beat)."""
import sys, os, subprocess, numpy as np
sys.path.insert(0, "/home/user/AI-For-Beginners/6-estrelas/_motor")
from ref_short import *
from PIL import Image, ImageDraw
R = "/tmp/6e3/rad"; WORK = "/tmp/6e3/work_short_patch"; OUT = "/tmp/6e3/out/short_patch_bug.mp4"; DUR = 60.0
os.makedirs(WORK, exist_ok=True)
RED_ = (230, 50, 50, 255)
# (t0, t1, clip, ss)
SEGS = [(0, 2.6, "s_sedan_derrapa", 3), (2.6, 5.2, "s_moto", 6), (5.2, 8.9, "s_super_vermelho", 5), (8.9, 11.6, "s_picape_ponte", 4), (11.6, 14.9, "s_conv_derrapa", 6),
        (14.9, 18.2, "s_cruzamento_roxo", 5), (18.2, 21.0, "s_sedan_verde", 3), (21.0, 24.4, "s_moto", 14), (24.4, 27.1, "s_picape_resgate", 5), (27.1, 30.7, "s_super_vermelho", 15),
        (30.7, 33.4, "s_conv_derrapa", 16), (33.4, 37.0, "s_sedan_derrapa", 14), (37.0, 39.8, "s_picape_ponte", 14), (39.8, 43.5, "s_cruzamento_roxo", 15), (43.5, 46.3, "s_sedan_verde", 13),
        (46.3, 50.0, "s_picape_resgate", 15), (50.0, 54.3, "s_moto", 20), (54.3, 60.0, "s_super_vermelho", 20)]
# texto: (t0, t1, [(linha, cor, tamanho)], selo|None, y)
GOLD_, WHITE_ = GOLD, WHITE
TXT = [(0.2, 2.5, [("UMA MISSÃO", WHITE_, 150), ("DUPLICADA", GOLD_, 170)], None, 1000),
       (2.7, 5.1, [("TRAVAVA", WHITE_, 170), ("O GTA 6", GOLD_, 170)], None, 1000),
       (5.3, 8.8, [("ATUALIZAÇÃO DE", WHITE_, 100), ("8 DE DEZEMBRO", GOLD_, 140)], ("REPORTADO", GOLD_), 960),
       (9.0, 11.5, [("A MISSÃO APARECIA", WHITE_, 100), ("DUAS VEZES NA LISTA", GOLD_, 100)], None, 1000),
       (11.7, 14.8, [("AO CONCLUIR...", WHITE_, 120), ("O JOGO FECHAVA", RED_, 140)], None, 1000),
       (15.0, 18.1, [("ANTES DISSO:", WHITE_, 110), ("117 CORREÇÕES", GOLD_, 140)], ("REPORTADO · 30/11", GOLD_), 960),
       (18.3, 20.9, [("A DE 8/12", WHITE_, 120), ("VEIO EM CIMA", GOLD_, 140)], None, 1000),
       (21.1, 24.3, [("SALVAMENTO", WHITE_, 120), ("AUTOMÁTICO", GOLD_, 150)], ("REPORTADO", GOLD_), 960),
       (24.5, 27.0, [("EFEITO DE CALOR", WHITE_, 110), ("NO AR", GOLD_, 160)], None, 1000),
       (27.2, 30.6, [("PERSONAGENS", WHITE_, 120), ("FUNDIDOS OU INVISÍVEIS", GOLD_, 96)], None, 1000),
       (30.8, 33.3, [("PRESO NA", WHITE_, 120), ("JOEY'S MOD SHOP", GOLD_, 110)], None, 1000),
       (33.5, 36.9, [("CAINDO NO MAPA", WHITE_, 110), ("USANDO O CELULAR", GOLD_, 110)], None, 1000),
       (37.1, 39.7, [("O DESTAQUE DAS NOTAS:", WHITE_, 90), ("A MISSÃO DUPLA", RED_, 140)], ("REPORTADO", GOLD_), 1000),
       (39.9, 43.4, [("612 MB NO PS5", WHITE_, 130), ("1,77 GB NO XBOX", GOLD_, 130)], ("REPORTADO", GOLD_), 960),
       (43.6, 46.2, [("PÁGINA OFICIAL", WHITE_, 120), ("DA ROCKSTAR?", GOLD_, 140)], None, 1000),
       (46.4, 49.9, [("NÃO CONFERI", RED_, 160), ("TUDO É REPORTADO", WHITE_, 100)], ("NÃO VERIFICADO", RED_), 960),
       (50.1, 54.2, [("QUAL BUG", WHITE_, 170), ("VOCÊ PEGOU?", GOLD_, 170)], None, 1000),
       (54.4, 59.6, [("COMENTA", GOLD_, 190), ("AQUI EMBAIXO", WHITE_, 110)], None, 1000)]
SRC = {s: f"{R}/{s}.mp4" for s in set(x[2] for x in SEGS)}

def seg(i, t0, t1, c, ss):
    out = f"{WORK}/s{i:02d}.mp4"; d = t1 - t0
    if os.path.exists(out): return out
    # 16:9 -> 9:16 cheio: escala pela altura e desliza a janela (direção alterna), leve zoom
    x = f"(in_w-{W})*(0.30+0.40*{'t' if i % 2 == 0 else f'({d:.2f}-t)'}/{d:.2f})"
    vf = f"scale=-2:2150:flags=lanczos,crop={W}:{H}:x='{x}':y='(in_h-out_h)*0.5',eq=contrast=1.06:saturation=1.2,vignette=PI/7,setsar=1,fps={FPS}"
    sh(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", SRC[c], "-t", f"{d:.3f}", "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out])
    return out

def layer(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # barra de progresso fina no topo
    d.rectangle([0, 0, int(W * t / DUR), 10], fill=GOLD)
    for a, b, lines, selo, y in TXT:
        if a <= t < b:
            tl = t - a; yy = y
            if selo:
                f = FA(54); w = d.textlength(selo[0], font=f) + 70; al = min(1, tl / 0.2)
                d.rounded_rectangle([W / 2 - w / 2, yy - 190, W / 2 + w / 2, yy - 106], radius=14, fill=(14, 15, 20, int(235 * al)), outline=selo[1][:3] + (int(255 * al),), width=5)
                d.text((W / 2, yy - 148), selo[0], font=f, fill=selo[1][:3] + (int(255 * al),), anchor="mm")
            for k, (ln, col, sz) in enumerate(lines):
                dl = k * 0.18; p = max(0.0, min(1.0, (tl - dl) / 0.22)); e = 1 - (1 - p) ** 3
                f = FA(int(sz * (0.8 + 0.2 * e))); off = int((1 - e) * 90)
                s = d.textlength(ln, font=f)
                while s > W - 80: sz -= 4; f = FA(sz); s = d.textlength(ln, font=f)
                yl = yy + k * (lines[0][2] + 20) + off * (1 if k % 2 == 0 else -1)
                stroke_text(d, (W / 2, yl), ln, f, col[:3] + (int(255 * e),), stroke=11)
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
    N = int(DUR * SR) + SR; bed = lofi_bed(DUR, bpm=100); bed = bed[:N] if len(bed) >= N else np.pad(bed, (0, N - len(bed)))
    bed = bed / (np.sqrt(np.mean(bed ** 2)) + 1e-9) * 0.16; n = int(DUR * SR); bed[n - int(1.5 * SR):n] *= np.linspace(1, 0, int(1.5 * SR))
    fx = np.zeros(N)
    for i, s in enumerate(SEGS):
        if s[0] > 0.05: place(fx, whoosh(0.28, i) * 0.07, max(0, s[0] - 0.16))
    for i, (a, b, l, sl, y) in enumerate(TXT): place(fx, click(i) * 0.06, a)
    L = bed[:n] + fx[:n]; write_wav_stereo(f"{WORK}/mix_raw.wav", L, L)
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", f"{WORK}/mix.wav"])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/video.mp4", "-i", f"{WORK}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT])
    print("ok", OUT)
if __name__ == "__main__": main()
