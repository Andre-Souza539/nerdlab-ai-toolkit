---
name: nl-elementor-page-builder
description: Gera localmente templates de página Elementor Free a partir de design system aprovado, copy e wireframes, com especificação e compilador validados. Use sem alterar o WordPress.
---
# Gerar páginas editáveis para Elementor

## Entradas e pré-requisitos
Use copy e wireframes aprovados e os seis arquivos do design system produzidos por `nl-design-system-creator`, mais sua aprovação explícita. Instale as dependências da skill somente com autorização: `python -m pip install -r <skill>\requirements.txt`. Todos os arquivos gerados ficam locais; não abra nem edite páginas no WordPress para montar os templates.

## Fluxo
1. Leia os requisitos e arquivos de origem. Escolha um diretório de saída novo; preserve arquivos existentes. Examine [os contratos e exemplos](references/uso.md) para criar uma especificação `page-v1` por página, usando somente componentes definidos no design system. Não invente textos, URLs, mídias nem conteúdo. Se um recurso não for suportado, informe e proponha revisão; não o simule com um widget HTML ou com um link falso.
2. Peça aprovação explícita do design system se ainda não existir. Só após essa aprovação execute `python <skill>\scripts\builder.py approve <design-system> --confirm`. O comando valida os contratos e registra os hashes; não é prova de identidade. Se houver alterações ou aprovação anterior, preserve o registro antigo, solicite nova aprovação e gere um novo registro. Nunca faça isso automaticamente.
3. Execute `python <skill>\scripts\builder.py build <design-system> <pagina.json> <template.json>` e depois `python <skill>\scripts\builder.py validate <design-system> <pagina.json> <template.json>`. O compilador valida schema, tokens, componentes, URLs e aprovação atual; o validador compara a estrutura, widgets e estilos à especificação compilada. Cada seção é um container e cada item um widget nativo de título, texto ou botão. IDs são únicos na página e determinísticos. Ele recusa propriedades extras, tipos não suportados e página sem exatamente um H1.
4. Gere arquivos para as demais páginas, informe explicitamente limitações e não afirme que a saída foi importada ou renderizada. Para páginas novas em rascunho e lote SynapseWP, reutilize os scripts de `nl-elementor-site-design` quando disponíveis; não implemente outro conversor. Ao usuário que solicitar importação manual, use a referência de `nl-wordpress-page-json` e crie um manual específico com os arquivos efetivos.
5. Entregue caminhos das especificações, templates, instruções e pendências, inclusive o que não foi traduzido do design. Não importe, publique, configure condições globais ou altere o site sem autorização separada.

## Limites e verificação
O compilador v1 aplica cores, tipografia dos componentes e padding responsivo opcional das seções. Não configura breakpoints globais, layouts avançados, imagens, menus, formulários, header/footer ou widget HTML. A referência exportada pelo Elementor 4.4.3 e os controles de fonte oficiais estão em [uso.md](references/uso.md). Compatibilidade com outra versão e fidelidade visual exigem teste real; importação da biblioteca pode salvar o template como publicado, sem ativar condições globais.

## Exemplo
“Use minha copy, wireframes e design system aprovado para gerar os JSONs Elementor das páginas em uma pasta nova. Não acesse nem altere meu WordPress.”


