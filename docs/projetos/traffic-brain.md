# traffic-brain

<span class="tag">Python</span><span class="tag">dlt</span><span class="tag">dbt-core</span><span class="tag">Postgres / Supabase</span><span class="tag">GitHub Actions</span><span class="tag">n8n</span>

[:fontawesome-brands-github: Código no GitHub](https://github.com/maricoxta/traffic-brain){ .md-button }

<div class="numeros" markdown>
<div><strong>28 dias</strong><span>janela de reprocessamento a cada carga</span></div>
<div><strong>8 marts</strong><span>fatos, dimensões e relatórios no dbt</span></div>
<div><strong>R$ 0</strong><span>infraestrutura mensal</span></div>
</div>

## O problema

Uma conta de geração de leads na Meta otimiza para **lead barato**. Mas lead barato não é venda: um anúncio pode ter o menor custo por lead da conta e quase nenhum comprador. A Meta não enxerga isso porque a venda acontece fora dela, na plataforma de pagamento.

O objetivo é um sistema que faça o trabalho operacional de um gestor de tráfego (monitorar, diagnosticar, recomendar e, no futuro, agir com aprovação), com o custo por **venda** como régua.

## Arquitetura

```mermaid
flowchart LR
  M[Meta Marketing API] --> D
  S[Fonte sintética] --> D
  G[Vendas · Greenn] --> D
  D[dlt<br/>merge idempotente] --> R[(Postgres<br/>raw)]
  R --> DBT[dbt<br/>staging → intermediate → marts<br/>snapshots + testes]
  DBT --> MT[(marts)]
  MT -- só leitura --> N[n8n<br/>e-mail das 8h]
  GA[GitHub Actions] -.-> D
  GA -.-> DBT
```

## Decisões de engenharia

**Reprocessar uma janela, não "só ontem".**
A Meta continua atribuindo conversões a dias passados por até 28 dias. Cada carga relê a janela inteira e faz *merge* por `(ad_id, date_start)`: valores revisados são sobrescritos, nada duplica. O estado incremental fica no próprio banco, então o runner do GitHub Actions pode ser descartável.

**Fonte trocável por contrato.**
A fonte sintética devolve exatamente o formato da Graph API (números como string, orçamento em centavos, campos vazios omitidos). Isso permitiu desenvolver e testar tudo sem uma conta real, e trocar para a API é uma variável de ambiente. O cliente real foi validado numa conta sandbox da Meta.

**LGPD desde a origem.**
E-mail e telefone dos leads nunca chegam ao banco em texto puro: são normalizados e gravados como SHA-256. As vendas recebem a mesma regra, e o cruzamento lead → venda é feito hash com hash.

**Taxas a partir de somas.**
CPL da semana é o gasto da semana dividido pelos leads da semana, nunca a média dos CPLs diários. `reach` e `frequency` não são somáveis entre dias, então ficam fora dos relatórios agregados.

**Regra antes de LLM.**
As recomendações (pausar, escalar, "anúncio isca") são regras explícitas no dbt, com limites editáveis e a justificativa em números. São auditáveis, baratas e fáceis de explicar ao dono da conta. O LLM entra onde gera texto: no briefing de lançamento, com aprovação humana (cerca de US$ 0,04 por briefing).

**Por que não um lakehouse.**
Um cliente gera milhares de linhas por dia. Spark ou Databricks seria custo e complexidade sem retorno, e o mesmo Postgres vai guardar o estado operacional das próximas fases.

## Atribuição de vendas

Cada venda é ligada a um anúncio em ordem de confiança:

1. **UTM do link** → vendas vindas de landing page
2. **Lead com o mesmo e-mail ou telefone (hash)**, até 30 dias antes da compra → último toque
3. Nenhum dos dois → **orgânica**, não conta para os anúncios

## Qualidade de dados

| Teste | Garante |
|---|---|
| `assert_clicks_consistent` | cliques no link ≤ cliques totais ≤ impressões |
| `assert_lead_breakdown_consistent` | leads totais = formulário + landing page |
| `assert_form_leads_reconcile` | leads dos Insights batem com os leads individuais |
| `assert_venda_depois_do_lead` | nenhuma venda atribuída a um lead posterior a ela |
| `dbt source freshness` | a carga do dia chegou |

A CI roda a pipeline inteira num Postgres descartável a cada push: lint, testes Python, **duas cargas sintéticas em datas diferentes** (para exercitar o reprocessamento) e `dbt build`.

## Limitações e próximos passos

- O conector real da plataforma de pagamento ainda não existe; as vendas vêm da fonte sintética.
- Insights e leads ainda não foram validados com dados reais, porque a sandbox não veicula anúncios.
- Próximas fases: execução de ações com aprovação humana e log de auditoria, depois autonomia limitada por guardrails.
