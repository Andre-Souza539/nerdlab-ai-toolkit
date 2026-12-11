---
name: nl-wordpress-accessibility-review
description: Orienta e registra revisão visual, responsiva e de acessibilidade de páginas WordPress. Use para testar contraste, teclado e leitor de tela sem declarar conformidade automática.
---
# Revisão visual e de acessibilidade WordPress

## Objetivo e escopo
Compare as páginas e modelos aprovados com suas referências, verificando uso visual e acessibilidade. Identifique ambiente, URLs ou arquivos, estado de publicação, páginas, componentes, dispositivos, navegadores e limites antes do teste. Reaproveite evidências existentes sem considerá-las prova da versão atual. Não modifique o site durante a revisão.

## Procedimento
1. **Planeje a amostra.** Inclua Início, Sobre, Contato e componentes globais quando existirem, além de estados de menu e formulário. Registre versão e data, referência visual e dimensões efetivamente testadas; comece por desktop e celular e inclua tablet quando pertinente. Se prévias exigirem login, use apenas sessão autorizada; o usuário autentica diretamente sem fornecer credenciais. Para acesso remoto use HTTPS, aceitando HTTP apenas em `localhost`, `127.0.0.1` ou `[::1]`. Sem acesso, proponha os testes manuais e classifique-os como não realizados.
2. **Visual e responsivo.** Compare identidade, hierarquia, textos, alinhamento, fontes, imagens e espaços com a referência. Em cada tamanho observado, verifique transbordamento horizontal, conteúdo cortado, zoom, ordem de leitura, menu, cabeçalho/rodapé e interações. Diferencie diferença visual de defeito e informe a medição e captura apenas quando obtidas; não afirme fidelidade total.
3. **Contraste.** Meça cores efetivas de texto e fundo, inclusive estados relevantes, não apenas tokens previstos; registre par, local, tamanho, ferramenta e razão sem arredondar para aprovar. Como referência WCAG 2.2 AA, texto normal requer pelo menos 4,5:1 e texto grande pelo menos 3:1, com exceções descritas pelo W3C. Gradientes, imagens e transparência exigem avaliar o fundo real. Elementos e indicadores não textuais possuem critérios próprios: não use os limites de texto como teste completo.
4. **Teclado e semântica.** Sem mouse, percorra Tab e Shift+Tab, acione controles com teclado e teste menus, modais e formulários. Verifique ordem lógica, foco visível, ausência de armadilha, rótulos, mensagens de erro, links compreensíveis, hierarquia de títulos e alternativas de imagens. Não submeta formulários nem dispare mensagens externas sem autorização separada.
5. **Leitor de tela.** Se houver ferramenta acessível e autorização para usá-la, registre combinação de navegador/leitor e verifique leitura de títulos, marcos, links, rótulos, estados e feedback. Se não houver, forneça roteiro ao usuário e marque o teste como pendente; inspeção do DOM não substitui experiência com leitor de tela.
6. **Relate e reteste.** Para cada achado indique página/componente, estado e ambiente, passos, evidência, impacto, prioridade e sugestão. Separe passou, falhou, não aplicável e não testado. Uma verificação parcial, ferramenta automática ou captura isolada não demonstra conformidade WCAG nem acessibilidade completa. Após correções autorizadas, teste novamente apenas o que mudou e suas dependências.

## Limites e entrega
Não instale ferramentas, altere conteúdo, execute scripts externos, envie dados privados ou publique sem autorização específica. Não contorne bloqueios do painel. Se autorizado a gravar, use arquivo novo em `outputs/<projeto>/analises/`, sem sobrescrever e sem dados sensíveis; caso contrário, entregue no chat. Referências: [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/) e [contraste mínimo](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

## Exemplo
“Compare Início e Contato com o projeto visual em desktop e celular. Meça contraste, teste teclado e leitor de tela quando disponível e identifique o que não foi possível verificar, sem editar ou publicar.”

