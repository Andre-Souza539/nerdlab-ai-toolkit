# Resultados locais

Este diretório é destinado a análises, recomendações e páginas produzidas com o toolkit. Uma organização sugerida é:

```text
outputs/
└── meu-projeto/
    ├── analises/
    │   ├── wordpress.md
    │   └── recomendacoes-wordpress.md
    ├── briefing.md
    ├── andamento.md
    ├── copy/
    │   ├── inicio.md
    │   └── handoff-design.md
    ├── design/
    │   └── handoff.md
    ├── imagens/
    │   └── briefings.md
    └── paginas/
        ├── inicio.md
        ├── sobre.md
        ├── cursos.md
        ├── nl-landing-page.md
        └── nl-sales-page.md
```

Os nomes são exemplos; use nomes distintos para não sobrescrever resultados existentes. Análises e páginas em Markdown podem ser revisadas e copiadas manualmente para as ferramentas de destino. Se solicitar HTML, confira e adapte o conteúdo antes de usá-lo no WordPress ou em um widget HTML do Elementor. Markdown e HTML não são, por si só, templates nativos do Elementor e não garantem importação como template editável.

Para páginas Elementor, `nl-wordpress-page-json` pode preparar JSONs distintos e um manual específico de importação. O handoff de design é uma referência, não um JSON ou site implementado. Salve apenas arquivos e links efetivamente criados, sem compartilhar conteúdo sensível com serviços externos.

O conteúdo gerado dentro de `outputs/` é ignorado pelo Git, exceto este README. Isso não criptografa nem protege os arquivos contra acesso local, sincronização ou compartilhamento: não salve senhas, tokens, cookies ou dados pessoais desnecessários. Reveja os arquivos antes de compartilhá-los.

