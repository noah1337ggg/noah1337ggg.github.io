# Noah — instruções de edição

Este projeto está sendo reconstruído com Astro. O site publicado em `main` permanece separado desta branch de desenvolvimento.

## Onde editar os textos

Por enquanto, os textos entre colchetes são placeholders. Substitua-os diretamente nos arquivos abaixo:

| Seção | Arquivo |
|---|---|
| Homepage e frases de abertura | `src/pages/index.astro` |
| Journal | `src/pages/journal/index.astro` |
| Now: estudando, fazendo, lendo, ouvindo | `src/pages/now/index.astro` |
| Projects: nomes, descrições e projetos | `src/pages/projects/index.astro` |
| Collections: categorias e descrições | `src/pages/collections/index.astro` |
| Tribuna: edições, títulos, datas e links | `src/pages/tribuna/index.astro` |

## Onde editar o visual

- `src/styles/global.css`: cores, tipografia, tamanhos, grids, espaçamentos, responsividade e estados de interação.
- `src/layouts/BaseLayout.astro`: cabeçalho, navegação global, rodapé, título e descrição padrão.
- `src/scripts/site.js`: Locomotive Scroll, animações Motion e comportamento do menu.

## Como adicionar conteúdo

1. Abra o arquivo da seção desejada.
2. Localize o texto entre colchetes ou o bloco correspondente.
3. Troque somente o conteúdo textual, preservando as tags HTML/Astro.
4. Para adicionar um item, duplique um bloco `<article>` ou `<a>` equivalente e altere o texto e o endereço do link.

## Desenvolvimento local

Requer Node.js 22 ou superior.

```bash
npm install
npm run dev
```

Para testar a versão de produção:

```bash
npm run build
npm run preview
```

## Bibliotecas principais

- **Astro**: estrutura do site, páginas estáticas e organização do conteúdo.
- **Locomotive Scroll v5**: rolagem suave, detecção de elementos e efeitos ligados à rolagem.
- **Motion**: animações de entrada e microinterações.

As dependências são open source. Não adicione bibliotecas sem conferir licença, manutenção, tamanho e necessidade real.

## Regras editoriais e de qualidade

- Não preencher páginas com frases genéricas só para parecerem completas.
- Não usar imagens decorativas sem função editorial.
- Cada animação deve comunicar hierarquia, continuidade ou resposta à interação.
- Nenhuma informação importante pode depender de hover.
- Preservar navegação por teclado, foco visível e movimento reduzido.
- No celular, priorizar legibilidade, toque e rolagem nativa.
- Não colocar credenciais, senhas ou dados privados no repositório.

## Publicação

A branch `development/noah-immersive` é um ambiente de desenvolvimento. Não faça merge para `main` até revisar o resultado visual e testar em desktop e celular.
