"""SIXM (6 Estrelas): montagem no estilo PAINEL DE INVESTIGAÇÃO.
Fundo = gameplay desfocada em tom azul-petróleo + grade; cartões tipo 'arquivo do caso'; clipes dentro de uma janela de monitor com nota ao lado."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine_pc import *
import engine_pc as E

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = "/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340/94d7060f-sixm_narracao.wav"
WORK = "/tmp/6e3/work_sixm"; os.makedirs(WORK, exist_ok=True)
OUT = "/tmp/6e3/out/video_sixm.mp4"
MODE = sys.argv[1] if len(sys.argv) > 1 else "all"
load_tr(f"{HERE}/transcricao.txt")
VOICE_END = 556.36; END_SCREEN = 20.0; TOTAL = VOICE_END + END_SCREEN
TEAL = (86, 214, 200)
POOL = [n for n in ["x_sedan_ruas", "x_escritorio", "x_hotbox_bike", "x_moto_barco", "x_hotbox_escr", "x_bike_predio", "x_containers", "x_esconderijo",
                    "x_cacada_torre", "x_base_noite", "x_banco_noite", "x_base_tuneis"] if n in SRCS]
_k = [0]
def pick(d):
    for _ in range(len(POOL)):
        nm = POOL[_k[0] % len(POOL)]; k = _k[0]; _k[0] += 1; L = dur_of(nm)
        if L > d + 1.0: return nm, (2.0 + 5.1 * (k // len(POOL)) + (k * 3.3) % 6.0) % max(0.5, L - d - 0.5)
    nm = POOL[_k[0] % len(POOL)]; _k[0] += 1; return nm, 1.0
A = at

# ---------------------------------------------------------------- roteiro de cenas: (âncora, tipo, opções)
S = [
    (0.0, "gancho", {}),
    (A("Os documentos falam"), "abre2", {}),
    (A("Neste vídeo eu separo"), "tres", {}),
    (A("Vamos começar pelo que dá"), "datas", {}),
    (A("O pedido americano tem"), "serie", {}),
    (A("Eu preciso ser claro"), "clip", dict(note="DE ONDE VÊM OS DADOS", sub=["Reportagens que leram os registros", "Fonte primária: não conferida por mim"], low="Confira os números nos sites oficiais de propriedade intelectual")),
    (A("O que os pedidos dizem"), "quatro", {}),
    (A("Repare no que não está"), "naoaparece", {}),
    (A("Vale um minuto de contexto"), "processo", {}),
    (A("Também é comum"), "prioridade", {}),
    (A("Para entender a comparação"), "fivem", {}),
    (A("Agora, olhe de novo a lista"), "pecas", {}),
    (A("Então, por que a comunidade"), "clip", dict(note="POR QUE FIVEM?", sub=["O nome", "A lista", "A comparação de um site"], low=None)),
    (A("Um site, o SteamDB"), "steamdb", {}),
    (A("Eu quero ser cuidadoso"), "ressalva", {}),
    (A("Existe um fato que dá peso"), "clip", dict(note="O ELO COM A ROCKSTAR", sub=["Um fato anunciado pela própria Rockstar", "Já vou te mostrar"], low="Inscreva-se no canal e ative o sininho · 6 Estrelas")),
    (A("A Rockstar anunciou na sua Newswire"), "cfx", {}),
    (A("entramos no território"), "introhip", {}),
    (A("Hipótese 1"), "hip1", {}),
    (A("Hipótese 2"), "hip2", {}),
    (A("Hipótese 3"), "hip3", {}),
    (A("uma quarta explicação"), "quarta", {}),
    (A("Não dizem qual jogo"), "perguntas", {}),
    (A("Cada uma dessas lacunas"), "clip", dict(note="HIPÓTESE NÃO É DOCUMENTO", sub=["Cada lacuna pode virar um palpite", "Pergunte: em que documento está escrito?"], low=None)),
    (A("Vamos supor que a hipótese"), "rp", {}),
    (A("E existe um detalhe importante"), "clip", dict(note="MULTIPLAYER DE GTA 6", sub=["Pouco se sabe", "Sem preencher a lacuna com suposição"], low=None)),
    (A("são quatro sinais"), "sinais", {}),
    (A("Vamos ao quadro prometido"), "quadro", {}),
    (A("E o ponto que muda a leitura"), "ponto", {}),
    (A("Antes de fechar"), "clip", dict(note="UMA RESSALVA", sub=["Tudo vem de reportagens", "Confira nos sites oficiais"], low="Imagens ilustrativas do jogo · acervo do curso")),
    (A("Se a Rockstar lançasse"), "pergunta", {}),
    (VOICE_END, "end", {}),
]
for i in range(1, len(S)):
    if S[i][0] <= S[i - 1][0] + 0.5: print("AVISO âncora fora de ordem/curta:", S[i][1], S[i - 1][1], round(S[i - 1][0], 2), round(S[i][0], 2))
S.append((TOTAL, "fim", {}))
for i in range(len(S) - 1): SEG.append((S[i][0], S[i + 1][0], S[i][1], dict(S[i][2])))
SEG[:] = [s for s in SEG if s[2] != "fim"]

lower("CASO SIXM · PEDIDO DE MARCA DA TAKE-TWO", 0.3, 4.0)
lower("Imagens ilustrativas do jogo · acervo do curso", 120.0, 4.0)

# ---------------------------------------------------------------- desenho
def board(D, t, tab):
    d = D.d
    d.rectangle([0, 0, W, H], fill=(6, 14, 18, 150))
    off = (t * 12) % 80
    for x in range(-80, W + 80, 80): d.line([x + off, 0, x + off, H], fill=(86, 214, 200, 16), width=1)
    for y in range(0, H + 80, 80): d.line([0, y + off * 0.5, W, y + off * 0.5], fill=(86, 214, 200, 16), width=1)
    al = D.e(0.05, 0.4); f = F(34); w = d.textlength(tab, font=f)
    d.rectangle([60 - (1 - al) * 300, 52, 60 + w + 56 - (1 - al) * 300, 104], fill=(10, 24, 28, int(235 * al)), outline=(86, 214, 200, int(255 * al)), width=3)
    d.ellipse([76 - (1 - al) * 300, 70, 92 - (1 - al) * 300, 86], fill=(230, 90, 80, int(255 * al)))
    d.text((106 - (1 - al) * 300, 79), tab, font=f, fill=(255, 255, 255, int(255 * al)), anchor="lm")

def string(D, p0, p1, delay, c=(230, 90, 80), dur=0.6):
    p = ease((D.t - delay) / dur)
    if p <= 0: return
    x = p0[0] + (p1[0] - p0[0]) * p; y = p0[1] + (p1[1] - p0[1]) * p
    D.d.line([p0, (x, y)], fill=D.col(c, 1), width=5); D.d.ellipse([p0[0] - 10, p0[1] - 10, p0[0] + 10, p0[1] + 10], fill=D.col(c, 1))
    if p > 0.98: D.d.ellipse([p1[0] - 10, p1[1] - 10, p1[0] + 10, p1[1] + 10], fill=D.col(c, 1))

def doc(D, x0, y0, x1, y1, delay, title, c=TEAL):
    al = D.e(delay); off = (1 - al) * 70
    D.d.rectangle([x0, y0 + off, x1, y1 + off], fill=(14, 26, 32, int(225 * al)), outline=D.col(c, al), width=3)
    D.d.rectangle([x0, y0 + off, x1, y0 + 56 + off], fill=D.col(c, al * 0.9))
    D.d.text((x0 + 22, y0 + 28 + off), title, font=F(36), fill=(8, 16, 20, int(255 * al)), anchor="lm")
    return off

def wrapt(d, txt, f, maxw):
    out, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out

def draw_card(kind, t, t0, o):
    D = Draw(t); d = D.d
    R = lambda ph, occ=0: max(0.25, at(ph, occ) - t0 - 0.1)
    tabs = dict(gancho="ARQUIVO 00 · ABERTURA", abre2="ARQUIVO 00 · ABERTURA", tres="ARQUIVO 00 · O ROTEIRO", datas="ARQUIVO 01 · O PEDIDO", serie="ARQUIVO 01 · O PEDIDO", quatro="ARQUIVO 02 · O QUE ESTÁ LISTADO",
                naoaparece="ARQUIVO 02 · O QUE ESTÁ LISTADO", processo="ARQUIVO 03 · COMO FUNCIONA", prioridade="ARQUIVO 03 · COMO FUNCIONA", fivem="ARQUIVO 04 · O QUE É O FIVEM", pecas="ARQUIVO 04 · O QUE É O FIVEM",
                steamdb="ARQUIVO 05 · A COMPARAÇÃO", ressalva="ARQUIVO 05 · A COMPARAÇÃO", cfx="ARQUIVO 06 · O ELO", introhip="ARQUIVO 07 · HIPÓTESES", hip1="ARQUIVO 07 · HIPÓTESES", hip2="ARQUIVO 07 · HIPÓTESES",
                hip3="ARQUIVO 07 · HIPÓTESES", quarta="ARQUIVO 07 · HIPÓTESES", perguntas="ARQUIVO 08 · SEM RESPOSTA", rp="ARQUIVO 09 · PARA O GTA RP", sinais="ARQUIVO 10 · O QUE OBSERVAR", quadro="ARQUIVO 11 · O QUADRO FINAL",
                ponto="ARQUIVO 11 · O QUADRO FINAL", pergunta="ARQUIVO 12 · SUA VEZ")
    if kind in tabs: board(D, t, tabs[kind])
    if kind == "gancho":
        D.d.text((W / 2, 400), "SIXM", font=F(420), fill=D.col(WHITE, D.e(0.05, 0.25)), anchor="mm")
        D.stamp("PEDIDO DE MARCA · TAKE-TWO", W / 2, 700, 0.5, GOLD, 70); D.line("SERVIDORES · MODS · CONTEÚDO DE JOGADORES", 850, 1.2, GREY, 48)
    elif kind == "abre2":
        D.head("O QUE OS DOCUMENTOS CITAM", 190)
        for i, (tx, ph) in enumerate([("SERVIDORES DEDICADOS", "servidores dedicados"), ("MODIFICAÇÕES DE JOGOS", "mods"), ("CONTEÚDO DE JOGADORES", "conteúdo de jogadores")]):
            y = 400 + i * 130; dl = R(ph); D.panel(300, y - 52, 1620, y + 52, dl, TEAL); D.line(tx, y, dl, WHITE, 58, x=380, anchor="lm")
        dl = R("Mas nenhum dele cita"); D.stamp("NENHUM CITA GTA 6", W / 2, 860, dl, RED, 84); D.line("então: futuro do GTA RP ou só um nome em um papel?", 975, R("futuro do GTA RP"), GOLD, 46)
    elif kind == "tres":
        D.head("TRÊS COISAS DIFERENTES", 190)
        for i, (tx, sub, c, ph) in enumerate([("O QUE ESTÁ ESCRITO", "nos documentos", CON, "o que está escrito"), ("A COMPARAÇÃO", "de um site", GOLD, "comparação de um site"), ("O PALPITE", "especulação", RED, "palpite")]):
            x0 = 140 + i * 580; dl = R(ph); doc(D, x0, 330, x0 + 540, 760, dl, f"ARQUIVO {i + 1}", c)
            D.line(tx, 500, dl + 0.2, WHITE, 62, x=x0 + 270); D.line(sub, 590, dl + 0.4, c, 50, x=x0 + 270)
        D.line("E UM PONTO NO FINAL MUDA A LEITURA", 900, R("ponto que muda a leitura"), GOLD, 66)
    elif kind == "datas":
        D.head("O PEDIDO · DATAS", 190)
        doc(D, 160, 330, 900, 700, R("Reino Unido"), "REINO UNIDO", TEAL); D.line("21/12/2026", 520, R("21 de dezembro"), WHITE, 130, x=530)
        doc(D, 1020, 330, 1760, 700, R("Estados Unidos"), "ESTADOS UNIDOS", TEAL); D.line("23/12/2026", 520, R("em 23 de dezembro"), WHITE, 130, x=1390)
        string(D, (900, 515), (1020, 515), R("Dois dias depois"), GOLD); D.line("reivindica prioridade do pedido britânico", 800, R("prioridade do pedido britânico"), GOLD, 56)
        D.label("REPORTADO", W / 2, 940, R("Segundo a imprensa"), "registros lidos por veículos")
    elif kind == "serie":
        D.head("O STATUS", 190)
        D.line("Nº DE SÉRIE (EUA)", 340, 0.4, GREY, 50); D.line("50286541", 470, R("50286541"), WHITE, 190)
        D.chip("AGUARDANDO EXAME", W / 2, 650, R("Aguardando Exame"), GOLD, 64)
        D.line("É UM PEDIDO. NÃO É UMA MARCA REGISTRADA.", 810, R("Não é uma marca registrada"), WHITE, 62); D.line("um escritório ainda vai examinar o que foi enviado", 900, R("ainda vai examinar"), GREY, 44)
    elif kind == "quatro":
        D.head("O QUE A MARCA COBRIRIA · 4 GRUPOS", 190)
        for i, (tx, ph) in enumerate([("1 · SOFTWARE PARA MODIFICAR JOGOS MULTIPLAYER", "Primeiro software para modificar"), ("2 · SOFTWARE PARA HOSPEDAR SERVIDORES DE JOGOS", "Segundo software para hospedar"),
                                       ("3 · SOFTWARE PARA COMPARTILHAR CONTEÚDO DE USUÁRIOS", "Terceiro software para compartilhar"), ("4 · CONTEÚDO BAIXÁVEL: MAPAS, VEÍCULOS, ROUPAS, SCRIPTS", "E quarto conteúdo baixável")]):
            y = 360 + i * 125; dl = R(ph); D.panel(200, y - 50, 1720, y + 50, dl, TEAL); D.line(tx, y, dl, WHITE, 50, x=250, anchor="lm")
        D.label("REPORTADO", W / 2, 930, R("Segundo os resumos"), "segundo os resumos")
    elif kind == "naoaparece":
        D.head("O QUE NÃO ESTÁ NA LISTA", 190)
        for i, (tx, ph) in enumerate([("GTA 6", "Não aparece o nome"), ("ROCKSTAR", "Não aparece Rockstar"), ("FIVEM", "Não aparece 5M")]):
            y = 400 + i * 130; dl = R(ph); al = D.e(dl, 0.3)
            D.panel(420, y - 52, 1500, y + 52, dl, RED); D.line(tx, y, dl, WHITE, 70, x=500, anchor="lm"); D.line("NÃO APARECE", y, dl + 0.3, RED, 52, x=1440, anchor="rm")
            D.d.line([500, y, 500 + 380 * al, y], fill=D.col(RED, 0.0 + 0.0), width=1)
        D.line("OS PEDIDOS DESCREVEM UM TIPO DE PRODUTO, NÃO UM JOGO", 850, R("Os pedidos descrevem"), GOLD, 56); D.line("o que está escrito termina aqui · o resto é interpretação", 940, R("Tudo daqui para frente"), GREY, 44)
    elif kind == "processo":
        D.head("COMO UM PEDIDO DE MARCA FUNCIONA", 190)
        xs = [330, 960, 1590]; tx = [("1 · PEDIDO", "a empresa protege um nome", "ela apresenta um pedido"), ("2 · EXAME", "o escritório verifica conflitos", "O escritório examina"), ("3 · RESULTADO", "aceito · contestado · abandonado", "aceito, contestado ou abandonado")]
        for i, (a, b, ph) in enumerate(tx):
            dl = R(ph); doc(D, xs[i] - 290, 360, xs[i] + 290, 680, dl, "PASSO " + a.split(" · ")[0]); D.line(a.split(" · ")[1], 480, dl + 0.2, WHITE, 66, x=xs[i]);
            for q, ln in enumerate(wrapt(d, b, F(40), 520)): D.d.text((xs[i], 580 + q * 48), ln, font=F(40), fill=D.col(GREY, D.e(dl + 0.4)), anchor="mm")
        for i in range(2): D.arrow(xs[i] + 300, xs[i + 1] - 300, 520, R("Esse processo leva tempo"), 0.5, GOLD)
        D.line("O PROCESSO LEVA TEMPO", 860, R("Esse processo leva tempo"), GOLD, 80); D.label("ANÁLISE", W / 2, 960, R("Vale um minuto"), "funcionamento geral")
    elif kind == "prioridade":
        D.head("MESMO NOME, VÁRIOS PAÍSES", 190)
        doc(D, 160, 340, 760, 640, R("Um pedido no Reino Unido"), "1º PEDIDO · REINO UNIDO"); D.line("21/12", 500, R("Um pedido no Reino Unido") + 0.3, WHITE, 120, x=460); doc(D, 1160, 340, 1760, 640, R("dois dias depois"), "2º PEDIDO · EUA"); D.line("23/12", 500, R("dois dias depois") + 0.3, WHITE, 120, x=1460)
        D.arrow(780, 1140, 490, R("dois dias depois"), 0.7, GOLD); D.line("MESMA DATA-BASE", 440, R("dois dias depois") + 0.5, GOLD, 34, x=960)
        D.line("ISSO MOSTRA PLANEJAMENTO", 800, R("Isso mostra planejamento"), WHITE, 80); D.line("NÃO MOSTRA, POR SI SÓ, UM PRODUTO PRONTO", 900, R("Não mostra, por si só"), RED, 66)
    elif kind == "fivem":
        D.head("O QUE É O FIVEM", 190)
        D.d.text((W / 2, 340), "FIVEM", font=F(190), fill=D.col(WHITE, D.e(0.2)), anchor="mm"); D.line("MODIFICAÇÃO QUE LEVA O GTA V PARA SERVIDORES DA COMUNIDADE", 470, R("plataforma de modificação"), TEAL, 52)
        for i, (tx, ph) in enumerate([("CADA SERVIDOR DEFINE REGRAS · MAPAS · VEÍCULOS · SCRIPTS", "Cada servidor define suas regras"), ("CIDADES INTEIRAS COM REGRAS PRÓPRIAS = ROLEPLAY / GTA RP", "role play com cidades")]):
            y = 610 + i * 120; dl = R(ph); D.panel(200, y - 48, 1720, y + 48, dl, TEAL); D.line(tx, y, dl, WHITE, 48, x=250, anchor="lm")
        D.line("REDM FAZ ALGO PARECIDO PARA RED DEAD REDEMPTION 2", 880, R("Red Game"), GOLD, 54)
    elif kind == "pecas":
        D.head("A LISTA DO PEDIDO × AS PEÇAS DO FIVEM", 190)
        for i, tx in enumerate(["MODIFICAR JOGOS MULTIPLAYER", "HOSPEDAR SERVIDORES", "CONTEÚDO DE USUÁRIOS", "MAPAS · VEÍCULOS · ROUPAS · SCRIPTS"]):
            y = 360 + i * 110; dl = R("Modificar jogos multiplayer hospedar") + i * 0.9; D.panel(220, y - 44, 1700, y + 44, dl, TEAL); D.line(tx, y, dl, WHITE, 48, x=270, anchor="lm")
            check_mark(D, 1620, y, CON, dl + 0.3, True)
        D.line("PARECIDO COM O FIVEM NÃO É SER O FIVEM DA ROCKSTAR", 880, R("não é igual a"), GOLD, 64)
    elif kind == "steamdb":
        D.head("A COMPARAÇÃO DO STEAMDB", 190)
        D.d.text((620, 470), "", font=F(10)); D.counter(35, R("35 itens"), 1.2, 450, 300, WHITE, "{:.0f}", 620); D.line("ITENS NO PEDIDO", 640, R("35 itens"), GREY, 50, x=620)
        D.counter(10, R("10 deles"), 1.0, 450, 300, GOLD, "{:.0f}", 1300); D.line("IDÊNTICOS, PALAVRA POR PALAVRA", 640, R("10 deles"), GREY, 50, x=1300)
        D.line("A MESMA ORDEM DA LISTA DO FIVEM · O RESTO REESCRITO", 800, R("O resto estaria reescrito"), WHITE, 52); D.label("REPORTADO", W / 2, 930, R("Um site"), "análise de UM site")
    elif kind == "ressalva":
        D.head("A PARTE MAIS FORTE E MAIS FRÁGIL", 190)
        D.stack([("É A COMPARAÇÃO DE UM ÚNICO SITE", R("comparação de um único site")), ("EU NÃO CONFERI ITEM POR ITEM", R("Eu não fiz essa conferência")), ("LISTAS DO MESMO TIPO NATURALMENTE SE PARECEM", R("naturalmente se parece"))], 380, 135, 50, 200, 1520, TEAL)
        D.stamp("SEMELHANÇA NÃO É PROVA", W / 2, 870, R("Semelhança não é prova"), RED, 84); D.label("REPORTADO", W / 2, 990, R("classificado aqui como reportado"))
    elif kind == "cfx":
        D.head("O ELO COM A ROCKSTAR", 190)
        doc(D, 160, 340, 760, 640, 0.3, "FIVEM · REDM"); D.line("CFX.RE", 500, 0.5, WHITE, 120, x=460); D.line("a equipe por trás", 590, R("a equipe por trás"), GREY, 40, x=460)
        doc(D, 1160, 340, 1760, 640, R("passou a fazer parte"), "ROCKSTAR GAMES"); D.line("FAZ PARTE", 500, R("passou a fazer parte"), CON, 100, x=1460); D.line("anunciado na Newswire", 590, R("Isso é um fato"), GREY, 40, x=1460)
        D.arrow(780, 1140, 490, R("passou a fazer parte"), 0.7, GOLD); D.label("CONFIRMADO", W / 2, 760, R("Isso é um fato"), "anunciado pela própria Rockstar")
        D.line("MAS NENHUM DOCUMENTO LIGA O SIXM À CFX.RE", 900, R("Nenhum documento liga"), RED, 66); D.line("fazer sentido não é a mesma coisa que estar confirmado", 985, R("fazer sentido não é"), GREY, 42)
    elif kind == "introhip":
        D.head("TERRITÓRIO DA ESPECULAÇÃO", 190); D.d.text((W / 2, 520), "3 HIPÓTESES", font=F(240), fill=D.col(GOLD, D.e(0.3)), anchor="mm"); D.stamp("ESPECULAÇÃO", W / 2, 800, 0.9, RED, 90)
    elif kind in ("hip1", "hip2", "hip3"):
        n = int(kind[3]); data = {1: ("PLATAFORMA OFICIAL DE SERVIDORES COMUNITÁRIOS", "GTA RP e jogos da Take-Two", "O QUE A SUSTENTA: escopo do pedido + compra da Cfx.re", "O QUE A ENFRAQUECE: nenhum documento cita jogo algum", "O que a sustenta", "O que enfraquece", 0),
                                  2: ("ECOSSISTEMA DE MODS E CONTEÚDO DE USUÁRIOS", "com mercado: criadores vendem ou compartilham", "O QUE A SUSTENTA: pedido cita conteúdo de usuários e baixável", "O QUE A ENFRAQUECE: nada sobre modelo de negócio", "compartilhamento de conteúdo criado", "Não sabemos nada", 0),
                                  3: ("MARCA DEFENSIVA", "proteger uma ideia, bloquear terceiros ou manter uma opção", "É UMA ANÁLISE GERAL SOBRE REGISTROS DE MARCA", "NÃO É UMA INFORMAÇÃO SOBRE A TAKE-TWO", "proteger uma ideia", "perfeitamente possível", 0)}[n]
        D.d.text((290, 500), str(n), font=F(470), fill=D.col(GOLD, D.e(0.1)), anchor="mm"); D.line("HIPÓTESE", 190, 0.2, GREY, 56, x=290)
        D.line(data[0], 330, 0.4, WHITE, 52, x=560, anchor="lm"); D.line(data[1], 410, R(data[4]) if n != 1 else 0.9, TEAL, 46, x=560, anchor="lm")
        D.line(data[2], 600, R(data[4]) + 0.5 if n != 1 else R("O que a sustenta"), CON, 46, x=560, anchor="lm"); D.line(data[3], 690, R(data[5]) if n != 3 else R("perfeitamente possível") - 5, RED, 46, x=560, anchor="lm")
        D.label("ESPECULAÇÃO", W / 2, 900, 0.8, "não há dado que favoreça uma sobre a outra")
    elif kind == "quarta":
        D.head("E UMA QUARTA EXPLICAÇÃO", 190); D.line("O NOME É INTERNO E NUNCA SERÁ VISTO PELO PÚBLICO", 440, R("uma quarta explicação"), WHITE, 70)
        D.line("MENOS ANIMADORA · TAMBÉM POSSÍVEL", 560, R("nunca será visto"), GREY, 54); D.stamp("QUEM DIZ QUE SABE, ESTÁ PALPITANDO", W / 2, 780, R("Quem diz que sabe"), RED, 70)
    elif kind == "perguntas":
        D.head("O QUE OS DOCUMENTOS NÃO DIZEM", 190)
        for i, (tx, ph) in enumerate([("QUAL JOGO VAI USAR?", "Não dizem qual jogo"), ("GRATUITO OU PAGO?", "gratuito ou pago"), ("HAVERÁ MERCADO? QUEM RECEBE?", "mercado de conteúdo"), ("PC, CONSOLES OU OS DOIS?", "para PC"), ("GTA 6, GTA 5 OU OUTROS?", "Não dizem se a plataforma"), ("QUANDO?", "E não dizem quando")]):
            col = i % 2; row = i // 2; x0 = 160 + col * 880; y = 380 + row * 160; dl = R(ph); D.panel(x0, y - 60, x0 + 840, y + 60, dl, RED); D.line(tx, y, dl, WHITE, 42, x=x0 + 30, anchor="lm"); D.line("?", y, dl + 0.2, RED, 90, x=x0 + 810, anchor="rm")
    elif kind == "rp":
        D.head("SE FOSSE OFICIAL, O QUE MUDARIA PARA O GTA RP?", 190)
        D.panel(130, 320, 910, 760, 0.4, TEAL); D.line("HOJE", 400, 0.5, TEAL, 66, x=520); D.line("SERVIDORES DA COMUNIDADE", 500, R("servidores comunitários"), WHITE, 50, x=520); D.line("DE GTA V", 560, R("servidores comunitários"), WHITE, 50, x=520)
        D.panel(1010, 320, 1790, 760, R("Um sistema oficial"), GOLD); D.line("OFICIAL?", 400, R("Um sistema oficial"), GOLD, 66, x=1400); D.line("+ ESTABILIDADE · REGRAS · MONETIZAÇÃO", 500, R("mais estabilidade"), CON, 42, x=1400); D.line("− LIBERDADE QUE FEZ O RP CRESCER", 580, R("limitar a liberdade"), RED, 42, x=1400)
        D.label("HIPOTÉTICO", W / 2, 880, R("As duas coisas são hipóteses"), "nenhuma informação oficial")
    elif kind == "sinais":
        D.head("4 SINAIS PARA ACOMPANHAR", 190)
        for i, (tx, ph) in enumerate([("O ANDAMENTO DO PEDIDO (ACEITO · CONTESTADO · ABANDONADO)", "O andamento do pedido"), ("COMUNICADOS DA TAKE-TWO / ROCKSTAR · NEWSWIRE", "Qualquer comunicado"),
                                       ("MUDANÇAS NO FIVEM E NO REDM", "mudanças nos sites"), ("A DESCRIÇÃO DE USO EM PEDIDOS FUTUROS", "A descrição de uso")]):
            y = 380 + i * 130; dl = R(ph); D.panel(200, y - 52, 1720, y + 52, dl, TEAL); D.d.text((260, y), str(i + 1), font=F(76), fill=D.col(GOLD, D.e(dl)), anchor="mm"); D.line(tx, y, dl, WHITE, 46, x=330, anchor="lm")
        D.line("ENQUANTO NADA CONCRETO: UM PEDIDO DE MARCA COM ESCOPO INTERESSANTE", 940, R("Enquanto nenhum desses"), GOLD, 50)
    elif kind == "quadro":
        D.head("O QUADRO FINAL", 190)
        cols = [("CONFIRMADO", CON, R("A Take Two apresentou pedidos"), ["Pedidos de marca SIXM: UK 21/12 · EUA 23/12", "Cfx.re passou a fazer parte da Rockstar"]),
                ("REPORTADO", GOLD, R("O escopo descrito"), ["Escopo: servidores, mods, conteúdo de usuários", "Comparação do SteamDB com a lista do FiveM"]),
                ("ESPECULAÇÃO", RED, R("Especulação", 1), ["SIXM como sucessor do FiveM", "Ligação com o multiplayer de GTA 6", "Virar produto de fato"])]
        for i, (nm, c, dl, its) in enumerate(cols):
            x0 = 100 + i * 600; D.panel(x0, 290, x0 + 570, 870, dl, c); D.d.text((x0 + 285, 350), nm, font=F(54), fill=D.col(c, D.e(dl)), anchor="mm")
            for j, it in enumerate(its):
                al = D.e(dl + 0.5 + j * 0.9)
                for q, ln in enumerate(wrapt(d, it, F(40), 510)): D.d.text((x0 + 28, 450 + j * 140 + q * 46), ln, font=F(40), fill=D.col(WHITE, al), anchor="lm")
    elif kind == "ponto":
        D.line("UM PEDIDO DE MARCA É O COMEÇO DE UM PROCESSO", 420, 0.3, WHITE, 78); D.line("NÃO O ANÚNCIO DE UM PRODUTO", 540, R("não o anúncio"), GOLD, 100); D.line("pode haver silêncio por meses", 700, R("Pode haver silêncio"), GREY, 56)
    elif kind == "pergunta":
        D.head("E VOCÊ?", 190); D.line("SE A ROCKSTAR LANÇASSE UM GTA RP OFICIAL, VOCÊ JOGARIA?", 400, 0.4, WHITE, 70)
        for i, (tx, x) in enumerate([("SIM", 640), ("TALVEZ", 960), ("PREFIRO O FIVEM", 1360)]): D.chip(tx, x, 600, R("você jogaria") + i * 0.5, [CON, GOLD, TEAL][i], 56)
        D.line("RESPONDA NOS COMENTÁRIOS", 850, R("Escreve nos comentários"), GOLD, 86)
    elif kind == "end":
        D.d.text((W / 2, 150), "OBRIGADO POR ASSISTIR", font=F(56), fill=(255, 255, 255, 255), anchor="mm"); D.d.text((W / 2, 215), "6 ESTRELAS", font=F(34), fill=(255, 197, 61, 255), anchor="mm")
        D.d.rounded_rectangle([160, 330, 1060, 840], radius=20, outline=(255, 255, 255, 60), width=3); D.d.ellipse([1340, 420, 1700, 780], outline=(255, 255, 255, 60), width=3)
    draw_layers(D, t0 + t)
    return D.im

def check_mark(D, cx, cy, c, delay, ok=True):
    al = D.e(delay, 0.3); col = D.col(c, al); r = 30
    D.d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=6)
    if ok: D.d.line([cx - 14, cy + 2, cx - 4, cy + 12, cx + 16, cy - 11], fill=col, width=7)

WX, WY, WW, WH = 0, 0, 1180, 664
def draw_clip_overlay(D, t, t0, o, tt):
    d = D.d; side = o["_dir"]; x0 = 60 if side > 0 else W - 60 - WW; y0 = 200; nx0 = (W - 60 - 560) if side > 0 else 60
    d.rectangle([0, 0, W, 190 - 90], fill=(0, 0, 0, 0))
    al = D.e(0.05, 0.4); f = F(34); tab = "ARQUIVO · EVIDÊNCIA"; w = d.textlength(tab, font=f)
    d.rectangle([60, 52, 60 + w + 56, 104], fill=(10, 24, 28, int(235 * al)), outline=D.col(TEAL, al), width=3); d.ellipse([76, 70, 92, 86], fill=D.col(RED, al)); d.text((106, 79), tab, font=f, fill=D.col(WHITE, al), anchor="lm")
    b = 3; c = D.col(TEAL, 1)
    d.rectangle([x0 - 6, y0 - 6, x0 + WW + 6, y0 + WH + 6], outline=(86, 214, 200, 255), width=3)
    for (cx, cy, sx, sy) in [(x0 - 16, y0 - 16, 1, 1), (x0 + WW + 16, y0 - 16, -1, 1), (x0 - 16, y0 + WH + 16, 1, -1), (x0 + WW + 16, y0 + WH + 16, -1, -1)]:
        d.line([cx, cy, cx + 50 * sx, cy], fill=c, width=6); d.line([cx, cy, cx, cy + 50 * sy], fill=c, width=6)
    if int(tt * 1.6) % 2 == 0: d.ellipse([x0 + 24, y0 + 22, x0 + 44, y0 + 42], fill=(230, 60, 60, 255))
    d.text((x0 + 56, y0 + 32), "REC", font=F(30), fill=(255, 255, 255, 235), anchor="lm")
    tc = int(tt); d.text((x0 + WW - 24, y0 + 32), f"{tc // 60:02d}:{tc % 60:02d}:{int((tt % 1) * 30):02d}", font=F(30), fill=(255, 255, 255, 220), anchor="rm")
    # nota
    an = D.e(0.15, 0.5); off = (1 - an) * 80 * side
    d.rectangle([nx0 + off, y0, nx0 + 560 + off, y0 + WH], fill=(14, 26, 32, int(225 * an)), outline=D.col(TEAL, an), width=3)
    d.rectangle([nx0 + off, y0, nx0 + 14 + off, y0 + WH], fill=D.col(GOLD, an))
    ty = y0 + 90
    for ln in wrapt(d, o["note"], F(66), 480): d.text((nx0 + 44 + off, ty), ln, font=F(66), fill=D.col(WHITE, an), anchor="lm"); ty += 76
    ty += 24; d.rectangle([nx0 + 44 + off, ty, nx0 + 44 + off + 150 * an, ty + 6], fill=D.col(GOLD, an)); ty += 44
    for i, s in enumerate(o["sub"]):
        al2 = D.e(0.7 + i * 0.7, 0.5)
        for ln in wrapt(d, s, F(40), 480): d.text((nx0 + 44 + off, ty), ln, font=F(40), fill=D.col(GREY, al2), anchor="lm"); ty += 48
        ty += 22
    draw_layers(D, tt)

SEGS = sorted(SEG, key=lambda s: s[0]); _plan = []
for i, (t0, t1, k, o) in enumerate(SEGS):
    o = dict(o); d = t1 - t0
    if k != "end": nm, ss = pick(d + 0.3); o["src"] = nm; o["ss"] = ss
    o["_dir"] = 1 if i % 2 == 0 else -1; _plan.append((t0, t1, k, o))
SEGS = _plan
for t0, t1, k, o in SEGS:
    if k == "clip" and o.get("low"): lower(o["low"], t0 + 1.5, min(4.2, t1 - t0 - 2.0))

def make_seg(i):
    t0, t1, kind, o = SEGS[i]; n = fr(t1) - fr(t0); d = n / FPS; out = f"{WORK}/seg_{i:03d}.mp4"
    if os.path.exists(out) and os.path.getsize(out) > 1000: return out
    enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]
    if kind == "end":
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [out], stdin=subprocess.PIPE)
        bgc = Image.new("RGBA", (W, H), (8, 16, 20, 255))
        for k in range(n):
            fg = draw_card("end", k / FPS, t0, o); f_ = bgc.copy(); f_.alpha_composite(fg); p.stdin.write(f_.tobytes())
        p.stdin.close(); p.wait(); return out
    di = 1 if o["_dir"] > 0 else -1
    pan = f"scale=2150:1210:flags=lanczos,crop={W}:{H}:x='(in_w-out_w)*{'t' if di > 0 else f'({d:.3f}-t)'}/{d:.3f}':y='(in_h-out_h)*0.5'"
    tealg = "gblur=sigma=%d,eq=brightness=%.2f:saturation=0.65:contrast=1.05,colorbalance=rs=-0.12:gs=0.03:bs=0.14:rm=-0.08:bm=0.08"
    inputs = (["-stream_loop", "-1"] if o["ss"] + d > dur_of(o["src"]) - 0.2 else []) + ["-ss", f"{o['ss']:.3f}", "-i", SRCS[o["src"]]]
    if kind == "clip":
        x0 = 60 if o["_dir"] > 0 else W - 60 - WW
        win = f"scale=1530:861:flags=lanczos,crop={WW}:{WH}:x='(in_w-out_w)*(0.25+0.5*t/{d:.3f})':y='(in_h-out_h)*0.55',eq=contrast=1.08:saturation=0.88,colorbalance=bs=0.05:rs=-0.03"
        fc = f"[0:v]fps={FPS},split=2[a][b];[a]{pan},setsar=1,{tealg % (22, -0.32)}[bg];[b]{win}[w];[bg][w]overlay={x0}:200,format=yuv420p[base];[base][1:v]overlay=0:0:format=auto,format=yuv420p[v]"
    else:
        fc = f"[0:v]fps={FPS},{pan},setsar=1,{tealg % (16, -0.20)},format=yuv420p[base];[base][1:v]overlay=0:0:format=auto,format=yuv420p[v]"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y"] + inputs + ["-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-frames:v", str(n),
                          "-filter_complex", fc, "-map", "[v]", "-an"] + enc + [out], stdin=subprocess.PIPE)
    for k in range(n):
        tt = t0 + k / FPS
        if kind == "clip": D = Draw(k / FPS); draw_clip_overlay(D, k / FPS, t0, o, tt); p.stdin.write(D.im.tobytes())
        else: p.stdin.write(draw_card(kind, k / FPS, t0, o).tobytes())
    p.stdin.close(); p.wait(); return out

def check():
    prev = 0.0; bad = []
    for t0, t1, k, o in SEGS:
        if abs(t0 - prev) > 0.02 or t1 <= t0: bad.append((round(prev, 2), round(t0, 2), k))
        prev = t1
    print("segmentos", len(SEGS), "fim", round(prev, 2), "problemas", bad); return not bad

def build_video():
    with ThreadPoolExecutor(3) as ex: outs = list(ex.map(make_seg, range(len(SEGS))))
    with open(f"{WORK}/list.txt", "w") as f:
        for o_ in outs: f.write(f"file '{o_}'\n")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/list.txt", "-c", "copy", f"{WORK}/video_all.mp4"], check=True); print("vídeo ok")

def pad(dur, freqs, seed=0):
    t = t_axis(dur); out = np.zeros_like(t); rng = np.random.default_rng(seed)
    for f in freqs:
        for dt in (-0.003, 0.0, 0.0035):
            out += np.sin(2 * np.pi * f * (1 + dt) * t + rng.uniform(0, 6.28)) / (len(freqs) * 3)
    env = np.minimum(t / 2.0, 1) * np.minimum((dur - t) / 2.0, 1)
    return lp(out, 900) * env * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * t))

def build_audio():
    N = int(TOTAL * SR) + SR; V = np.zeros(N); v = load_wav_mono(VOICE); V[:len(v)] = v[:N]; V *= 10 ** (-3 / 20); env = voice_env(V)
    chords = [[73.42, 110.0, 146.83, 174.61], [65.41, 98.0, 130.81, 155.56], [58.27, 87.31, 116.54, 146.83], [65.41, 98.0, 130.81, 164.81]]
    music = np.zeros(N); t = 0.0; k = 0
    while t < TOTAL: place(music, pad(10.0, chords[k % 4], seed=k + 7), t); t += 9.0; k += 1
    vr = float(np.sqrt(np.mean(V[np.abs(V) > 0.01] ** 2))); mr = float(np.sqrt(np.mean(music ** 2)))
    music = music / (mr + 1e-9) * vr * 0.06; music = duck(music, env, 0.45, atk=0.15, rel=0.6)
    music[int((TOTAL - 4) * SR):int(TOTAL * SR)] *= np.linspace(1, 0, int(4 * SR)); music[int(TOTAL * SR):] = 0
    for t0_, t1_, k_, o_ in SEGS:
        if t0_ > 1: place(music, whoosh(0.5) * vr * 0.09, t0_ - 0.15) if k_ != "clip" else place(music, tick() * vr * 0.12, t0_)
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
