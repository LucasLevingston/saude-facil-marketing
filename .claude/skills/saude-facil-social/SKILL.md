---
name: saude-facil-social
description: Cria posts, Reels, carrosséis, legendas e calendários para as redes sociais do Saúde Fácil (antigo Consulta Fácil), no tom e na identidade visual da marca.
---

# Saúde Fácil: conteúdo para redes sociais

Use esta skill sempre que Lucas pedir conteúdo para as redes do Saúde Fácil: post do dia, carrossel, roteiro de Reels/TikTok, capa, legenda, post de LinkedIn, calendário da semana ou do mês, anúncio, resposta de DM.

Os caminhos abaixo partem da **raiz do repositório** `saude-facil-marketing`, a fonte única: rode os comandos de lá.

## Leia antes

| Caminho | O que é |
|---|---|
| `dados/produto.md` | O que pode ser divulgado, preços e pendências. **Vale mais que o kit.** |
| `dados/calendario.csv` | Fila de posts, com pilar, tema e status |
| `contexto/kit-redes-sociais.md` | Posicionamento, bios, pilares, posts de lançamento, vendas |
| `contexto/filosofia-visual.md` | **Serenidade Clínica**, a direção de arte |
| `contexto/temas-claro-escuro.md` | Quando a peça é clara ou escura |
| `contexto/marca-cores-e-logo.md` | Cores e uso da logo |
| `contexto/motion.md`, `contexto/validador.md` | Guias do agente de motion e do revisor |

## Materiais

| Caminho | O que é |
|---|---|
| `assets/logo/`, `assets/fonts/` | Logos (SVG e PNG) e fontes |
| `screenshots/features/` | Prints atuais em par claro/escuro (leia `screenshots/README.md`) |
| `assets/telas/` | 21 prints mais antigos, só claros, com telas que faltam no par |
| `templates/brand.css`, `temas.css`, `brand.js`, `motion.js` | Base visual, temas, motivo da marca e movimento |
| `templates/reels-base/` | Reels curto que roda em claro e escuro: ponto de partida visual |
| `templates/reels-02-checkin-narrado/` | Reels narrado: modelo de voz, efeitos e mix |
| `templates/reels-01-checkin/`, `templates/post-01-apresentacao/` | Reels sem voz e carrossel |
| `scripts/` | `render.py`, `render_reels.py` (`--tema=claro\|escuro`), `sfx.py`, `mix_audio.py` |

## O produto em uma frase

Plataforma que organiza agenda, recepção e prontuário de profissionais e clínicas de saúde, e deixa o paciente marcar, pagar (Pix/cartão via Mercado Pago) e fazer check-in por QR Code pelo celular. Frase-guia: "Sua clínica organizada. Seu paciente sem fila." Começa grátis. Preço, dias de teste e cota grátis só entram depois da decisão registrada em `dados/produto.md`; até lá, diga só "Comece grátis". Só divulgue o que está liberado nesse arquivo.

## Públicos

1. Profissional autônomo (psicologia, nutrição, fisioterapia, odontologia, medicina): quem paga.
2. Clínica de 2 a 20 profissionais com recepção: quem paga.
3. Paciente: quem usa e indica.

## Pilares (proporção)

1. Gestão sem dor de cabeça, 30%: dicas úteis.
2. O sistema na prática, 25%: telas e tutoriais.
3. Bastidores e construção, 15%: Lucas como fundador.
4. Prova e resultado, 15%: depoimentos autorizados.
5. Oferta e convite, 15%: teste grátis, demonstração de 15 min.

Regra: 3 posts que ensinam ou mostram para cada post que pede a venda. Cada post termina com um único CTA.

## Tom de voz

- Como uma secretária experiente e simpática: clara, prática, acolhedora. Trata por "você".
- Frases curtas, um assunto por post, português do Brasil simples.
- Palavras da marca: fácil, organizado, agenda cheia, sem fila, sem papel, confirmado, tempo para cuidar.
- Evitar: jargão (SaaS, onboarding, workflow), "revolucione", "o melhor do Brasil", números não comprovados, medo, promessa de resultado clínico.

## Direção de arte: Serenidade Clínica

Resumo de `contexto/filosofia-visual.md`. Leia o arquivo inteiro antes de desenhar.

- **Cada peça é um quadro de observação:** margens de 72 px, marcadores em fonte mono no topo ("SAÚDE FÁCIL — TEMA — 01 / 06") e no rodapé ("FIG. 01 — LEGENDA … ARRASTE →"), réguas finas de 1 px.
- **Motivo central:** a cruz (+) que vira check (✓). O caos aparece como cruzes soltas e giradas (`scatterField`); a solução, como grade alinhada em que as cruzes viram checks turquesa (`markField`).
- **Texto raro:** uma frase por slide, título grande (Plus Jakarta 800, letras −4%), segunda parte em peso leve ou na cor de acento; rótulos mínimos em IBM Plex Mono maiúscula.
- **Cores:** Azul Profundo `#052F4A` (capas e CTA), Gelo `#F0F9FF` e branco (miolo), Azul Saúde `#0069A8` (acento no claro), Céu Claro `#74D4FF` (acento no escuro), Turquesa `#59A7BE` só para o que foi resolvido. Sem gradiente decorativo e sem vermelho.
- **Prints reais como espécimes:** celular com moldura `#052F4A`, raio de 54 px e sem barra de status falsa; desktop com moldura simples e recorte da área que importa, para o texto ficar legível. Anotações com linha fina, índice mono (01, 02, 03) e ponto na ponta.
- **Ritmo do carrossel:** alterne escuro, claro e branco; capa e CTA escuros.
- **Acabamento:** nada encosta na borda nem se sobrepõe; rodapé livre. Confira cada slide renderizado e refine o que já existe antes de acrescentar elementos.

## Tema claro ou escuro

Um tema por vídeo, escolhido pelo assunto. **Claro** é o padrão (tutorial, dica, tela do sistema, paciente, depoimento); **escuro** é destaque, cerca de 1 em cada 3 (oferta, lançamento, novidade, bastidor, dor forte). Nunca duas peças escuras seguidas. A cena final é sempre escura e o print acompanha o fundo da cena. Detalhes em `contexto/temas-claro-escuro.md`.

## Prints disponíveis (`assets/telas/`)

| Arquivo | Tela | Observação |
|---|---|---|
| `01_dashboard_desktop/mobile` | Painel do profissional (resumo, próximas consultas) | Bom para "você atende com tudo num lugar só" |
| `02_appointments_desktop/mobile` | Minhas consultas, cards por status | Status coloridos, bom para organização |
| `03_create_appointment_desktop/mobile` | Agendar: profissional, data, modalidade | Melhor tela para o fluxo do paciente |
| `04_schedule_desktop`, `14_availability_schedule_desktop` | Horários de atendimento | Configuração da agenda |
| `05_financial_desktop` | Financeiro: receita, gráfico mensal | Os valores são de teste; não apresente como resultado real |
| `06_patients_desktop` | Lista de pacientes | Nomes fictícios |
| `07_messages_desktop/mobile` | Chat paciente–profissional | Tem o selo vermelho "Issues" do modo dev e conversa clínica; recorte ou evite |
| `08_procedure_requests_desktop` | Solicitações de procedimento | |
| `09_analytics_desktop` | Analytics | Tem o selo "Issue" do modo dev no canto; recorte |
| `10_reception_desktop` | Painel de recepção com check-in por QR | A fila aparece vazia; para mostrar a fila, desenhe o cartão de QR (post 01, slide 4) |
| `11_settings_desktop` | Configurações, notificações por WhatsApp/e-mail | |
| `12_professionals_catalog_desktop/mobile` | Catálogo de profissionais com filtros | Bom para o lado do paciente |
| `13_professional_profile_desktop/mobile` | Perfil do profissional com avaliação | |
| `15_exams_desktop` | Meus exames | |

As fotos de rosto nos prints são de dados de teste: use só em tamanho pequeno e nunca como depoimento.

## Como produzir uma peça visual

1. **Defina o post:** rede, formato, pilar e objetivo. Se Lucas só disser "post de hoje", siga `dados/calendario.csv`: a próxima linha que não esteja pronta nem bloqueada.
2. **Leia** `contexto/filosofia-visual.md` e, se o post usa a skill canvas-design, siga também o processo dela: a filosofia já existe, então vá direto ao desenho, com o mesmo nível de acabamento.
3. **Copie o exemplo:** `templates/post-01-apresentacao/` → `templates/post-XX-tema/`. Os slides referenciam `../brand.css`, `../brand.js` e `../../assets/...`, então a pasta nova precisa ficar dentro de `templates/`. Edite os HTML ou o `gerar.py`.
4. **Renderize:** `python3 scripts/render.py templates/post-XX-tema <saida>` (`pip install playwright && playwright install chromium` se faltar). Stories e Reels: `--size=1080x1920`.
5. **Confira olhando:** monte uma prancha com as miniaturas, abra os PNGs, amplie rodapés e bordas. Corrija sobreposições, textos colados e prints ilegíveis, e renderize de novo.
6. **Entregue:** os PNGs numerados, a `legenda.md` (legenda pronta de até 6 linhas e CTA no fim, de 3 a 5 hashtags, texto alternativo por slide, primeiro comentário) tudo em `conteudo/instagram/post-XX-tema/`. Atualize `dados/calendario.csv`.

## Equipe de agentes (obrigatória em toda produção)

Toda produção usa a ferramenta de agentes. Cada função é um subagente separado, para nada travar e para ninguém revisar o próprio trabalho:

| Agente | Quando | O que faz | Guia |
|---|---|---|---|
| **Narração** (um por frase) | Reels/vídeo com voz | Gera UMA frase no VoiceStudio da máquina de Lucas | seção "Narração com o VoiceStudio" abaixo |
| **Motion** (um por produção) | Toda peça animada | Só efeitos visuais e sonoros: transições, entradas, springs, ripple, brilho, partículas e a tabela de sons no `mix.json`. Fluido, sem poluir | `contexto/motion.md` + `templates/motion.js` |
| **Revisor** (um por produção, no fim) | Toda peça, inclusive post estático e legenda | Confere visual, áudio, texto e cuidados, e aprova ou reprova | `contexto/validador.md` |

Ordem: roteiro → narração → montagem base → **motion** → render e mix → **revisor** → correções → entrega. Na entrega, diga o que o revisor apontou e o que foi corrigido.

## Narração com o VoiceStudio (MCP na máquina de Lucas)

- Voz: perfil **"voz braba dos shorts (mcp)"**, `profile_id` `d3ffebf1` (tem texto de referência em português). Use `language: "pt"`, `trim_engine_silence: true`, `steps: 32`, `format: "ogg"`.
- Divida o roteiro em frases curtas (1 a 2 s cada) e gere **uma frase por subagente**, com as ferramentas `mcp__remote-devices__voicestudio__*`. A máquina roda em CPU: cada frase leva de 1,5 a 3 min sozinha. Várias em paralelo disputam o processador e a chamada estoura o tempo (cerca de 2 min). Prefira de 1 a 2 subagentes por vez.
- **Se a chamada estourar o tempo, o áudio continua sendo gerado.** Antes de tentar de novo, rode `list_history` e procure a frase. O arquivo fica em `D:\programas\VoiceStudio\data\outputs\<id>.wav`; só as chamadas que respondem salvam o `.ogg` em `D:\programas\VoiceStudio\narracoes\`. Leia de lá com `device_stage_files`; peça acesso de leitura à pasta do VoiceStudio se ainda não tiver.
- Se houver duas versões de uma frase, escolha medindo: `silencedetect` (sem silêncio sobrando, e a pausa no lugar certo) e `volumedetect` (volume mais cheio). Corte o silêncio do começo e do fim (`silenceremove`) e monte a linha do tempo (`tl.json`) com as durações reais, de 0,35 a 0,45 s entre as frases.
- Roteiro interativo: fale com o cliente ("Sua recepção…?", "Quer isso na sua clínica?"), peça um comentário com uma palavra-chave ("Comenta FILA") e mostre isso na tela (enquete, campo de comentário digitando).

## Como produzir um Reels em vídeo

Modelo atual: `templates/reels-02-checkin-narrado/` (narrado, interativo, com motion e sons). O `reels-01-checkin` é a versão sem voz.

1. **Roteiro** de 18 a 25 s, falando com o cliente: tema claro ou escuro definido antes; gancho em forma de pergunta nos primeiros 3 s, uma ideia por frase, e um CTA interativo nos últimos 5 s ("Comenta PALAVRA" + "link na bio"). Escreva a tabela: frase falada · cena · texto na tela.
2. **Narração:** uma frase por subagente no VoiceStudio (seção acima). Corte os silêncios e monte o `tl.json` com as durações reais.
3. **Montagem base:** copie `templates/reels-02-checkin-narrado/` para `templates/reels-XX-tema/`, ajuste o `gerar.py` (cenas, textos) e gere o `reels.html` a partir do `tl.json`. Tudo sai de `render(t)`: nada de transição CSS, `setTimeout` ou `requestAnimationFrame`.
4. **Motion:** um agente só para isso, seguindo `contexto/motion.md`. Ele aplica `templates/motion.js` às entradas e transições e escreve o `mix.json` (voz, efeitos de `scripts/sfx.py` e fundo).
5. **Área segura:** textos importantes entre y = 300 e y = 1500, e fora dos 140 px da direita.
6. **Confira os stills:** `python3 scripts/render_reels.py <pagina> <saida.mp4> --stills=...` nas trocas de cena e nos momentos mais cheios.
7. **Render, mix e junção** (uma vez):
   - `python3 scripts/render_reels.py <pagina> video.mp4 --cuts=...`, com os cortes logo antes de cada crossfade;
   - `python3 scripts/mix_audio.py <mix.json> mix.wav`, que normaliza em -14 LUFS;
   - `ffmpeg -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4`
8. **Revisor:** um agente separado confere com `contexto/validador.md`. Corrija e, se precisar, renderize de novo só a cena afetada.
9. **Entregue** o MP4, uma capa (still do gancho) e a `legenda.md` (roteiro, legenda, hashtags, primeiro comentário). Salve em `conteudo/instagram/reels-XX-tema/` e atualize `dados/calendario.csv`.

Para texto sem arte (roteiro de Reels, post de LinkedIn, calendário): entregue gancho (até 8 palavras), roteiro por cena com tempo, legenda, hashtags e CTA. Calendário: tabela por dia com rede, formato, pilar, gancho e CTA. No LinkedIn, escreva em primeira pessoa como fundador quando for bastidor; como empresa quando for produto.

## Hashtags

De 3 a 5 por post: #SaudeFacil + 2 do público (#gestaodeclinicas #consultorio #psicologia #nutricionista #fisioterapia #odontologia) + 1 ou 2 do tema (#agendaonline #prontuarioeletronico #telemedicina).

## Cuidados obrigatórios

- LGPD: nunca usar nome, rosto, exame ou prontuário de paciente real; nas telas, só dados fictícios.
- Profissionais que aparecem seguem as regras de publicidade do próprio conselho (CFM, CFP, CFN, CREFITO, CFO): sem antes e depois, promessa de resultado ou preço de procedimento.
- Depoimentos só com autorização e só sobre o uso do sistema.
- Números (faturamento, consultas, clientes) só se forem reais e comprováveis; os dos prints são de teste.
- Datas de saúde (Janeiro Branco, Setembro Amarelo, Outubro Rosa, Novembro Azul): falar de acesso ao cuidado e de organização, nunca usar a causa como gancho de venda.
- CTA "Comenta PALAVRA": só publique se houver resposta pronta ou automação de DM para quem comentar.
- Não use ano no gancho ("em 2026?"): envelhece rápido.
- Funcionalidade ou preço que não está liberado em `dados/produto.md`: perguntar a Lucas antes de divulgar.
