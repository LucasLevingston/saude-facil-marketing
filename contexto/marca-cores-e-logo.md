# Saúde Fácil — kit da logo

Marca nova do antigo **Consulta Fácil**. A pasta `assets/logo/` traz os arquivos para os temas **claro** e **escuro** da aplicação.

## Conceito

Uma cruz médica de cantos suaves com um check que sai pelo braço superior. A cruz representa a saúde, e o check representa a consulta confirmada sem complicação (o "fácil").
No símbolo, o espaço entre o check e a cruz é **transparente** (feito com máscara SVG). Por isso a logo funciona sobre qualquer fundo, inclusive na troca de tema.

## Arquivos

| Arquivo | Uso |
|---|---|
| `assets/logo/logo-horizontal.svg` · `assets/logo/logo-horizontal-dark.svg` | Logo principal (header, sidebar, login), tema claro / escuro |
| `assets/logo/logo-vertical.svg` · `assets/logo/logo-vertical-dark.svg` | Versão centralizada (telas de auth, loading, e-mails) |
| `assets/logo/simbolo.svg` · `assets/logo/simbolo-dark.svg` | Só o símbolo (sidebar recolhida, avatar, mobile) |
| `assets/logo/logo-mono-azul.svg` · `-preto` · `-branco` | Uma cor só (impressão, carimbo, fundos com foto) |
| `assets/logo/simbolo-mono-*.svg` | Símbolo em uma cor |
| `assets/logo/icone-app.svg` | Ícone de app (PWA, apple-touch-icon) |
| `assets/logo/favicon.svg` · `assets/logo/favicon.ico` | Favicon (versão simplificada para 16–48 px) |
| `assets/logo/png/` | As mesmas peças em PNG transparente, 1200 px no lado maior, mais `icone-app-1024/512/192/180.png` |
| `assets/logo/preview.png` | Todas as versões lado a lado, no claro e no escuro |

Nos SVGs, o texto foi convertido em curvas: os arquivos não dependem da fonte instalada.

## Cores (tiradas de `src/app/globals.css`)

| Cor | Hex | Origem no app | Na logo |
|---|---|---|---|
| Azul Profundo | `#052F4A` | `--sidebar-primary-foreground` (dark) | "Saúde" no tema claro, base do degradê |
| Azul Saúde | `#0069A8` | `--primary` (claro) / `--chart-4` | Meio do degradê, "Fácil" |
| Azul Clínico | `#0084D1` | `--chart-3` / `--sidebar-primary` | Ícone de app |
| Céu | `#00A6F4` | `--chart-2` / `--sidebar-primary` (dark) | Brilho do degradê |
| Céu Claro | `#74D4FF` | `--chart-1` | Cruz e "Fácil" no tema escuro |
| Turquesa | `#59A7BE` | `--secondary` (claro) | Check e fim do degradê de "Fácil" |
| Gelo | `#F0F9FF` | `--primary-foreground` | Fundos claros |

No tema escuro, `--primary` (`#00598A`) e `--secondary` (`#3D8FA5`) ficam escuros demais para uma logo sobre o fundo `#0A0A0A`. Por isso a versão dark usa a ponta clara da mesma escala, `#74D4FF` → `#00A6F4`.

## Tipografia

- **Logo:** Plus Jakarta Sans, ExtraBold 800 em "Saúde" e Medium 500 em "Fácil", espaçamento −3,5%
- **Interface:** Inter continua como fonte da interface

## Regras de uso

- Área de respiro: a largura de um braço da cruz em volta de toda a logo
- Tamanho mínimo: 120 px de largura na horizontal; 24 px no símbolo isolado
- Não distorcer, não trocar as cores, não aplicar sombra nem contorno
