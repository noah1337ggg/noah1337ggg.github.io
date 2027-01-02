# Instruções de edição

## Estrutura
- `src/layouts/BaseLayout.astro`: estrutura global, navegação, metadados e rodapé.
- `src/pages/index.astro`: página inicial e diretório principal.
- `src/pages/now/index.astro`: estado atual, estudos e interesses.
- `src/pages/journal/index.astro`: arquivo de textos.
- `src/pages/projects/index.astro`: projetos.
- `src/pages/collections/index.astro`: coleções.
- `src/pages/tribuna/index.astro`: identidade e arquivo da Tribuna.
- `src/styles/global.css`: sistema visual, tipografia, grid e responsividade.
- `src/scripts/site.js`: rolagem, revelações e menu móvel.

## Personalização visual
As variáveis no início de `src/styles/global.css` controlam papel, tinta, linha, cor de destaque, tipografia e margens. A identidade usa uma base editorial suíça: grid rigoroso, títulos grandes, metadados monoespaçados e contraste entre grotesca e serifada.

## Conteúdo
Edite o texto diretamente na página correspondente. Para incluir artigos ou projetos extensos, prefira criar arquivos `.md` em `content/` e depois migrar as páginas para Astro Content Collections.

## Comandos
```bash
npm install
npm run dev
npm run build
npm run preview
```

## Princípios
- Não adicionar efeitos sem função.
- Respeitar `prefers-reduced-motion`.
- Manter navegação por teclado e foco visível.
- Não depender de imagens externas para que o layout funcione.
- Evitar texto genérico, placeholders apresentados como fatos ou elementos decorativos sem propósito.

## Publicação
Nada neste projeto publica automaticamente. A pasta é independente e local. Só depois de revisão explícita, os arquivos poderão ser transferidos manualmente para `development/noah-immersive`.
