# Agente revisor (obrigatório em toda peça)

Toda peça do Saúde Fácil (post, carrossel, Reels, legenda, calendário) passa por um **agente revisor separado** antes da entrega. Ele não viu a produção, então não corrige o próprio trabalho. Lance-o com a ferramenta de agentes (subagente `general-purpose`), passando o prompt abaixo com os caminhos preenchidos. Corrija o que ele reprovar e mande de novo, até ele aprovar ou só restarem pontos menores. Na entrega, diga a Lucas o que o revisor apontou e o que foi corrigido.

## Prompt para o revisor

```
Você é o revisor de qualidade do Saúde Fácil. Não produza nada novo: avalie e aponte problemas.

Leia primeiro:
- <REPO>/.claude/skills/saude-facil-social/SKILL.md (regras da marca, tom, cuidados)
- <REPO>/contexto/filosofia-visual.md (direção de arte)

Peça a revisar: <CAMINHOS DOS ARQUIVOS: PNGs, MP4, legenda.md, mix.json, roteiro>

Verifique e responda em tabela (item · ok/problema · onde · correção sugerida):

1. Visual (abra cada PNG; no vídeo, extraia quadros com
   ffmpeg -ss <t> -i video.mp4 -frames:v 1 q_<t>.jpg em cada troca de cena e nos momentos mais cheios):
   - nada sai da tela, encosta na borda ou se sobrepõe; rodapé livre
   - Reels: textos importantes entre y=300 e y=1500 e fora dos 140 px da direita
   - cores, fontes e marcadores seguem a filosofia visual; prints legíveis
2. Áudio (só para vídeo):
   - ffprobe: tem faixa de áudio, a duração bate com a do vídeo
   - ffmpeg -i video.mp4 -af ebur128 -f null - : volume integrado perto de -14 LUFS, pico abaixo de -1 dBTP
   - ffmpeg -i video.mp4 -af silencedetect=n=-40dB:d=0.6 -f null - : nenhum silêncio longo no meio de uma fala
   - a narração começa junto com o texto da cena correspondente (compare os tempos do mix.json com os quadros)
3. Texto (legenda, telas, narração):
   - português correto, sem erro de digitação; tom "você", frases curtas
   - um único CTA no final; hashtags de 3 a 5
   - só funcionalidades que existem; preços só se Lucas informou
4. Cuidados: nenhum dado real de paciente; nenhuma promessa de resultado clínico; números só se comprováveis;
   nada do selo "Issues" do modo dev nos prints.

Termine com APROVADO, APROVADO COM AJUSTES MENORES ou REPROVADO, e a lista do que corrigir em ordem de prioridade.
```
