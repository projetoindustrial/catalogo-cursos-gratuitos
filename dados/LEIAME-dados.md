# Dados do catálogo (`cursos.csv` / `cursos.jsonl`)

**Origem:** snapshot v19c (30/09/2026) do banco do catálogo, exportado em 20/12/2026 da API pública do IndústriaEDU. Substitui a versão v12 (21/09/2026). 16.475 registros: 7.888 ofertas atuais e 8.587 linhas do censo PNP 2023 (histórico, 594 cursos distintos).

**Colunas (as dez primeiras são o contrato estável):** `nome`, `instituicao` (pode vir vazia), `carga_horaria` (horas, vazia se não informada), `nivel`, `url`, `trilha`, `trilha_nome`, `papel` (`modulo`, `referencia` ou `alternativa_idioma`), `situacao` (`atual` ou `historico_pnp_2023`), `bloco`. Acrescentadas nesta versão: `fonte` (portal ou instituição de origem) e `id_d1` (número do registro no snapshot; vale só para esta versão).

**Páginas de listagem:** em parte dos registros a `url` aponta para uma página de listagem ou trilha da instituição (Escola Fundação Itaú, HubSpot Academy, SCTEC, Mailchimp Academy, Salesforce Trailhead), e não para um curso isolado.

**Ficam de fora:** cursos pagos ou restritos a servidores/colaboradores, e 29 cursos da UEMA sem endereço publicado, até haver URL.

**Aviso:** as páginas estáticas deste repositório (`hub.html`, páginas de bloco e de trilha, `index.html`, `llms.txt`, `sitemap.xml`) foram geradas da versão v12 e ainda mostram 13.411 registros até serem regeneradas.
