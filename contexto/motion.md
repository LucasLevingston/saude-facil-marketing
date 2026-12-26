# Agente de motion — guia

Em toda produção em vídeo do Saúde Fácil (Reels, Stories animados, anúncios) existe **um agente só para o motion**: efeitos visuais e sonoros nas transições e em tudo que aparece na tela. Ele não mexe no roteiro, nos textos nem na narração; recebe a página `reels.html` com `render(t)` e a linha do tempo (`tl.json` / objeto `TL`) e devolve a página com movimento, o `mix.json` com os sons e a tabela de cues.

A direção é a mesma da filosofia visual (Serenidade Clínica): **calma, precisão, a cruz que vira check**. Movimento é cuidado, não espetáculo.

## Regras de fluidez ("sem poluir")

1. **No máximo 2 movimentos chamando atenção ao mesmo tempo.** Onda + partículas + escala de um mesmo check contam como um só evento. Se três coisas disputam o olhar, atrase uma delas.
2. **Durações de 250 a 700 ms** para entradas, saídas e transições. Derivas de fundo (parallax) podem ser contínuas, mas lentas e pequenas (até ~10 px).
3. **Nada treme nem pisca.** Indicadores "ao vivo" e cursores respiram (`M.breathe`), nunca alternam 0/1. Sem shake, sem flash, sem strobe.
4. **Texto legível e parado enquanto a voz o diz.** Título entra com foco (`focusIn`) e assenta em até ~0,55 s; o blur de entrada some antes de 0,4 s. Troca de título: o antigo sai desfocando (`blurOut`, ~0,28 s), o novo entra focando.
5. **O primeiro segundo já tem movimento** (gancho): o quadro 0 não pode estar vazio nem parado. Ex.: campo de cruzes entra desfocado, foca e recua levemente.
6. **Área segura do Reels:** texto entre y = 300 e y = 1500 e fora dos 140 px da direita. Efeitos decorativos (anéis, partículas) podem passar, texto não.
7. **Nada encosta na borda nem se sobrepõe a texto que está sendo lido.** Na troca de cena, o elemento grande da cena nova (celular, painel) só sobe depois que a cena anterior saiu.
8. **Paleta curta:** anéis e partículas em Turquesa `#59A7BE` (no claro) ou Céu Claro `#74D4FF` (no escuro); brilho branco no claro, céu translúcido no escuro. Sem cor nova.
9. **Som casa com imagem, nunca cobre a voz.** Ganho dos efeitos entre −10 e −18 dB; um som por evento; nada de som em toda palavra.
10. **Determinístico.** Proibido CSS `transition`/`animation`, `setTimeout`, `requestAnimationFrame`. Todo estado sai de `t`.

## motion.js — catálogo

Arquivo: `templates/motion.js` (inclua com `<script src="../motion.js"></script>`; objeto global `M`). Convenção: `dt = t − início do efeito`, em segundos.

| Efeito | Chamada | Quando usar |
|---|---|---|
| Mola analítica | `M.spring(dt, 'suave' \| 'firme' \| 'elasticoLeve' \| 'lento' \| {stiffness, damping, mass})` | Base de tudo. `suave` (~0,55 s) para texto; `firme` (~0,35 s) para UI pequena; `elasticoLeve` (~0,6 s, overshoot ~8%) para chips, selos, check; `lento` (~0,7 s) para objetos grandes (celular, painel). `M.settle(preset)` dá o tempo de assentar. |
| Stagger | `M.stagger(i, gap, {from:'center', n})` | Itens em sequência (chips, palavras, linhas). Gap de 0,08 a 0,15 s. |
| Sobe e aparece | `M.fadeUp(el, dt, {dy, spring})` | Rótulos, legendas, campos, logo. |
| Escala com mola | `M.scaleIn(el, dt, {from, spring})` | Chips, selos, botões, ícone de check. |
| Foco | `M.focusIn(el, dt, {dy, blur})` | Títulos e frases ditas pela voz (fadeUp + blur curto). |
| Desfoque que some / sai | `M.fx.blurIn`, `M.fx.blurOut` | Troca de título no mesmo lugar; entrada de fundo no quadro 0. |
| Máscara | `M.maskReveal(el, dt, {dir:'up'\|'down'\|'left'\|'right'\|'center', dur})` | Revelar print, painel, barra ou imagem sem deslocar o layout. |
| Brilho | `M.lightSweep(el, dt, {dur, color, width, angle})` | Uma vez por elemento importante já assentado: selo de confirmação, CTA, linha nova. Começa ~0,3–0,5 s depois da entrada. |
| Onda | `M.ripple(host, dt, {w, h, radius, scale, rings, gap, dur, color, op})` | Confirmar um check ou algo que "chegou" (QR lido, linha nova, botão enviar). `host` é um ponto (`div.fx`, 0×0) no centro do alvo; para pílula passe `w`/`h` do alvo e `radius:999`. |
| Partículas | `M.particles(host, dt, {n, seed, r0, dist, size, op, dur})` | Só nos checks principais (1 ou 2 por vídeo). 8–10 pontos, opacidade ≤ 0,5. |
| Pulso | `M.apply(el, M.pulse(dt, {amp, dur}))` | Botão tocado, chip que mudou de estado. Uma vez, nunca em loop. |
| Respiração | `M.breathe(t, {min, period})` | Ponto "ao vivo", cursor de digitação. |
| Deriva / parallax | `M.fx.drift(t, {depth, speed, phase, rise})` | Campos de cruzes e grades de fundo; camadas com `depth` diferentes. Nunca em texto. |
| Cena | `M.apply(sceneEl, M.fx.scene(t, a, b, {xf, zoomIn, zoomOut, blur, first, last}))` | Crossfade de cena: a nova entra 3% maior e assenta, com blur curto; a velha cresce 4% e desfoca. `xf` de 0,35 a 0,5 s. |
| Composição | `M.apply(el, ...fragmentos)` | Junta efeitos: opacidades multiplicam, transforms e filtros encadeiam. Transform base (ex.: `translateX(-50%)`) vai **primeiro**. |

Para parallax na saída de cena, some um deslocamento ao fundo durante `[b, b+xf]` (ex.: cruzes de cima sobem 70 px e as de baixo descem 70 px enquanto o texto desfoca).

## Mapa evento visual → som

Sons em `scripts/sfx.py` (rode `python3 scripts/sfx.py <pasta>/audio/sfx`). Ganhos sugeridos no `mix.json`, com voz a 0 dB:

| Evento visual | Som | Ganho |
|---|---|---|
| Quadro 0 / gancho entra | `swoosh` | −16 |
| Crossfade de cena | `swoosh` (comece ~0,1 s antes da troca) | −13 a −14 |
| Objeto grande sobe (celular, painel) | já coberto pelo swoosh da troca; se isolado, `whoosh` | −18 |
| Linha de título entra junto da voz | `tick` | −18 |
| Chip, selo, campo, cruz da logo | `pop` | −15 a −17 |
| Check principal (QR lido) | `chime` | −12 |
| Check da logo / CTA aparece | `shimmer` | −12 a −14 |
| Leitura de QR / varredura | `scan` | −16 |
| Notificação no painel / linha nova | `blip` | −12 |
| lightSweep (brilho) | `glint` | −16 a −17 |
| Digitação (por letra) | `tick` em cada letra (ou `type`) | −14 |
| Antes do CTA | `riser` terminando no instante do CTA | −17 |
| Botão enviar | `pop` | −14 |
| Fundo | `pad` em `pad` do mix, `gain_db` −22, `duck_db` −8 | — |

## Passo a passo

1. **Ler** o roteiro, `tl.json` (falas: `lines[i].s`, `.d`, `.pause`; `typeAt`, `ctaAt`, `end`) e a página. Gere 6–8 stills do estado atual para saber de onde parte.
2. **Planejar a tabela de cues** antes de codar: tempo · visual · som · ganho. Derive tudo de `TL` (ex.: `l3.s + l3.pause`), nunca de números soltos. Confira: no máximo 2 focos por instante; o elemento grande da cena nova só depois da troca; texto parado enquanto é dito.
3. **Aplicar**: inclua `../motion.js`, crie o objeto `C` de cues no script da página e use-o em `render(t)`. Hospedeiros de onda/partículas: `<div class="fx" ...>` (0×0, `position:absolute`) no centro do alvo. Sons novos: acrescente ao `scripts/sfx.py` no mesmo estilo (rampa de ataque e release, sem cliques, pico ≤ 0,4).
4. **Checar stills**: `python3 scripts/render_reels.py <pagina> <saida.mp4> --stills=...` nas trocas de cena e nos momentos mais cheios (pelo menos 8). Olhe todos, amplie anéis, brilhos e bordas. Corrija sobreposição, borda à mostra na troca, texto fora da área segura. Rode também uma passada `render(t)` em todos os quadros para pegar erro de console.
5. **Escrever `mix.json`** (formato no docstring de `scripts/mix_audio.py`): `duration = TL.end`; `voice` com `audio/0N.wav` em `TL.lines[i].s`; `sfx` com os mesmos instantes de `C`; `pad` −22/−8. Campos extras começando com `_` (ex.: `_cue`) servem de comentário.
6. **Entregar** a tabela de cues e os riscos. O render completo e o mix final são feitos depois, uma vez.
