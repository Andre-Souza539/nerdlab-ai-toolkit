# Padrão de skills

A especificação [Agent Skills](https://agentskills.io/specification) exige YAML seguido de Markdown. Use `name` e `description`; não torne campos adicionais de plataforma obrigatórios. `name` tem até 64 caracteres, minúsculas, números e hífens, sem hífen nas extremidades nem consecutivo, e corresponde ao diretório. `description` tem até 1024 caracteres, descreve a capacidade e quando usá-la.

Para evitar confusão com comandos padrão da plataforma, use o prefixo de namespace `nl-` no `name` e no diretório das skills do toolkit (por exemplo, `nl-wordpress-page-json`). O formato `nl:<skill>` pode ser usado apenas como referência conceitual em documentação, já que o campo `name` da especificação não aceita `:`.

O corpo deve incluir objetivo e contexto, entradas e perguntas necessárias, etapas, restrições, formato de saída, critérios de aceitação e um exemplo de pedido. Pergunte apenas o essencial; apresente hipóteses como hipóteses e nunca invente evidências ou resultados. Não pressione o usuário a compartilhar dados confidenciais. Respeite o idioma solicitado.

Quando uma skill for pré-requisito ou produzir entradas para outra, instrua-a a terminar o retorno com um próximo passo explícito: pendências ou bloqueios a resolver primeiro, ou a skill seguinte recomendada e os artefatos/contexto que devem ser levados. Se o fluxo estiver concluído ou não houver continuação pertinente, diga isso. A recomendação não inicia outra skill nem concede autorização para ações.

Mantenha o corpo conciso: a especificação recomenda menos de 500 linhas. Adicione referências, exemplos ou templates dentro da skill somente quando necessários e inclua links relativos diretos. Instrua o agente a carregá-los apenas no caso aplicável. Não dependa de links externos para executar o fluxo básico; indique quando fontes atualizadas ou ferramentas não estão disponíveis.

[Template reutilizável](../templates/example-skill/SKILL.md). O validador local verifica YAML, campos obrigatórios, nome, limites e existência de conteúdo; não garante todos os requisitos da especificação nem qualidade funcional. Verifique também `skills-ref` e teste o comportamento em uma plataforma.
