# Dados do catálogo (`cursos.csv` / `cursos.jsonl`)

**Origem:** snapshot v19c (30/09/2026) do banco do catálogo, exportado em 20/12/2026 da API pública do IndústriaEDU. Substitui a versão v12 (21/09/2026).

**O que o número significa:** a oferta atual são **7.888 registros** (`situacao = atual`), dos quais 4.654 são cursos com página própria, 3.219 são programas e portais de referência e 15 são alternativas de idioma. As outras 8.587 linhas (`historico_pnp_2023`) são o Censo PNP 2023 da Rede Federal, um retrato histórico com 594 cursos distintos repetidos por campus. O total de 16.475 linhas é só a soma técnica dos dois e **não deve ser citado como número de cursos disponíveis**.

**Colunas (as dez primeiras são o contrato estável):** `nome`, `instituicao` (pode vir vazia), `carga_horaria` (horas, vazia se não informada), `nivel`, `url`, `trilha`, `trilha_nome`, `papel` (`modulo`, `referencia` ou `alternativa_idioma`), `situacao` (`atual` ou `historico_pnp_2023`), `bloco`. Acrescentadas: `fonte` (portal ou instituição de origem), `id_d1` (número do registro no snapshot; vale só para esta versão) e `modulo` (ordem do módulo dentro da trilha, usada pelas páginas). `dados/trilhas.json` traz as trilhas e seus módulos.

**Páginas de listagem:** em parte dos registros a `url` aponta para uma página de listagem ou trilha da instituição (Escola Fundação Itaú, HubSpot Academy, SCTEC, Mailchimp Academy, Salesforce Trailhead), e não para um curso isolado.

**Ficam de fora:** cursos pagos ou restritos a servidores/colaboradores, e 29 cursos da UEMA sem endereço publicado, até haver URL.

**Páginas:** as páginas estáticas deste repositório são geradas destes dados por `tools/gerar_paginas.py` (ver `tools/LEIAME.md`).

## Verificação de links (22/12/2026)

Colunas `url_status` e `verificado_em`, só nas linhas `atual` (o censo PNP fica vazio).

| `url_status` | registros | significado |
|---|---|---|
| `respondeu` | 5.911 | o endereço respondeu (não garante que o curso esteja aberto ou gratuito) |
| `nao_verificavel` | 1.269 | o site bloqueia verificação automática |
| `inconclusivo` | 356 | sem resposta ou resultados divergentes; não tratar como quebrado |
| `quebrado` | 191 | página inexistente, confirmada também no navegador; marcada nas páginas |
| `redireciona_inicio` | 79 | leva à página inicial do site; marcada nas páginas |
| `sem_url` | 59 | registro sem endereço |
| `endereco_invalido` | 23 | o campo não é um endereço web |

Nada foi removido. A verificação não confirma inscrição aberta nem gratuidade. Numa amostra de 300 cursos, o nome apareceu na página em 94% dos casos fora da Rede Federal e em 32% na Rede Federal, cujos links são em geral páginas de listagem.

