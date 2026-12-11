# Referência para manual de importação

Adapte esta referência para os arquivos e ambiente do projeto; não afirme que alguma etapa foi executada. Consulte o [SynapseWP no WordPress.org](https://wordpress.org/plugins/synapsewp-content-transfer-for-elementor/) e a [biblioteca Elementor](https://elementor.com/help/adding-templates/); nomes e capacidades variam conforme a versão.

## Antes de importar

1. Revise e aprove copy, widgets, links, imagens e arquivos do projeto. Identifique quais são **templates nativos Elementor**, quais são **JSONs SynapseWP**, e se existe um lote SynapseWP. Um JSON Elementor não é automaticamente uma página WordPress nem arquivo SynapseWP. Não use kit de site inteiro.
2. Faça teste em homologação, verifique backup recuperável, permissões, slugs e conteúdo existentes. Elementor deve estar ativo; para o caminho SynapseWP, confirme também que o plugin apropriado está instalado e ativo e permite importação. Se não estiver, instalação e ativação requerem aprovação específica. O plugin informa que requer `unfiltered_html`; não habilite nem contorne essa exigência: peça a um administrador autorizado que avalie ou escolha outro fluxo suportado.
3. Confirme compatibilidade dos widgets, tema e layout. A importação pode criar mídia e buscar URLs remotas; revise a origem e autorize separadamente. JSONs gerados sem mídia empacotada exigem envio e associação posteriores após aprovação. Não compartilhe segredos nem habilite upload de arquivos não filtrados para contornar bloqueios.

## Caminho A: páginas novas com SynapseWP

1. No WordPress, abra **Ferramentas > Import Elementor Content**, ou a interface do plugin disponível. Selecione o **lote SynapseWP** de páginas, ou cada JSON SynapseWP individual. O lote importa todos os itens; não selecione o JSON Elementor nativo.
2. Escolha **criar novos itens** e **rascunho**. Não use sobrescrita; revise as opções de imagens e substituição de URLs antes de confirmar. Os slugs podem sofrer ajustes por colisão; verifique os efetivos.
3. Importe apenas após autorização. Leia os avisos, confira individualmente título, status, slug e layout, abra no Elementor e examine prévias desktop/mobile. Se houve falha parcial, identifique o que já existe antes de tentar novamente; não reimporte o lote inteiro por padrão. Corrija mídia, links ou widgets somente com autorização.

## Caminho B: biblioteca nativa Elementor

Se o SynapseWP não estiver disponível e o usuário aceitar esse fluxo, importe os **templates nativos** em **Modelos > Modelos salvos > Importar modelos** ou na biblioteca do editor; caminhos dependem da versão. Eles são itens da biblioteca, não páginas WordPress. O Elementor pode salvar itens da biblioteca com status publicado conforme permissões: isso exige autorização explícita e não publica automaticamente uma página ou modelo global.

Após importação, crie páginas novas em rascunho e, no editor Elementor de cada uma, insira o modelo correspondente via **Meus modelos**. Verifique título, slug, layout e conteúdo. A inserção é uma cópia editável, não necessariamente sincronizada. Se não for possível manter a página em rascunho, pare; não publique como alternativa.

## Header, footer e conclusão

Header/footer são separados das páginas. Para a biblioteca use os JSONs de componentes ou ZIP de biblioteca suportado, nunca o lote SynapseWP de páginas. Importação pode ser parcial e o status de biblioteca pode ser publicado. Criar e preencher novos modelos no Theme Builder Essential Addons é etapa separada; preserve modelos existentes e não publique nem aplique condições globais sem aprovação específica. A página Canvas pode ocultar esses modelos; Full Width os preserva quando suportado.

Registre por item: arquivo, tipo, título, status, slug, avisos, prévia, pendências e responsáveis. Páginas importadas, modelos configurados e site publicado são estados distintos. Só publique páginas, defina página inicial/menu ou condições globais após aprovações separadas e revisão.
