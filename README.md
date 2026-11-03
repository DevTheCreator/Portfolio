# Portfolio

Portfólio estático (HTML/CSS/JS). Abra `index.html` ou sirva a pasta com qualquer servidor estático.

## Estrutura

```
index.html                         página principal (carrosséis por categoria)
assets/
  css/  js/
  videos/<categoria>/<subcategoria>/video-N.webm   vídeos de demonstração
pages/<categoria>/<subcategoria>.html             página de cada subcategoria
tools/gerar_paginas.py             gera as páginas + pastas de vídeo
```

Categorias: `power-bi`, `azure-webapps`, `python`, `power-platform`.

## Adicionar uma subcategoria

1. Em `tools/gerar_paginas.py`, inclua uma entrada em `SUBCATEGORIAS` (e a categoria em `CATEGORIAS`, se for nova).
2. Rode `python tools/gerar_paginas.py` — cria `pages/<cat>/<slug>.html` e `assets/videos/<cat>/<slug>/`.
3. Copie os `.webm` para a pasta de vídeo (`video-1.webm`, `video-2.webm`, ...). Enquanto o arquivo não existir, a página mostra um placeholder com o caminho esperado.
4. Adicione o card em `index.html` apontando para `pages/<cat>/<slug>.html`.

## Título, descrição e link de cada vídeo

Tudo é definido em `tools/gerar_paginas.py`, na lista `videos` de cada subcategoria:

```python
"videos": [
    {"titulo": "Painel de Paradas",
     "descricao": "O que o painel mostra e qual problema resolve.",
     "link": "https://...",          # opcional: botão "Abrir solução"
     "arquivo": "paradas.webm"},     # opcional: padrão video-N.webm
]
```

Depois de editar, rode `python tools/gerar_paginas.py`. Os vídeos ficam em `assets/videos/<categoria>/<subcategoria>/`.
