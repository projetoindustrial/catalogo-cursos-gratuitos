#!/usr/bin/env python3
"""Gera as páginas estáticas do Catálogo de cursos gratuitos a partir dos dados do repositório.

Entradas (em --dados, padrão dados/):
  cursos.jsonl  uma linha por registro: id_d1, nome, instituicao, carga_horaria, nivel, url,
                trilha, papel, situacao, bloco (nome), modulo (ordem do módulo na trilha)
  trilhas.json  lista de trilhas: codigo, nome, situacao, modulos[{ordem, fase, nome, tipo_modulo}]
Saídas (em --saida, padrão raiz do repositório): hub.html, 6 páginas de bloco, index.html,
  llms.txt, sitemap.xml e trilhas/*.html. Os modelos de HTML ficam em tools/templates/.
Uso: python3 tools/gerar_paginas.py [--dados dados] [--saida .] [--data AAAA-MM-DD] [--legado]
  --legado reproduz a redação antiga (total de linhas em destaque); só serve para testar o gerador.
Regra de comunicação: o destaque é a OFERTA ATUAL; o censo PNP 2023 é histórico e vem à parte.
Só biblioteca padrão."""
import argparse, collections, datetime, html, json, os, re

BASE = "https://projetoindustrial.github.io/catalogo-cursos-gratuitos/"
BLOCOS = [
    (1, "Saúde", "saude", "Cursos de saúde pública (AVASUS, MS/UFRN), organizados por tema."),
    (2, "Empreendedorismo e Gestão", "empreendedorismo-gestao", "Cursos de empreendedorismo e gestão de negócios (Sebrae)."),
    (3, "Governo e Administração Pública", "governo-administracao-publica", "Cursos de governo e administração pública (EVG/ENAP e parceiros)."),
    (4, "Educação Superior e Extensão", "educacao-superior-extensao", "Cursos de extensão universitária (Lumina/UFRGS e Eskada/UEMA)."),
    (5, "Educação Profissional e Tecnológica", "educacao-profissional-tecnologica", "Rede Federal (IFs): cursos atuais e censo de oferta PNP 2023 (técnico, tecnólogo, graduação, pós)."),
    (6, "Treinamento Corporativo e Setorial", "treinamento-corporativo-setorial", "Programas e portais de treinamento de empresas e setores (referências, sem carga horária definida) e cursos livres de parceiros (Eu Capacito)."),
]
TIPO = {"sequencial": "soma de cursos", "alternativas": "alternativas de formação", "curado": "módulo curado", "referencias": "referências"}
POR_PAGINA = 400
DATA_CATALOGO = "30/09/2026"   # data do banco de origem (v19c); atualizar junto com os dados
MARCAS = {"quebrado": 1, "redireciona_inicio": 2}   # url_status que aparece marcado nas páginas
NAV = '<header><nav class="mig" aria-label="Navegação"><a href="../">Catálogo</a><a href="../hub.html">Busca interativa</a><a href="../trilhas/">Trilhas</a><a href="../dados/cursos.csv">Baixar CSV</a><a href="https://projetoindustrial.github.io/">Projeto Industrial</a></nav></header>'
AVISO = '<p class="aviso mut">Registros de ofertas atuais e do censo de oferta PNP 2023 (histórico, marcado como &quot;censo PNP 2023&quot;). Confirme vagas, datas e gratuidade na página do curso. Os números deste catálogo e do Portal Rede Federal são recortes diferentes.</p>'
# trechos de JavaScript dos modelos trocados na redação nova (oferta atual em destaque)
# o marcador de link (índice 10 no bloco, 9 no hub) só existe em linhas marcadas
JS_MARCA_BLOCO = "if(c[9]==='historico_pnp_2023')li.appendChild(el('span','ds-badge','censo PNP 2023'));"
JS_MARCA_HUB = "if(c.q==='historico_pnp_2023')li.appendChild(el('span','ds-badge','censo PNP 2023'));"
JS_BLOCO = [("document.getElementById('tot').textContent='· '+C.length.toLocaleString('pt-BR')+' cursos em '+D.trilhas.length+' trilhas';",
             "var A=C.filter(function(r){return r[9]==='atual';}).length,H=C.length-A;document.getElementById('tot').textContent='· '+A.toLocaleString('pt-BR')+' ofertas atuais'+(H?' e '+H.toLocaleString('pt-BR')+' do censo PNP 2023 (histórico)':'')+' em '+D.trilhas.length+' trilhas';")]
JS_HUB = [("fmt(b.n_cursos)+' cursos · '+b.n_trilhas+' trilhas'", "fmt(b.n_atuais)+' ofertas atuais · '+b.n_trilhas+' trilhas'"),
          ("d.appendChild(el('p',null,b.desc));", "d.appendChild(el('p',null,b.desc));if(b.n_hist)d.appendChild(el('p','sub','Inclui também '+fmt(b.n_hist)+' ofertas do censo PNP 2023 (histórico), contadas à parte.'));"),
          ("fmt(ids.length)+' cursos encontrados'", "fmt(ids.length)+' resultados'")]


PULAR = '''<style>.pular{position:absolute;left:8px;top:-99px;z-index:2147483000;background:#fff;color:#0b3d4f;padding:10px 14px;border:2px solid #0b3d4f;border-radius:6px}.pular:focus{top:8px}main,main[id]{scroll-margin-top:calc(var(--pi-h,56px) + 8px)}a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,summary:focus-visible{outline:3px solid #c77700;outline-offset:2px}</style>
<a class="pular" href="#conteudo" onclick="var m=document.getElementById('conteudo');m.tabIndex=-1;m.focus();m.scrollIntoView();return false">Pular para o conteúdo</a>'''

CSP = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\' https://projetoindustrial.github.io; script-src \'self\' \'unsafe-inline\' https://projetoindustrial.github.io; style-src \'self\' \'unsafe-inline\' https://projetoindustrial.github.io; font-src \'self\' data: https://projetoindustrial.github.io; img-src \'self\' data: blob: https:; connect-src \'self\' blob: data: https://projetoindustrial.github.io; worker-src \'self\' blob:; object-src \'none\'; base-uri \'self\'; form-action \'self\'">'

def jsonld_piloto(pagina, raiz):
    """Piloto 1.5: ItemList de Course numa página de área, só com campos que o dado tem."""
    linhas = [json.loads(l) for l in open(os.path.join(raiz, "dados", "cursos.jsonl"), encoding="utf-8")]
    itens, vistos = [], set()
    for c in linhas:
        u = c.get("url")
        if c.get("bloco") != "Saúde" or c.get("url_status") != "respondeu" or not u or u in vistos or not c.get("fonte"):
            continue
        vistos.add(u)
        itens.append({"@type": "ListItem", "position": len(itens) + 1, "item": {"@type": "Course", "name": c["nome"],
                      "url": u, "provider": {"@type": "Organization", "name": c["instituicao"] or c["fonte"]}}})
        if len(itens) == 50:
            break
    bloco = json.dumps({"@context": "https://schema.org", "@type": "ItemList", "itemListElement": itens}, ensure_ascii=False).replace("<", "\\u003c")
    return pagina.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % bloco, 1) if itens else pagina


def data_verificacao(cursos):
    d = max((c.get("verificado_em") or "" for c in cursos), default="")
    return "/".join(reversed(d.split("-"))) if d else ""


def texto_marca(m, quando):
    return f"link com problema em {quando}" if m == 1 else f"link leva à página inicial ({quando})"


def fmt(n):
    return f"{n:,}".replace(",", ".")


def h(s):
    return html.escape(s or "")


def href(u):
    """Endereço sem esquema vira https://..., sem espaços (tratamento herdado das páginas v12)."""
    u = (u or "").strip()
    return u if re.match(r"^https?://", u) else "https://" + u.replace(" ", "")


def carregar(dados, legado=False):
    cursos = [json.loads(l) for l in open(os.path.join(dados, "cursos.jsonl"), encoding="utf-8") if l.strip()]
    trilhas = {t["codigo"]: t for t in json.load(open(os.path.join(dados, "trilhas.json"), encoding="utf-8"))}
    nome_bloco = {b[1]: b[0] for b in BLOCOS}
    for c in cursos:
        c["bid"] = nome_bloco[c["bloco"]]
        c["modulo"] = c.get("modulo")
    # ordem estável do catálogo: bloco, trilha, módulo (sem módulo primeiro), nome
    # (no modo --legado mantém a ordem recebida, para reproduzir páginas antigas)
    if not legado:
        cursos.sort(key=lambda c: (c["bid"], c["trilha"], -1 if c["modulo"] is None else c["modulo"], c["nome"]))
    return cursos, trilhas


def totais(cursos):
    a = sum(1 for c in cursos if c["situacao"] == "atual")
    hi = [c for c in cursos if c["situacao"] != "atual"]
    return a, len(hi), len({c["nome"].strip().lower() for c in hi})


def descricao(cursos, trilhas, legado):
    a, hi, pnp = totais(cursos)
    nt = len({c["trilha"] for c in cursos})
    por = collections.defaultdict(lambda: [0, 0])
    for c in cursos:
        por[c["bid"]][0 if c["situacao"] == "atual" else 1] += 1
    if legado:
        blocos = "; ".join(f"{n} ({por[i][0] + por[i][1]} cursos)" for i, n, _, _ in BLOCOS)
        return (f"{fmt(len(cursos))} registros de cursos gratuitos em {len(BLOCOS)} blocos e {nt} trilhas "
                f"({fmt(a)} ofertas atuais e {fmt(hi)} do censo PNP 2023, histórico). Blocos: {blocos}.")
    return (f"{fmt(a)} registros de cursos gratuitos no catálogo de {DATA_CATALOGO}, em {len(BLOCOS)} áreas e {nt} trilhas, além do histórico do censo PNP 2023. "
            "Áreas: " + " · ".join(n for _, n, _, _ in BLOCOS) + ".")


def meta300(texto, legado):
    """Meta description: no modo legado corta em 300 caracteres como a versão antiga; no novo, corta na última palavra inteira."""
    if legado:
        return texto[:300]
    if len(texto) <= 300:
        return texto
    return texto[:300].rsplit(" ", 1)[0].rstrip(";,.( ") + "…"


def json_embutido(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def modelo(nome):
    return open(os.path.join(os.path.dirname(__file__), "templates", nome), encoding="utf-8").read()


def pagina_bloco(bid, nome, slug, desc, cursos, trilhas, legado):
    quando = data_verificacao(cursos)
    rows = [c for c in cursos if c["bid"] == bid]
    cur = [[c["id_d1"], c["nome"], c["instituicao"] or "", c["carga_horaria"], c["nivel"], c["url"] or "", c["trilha"], c["modulo"], c["papel"], c["situacao"]]
           + ([MARCAS[c.get("url_status")]] if not legado and c.get("url_status") in MARCAS else []) for c in rows]
    por_trilha = {}
    for r in cur:
        por_trilha.setdefault(r[6], set()).add(r[7])
    lista = []
    cont = collections.Counter(r[6] for r in cur)
    # mais cursos primeiro, empate por código (as páginas antigas dos blocos 4 e 6 saíram por código: quirk só do --legado)
    ordem = sorted(por_trilha) if (legado and bid in (4, 6)) else sorted(por_trilha, key=lambda k: (-cont[k], k))
    for cod in ordem:
        mods = {m["ordem"]: m for m in trilhas[cod]["modulos"]}
        ms = []
        for o in sorted(x for x in por_trilha[cod] if x is not None):
            m = mods[o]
            ms.append([o, m["fase"], m["nome"], TIPO.get(m["tipo_modulo"], m["tipo_modulo"])])
        lista.append(dict(cod=cod, nome=trilhas[cod]["nome"], situacao=trilhas[cod]["situacao"], mods=ms))
    t = modelo("bloco.tpl")
    if not legado and quando:
        assert JS_MARCA_BLOCO in t, "trecho de JS do modelo de bloco mudou"
        t = t.replace(JS_MARCA_BLOCO, JS_MARCA_BLOCO + f"if(c[10])li.appendChild(el('span','ds-badge',c[10]===1?'{texto_marca(1, quando)}':'{texto_marca(2, quando)}'));")
    if not legado:
        for old, new in JS_BLOCO:
            assert old in t, "trecho de JS do modelo de bloco mudou"
            t = t.replace(old, new)
    dados = json_embutido(dict(bloco=dict(id=bid, nome=nome), trilhas=lista, cursos=cur))
    html_ = t.replace("@@SLUG@@", slug).replace("@@NOME@@", nome).replace("@@DESC@@", desc).replace("@@DATA@@", dados)
    return html_, cur, lista


def gerar(dados, saida, data, legado):
    cursos, trilhas = carregar(dados, legado)
    a, hi, pnp = totais(cursos)
    nt = len({c["trilha"] for c in cursos})
    desc = descricao(cursos, trilhas, legado)
    saidas = {}
    hub_blocos, hub_cursos, hub_trilhas, manifest = [], [], set(), {}
    for bid, nome, slug, d in BLOCOS:
        pg, cur, lista = pagina_bloco(bid, nome, slug, d, cursos, trilhas, legado)
        saidas[f"{slug}.html"] = pg
        na = sum(1 for r in cur if r[9] == "atual")
        manifest[slug] = dict(nome=nome, n=len(cur), na=na, nh=len(cur) - na, nt=len(lista))
        hub_blocos.append(dict(id=bid, nome=nome, desc=d, n_cursos=len(cur), n_trilhas=len(lista), url=f"{slug}.html"))
        if not legado:
            hub_blocos[-1].update(n_atuais=na, n_hist=len(cur) - na)
        for r in cur:
            hub_cursos.append([r[1], r[2], r[3], r[4], r[5], r[6], r[8], r[9], bid] + r[10:])
            hub_trilhas.add(r[6])
    ht = [dict(cod=c, nome=trilhas[c]["nome"]) for c in sorted(hub_trilhas)]
    hub = modelo("hub.tpl")
    quando = data_verificacao(cursos)
    if not legado and quando:
        assert JS_MARCA_HUB in hub and "b:String(r[8])," in hub, "trecho de JS do modelo do hub mudou"
        hub = hub.replace("b:String(r[8]),", "b:String(r[8]),f:r[9],")
        hub = hub.replace(JS_MARCA_HUB, JS_MARCA_HUB + f"if(c.f)li.appendChild(el('span','ds-badge',c.f===1?'{texto_marca(1, quando)}':'{texto_marca(2, quando)}'));")
    if not legado:
        for old, new in JS_HUB:
            assert old in hub, "trecho de JS do modelo do hub mudou"
            hub = hub.replace(old, new)
    sub_leg = f"{fmt(len(cursos))} registros em {len(BLOCOS)} blocos e {nt} trilhas: {fmt(a)} ofertas atuais e {fmt(hi)} do censo de oferta PNP 2023 (histórico, Rede Federal). Sem teto de horas."
    sub_new = f"{fmt(a)} ofertas atuais segundo o catálogo de {DATA_CATALOGO}, em {len(BLOCOS)} blocos e {nt} trilhas, mais {fmt(hi)} linhas do censo de oferta PNP 2023 (histórico, Rede Federal; {fmt(pnp)} cursos distintos). Sem teto de horas."
    hub = (hub.replace("@@META@@", h(meta300(desc, legado))).replace("@@JSONLD@@", json.dumps(desc, ensure_ascii=False)[1:-1])
              .replace("@@SUB@@", sub_leg if legado else sub_new)
              .replace("@@DATA@@", json_embutido(dict(blocos=hub_blocos, trilhas=ht, cursos=hub_cursos))))
    saidas["hub.html"] = hub
    # trilhas
    por_t = collections.defaultdict(list)
    for c in cursos:
        por_t[c["trilha"]].append(c)
    indice = []
    for cod in sorted(por_t):
        rows = por_t[cod]
        slug = cod.lower()
        n = len(rows)
        paginas = [rows[i:i + POR_PAGINA] for i in range(0, n, POR_PAGINA)] or [[]]
        nomes = [f"{slug}-{i + 1}.html" if len(paginas) > 1 else f"{slug}.html" for i in range(len(paginas))]
        titulo = f"Trilha {cod} — {trilhas[cod]['nome']}"
        ta = sum(1 for r in rows if r["situacao"] == "atual")
        if legado:
            resumo = f"{n} cursos nesta trilha."
        else:
            resumo = f"{fmt(ta)} ofertas atuais nesta trilha" + (f" e {fmt(n - ta)} linhas do censo PNP 2023 (histórico)." if n - ta else ".")
        pag = ""
        if len(paginas) > 1:
            pag = '<p class="mut">Página {} de {}: '.format("%d", len(paginas)) + " ".join(f'<a href="{nm}">{i + 1}</a>' for i, nm in enumerate(nomes)) + "</p>"
        for i, (pg, fn) in enumerate(zip(paginas, nomes)):
            arts = ""
            for r in pg:
                nome = h(r["nome"])
                tit = f'<a href="{h(href(r["url"]))}" rel="noopener">{nome}</a>' if r["url"] else f'{nome} <span class="mut">(sem link no registro)</span>'
                meta = []
                if r["instituicao"]:
                    meta.append(h(r["instituicao"]))
                meta.append(h(r["nivel"]))
                if r["carga_horaria"]:
                    meta.append(f'{round(r["carga_horaria"])} h')
                meta.append(h(next(b[1] for b in BLOCOS if b[0] == r["bid"])))
                if r["papel"] == "referencia":
                    meta.append("referência")
                elif r["papel"] == "alternativa_idioma":
                    meta.append("versão em outro idioma")
                if r["situacao"] == "historico_pnp_2023":
                    meta.append("censo PNP 2023")
                if not legado and r.get("url_status") in MARCAS:
                    meta.append(texto_marca(MARCAS[r["url_status"]], quando))
                arts += f'<article><h3>{tit}</h3><p class="mut">{" · ".join(meta)}</p></article>'
            pagina_txt = (pag % (i + 1)) if pag else ""
            desc_t = f"{n} cursos gratuitos da trilha {h(trilhas[cod]['nome'])}, com instituição, nível e carga horária." if legado else f"{fmt(ta)} ofertas atuais de cursos gratuitos da trilha {h(trilhas[cod]['nome'])}, com instituição, nível e carga horária."
            saidas["trilhas/" + fn] = (
                '<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
                f'<title>{h(titulo)} (cursos gratuitos)</title>\n<meta name="description" content="{desc_t}">\n'
                f'<link rel="canonical" href="{BASE}trilhas/{fn}">\n<link rel="stylesheet" href="../estatico.css">\n'
                f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": titulo, "numberOfItems": n}, ensure_ascii=False)}</script>\n'
                f'</head>\n<body>\n{NAV}\n<main>\n<h1>{h(titulo)}</h1><p>{resumo}</p>{pagina_txt}{arts}{pagina_txt}\n{AVISO}\n</main>\n</body>\n</html>\n')
        indice.append((nomes[0], titulo, n, ta))
    if legado:
        li = "".join(f'<li><a href="{fn}">{h(t)}</a> — {n} cursos</li>' for fn, t, n, ta in indice)
        corpo = f"<h1>Trilhas</h1><p>{len(cursos)} registros em {len(indice)} trilhas.</p><ul>{li}</ul>"
        desc_i = f"{len(indice)} trilhas com {sum(c['n'] for c in manifest.values()) - sum(1 for c in cursos if c['papel'] == 'alternativa_idioma')} cursos."
    else:
        li = "".join(f'<li><a href="{fn}">{h(t)}</a> — {fmt(ta)} ofertas atuais' + (f" · {fmt(n - ta)} do censo PNP 2023 (histórico)" if n - ta else "") + "</li>" for fn, t, n, ta in indice)
        corpo = f"<h1>Trilhas</h1><p>{fmt(a)} ofertas atuais (catálogo de {DATA_CATALOGO}) e {fmt(hi)} linhas do censo PNP 2023 (histórico) em {len(indice)} trilhas.</p><ul>{li}</ul>"
        desc_i = f"{len(indice)} trilhas com {fmt(a)} ofertas atuais de cursos gratuitos."
    saidas["trilhas/index.html"] = (
        '<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f'<title>Trilhas — Catálogo de cursos gratuitos</title>\n<meta name="description" content="{desc_i}">\n'
        f'<link rel="canonical" href="{BASE}trilhas/">\n<link rel="stylesheet" href="../estatico.css">\n</head>\n<body>\n{NAV}\n<main>\n{corpo}\n{AVISO}\n</main>\n</body>\n</html>\n')
    # index.html
    soma_trilhas = sum(m["nt"] for m in manifest.values())
    idx = modelo("index.tpl")
    if legado:
        strong = f"<strong>{nt} trilhas · {fmt(len(cursos))} cursos em {len(BLOCOS)} blocos.</strong> Uma trilha pode ter cursos em mais de um bloco; por isso, somando as trilhas de cada bloco, o total é {soma_trilhas}."
        lis = "".join(f'<li><a href="{s}.html">{m["nome"]}</a><div class="meta">{fmt(m["n"])} cursos · {m["nt"]} trilhas</div></li>' for s, m in manifest.items())
    else:
        strong = f"<strong>{fmt(a)} registros no catálogo de {DATA_CATALOGO} · {nt} trilhas · {len(BLOCOS)} áreas.</strong> Há ainda o histórico do censo PNP 2023 (outras {fmt(hi)} ofertas), contado à parte. Uma trilha pode aparecer em mais de uma área — por isso a soma por área passa de {nt}. Cada área tem o seu mini-site. Sem limite de carga horária."
        lis = "".join(f'<li><a href="{s}.html">{m["nome"]}</a><div class="meta">{fmt(m["na"])} registros atuais' + (' · + histórico do censo PNP 2023' if m["nh"] else "") + f' · {m["nt"]} trilhas</div></li>' for s, m in manifest.items())
    idx = (idx.replace("@@META@@", h(meta300(desc, legado))).replace("@@JSONLD@@", json.dumps(desc, ensure_ascii=False)[1:-1])
              .replace("@@STRONG@@", strong).replace("@@HIST@@", fmt(hi)).replace("@@LI@@", lis).replace("@@HEADLINE@@", h(desc)))
    saidas["index.html"] = idx
    # llms.txt: preserva o bloco «Relacionados» mantido por outra ferramenta
    atual = open(os.path.join(saida, "llms.txt"), encoding="utf-8").read() if os.path.exists(os.path.join(saida, "llms.txt")) else ""
    rel = atual[atual.index("<!-- relacionados:inicio -->"):] if "<!-- relacionados:inicio -->" in atual else ""
    llms = (f"# Catálogo de cursos gratuitos\n\n> {desc}\n\n## Páginas\n- [Trilhas]({BASE}trilhas/)\n- [Busca interativa]({BASE}hub.html)\n\n## Dados\n- [CSV]({BASE}dados/cursos.csv)\n- [JSONL]({BASE}dados/cursos.jsonl)\n\n"
            "## Aviso\nOfertas atuais e censo PNP 2023 (histórico) são recortes diferentes; o Portal Rede Federal usa outro recorte. Confirme na página do curso.\n\n" + rel)
    saidas["llms.txt"] = llms
    # contagens.json: fonte única das contagens publicadas, sempre derivada dos dados
    if not legado:
        atuais = [c for c in cursos if c["situacao"] == "atual"]
        por_papel = collections.Counter(c["papel"] for c in atuais)
        saidas["dados/contagens.json"] = json.dumps({
            "catalogo_de": DATA_CATALOGO,
            "ofertas_atuais": a,
            "cursos_com_pagina_propria": por_papel["modulo"],
            "programas_e_portais_de_referencia": por_papel["referencia"],
            "alternativas_de_idioma": por_papel["alternativa_idioma"],
            "historico_censo_pnp_2023": {"ofertas": hi, "cursos_distintos": pnp},
            "trilhas": nt,
            "areas": len(BLOCOS),
        }, ensure_ascii=False, indent=2) + "\n"
    urls = ["", "hub.html", "trilhas/"] + [k for k in sorted(saidas) if k.startswith("trilhas/") and k != "trilhas/index.html"] + sorted(f"{b[2]}.html" for b in BLOCOS)
    saidas["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                             + "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{data}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    return saidas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dados", default="dados"); ap.add_argument("--saida", default=".")
    ap.add_argument("--data", default=datetime.date.today().isoformat()); ap.add_argument("--legado", action="store_true")
    a = ap.parse_args()
    s = gerar(a.dados, a.saida, a.data, a.legado)
    # Páginas de trilha antigas que deixaram de existir (a trilha passou a ter mais ou menos páginas) viram
    # redirecionamento para a primeira página da mesma trilha, para não quebrar links externos.
    pasta = os.path.join(a.saida, "trilhas")
    antigas = [f for f in (os.listdir(pasta) if os.path.isdir(pasta) else []) if f.endswith(".html") and "trilhas/" + f not in s]
    for f in antigas:
        stem = re.sub(r"-\d+$", "", f[:-5])
        novo = next((k[len("trilhas/"):] for k in sorted(s) if k.startswith("trilhas/") and re.sub(r"-\d+$", "", k[len("trilhas/"):-5]) == stem), None)
        destino = novo or "index.html"
        s["trilhas/" + f] = (f'<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8"><title>Página movida</title>'
                              f'<meta http-equiv="refresh" content="0; url={destino}"><link rel="canonical" href="{BASE}trilhas/{destino}">'
                              f'<meta name="robots" content="noindex"></head><body><p>Esta página mudou: <a href="{destino}">{destino}</a>.</p></body></html>\n')
    for k, v in s.items():
        if k.endswith(".html"):
            v = v.replace("</main>", '<p><a href="https://projetoindustrial.github.io/privacidade.html">Privacidade</a></p>\n</main>', 1)
        if k.endswith(".html") and "<main" in v and "Pular para" not in v:
            v = re.sub(r"<main\b(?![^>]*\bid=)", '<main id="conteudo"', v, count=1)
            if 'id="conteudo"' in v:
                v = re.sub(r"(<body\b[^>]*>)", lambda m: m[1] + "\n" + PULAR, v, count=1)
        if k == "saude.html":
            v = jsonld_piloto(v, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
        if k.endswith(".html"):
            v = re.sub(r"(<meta charset=[^>]*>)", lambda m: m[1] + "\n" + CSP, v, count=1, flags=re.I) if "Content-Security-Policy" not in v else v
        p = os.path.join(a.saida, k); os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
        open(p, "w", encoding="utf-8", newline="\n").write(v)
    print(f"{len(s)} arquivos gerados em {a.saida} ({len(antigas)} redirecionamentos de páginas de trilha antigas)")


if __name__ == "__main__":
    main()
