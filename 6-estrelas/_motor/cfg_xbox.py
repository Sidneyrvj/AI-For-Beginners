from ref_short import *
R = "/tmp/6e3/rad"
c = lambda n: f"{R}/{n}"
cards = {
 "cadeia": dict(kind="rows", stamp=("REPORTADO", GOLD), y0=640, step=210, rows=[("1 · CONQUISTA", "libera ao fim do capítulo 2", 0.0, False), ("2 · FEED DE ATIVIDADES", "aparece sozinha, em público", 0.7, False), ("3 · DENÚNCIAS", "feitas por outros jogadores", 3.2, False), ("4 · SUSPENSÃO", "~2 dias, segundo os relatos", 7.4, True)]),
 "xbox": dict(kind="rows", stamp=("CONFIRMADO · XBOX SUPPORT 14/12", GOLD), y0=700, step=200, rows=[("Suspensões por engano", None, 2.2, True), ("Correção emitida", None, 6.8, True), ("Remoção das punições iniciada", None, 8.6, True)], foot=("Declaração do Xbox Support, via reportagens", 9.0), fy=1330),
 "nao": dict(kind="rows", stamp=("NÃO INFORMADO", RED), y0=700, step=200, rows=[("Quantas contas foram atingidas", None, 0.8, False), ("Quando a reversão termina", None, 3.3, False), ("Se havia IA envolvida", None, 5.6, False)], foot=("A declaração trata só deste caso", 6.8), fy=1300),
}
cfg = dict(
 work="/tmp/6e3/work_xbox_r", out="/tmp/6e3/out/short_xbox_r.mp4", dur=48.6,
 voice="/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340/187768b3-short_xbox_suspensoes_conquista_gta6.wav",
 segs=[(0.0, 2.9, "clip", c("r_marina_noite.mp4"), 6), (2.9, 5.0, "clip", c("r_pier_amanhecer.mp4"), 3), (5.0, 7.7, "clip", c("r_mansoes_canal.mp4"), 4), (7.7, 9.6, "clip", c("r_ponte_keys.mp4"), 5),
       (9.6, 19.4, "card", c("r_marina_noite.mp4"), 10, cards["cadeia"]), (19.4, 30.4, "card", c("r_aerobarco_pantano.mp4"), 4, cards["xbox"]), (30.4, 38.4, "card", c("r_pier_amanhecer.mp4"), 7, cards["nao"]),
       (38.4, 40.8, "clip", c("r_jetski_keys.mp4"), 2), (40.8, 44.0, "clip", c("r_estrada_lake.mp4"), 6), (44.0, 46.1, "clip", c("r_trilha_floresta.mp4"), 8), (46.1, 48.6, "clip", c("r_incendio_estrada.mp4"), 5)],
 hooks=[(0.0, 3.2, [("SUSPENSOS POR", WHITE, 120), ("UMA CONQUISTA", GOLD, 120)])],
 stamps=[(38.5, 41.3, "HISTÓRICO DE PUNIÇÕES", GOLD), (41.8, 45.0, "COMPARTILHAMENTO AUTOMÁTICO", GOLD)],
 arrows=[],
 caps=[
    (0.10, 5.30, "Jogadores de GTA 6 no Xbox foram suspensos por desbloquear uma conquista", ["suspensos", "conquista"]),
    (5.40, 6.90, "e a Microsoft admitiu o erro.", ["admitiu"]),
    (7.00, 9.60, "A conquista do capítulo 2 tem um palavrão no título", ["palavrão"]),
    (10.20, 12.40, "e aparece sozinha no feed de atividades.", ["feed"]),
    (12.80, 16.40, "Outros jogadores denunciavam o post, e o sistema suspendia a conta.", ["denunciavam", "suspendia"]),
    (17.00, 19.30, "Os relatos falam em dois dias sem chat,", ["dois", "dias"]),
    (19.50, 25.90, "No dia 14, o suporte do Xbox reconheceu que os próprios sistemas suspenderam contas por engano.", ["reconheceu", "engano."]),
    (26.40, 30.00, "A empresa diz que corrigiu o problema e começou a remover as punições.", ["corrigiu", "remover"]),
    (30.50, 33.60, "Ainda não se sabe quantas contas foram atingidas,", ["quantas"]),
    (33.70, 37.80, "nem quando a reversão termina. A Microsoft também não disse se havia IA envolvida.", ["quando", "IA"]),
    (38.50, 41.30, "Se você foi punido, veja o histórico de punições da sua conta.", ["histórico"]),
    (41.80, 45.00, "Para evitar, desligue o compartilhamento automático de conquistas.", ["desligue"]),
    (45.50, 48.10, "Sua conta foi suspensa? Conta nos comentários.", ["suspensa?"]),
 ])
if __name__ == "__main__": build(cfg)
