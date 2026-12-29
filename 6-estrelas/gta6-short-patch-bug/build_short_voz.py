"""Short 'Missão duplicada' COM VOZ do usuário. Reaproveita o estilo cinético de build_short.py, texto sincronizado por âncoras na transcrição."""
import re, unicodedata, sys
sys.path.insert(0, "/home/user/AI-For-Beginners/6-estrelas/gta6-short-patch-bug")
import build_short as B
from build_short import *
VOICE = "/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340/e85221f6-gta6_missao_duplicada.wav"
WORK2 = "/tmp/6e3/work_short_voz"; OUT2 = "/tmp/6e3/out/short_patch_bug_voz.mp4"; DUR2 = 52.6
os.makedirs(WORK2, exist_ok=True)
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
CH = []
for l in open(f"{os.path.dirname(os.path.abspath(__file__))}/transcricao_voz.txt"):
    m = re.match(r"\[\s*([\d.]+)-\s*([\d.]+)\]\s*(.*)", l)
    if m: CH.append((float(m[1]), float(m[2]), norm(m[3])))
def at(ph):
    p = norm(ph)
    for a, b, t in CH:
        i = t.find(p)
        if i >= 0: return a + (b - a) * i / max(1, len(t))
    raise SystemExit("âncora não achada: " + ph)
G, Wh, Rd = GOLD, WHITE, RED_
ANCH = [("Uma missão duplicada", [("UMA MISSÃO", Wh, 150), ("DUPLICADA", G, 170)], None),
        ("fazia o GTA 6 fechar", [("FECHAVA", Rd, 170), ("O GTA 6", G, 170)], None),
        ("atualização de 8 de dezembro", [("ATUALIZAÇÃO DE", Wh, 100), ("8 DE DEZEMBRO", G, 140)], ("REPORTADO", G)),
        ("A missão aparecia duas vezes", [("A MISSÃO APARECIA", Wh, 100), ("DUAS VEZES NA LISTA", G, 100)], None),
        ("ao concluir", [("AO CONCLUIR...", Wh, 120), ("O JOGO FECHAVA", Rd, 140)], None),
        ("Antes disso", [("ANTES DISSO:", Wh, 110), ("117 CORREÇÕES", G, 140)], ("REPORTADO · 30/11", G)),
        ("A de 8 de dezembro veio", [("A DE 8/12", Wh, 120), ("VEIO EM CIMA", G, 140)], None),
        ("salvamento automatico", [("SALVAMENTO", Wh, 120), ("AUTOMÁTICO", G, 150)], ("REPORTADO", G)),
        ("efeito de calor", [("EFEITO DE CALOR", Wh, 110), ("NO AR", G, 160)], None),
        ("personagens que ficavam", [("PERSONAGENS", Wh, 120), ("FUNDIDOS OU INVISÍVEIS", G, 96)], None),
        ("Mod Shop", [("PRESO NA MOD SHOP", Wh, 100), ("E CAINDO NO MAPA", G, 110)], None),
        ("A atualização pesa", [("612 MB NO PS5", Wh, 130), ("1,77 GB NO XBOX", G, 130)], ("REPORTADO", G)),
        ("Eu não consegui abrir", [("PÁGINA OFICIAL", Wh, 120), ("NÃO CONFERIDA", Rd, 130)], ("NÃO VERIFICADO", Rd)),
        ("tudo isso e reportado", [("TUDO É", Wh, 150), ("REPORTADO", G, 150)], None),
        ("Qual bug", [("QUAL BUG", Wh, 170), ("VOCÊ PEGOU?", G, 170)], None),
        ("Conta aqui embaixo", [("COMENTA", G, 190), ("AQUI EMBAIXO", Wh, 110)], None)]
st = [0.0] + [at(p) for p, _, _ in ANCH[1:]]; st[0] = 0.0
CL = ["s_sedan_derrapa", "s_moto", "s_super_vermelho", "s_picape_ponte", "s_conv_derrapa", "s_cruzamento_roxo", "s_sedan_verde", "s_picape_resgate"]
B.WORK = WORK2; B.DUR = DUR2
B.SEGS = [(st[i], (st[i + 1] if i + 1 < len(st) else DUR2), CL[i % 8], 3 + 9 * (i // 8) + (i * 2) % 5) for i in range(len(ANCH))]
B.TXT = [(st[i] + 0.1, (st[i + 1] - 0.1 if i + 1 < len(st) else DUR2 - 0.4), ANCH[i][1], ANCH[i][2], 960 if ANCH[i][2] else 1000) for i in range(len(ANCH))]
print([round(x, 1) for x in st])
def main2():
    segs = [B.seg(i, *s) for i, s in enumerate(B.SEGS)]
    open(f"{WORK2}/list.txt", "w").write("".join(f"file '{p}'\n" for p in segs))
    sh(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK2}/list.txt", "-c", "copy", f"{WORK2}/base.mp4"])
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK2}/base.mp4", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=1:format=auto,format=yuv420p[o]", "-map", "[o]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-maxrate", "8M", "-bufsize", "16M", f"{WORK2}/video.mp4"], stdin=subprocess.PIPE)
    for k in range(int(DUR2 * FPS)): p.stdin.write(B.layer(k / FPS).tobytes())
    p.stdin.close(); p.wait()
    N = int(DUR2 * SR) + SR; V = np.zeros(N); v = load_wav_mono(VOICE); V[:min(len(v), N)] = v[:N]; V *= 10 ** (-3 / 20)
    vr = float(np.sqrt(np.mean(V[np.abs(V) > 0.01] ** 2)))
    bed = lofi_bed(DUR2, bpm=100); bed = bed[:N] if len(bed) >= N else np.pad(bed, (0, N - len(bed)))
    bed = bed / (np.sqrt(np.mean(bed ** 2)) + 1e-9) * vr * 0.11; bed = duck(bed, voice_env(V), 0.5, atk=0.12, rel=0.5)
    n = int(DUR2 * SR); bed[n - int(1.2 * SR):n] *= np.linspace(1, 0, int(1.2 * SR))
    fx = np.zeros(N)
    for i, s in enumerate(B.SEGS):
        if s[0] > 0.05: place(fx, whoosh(0.28, i) * vr * 0.10, max(0, s[0] - 0.16))
    for i, t in enumerate(B.TXT): place(fx, click(i) * vr * 0.10, t[0])
    L = V[:n] + bed[:n] + fx[:n]; write_wav_stereo(f"{WORK2}/mix_raw.wav", L, L)
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK2}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", f"{WORK2}/mix.wav"])
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK2}/video.mp4", "-i", f"{WORK2}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT2])
    print("ok", OUT2)
main2()
