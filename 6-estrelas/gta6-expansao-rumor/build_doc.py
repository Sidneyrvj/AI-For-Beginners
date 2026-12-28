"""GTA 6: expansão de história (rumor) (6 Estrelas): montagem dinâmica."""
import sys, os, subprocess, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine_pc import *
import engine_pc as E

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = "/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340/00e68cdf-gta6_expansao_narracao_compacta.wav"
WORK = "/tmp/6e3/work_doc"; os.makedirs(WORK, exist_ok=True)
OUT = "/tmp/6e3/out/video_expansao_doc.mp4"
MODE = sys.argv[1] if len(sys.argv) > 1 else "all"
load_tr(f"{HERE}/transcricao.txt")
VOICE_END = 407.44; END_SCREEN = 20.0; TOTAL = VOICE_END + END_SCREEN
BAD = {"v_aviao_vice", "v_calcadao_praia", "v_trem_baia", "n_supercarro_roxo", "n_lancha_mansoes", "n_furacao_rodovia", "n_metro_noite", "m_drift_centro", "m_heli_dia", "m_praia_guardasois", "m_cupe_porsol", "r_trilha_floresta"}
POOL = [n for n in sorted(SRCS) if n not in BAD and n not in set(os.environ.get("PC_EXCL", "").split(","))]
# ordem intercalada dia/noite/cenários para variar
random_order = ["n_heli_arranha", "m_skyline_noite", "r_ponte_keys", "n_lambo_noite", "m_ocean_neon", "r_estrada_lake", "n_rodovia_roxo", "r_aerobarco_pantano",
                "m_centro_arranha", "n_supercarro_roxo", "r_tempestade_praia", "n_ponte_estaiada", "m_neon_rosa", "r_incendio_estrada", "n_biplano", "m_orla_chuva",
                "r_jetski_keys", "n_noite_neon", "r_pier_amanhecer", "n_rodovia_baia", "r_passarela_pantano", "n_por_sol_rodovia", "r_marina_noite", "n_tunel_noite",
                "m_rodovia_skyline", "n_lancha_mansoes", "r_mansoes_canal", "n_furacao_rodovia", "r_pantano_agua", "n_metro_noite", "n_ponte_starfish"]
ORD = ["v_nascer_vice","v_mirante","d_calcadao_noite","v_campos_capri","d_capri_noite","v_nuvens","v_montanha","d_heli_noite","v_lummox",
       "d_piscina_neon","v_hora_azul","d_jetski_hotel","v_rosa_praia","v_rua_nascer","v_aerea_rodovia","v_heli_praia","v_voo_orla","v_natal"]
POOL = [n for n in ORD if n in SRCS]
print("POOL", len(POOL))
_k = [0]
def pick(d):
    for _ in range(len(POOL)):
        nm = POOL[_k[0] % len(POOL)]; k = _k[0]; _k[0] += 1
        L = dur_of(nm)
        if L > d + 1.0:
            ss = (3.0 + 6.3 * (k // len(POOL)) + (k * 2.7) % 5.0) % max(0.5, L - d - 0.5)
            return nm, ss
    nm = POOL[_k[0] % len(POOL)]; _k[0] += 1
    return nm, 1.0
A = at
_F = FILL
def FILL(t0, t1, maxd=4.5): _F(t0, t1, maxd * 1.7)

# ---------------------------------------------------------------- roteiro de cenas
def card(t0, t1, kind, **o): X(t0, t1, kind, **o)
T = {}
for k, ph in dict(neste="Neste vídeo eu vou fazer", fica="Fica até o final", circ="Começando pelo que circula", claro="Eu preciso deixar claro", veio="Então, de onde veio",
                  um="Segundo um deles", cinco="Já os cinco capítulos", naoconf="Eu não consegui confirmar", insc="Se esse tipo de vídeo", pesq="Até o momento em que eu pesquisei",
                  atual="As atualizações que saíram", repare="repare-me uma coisa", mas="Mas segundo esses mesmos", jorn="e o jornalista Jason", quadro="Então o quadro honesto",
                  hist="E o histórico da Rockstar", nprova="Histórico não é prova", lista="Chegou a hora da lista", s1="Sinal número um", s2="Sinal número 2", s3="Sinal número 3",
                  s4="Sinal número 4", s5="E o sinal número 5", aplique="Agora aplique isso", naoprova="Isso não prova que é falso", fazer="Então, o que fazer", obs="E uma observação final",
                  recap="Vamos recapitular", pergunta="Agora a pergunta para você", gosta="Se você gosta de conteúdo").items(): T[k] = A(ph)
T["rumor3"] = A("os cinco capítulos, janeiro")
FILL(0.0, T["neste"], 3.6)
punch("5 CAPÍTULOS · JANEIRO", 0.6, 4.2, GOLD, 540); punch("COM NIKO BELLIC?", A("Nico Bellic"), A("Nico Bellic") + 2.6, GOLD, 540); punch("BOA DEMAIS", A("boa demais"), A("boa demais") + 2.2, RED, 540)
card(T["neste"], T["fica"], "tres")
FILL(T["fica"], T["circ"], 3.6); punch("O 5º SINAL DERRUBA MAIS RUMOR", T["fica"] + 0.5, T["fica"] + 4.0, GOLD, 540)
card(T["circ"], T["claro"], "rumor")
card(T["claro"], T["veio"], "naoanuncio")
card(T["veio"], T["um"], "segunda")
card(T["um"], T["cinco"], "perfil1")
card(T["cinco"], T["naoconf"], "perfil2")
card(T["naoconf"], T["insc"], "semprova")
FILL(T["insc"], T["pesq"], 3.8)
card(T["pesq"], T["atual"], "semanuncio")
card(T["atual"], T["repare"], "patches")
card(T["repare"], T["mas"], "zel1")
card(T["mas"], T["jorn"], "zel2")
card(T["jorn"], T["quadro"], "schreier")
card(T["quadro"], T["hist"], "quadro")
card(T["hist"], T["nprova"], "historico")
FILL(T["nprova"], T["lista"], 3.6); punch("HISTÓRICO ≠ PROVA", T["nprova"] + 0.3, T["nprova"] + 3.0, GOLD, 540)
FILL(T["lista"], T["s1"], 3.6)
for i, (a, b) in enumerate([("s1", "s2"), ("s2", "s3"), ("s3", "s4"), ("s4", "s5"), ("s5", "aplique")]): card(T[a], T[b], f"sinal{i + 1}")
card(T["aplique"], T["naoprova"], "checklist")
card(T["naoprova"], T["fazer"], "prova")
card(T["fazer"], T["obs"], "oficial")
FILL(T["obs"], T["recap"], 3.8); punch("ESPERANÇA ≠ FATO", A("transformar esperança"), A("transformar esperança") + 3.0, GOLD, 540)
card(T["recap"], T["pergunta"], "resumo")
card(T["pergunta"], T["gosta"], "pergunta")
FILL(T["gosta"], VOICE_END, 3.6)
X(VOICE_END, TOTAL, "end")

lower("GTA 6 · A EXPANSÃO QUE NÃO FOI ANUNCIADA", 0.5, 5.0)
chapter("CAPÍTULO I", "O QUE O RUMOR DIZ", T["circ"] + 0.2); chapter("CAPÍTULO II", "DE ONDE VEIO", T["veio"] + 0.2); chapter("CAPÍTULO III", "O QUE A ROCKSTAR DISSE", A("Agora, o que existe de oficial") + 0.3)
chapter("CAPÍTULO IV", "O HISTÓRICO", T["hist"] + 0.2); chapter("CAPÍTULO V", "OS 5 SINAIS", T["lista"] + 0.2); chapter("CAPÍTULO VI", "O QUE FAZER", T["fazer"] + 0.2)
lower("Inscreva-se no canal · 6 Estrelas", T["insc"] + 1.0, 4.0)
lower("Imagens ilustrativas do jogo · acervo do curso", 200.0, 4.0)

def check_mark(D, cx, cy, c, delay, ok=True):
    al = D.e(delay, 0.3); col = D.col(c, al); r = 34
    D.d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=6)
    if ok: D.d.line([cx - 16, cy + 2, cx - 4, cy + 14, cx + 18, cy - 12], fill=col, width=8)
    else: D.d.line([cx - 14, cy - 14, cx + 14, cy + 14], fill=col, width=8); D.d.line([cx - 14, cy + 14, cx + 14, cy - 14], fill=col, width=8)

SINAIS = {1: ("A FONTE TEM NOME?", "Um perfil anônimo não é uma fonte. É um perfil.", "Quem confirma tem algo a perder se errar."),
          2: ("DÁ PARA VERIFICAR?", "Imagem · vídeo · arquivo · documento", "Só palavras = barra mais alta para acreditar."),
          3: ("OS DETALHES BATEM?", "Números diferentes na mesma notícia", "geralmente é cópia de cópia."),
          4: ("BOA DEMAIS?", "Diz exatamente o que a comunidade quer ouvir", "merece o dobro de dúvida."),
          5: ("QUEM CONFIRMOU?", "Além de quem repetiu.", "Muitos veículos publicando ≠ muitos confirmando.")}

# ---------------------------------------------------------------- cartões
def draw_card(kind, t, t0, o):
    D = Draw(t); d = D.d
    R = lambda ph, occ=0: max(0.25, at(ph, occ) - t0 - 0.1)
    if kind == "tres":
        D.head("NESTE VÍDEO")
        D.stack([("1 · O QUE O RUMOR REALMENTE DIZ", R("contar o que o rumor")), ("2 · O QUE ROCKSTAR E TAKE-TWO DISSERAM DE VERDADE", R("Segundo, mostrar")), ("3 · CINCO SINAIS PARA CHECAR QUALQUER VAZAMENTO", R("E terceiro"))], 340, 150, 50)
        D.chip("O 5º SINAL É O QUE MAIS DERRUBA RUMOR", W / 2, 900, R("quinto sinal"), GOLD, 42)
    elif kind == "rumor":
        D.head("O QUE CIRCULA")
        D.d.text((W / 2, 330), "5 CAPÍTULOS NOVOS", font=F(150), fill=D.col(GOLD, D.e(0.4)), anchor="mm"); D.line("EM JANEIRO DE 2027", 470, R("em janeiro de 2027"), WHITE, 90)
        D.stack([("UMA VERSÃO: DOBRAR A CAMPANHA (DE 5 PARA 10 CAPÍTULOS)", R("dobrar a campanha")), ("OUTRA VERSÃO: NIKO BELLIC APARECERIA", R("Outra versão"))], 640, 120, 48)
        D.line("repercutido por PlayStation LifeStyle · Screen Rant", 840, R("Playstation"), GREY, 40); D.stamp("RUMOR", W / 2, 940, R("Isso é rumor"), RED, 80)
    elif kind == "naoanuncio":
        D.head("O QUE ISSO NÃO É")
        D.stack([("NÃO É ANÚNCIO", R("Não é anúncio")), ("NÃO É VAZAMENTO COMPROVADO", R("vazamento comprovado")), ("NÃO É NADA QUE A ROCKSTAR TENHA DITO", R("nada que a Rockstar"))], 330, 130, 54, c=RED)
        D.line("AS VERSÕES NÃO BATEM ENTRE SI", 790, R("As versões não batem"), GOLD, 80); D.line("números · datas · personagens mudam de texto para texto", 880, R("Os números"), GREY, 44)
    elif kind == "segunda":
        D.head("INFORMAÇÃO DE SEGUNDA MÃO")
        for i, (tx, x) in enumerate([("POST NO X", 260), ("VEÍCULO A", 760), ("VEÍCULO B", 1260), ("VOCÊ", 1700)]):
            dl = 0.6 + i * 1.3; D.panel(x - 190 if i < 3 else x - 130, 380, x + 190 if i < 3 else x + 130, 560, dl, GOLD if i < 3 else WHITE); D.line(tx, 470, dl, WHITE, 52, x=x)
        for i, x in enumerate([450, 950, 1450]): D.arrow(x + 5, x + 105 if i < 2 else x + 15, 470, 1.4 + i * 1.3, 0.5)
        D.line("VEÍCULOS QUE CITAM OUTROS VEÍCULOS", 720, R("citam outros veículos"), WHITE, 70); D.label("ANÁLISE", W / 2, 880, R("citam outros veículos"), "eu não vi a fonte original")
    elif kind == "perfil1":
        D.head("A PARTE DO NIKO BELLIC")
        D.panel(300, 290, 1620, 520, 0.4, GOLD); D.line("PERFIL NO X: “JUST A NERD”", 400, 0.5, WHITE, 76); D.line("novembro", 480, 0.9, GREY, 44)
        D.line("TERIA ADMITIDO: VEIO DE ESPECULAÇÃO NO REDDIT", 650, R("admitido"), GOLD, 62); D.line("E NÃO DE ALGUÉM DE DENTRO", 740, R("não de alguém"), WHITE, 62)
        D.label("NÃO VERIFICADO", W / 2, 900, R("admitido"), "segundo um veículo")
    elif kind == "perfil2":
        D.head("OS CINCO CAPÍTULOS")
        D.panel(300, 290, 1620, 520, 0.4, GOLD); D.line("PERFIL: “GTAVI INSIDER”", 400, 0.5, WHITE, 76); D.line("data do post: dezembro?", 480, 0.9, GREY, 44)
        D.line("AS FONTES DISCORDAM ATÉ SOBRE QUANDO O POST SAIU", 680, R("discordam"), GOLD, 56); D.stamp("DATA INCERTA", W / 2, 810, R("outra fala"), RED, 76)
        D.label("NÃO VERIFICADO", W / 2, 940, R("outra fala"))
    elif kind == "semprova":
        D.head("O QUE EXISTE DE PROVA?")
        for i, (tx, ph) in enumerate([("VÍDEO", "não há vídeo"), ("LISTA DE MISSÕES", "lista de missões"), ("ARQUIVO DO JOGO", "arquivo do jogo"), ("FONTE COM NOME E SOBRENOME", "nome e sobrenome")]):
            y = 330 + i * 120; dl = R(ph); D.panel(300, y - 48, 1620, y + 48, dl, RED); D.line(tx, y, dl, WHITE, 52, x=420, anchor="lm"); check_mark(D, 1520, y, RED, dl + 0.2, False)
        D.line("SÓ POSTAGENS", 860, R("Só postagens"), GOLD, 100); D.label("REPORTADO", W / 2, 970, R("segundo as reportagens"), "segundo as reportagens")
    elif kind == "semanuncio":
        D.head("O QUE JÁ FOI ANUNCIADO?")
        for i, (tx, ph) in enumerate([("EXPANSÃO DE HISTÓRIA", "expansão de história"), ("CAPÍTULOS EXTRAS", "capítulos extras"), ("PERSONAGEM NOVO JOGÁVEL", "personagem"), ("ATUALIZAÇÃO DE CONTEÚDO EM JANEIRO", "atualização de conteúdo")]):
            y = 310 + i * 120; dl = R(ph); D.panel(260, y - 48, 1660, y + 48, dl, RED); D.line(tx, y, dl, WHITE, 52, x=340, anchor="lm"); D.line("NÃO ANUNCIADO", y, dl + 0.2, RED, 40, x=1620, anchor="rm")
        D.label("REPORTADO", W / 2, 860, R("As reportagens dizem"), "até ~23/12 · nenhum anúncio")
    elif kind == "patches":
        D.head("ATUALIZAÇÕES DESDE O LANÇAMENTO")
        D.d.line([220, 520, 1700, 520], fill=D.col(GREY, D.e(0.3)), width=6)
        for dt, lb, x, ph in [("13/11", "", 300, "13"), ("16/11", "", 580, "16"), ("23/11", "", 860, "23 de novembro"), ("30/11", "117 correções", 1180, "30 de novembro"), ("08/12", "", 1560, "8 de dezembro")]:
            dl = R(ph) if ph not in ("13", "16") else 0.6 + (0.5 if ph == "16" else 0); al = D.e(dl); D.d.ellipse([x - 18, 502, x + 18, 538], fill=D.col(GOLD, al)); D.d.text((x, 450), dt, font=F(50), fill=D.col(GOLD, al), anchor="mm")
            if lb: D.d.text((x, 600), lb, font=F(42), fill=D.col(WHITE, al), anchor="mm")
        D.line("CORREÇÕES · NÃO CONTEÚDO NOVO", 800, R("Não trouxeram conteúdo"), GOLD, 90); D.label("REPORTADO", W / 2, 940, R("segundo os resumos"), "resumos")
    elif kind == "zel1":
        D.head("STRAUSS ZELNICK · TAKE-TWO")
        D.line("“O JOGO NÃO DEPENDE DE GASTO RECORRENTE”", 400, R("gasto recorrente"), WHITE, 76); D.line("segundo resumos de entrevistas", 500, R("gasto recorrente"), GREY, 44)
        D.label("REPORTADO", W / 2, 700, R("gasto recorrente"), "resumos")
    elif kind == "zel2":
        D.head("MAS...")
        D.stack([("DITO SOBRE O LANÇAMENTO", R("sobre o lançamento")), ("NÃO EXCLUI CONTEÚDO PAGO DEPOIS", R("conteúdo pago")), ("“FALA DO FUTURO NO DEVIDO TEMPO”", R("devido tempo"))], 340, 140, 54)
        D.label("NÃO VERIFICADO", W / 2, 860, R("conferir"), "não conferi na transcrição original")
    elif kind == "schreier":
        D.head("JASON SCHREIER · BLOOMBERG")
        D.line("ANTES DO LANÇAMENTO", 300, 0.5, GREY, 48); D.line("“EXPANSÃO LATERAL”", 450, R("expansão lateral"), GOLD, 120)
        D.line("ampliar o mundo do jogo · não continuar a história principal", 600, R("ampliaria"), WHITE, 52)
        D.stamp("SEM ANÚNCIO · SEM DETALHES", W / 2, 780, R("não é um anúncio"), RED, 64); D.label("REPORTADO", W / 2, 930, R("informação reportada"))
    elif kind == "quadro":
        D.head("O QUADRO HONESTO")
        D.panel(130, 300, 910, 700, 0.4, CON); D.line("CONTEÚDO NO FUTURO", 400, 0.5, WHITE, 66, x=520); D.line("A POSSIBILIDADE EXISTE", 520, R("possibilidade"), CON, 60, x=520)
        D.panel(1010, 300, 1790, 700, R("rumor específico"), RED); D.line("ESTE RUMOR", 400, R("rumor específico"), WHITE, 66, x=1400); D.line("SEM SUSTENTAÇÃO", 520, R("não tem sustentação"), RED, 60, x=1400)
    elif kind == "historico":
        D.head("E O HISTÓRICO DA ROCKSTAR?")
        D.panel(130, 280, 910, 760, 0.4, GOLD); D.line("GTA IV", 360, 0.5, GOLD, 76, x=520); D.d.text((520, 520), "2", font=F(230), fill=D.col(WHITE, D.e(R("duas expansões"))), anchor="mm")
        D.line("EXPANSÕES DE HISTÓRIA", 650, R("duas expansões"), WHITE, 44, x=520); D.line("The Lost and Damned · The Ballad of Gay Tony", 710, R("The Lost"), GREY, 32, x=520)
        D.panel(1010, 280, 1790, 760, R("GTA V não"), GOLD); D.line("GTA V", 360, R("GTA V não"), GOLD, 76, x=1400); D.d.text((1400, 520), "0", font=F(230), fill=D.col(WHITE, D.e(R("GTA V não"))), anchor="mm")
        D.line("EXPANSÕES DE HISTÓRIA", 650, R("nenhuma expansão"), WHITE, 44, x=1400); D.line("conteúdo concentrado no online", 710, R("modo online"), GREY, 36, x=1400)
        D.stamp("HISTÓRICO MISTO", W / 2, 880, R("histórico é misto"), HIP, 70); D.label("CONFIRMADO", W / 2, 990, R("fato histórico"), "histórico")
    elif kind.startswith("sinal"):
        n = int(kind[5:]); ti, l1, l2 = SINAIS[n]
        D.d.text((330, 430), str(n), font=F(520), fill=D.col(GOLD, D.e(0.1)), anchor="mm")
        D.line("SINAL", 230, 0.2, GREY, 56, x=330); D.line(ti, 380, 0.4, WHITE, 100, x=620, anchor="lm"); D.line(l1, 560, 1.4, WHITE, 52, x=620, anchor="lm"); D.line(l2, 650, 3.0, GOLD, 52, x=620, anchor="lm")
        if n == 5: D.chip("O QUE MAIS DERRUBA RUMOR", W / 2, 880, 0.8, RED, 50)
        for i in range(5): D.d.ellipse([W / 2 - 160 + i * 80 - 14, 1010, W / 2 - 160 + i * 80 + 14, 1038], fill=D.col(GOLD if i < n else GREY, 1))
    elif kind == "checklist":
        D.head("APLICANDO AO RUMOR")
        rows = [("FONTE COM NOME?", "NÃO", "Fonte com nome", RED), ("ALGO VERIFICÁVEL?", "NÃO", "Algo verificável", RED), ("DETALHES BATEM?", "NÃO", "Detalhes batem", RED), ("BOA DEMAIS?", "SIM", "Boa demais", GOLD), ("CONFIRMADO ALÉM DE QUEM REPETIU?", "NÃO", "Confirmado por alguém", RED)]
        for i, (tx, ans, ph, c) in enumerate(rows):
            y = 290 + i * 125; dl = R(ph); D.panel(260, y - 50, 1660, y + 50, dl, c); D.line(tx, y, dl, WHITE, 52, x=330, anchor="lm"); D.line(ans, y, dl + 0.5, c, 64, x=1600, anchor="rm")
        D.line("não que eu tenha achado", 940, R("Não que eu tenha"), GREY, 40)
    elif kind == "prova":
        D.line("NÃO PROVA QUE É FALSO", 330, 0.5, WHITE, 110); D.line("PROVA QUE NÃO DÁ PARA TRATAR COMO VERDADEIRO", 560, R("Prova que não"), GOLD, 80); D.stamp("RUMOR", W / 2, 800, R("Prova que não") + 1.0, RED, 110)
    elif kind == "oficial":
        D.head("O QUE FAZER")
        D.line("ESPERE O CANAL OFICIAL", 330, 0.5, GOLD, 120); D.stack([("ROCKSTAR NEWSWIRE (O SITE DE NOTÍCIAS DA EMPRESA)", R("Newswire")), ("REDES OFICIAIS DA ROCKSTAR", R("redes oficiais"))], 560, 130, 52)
        D.line("SE A EXPANSÃO EXISTIR, É LÁ QUE ELA VAI APARECER", 880, R("é lá que"), WHITE, 56)
    elif kind == "resumo":
        D.head("O QUE ESTÁ DE PÉ")
        cols = [("CONFIRMADO", CON, R("Confirmado"), ["GTA 6 saiu em 19/11", "Sem anúncio oficial de expansão"]), ("REPORTADO", GOLD, R("Reportado"), ["Veículos repercutem o rumor", "Atualizações = correções", "Schreier: expansão lateral", "Zelnick: futuro em aberto"]),
                ("RUMOR", RED, R("os cinco capítulos, janeiro"), ["5 capítulos", "Janeiro de 2027", "Dobrar a campanha", "A volta do Niko"])]
        for i, (nm, c, dl, its) in enumerate(cols):
            x0 = 100 + i * 600; D.panel(x0, 270, x0 + 570, 860, dl, c); D.d.text((x0 + 285, 335), nm, font=F(54), fill=D.col(c, D.e(dl)), anchor="mm")
            for j, it in enumerate(its):
                al = D.e(dl + 0.5 + j * 0.8)
                for q, ln in enumerate(wrapt(d, it, F(40), 510)): D.d.text((x0 + 28, 430 + j * 100 + q * 44), ln, font=F(40), fill=D.col(WHITE, al), anchor="lm")
    elif kind == "pergunta":
        D.head("E VOCÊ?")
        D.line("SE A ROCKSTAR ANUNCIASSE UMA EXPANSÃO, O QUE VOCÊ QUERERIA VER?", 300, 0.4, WHITE, 62)
        for i, (tx, ph) in enumerate([("NOVOS PERSONAGENS", "Novos personagens"), ("UMA VOLTA A OUTRA CIDADE", "outra cidade"), ("MAIS DE JASON E LUCIA", "Jason e Lucia")]): D.chip(tx, W / 2, 480 + i * 120, R(ph), WHITE, 56)
        D.line("RESPONDA NOS COMENTÁRIOS", 880, R("Escreve nos comentários"), GOLD, 84)
    elif kind == "end":
        D.d.text((W / 2, 150), "OBRIGADO POR ASSISTIR", font=F(56), fill=(255, 255, 255, 255), anchor="mm"); D.d.text((W / 2, 215), "6 ESTRELAS", font=F(34), fill=(255, 197, 61, 255), anchor="mm")
        D.d.rounded_rectangle([160, 330, 1060, 840], radius=20, outline=(255, 255, 255, 60), width=3); D.d.ellipse([1340, 420, 1700, 780], outline=(255, 255, 255, 60), width=3)
    draw_layers(D, t0 + t)
    return D.im

def wrapt(d, txt, f, maxw):
    out, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out

# ---------------------------------------------------------------- render
SEGS = sorted(SEG, key=lambda s: s[0])
# escolhe fundo para clip/cartão
_plan = []
for i, (t0, t1, k, o) in enumerate(SEGS):
    o = dict(o); d = t1 - t0
    if k != "end" and (o.get("src") in (None,) or k != "clip"):
        nm, ss = pick(d + 0.3); o["src"] = nm; o["ss"] = ss
    elif k == "clip" and o.get("ss") is None:
        o["ss"] = 2.0
    o["_dir"] = 1 if i % 2 == 0 else -1; _plan.append((t0, t1, k, o))
SEGS = _plan

def layer_active(t0, t1): return any(L["b"] > t0 and L["a"] < t1 for L in LAY)
def make_seg(i):
    t0, t1, kind, o = SEGS[i]; n = fr(t1) - fr(t0); d = n / FPS; out = f"{WORK}/seg_{i:03d}.mp4"
    if os.path.exists(out) and os.path.getsize(out) > 1000: return out
    enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]
    if kind == "end":
        im = Image.new("RGB", (W, H), (12, 13, 18)); 
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [out], stdin=subprocess.PIPE)
        bgc = Image.new("RGBA", (W, H), (12, 13, 18, 255))
        for k in range(n):
            fg = draw_card("end", k / FPS, t0, o); fr_ = bgc.copy(); fr_.alpha_composite(fg); p.stdin.write(fr_.tobytes())
        p.stdin.close(); p.wait(); return out
    pan = f"scale=2150:1210:flags=lanczos,crop={W}:{H}:x='(in_w-out_w)*{'t' if o['_dir'] > 0 else f'({d:.3f}-t)'}/{d:.3f}':y='(in_h-out_h)*0.5'"
    is_card = kind != "clip"
    base = f"[0:v]fps={FPS},{pan},setsar=1" + (",gblur=sigma=3,eq=brightness=-0.22:saturation=0.9:contrast=1.1,colorbalance=bs=0.1:rs=-0.06" if is_card else ",eq=contrast=1.12:saturation=0.9,colorbalance=rs=0.05:bs=-0.04:bh=0.03") + ",noise=alls=6:allf=t,drawbox=x=0:y=0:w=iw:h=120:color=black:t=fill,drawbox=x=0:y=ih-120:w=iw:h=120:color=black:t=fill" + ",vignette=PI/6"
    use_fg = is_card or layer_active(t0, t1)
    inputs = (["-stream_loop", "-1"] if o["ss"] + d > dur_of(o["src"]) - 0.2 else []) + ["-ss", f"{o['ss']:.3f}", "-i", SRCS[o["src"]]]
    if not use_fg:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y"] + inputs + ["-frames:v", str(n), "-filter_complex", base + ",format=yuv420p[v]", "-map", "[v]", "-an"] + enc + [out], check=True); return out
    fc = base + "[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y"] + inputs + ["-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-frames:v", str(n),
                          "-filter_complex", fc, "-map", "[v]", "-an"] + enc + [out], stdin=subprocess.PIPE)
    blank = Image.new("RGBA", (W, H), (0, 0, 0, 0)).tobytes()
    for k in range(n):
        tt = t0 + k / FPS
        if kind == "clip":
            if any(L["a"] <= tt <= L["b"] for L in LAY):
                D = Draw(k / FPS); draw_layers(D, tt); p.stdin.write(D.im.tobytes())
            else: p.stdin.write(blank)
        else:
            fg = draw_card(kind, k / FPS, t0, o); _c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); _c.alpha_composite(fg.resize((1498, 842), Image.LANCZOS), (211, 119)); fg = _c; sh = Image.new("RGBA", (W, H), (0, 0, 0, 70)); sh.alpha_composite(fg); p.stdin.write(sh.tobytes())
    p.stdin.close(); p.wait(); return out

for _i, (_a, _b, _k, _o) in enumerate(SEGS):
    if _o.get("src") in ("v_picape_floresta", "v_jetski_iate"):
        _o["src"] = "v_hora_azul"; _o["ss"] = 4.0; _p = f"{WORK}/seg_{_i:03d}.mp4"
        if os.path.exists(_p): os.remove(_p)

def check():
    prev = 0.0; bad = []
    for t0, t1, k, o in SEGS:
        if abs(t0 - prev) > 0.02: bad.append((round(prev, 2), round(t0, 2), k))
        prev = t1
    print("segmentos", len(SEGS), "fim", round(prev, 2), "descontinuidades", bad); return not bad

def build_video():
    with ThreadPoolExecutor(3) as ex: outs = list(ex.map(make_seg, range(len(SEGS))))
    with open(f"{WORK}/list.txt", "w") as f:
        for o_ in outs: f.write(f"file '{o_}'\n")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/list.txt", "-c", "copy", f"{WORK}/video_all.mp4"], check=True); print("vídeo ok")

def soft_pad(dur, freqs, seed=0):
    t = t_axis(dur); out = np.zeros_like(t); rng = np.random.default_rng(seed)
    for f in freqs:
        for dt in (-0.0025, 0.0, 0.003):
            out += np.sin(2 * np.pi * f * (1 + dt) * t + rng.uniform(0, 6.28)) / (len(freqs) * 3); out += 0.25 * np.sin(2 * np.pi * 2 * f * (1 + dt) * t) / (len(freqs) * 3)
    env = np.minimum(t / 2.5, 1) * np.minimum((dur - t) / 2.5, 1)
    return lp(out, 1400) * env * (0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t))

def build_audio():
    N = int(TOTAL * SR) + SR; V = np.zeros(N); v = load_wav_mono(VOICE); V[:len(v)] = v[:N]; V *= 10 ** (-3 / 20); env = voice_env(V)
    chords = [[110.0, 164.81, 220.0, 261.63], [87.31, 130.81, 174.61, 220.0], [130.81, 196.0, 261.63, 329.63], [98.0, 146.83, 196.0, 246.94]]
    music = np.zeros(N); t = 0.0; k = 0
    while t < TOTAL: place(music, soft_pad(9.0, chords[k % 4], seed=k), t); t += 8.0; k += 1
    vr = float(np.sqrt(np.mean(V[np.abs(V) > 0.01] ** 2))); mr = float(np.sqrt(np.mean(music ** 2)))
    music = music / (mr + 1e-9) * vr * 0.07; music = duck(music, env, 0.45, atk=0.15, rel=0.6)
    music[int((TOTAL - 4) * SR):int(TOTAL * SR)] *= np.linspace(1, 0, int(4 * SR)); music[int(TOTAL * SR):] = 0
    for t0_, t1_, k_, o_ in SEGS:
        if k_ != "clip" and t0_ > 1: place(music, whoosh(0.6) * vr * 0.10, t0_ - 0.2)
    for L in LAY:
        if L["type"] in ("tag", "punch", "chapter"): place(music, tick() * vr * 0.12, L["a"])
    n = int(TOTAL * SR); Lc = V[:n] + music[:n]
    write_wav_stereo(f"{WORK}/mix_raw.wav", Lc, Lc)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", f"{WORK}/mix.wav"], check=True); print("áudio ok")

if __name__ == "__main__":
    if not check(): sys.exit(1)
    if MODE in ("video", "all"): build_video()
    if MODE in ("audio", "all"): build_audio()
    if MODE == "all":
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{WORK}/video_all.mp4", "-i", f"{WORK}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                        "-maxrate", "8M", "-bufsize", "16M", "-threads", "4", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True); print("final ok")
