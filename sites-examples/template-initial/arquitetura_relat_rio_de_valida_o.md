# Documentação de Arquitetura & Relatório de Validação — NerdLab

## 1. Arquitetura Modular

O projeto segue uma separação estrita em três camadas para evitar duplicação de estilos e facilitar manutenção e portabilidade (incluindo conversão para temas WordPress baseados em blocos ou templates PHP):

1. **Camada de Tokens (`DESIGN.md` + `tailwind.config.js`):**
   - Centraliza todas as decisões de cor (`light-*`, `dark-*`, `accent`, `success`, `error`), escala tipográfica (`display-lg` até `label-sm` com variantes `-mobile`), espaçamentos (`gutter-xs` a `section-lg`), raios de borda (`rounded-sm`) e transições (`duration-state-change`).
   - Nenhuma página utiliza valores hexadecimais ou medidas arbitrárias inline.
2. **Camada de Componentes (`components/*.html`):**
   - Cada componente possui identificação semântica (`data-component-id`, `data-component-type`, `data-component-variant`) e mapeamento de tokens tipográficos (`data-design-text-token`).
   - Inclui: Header, Navbar, Footer, Social Links, Buttons (`primary`, `secondary`, `accent`, `icon`, `with-icon`, `disabled`), Cards (`outlined`, `action`, `interactive`), Section Heading, Form Inputs (`text`, `with-icon`, `textarea`, `error`) e Containers.
3. **Camada de Páginas (`screens/*/`)**
   - `Inicio.html`, `Sobre.html` e `Contato.html` compartilham exatamente o mesmo shell (`site-header`, navegação responsiva e `site-footer`), alterando apenas `aria-current="page"` e o conteúdo principal dentro de `<main>`.

---

## 2. Relatório de Validação

### Responsividade (Mobile-First)
- **Viewports verificados:** `390px` (mobile) e `1280px` (desktop), além de breakpoints intermediários `md: 768px` e `lg: 1024px`.
- **Comportamento:**
  - Grade de 1 coluna em telas pequenas, expandindo para `grid-cols-2`, `grid-cols-3` e layout assimétrico `12` colunas (`4:8` no Hero da Home e `7:5` na página de Contato) em `md:`/`lg:`.
  - Menu desktop colapsa para botão acessível (`aria-expanded`, `aria-controls`) no mobile.
  - Tipografia escala automaticamente com tokens `-mobile` (`display-lg-mobile`, `headline-lg-mobile`).

### Acessibilidade (WCAG 2.2 AA)
- **HTML Semântico & Landmarks:** Uso consistente de `<header>`, `<nav>`, `<main id="conteudo-principal">`, `<section>`, `<article>`, `<aside>` e `<footer>`, além de link *"Pular para o conteúdo principal"*.
- **Contraste:** Validado via `validate-design-md` e `design-checker`. Todos os pares `on-<role>` atingem `>= 4.5:1` para texto normal e `>= 3.0:1` para bordas/UI.
- **Formulário (`Contato.html`):** Rótulos visíveis associados, `aria-describedby`, `aria-invalid="true"` e mensagens de erro com `role="alert"` e `aria-live="polite"`. Sem simulação enganosa de envio ao servidor.

### Consistência Visual (`design-checker`)
- **Component Kit (`components/`):** `VERDICT: CLEAN` — `0` erros renderizados, `0` erros de tokens/classes.
- **Páginas (`screens/`):** `VERDICT: CLEAN` — `0` erros renderizados (overflow, sobreposição, contraste, quebra de layout ou deriva entre telas) e `0` erros de código em ambos os viewports (`mobile` e `laptop`).
