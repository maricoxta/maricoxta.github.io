# Outros projetos

## Meu Planner

<span class="tag">Supabase</span><span class="tag">Edge Functions</span><span class="tag">Google Calendar API</span><span class="tag">OAuth</span>

[:material-web: Ver no ar](https://meu-planner-gray.vercel.app){ .md-button } [:fontawesome-brands-github: GitHub](https://github.com/maricoxta/meu-planner){ .md-button }

Planner pessoal integrado ao Google Agenda: tarefas com horário viram eventos, e o lembrete chega pelo app do Google.

- **Refresh token só no servidor:** o token de longa duração do Google fica numa tabela sem nenhuma policy para o navegador e é trocado por tokens de 1 hora numa Edge Function, que é a única que conhece o Client Secret.
- **RLS por usuária** e compartilhamento só leitura por e-mail, decidido no banco.

![Tela Hoje do planner](../assets/hoje-flores.png){ loading=lazy }

---

## Agente financeiro no WhatsApp

<span class="tag">Node.js</span><span class="tag">Webhook</span><span class="tag">Meta Cloud API</span><span class="tag">Excel COM</span>

[:fontawesome-brands-github: GitHub](https://github.com/maricoxta/agente-whatsapp-financeiro){ .md-button }

Mando `mercado - crédito - R$48,03` no WhatsApp e a despesa vira uma linha na minha planilha.

- **Ingestão orientada a eventos** (webhook) com um parser testado.
- **Destino hostil:** a planilha tem fórmulas e validações, então a gravação usa a automação do próprio Excel em vez de reescrever o arquivo.
- **Próximo passo:** trocar o Excel local por uma planilha na nuvem e o servidor por uma função serverless, eliminando a dependência do PC ligado.

---

## Agenda do Congresso

<span class="tag">Python</span><span class="tag">Flask</span><span class="tag">SQLite</span>

[:fontawesome-brands-github: GitHub](https://github.com/maricoxta/movimentacaocongressonacional){ .md-button }

**Meu primeiro pipeline de dados**, feito para o acompanhamento legislativo da Confederação Nacional de Municípios: extrai a agenda da Câmara e do Senado e classifica cada evento numa de 18 áreas técnicas.

Olhando hoje, eu mudaria a classificação por palavras-chave (impossível de medir), o agendador local (para quando o computador desliga) e as datas gravadas como texto. Essas lições viraram o [Legislativo BR](legislativo.md).
