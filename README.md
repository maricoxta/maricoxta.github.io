# maricoxta.github.io

[![deploy](https://github.com/maricoxta/maricoxta.github.io/actions/workflows/deploy.yml/badge.svg)](https://github.com/maricoxta/maricoxta.github.io/actions/workflows/deploy.yml)

Meu portfólio de engenharia de dados: **https://maricoxta.github.io**

Cada projeto é apresentado como um case: o problema, a arquitetura, as decisões de engenharia (e o que descartei) e as limitações. O código de cada um está no repositório próprio. Aqui fica só a vitrine.

## Stack

| Peça | Escolha | Por quê |
|---|---|---|
| Gerador | [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) | Conteúdo em Markdown, diagramas Mermaid nativos, busca e modo escuro prontos |
| Hospedagem | GitHub Pages | Gratuito e no mesmo lugar do código |
| Deploy | GitHub Actions | Cada push na `main` gera e publica o site |
| Estilo | `docs/assets/outono.css` | Paleta outono escuro (café, mostarda e oliva) por cima do tema |

Custo: **R$ 0**.

## Estrutura

```
├── mkdocs.yml                  # navegação, tema, paleta e extensões do Markdown
├── requirements.txt            # versão fixa do mkdocs-material
├── .github/workflows/deploy.yml
└── docs/
    ├── index.md                # página inicial (apresentação + cards)
    ├── sobre.md
    ├── projetos/
    │   ├── index.md            # tabela com todos os projetos
    │   ├── traffic-brain.md
    │   ├── legislativo.md
    │   ├── painel-de-gastos.md
    │   └── outros.md
    └── assets/
        ├── outono.css          # paleta e componentes (tags, números de destaque)
        └── *.png               # capturas de tela
```

## Rodar localmente

```bash
pip install -r requirements.txt
mkdocs serve        # http://127.0.0.1:8000, recarrega a cada alteração
```

Antes de publicar, confira se o build passa no modo estrito, que falha com link quebrado ou página fora da navegação:

```bash
mkdocs build --strict
```

## Adicionar um projeto

1. Crie `docs/projetos/<nome>.md` seguindo a estrutura dos outros cases:
   - tags da stack e botões ("Ver no ar", "Código no GitHub")
   - bloco `numeros` com 3 destaques
   - **O problema** → **Arquitetura** (Mermaid) → **Decisões de engenharia** → **Limitações e próximos passos**
2. Registre a página em `nav:` no `mkdocs.yml`.
3. Adicione uma linha em `docs/projetos/index.md` e, se for destaque, um card em `docs/index.md`.

Componentes disponíveis no Markdown:

```html
<span class="tag">dbt</span>

<div class="numeros" markdown>
<div><strong>R$ 0</strong><span>infraestrutura mensal</span></div>
</div>
```

```markdown
[Ver no ar](https://...){ .md-button .md-button--primary }
```

## Deploy

O workflow `deploy.yml` roda a cada push na `main` (ou manualmente na aba Actions): instala as dependências, faz o build com `--strict` e publica no GitHub Pages.

Em **Settings → Pages**, a fonte precisa estar como **GitHub Actions**. No modo "Deploy from a branch", o GitHub publica os arquivos Markdown crus, e o site dá 404.

> Ao trocar o CSS, prefira mudar o nome do arquivo (e o `extra_css` no `mkdocs.yml`): o GitHub Pages deixa arquivos em cache por até 10 minutos, e um nome novo obriga o navegador a baixar a versão atualizada.

## Contato

[LinkedIn](https://www.linkedin.com/in/maricoxta) · [GitHub](https://github.com/maricoxta)
