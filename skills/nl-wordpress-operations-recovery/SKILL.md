---
name: nl-wordpress-operations-recovery
description: Planeja operação, backup, teste de restauração, atualização e monitoramento WordPress com responsabilidades e autorizações. Use antes de mudanças ou para preparar recuperação.
---
# Operação e recuperação WordPress

## Objetivo e entradas
Prepare um plano proporcional ao ambiente, sem executar mudanças por padrão. Identifique site e ambiente, responsáveis e contatos operacionais, hospedagem, criticidade, janelas, dependências, necessidades de recuperação e evidências já disponíveis. Peça apenas dados necessários; não solicite ou armazene credenciais, cópias de backup ou informações pessoais desnecessárias. Considere backup informado, backup localizado e restauração testada como estados diferentes.

## Fluxo
1. **Inventário e riscos.** Registre WordPress, plugins, tema, hospedagem, banco, arquivos e mídia quando conhecidos; identifique integrações externas e alterações desde a última análise. Separe fatos observados de declarações e dados não verificados. Não presuma que um plugin instalado configure backup, monitoramento ou segurança.
2. **Plano de backup.** Para um site típico, cubra banco de dados e arquivos, incluindo mídia e conteúdo/configuração necessários para reconstrução; verifique serviços externos e exigências do ambiente separadamente. Defina frequência conforme perda aceitável, retenção, local protegido, acesso restrito, cópia independente e responsáveis. Confirme custos e privacidade antes de qualquer serviço externo. Documento de plano não prova que o backup foi realizado ou é recuperável.
3. **Teste de restauração.** Proponha restauração em ambiente isolado de homologação, nunca sobre produção por padrão. Defina origem, data e integridade do backup, destino, responsável, passos suportados pelo provedor, critério de sucesso e evidências: versão/dados esperados, arquivos e mídia, acesso e funcionamento básico. Evite envio de e-mails, pagamentos, indexação ou integração com serviços reais no ambiente restaurado; confirme isolamento antes do teste. Registrar duração e falhas; não afirmar restauração testada sem execução e verificação. Não expor backups ou dados de produção em ambiente público.
4. **Atualizações.** Liste versão atual e alvo, compatibilidade e dependências somente quando verificadas, riscos, ordem, responsável, janela e plano de retorno. Em produção, exija backup recuperável confirmado e homologação adequada antes de executar; no ambiente descartável, informe riscos e aceite seguir sem backup apenas com confirmação explícita. Não atualize automaticamente e não suponha que rollback do plugin reverta alterações no banco.
5. **Monitoramento e resposta.** Proponha verificações de disponibilidade, backup, erros e vencimentos conforme necessidade; defina frequência, responsável, alerta e ação em falha. Não ligue monitoramento externo, envie dados ou instale serviços sem autorização. Combine metas de recuperação e responsabilidades com o usuário; não invente garantias.
6. **Entrega e decisão.** Apresente matriz com ação, ambiente, responsável, frequência ou janela, dependências, evidência, autorização necessária e estado: planejado, autorizado, executado, verificado ou bloqueado. Indique próxima ação e pendências. Para qualquer backup, instalação, atualização ou configuração, apresente escopo e impacto e obtenha autorização específica; para restauração, obtenha aprovação separada com origem e destino exatos. Uma autorização de planejamento não autoriza operações.

## Restrições
Não instale plugins, altere configurações, execute comandos no servidor, restaure, apague dados, atualize, publique ou transmita dados a terceiros sem autorização específica e suporte do host. Não peça, leia ou registre senhas, tokens ou cookies; usuário autentica diretamente. Se não houver acesso seguro ou procedimento comprovado, pare e forneça passos manuais em vez de alegar execução. Se autorizado a salvar o plano, use nome novo em `outputs/<projeto>/analises/`, sem sobrescrever.

Referência: [WordPress — Backups](https://developer.wordpress.org/advanced-administration/security/backup/).

## Exemplo
“Planeje backup, teste de recuperação em homologação e atualização do meu WordPress. Tenho backup declarado, mas nunca testei restauração; não execute alterações.”

