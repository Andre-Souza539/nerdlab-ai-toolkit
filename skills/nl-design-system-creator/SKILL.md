---
name: nl-design-system-creator
description: Cria um design system independente de frameworks a partir de copy, requisitos e handoff, e registra aprovação explícita antes da geração Elementor. Use ao preparar um projeto visual para páginas.
---
# Criar e aprovar um design system

## Entradas e objetivo
Leia os Markdown de planejamento, copy, requisitos, componentes, wireframes e handoff disponíveis no diretório de saída indicado pelo usuário. Diferencie fontes aprovadas de hipóteses; não invente conteúdo, licenças, identidade ou destinos. Pergunte apenas o que impede a proposta. O design system é independente de Elementor, bibliotecas e frameworks.

## Processo
1. Identifique público, objetivos, seções, identidade, conteúdo, assets e limitações. Proponha cores, tipografia, escala de espaçamento, componentes reutilizáveis, estados, contraste, foco, hierarquia e regras responsivas. Garanta um baseline visual não genérico: variação de tamanho tipográfico com ritmo, sistema de cards com estados, padrão de botões primário/secundário, tratamento de seções alternadas e regras de composição para hero, benefícios e CTA final. Documente justificativas e pendências; uma proposta não equivale a uma auditoria de acessibilidade.
2. Crie uma pasta nova de design system no projeto, sem substituir arquivos existentes. Produza `design-system.md`, `tokens.json`, `components.json`, `layout-rules.md`, `responsive-rules.md` e `preview.html`. O preview deve ser local e estático, sem scripts, requisições externas ou inserção de HTML não confiável; escape conteúdos. Não represente o preview como prova de renderização no Elementor.
3. Use os contratos `schemas/tokens-v1.schema.json` e `schemas/components-v1.schema.json` da skill irmã [nl-elementor-page-builder](../nl-elementor-page-builder/SKILL.md). Copie o formato dos exemplos daquela skill: cores hexadecimais, tipografia em px, espaçamentos em px, breakpoints e componentes referenciando nomes de cores e tipografia. Documente também os demais tokens, estados e padrões no Markdown; o compilador v1 aplica apenas um subconjunto e não altera breakpoints globais.
4. Apresente os seis arquivos e pendências ao usuário. Após aprovação **expressa**, execute o comando `approve` da skill `nl-elementor-page-builder` com `--confirm`; jamais aprove por conta própria. O registro contém hashes dos seis arquivos, não autentica identidade. Qualquer edição exige nova revisão: preserve o registro antigo com outro nome e, depois de nova autorização, gere um novo `approval.json`. Não substitua uma aprovação silenciosamente.
5. Entregue caminhos, suposições e estado da aprovação. Quando o usuário pedir páginas, encaminhe o design aprovado, copy e wireframes à skill `nl-elementor-page-builder`. Não importe, publique nem altere WordPress.

## Aceite
Os seis artefatos existem, são legíveis, coerentes com as entradas, independentes de plataforma e contêm pendências reais. A aprovação é uma etapa separada e é invalidada por alteração de qualquer arquivo. O resultado não garante conformidade ou fidelidade visual automática.

## Exemplo
“A partir da copy e dos wireframes em outputs/meu-site, proponha o design system e um preview estático. Aguarde minha aprovação antes de gerar páginas.”


