# Base institucional Elementor

Esta base simplificada de Início, Sobre, Contato, header e footer foi inspirada na estrutura e paleta neutra/cobalto de `sites-examples/template-initial`. Não é uma conversão fiel dos HTMLs: não inclui imagens, animações, formulário, menu mobile nem todos os blocos do original. Textos entre colchetes são pendências e não devem ser publicados. Não invente marca, serviços, redes, contatos, depoimentos ou destinos.

Todos os cinco arquivos são templates Elementor `type: page`, com containers e widgets editáveis, não kits de site. Adapte **cópias novas** dos JSONs ao briefing aprovado; mantenha os originais, IDs únicos por arquivo e `page_settings` vazio. Substitua ou remova todos os placeholders; acrescente links reais somente quando confirmados. Revise cores, fontes, acessibilidade e recursos disponíveis. Nenhuma imagem está embutida.

## Preparar importação de páginas

Para criar páginas WordPress novas em rascunho via SynapseWP, com Elementor Full Width, use as cópias personalizadas e a skill `nl-elementor-site-design` instalada ao lado desta skill. Primeiro, confirme que os slugs escolhidos não colidem. Crie um diretório de saída novo; os scripts não sobrescrevem arquivos:

```powershell
python <nl-elementor-site-design>\scripts\synapsewp_page.py <inicio.json> <inicio-synapsewp.json> --title "Início" --slug "inicio" --layout full-width
python <nl-elementor-site-design>\scripts\synapsewp_page.py <sobre.json> <sobre-synapsewp.json> --title "Sobre" --slug "sobre" --layout full-width
python <nl-elementor-site-design>\scripts\synapsewp_page.py <contato.json> <contato-synapsewp.json> --title "Contato" --slug "contato" --layout full-width
python <nl-elementor-site-design>\scripts\synapsewp_batch.py --output <paginas-synapsewp.json> <inicio-synapsewp.json> <sobre-synapsewp.json> <contato-synapsewp.json>
```

Escolha títulos e slugs adequados ao projeto; os exemplos não autorizam substituir páginas existentes. Revise o lote e use `nl-wordpress-elementor-import` após autorização específica para criar rascunhos. O formato SynapseWP é distinto da biblioteca Elementor e sua compatibilidade depende da instalação.

## Header e footer

Use as cópias adaptadas de `header.json` e `footer.json` com o script `scripts/elementor_library_bundle.py` desta skill, seguindo a seção de modelos da `nl-wordpress-site-starter`. O ZIP da biblioteca é separado do lote de páginas. Importação pode publicar os itens da biblioteca; peça autorização específica. A inserção em novos modelos Essential Addons, publicação e condições globais são etapas distintas. Preserve modelos existentes e não altere o site sem autorização.

Validação local não comprova renderização ou editabilidade na instalação real. Revise os três rascunhos e os componentes no Elementor, inclusive em desktop/mobile; menu móvel, imagens, links e contato dependem de implementação e teste reais.

