# Tema claro ou escuro nos vídeos

**Regra curta:** um tema por vídeo, escolhido pelo assunto. Claro é o padrão; escuro é destaque, em cerca de 1 a cada 3 peças. A cena final é sempre escura.

Não alterne de forma automática (um claro, um escuro) nem troque de tema várias vezes dentro do vídeo: a troca vira ruído e deixa de significar algo.

## Como escolher

| Tema | Quando usar | Pilares |
|---|---|---|
| **Claro** (padrão) | Tutorial, tela do sistema, dica, conteúdo para o paciente, depoimento | 1, 2 e 4 (70% do conteúdo) |
| **Escuro** | Oferta, lançamento, novidade, bastidor, dor forte ("paciente que falta custa caro"), assunto noturno ("agendam enquanto você dorme") | 3 e 5 (30% do conteúdo) |

Por que o claro é o padrão: nos prints do app, o tema escuro perde contraste (números e links em azul sobre preto) e fica difícil de ler num celular pequeno. O escuro funciona melhor com texto grande e pouca tela.

## Dentro do vídeo

1. Gancho e desenvolvimento ficam no mesmo tema.
2. A cena final (CTA + logo) é sempre Azul Profundo `#052F4A`: é a assinatura da marca.
3. Num vídeo claro existe, portanto, uma única virada para o escuro, no momento em que o problema se resolve ou no CTA. Os Reels 01 e 02 já fazem isso.
4. O print acompanha o fundo: `light-*.png` em cena clara, `dark-*.png` em cena escura. Exceção: cartão branco desenhado sobre fundo escuro, como a fila do Reels 02.
5. Escuro da marca é azul (`#052F4A`), não o preto do app (`#0A0A0A`). Print escuro leva o contorno fino definido em `templates/temas.css`.
6. O logo troca junto: `logo-horizontal.svg` no claro, `logo-horizontal-dark.svg` no escuro.

## No grid do perfil

- O que aparece no grid é a **capa**: ela usa o tema do vídeo.
- Nunca publique duas peças escuras seguidas. Se a fila pedir, inverta a ordem de publicação, não o tema.
- Os 9 posts de lançamento já estão distribuídos assim em `dados/calendario.csv`.

## Como produzir

`templates/reels-base/reels.html` roda nos dois temas com os mesmos textos:

```
python3 scripts/render_reels.py templates/reels-base/reels.html saida.mp4 --tema=escuro --cuts=0,3,7.2,10.5
```

As cores vêm de `templates/temas.css`. Nas cenas, use só as variáveis (`--fundo`, `--texto`, `--acento`…).

## Como saber se está funcionando

Ainda não há dados: a regra acima parte de legibilidade e identidade, não de desempenho medido. Anote cada peça em `dados/publicacoes.csv` e, com umas 12 publicadas, compare a retenção nos 3 primeiros segundos entre claro e escuro **dentro do mesmo pilar**. Para um teste direto, faça a mesma peça nos dois temas e use os Reels de teste do Instagram, se a conta tiver o recurso.
