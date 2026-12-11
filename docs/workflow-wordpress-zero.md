# Workflow WordPress: do zero ao site revisado

Este manual reúne as skills para criar um primeiro site institucional. Cada etapa tem uma saída e um ponto de decisão: preparar arquivos locais, alterar rascunhos, publicar e mudar condições globais são ações diferentes. O exemplo de referência em `sites-examples/template-initial` é um projeto visual; a base incluída na skill é uma **adaptação simplificada**, não um site pronto e funcional.

## 1. Planejamento antes da configuração

```text
/nl-wordpress-site-planning Planeje um site para [marca e público].
O objetivo é [objetivo]. Quero Início, Sobre e Contato.
Não invente apresentação, serviços, canais ou links; registre pendências.
```

Revise marca, público, conteúdo, navegação, contato e direitos de imagem. Aprove o mapa e mantenha pendências explícitas; é possível começar sem WordPress instalado.

### Copy e handoff para o designer

```text
/nl-wordpress-site-copy Use o planejamento aprovado para redigir Início,
Sobre e Contato. Prepare copy por seção, navegação, imagens e pendências
em um handoff para design, sem inventar informações ou destinos.
```

Revise os arquivos em `outputs/<projeto>/copy/` e aprove a copy antes do mockup. A skill `nl-copywriting` é voltada a peças curtas; `nl-landing-page` e `nl-sales-page` atendem páginas de conversão ou venda, não substituem o pacote institucional.

### Mockup no Figma e artes no Canva

```text
/nl-figma-site-design Use o handoff aprovado para planejar os mockups
desktop e mobile. Confira minha conexão, apresente arquivo e destino
para minha aprovação e não publique o site.

/nl-canva-site-creatives Prepare briefings para as imagens aprovadas no
handoff e apresente as propostas antes de gerar ou exportar.
```

O Figma serve para mockups editáveis; Canva pode auxiliar com imagens e identidade. As ferramentas, edição, exportação, planos e créditos dependem da conta e do host. Escolha o arquivo e, se necessário, a equipe Figma. Autorize separadamente o envio de conteúdo compartilhável, a criação ou edição e a exportação; não envie dados sensíveis, conteúdo confidencial ou código. Links de mockups e imagens exportadas não são JSON Elementor. Quando não houver acesso, use o handoff local e registre o bloqueio.

### Design system e páginas geradas localmente

```text
/nl-design-system-creator Use a copy e os wireframes para propor um design
system independente de plataforma. Aguarde minha aprovação.

/nl-elementor-page-builder Use o design system aprovado e a copy para gerar
templates Elementor localmente. Não acesse nem altere meu WordPress.
```

O design system precisa de revisão e aprovação explícita antes da compilação. O [guia do compilador](../skills/nl-elementor-page-builder/references/uso.md) documenta contratos, dependência, comandos e importação manual. A versão inicial traduz títulos, parágrafos, botões, cores, tipografia e padding responsivo básico; ela não configura breakpoints globais nem layouts avançados. Esses pontos exigem revisão e ajustes. Gerar um JSON não comprova sua importação nem publica uma página.

## 2. Diagnóstico e perfil de plugins

```text
/nl-wordpress-environment-analysis Analise meu WordPress autorizado em [URL],
em leitura. Avalie Elementor, Essential Addons, Royal Addons, SynapseWP e o tema ativo.
```

Faça login diretamente, sem compartilhar credenciais. Confira versão real do WordPress e requisitos atuais; o exemplo analisado usava **7.1.5**, não 7.5.1, e isso não estabelece um requisito universal. Em seguida:

```text
/nl-wordpress-environment-setup Use o diagnóstico do projeto e prepare o perfil
Elementor, Essential Addons, Royal Addons e SynapseWP. Mostre o lote de instalações
e ativações necessário para minha aprovação; preserve os componentes existentes.
```

O perfil propõe os quatro plugins para aprovação; você pode retirar itens do lote. Ele não instala automaticamente. Elementor é dependência dos complementos, incluindo SynapseWP. Confira compatibilidade, sobreposição de funções e backup; em produção, use homologação e backup recuperável. SynapseWP informa que a importação exige a capacidade `unfiltered_html`; não a habilite nem contorne restrições para forçar a operação. Instalar o plugin não autoriza importar páginas. Escolha um único builder para cada função, sem desativar plugins ou trocar o tema sem autorização específica.

## 3. Preparar o starter editável

```text
/nl-wordpress-site-starter Use o planejamento aprovado e adapte a base
institucional da skill para meu projeto. Prepare Início, Sobre e Contato,
mais header e footer separados, em arquivos novos. Não importe nem publique.
```

A base acompanha `nl-wordpress-site-starter` em `assets/institucional/`: cinco JSONs Elementor nativos, com textos de pendência. O [guia da base](../skills/nl-wordpress-site-starter/assets/institucional/README.md) explica a preparação. Troque ou remova todos os placeholders e adapte seções, identidade, links e contatos confirmados. O projeto visual de referência inclui formulário e menu mobile; a base não os implementa. Planeje e teste esses recursos à parte. O starter não copia automaticamente conteúdo de outro projeto e não substitui os modelos originais.

Para gerar páginas a partir de copy e mockups aprovados, ou adaptar a base, use:

```text
/nl-wordpress-page-json Crie JSON Elementor para cada página aprovada,
um lote SynapseWP para páginas novas em rascunho e um manual de importação
manual no projeto. Não acesse nem altere meu WordPress.
```

Após revisão local, prepare o lote SynapseWP de três páginas novas em rascunho usando os comandos do guia da base ou a skill de JSON. Prepare outro ZIP, exclusivo para os dois componentes da biblioteca Elementor. Não confunda esses arquivos com um kit de site inteiro. O [modelo de manual de importação](../skills/nl-wordpress-page-json/references/importacao-manual.md) documenta as alternativas; o manual de cada projeto deve listar seus arquivos e pendências reais.

## 4. Importar e verificar

1. Confirme backup, acesso, slugs e conteúdo existente; autorize especificamente criar as três páginas em rascunho. Use `nl-wordpress-elementor-import` e verifique títulos, slugs efetivos, Full Width, edição, avisos e prévias. Se o SynapseWP não estiver disponível, não alegue importação: instale somente com aprovação ou use o fluxo manual.
2. Autorize separadamente a importação dos dois itens para a biblioteca. **O Elementor pode salvá-los com status publicado**, sem que sejam header/footer globais; se isso não for autorizado, não importe pelo caminho nativo. O ZIP pode ter resultado parcial: confira os dois itens e não reimporte o lote inteiro por padrão.
3. Com nova autorização, crie modelos **novos** no Theme Builder do Essential Addons e tente inserir os componentes de **Meus modelos**, sem configurações de página. Salve como rascunho quando suportado; se não for possível, pare. Não altere o header existente nem presuma que os componentes importados sejam globais. Veja o [procedimento e limitações](site-wordpress-canva.md#header-e-footer-editáveis-na-biblioteca-elementor).
4. Antes de publicar, use as skills de revisão, acessibilidade, contato e operação descritas abaixo. A base não comprova conformidade ou fidelidade visual. Elementor Canvas pode ocultar componentes globais.
5. Somente após revisão e autorizações separadas, publique páginas e modelos aprovados, configure página inicial, menu e condições globais. Verifique o resultado público; mantenha o registro de pendências e do que efetivamente foi feito.

## 5. Revisão, contato e operação

Use as skills conforme o estágio do projeto; não é necessário esperar a publicação para planejar operação ou contato:

```text
/nl-wordpress-content-review Revise as páginas e modelos contra o planejamento.
Liste placeholders, destinos, objetivos e mudanças não aprovadas; não publique.

/nl-wordpress-accessibility-review Compare os rascunhos com o projeto visual
em desktop e celular; teste contraste, teclado e leitor de tela quando disponível.
Informe testes não realizados, sem afirmar conformidade.

/nl-wordpress-operations-recovery Planeje backup, restauração em homologação,
atualizações e monitoramento. Não execute operações sem minha autorização.

/nl-wordpress-contact-integration Avalie o canal de contato e proponha teste
com destinatário controlado. Não envie mensagens nem configure sem autorização.
```

Revisão não aprova automaticamente alterações ou publicação. Testar envio requer autorização explícita e confirmação de recebimento; backup informado não comprova restauração. Registre evidências e itens não testados. Continue usando as skills de design e importação quando apropriado.

## Atualizar a instalação das skills

As alterações do toolkit não são sincronizadas automaticamente com outros projetos. Revise as diferenças e use o [procedimento de atualização](../README.md#atualização-conflitos-e-remoção) somente no workspace escolhido; ele faz backup de pastas substituídas. Inicie nova sessão após atualizar.

