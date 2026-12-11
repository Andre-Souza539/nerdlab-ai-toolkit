# Nerdlab AI Toolkit

Biblioteca open source de workflows reutilizáveis para IA generativa. A primeira coleção ajuda infoprodutores a desenvolver, comunicar e lançar produtos digitais. As skills são instruções, não garantias de resultados.

## Como funciona

Uma **skill** é uma pasta com um arquivo `SKILL.md`, contendo instruções para uma tarefa, e, quando necessário, recursos adicionais. O agente pode usá-la para orientar seu trabalho; ele não executa uma aplicação independente nem garante que todas as respostas estejam corretas.

As skills originais ficam em `skills/`. O instalador copia a coleção para um **workspace de destino**: a pasta do projeto que você abrirá na ferramenta de IA. As cópias são independentes dos originais e ficam disponíveis naquele workspace, não globalmente.

## Instalação

### 1. Prepare o ambiente

1. Obtenha uma cópia do toolkit pelo [repositório no GitHub](https://github.com/Andre-Souza539/nerdlab-ai-toolkit), baixando e extraindo seus arquivos ou clonando com Git.
2. Instale [Python 3.9 ou superior](https://www.python.org/downloads/). Confirme no terminal:

   ```powershell
   python --version
   ```

   No Windows, se `python` não for reconhecido, tente `py --version` e use `py` no lugar de `python` nos comandos abaixo. Os exemplos de terminal usam PowerShell no Windows; no macOS ou Linux, pode ser necessário usar `python3` e trocar `\` por `/` nos caminhos dos comandos.
3. Escolha uma pasta **já existente** para usar como workspace, por exemplo uma pasta de trabalho para seu produto digital. Ela pode ser diferente da pasta que contém o toolkit. O instalador cria as subpastas necessárias dentro dela.
4. Abra um terminal na pasta que contém este README e `scripts/`. Por exemplo, no PowerShell:

   ```powershell
   cd "C:\caminho\para\nerdlab-ai-toolkit"
   ```

   Substitua os caminhos dos exemplos pelos seus. As aspas permitem caminhos com espaços. A instalação não requer as dependências de desenvolvimento.

### 2. Escolha a plataforma e instale

Execute o comando correspondente no terminal, substituindo o caminho pelo workspace existente:

**GitHub Copilot no VS Code**

```powershell
python scripts\install.py --platform copilot --workspace "C:\caminho\para\meu-projeto"
```

As skills serão copiadas para `meu-projeto/.github/skills/`. Abra **meu-projeto** no VS Code, não apenas a pasta do toolkit, para usá-las nesse workspace.

**Google Antigravity ou OpenAI Codex**

```powershell
python scripts\install.py --platform agents --workspace "C:\caminho\para\meu-projeto"
```

As skills serão copiadas para `meu-projeto/.agents/skills/`, localização usada por ambas as plataformas nas superfícies documentadas. Abra ou use **meu-projeto** na ferramenta escolhida. No Antigravity remoto, arquivos disponíveis apenas localmente não são automaticamente compartilhados.

Para usar o Copilot **e** o Codex ou Antigravity no mesmo workspace, execute os dois comandos: eles criam cópias em locais diferentes. O instalador copia todas as skills, incluindo eventuais recursos; ele não seleciona skills individuais e não instala em nível global. Consulte [compatibilidade](docs/compatibilidade.md) para locais pessoais e detalhes de cada superfície.

**ChatGPT e outros agentes**

O instalador não configura o ChatGPT. Para uma alternativa manual no ChatGPT, abra no toolkit o `SKILL.md` da tarefa desejada, copie seu conteúdo para uma conversa e peça ao ChatGPT que siga aquelas instruções. Você também pode usar arquivos e instruções de um projeto no ChatGPT, conforme os recursos disponíveis na sua conta. Se uma skill tiver recursos adicionais, forneça também os necessários.

Essa alternativa não cria um comando slash nem garante carregamento automático ou progressivo. Em superfícies que oferecem skills nativas, elas podem ser selecionadas com `@`; a disponibilidade e a instalação dependem da superfície. Para outros agentes compatíveis com Agent Skills, copie a pasta inteira da skill para o local indicado pela documentação do fornecedor e siga suas instruções de descoberta.

### 3. Confira a instalação

Abra o workspace de destino na plataforma e inicie uma nova sessão. Verifique se a pasta correspondente contém diretórios como `nl-product-idea/`, com `SKILL.md` dentro. No VS Code, use **Chat: Open Customizations** e consulte **Skills**, ou confira o menu exibido ao digitar `/` no chat.

Se a skill não aparecer, confirme que:

- o workspace aberto é o mesmo passado em `--workspace`;
- você usou `copilot` para `.github/skills/` ou `agents` para `.agents/skills/`;
- a superfície, versão e configuração da ferramenta oferecem suporte a skills; inicie outra sessão ou reinicie a ferramenta se necessário;
- no uso remoto, os arquivos estão acessíveis à sessão remota.

## Utilização

1. Escolha uma tarefa no [catálogo](#catálogo) e revise a skill e seus recursos.
2. Em uma nova conversa no workspace instalado, invoque a skill conforme a plataforma.
   Convenção do toolkit: usar namespace Nerdlab com prefixo `nl-` para reduzir colisões com comandos padrão (equivalente prático de `nl:<skill>`).

   > Observação: o padrão Agent Skills usa nomes com letras minúsculas e hífens; por isso o namespace operacional é `nl-` em vez de `nl:<skill>`.

   Invoque conforme a plataforma:

   | Plataforma | Exemplo de invocação |
   | --- | --- |
   | Copilot no VS Code | `/nl-product-idea` no chat; selecione a skill no menu. |
   | Antigravity | `/nl-product-idea` nas superfícies que oferecem esse comando. |
   | Codex | Selecione `$nl-product-idea` ou consulte `/skills`; não presuma que `/nl-product-idea` exista. |
   | ChatGPT | Selecione a skill com `@` onde disponível, ou cole suas instruções manualmente. |

   Algumas ferramentas também selecionam skills automaticamente pelo contexto. A forma de invocação e a disponibilidade variam por versão, conta e superfície.
3. Acrescente contexto ao pedido. Por exemplo, no Copilot ou Antigravity:

   ```text
   /nl-product-idea Tenho experiência em fotografia e quatro semanas disponíveis.
   Quero criar um produto para iniciantes no Brasil, com orçamento limitado.
   Proponha opções e um teste simples para validar a demanda.
   ```

   Para o Codex, selecione `$nl-product-idea` e forneça o mesmo contexto. Na alternativa manual do ChatGPT, cole primeiro as instruções da skill e depois descreva a tarefa.
4. Responda às perguntas do agente, revise as hipóteses e verifique dados e fontes. Quando a tarefa depender de pesquisa atual, confirme se a ferramenta tem acesso às fontes; sem acesso, peça um plano de pesquisa em vez de aceitar dados não verificados.

Você pode encadear tarefas: use `nl-product-idea` para explorar opções, `nl-market-research` para investigar a demanda, `nl-course-outline` para estruturar o curso e `nl-launch-plan` para planejar o lançamento. Leve o resultado revisado de uma etapa à próxima; veja o [fluxo de exemplo](examples/fluxo-produto.md). Ao concluir uma etapa que serve de pré-requisito para outra, o retorno deve indicar o próximo passo: pendências a resolver ou a próxima skill recomendada e o material a levar. Essa indicação não executa a skill seguinte nem autoriza alterações.

### Diagnóstico de WordPress

Use `nl-wordpress-environment-analysis` para inventariar plugins e temas de um site que você está autorizado a administrar e receber recomendações. A skill deve priorizar coleta por inventário/export local, com WP-CLI em modo leitura quando disponível e autorizado, e evitar dependência de navegação interativa para concluir o diagnóstico. Se o próximo objetivo for preparar o ambiente, o retorno indica `nl-wordpress-environment-setup` como próxima etapa e lista os relatórios e pendências necessários; isso não autoriza instalações. Por exemplo, no Copilot ou Antigravity:

```text
/nl-wordpress-environment-analysis Quero analisar meu WordPress em https://exemplo.com.
O objetivo é criar páginas de produtos digitais; tenho autorização para acessar o painel.
```

Informe a URL de login se for personalizada. Em uma plataforma com navegador interativo e sessão compartilhada, o agente pode abrir a página para você autenticar diretamente; **não envie senhas ou códigos ao chat**. Caso isso não seja possível, forneça uma lista ou capturas das telas de plugins e temas, ocultando dados sensíveis. O diagnóstico é somente leitura: recomendações não instalam ou alteram componentes. No Codex, selecione `$nl-wordpress-environment-analysis`; no ChatGPT, siga a alternativa de uso disponível na sua superfície.

Em desenvolvimento local, HTTP é aceito em `localhost`, `127.0.0.1` e `[::1]`, com a porta da instalação; não é necessário configurar HTTPS apenas para executar o diagnóstico:

```text
/nl-wordpress-environment-analysis Analise http://localhost:9999 em modo somente leitura.
Tenho autorização; farei login diretamente no navegador integrado.
O objetivo é apresentar cursos e criar páginas editáveis com Elementor.
```

Para sites remotos, use HTTPS. A ferramenta de navegador precisa alcançar a instalação: em um agente remoto, `localhost` pode apontar para outra máquina. Se houver bloqueio de rede ou de permissões, o agente deve informá-lo sem contorná-lo, em vez de atribuí-lo à ausência de HTTPS local.

Para recomendações de plugins, priorize opções gratuitas e sem paywall. Quando não houver alternativa viável, registre a lacuna em [ideias-ferramentas/](/E:/projects/nerdlab-ai-toolkit/ideias-ferramentas) para desenvolvimento futuro, em vez de forçar dependências pagas.

### Site profissional e cursos

Use `nl-wordpress-site-starter` para seguir do briefing e diagnóstico até conteúdo e modelos locais, antes de criar as landing pages. O fluxo prioriza geração de JSONs importáveis (sem montar páginas no navegador). A skill pode propor imagens com Canva, se o MCP estiver conectado e autorizado. Veja o [passo a passo para WordPress e Canva](docs/site-wordpress-canva.md), com exemplo de pedido, configuração e limitações.

Para começar antes da configuração técnica, use `nl-wordpress-site-planning` e `nl-wordpress-site-copy`. O [workflow WordPress do zero](docs/workflow-wordpress-zero.md) apresenta copy e handoff para design, mockups no Figma, artes no Canva, JSONs Elementor e importação manual, além das autorizações necessárias.

### Onde ficam os resultados

A pasta [outputs/](outputs/README.md) organiza os arquivos produzidos para cada projeto. Quando tiver acesso de escrita ao toolkit, o agente pode salvar o diagnóstico e as sugestões em `outputs/<projeto>/analises/` e os conteúdos criados pelas skills `nl-landing-page` e `nl-sales-page` em `outputs/<projeto>/paginas/`. Informe ao agente o caminho da pasta do toolkit quando estiver usando a skill em outro workspace; sem acesso aos arquivos, ele pode entregar o conteúdo no chat.

Os arquivos Markdown são destinados à revisão e à cópia manual. Você também pode solicitar HTML para adaptar e inserir manualmente, por exemplo, em um widget HTML do Elementor. Nenhum desses formatos é automaticamente um template nativo editável do Elementor ou garante importação direta; revise conteúdo, links e funcionalidades antes da publicação.

Os resultados em `outputs/` são ignorados pelo Git, mas isso não protege seu conteúdo contra acesso, sincronização ou compartilhamento. Não salve credenciais nem dados pessoais desnecessários. Para evitar perda de trabalho, as skills devem usar outro nome quando um arquivo já existir.

### Atualização, conflitos e remoção

O atualizador usa a **cópia local** do toolkit; ele não baixa alterações da internet. Primeiro obtenha ou atualize essa cópia com segurança. Se ela for um clone Git com árvore limpa, você pode usar `git pull --ff-only`; não descarte alterações locais.

No terminal, a partir da pasta do toolkit atualizado, gere a prévia:

```powershell
python scripts\update.py --platform copilot --workspace "C:\caminho\para\meu-projeto"
```

Use `--platform agents` para Codex ou Antigravity. Revise as skills novas, alteradas e inalteradas; o script não sabe se uma pasta com o mesmo nome pertence ao toolkit ou foi criada por você. Para aplicar **somente após revisar**:

```powershell
python scripts\update.py --platform copilot --workspace "C:\caminho\para\meu-projeto" --apply
```

O comando adiciona skills novas e substitui pastas alteradas inteiras, inclusive personalizações. Antes de cada substituição, move a pasta antiga para `.nerdlab-ai-toolkit-backups/` no workspace e informa o caminho; skills sem alteração ou sem correspondente na fonte permanecem intactas. Para recuperar uma personalização, compare o backup e copie os arquivos desejados de volta. O backup pode conter dados privados: não o publique; adicione-o ao `.gitignore` do workspace se necessário. Inicie uma nova sessão após a atualização.

Se uma falha ocorrer durante a aplicação, pode haver uma atualização parcial; confira os caminhos exibidos e restaure as pastas necessárias do backup antes de tentar novamente. O script exige que a instalação de destino já exista e contenha pelo menos uma skill com nome presente na fonte.

- **Instalação inicial:** o instalador não sobrescreve destinos existentes. Para uma instalação já existente, use o atualizador acima ou copie uma skill manualmente após revisar conflitos.
- **Comando slash:** `/update` não é um comando universal das plataformas e o toolkit ainda não disponibiliza uma skill com esse nome. Use o terminal para atualizar.
- **Desinstalar:** no workspace de destino, identifique e remova somente os diretórios de skills do toolkit que não deseja manter dentro de `.github/skills/` ou `.agents/skills/`. Não remova skills de outros projetos ou suas personalizações sem antes preservá-las.

Antes de usar qualquer skill, revise suas instruções e eventuais recursos. A instalação não altera as skills originais.

## Catálogo

### Estratégia e pesquisa

| Skill | Resultado principal |
| --- | --- |
| [nl-product-idea](skills/nl-product-idea/SKILL.md) | Hipóteses de produtos e teste inicial |
| [nl-market-research](skills/nl-market-research/SKILL.md) | Pesquisa de mercado com fontes e lacunas |
| [nl-competitor-analysis](skills/nl-competitor-analysis/SKILL.md) | Comparação fundamentada de concorrentes |
| [nl-persona](skills/nl-persona/SKILL.md) | Persona e hipóteses para validação |
| [nl-pricing](skills/nl-pricing/SKILL.md) | Cenários de preço e economia básica |

### Conteúdo e marketing

| Skill | Resultado principal |
| --- | --- |
| [nl-course-outline](skills/nl-course-outline/SKILL.md) | Currículo orientado a resultados |
| [nl-video-script](skills/nl-video-script/SKILL.md) | Roteiro de vídeo por blocos |
| [nl-copywriting](skills/nl-copywriting/SKILL.md) | Peça de copy para canal e objetivo |
| [nl-landing-page](skills/nl-landing-page/SKILL.md) | Estrutura e conteúdo de landing page |
| [nl-sales-page](skills/nl-sales-page/SKILL.md) | Página de vendas com oferta e objeções |
| [nl-email-campaign](skills/nl-email-campaign/SKILL.md) | Sequência de emails |
| [nl-ad-creative](skills/nl-ad-creative/SKILL.md) | Conceitos e textos para anúncios |
| [nl-launch-plan](skills/nl-launch-plan/SKILL.md) | Plano de lançamento e métricas |
| [nl-launch-checklist](skills/nl-launch-checklist/SKILL.md) | Checklist com responsáveis e critérios |
| [nl-launch-review](skills/nl-launch-review/SKILL.md) | Retrospectiva baseada em dados |

### Tecnologia e design para WordPress

| Skill | Resultado principal |
| --- | --- |
| [nl-wordpress-environment-analysis](skills/nl-wordpress-environment-analysis/SKILL.md) | Inventário e avaliação de plugins e temas WordPress |
| [nl-wordpress-environment-setup](skills/nl-wordpress-environment-setup/SKILL.md) | Preparação e instalação de plugins aprovados |
| [nl-wordpress-site-planning](skills/nl-wordpress-site-planning/SKILL.md) | Planejamento de conteúdo, identidade e navegação |
| [nl-wordpress-site-copy](skills/nl-wordpress-site-copy/SKILL.md) | Copy institucional e handoff para design |
| [nl-figma-site-design](skills/nl-figma-site-design/SKILL.md) | Mockups editáveis a partir de briefing aprovado |
| [nl-wordpress-page-json](skills/nl-wordpress-page-json/SKILL.md) | JSONs de páginas e manual de importação |
| [nl-wordpress-site-starter](skills/nl-wordpress-site-starter/SKILL.md) | Jornada guiada para criar a base de um site profissional |
| [nl-wordpress-content-review](skills/nl-wordpress-content-review/SKILL.md) | Revisão de conteúdo e prontidão para publicação |
| [nl-wordpress-accessibility-review](skills/nl-wordpress-accessibility-review/SKILL.md) | Revisão visual, responsiva e de acessibilidade |
| [nl-wordpress-operations-recovery](skills/nl-wordpress-operations-recovery/SKILL.md) | Plano de operação, backup e recuperação |
| [nl-wordpress-contact-integration](skills/nl-wordpress-contact-integration/SKILL.md) | Planejamento e teste controlado de contato |

Cada diretório em `skills/` é a fonte de verdade. A cópia instalada é um snapshot: após mudanças, use o atualizador ou atualize-a manualmente. Recursos opcionais ficam dentro da própria skill e são carregados sob demanda. Veja [arquitetura](docs/arquitetura.md), [padrão de skills](docs/padrao-skills.md) e [exemplo](examples/fluxo-produto.md).

## Validação e contribuição

Para validar frontmatter YAML e executar testes locais:

```powershell
python -m pip install -r requirements-dev.txt
python scripts\validate.py
python -m unittest discover -s tests -v
```

O validador verifica um subconjunto documentado da especificação; quando disponível, use também `skills-ref validate` em cada diretório de skill. Verificações estruturais não avaliam a qualidade das respostas de modelos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md).

Licença: [MIT](LICENSE). Não envie informações confidenciais a um serviço sem autorização; verifique políticas de privacidade, direitos e alegações antes de publicar conteúdo gerado.

