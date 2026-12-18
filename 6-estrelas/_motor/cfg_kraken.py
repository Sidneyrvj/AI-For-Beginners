from ref_short import *
R = "/tmp/6e3/rad"
K, P = f"{R}/k_kraken.mp4", f"{R}/k_polvo.mp4"
cards = {
 "cv": dict(kind="two", stamp=("REPORTADO · FONTES DIVERGEM", GOLD), two=(("CRIATURA?", 0.3), ("ESCULTURA?", 2.0)), foot=("Sem consenso entre os guias", 3.8)),
 "kodiak": dict(kind="rows", stamp=("UM GUIA APONTA", GOLD), rows=[("KODIAK QUEEN", "naufrágio real · Ilhas Virgens Britânicas", 0.4, True)], y0=760, foot=("Semelhança citada por um guia, sem confirmação", 2.4)),
 "poster": dict(kind="rows", stamp=("REPORTADO", GOLD), rows=[("PÔSTER OFICIAL DO MAPA", "criatura roxa no pôster da Rockstar", 0.4, True)], y0=760, foot=("Ligação com o naufrágio não confirmada", 2.8)),
 "nao": dict(kind="rows", stamp=("NÃO CONFIRMADO", RED), rows=[("Encontro com criatura", None, 0.4, False), ("Função no jogo", None, 2.8, False), ("Explicação da Rockstar", None, 5.4, False)], y0=700, step=200),
}
cfg = dict(
 work="/tmp/6e3/work_kraken_r", out="/tmp/6e3/out/short_kraken_r.mp4", dur=45.3,
 voice="/root/.claude/uploads/33eebfc9-359b-5d83-ab7a-851f9b39f340/e53d054f-short_gta6_naufragio_tentaculos_kodiak_queen.wav",
 segs=[(0.0, 3.1, "clip", K, 25), (3.1, 5.7, "clip", P, 5), (5.7, 9.1, "clip", P, 12), (9.1, 12.1, "clip", K, 28), (12.1, 15.5, "clip", P, 0),
       (15.5, 21.4, "card", P, 3, cards["cv"]), (21.4, 27.3, "card", K, 20, cards["kodiak"]), (27.3, 32.4, "card", P, 10, cards["poster"]), (32.4, 40.3, "card", K, 24, cards["nao"]),
       (40.3, 42.9, "clip", K, 22), (42.9, 45.3, "clip", P, 8)],
 hooks=[(0.0, 3.1, [("O MISTÉRIO", WHITE, 120), ("DO MAR DE GTA 6", GOLD, 104)])],
 stamps=[(8.3, 12.8, "SEGUNDO GUIAS", GOLD)],
 arrows=[(3.3, 5.6, (220, 1180), (560, 830), 0.25), (5.9, 9.0, (870, 1200), (650, 820), -0.25), (9.7, 12.0, (260, 1160), (690, 790), 0.25)],
 caps=[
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
 ])
if __name__ == "__main__": build(cfg)
