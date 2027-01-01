# Como editar o Noah

O site usa Astro para apresentar o conteúdo e Markdown como fonte dos textos. **Edite os arquivos em `content/`, não os textos diretamente nos componentes Astro.** Durante `npm run dev`, o Astro atualiza a página local quando um arquivo é salvo. Na publicação, o conteúdo é incorporado à build estática.

## Conteúdo

| Seção | Onde editar | Como aparece |
|---|---|---|
| Now | `content/now.md` | As seções `##` são renderizadas na página Now. |
| Journal | Um arquivo `.md` em `content/journal/` | Cada arquivo vira uma entrada na lista e uma página própria. |
| Projects | Um arquivo `.md` em `content/projects/` | Cada arquivo vira um projeto na grade e uma página própria. |
| Collections | Um arquivo `.md` em `content/collections/` | Cada arquivo vira uma coleção na lista e uma página própria. |
| Tribuna | Um arquivo `.md` em `content/tribuna/` | Cada arquivo vira uma edição no arquivo da revista e uma página própria. |

Os arquivos `modelo.md` são modelos para copiar. Não os apague: eles não são publicados nas listas.

### Criar uma entrada

1. Copie o modelo da pasta correspondente.
2. Dê ao novo arquivo um nome curto, em minúsculas, sem acentos ou espaços. Exemplo: `primeiro-artigo.md`.
3. Preencha os metadados entre os blocos `---` e escreva o conteúdo em Markdown.
4. Salve. A nova entrada será detectada automaticamente pelo Astro.

Exemplo de artigo do Journal:

```md
---
titulo: Um título
data: 2027-01-01
categoria: Anotação
---

O primeiro parágrafo do texto.

## Um subtítulo

Mais conteúdo, com **negrito**, *itálico*, listas e [links](https://example.com).
```

### Metadados por seção

- **Journal:** `titulo`, `data`, `categoria`.
- **Projects:** `titulo`, `descricao`, `estado`, `periodo`.
- **Collections:** `titulo`, `descricao`. O corpo do Markdown pode conter listas e outros conteúdos.
- **Tribuna:** `titulo`, `numero`, `data`, `creditos`.
- **Now:** `data` no frontmatter e títulos de seção com `##`.

## Desenvolvimento e teste

Instale as dependências uma vez:

```sh
npm install
```

Inicie o servidor local:

```sh
npm run dev
```

Gere a versão estática para verificar a build:

```sh
npm run build
npm run preview
```

O Astro gera as páginas estáticas a partir de `content/`. Não edite `docs/` manualmente nem use `python3 build.py` para a versão Immersive: esse gerador pertence à arquitetura anterior.

## Estrutura técnica

- `src/content.config.ts`: registra a coleção de Markdown do Astro.
- `src/pages/`: define o desenho e a estrutura das páginas.
- `src/layouts/BaseLayout.astro`: estrutura compartilhada, navegação e rodapé.
- `src/styles/global.css`: estilos visuais.
- `content/`: fonte dos textos e dos metadados.

Em resumo: **conteúdo em Markdown; apresentação em Astro; estilo em CSS.**
