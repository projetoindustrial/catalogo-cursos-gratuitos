# Ferramentas do catálogo

**`gerar_paginas.py`** gera as páginas estáticas (hub, 6 blocos, trilhas, index, llms.txt, sitemap) a partir de `dados/cursos.jsonl` e `dados/trilhas.json`, com os modelos de `tools/templates/`. Só biblioteca padrão.

```
python3 tools/gerar_paginas.py --data AAAA-MM-DD     # regenera tudo na raiz do repositório
python3 tools/validar_paginas.py .                   # confere contagens, sitemap, links e a redação
```

- **Entrada:** `dados/cursos.jsonl` (cada linha traz `bloco`, `trilha`, `modulo`, `papel`, `situacao`…) e `dados/trilhas.json` (trilhas e módulos). Origem dos dados: snapshot v19c do banco do catálogo (ver `dados/LEIAME-dados.md`).
- **Regra de redação:** o destaque é a **oferta atual** (`situacao = atual`). O censo PNP 2023 é histórico e aparece à parte; o total de linhas nunca é citado como número de cursos.
- **Trilhas grandes** são partidas em páginas de 400 registros (`t23-1.html`, `t23-2.html`…). Páginas de trilha que deixam de existir viram redirecionamento (`meta refresh` + `canonical`), para não quebrar links externos.
- **`llms.txt`:** o bloco «Relacionados» (entre `<!-- relacionados:inicio -->` e `<!-- relacionados:fim -->`) é mantido por outra ferramenta e o gerador o preserva.
- **Teste do gerador:** com os dados da v12 reconstruídos a partir das páginas então publicadas, o modo `--legado` reproduziu 84 de 84 arquivos (79 idênticos byte a byte e 5 iguais salvo a ordem das linhas, diferença que já existia entre as páginas antigas). O relatório está no backlog do projeto.
- O workflow `paginas-em-dia.yml` falha se as páginas versionadas diferirem do que o gerador produz.
