# Painel de gastos

<span class="tag">Python</span><span class="tag">Flask</span><span class="tag">Supabase</span><span class="tag">Row Level Security</span><span class="tag">Vercel</span>

[:material-web: Ver no ar](https://painel-de-gastos-alcateia.vercel.app){ .md-button .md-button--primary }

!!! info "Código privado"
    O app é usado por alunas reais de uma mentoria financeira, então o repositório é privado. Posso mostrar o código numa entrevista.

<div class="numeros" markdown>
<div><strong>4 formatos</strong><span>OFX, CSV, XLSX e PDF</span></div>
<div><strong>1 núcleo</strong><span>roda local ou na nuvem</span></div>
<div><strong>R$ 0</strong><span>Vercel + Supabase gratuitos</span></div>
</div>

## O problema

Alunas de uma mentoria financeira preenchiam uma planilha à mão a partir dos extratos do banco. Cada banco exporta num formato diferente, e a categorização era repetitiva e sujeita a erro.

## Ingestão

- Lê **OFX/QFX, CSV, Excel e PDF**, detectando o formato pelo **conteúdo**, não pela extensão (bancos mandam CSV com extensão errada).
- Normaliza datas, valores e descrições e **deduplica** lançamentos já importados. Reimportar o mesmo extrato não duplica nada.
- Reconhece compras parceladas (`PARC 03/10`) e **projeta as parcelas futuras** como lançamentos previstos.
- Categoriza por **regras aprendidas** com as correções de cada aluna.
- Exporta de volta para a planilha modelo da mentoria, preservando fórmulas e gráficos.

## Arquitetura

```mermaid
flowchart LR
  A[Navegador<br/>HTML + JS + SVG] -- JWT --> B[Flask na Vercel]
  B --> C[Núcleo Python<br/>ingestão, categorização, orçamento]
  B -- token da usuária --> D[(Supabase Postgres<br/>RLS)]
  A -- login --> E[Supabase Auth]
  C -. modo local .-> F[(arquivos JSON)]
```

## Decisões de engenharia

**Segurança no banco, não na aplicação.**
O isolamento entre alunas é feito por **Row Level Security**. O servidor sempre fala com o banco usando o token da própria pessoa, nunca uma chave de serviço. Um bug na aplicação não vaza dados de outra aluna.

**Concorrência otimista.**
Cada gravação carrega uma versão. Se outra aba (ou a mentora) gravou no meio-tempo, o banco recusa e o pedido é refeito com os dados novos, em vez de um sobrescrever o outro.

**Auditoria e consentimento.**
Mentoras podem abrir o painel de uma aluna que aceitou o termo. Toda edição vira uma revisão que a aluna aceita ou rejeita, e todo acesso fica num registro de auditoria que a própria aluna consegue ver.

**Um núcleo, dois modos.**
O mesmo código roda no computador (servidor da biblioteca padrão e arquivos JSON) e na nuvem (Flask e Supabase). A troca é feita por uma `ContextVar` que aponta para o armazenamento da vez.
