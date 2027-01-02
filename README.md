# Noah · Immersive

Recriação local e refinada do ramo `development/noah-immersive`.

## Requisitos
- Node.js 22.12 ou superior
- npm

## Executar
```bash
npm install
npm run dev
```

## Verificar a versão de produção
```bash
npm run build
npm run preview
```

O resultado de produção é gerado em `dist/`.

**Este projeto é apenas local.** Nenhum arquivo foi enviado ao GitHub e nenhuma branch foi alterada.

## Atalho de desenvolvimento (Windows)

Com Python 3 instalado, abra esta pasta no terminal e execute:

```powershell
py -3 build.py
```

Também é possível dar duplo clique em `build.bat` para abrir o menu. Os comandos diretos são:

```powershell
py -3 build.py doctor  # verifica Python, Node, npm e arquitetura
py -3 build.py setup   # instala dependências
py -3 build.py dev     # inicia http://localhost:4321
py -3 build.py build   # gera dist/
py -3 build.py preview # pré-visualiza dist/
py -3 build.py clean   # remove apenas .astro/ e dist/
```

`clean --deps` também remove `node_modules/`, mas preserva `package-lock.json`. O script não altera o GitHub, não executa `npm audit fix` e não modifica versões de dependências. Em Windows ARM64, `doctor` identifica a arquitetura e alerta sobre o binding nativo Sätteri caso esteja presente; não tenta substituir binários automaticamente.

### Compatibilidade do ambiente Windows ARM64

O projeto fixa Astro na linha 6 (`^6.4.0`), que usa o processador Markdown Unified por padrão. A linha Astro 7 passou a usar Sätteri como padrão, incluindo um binding nativo que falhou ao carregar no ambiente Windows ARM64 usado no desenvolvimento. Esta escolha evita essa dependência nativa; não é necessário instalar um Node x64 apenas para contornar o parser.
