# Do site profissional às landing pages

Este roteiro usa o WordPress existente e prioriza uma base simples antes de páginas de venda. A skill orienta e pode operar ferramentas disponíveis; ela não é uma aplicação que garante acesso ao painel, criação de arquivos ou publicação.

Para começar pelo planejamento e usar a base institucional editável de três páginas, consulte também o [workflow WordPress do zero](workflow-wordpress-zero.md).

## 1. Prepare o workspace

Instale as skills conforme o [README](../README.md#instalação). Se já instalou uma versão anterior, copie a pasta inteira `skills/nl-wordpress-site-starter/` para `.github/skills/` no workspace do Copilot ou `.agents/skills/` para Codex/Antigravity. Não sobrescreva uma pasta existente sem revisar suas alterações. Inicie uma nova sessão.

Tenha em mãos URL do site, URL de login personalizada se houver, confirmação de que você tem autorização, situação do backup, identidade profissional, público e objetivos. O usuário faz login no navegador: nunca compartilhe senha ou código no chat. Sem navegador compartilhado, a skill explica o que fazer manualmente.

## 2. Inicie a jornada

No Copilot ou Antigravity, selecione a skill no menu de `/` e envie, por exemplo:

```text
/nl-wordpress-site-starter Quero montar a base do meu site profissional no WordPress.
Quero apresentar meu trabalho e três cursos em preparação: desenvolvimento Java,
IA para infoprodutores e WordPress com IA. Tenho autorização para administrar o site.
Faça perguntas essenciais, analise o ambiente e me guie passo a passo.
Prefiro Elementor e Hello Elementor quando estiverem disponíveis.
Salve os resultados na pasta outputs do toolkit.
```

No Codex, selecione `$nl-wordpress-site-starter`; em outras plataformas, siga a forma de invocação descrita na [compatibilidade](compatibilidade.md). Informe a localização do toolkit se a sessão estiver em outro workspace.

A skill conduz briefing, diagnóstico, plano do site, conteúdo, imagens opcionais, rascunhos, revisão e publicação. Você confirma o plano e autoriza separadamente cada conjunto de alterações, como criar rascunhos, enviar mídia, publicar e modificar menu ou página inicial. Um site existente não deve ser substituído sem sua aprovação. Se houver homologação, prefira começar por ela.

Os resultados podem ser salvos em `outputs/<projeto>/`: `briefing.md`, `andamento.md`, `paginas/inicio.md`, `paginas/sobre.md`, `paginas/cursos.md` e `imagens/briefings.md`. São criados conforme o progresso e sem sobrescrever arquivos existentes. Sem acesso local, peça o conteúdo no chat. O progresso distingue planejamento, rascunho e publicação verificada.

### Preparar plugins e temas após o diagnóstico

Com a nova skill `nl-wordpress-environment-setup` disponível no workspace, indique a pasta de análises e as ferramentas desejadas. Ela confere o diagnóstico e o estado atual, prepara um lote para uma única aprovação e tenta instalar os itens aprovados usando o painel disponível. Instalação de tema e mudança do tema ativo são ações distintas; esta última exige confirmação separada. Recomendações condicionais continuam sendo escolhas, não instalações automáticas.

```text
/nl-wordpress-environment-setup Use outputs/meu-site/analises/ para preparar
meu WordPress autorizado para páginas editáveis no Elementor. Confira o que
já está instalado, identifique dependências e apresente um lote de instalação
e ativação para minha aprovação. Preserve o tema ativo até eu autorizar a troca.
```

Uma aprovação em lote não significa que o painel ofereça um botão de instalação em lote: a skill pode executar os itens em sequência. O resultado depende de acesso, permissões e verificação no WordPress. Atualizações, exclusões e modificações de páginas não estão incluídas.

### Converter um projeto do Stitch e importar

Disponibilize `nl-elementor-site-design` e `nl-wordpress-elementor-import` no workspace. Comece por uma página para verificar fidelidade e editabilidade antes de converter o restante:

```text
/nl-elementor-site-design Converta a página Início do projeto em
<caminho-do-template> em containers e widgets Elementor editáveis.
Separe header e footer como componentes globais, preserve o design e gere
JSON Elementor, JSON SynapseWP em rascunho e relatório de pendências.
Use Full Width. Não monte a página no navegador nem altere o WordPress.
```

O conversor SynapseWP recebe um JSON Elementor já criado; não converte HTML automaticamente. A skill orienta o agente a interpretar o HTML e construir os widgets. Inspecione as seções, links e imagens do JSON e as pendências, sem assumir que renderização e funcionalidades foram verificadas.

Para testar a importação, solicite:

```text
/nl-wordpress-elementor-import Importe o JSON SynapseWP gerado para Início
no WordPress autorizado como uma nova página em rascunho. Use o navegador
somente para verificar pré-requisitos, importar e conferir o resultado.
Não altere o header existente nem publique.
```

Faça login diretamente e autorize o lote de rascunhos. Revise avisos e edição no Elementor, comparando o original e a prévia em desktop e celular. Depois de validar a primeira página, peça à skill de design para gerar as demais e à skill de importação para importá-las.

### Header e footer editáveis na biblioteca Elementor

Peça à `nl-wordpress-site-starter` para interpretar o projeto visual e preparar dois templates de página Elementor, apenas com os componentes editáveis de header e footer. Ela pode gerar um ZIP com os dois JSONs na raiz usando seu script `elementor_library_bundle.py`; os arquivos individuais continuam disponíveis. O exemplo em `outputs/nerdlab-modelos-header-footer/` ilustra esse formato e não deve ser copiado como design de outro projeto. O ZIP é da biblioteca de modelos, não um kit de site ou lote SynapseWP.

Teste primeiro em homologação, com backup e Elementor e Essential Addons disponíveis. Revise arquivos, conteúdo, links, mídia e widgets. O importador nativo pode salvar os itens da biblioteca com status **publicado**, conforme as permissões; isso não ativa header/footer no site, mas exige sua autorização explícita. Sem ela, não execute a importação por esse caminho.

Com autorização, abra **Modelos > Modelos salvos > Importar modelos** ou **Biblioteca > Meus modelos > Importar** no editor. Se a versão aceitar ZIP de múltiplos JSONs, selecione o ZIP; senão, importe cada JSON separadamente. Confira os dois itens, seus status e edição individual: importação em ZIP pode ser parcial. Se apenas um faltar, não reimporte o lote inteiro; investigue o erro e evite duplicatas.

Para usar os componentes, autorize separadamente a criação de novos modelos no **Essential Addons > Theme Builder > Add New Template**. Crie um Header e um Footer e, no editor de cada um, tente inserir o modelo correspondente via **Biblioteca > Meus modelos**, sem aplicar configurações de página. Salve como rascunho se disponível e confira conteúdo editável, imagens, links e prévias desktop/mobile. A inserção copia o conteúdo; alterações posteriores na biblioteca não sincronizam automaticamente. A disponibilidade depende das versões: se a inserção ou o salvamento em rascunho não funcionar, interrompa e registre a limitação.

Modelos da biblioteca não são automaticamente modelos globais do Essential Addons. Preserve os modelos existentes: não publique os novos nem configure condições de exibição sem autorização separada. Páginas Elementor Canvas podem ocultar os modelos globais; teste o layout na instalação real. Veja a [documentação Elementor](https://elementor.com/help/adding-templates/) e o [guia do Theme Builder Essential Addons](https://essential-addons.com/docs/ea-header-and-footer-builder/).

## 3. Imagens opcionais com Canva

O [Canva MCP](https://www.canva.dev/docs/apps/mcp/) permite gerar imagens e designs, e exportar resultados, conforme ferramentas disponíveis, permissões e plano. Não há servidor Canva conectado ou autenticado automaticamente pelo toolkit.

Para um assistente que já oferece integração Canva, siga o [guia oficial de conexão](https://www.canva.com/help/mcp-agent-setup/) e autorize sua conta. Para configurar um cliente MCP próprio:

1. Crie um app no [Canva Developer Portal](https://www.canva.com/developers/apps), escolha **Outside Canva** e habilite **Canva MCP**.
2. Configure as URLs de redirecionamento exigidas pelo cliente e as credenciais OAuth conforme a [documentação oficial](https://www.canva.dev/blog/developers/canva-mcp-ga/). Guarde o segredo no mecanismo seguro suportado pelo cliente, nunca no chat, no repositório ou em configuração compartilhada. Cada usuário autentica sua própria conta.
3. No cliente compatível, adicione o servidor HTTP/Streamable HTTP `https://api.canva.com/connect/v1/mcp`. No VS Code, abra **Chat: Open Customizations > MCP Servers > Add Server** no harness pretendido e siga as opções de OAuth adequadas. Consulte a [referência do VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration): os formatos e opções de autenticação variam entre Copilot e Local. Um cliente que não suporte os requisitos OAuth do Canva pode precisar de uma integração própria ou do conector oficial; adicionar apenas a URL não garante conexão.
4. Autentique-se no Canva quando solicitado, revise permissões e confirme que as ferramentas aparecem na sessão. Peça um teste pequeno de geração ou exportação; somente considere a conexão funcional após receber o resultado. Se o cliente usar CIMD em vez de segredo, o Canva informa que o registro do redirect URI passa por uma lista de espera.

Depois, peça por exemplo: “Crie uma imagem de destaque profissional e três imagens para os cartões dos cursos a partir dos briefings. Mostre os links e exporte somente após minha aprovação.” Não envie informações confidenciais. Respeite direitos de uso e verifique licenças antes de publicar; elementos premium podem exigir plano ou licença. Se o MCP não estiver disponível, use os briefings manualmente no Canva.

## 4. Revise e coloque a base no ar

No WordPress, crie as páginas aprovadas como rascunho, monte suas seções no Elementor e revise a prévia. Os arquivos Markdown servem para copiar textos; HTML, quando solicitado, pode ser adaptado e inserido manualmente em um widget HTML, mas não é um template nativo editável do Elementor. Não importe kits ou templates sem revisar o que será alterado: uma importação pode incluir conteúdo, configurações ou plugins.

Quando a base estiver aprovada, publique as páginas necessárias, configure a página inicial estática e o menu e teste o site público. Essas ações alteram o site e devem ser feitas pelo usuário ou pelo agente com autorização explícita. Consulte [páginas no WordPress](https://wordpress.org/documentation/article/create-pages/), [página inicial estática](https://wordpress.org/documentation/article/create-a-static-front-page/) e [templates do Elementor](https://elementor.com/help/adding-templates/).

## 5. Evolua cada curso

Comece por um curso de cada vez:

1. Use `nl-course-outline` para definir os módulos e a transformação pretendida.
2. Use `nl-landing-page` para captar interesse ou `nl-sales-page` para uma oferta com preço e condições definidos. Não anuncie vendas ou inscrições inexistentes.
3. Revise o conteúdo e os assets, monte a página como rascunho e aprove sua publicação separadamente.
4. Atualize os links dos cartões de curso apenas quando os destinos estiverem disponíveis.

No Copilot ou Antigravity, por exemplo:

```text
/nl-landing-page Crie uma página de interesse para meu curso de Java iniciante.
O curso ainda está em preparação; não invente preço, data ou depoimentos.
Salve o conteúdo no projeto e marque como pendente o destino do CTA.
```

