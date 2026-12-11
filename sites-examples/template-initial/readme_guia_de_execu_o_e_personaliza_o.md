# NerdLab — Website Institucional Starter

Template inicial de website institucional modular composto por três páginas (**Início**, **Sobre** e **Contato**), construído sobre um **Design System centralizado** com tokens compartilhados e biblioteca de componentes reutilizáveis.

## Estrutura do Projeto

- `DESIGN.md` — Documentação completa do Design System (cores, tipografia, espaçamentos, grid, bordas, estados de interação, acessibilidade e tom de voz) e tokens em YAML.
- `tailwind.config.js` — Configuração centralizada de tokens gerada a partir de `DESIGN.md` e carregada por todas as páginas e componentes.
- `components/` — Biblioteca de componentes reutilizáveis em HTML semântico (`button.html`, `card.html`, `input-field.html`, `typography.html`, `navigation.html`).
- `screens/` — Páginas implementadas:
  - `screens/inicio/Inicio.html`
  - `screens/sobre/Sobre.html`
  - `screens/contato/Contato.html`
- `images/` — Ativos visuais locais otimizados (`hero_architecture.jpg`, `about_studio.jpg`).
- `docs/ARQUITETURA_E_VALIDACAO.md` — Documentação da arquitetura modular e relatório de validação técnica.

## Como Executar Localmente

1. Sirva a raiz do projeto com qualquer servidor HTTP estático (por exemplo, `python3 -m http.server 8080` ou extensão Live Server).
2. Acesse `http://localhost:8080/screens/inicio/Inicio.html` no navegador.
3. Navegue entre **Início**, **Sobre** e **Contato** pelo menu superior ou teste a responsividade redimensionando a janela (`390px` mobile, `768px` tablet e `1280px` desktop).

## Como Personalizar

1. **Tokens Visuais:** Atualize os valores de cor, fonte ou espaçamento em `DESIGN.md` e regenere `tailwind.config.js` (ou ajuste diretamente `tailwind.config.js` mantendo os mesmos nomes de tokens).
2. **Placeholders Institucionais:** Procure por `[Placeholder:` nos arquivos de `screens/` e substitua pelos dados reais da NerdLab (CNPJ, endereço, e-mail, telefone, ano de fundação e visão institucional).
3. **Integração do Formulário de Contato:** Em `screens/contato/Contato.html`, o formulário realiza apenas validação client-side. Para produção (incluindo temas WordPress), adicione o atributo `action` apontando para o endpoint desejado ou substitua o bloco `<form>` pelo shortcode/hook do plugin de formulários adotado.
