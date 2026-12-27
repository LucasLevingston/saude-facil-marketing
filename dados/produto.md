# Dados do produto: o que pode e o que não pode ir para um post

Conferido em 26/12/2026 no código: `consulta-facil` (d52bcb7) e `consulta-facil-api` (8ea4751). Confira de novo antes de campanha.

## ⚠️ Pendente: oferta e preços

O site, a API e os materiais dizem coisas diferentes. **Até Lucas decidir, nenhuma peça cita preço, dias de teste ou quantidade grátis: use só "Comece grátis".**

| Item | Página de preços | API | Outros |
|---|---|---|---|
| Teste grátis | 7 dias, sem cartão | 14 dias (`InitiateProfessionalTrialService`) | — |
| Plano gratuito | 10 consultas/mês | 10 consultas/mês | 5 agendamentos por profissional (área de planos da clínica e kit de redes) |
| Essencial | R$ 79,90 (anual: R$ 63,92/mês) | não existe | Básico R$ 49,90 (seed da API) |
| Pro / Profissional | R$ 149,90 (anual: R$ 119,92/mês) | R$ 79,00 | Pro R$ 129,90 (seed da API) |
| Premium | R$ 249,90 (anual: R$ 199,92/mês) | não existe | R$ 249,90 (seed da API) |
| Clínica | R$ 399,90 (anual: R$ 319,92/mês) | R$ 199,00 | R$ 700 (`BASE_PRICE`, README antigo daqui); o print de planos mostra R$ 630 no anual |

**Decisão de Lucas:** _preencher aqui (teste, cota grátis, preços)_. Depois, atualize o kit, o post 01 e os prints de planos.

## Funcionalidades

| Funcionalidade | Pode divulgar? | Observação |
|---|---|---|
| Agenda e agendamento online | Sim | |
| Check-in por QR Code e fila da recepção | Confirmar | Fluxo (Lucas, 26/12): a clínica mostra o QR Code e o paciente lê, ou o atendente coloca na fila. Corrigido e testado com Playwright em 26/12 (consulta-facil-api #182, consulta-facil #417). Vira "Sim" quando os dois PRs estiverem em produção. Prints em `screenshots/features/checkin-*` e `recepcao-*` |
| Anamnese, prontuário e exames | Sim | |
| Pagamento por Mercado Pago | Sim | |
| Financeiro e analytics | Sim | Valores dos prints são de teste |
| Lembrete por e-mail e WhatsApp | Confirmar | Existe no código; depende de AWS e Twilio configurados em produção |
| Lembrete por SMS | **Não** | Não existe na API, embora a página de preços cite |
| Teleconsulta | **Não por enquanto** | O link do Google Meet é montado com letras aleatórias (`GenerateMeetLinkService`) e não corresponde a uma sala criada; o vídeo por Daily.co vem desligado por padrão. Libere depois de testar uma chamada real |
| Anamnese com IA | Confirmar | Existe no código; depende da chave da API em produção |
| Convênios e prescrição | Confirmar | Há código na API; testar o fluxo na tela |

## Números proibidos

"Reduz faltas em 40%", "mais de X profissionais" e qualquer resultado sem comprovação no painel.
