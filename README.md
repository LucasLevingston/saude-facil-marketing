# Saúde Fácil — central de marketing

Fonte única de marca, dados, skill, modelos e peças do **Saúde Fácil** (antigo Consulta Fácil).

| Preciso de… | Onde está |
|---|---|
| Regras para a IA produzir | `CLAUDE.md` e `.claude/skills/saude-facil-social/` |
| O que pode ser divulgado, preços e pendências | `dados/produto.md` |
| O que publicar e quando | `dados/calendario.csv` |
| Resultado do que já saiu | `dados/publicacoes.csv` |
| Posicionamento, tom, bios, legendas, vendas | `contexto/kit-redes-sociais.md` |
| Quando usar tema claro ou escuro | `contexto/temas-claro-escuro.md` |
| Direção de arte, motion, revisão | `contexto/filosofia-visual.md`, `motion.md`, `validador.md` |
| Logos, ícones, cores | `assets/logo/` (SVG), `assets/logo/png/`, `contexto/marca-cores-e-logo.md` |
| Fontes | `assets/fonts/` |
| Prints do sistema | `screenshots/` e `assets/telas/` |
| Modelos de post e Reels | `templates/` |
| Renderizar e mixar | `scripts/` |
| Peças prontas | `conteudo/instagram/` |
| Quadros do canvas da marca | `design/` |
| Features, ideias e novidades | `specs/`, `updates/` |

## Produzir

```
pip install playwright numpy && playwright install chromium   # e ffmpeg no PATH
python3 scripts/render.py templates/post-01-apresentacao saida/
python3 scripts/render_reels.py templates/reels-base/reels.html saida.mp4 --tema=claro --cuts=0,3,7.2,10.5
```

Prints novos são feitos com a skill `/screenshots-marketing` no Claude Code (ela ainda não está neste repositório).

Este repositório é público: não coloque senhas, tokens, dados de pacientes nem contatos de clientes.
