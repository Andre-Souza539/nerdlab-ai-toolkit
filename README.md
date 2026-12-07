# Nerdlab AI Toolkit

Biblioteca open source de workflows reutilizáveis para IA generativa. A primeira coleção ajuda infoprodutores a desenvolver, comunicar e lançar produtos digitais. As skills são instruções, não garantias de resultados.

## Como funciona

Uma **skill** é uma pasta com um arquivo `SKILL.md`, contendo instruções para uma tarefa, e, quando necessário, recursos adicionais. O agente pode usá-la para orientar seu trabalho; ele não executa uma aplicação independente nem garante que todas as respostas estejam corretas.

As skills originais ficam em `skills/`. O instalador copia a coleção para um **workspace de destino**: a pasta do projeto que você abrirá na ferramenta de IA. As cópias são independentes dos originais e ficam disponíveis naquele workspace, não globalmente.

## Instalação

### 1. Prepare o ambiente

1. Obtenha uma cópia do toolkit, por exemplo baixando e extraindo seus arquivos. Se tiver o endereço do repositório, também pode cloná-lo com Git. Este projeto ainda não informa uma URL pública de download.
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

Abra o workspace de destino na plataforma e inicie uma nova sessão. Verifique se a pasta correspondente contém diretórios como `product-idea/`, com `SKILL.md` dentro. No VS Code, use **Chat: Open Customizations** e consulte **Skills**, ou confira o menu exibido ao digitar `/` no chat.

Se a skill não aparecer, confirme que:

- o workspace aberto é o mesmo passado em `--workspace`;
- você usou `copilot` para `.github/skills/` ou `agents` para `.agents/skills/`;
- a superfície, versão e configuração da ferramenta oferecem suporte a skills; inicie outra sessão ou reinicie a ferramenta se necessário;
- no uso remoto, os arquivos estão acessíveis à sessão remota.

## Utilização

1. Escolha uma tarefa no [catálogo](#catálogo) e revise a skill e seus recursos.
2. Em uma nova conversa no workspace instalado, invoque a skill conforme a plataforma:

   | Plataforma | Exemplo de invocação |
   | --- | --- |
   | Copilot no VS Code | `/product-idea` no chat; selecione a skill no menu. |
   | Antigravity | `/product-idea` nas superfícies que oferecem esse comando. |
   | Codex | Selecione `$product-idea` ou consulte `/skills`; não presuma que `/product-idea` exista. |
   | ChatGPT | Selecione a skill com `@` onde disponível, ou cole suas instruções manualmente. |

   Algumas ferramentas também selecionam skills automaticamente pelo contexto. A forma de invocação e a disponibilidade variam por versão, conta e superfície.
3. Acrescente contexto ao pedido. Por exemplo, no Copilot ou Antigravity:

   ```text
   /product-idea Tenho experiência em fotografia e quatro semanas disponíveis.
   Quero criar um produto para iniciantes no Brasil, com orçamento limitado.
   Proponha opções e um teste simples para validar a demanda.
   ```

   Para o Codex, selecione `$product-idea` e forneça o mesmo contexto. Na alternativa manual do ChatGPT, cole primeiro as instruções da skill e depois descreva a tarefa.
4. Responda às perguntas do agente, revise as hipóteses e verifique dados e fontes. Quando a tarefa depender de pesquisa atual, confirme se a ferramenta tem acesso às fontes; sem acesso, peça um plano de pesquisa em vez de aceitar dados não verificados.

Você pode encadear tarefas: use `product-idea` para explorar opções, `market-research` para investigar a demanda, `course-outline` para estruturar o curso e `launch-plan` para planejar o lançamento. Leve o resultado revisado de uma etapa à próxima; veja o [fluxo de exemplo](examples/fluxo-produto.md).

### Diagnóstico de WordPress

Use `wordpress-environment-analysis` para inventariar plugins e temas de um site que você está autorizado a administrar e receber recomendações. Por exemplo, no Copilot ou Antigravity:

```text
/wordpress-environment-analysis Quero analisar meu WordPress em https://exemplo.com.
O objetivo é criar páginas de produtos digitais; tenho autorização para acessar o painel.
```

Informe a URL de login se for personalizada. Em uma plataforma com navegador interativo e sessão compartilhada, o agente pode abrir a página para você autenticar diretamente; **não envie senhas ou códigos ao chat**. Caso isso não seja possível, forneça uma lista ou capturas das telas de plugins e temas, ocultando dados sensíveis. O diagnóstico é somente leitura: recomendações não instalam ou alteram componentes. No Codex, selecione `$wordpress-environment-analysis`; no ChatGPT, siga a alternativa de uso disponível na sua superfície.

### Onde ficam os resultados

A pasta [outputs/](outputs/README.md) organiza os arquivos produzidos para cada projeto. Quando tiver acesso de escrita ao toolkit, o agente pode salvar o diagnóstico e as sugestões em `outputs/<projeto>/analises/` e os conteúdos criados pelas skills `landing-page` e `sales-page` em `outputs/<projeto>/paginas/`. Informe ao agente o caminho da pasta do toolkit quando estiver usando a skill em outro workspace; sem acesso aos arquivos, ele pode entregar o conteúdo no chat.

Os arquivos Markdown são destinados à revisão e à cópia manual. Você também pode solicitar HTML para adaptar e inserir manualmente, por exemplo, em um widget HTML do Elementor. Nenhum desses formatos é automaticamente um template nativo editável do Elementor ou garante importação direta; revise conteúdo, links e funcionalidades antes da publicação.

Os resultados em `outputs/` são ignorados pelo Git, mas isso não protege seu conteúdo contra acesso, sincronização ou compartilhamento. Não salve credenciais nem dados pessoais desnecessários. Para evitar perda de trabalho, as skills devem usar outro nome quando um arquivo já existir.

### Atualização, conflitos e remoção

- **Atualizar:** obter uma versão nova do toolkit não atualiza automaticamente as cópias instaladas. Compare as cópias com os originais, preserve suas alterações e mova ou remova manualmente apenas as pastas instaladas que deseja substituir. Depois execute novamente o instalador.
- **Adicionar uma skill nova a uma instalação existente:** como o instalador exige que não haja conflitos na coleção inteira, você pode copiar manualmente a pasta completa da nova skill de `skills/` para `.github/skills/` ou `.agents/skills/` no workspace. Não sobrescreva uma pasta existente; inicie uma nova sessão para verificar a descoberta.
- **Conflitos:** se qualquer skill de mesmo nome já existir no destino, o instalador informa o conflito e não inicia as cópias. Ele instala a coleção inteira, portanto todos os conflitos precisam ser resolvidos antes de tentar novamente.
- **Falha durante a cópia:** erros de acesso ou de disco podem deixar uma instalação parcial. Inspecione as pastas criadas e resolva os conflitos antes de tentar novamente.
- **Desinstalar:** no workspace de destino, identifique e remova somente os diretórios de skills do toolkit que não deseja manter dentro de `.github/skills/` ou `.agents/skills/`. Não remova skills de outros projetos ou suas personalizações sem antes preservá-las.

Antes de usar qualquer skill, revise suas instruções e eventuais recursos. A instalação não altera as skills originais.

## Catálogo

| Skill | Resultado principal |
| --- | --- |
| [product-idea](skills/product-idea/SKILL.md) | Hipóteses de produtos e teste inicial |
| [market-research](skills/market-research/SKILL.md) | Pesquisa de mercado com fontes e lacunas |
| [competitor-analysis](skills/competitor-analysis/SKILL.md) | Comparação fundamentada de concorrentes |
| [persona](skills/persona/SKILL.md) | Persona e hipóteses para validação |
| [pricing](skills/pricing/SKILL.md) | Cenários de preço e economia básica |
| [course-outline](skills/course-outline/SKILL.md) | Currículo orientado a resultados |
| [video-script](skills/video-script/SKILL.md) | Roteiro de vídeo por blocos |
| [copywriting](skills/copywriting/SKILL.md) | Peça de copy para canal e objetivo |
| [landing-page](skills/landing-page/SKILL.md) | Estrutura e conteúdo de landing page |
| [sales-page](skills/sales-page/SKILL.md) | Página de vendas com oferta e objeções |
| [email-campaign](skills/email-campaign/SKILL.md) | Sequência de emails |
| [ad-creative](skills/ad-creative/SKILL.md) | Conceitos e textos para anúncios |
| [launch-plan](skills/launch-plan/SKILL.md) | Plano de lançamento e métricas |
| [launch-checklist](skills/launch-checklist/SKILL.md) | Checklist com responsáveis e critérios |
| [launch-review](skills/launch-review/SKILL.md) | Retrospectiva baseada em dados |
| [wordpress-environment-analysis](skills/wordpress-environment-analysis/SKILL.md) | Inventário e avaliação de plugins e temas WordPress |

Cada diretório em `skills/` é a fonte de verdade. A cópia instalada é um snapshot: após mudanças, atualize-a manualmente. Recursos opcionais ficam dentro da própria skill e são carregados sob demanda. Veja [arquitetura](docs/arquitetura.md), [padrão de skills](docs/padrao-skills.md) e [exemplo](examples/fluxo-produto.md).

## Validação e contribuição

Para validar frontmatter YAML e executar testes locais:

```powershell
python -m pip install -r requirements-dev.txt
python scripts\validate.py
python -m unittest discover -s tests -v
```

O validador verifica um subconjunto documentado da especificação; quando disponível, use também `skills-ref validate` em cada diretório de skill. Verificações estruturais não avaliam a qualidade das respostas de modelos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md).

Licença: [MIT](LICENSE). Não envie informações confidenciais a um serviço sem autorização; verifique políticas de privacidade, direitos e alegações antes de publicar conteúdo gerado.
