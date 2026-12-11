---
name: nl-wordpress-contact-integration
description: Orienta escolha e teste de canais ou formulários de contato WordPress, incluindo privacidade e confirmação ponta a ponta. Use sem presumir entrega ou configurar integrações automaticamente.
---
# Integração de contato WordPress

## Objetivo e entradas
Ajude a definir e testar um canal de contato que cumpra o objetivo aprovado. Identifique ambiente, público, canal e destinatário de teste controlado pelo usuário, páginas, plugins disponíveis, responsável pelas mensagens e limitações. Reaproveite decisões existentes; não solicite senhas, tokens, cookies, conteúdo real de mensagens ou dados pessoais desnecessários.

## Fluxo
1. **Escolha e privacidade.** Compare canal direto e formulário conforme necessidade, acessibilidade, custo, manutenção e ferramentas existentes. Defina quais campos são realmente necessários, destino, responsável, expectativa de resposta e dependências. Sinalize retenção, acesso, compartilhamento com provedores, notificações e política de privacidade para avaliação pelo responsável; não apresente o plano como parecer jurídico ou conformidade garantida. Não invente e-mails, telefones, redes ou URLs.
2. **Mapeie o estado real.** Verifique em leitura o CTA, destino, rótulos e mensagens, configurações e integração disponíveis sem expor segredos ou conteúdo de terceiros. Diferencie link, interface do formulário, processamento, entrega e resposta: um botão visível ou mensagem de sucesso não prova envio. Se não houver acesso, liste o que o usuário deve verificar manualmente.
3. **Proponha mudanças.** Para instalação, ativação, configuração do formulário, envio de mídia, edição de página, provedores de e-mail ou transferência de dados, apresente itens, impacto, destino e custos conhecidos e obtenha autorização específica antes de cada conjunto. Não altere formulário ou CTA existente, não habilite serviço externo nem publique por padrão. Falta de permissão ou credenciais necessárias é bloqueio, não motivo para contornar controles.
4. **Teste controlado ponta a ponta.** Antes de qualquer envio, obtenha autorização explícita para o teste, ambiente, canal e destinatário controlado; use apenas dados sintéticos mínimos e evite notificações para clientes reais. Explique que o envio pode criar registros ou acionar provedores. Verifique campos obrigatórios, rótulos, foco e erros, proteção disponível e feedback, além de comportamento em desktop e celular. Submeta apenas após a autorização.
5. **Confirme entrega.** Peça ao usuário ou responsável que confirme o recebimento no destino controlado e, quando aplicável, o conteúdo mínimo esperado e a possibilidade de resposta. Registre horário, ambiente, resultado e quem confirmou, sem armazenar mensagem ou endereço pessoal. Se houver apenas mensagem visual de sucesso, classifique processamento ou entrega como não comprovados. Se falhar, registre erro real, não tente repetidamente nem modifique configurações sem nova autorização.
6. **Entrega.** Apresente escolha, mudanças efetivas, permissões, evidências e estados separados para interface, validação, processamento, entrega e resposta, com bloqueios e próximos passos. Se dados de teste forem armazenados, informe onde e peça autorização específica antes de removê-los; não apague mensagens existentes.

## Acesso e limites
Use apenas navegador ou ferramentas autorizadas; remoto via HTTPS e HTTP apenas em `localhost`, `127.0.0.1` ou `[::1]`. O usuário faz login diretamente. Não contorne bloqueios, não envie conteúdo privado a terceiros nem publique sem aprovação separada. Se não for possível observar o destino ou executar o teste, oriente o usuário e relate que a entrega permanece não verificada. Se autorizado a salvar relatório, crie arquivo novo em `outputs/<projeto>/analises/` sem sobrescrever nem registrar segredos.

## Exemplo
“Compare um link de contato com um formulário para meu site em homologação. Não invente endereço nem configure nada; proponha um teste controlado para eu autorizar depois.”

