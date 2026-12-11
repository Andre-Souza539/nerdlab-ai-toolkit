# Contrato e uso local

## Preparação

É necessário Python e `jsonschema`, declarado em `requirements.txt`; não instale automaticamente. A instalação desta skill e de `nl-design-system-creator` copia seus recursos, mas não sincroniza skills em outros projetos. Os três contratos são JSON Schema Draft 2020-12 locais, sem referências remotas. `version` vale `"1.0"`. Exemplos em `../examples/` são fictícios e não constituem aprovação de um projeto real.

Na pasta do design, mantenha os seis artefatos: `design-system.md`, `tokens.json`, `components.json`, `layout-rules.md`, `responsive-rules.md` e `preview.html`. `tokens.json` contém `colors` com cores `#RRGGBB`, `typography` com um nome de família, tamanho em px, peso e altura de linha em em, `spacing` em px e `breakpoints` em px. `components.json` associa nomes a `heading`, `paragraph` ou `button`, tokens `color` e `typography` e, para botão, opcionalmente um token `background`. A página contém seções com `items`, cada qual referenciando um componente, texto simples e, conforme o tipo, `level` ou `url`; cada seção pode referenciar uma cor `background` e tokens `padding` por dispositivo. Não aceite HTML como conteúdo: texto é escapado. URL aceita HTTP(S), mailto, tel, caminho absoluto local ou âncora.

O compilador traduz os três widgets, cores, tipografia e padding uniforme opcional por dispositivo. Não define os breakpoints globais: os sufixos seguem os breakpoints ativos no Elementor de destino, que podem ser diferentes dos valores propostos. Também não aplica estados, imagens ou layouts complexos. Esses dados continuam disponíveis para revisão e ajustes posteriores; não alegue fidelidade visual integral. Fontes precisam estar disponíveis no destino. Formulários, navegação e outros componentes ficam pendentes.

## Aprovação e compilação

Depois de revisar e aprovar todos os seis artefatos:

```powershell
python <skill>\scripts\builder.py approve <pasta-design> --confirm
python <skill>\scripts\builder.py build <pasta-design> <pagina.json> <template-novo.json>
python <skill>\scripts\builder.py validate <pasta-design> <pagina.json> <template-novo.json>
```

O primeiro comando só deve ser executado após aprovação explícita. `approval.json` contém hashes para detectar alterações, não autentica a identidade. Ele não é sobrescrito; se mudar qualquer artefato, preserve o registro anterior sob outro nome e peça nova aprovação antes de executar novamente. O compilador nunca sobrescreve a saída. Falhas de schema, referências, links, hierarquia ou aprovação interrompem a geração.

Para experimentar, copie `examples/` para uma pasta nova, revise os seis arquivos fictícios e execute os comandos sobre a cópia e `page.json`. `template-example.json` é uma saída ilustrativa pré-gerada, não uma aprovação nem prova de importação.

Para nova página em rascunho via SynapseWP, use `nl-elementor-site-design/scripts/synapsewp_page.py` com o template resultante e os parâmetros de título, slug e layout descritos naquela skill. Ele é opcional e tem formato diferente do JSON nativo; não inclua header/footer globais. Para importar o JSON nativo, no Elementor use **Modelos > Modelos salvos > Importar modelos**, confira o item e insira-o em uma página de teste. A biblioteca pode salvar o modelo com status publicado; peça autorização específica antes de importar. Isso não ativa condições globais nem publica uma página. Confirme editabilidade, textos, links, cores e aparência em desktop e celular; a validação local não demonstra compatibilidade da importação.

## Evidência e alcance

`../examples/elementor-4.4.3-export.json` é uma exportação autêntica da biblioteca Elementor Free 4.4.3, gerada de um modelo de teste em rascunho criado com autorização em 2026-12-08. O ambiente também tinha Essential Addons e Royal Addons ativos; a exportação inclui configurações extras de addons e um `e-flexbox` atômico, que o compilador **não** reproduz. A referência mostra estrutura de página, container e widgets, inclusive campos de título e link. Não contém exemplo de texto personalizado no text-editor.

Para `editor`, cores e tipografia, foram verificados os controles do código oficial Elementor 4.4.3 e a [estrutura de widgets](https://developers.elementor.com/docs/data-structure/widget-element/); o formato do padding responsivo está na [documentação oficial](https://developers.elementor.com/docs/data-structure/responsive-data/). Esses valores não foram comprovados por importação nem por edição no destino. Fontes: [text-editor.php](https://github.com/elementor/elementor/blob/4.4.3/includes/widgets/text-editor.php), [heading.php](https://github.com/elementor/elementor/blob/4.4.3/includes/widgets/heading.php), [button trait](https://github.com/elementor/elementor/blob/4.4.3/includes/widgets/traits/button-trait.php), [typography.php](https://github.com/elementor/elementor/blob/4.4.3/includes/controls/groups/typography.php) e [group base](https://github.com/elementor/elementor/blob/4.4.3/includes/controls/groups/base.php). A versão 0.4 do arquivo de exportação não é a versão do plugin. Teste cada instalação e mantenha essa distinção no relatório.

