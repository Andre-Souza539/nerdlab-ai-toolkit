# Escopo de desenvolvimento

- Edite e valide o codigo-fonte apenas neste repositorio. `skills/` e a fonte de verdade.
- Alterar o toolkit nao autoriza sincronizar, copiar, instalar ou atualizar skills em outros workspaces, diretorios pessoais ou instalacoes existentes.
- Nao execute `scripts/update.py`, `scripts/install.py` nem comandos equivalentes de copia como parte automatica de uma alteracao na fonte. Nao crie watchers ou hooks de sincronizacao.
- Atualize uma instalacao somente quando o usuario pedir explicitamente essa operacao e indicar o destino. Preserve personalizacoes e respeite as permissoes do ambiente.
- A validacao da fonte nao depende de atualizar uma instalacao externa. Testes do instalador e atualizador podem usar diretorios temporarios isolados, sem tocar instalacoes reais.
- Ao concluir uma alteracao na fonte, informe seu resultado sem iniciar sincronizacao ou condicionar a conclusao a ela.
