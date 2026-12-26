# Prints do sistema

- `features/<tela>/<light|dark>-<pc|mobile>.png`: prints atuais (25/12/2026), em par claro/escuro. **Use estes primeiro.**
- Check-in e recepção (26/12, build de produção, dados fictícios, teste com Playwright): `checkin-qr-clinica`, `checkin-paciente`, `checkin-paciente-na-fila` (só mobile), `recepcao-antes` e `recepcao-fila`. São telas dos PRs [API #182](https://github.com/LucasLevingston/consulta-facil-api/pull/182) e [web #417](https://github.com/LucasLevingston/consulta-facil/pull/417): só publique como "disponível" depois do merge e do deploy. O QR Code desses prints aponta para `localhost`; cubra-o ou troque pelo endereço real antes de publicar.
- `../assets/telas/`: 21 prints de 17/12, só no tema claro, com telas que faltam aqui (agendar, horários, exames, perfil, catálogo, além de uma versão antiga da recepção).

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

Build de produção, dados fictícios, claro e escuro, `deviceScaleFactor: 3` no mobile. Telas que faltam em par: agendar, prontuário, exames.
