"""GTA 6 no PC (6 Estrelas): montagem dinâmica. Voz = gravação do usuário com o trecho 113–187 s (CNET/'hora certa', Sony) removido."""
import sys, os, subprocess, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine_pc import *
import engine_pc as E

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = "/tmp/6e3/voz_pc.wav"
WORK = "/tmp/6e3/work_pc"; os.makedirs(WORK, exist_ok=True)
OUT = "/tmp/6e3/out/video_pc.mp4"
MODE = sys.argv[1] if len(sys.argv) > 1 else "all"
load_tr(f"{HERE}/transcricao.txt")
VOICE_END = 522.12; END_SCREEN = 20.0; TOTAL = VOICE_END + END_SCREEN
BAD = {"n_supercarro_roxo", "n_lancha_mansoes", "n_furacao_rodovia", "n_metro_noite", "m_drift_centro", "m_heli_dia", "m_praia_guardasois", "m_cupe_porsol", "r_trilha_floresta"}
POOL = [n for n in sorted(SRCS) if n not in BAD and n not in set(os.environ.get("PC_EXCL", "").split(","))]
# ordem intercalada dia/noite/cenários para variar
random_order = ["n_heli_arranha", "m_skyline_noite", "r_ponte_keys", "n_lambo_noite", "m_ocean_neon", "r_estrada_lake", "n_rodovia_roxo", "r_aerobarco_pantano",
                "m_centro_arranha", "n_supercarro_roxo", "r_tempestade_praia", "n_ponte_estaiada", "m_neon_rosa", "r_incendio_estrada", "n_biplano", "m_orla_chuva",
                "r_jetski_keys", "n_noite_neon", "r_pier_amanhecer", "n_rodovia_baia", "r_passarela_pantano", "n_por_sol_rodovia", "r_marina_noite", "n_tunel_noite",
                "m_rodovia_skyline", "n_lancha_mansoes", "r_mansoes_canal", "n_furacao_rodovia", "r_pantano_agua", "n_metro_noite", "n_ponte_starfish"]
POOL = [n for n in random_order if n in POOL] + [n for n in POOL if n not in random_order]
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

# ---------------------------------------------------------------- roteiro de cenas
def card(t0, t1, kind, **o): X(t0, t1, kind, **o)
T = {}
T["quando"] = A("a pergunta continua"); T["naoanun"] = A("A Rockstar não anunciou"); T["nasc"] = A("E é aí que nascem"); T["neste"] = A("Neste vídeo eu quero")
T["basico"] = A("Começando pelo básico"); T["lanc"] = A("GTA 6 foi lançado"); T["emPC"] = A("Em PC, até o último"); T["repare"] = A("Repare no cuidado")
T["aviso"] = A("E um aviso prático"); T["decl"] = A("Agora, o que existe"); T["pres"] = A("O presidente da Take"); T["atenc"] = A("Atenção, as transcrições")
T["ele"] = A("Ele também respondeu"); T["numero"] = A("E tem outro número"); T["reun"] = A("E em uma reunião com investidores"); T["junte"] = A("Se você juntar essas peças")
T["insc"] = A("Se esse tipo de vídeo"); T["hist"] = A("Agora o histórico"); T["rdr"] = A("Red Dead Redemption 2 saiu"); T["detalhe"] = A("E aqui está o detalhe")
T["antes"] = A("Antes disso, a comunidade"); T["isso"] = A("Isso importa para a nossa"); T["outro"] = A("Outro detalhe"); T["gtav"] = A("Agora GTA V")
T["veic"] = A("Veículos que fizeram"); T["repa"] = A("Reparou"); T["perg"] = A("Agora, a pergunta que todo mundo"); T["hw"] = A("Console tem hardware")
T["verbo"] = A("Mas repare no verbo"); T["logica"] = A("Existe também a lógica"); T["pot"] = A("e o potencial comercial"); T["alguns"] = A("Alguns veículos chegaram")
T["oposto"] = A("E ao lado oposto"); T["datas"] = A("Chegamos ao ponto das datas"); T["naoloc"] = A("Eu não consegui localizar"); T["outrolado"] = A("Do outro lado")
T["veja"] = A("Veja a diferença"); T["honesta"] = A("Então, a resposta honesta"); T["recap"] = A("Vamos recapitular"); T["obs"] = A("E uma observação")
T["ouvir"] = A("Agora, eu quero ouvir"); T["gosta"] = A("Se você gosta de conteúdo")

FILL(0.0, T["nasc"], 3.6)
tag("SEM DATA", A("Nem data"), T["nasc"], 0); tag("SEM REQUISITOS", A("nem requisitos"), T["nasc"], 1); tag("SEM PREÇO", A("nem preço"), T["nasc"], 2); tag("SEM LOJA", A("nem loja"), T["nasc"], 3, RED)
punch("E O PC?", T["quando"] + 0.5, T["quando"] + 3.2, GOLD, 540)
card(T["nasc"], T["neste"], "manchetes")
card(T["neste"], T["basico"], "promessa")
card(T["basico"], T["emPC"], "lancamento", bg=None)
card(T["emPC"], T["repare"], "pc_sem")
card(T["repare"], T["aviso"], "ausencia")
card(T["aviso"], T["decl"], "alerta")
card(T["decl"], T["pres"], "clipsonly") if False else None
FILL(T["decl"], T["pres"], 3.6)
card(T["pres"], T["atenc"], "zelnick")
card(T["atenc"], T["ele"], "consistente")
card(T["ele"], T["numero"], "sony")
card(T["numero"], T["reun"], "pc45")
card(T["reun"], T["junte"], "setembro")
card(T["junte"], T["insc"], "quadro")
FILL(T["insc"], T["rdr"], 3.8)
card(T["rdr"], T["detalhe"], "tl1")
card(T["detalhe"], T["antes"], "tl2")
FILL(T["antes"], T["isso"], 3.6)
tag("VAZAMENTOS", A("houve vazamentos"), T["isso"], 0, RED); tag("CLASSIFICAÇÕES ETÁRIAS", A("classificações etárias"), T["isso"], 1, GOLD); tag("ANÚNCIO EM CIMA DA HORA", A("quase em cima da hora"), T["isso"], 2, RED)
card(T["isso"], T["outro"], "estilo")
card(T["outro"], T["gtav"], "lojas")
card(T["gtav"], T["veic"], "gtav")
card(T["veic"], T["repa"], "meses")
card(T["repa"], T["perg"], "padrao")
card(T["perg"], T["hw"], "semfonte")
card(T["hw"], T["verbo"], "hw")
FILL(T["verbo"], T["logica"], 3.8)
punch("COSTUMA ≠ FOI ISSO", T["verbo"] + 1.0, T["verbo"] + 5.0, GOLD, 540); punch("NINGUÉM DE FORA SABE", A("Ninguém de fora sabe"), A("Ninguém de fora sabe") + 2.6, RED, 540)
card(T["logica"], T["pot"], "logica")
card(T["pot"], T["alguns"], "incentivo")
card(T["alguns"], T["oposto"], "interp")
card(T["oposto"], T["datas"], "opostas")
card(T["datas"], T["naoloc"], "gamesbeat")
card(T["naoloc"], T["outrolado"], "naoachei")
card(T["outrolado"], T["veja"], "projecao")
card(T["veja"], T["honesta"], "difer")
card(T["honesta"], T["recap"], "naosesabe")
card(T["recap"], T["obs"], "resumo")
FILL(T["obs"], T["ouvir"], 3.8)
punch("É UM PADRÃO · NÃO É PROMESSA", A("Isso não é promessa"), A("Isso não é promessa") + 3.0, GOLD, 540)
card(T["ouvir"], T["gosta"], "pergunta")
FILL(T["gosta"], VOICE_END, 3.6)
X(VOICE_END, TOTAL, "end")

# camadas globais
lower("Imagens ilustrativas do jogo · acervo do curso", 0.4, 4.4)
chapter("01", "A SITUAÇÃO ATUAL", T["basico"] + 0.2); chapter("02", "O QUE A TAKE-TWO DISSE", T["decl"] + 0.3); chapter("03", "O HISTÓRICO DA ROCKSTAR", T["hist"] + 0.2)
chapter("04", "POR QUE O PC DEMORA?", T["perg"] + 0.5); chapter("05", "O POTENCIAL COMERCIAL", T["pot"] + 0.3); chapter("06", "RUMOR × ESPECULAÇÃO", T["datas"] + 0.2)
lower("Inscreva-se no canal · 6 Estrelas", T["insc"] + 1.2, 4.0)
lower("REPORTADO · imprensa da época · PC Gamer", T["antes"] + 0.8, 5.0)
lower("Imagens ilustrativas do jogo · acervo do curso", 330.0, 4.0)

# ---------------------------------------------------------------- cartões
def draw_card(kind, t, t0, o):
    D = Draw(t); d = D.d
    R = lambda ph, occ=0: max(0.25, at(ph, occ) - t0 - 0.1)
    if kind == "manchetes":
        D.head("AS MANCHETES")
        for i, (tx, ph, st, c) in enumerate([("GTA 6 NO PC EM 2027", "GTA 6 no PC em 2027", "RUMOR", RED), ("GTA 6 SÓ EM 2028", "GTA 6 só em 2028", "ESPECULAÇÃO", RED)]):
            y = 330 + i * 230; dl = R(ph); D.panel(260, y - 80, 1660, y + 80, dl, GOLD); D.line(tx, y, dl, WHITE, 92, x=330, anchor="lm")
            D.stamp(st, 1440, y, R("Algumas são rumor") + (0.4 if i else 0), c, 56)
        D.line("QUASE NENHUMA É FATO", 840, R("quase nenhum"), GOLD, 96)
    elif kind == "promessa":
        D.head("NESTE VÍDEO")
        D.stack([("O QUE A ROCKSTAR E A TAKE-TWO REALMENTE DISSERAM", R("realmente disseram")), ("O QUE O HISTÓRICO DA EMPRESA MOSTRA", R("histórico da empresa")),
                 ("A LÓGICA DE MERCADO", R("lógica de mercado")), ("O QUE NINGUÉM DE FORA CONSEGUE SABER", R("ninguém de fora"))], 330, 125, 50)
        D.chip("FICA ATÉ O FINAL · UM DETALHE SOBRE O ÚLTIMO JOGO NO PC", W / 2, 900, R("Fica até o final"), GOLD, 40)
    elif kind == "lancamento":
        D.head("GTA VI NOS CONSOLES")
        D.counter(19, 0.4, 0.9, 380, 200, GOLD, "{:.0f}/11/2026")
        D.chip("PLAYSTATION 5", W / 2 - 330, 600, R("Playstation"), WHITE, 56); D.chip("XBOX SERIES X|S", W / 2 + 300, 600, R("Xbox Series"), WHITE, 56)
        D.label("CONFIRMADO", W / 2, 780, R("Isso é confirmado"))
    elif kind == "pc_sem":
        D.head("E NO PC?")
        D.panel(120, 260, 760, 800, 0.3, RED); D.line("PC", 520, 0.5, WHITE, 300, x=440)
        al = D.e(R("Em PC") + 0.6); D.d.text((600, 470), "?", font=F(300), fill=D.col(RED, al), anchor="mm")
        D.stack([("NENHUMA DATA", R("Nenhuma data")), ("NENHUMA PÁGINA DE LOJA", R("página de loja")), ("NENHUM REQUISITO DIVULGADO", R("requisito divulgado"))], 360, 140, 50, 880, 940, RED)
        D.label("CONFIRMADO", W / 2 + 400, 900, R("Isso também é confirmado"), "ausência de anúncio")
    elif kind == "ausencia":
        D.head("O CUIDADO COM A FRASE")
        D.panel(130, 300, 880, 560, 0.4, GOLD); D.line("SEM ANÚNCIO", 430, 0.5, WHITE, 90, x=505)
        D.line("≠", 430, R("não existe versão"), RED, 220, x=W / 2)
        D.panel(1040, 300, 1790, 560, R("não existe versão"), GOLD); D.line("SEM VERSÃO", 400, R("não existe versão"), WHITE, 76, x=1415); D.line("EM DESENVOLVIMENTO", 480, R("não existe versão"), WHITE, 56, x=1415)
        D.line("AUSÊNCIA DE ANÚNCIO É SÓ AUSÊNCIA DE ANÚNCIO", 740, R("ausência de anúncio não é prova"), GOLD, 70)
        D.label("ANÁLISE", W / 2, 900, R("ausência de anúncio não é prova"))
    elif kind == "alerta":
        D.head("AVISO PRÁTICO")
        D.stamp("ALERTA", W / 2, 330, 0.4, RED, 120)
        D.line("OFERTAS DE CHAVES E PRÉ-VENDAS DE GTA 6 PARA PC", 560, R("Reportagens têm alertado"), WHITE, 62)
        D.line("NÃO SÃO DA ROCKSTAR", 700, R("Elas não são"), GOLD, 110)
        D.label("REPORTADO", W / 2, 880, R("Reportagens têm alertado"), "reportagens")
    elif kind == "zelnick":
        D.head("STRAUSS ZELNICK")
        D.line("CEO DA TAKE-TWO · ENTREVISTA À BLOOMBERG, ANTES DO LANÇAMENTO", 215, 0.4, GREY, 38)
        D.stack([("A ROCKSTAR SEMPRE COMEÇA PELO CONSOLE", R("sempre começa pelo console")), ("NUM LANÇAMENTO ASSIM, VOCÊ É JULGADO POR SERVIR BEM O PÚBLICO PRINCIPAL", R("você é julgado")),
                 ("O PÚBLICO PRINCIPAL = O “NÚCLEO”", R("núcleo"))], 380, 150, 46)
        D.label("REPORTADO", W / 2, 880, R("segundo as reportagens"), "paráfrase das reportagens")
    elif kind == "consistente":
        D.head("TRANSCRIÇÕES DIVERGEM")
        D.line("OS VEÍCULOS DIVERGEM EM UMA DAS FRASES", 340, 0.4, WHITE, 68)
        D.line("FICO SÓ COM O QUE É CONSISTENTE", 500, R("me limito"), GOLD, 80)
        D.chip("CONSOLE PRIMEIRO", W / 2 - 330, 700, R("sempre começa pelo console"), WHITE, 56); D.chip("CONSOLE = PÚBLICO PRINCIPAL", W / 2 + 330, 700, R("público principal"), WHITE, 56)
        D.label("REPORTADO", W / 2, 880, R("me limito"))
    elif kind == "sony":
        D.head("EXCLUSIVIDADE POR ACORDO?")
        D.line("EXCLUSIVIDADE TEMPORÁRIA DE CONSOLE POR ACORDO DE MARKETING COM A SONY?", 300, 0.4, WHITE, 52)
        al = D.e(R("ele disse que não")); D.d.text((W / 2, 560), "NÃO", font=F(300 + int(40 * (1 - al))), fill=D.col(RED, al), anchor="mm")
        D.line("“HISTORICAMENTE, A ROCKSTAR VAI PRIMEIRO PARA O CONSOLE”", 800, R("historicamente"), GOLD, 54)
        D.label("REPORTADO", W / 2, 930, R("Segundo as reportagens"), "segundo as reportagens")
    elif kind == "pc45":
        D.head("O PESO DO PC")
        D.counter(45, 0.3, 1.2, 420, 300, GOLD, "{:.0f}–", x=W / 2 - 260); D.counter(50, 0.3, 1.2, 420, 300, GOLD, "{:.0f}%", x=W / 2 + 250)
        D.line("DAS VENDAS DE UM TÍTULO GRANDE", 640, R("título grande"), WHITE, 72)
        D.chip("EM GERAL · NÃO É PROJEÇÃO PARA GTA 6", W / 2, 780, R("Não é uma projeção"), RED, 46)
        D.label("REPORTADO", W / 2, 900, R("Segundo o PC Gamer"), "PC Gamer")
    elif kind == "setembro":
        D.head("REUNIÃO COM INVESTIDORES · SETEMBRO")
        D.panel(200, 300, 1720, 640, 0.4, GOLD); D.line("“LANÇAR, COM O TEMPO,", 430, R("lançar com o tempo"), WHITE, 84); D.line("NAS PLATAFORMAS COM PÚBLICO SIGNIFICATIVO”", 540, R("público significativo"), WHITE, 70)
        D.line("estratégia geral da empresa · não é anúncio de PC para GTA 6", 760, R("público significativo") + 0.5, GREY, 44)
        D.label("REPORTADO", W / 2, 900, R("segundo os resumos"), "resumos")
    elif kind == "quadro":
        D.head("JUNTANDO AS PEÇAS")
        for i, (tx, x, dl, c) in enumerate([("CONSOLE\nPRIMEIRO", 330, R("Console primeiro"), WHITE), ("PC\nDEPOIS", 960, R("PC depois"), WHITE), ("SEM\nDATA", 1590, R("sem data"), RED)]):
            D.panel(x - 270, 300, x + 270, 640, dl, c if c == RED else GOLD)
            for j, ln in enumerate(tx.split("\n")): D.line(ln, 420 + j * 110, dl, c, 96, x=x)
        D.arrow(610, 690, 470, R("PC depois"), 0.4); D.arrow(1240, 1320, 470, R("sem data"), 0.4)
        D.line("NINGUÉM DA ROCKSTAR DISSE “O PC VEM EM TAL DATA”", 780, R("Ninguém da Rockstar"), GOLD, 62)
        D.label("ANÁLISE", W / 2, 910, R("interpretação das falas"), "interpretação das falas")
    elif kind in ("tl1", "tl2"):
        D.head("RED DEAD REDEMPTION 2")
        D.d.line([220, 560, 1700, 560], fill=D.col(GREY, D.e(0.3)), width=6)
        pts = [("26/10/2018", "CONSOLE\nPS4 · XBOX ONE", 260, R("26 de outubro") if kind == "tl1" else 0.3, WHITE), ("05/11/2019", "PC", 1660, R("5 de novembro") if kind == "tl1" else 0.3, GOLD)]
        if kind == "tl2": pts.insert(1, ("04/10/2019", "ANÚNCIO\nDO PC", 1480, R("4 de outubro"), RED))
        for dt, lb, x, dl, c in pts:
            al = D.e(dl); D.d.ellipse([x - 20, 540, x + 20, 580], fill=D.col(c, al)); D.d.text((x, 480), dt, font=F(52), fill=D.col(c, al), anchor="mm")
            for j, ln in enumerate(lb.split("\n")): D.d.text((x, 640 + j * 58), ln, font=F(46 if j == 0 else 36), fill=D.col(WHITE if j == 0 else GREY, al), anchor="mm")
        if kind == "tl1":
            D.line("UM POUCO MAIS DE 1 ANO DEPOIS", 840, R("um pouco mais de um ano"), GOLD, 80); D.label("CONFIRMADO", W / 2, 960, 0.5, "datas de lançamento")
        else:
            D.d.rectangle([1480, 300, 1660, 306], fill=D.col(RED, D.e(R("Um mês"))))
            D.line("1 MÊS", 330, R("Um mês antes"), RED, 150, x=1570); D.line("DO ANÚNCIO AO LANÇAMENTO", 840, R("antes do lançamento"), WHITE, 66)
            D.label("REPORTADO", W / 2, 960, 0.5, "PC Gamer")
    elif kind == "estilo":
        D.head("O QUE ISSO MOSTRA")
        D.stack([("A FALTA DE ANÚNCIO DUROU PRATICAMENTE ATÉ O FIM", R("a falta de anúncio")), ("AUSÊNCIA DE NOTÍCIA NÃO ERA SINAL DE QUE O PC NÃO VIRIA", R("ausência de notícia")),
                 ("ERA SÓ O ESTILO DE COMUNICAÇÃO DA EMPRESA", R("estilo de comunicação"))], 360, 150, 46)
        D.label("ANÁLISE", W / 2, 880, R("ausência de notícia"), "interpretação")
    elif kind == "lojas":
        D.head("RDR2 NO PC")
        D.panel(200, 300, 940, 700, 0.4, GOLD); D.line("ROCKSTAR GAMES", 420, R("Rockstar Games Launcher"), WHITE, 70, x=570); D.line("LAUNCHER", 510, R("Rockstar Games Launcher"), WHITE, 70, x=570); D.line("+ OUTRAS LOJAS", 610, R("outras lojas"), GREY, 54, x=570)
        D.panel(980, 300, 1720, 700, R("Steam veio depois"), GOLD); D.line("STEAM", 470, R("Steam veio depois"), WHITE, 110, x=1350); D.line("DEPOIS · DEZEMBRO", 600, R("em dezembro"), GOLD, 56, x=1350)
        D.label("REPORTADO", W / 2, 860, 0.6, "resumos")
    elif kind == "gtav":
        D.head("GTA V")
        D.d.line([220, 560, 1700, 560], fill=D.col(GREY, D.e(0.3)), width=6)
        for dt, lb, x, dl in [("SET/2013", "GERAÇÃO ANTERIOR", 300, R("setembro de 2013")), ("NOV/2014", "GERAÇÃO SEGUINTE", 960, R("novembro de 2014")), ("ABR/2015", "PC", 1620, R("abril de 2015"))]:
            al = D.e(dl); D.d.ellipse([x - 20, 540, x + 20, 580], fill=D.col(GOLD, al)); D.d.text((x, 480), dt, font=F(56), fill=D.col(GOLD, al), anchor="mm"); D.d.text((x, 640), lb, font=F(40), fill=D.col(WHITE, al), anchor="mm")
        D.stamp("NÃO VERIFICADO", W / 2, 800, R("não consegui conferir"), RED, 80)
        D.line("CONFIRA NA FONTE OFICIAL ANTES DE USAR", 940, R("Confira na fonte"), GREY, 46)
    elif kind == "meses":
        D.head("QUANTO ESPEROU O PC?")
        for i, (nm, v, dl) in enumerate([("GTA V", 19, R("19 meses")), ("RED DEAD 2", 13, R("13 para"))]):
            y = 380 + i * 200; al = D.e(dl); D.d.text((200, y), nm, font=F(60), fill=D.col(WHITE, al), anchor="lm"); D.bar(560, y, 1000, v / 19, dl, 1.2); D.counter(v, dl, 1.2, y, 70, GOLD, "~{:.0f} meses", x=1680)
        D.line("DEPENDE DE COMO SE CONTA", 800, R("dependendo"), GREY, 54); D.label("REPORTADO", W / 2, 920, R("Veículos"), "contas de veículos")
    elif kind == "padrao":
        D.head("DOIS JOGOS · DOIS PADRÕES")
        D.stack([("CONSOLE PRIMEIRO", R("Console primeiro")), ("PC MAIS DE UM ANO DEPOIS", R("mais de um ano"))], 330, 130, 62)
        D.label("CONFIRMADO", W / 2 - 480, 660, R("fato histórico"), "fato histórico")
        D.line("PROJETAR EM GTA 6", 780, R("projetar isso"), WHITE, 70); D.stamp("É UMA APOSTA", W / 2, 910, R("uma aposta"), RED, 84)
    elif kind == "semfonte":
        D.head("POR QUE DEMORA?")
        D.stamp("SEM EXPLICAÇÃO OFICIAL", W / 2, 400, R("Não existe explicação"), RED, 100); D.line("DETALHADA DA ROCKSTAR SOBRE OS MOTIVOS TÉCNICOS", 580, R("Não existe explicação") + 0.5, WHITE, 60)
        D.line("O QUE VEM A SEGUIR É ANÁLISE GERAL", 760, R("análise geral"), GOLD, 72); D.label("ANÁLISE", W / 2, 900, R("análise geral"), "não é informação sobre GTA 6")
    elif kind == "hw":
        D.head("HARDWARE")
        D.panel(130, 280, 910, 820, 0.4, GOLD); D.line("CONSOLE", 350, 0.5, GOLD, 76, x=520)
        for i, tx in enumerate(["HARDWARE FIXO", "MESMA MÁQUINA PARA TODOS", "OTIMIZAÇÃO FEITA PARA ELA"]): D.line(tx, 490 + i * 110, R("hardware fixo") + i * 2.0, WHITE, 46, x=520)
        D.panel(1010, 280, 1790, 820, R("PC é o contrário"), GOLD); D.line("PC", 350, R("PC é o contrário"), GOLD, 76, x=1400)
        for i, tx in enumerate(["MILHARES DE COMBINAÇÕES", "PROCESSADOR · PLACA DE VÍDEO · MEMÓRIA", "MAIS TEMPO DE TESTE E AJUSTE"]): D.line(tx, 490 + i * 110, R("milhares de combinações") + i * 2.4, WHITE, 40, x=1400)
        D.label("ANÁLISE", W / 2, 920, R("costuma exigir"), "geral · não é sobre GTA 6")
    elif kind == "logica":
        D.head("A LÓGICA COMERCIAL")
        for i, (tx, ph) in enumerate([("SERVIR PRIMEIRO O PÚBLICO PRINCIPAL", "Servi primeiro"), ("CONCENTRAR A ATENÇÃO EM UMA PLATAFORMA", "Concentrar a atenção"), ("SÓ DEPOIS AMPLIAR", "só depois ampliar")]):
            D.panel(210, 310 + i * 170, 1710, 430 + i * 170, R(ph), GOLD); D.line(f"{i + 1} · {tx}", 370 + i * 170, R(ph), WHITE, 56, x=260, anchor="lm")
        D.label("ANÁLISE", W / 2, 880, R("explicação plausível"), "explicação plausível, não confirmação")
    elif kind == "incentivo":
        D.head("O INCENTIVO")
        D.stack([("UM SEGUNDO LANÇAMENTO", R("segundo lançamento")), ("COM UMA NOVA ONDA DE ATENÇÃO", R("nova onda")), ("PARA QUEM AINDA NÃO COMPROU", R("ainda não comprou"))], 340, 140, 56)
        D.chip("REFERÊNCIA: 45–50% DAS VENDAS (EM GERAL)", W / 2, 820, R("parcela tão grande"), GOLD, 44); D.label("ANÁLISE", W / 2, 930, R("incentivo claro"))
    elif kind == "interp":
        D.head("“SEGUNDO DIA DE PAGAMENTO”")
        D.line("COMO ALGUNS VEÍCULOS DESCREVERAM O PC", 400, 0.4, WHITE, 64); D.stamp("INTERPRETAÇÃO", W / 2, 620, R("É uma interpretação"), HIP, 100)
        D.line("NÃO É FALA DA ROCKSTAR", 820, R("não é fala"), GOLD, 80); D.label("REPORTADO", W / 2, 940, 0.6, "veículos")
    elif kind == "opostas":
        D.head("E O LADO OPOSTO")
        for i, (tx, ph) in enumerate([("MANTER A ATENÇÃO NO CONSOLE POR MAIS TEMPO", "manter a atenção"), ("LANÇAR PRIMEIRO O MODO ONLINE", "modo online"), ("TER OUTROS PLANOS", "outros planos")]):
            D.panel(210, 290 + i * 150, 1710, 400 + i * 150, R(ph), RED); D.line(f"? · {tx}", 345 + i * 150, R(ph), WHITE, 52, x=260, anchor="lm")
        D.label("ESPECULAÇÃO", W / 2, 800, R("pode ter outros planos"), "possibilidades, não informação"); D.line("EU NÃO SEI. E DESCONFIO DE QUEM SABE.", 930, R("Eu não sei"), GOLD, 66)
    elif kind == "gamesbeat":
        D.head("O RUMOR MAIS COMENTADO")
        D.line("GAMESBEAT · OUTUBRO", 280, 0.4, GREY, 56); D.line("4 FONTES ANÔNIMAS DA INDÚSTRIA", 400, R("quatro fontes"), WHITE, 68)
        D.line("PC NO 1º TRIMESTRE DE 2027", 560, R("primeiro trimestre"), GOLD, 100); D.stamp("RUMOR", W / 2, 780, R("primeiro trimestre") + 0.8, RED, 120)
    elif kind == "naoachei":
        D.head("E A FONTE ORIGINAL?")
        D.stack([("MATÉRIA ORIGINAL: NÃO LOCALIZADA", R("Eu não consegui localizar")), ("OS VEÍCULOS CITAM DE FORMA SECUNDÁRIA", R("citam o games beat")), ("ROCKSTAR E TAKE-TWO NÃO CONFIRMARAM", R("não confirmaram"))], 340, 150, 50, c=RED)
        D.label("RUMOR", W / 2, 880, R("eu trato como rumor"))
    elif kind == "projecao":
        D.head("DO OUTRO LADO")
        D.line("A CONTA PELO HISTÓRICO", 330, 0.4, WHITE, 70); D.line("FINAL DE 2027 · 2028", 500, R("final de 2027"), GOLD, 130)
        D.line("ESTIMATIVA BASEADA EM PADRÃO · NÃO É INFORMAÇÃO", 700, R("estimativa baseada"), WHITE, 56); D.label("ESPECULAÇÃO", W / 2, 860, R("estimativa baseada"))
    elif kind == "difer":
        D.head("QUAL A DIFERENÇA?")
        D.panel(130, 280, 910, 680, 0.4, RED); D.line("RUMOR", 360, 0.5, RED, 84, x=520); D.line("com fontes anônimas", 480, R("rumor com fontes"), WHITE, 54, x=520)
        D.panel(1010, 280, 1790, 680, R("A outra"), HIP); D.line("PROJEÇÃO", 360, R("A outra"), HIP, 84, x=1400); D.line("a partir do passado", 480, R("projeção a partir"), WHITE, 54, x=1400)
        D.stamp("NENHUMA É ANÚNCIO", W / 2, 840, R("Nenhuma é anúncio"), RED, 90)
    elif kind == "naosesabe":
        al = D.e(R("Não se sabe") - 0.2); D.d.text((W / 2, 440), "NÃO SE SABE", font=F(260 + int(30 * (1 - al))), fill=D.col(WHITE, al), anchor="mm")
        D.d.rectangle([W / 2 - 380 * al, 580, W / 2 + 380 * al, 590], fill=D.col(GOLD, al))
        D.line("QUEM DÁ DATA COM CERTEZA", 720, R("vendendo certeza") - 1.2, GREY, 62); D.line("VENDE UMA CERTEZA QUE NÃO EXISTE", 810, R("vendendo certeza"), GOLD, 72)
    elif kind == "resumo":
        D.head("O QUE ESTÁ DE PÉ")
        cols = [("CONFIRMADO", CON, R("Confirmado"), ["Saiu para PS5 e Xbox Series em 19/11", "Sem anúncio oficial de PC"]),
                ("REPORTADO", GOLD, R("Reportado"), ["O que Zelnick disse", "Peso do PC nas vendas", "Sem exclusividade por acordo com a Sony", "Espera de GTA V e RDR2"]),
                ("RUMOR · ESPECULAÇÃO", RED, R("Rumor e especulação"), ["1º tri de 2027", "Final de 2027", "2028"])]
        for i, (nm, c, dl, its) in enumerate(cols):
            x0 = 100 + i * 600; D.panel(x0, 270, x0 + 570, 860, dl, c); D.d.text((x0 + 285, 335), nm, font=F(48), fill=D.col(c, D.e(dl)), anchor="mm")
            for j, it in enumerate(its):
                al = D.e(dl + 0.5 + j * 0.9)
                for q, ln in enumerate(wrapt(d, it, F(38), 510)): D.d.text((x0 + 28, 430 + j * 105 + q * 44), ln, font=F(38), fill=D.col(WHITE, al), anchor="lm")
    elif kind == "pergunta":
        D.head("E VOCÊ?")
        D.line("ESPERARIA PELA VERSÃO DE PC", 330, R("esperaria"), WHITE, 76); D.line("OU JOGARIA AGORA NO CONSOLE?", 430, R("jogaria agora"), GOLD, 76)
        D.chip("QUAL SERIA O SEU LIMITE DE ESPERA?", W / 2, 640, R("limite de espera"), WHITE, 56); D.line("RESPONDA NOS COMENTÁRIOS", 840, R("Escreve nos comentários"), GOLD, 84)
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
    base = f"[0:v]fps={FPS},{pan},setsar=1" + (",gblur=sigma=6,eq=brightness=-0.12:saturation=1.0" if is_card else ",eq=contrast=1.04:saturation=1.02") + ",vignette=PI/6"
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
            fg = draw_card(kind, k / FPS, t0, o); sh = Image.new("RGBA", (W, H), (0, 0, 0, 70)); sh.alpha_composite(fg); p.stdin.write(sh.tobytes())
    p.stdin.close(); p.wait(); return out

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
