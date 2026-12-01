# Legislativo BR

<span class="tag">Python</span><span class="tag">scikit-learn</span><span class="tag">Supabase</span><span class="tag">GitHub Actions</span><span class="tag">Next.js</span>

[:material-web: Ver no ar](https://legislativo-dashboard.vercel.app/){ .md-button .md-button--primary } [:fontawesome-brands-github: Código no GitHub](https://github.com/maricoxta/legislativo-dashboard){ .md-button }

<div class="numeros" markdown>
<div><strong>2 jobs</strong><span>diários e idempotentes</span></div>
<div><strong>2 Casas</strong><span>Câmara e Senado na mesma taxonomia</span></div>
<div><strong>R$ 0</strong><span>Vercel + Supabase + Actions gratuitos</span></div>
</div>

## O problema

As APIs de dados abertos do Legislativo são boas para consultar **um** projeto, mas ruins para perguntas agregadas:

- A API da Câmara **não filtra por situação**. Saber quantos PLs do ano estão aguardando parecer exigiria milhares de chamadas.
- A Câmara indexa temas com atraso, e o **Senado não usa a mesma taxonomia**. Não dá para comparar as Casas por tema.

A solução foi tirar o trabalho pesado do caminho do usuário: jobs em lote gravam tabelas prontas, e o painel só lê.

## Arquitetura

```mermaid
flowchart LR
  A1[Câmara<br/>arquivos anuais CSV] --> J1[Job situação<br/>06h]
  A1 --> J2
  A2[Câmara<br/>temas oficiais] --> J2[Job classificação<br/>07h · TF-IDF + LogReg]
  A3[Senado API] --> J2
  J1 --> T1[(camara_pl_situacao)]
  J2 --> T2[(pl_temas)]
  J2 --> T3[(classificacao_avaliacao)]
  T1 & T2 --> N[Next.js na Vercel]
```

## Job 1: situação dos PLs

- **Arquivo em lote em vez de API paginada:** um download por ano substitui milhares de requisições.
- **Idempotente:** upsert por `id`. Rodar duas vezes dá o mesmo resultado.
- **Contrato de colunas:** se a Câmara mudar o layout do CSV, o job **falha mostrando o cabeçalho recebido**, em vez de gravar lixo em silêncio.

## Job 2: classificação temática

O método do meu TCC, transformado em job de produção.

| Etapa | Decisão |
|---|---|
| Divisão dos dados | **Temporal**: treino nos 5 anos anteriores, validação e teste nos dois mais recentes. A divisão aleatória vazaria o vocabulário de leis futuras para o treino. |
| Baseline | Palavras-chave (M1), para provar que o modelo (M2) agrega |
| Ajuste | Grade de regularização e de **limiar de decisão**, escolhida pelo F1 na validação |
| Temas raros | Menos de 80 exemplos no treino → fora do modelo. Melhor não prever do que prever ruído. |
| Aplicação | PL já indexado mantém o **tema oficial**; os demais recebem o previsto |

**Linhagem do rótulo:** cada linha guarda `origem` (`oficial` ou `modelo`), a versão do modelo e as probabilidades. O painel sabe o que é dado e o que é inferência.

**Monitoramento:** cada execução grava parâmetros, métricas e F1 por tema em `classificacao_avaliacao`. Se o modelo piorar com dados novos, o histórico mostra.

## Limitações e próximos passos

- Testes automatizados dos jobs rodando em CI
- Alerta quando o F1 cair em relação à execução anterior
- Situação dos PLs do Senado no mesmo formato

!!! note "Evolução"
    Este projeto é a segunda versão do meu [primeiro ETL](outros.md#agenda-do-congresso), que classificava por palavras-chave, guardava em SQLite e dependia de um computador ligado.
