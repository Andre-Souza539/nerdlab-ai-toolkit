# Arquitetura

`skills/<nome>/SKILL.md` é a fonte de verdade independente de plataforma. Uma skill descreve um trabalho delimitado, seus insumos, fluxo, saída e critérios; arquivos locais em `references/`, `assets/` e `scripts/` são opcionais e devem ser referenciados somente quando necessários.

`scripts/install.py` copia cada diretório completo para um workspace escolhido. `copilot` usa `.github/skills/`; `agents` usa `.agents/skills/`, compartilhado por Codex e Antigravity nas superfícies documentadas. Não há links simbólicos, geradores de prompts nem arquivos derivados versionados: isso reduz duplicação no repositório, e as cópias instaladas são snapshots que exigem atualização explícita.

`scripts/update.py` compara a cópia local de origem com uma instalação existente. A prévia não altera arquivos; `--apply` adiciona skills e move diretórios substituídos para um backup dentro do workspace. O script não busca atualizações remotas nem remove skills que não existem na origem. Como instalações antigas não identificam seus arquivos proprietários, o usuário deve revisar conflitos de nomes antes de aplicar.

O desenvolvimento da fonte não executa sincronização automática. Edição, validação e conclusão de uma mudança no toolkit são independentes das cópias instaladas em outros workspaces. Instalação e atualização são operações separadas, realizadas somente mediante pedido explícito com destino informado; não devem ser disparadas por agentes, watchers ou hooks ao alterar a fonte. A [instrução do Copilot](../.github/copilot-instructions.md) registra esse limite para o trabalho neste repositório.

O instalador verifica conflitos de nomes antes de copiar e não substitui diretórios existentes. Uma falha de I/O durante a cópia pode deixar uma instalação parcial; a mensagem informa o erro. Inspecione as cópias antes de removê-las ou tentar novamente.

`templates/` guarda modelos para autores, `examples/` demonstra uso e `tests/` testa ferramentas determinísticas. Novas áreas podem adicionar skills sem mudar a estrutura; nomes devem ser únicos no catálogo. Para distribuição remota ou por marketplace, uma embalagem específica é trabalho futuro, não uma instalação atualmente oferecida.

`outputs/` organiza resultados locais por projeto, incluindo análises e páginas. Skills instaladas em outro workspace precisam de acesso e do caminho da pasta do toolkit para gravar ali; sem acesso, entregam o resultado no chat. Os resultados são ignorados pelo Git, não criptografados nem automaticamente importáveis pelo WordPress.
