# Como editar o Noah

Depois de qualquer mudança: `python3 build.py`. Nunca edite `docs/` à mão, ela é apagada a cada build.

| O que mudar | Onde |
|---|---|
| Home (textos, índice, bloco da Tribuna, colofão) | `src/home.html` |
| Títulos e descrições das seções | `build.py` (chamadas `title(...)`) |
| Artigos do Journal | um `.md` em `content/journal/` |
| Now | `content/now.md` (cada `##` vira um bloco) |
| Projetos | um `.md` em `content/projects/` |
| Coleções | um `.md` em `content/collections/` (cada `- ` é um item) |
| Edições da Tribuna | `content/tribuna/002.md`, `003.md`... (cada `##` entra no sumário) |
| Imagens | pasta `images/`; no texto: `![descrição](images/foto.jpg)` |
| Links | `[texto](https://...)` no Markdown |
| Cores e tipografia | variáveis no topo de `src/assets/style.css`; fontes também no `<link>` em `build.py` |

O nome do arquivo vira o endereço: use minúsculas, sem acento nem espaço. Para um item novo, copie o modelo, troque o texto e apague o modelo quando quiser.

## Testar
`python3 -m http.server -d docs` e abra http://localhost:8000.
Confira celular, teclado (Tab), modo escuro, movimento reduzido, Chrome, Firefox e Safari.

## Publicar
1. Envie estes arquivos para a branch `development/noah-immersive`.
2. Revise e compare com a versão publicada.
3. Só depois de aprovar, faça o merge na `main`.
4. No GitHub: Settings, Pages, Deploy from a branch, `main`, pasta `/docs`.
