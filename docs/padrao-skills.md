# Padrão de skills

A especificação [Agent Skills](https://agentskills.io/specification) exige YAML seguido de Markdown. Use `name` e `description`; não torne campos adicionais de plataforma obrigatórios. `name` tem até 64 caracteres, minúsculas, números e hífens, sem hífen nas extremidades nem consecutivo, e corresponde ao diretório. `description` tem até 1024 caracteres, descreve a capacidade e quando usá-la.

O corpo deve incluir objetivo e contexto, entradas e perguntas necessárias, etapas, restrições, formato de saída, critérios de aceitação e um exemplo de pedido. Pergunte apenas o essencial; apresente hipóteses como hipóteses e nunca invente evidências ou resultados. Não pressione o usuário a compartilhar dados confidenciais. Respeite o idioma solicitado.

Mantenha o corpo conciso: a especificação recomenda menos de 500 linhas. Adicione referências, exemplos ou templates dentro da skill somente quando necessários e inclua links relativos diretos. Instrua o agente a carregá-los apenas no caso aplicável. Não dependa de links externos para executar o fluxo básico; indique quando fontes atualizadas ou ferramentas não estão disponíveis.

[Template reutilizável](../templates/example-skill/SKILL.md). O validador local verifica YAML, campos obrigatórios, nome, limites e existência de conteúdo; não garante todos os requisitos da especificação nem qualidade funcional. Verifique também `skills-ref` e teste o comportamento em uma plataforma.
