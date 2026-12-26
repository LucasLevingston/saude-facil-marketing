# Especificações de Features — Saúde Fácil

Documento de referência para roteiros de conteúdo no Instagram.
Atualizado em: 2026-12-25

---

## 1. Agendamento Online

**O que é:** Pacientes agendam consultas 24/7 sem ligar para o consultório.
**Rota:** `/dashboard/appointments`
**Screenshot-chave:** calendário com slots disponíveis + modal de confirmação
**Ângulo de conteúdo:** "Seu consultório nunca fecha — pacientes agendam enquanto você dorme"

---

## 2. Prontuário Eletrônico

**O que é:** Histórico completo do paciente com anamnese, evolução e documentos.
**Rota:** `/dashboard/patients/[id]`
**Screenshot-chave:** aba de informações + histórico de consultas com paginação
**Ângulo de conteúdo:** "Fim do papel. Prontuário completo na palma da mão"

---

## 3. Telemedicina (Plano Pro+)

**O que é:** Consulta por vídeo integrada. **Não divulgar ainda:** ver `dados/produto.md`.
**Rota:** `/dashboard/appointments/[id]` → botão de vídeo
**Screenshot-chave:** tela de consulta com botão "Iniciar videochamada"
**Ângulo de conteúdo:** "Atenda de qualquer lugar. Consulta por vídeo em 1 clique"

---

## 4. Gestão Financeira

**O que é:** Relatório de faturamento por período, por plano, por convênio.
**Rota:** `/dashboard/financial`
**Screenshot-chave:** cards de resumo (receita total, consultas pagas, inadimplência)
**Ângulo de conteúdo:** "Saiba exatamente quanto você faturou este mês — sem planilha"

---

## 5. Notificações Automáticas

**O que é:** Lembretes de consulta por e-mail e WhatsApp (confirmar em produção; não há SMS).
**Rota:** configurações de notificação
**Screenshot-chave:** sino com notificações + configurações de alerta
**Ângulo de conteúdo:** "O lembrete sai sozinho. Você só atende."

---

## 6. Planos e Assinatura

**O que é:** 4 planos profissionais + 1 plano clínica. Teste e preços pendentes: ver `dados/produto.md`.
**Rota:** `/pricing`
**Screenshot-chave:** página de preços com toggle anual/mensal
**Ângulo de conteúdo:** "Comece grátis. Sem cartão de crédito"

---

## 7. Perfil Público

**O que é:** Página pública do profissional com especialidade, foto e link de agendamento.
**Rota:** `/[slug-do-profissional]`
**Screenshot-chave:** perfil com foto + botão "Agendar consulta"
**Ângulo de conteúdo:** "Seu link de agendamento para a bio do Instagram"

---

## 8. Dashboard Clínica (Plano Clínica)

**O que é:** Gestão de múltiplos profissionais, relatórios consolidados e faturamento por profissional.
**Rota:** `/dashboard/admin`
**Screenshot-chave:** lista de profissionais + receita por profissional
**Ângulo de conteúdo:** "Gerencie toda a clínica em um só lugar"
