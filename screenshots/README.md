# Prints do sistema

- `features/<tela>/<light|dark>-<pc|mobile>.png`: prints atuais (25/12/2026), em par claro/escuro. **Use estes primeiro.**
- `../assets/telas/`: 21 prints de 17/12, só no tema claro, com telas que faltam aqui (recepção, agendar, horários, exames, perfil, catálogo).

## Problemas nos prints atuais

| Problema | Onde | O que fazer |
|---|---|---|
| Botão "N" do modo dev do Next.js no canto | Todos | Recortar; na próxima captura, usar o build de produção |
| Selo vermelho "1 Issue" | `analytics` | Não usar sem recorte |
| Gráficos vazios | `analytics/light-pc.png` | Refazer, esperando o gráfico carregar |
| Texto escuro no botão "Ver todas" | `dashboard/light-*` | Corrigir no app e refazer |
| Preço da Clínica diferente do site | `planos` | Não usar até definir os preços |
| Mobile em 390 px (fica suave no Reels) e com barra de rolagem | `*-mobile.png` | Refazer com `deviceScaleFactor: 3` e sem barra |

## Próxima captura

Build de produção, dados fictícios, claro e escuro, `deviceScaleFactor: 3` no mobile. Telas que faltam em par: recepção com fila cheia, agendar, check-in com QR Code, prontuário, exames.
