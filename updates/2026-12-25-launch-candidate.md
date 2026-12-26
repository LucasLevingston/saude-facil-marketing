# Update — 2026-12-25 | Candidato a Lançamento

## Funcionalidades entregues nesta versão

- **Página de preços** (`/pricing`) com toggle anual/mensal (padrão anual, -20%)
- **RoleGuard** — pacientes não acessam mais área financeira nem lista de pacientes
- **Link "Planos"** no menu do header (dropdown do usuário)
- **Notificação vazia** — estado elegante quando não há notificações
- **Responsividade das configurações** — navegação mobile corrigida
- **Toggle de tema** movido para Configurações (não polui o header)
- **Paginação no histórico** de consultas do paciente

## Design

- Página de preços com card "Pro" em destaque (fundo escuro + badge "⭐ Mais popular")
- Avatar com acessibilidade (aria-label)
- Header limpo — apenas logo, busca, sino e avatar

## Testes

- 3554+ testes passando (Vitest + RTL)
- Zero dependência de API real nos testes
- Cobertura: tooltip, pricing, role guard, sidebar, header

## Stack

- Next.js 14 App Router + TypeScript strict
- TanStack Query, Zustand, react-hook-form + Zod
- shadcn/ui + Tailwind v3
- Deploy: Vercel (web) · Railway (API Java/Spring Boot)
