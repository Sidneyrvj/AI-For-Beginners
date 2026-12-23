"""Montagem: GTA 6 e o Metacritic (6 Estrelas). Anton; só clipes do acervo do curso."""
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
VOICE = "/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340/6b34dc5c-gta6_metacritic_narracao_compacta.wav"
WORK = "/tmp/6e3/work_meta"; os.makedirs(WORK, exist_ok=True)
OUT = "/tmp/6e3/out/video_metacritic.mp4"
MODE = sys.argv[1] if len(sys.argv) > 1 else "all"
fr = lambda t: int(round(t * FPS))
FONT_B = "/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
FONT_R = FONT_B
WHITE = (255, 255, 255, 255); GREY = (184, 188, 198, 255); GOLD = (255, 197, 61, 255); RED = (230, 90, 80, 255); BOX = (0, 0, 0, 178)
def F(sz, bold=True): return ImageFont.truetype(FONT_B if bold else FONT_R, sz)

VOICE_END = 850.24; END_SCREEN = 20.0; TOTAL = VOICE_END + END_SCREEN

import re as _re, glob as _glob
HERE = os.path.dirname(os.path.abspath(__file__))
TR = []
for _l in open(f"{HERE}/transcricao.txt"):
    _m = _re.match(r"\[\s*([\d.]+)-\s*([\d.]+)\]\s*(.*)", _l.strip())
    if _m: TR.append((float(_m.group(1)), float(_m.group(2)), _m.group(3)))
def at(ph, occ=0):
    k = 0
    for a, b, tx in TR:
        i = -1
        while True:
            i = tx.find(ph, i + 1)
            if i < 0: break
            if k == occ: return a + (b - a) * i / max(1, len(tx))
            k += 1
    raise KeyError(ph)
SRCS = {os.path.basename(p)[:-4]: p for p in _glob.glob(f"{LIB}/*.mp4")}
POOL = ["m_skyline_noite", "m_rodovia_skyline", "m_centro_arranha", "m_ocean_neon",
        "m_orla_chuva", "m_neon_rosa", "r_aerobarco_pantano", "r_ponte_keys", "r_estrada_lake", "r_tempestade_praia",
        "r_marina_noite", "r_mansoes_canal", "r_incendio_estrada", "r_jetski_keys", "r_passarela_pantano", "r_pantano_agua", "r_pier_amanhecer"]
_pi = [0]
def _dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def FILL(t0, t1, maxd=9.0):
    n = max(1, int(round((t1 - t0) / maxd)))
    for k in range(n):
        a = t0 + (t1 - t0) * k / n; b = t0 + (t1 - t0) * (k + 1) / n
        nm = POOL[_pi[0] % len(POOL)]; ss = [2, 11, 19][_pi[0] % 3]; _pi[0] += 1
        if nm == "r_pier_amanhecer": ss = 2
        L_ = _dur(SRCS[nm]); ss = max(0.0, min(ss, L_ - (b - a) - 0.2)); C(a, b, nm, ss)
S = []
def C(t0, t1, src, ss, **o): S.append((t0, t1, "clip", dict(src=src, ss=float(ss), **o)))
def X(t0, t1, kind, **o): S.append((t0, t1, kind, o))
A = at
T_title = A("Neste vídeo eu quero"); T_b1 = 50.20; T_emp = 75.70; T_ent = A("Então, vamos entender"); T_m1 = 121.05; T_m2 = 166.35; T_b3 = 203.70
T_motv = 227.30; T_imp = A("Agora, olha o impacto"); T_cta = 295.15; T_c1 = A("Vamos fazer uma conta"); T_hip = A("Ou seja, uma média simples"); T_c2 = 368.0
T_lic = A("A lição não é"); T_pf = A("Agora vamos para a pergunta"); T_l98 = 452.55; T_rk = A("Segundo as reportagens, GTA IV ficou"); T_gu = 515.70
T_us = A("A nota dos usuários. No lançamento"); T_bomb = 572.20; T_jus = 595.0; T_ne = 635.05; T_oc = A("Se você quer outro"); T_prat_pre = 698.5; T_pr = 719.10
T_av = A("E ainda há um aviso"); T_rec = A("Vamos recapitular"); T_per = 830.50
VOICE_END = 850.24; TOTAL = VOICE_END + END_SCREEN
# --- abertura
FILL(0.0, T_title - 0.0, 8.0)
X(T_title, T_b1, "title")
FILL(T_b1, T_emp, 9.0)
X(T_emp, T_ent, "empate")
FILL(T_ent, T_m1, 9.0) if T_m1 - T_ent > 0.5 else None
X(T_m1, T_m2, "metodo1")
X(T_m2, T_b3, "metodo2")
X(T_b3, T_motv, "caso")
X(T_motv, 249.50, "motivos")
FILL(249.50, T_imp, 9.0)
X(T_imp, T_cta, "impacto")
FILL(T_cta, T_c1, 9.0)
X(T_c1, T_hip, "conta1")
X(T_hip, T_c2, "hipoteses")
X(T_c2, T_lic, "conta2")
X(T_lic, A("E como o próprio Ocarina"), "licao")
FILL(A("E como o próprio Ocarina"), T_pf, 9.0)
X(T_pf, T_l98, "melhor")
X(T_l98, 472.15, "lista98")
FILL(472.15, T_rk, 9.0)
X(T_rk, T_gu, "notasrock")
FILL(T_gu, T_us, 9.0)
X(T_us, T_bomb, "usuarios")
X(T_bomb, T_jus, "bomb")
X(T_jus, T_ne, "justa")
X(T_ne, T_oc, "naoentra")
X(T_oc, T_prat_pre, "opencritic")
FILL(T_prat_pre, T_pr, 9.0)
X(T_pr, T_av, "pratica")
FILL(T_av, T_rec, 9.0)
X(T_rec, 811.60, "resumo")
FILL(811.60, T_per, 9.0)
X(T_per, A("Se você gosta de análises"), "pergunta")
FILL(A("Se você gosta de análises"), VOICE_END, 9.0)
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
lower("REPORTADO · Guinness World Records (dez/2026) · data a confirmar", at("A Guinness"), 6.0)
lower("Confira o Metacritic no dia · os números mudam", at("Então, se você estiver vendo"), 7.0)
lower("Imagens ilustrativas do jogo · acervo do curso", 700.0, 4.0)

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

BGM = {"title": ("m_skyline_noite", 6.0), "empate": ("m_centro_arranha", 8.0), "metodo1": ("r_estrada_lake", 8.0), "metodo2": ("m_rodovia_skyline", 8.0),
       "caso": ("m_orla_chuva", 8.0), "motivos": ("m_orla_chuva", 14.0), "impacto": ("m_neon_rosa", 8.0), "conta1": ("r_marina_noite", 10.0),
       "hipoteses": ("r_marina_noite", 20.0), "conta2": ("r_pier_amanhecer", 6.0), "licao": ("m_ocean_neon", 14.0), "melhor": ("m_rodovia_skyline", 14.0),
       "lista98": ("m_ocean_neon", 8.0), "notasrock": ("m_neon_rosa", 14.0), "usuarios": ("r_ponte_keys", 8.0), "bomb": ("r_tempestade_praia", 8.0),
       "justa": ("r_incendio_estrada", 8.0), "naoentra": ("r_pantano_agua", 14.0), "opencritic": ("m_skyline_noite", 14.0), "pratica": ("r_aerobarco_pantano", 12.0),
       "resumo": ("r_mansoes_canal", 8.0), "pergunta": ("r_pantano_agua", 8.0)}
CON = (60, 190, 120, 255); REP = (255, 197, 61, 255); NAO = (230, 90, 80, 255); HIP = (120, 170, 255, 255)

def m_frames(kind, n, o):
    t0 = o["_t0"]
    base = (bgimg(BGM[kind]) if kind in BGM else Image.new("RGB", (W, H), (12, 13, 18))).convert("RGBA")
    R = lambda ph, occ=0: max(0.0, at(ph, occ) - t0 - 0.15)
    for k in range(n):
        t = k / FPS; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        a = lambda delay: max(0.0, min(1.0, (t - delay) / 0.35))
        def col(c, al): return (c[0], c[1], c[2], int(255 * al))
        def head(txt, al=None, y=130):
            al = a(0.1) if al is None else al
            d.text((W / 2, y), txt, font=F(86), fill=col(WHITE, al), anchor="mm"); d.rectangle([W / 2 - 90, y + 62, W / 2 + 90, y + 68], fill=col(GOLD, al))
        def chip(txt, cx, y, al, c=GOLD, sz=40):
            f = F(sz); w = d.textlength(txt, font=f) + 48
            d.rectangle([cx - w / 2, y - 34, cx + w / 2, y + 34], fill=(20, 21, 28, int(235 * al)), outline=col(c, al), width=3); d.text((cx, y + 2), txt, font=f, fill=col(c, al), anchor="mm")
        def line(txt, y, al, c=WHITE, sz=62, x=W / 2, anchor="mm"):
            f = F(sz)
            while d.textlength(txt, font=f) > 1640 and sz > 30: sz -= 2; f = F(sz)
            d.text((x, y), txt, font=f, fill=col(c, al), anchor=anchor)
        def panel(x0, y0, x1, y1, al, c=(80, 84, 94)):
            d.rectangle([x0, y0, x1, y1], fill=(24, 26, 34, int(232 * al)), outline=col(c, al), width=3)
        def stack(items, y0=330, dy=125, sz=56, x0=220, w=1480):
            for i, (tx, dl) in enumerate(items):
                al = a(dl); y = y0 + i * dy; panel(x0, y - 50, x0 + w, y + 50, al); d.rectangle([x0, y - 50, x0 + 12, y + 50], fill=col(GOLD, al)); line(tx, y, al, WHITE, sz, x=x0 + 50, anchor="lm")
        if kind == "title":
            for i, ln in enumerate(["GTA 6 PERDEU A NOTA 99?"]): d.text((W / 2, 360), ln, font=F(120), fill=col(WHITE, a(0.1)), anchor="mm")
            d.rectangle([W / 2 - 90, 450, W / 2 + 90, 456], fill=col(GOLD, a(0.1)))
            line("O QUE O METACRITIC REALMENTE MOSTRA", 570, a(1.0), GOLD, 64)
            chip("CONFIRMADO", W / 2 - 330, 720, a(2.0), CON); chip("REPORTADO", W / 2, 720, a(2.6), REP); chip("OPINIÃO", W / 2 + 300, 720, a(3.2), HIP)
        elif kind == "empate":
            head("O EMPATE NO TOPO")
            for i, (x0, nm, sub, dl) in enumerate([(160, "GTA VI", "versão PS5 · lançamento 19/11", 0.5), (1000, "OCARINA OF TIME", "Nintendo 64 · 1998", R("Agora havia"))]):
                al = a(dl); panel(x0, 290, x0 + 760, 760, al, GOLD)
                d.text((x0 + 380, 380), nm, font=F(64), fill=col(WHITE, al), anchor="mm"); d.text((x0 + 380, 560), "99", font=F(250), fill=col(GOLD, al), anchor="mm"); d.text((x0 + 380, 700), sub, font=F(38), fill=col(GREY, al), anchor="mm")
            line("VGC: no cálculo interno do Metacritic, GTA 6 aparecia à frente", 850, a(R("O videogames Chronicle")), WHITE, 46)
            chip("REPORTADO", W / 2, 950, a(R("O videogames Chronicle")), REP)
        elif kind == "metodo1":
            head("COMO O METASCORE NASCE")
            stack([("Análises de críticos profissionais", R("O Metacritic reúne")), ("Cada nota é convertida para 0 a 100", R("O Metacritic converte")),
                   ("Média PONDERADA, não simples", R("Mas não é uma média simples")), ("Alguns veículos pesam mais que outros", R("Isso significa que algumas")),
                   ("Os pesos NÃO são públicos", R("Os pesos não são públicos"))], 320, 118, 52)
            chip("CONFIRMADO · Metacritic", W / 2, 960, a(R("O próprio Metacritic")), CON)
        elif kind == "metodo2":
            head("TRÊS DETALHES")
            for i, (hd, sub, dl) in enumerate([("SÓ CRÍTICOS", "a nota dos usuários não entra", R("A nota dos usuários, aquela")), ("POR PLATAFORMA", "PS5 e Xbox Series X|S não se misturam", R("E uma terceira coisa")), ("PESOS SECRETOS", "ninguém de fora refaz a conta", R("Resumindo"))]):
                al = a(dl); x0 = 100 + i * 590; panel(x0, 300, x0 + 560, 760, al, GOLD)
                d.text((x0 + 280, 420), hd, font=F(60), fill=col(GOLD, al), anchor="mm")
                for j, ln in enumerate(wrap(d, sub, F(44), 500)): d.text((x0 + 280, 540 + j * 56), ln, font=F(44), fill=col(WHITE, al), anchor="mm")
            chip("CONFIRMADO · Metacritic", W / 2, 900, a(R("Resumindo")), CON)
        elif kind == "caso":
            head("A ANÁLISE QUE MUDOU A MÉDIA")
            line("JIMQUISITION", 360, a(0.6), GOLD, 120)
            line("nota 7/10  →  70 no Metacritic", 520, a(R("A nota foi sete")), WHITE, 76)
            line("por volta de 10/12 · fontes divergem (12 ou 13)", 660, a(R("Pela reportagens")), GREY, 54)
            chip("REPORTADO", W / 2, 820, a(R("Pela reportagens")), REP)
        elif kind == "motivos":
            head("O QUE A ANÁLISE DIZIA")
            panel(120, 280, 900, 860, a(0.6), CON); d.text((510, 340), "ELOGIA", font=F(60), fill=col(CON, a(R("elogiava"))), anchor="mm")
            for i, tx in enumerate(["Escala do jogo", "Atenção aos detalhes"]): line(tx, 450 + i * 90, a(R("elogiava") + i * 1.0), WHITE, 48, x=170, anchor="lm")
            panel(960, 280, 1800, 860, a(0.6), NAO); d.text((1380, 340), "CRITICA", font=F(60), fill=col(NAO, a(R("criticava"))), anchor="mm")
            for i, tx in enumerate(["Missões repetitivas", "Combate", "Controle dos veículos", "30 quadros por segundo", "Preço: US$ 79,99", "Condições de trabalho na Rockstar"]):
                line(tx, 420 + i * 70, a(R("criticava") + i * 1.15), WHITE, 44, x=1000, anchor="lm")
            chip("REPORTADO · opinião do autor da análise", W / 2, 950, a(R("Um aviso")), REP)
        elif kind == "impacto":
            head("VERSÃO PS5")
            d.text((W / 2 - 220, 430), "99", font=F(260), fill=col(GREY, a(0.6)), anchor="mm"); d.text((W / 2, 430), "→", font=F(200), fill=col(GOLD, a(R("A nota da versão PS5"))), anchor="mm"); d.text((W / 2 + 220, 430), "98", font=F(260), fill=col(WHITE, a(R("A nota da versão PS5"))), anchor="mm")
            line("Ocarina of Time volta sozinho no topo", 700, a(R("Ocarina of Time voltou")), WHITE, 66)
            chip("REPORTADO · Kotaku, TheGamer", W / 2, 820, a(R("Ocarina of Time voltou")), REP)
            line("MAS TEM UMA CONTA QUE NINGUÉM FEZ", 940, a(R("Mas calma")), GOLD, 56)
        elif kind == "conta1":
            head("EXEMPLO HIPOTÉTICO")
            line("165 notas 99  +  1 nota 70", 380, a(R("Imagine 165")), WHITE, 90)
            line("média simples = 98,8", 540, a(R("98,8")), GOLD, 100)
            line("arredonda para 99", 680, a(R("arredondando")), WHITE, 70)
            chip("HIPOTÉTICO · não são as notas reais", W / 2, 840, a(R("Eu aviso")), HIP)
        elif kind == "hipoteses":
            head("ENTÃO POR QUE CAIU?")
            line("Uma média simples não derrubaria a nota", 300, a(0.4), WHITE, 56)
            for i, (hd, tx, dl) in enumerate([("HIPÓTESE 1", "a média já estava perto de 98,5", R("A primeira")), ("HIPÓTESE 2", "o peso da análise pode ser maior", R("A segunda"))]):
                al = a(dl); x0 = 160 + i * 840; panel(x0, 400, x0 + 760, 760, al, HIP)
                d.text((x0 + 380, 480), hd, font=F(58), fill=col(HIP, al), anchor="mm")
                for j, ln in enumerate(wrap(d, tx, F(50), 680)): d.text((x0 + 380, 600 + j * 62), ln, font=F(50), fill=col(WHITE, al), anchor="mm")
            chip("HIPÓTESES MINHAS · NÃO FATOS", W / 2, 890, a(R("hipóteses minhas")), NAO)
        elif kind == "conta2":
            head("MESMA CONTA, OCARINA OF TIME")
            line("21 notas 99  +  1 nota 70", 380, a(R("Imagine, de novo")), WHITE, 90)
            line("média = 97,7  →  98", 540, a(R("97,7")), GOLD, 100)
            line("com 22 análises, uma nota pesa muito mais", 690, a(R("Só que, com 22")), WHITE, 60)
            chip("HIPOTÉTICO · exercício", W / 2, 840, a(R("Imagine, de novo")), HIP)
        elif kind == "licao":
            head("22 ANÁLISES × MAIS DE 160")
            for i, (nm, n_, wdt, dl) in enumerate([("OCARINA OF TIME", "22", 130, 0.6), ("GTA VI (PS5)", "160+", 960, R("mais de 160"))]):
                al = a(dl); y = 420 + i * 170; d.text((150, y), nm, font=F(48), fill=col(WHITE, al), anchor="lm"); d.rectangle([640, y - 40, 640 + wdt, y + 40], fill=col(GOLD, al)); d.text((660 + wdt, y), n_, font=F(64), fill=col(WHITE, al), anchor="lm")
            line("NÃO TÊM A MESMA ESTABILIDADE", 780, a(R("não tem a mesma estabilidade")), GOLD, 80)
            chip("REPORTADO · contagens variam", W / 2, 920, a(0.6), REP)
        elif kind == "melhor":
            head("O QUE SIGNIFICA \"MELHOR\"?")
            line("O ranking mede: quão unânimes foram os críticos", 330, a(R("ele mede")), WHITE, 58)
            line("Não mede: \"o melhor jogo da história\"", 440, a(R("Mas não é o melhor")), GOLD, 66)
            for i, tx in enumerate(["DIVERSÃO", "INFLUÊNCIA", "INOVAÇÃO", "LONGEVIDADE"]): chip(tx, 330 + i * 420, 640, a(R("Diversão") + i * 0.8), WHITE, 46)
            chip("OPINIÃO · cada pessoa tem uma resposta", W / 2, 850, a(R("cada pessoa")), HIP)
        elif kind == "lista98":
            head("UM TOPO APERTADO")
            line("Com 98:  GTA IV  ·  Soulcalibur  ·  Tony Hawk's", 430, a(R("Segundo listas")), WHITE, 70)
            line("Um ponto pode significar uma ou duas análises", 600, a(R("onde um ponto")), GREY, 56)
            chip("REPORTADO · listas publicadas", W / 2, 780, a(R("Segundo listas")), REP)
        elif kind == "notasrock":
            head("A ROCKSTAR NO TOPO")
            for i, (nm, v, dl) in enumerate([("GTA IV", "98", R("GTA IV ficou")), ("GTA V", "97", R("GTA V com"))]):
                al = a(dl); x0 = 260 + i * 760; panel(x0, 290, x0 + 640, 700, al, GOLD); d.text((x0 + 320, 380), nm, font=F(70), fill=col(WHITE, al), anchor="mm"); d.text((x0 + 320, 560), v, font=F(220), fill=col(GOLD, al), anchor="mm")
            line("O que significa chegar com 98 ou 99?", 820, a(R("talvez a pergunta")), WHITE, 62)
            chip("REPORTADO", W / 2, 940, a(0.6), REP)
        elif kind == "usuarios":
            head("CRÍTICOS × JOGADORES")
            for i, (nm, v, sub, dl) in enumerate([("CRÍTICOS", "99", "Metascore no lançamento", R("Enquanto isso")), ("JOGADORES (PS5)", "5,2–5,6", "depois: entre 6 e 6,2", R("No lançamento"))]):
                al = a(dl); x0 = 160 + i * 840; panel(x0, 290, x0 + 760, 760, al, GOLD)
                d.text((x0 + 380, 380), nm, font=F(60), fill=col(WHITE, al), anchor="mm"); d.text((x0 + 380, 540), v, font=F(170), fill=col(GOLD, al), anchor="mm"); d.text((x0 + 380, 690), sub, font=F(42), fill=col(GREY, a(dl + 0.2)), anchor="mm")
            chip("REPORTADO · vários veículos", W / 2, 880, a(0.6), REP)
        elif kind == "bomb":
            head("REVIEW BOMBING")
            stack([("Muitas notas baixas em massa, muitas vezes sem ter jogado", R("Parte dela")), ("Contas novas dando nota zero", R("Reportagens citaram")), ("Disputa entre fãs de GTA e de Ocarina", R("Alguns teriam"))], 360, 130, 52)
            chip("REPORTADO · não comprovado caso a caso", W / 2, 850, a(R("Reportagens citaram")), REP)
        elif kind == "justa":
            head("NEM TODA CRÍTICA É BOMBA")
            stack([("Desempenho é a queixa principal", R("A principal")), ("PS5 padrão: dificuldade de manter 30 FPS (Digital Foundry)", R("Segundo análise do Digital")),
                   ("PS5 Pro: desempenho mais estável", R("e o PS5 Pro")), ("Sem modo de 60 FPS · bugs", R("Jogadores também"))], 330, 120, 50)
            line("A crítica e parte dos jogadores apontaram a mesma coisa", 850, a(R("Ou seja, a crítica")), GOLD, 54)
            chip("REPORTADO", W / 2, 950, a(0.6), REP)
        elif kind == "naoentra":
            head("NOTA DE USUÁRIO ≠ METASCORE")
            line("A nota dos usuários NÃO entra no Metascore", 380, a(R("Lembrando")), WHITE, 68)
            line("Review bombing não explica o 99 → 98", 520, a(R("Então o review")), GREY, 62)
            line("Quem explica é a análise de 70", 680, a(R("Quem explica")), GOLD, 84)
            chip("CONFIRMADO · Metacritic", W / 2, 840, a(R("Lembrando")), CON)
        elif kind == "opencritic":
            head("OPENCRITIC · OUTRA RÉGUA")
            for i, (v, sub, dl) in enumerate([("98", "média dos Top Critics", R("Em uma leitura")), ("100%", "dos críticos recomendam", R("100%")), ("~165", "análises", R("cerca de 165"))]):
                al = a(dl); x0 = 110 + i * 590; panel(x0, 290, x0 + 560, 700, al, GOLD); d.text((x0 + 280, 450), v, font=F(190), fill=col(GOLD, al), anchor="mm"); d.text((x0 + 280, 620), sub, font=F(44), fill=col(WHITE, al), anchor="mm")
            line("Cada agregador conta de um jeito", 810, a(R("Cada agregador")), WHITE, 66)
            chip("REPORTADO · leitura de meados de dezembro", W / 2, 930, a(R("Em uma leitura")), REP)
        elif kind == "pratica":
            head("COMO LER UMA NOTA")
            stack([("1 · A plataforma: PS5 padrão × PS5 Pro", R("Primeiro, eu olharia")), ("2 · O número de análises", R("Segundo, eu olharia")),
                   ("3 · Uma análise positiva e uma mista", R("Terceiro, eu leria")), ("4 · A nota por último: esse jogo me interessa?", R("E por último"))], 340, 130, 52)
            chip("OPINIÃO · como eu leria", W / 2, 920, a(R("Vou dar um exemplo")), HIP)
        elif kind == "resumo":
            head("O QUE ESTÁ DE PÉ")
            cols = [("CONFIRMADO", CON, R("Confirmado"), ["Metascore é média ponderada", "Pesos não revelados", "Usuários não entram"]),
                    ("REPORTADO", REP, R("Reportado"), ["Abriu em 99 no PS5", "Análise de 70 → 98", "Ocarina (22 análises) sozinho no topo"]),
                    ("OPINIÃO", HIP, R("Opinião"), ["Um jogo ser melhor que o outro"])]
            for i, (nm, c, dl, its) in enumerate(cols):
                x0 = 120 + i * 590; al = a(dl); panel(x0, 290, x0 + 560, 840, al, c); d.text((x0 + 280, 350), nm, font=F(58), fill=col(c, al), anchor="mm")
                for j, it in enumerate(its):
                    for q, ln in enumerate(wrap(d, it, F(42), 500)): d.text((x0 + 30, 460 + j * 120 + q * 48), ln, font=F(42), fill=col(WHITE, a(dl + 0.5 + j * 0.9)), anchor="lm")
        elif kind == "pergunta":
            head("E VOCÊ?")
            line("Como você mediria um jogo?", 360, a(1.0), WHITE, 84)
            for i, tx in enumerate(["NOTA DOS CRÍTICOS", "NOTA DOS JOGADORES", "VENDAS", "TEMPO QUE AINDA JOGAM"]): chip(tx, 560 + (i % 2) * 800, 540 + (i // 2) * 130, a(R("Se você pudesse") + i * 0.9), WHITE, 46)
            line("RESPONDA NOS COMENTÁRIOS", 880, a(R("Escreve nos comentários")), GOLD, 70)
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
    t0, t1, kind, o = SEGS[i]; o['_t0'] = t0; n = fr(t1) - fr(t0); d = n / FPS; out = f"{WORK}/seg_{i:03d}.mp4"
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
