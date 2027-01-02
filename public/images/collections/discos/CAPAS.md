# Capas dos discos

O catálogo está em `src/data/albums.js`. Cada registro tem o campo `coverFile`, que indica o nome esperado para a imagem, e o campo `cover`, inicialmente `null`.

## Adicionar uma capa

1. Pesquise o álbum no [Apple Music Artwork Finder](https://bendodson.com/projects/apple-music-artwork-finder/). O antigo iTunes Artwork Finder está descontinuado.
2. Salve a capa nesta pasta, usando exatamente o nome indicado em `coverFile`.
3. Abra `src/data/albums.js` e substitua `cover: null` pelo caminho público correspondente. Exemplo:

   `cover: "/images/collections/discos/001-please-please-me.jpg"`

4. Salve e atualize a página.

Prefira imagens quadradas, sem molduras ou mockups de discos. Mantenha a capa correspondente à edição/arte do álbum que está sendo catalogado. O site não baixa nem automatiza a ferramenta de pesquisa.
