# Contribuindo

1. Abra uma discussão sobre mudanças amplas e descreva o problema, o público e o resultado esperado.
2. Copie [o template](templates/example-skill/SKILL.md) para `skills/<nome>/SKILL.md`; renomeie o diretório e o campo `name`.
3. Siga o [padrão](docs/padrao-skills.md), mantenha recursos opcionais dentro da skill e não duplique instruções em integrações.
4. Execute os comandos de validação do [README](README.md). Experimente também pelo menos um caso completo e um com informações insuficientes, registrando plataforma, entrada e resultado na contribuição.
5. Descreva alterações e limitações no changelog quando apropriado. Não inclua segredos, dados pessoais sem permissão ou material sem direitos de uso.

As contribuições são disponibilizadas sob a [licença MIT](LICENSE).

## Fonte e instalações

Altere e valide a fonte neste repositório sem sincronizar automaticamente skills instaladas em outros projetos. Uma contribuição não precisa atualizar nenhuma instalação externa para ser concluída. Instalação ou atualização deve ser solicitada separadamente pelo usuário, com destino explícito; os testes dessas ferramentas usam diretórios temporários isolados.
