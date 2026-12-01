---
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# Mari Costa

<p class="subtitulo">Engenheira de Dados · Analytics Engineer</p>

Vim da análise de dados para a engenharia. Construo pipelines pensando em quem vai **consumir** o dado: grão bem definido, métrica que fecha com a fonte e teste de qualidade antes do dashboard.

No trabalho uso **Databricks (PySpark), Azure DevOps, SQL e Power BI**. Nos projetos pessoais, testo stacks de **custo zero** para resolver problemas reais.

[Ver projetos](projetos/index.md){ .md-button .md-button--primary } [GitHub](https://github.com/maricoxta){ .md-button } [LinkedIn](https://www.linkedin.com/in/maricoxta){ .md-button }

</div>

## Projetos em destaque

<div class="grid cards" markdown>

-   :material-chart-timeline-variant: **traffic-brain**

    ---

    Pipeline de Meta Ads que cruza anúncios com **vendas reais** para descobrir qual anúncio vende, não só qual gera lead barato.

    <span class="tag">dlt</span><span class="tag">dbt</span><span class="tag">Postgres</span><span class="tag">GitHub Actions</span>

    [:octicons-arrow-right-24: Ler o case](projetos/traffic-brain.md)

-   :material-bank: **Legislativo BR**

    ---

    Dados abertos da Câmara e do Senado com dois jobs diários: carga da situação dos PLs e **classificação por tema com ML**.

    <span class="tag">Python</span><span class="tag">scikit-learn</span><span class="tag">Supabase</span><span class="tag">Next.js</span>

    [:octicons-arrow-right-24: Ler o case](projetos/legislativo.md)

-   :material-wallet-outline: **Painel de gastos**

    ---

    Ingestão de extratos bancários em **4 formatos**, categorização por regras e isolamento por usuária com Row Level Security.

    <span class="tag">Python</span><span class="tag">Flask</span><span class="tag">Supabase RLS</span><span class="tag">Vercel</span>

    [:octicons-arrow-right-24: Ler o case](projetos/painel-de-gastos.md)

</div>

Também tenho um [planner integrado ao Google Agenda, um agente de WhatsApp e meu primeiro ETL](projetos/outros.md) :octicons-arrow-right-24:

## Como eu trabalho

<div class="grid" markdown>

!!! tip "Custo como requisito"
    Escolho a ferramenta pelo volume do problema. Um cliente com milhares de linhas por dia não precisa de Spark: Postgres e dbt resolvem por R$ 0.

!!! tip "Qualidade antes do dashboard"
    Testes de reconciliação, contratos de schema e frescor das fontes rodam na CI, não depois que alguém reclama do número.

!!! tip "Decisão documentada"
    Cada projeto tem um README com o porquê das escolhas, as limitações conhecidas e o que eu faria diferente.

</div>
