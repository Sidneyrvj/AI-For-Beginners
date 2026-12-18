# Estilo do canal 6 Estrelas (valer para todos os próximos vídeos)

- **Fonte de todas as letras (vídeo, legendas, cartões, thumbnails, capas de Short): Anton** — `6-estrelas/_fonts/Anton-Regular.ttf`. Só peso Regular; destaque = tamanho maior + dourado (255,197,61) + contorno escuro; caixa alta.
- Edição sóbria, sem efeitos exagerados; trilha pad suave.
- Thumbnails: sem selo "6 Estrelas", 3–5 palavras, canto inferior direito livre.
- Imagens: só acervo do curso (Pós-lançamento, 16x9), crédito "Imagens ilustrativas · acervo do curso".
- Selos editoriais: CONFIRMADO / REPORTADO / RUMOR / ESPECULAÇÃO / NÃO VERIFICADO.

## Referência de edição (análise vidIQ, 17/12/2026)
Vídeos de referência: cO25g3RgFks e hGS23LooGZA; canal @GrandGabe1 (GTA 6, longos de 8–16 min, títulos diretos e provocativos).
- **Ritmo:** cortes a cada 2–3 s (máx. 5 s); zoom lento (push-in) em gameplay para dar ênfase.
- **Legenda:** caixa alta, fonte grossa, branca com contorno preto; palavra-chave em cor viva (aqui: dourado do canal). Animação leve: zoom-in/slide-in.
- **Cartões de dado:** caixas flutuantes para estatísticas, tweets e manchetes, com entrada suave.
- **Transições:** corte seco, às vezes blur/zoom curto; sem wipes chamativos.
- **Áudio:** trilha eletrônica rítmica ao fundo (só sintetizada por nós, sem faixa licenciada) + efeitos discretos de clique/transição. O pedido anterior de NÃO exagerar vale: efeitos baixos, curtos e raros.
- **Cor:** contraste alto, saturação levemente aumentada, tons quentes no gameplay, frios nos cartões.
- **Gancho:** começa direto em gameplay + pergunta/fato nos primeiros 5–10 s. **Final:** CTA para comentários.
- **Estética do GrandGabe1 (miniaturas):** cores saturadas e contraste alto (ciano/verde-água + rosa/dourado), um sujeito grande em primeiro plano, ícones simples (ex.: círculo vermelho de "proibido") sobre a cena, poucas palavras grandes. Aplicar com gameplay do acervo; NÃO usar logos/artes de terceiros nem rostos gerados que imitem pessoas reais.
- **Shorts:** sem a frase de topo ("GTA 6 · TEMA"); manter só legenda, cartões e o crédito do acervo no rodapé.
- **Para não ter cara de IA:** cortes de duração irregular (1,9–3,2 s), zoom alternando entrada/saída e leve deslocamento lateral, grão de filme, cartões sobre gameplay borrado em movimento (nunca fundo chapado), painéis semitransparentes, sem texto gerado por IA nem rostos sintéticos.
- **Miniaturas (estilo Grand Gabe):** frame do acervo saturado, texto Anton enorme (branco + dourado), círculo/seta vermelhos e "?" sobre o ponto do mistério.

## Estilo dos Shorts (referência: 2 Shorts analisados via vidIQ em 18/12/2026) — vale para todos os próximos Shorts
- **Layout:** gameplay 16:9 centralizado na vertical; topo e rodapé com a mesma imagem espelhada e desfocada (nunca recortar o 16:9 para 9:16).
- **Gancho:** título grande no topo (branco + dourado, Anton) nos 3 primeiros segundos.
- **Legenda:** 2–3 palavras por vez, centro-inferior (abaixo da faixa do gameplay), branca com palavra-chave amarela, contorno preto grosso + sombra, "pop-in" de 110% → 100%.
- **Setas:** vermelhas, curvas, com contorno preto, apontando o detalhe no gameplay. Selos (REPORTADO, CONFIRMADO, NÃO CONFIRMADO) e cartões sobre fundo desfocado quando não há imagem permitida.
- **Cortes:** secos, 1,5–4 s, sem zoom digital. Cor quente, saturação +15%, nitidez leve.
- **Áudio:** batida lo-fi sintetizada por nós (−18 a −22 dB sob a voz), whoosh curto em cortes/setas, clique sutil nos cartões. Sem faixa licenciada.
- **Motor:** `6-estrelas/_motor/ref_short.py` (+ `cfg_*.py` como exemplo).
- **Gameplay em tela inteira (a partir de 18/12):** o usuário fornece gameplay já em 9:16; usar `"full"` no motor sem recortar (se vier 16:9, recortar só como último recurso). Legenda, selos, setas e áudio continuam iguais; posicionar a legenda para não cobrir o HUD.
