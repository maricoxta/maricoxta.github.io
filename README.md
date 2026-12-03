# maricoxta.github.io

[![deploy](https://github.com/maricoxta/maricoxta.github.io/actions/workflows/deploy.yml/badge.svg)](https://github.com/maricoxta/maricoxta.github.io/actions/workflows/deploy.yml)

Meu portfólio de engenharia de dados: **https://maricoxta.github.io**

Cada projeto é apresentado como um case: o problema, a arquitetura, as decisões de engenharia (e o que descartei) e as limitações. O código de cada um está no repositório próprio. Aqui fica só a vitrine.

## Stack

| Peça | Escolha | Por quê |
|---|---|---|
| Site | HTML e CSS puros, sem build | Mesmo jeito dos meus apps: nada para compilar, nada para quebrar |
| Fontes | Londrina Solid, Caveat e Inter, servidas do próprio repo | Não depende do Google Fonts |
| Diagramas | Mermaid via CDN (`assets/diagramas.js`) | Arquitetura escrita como texto, nas cores do site |
| Hospedagem | GitHub Pages | Gratuito e no mesmo lugar do código |
| Deploy | GitHub Actions | Confere os links e publica a cada push na `main` |

Custo: **R$ 0**.

## Estrutura

```
├── public/                      # tudo o que vai para o ar
│   ├── index.html               # home: apresentação, projetos, como trabalho, contato
│   ├── sobre.html
│   ├── 404.html
│   ├── projetos/
│   │   ├── traffic-brain.html
│   │   ├── legislativo.html
│   │   ├── painel-de-gastos.html
│   │   └── outros.html
│   └── assets/
│       ├── estilo.css           # paleta café/mostarda/lua e todos os componentes
│       ├── diagramas.js         # tema do Mermaid
│       ├── fontes/              # .woff2 das três fontes
│       └── icone.svg, *.png
├── scripts/checar_links.py      # falha se algum link ou âncora interna não existir
└── .github/workflows/deploy.yml
```

## Rodar localmente

```bash
cd public
python -m http.server 8000      # http://localhost:8000
```

Antes de publicar, confira os links:

```bash
python scripts/checar_links.py
```

## Adicionar um projeto

1. Copie `public/projetos/traffic-brain.html` para `public/projetos/<nome>.html` e troque o conteúdo. A estrutura é:
   - `case-topo`: título, resumo, `chips` da stack, botões e o bloco `numeros` com 3 destaques
   - `indice`: links para as seções (os `id` dos `h2`)
   - `texto`: **O problema** → **Arquitetura** (`<pre class="mermaid">`) → **Decisões** (`div.decisao`) → **Limitações**
2. Se tiver diagrama, mantenha o `<script type="module" src="../assets/diagramas.js">` no fim da página.
3. Adicione um card em `public/index.html` (o `div.projetos`).

Componentes do `estilo.css`:

| Classe | Uso |
|---|---|
| `.chip` | etiqueta de tecnologia |
| `.bt`, `.bt.forte` | botão contornado / botão mostarda |
| `.numeros > .numero` | número de destaque (`<b>` + `<span>`) |
| `.decisao` | card de decisão de engenharia (`<h3>` + `<p>`) |
| `.aviso` | nota lateral em oliva (`<b>` com o título) |
| `.tabela` | envolve uma `<table>` |
| `.selo` | etiqueta manuscrita no canto do card ("no ar!") |

## Deploy

O workflow `deploy.yml` roda em todo PR (só a checagem de links) e em todo push na `main` (checagem e publicação).

Em **Settings → Pages**, a fonte precisa estar como **GitHub Actions**. No modo "Deploy from a branch", o GitHub publica a raiz do repo, e o site dá 404.

> Ao mudar o CSS de forma visível, troque o nome do arquivo (e os `<link>` das páginas): o GitHub Pages deixa arquivos em cache por até 10 minutos.

## Contato

[LinkedIn](https://www.linkedin.com/in/marianna-coosta) · [GitHub](https://github.com/maricoxta)
