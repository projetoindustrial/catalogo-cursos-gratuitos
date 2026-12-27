#!/usr/bin/env python3
"""Confere as páginas geradas contra os dados. Uso: python3 teste/validar_paginas.py [raiz] (padrão .)"""
import glob, json, os, re, sys
R = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/') + '/'
rows = [json.loads(l) for l in open(R + 'dados/cursos.jsonl', encoding='utf-8') if l.strip()]
atual = sum(1 for r in rows if r['situacao'] == 'atual'); hist = len(rows) - atual
erros = []
def err(m): erros.append(m); print('ERRO:', m)
# 1) todas as linhas aparecem nas páginas de trilha
tot = sum(len(re.findall('<article>', open(f, encoding='utf-8').read())) for f in glob.glob(R + 'trilhas/*.html') if not f.endswith('index.html'))
if tot != len(rows): err(f'artigos nas trilhas {tot} != linhas {len(rows)}')
# 2) hub e blocos
def dados(f): return json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(R + f, encoding='utf-8').read(), re.S).group(1).replace('\\u003c', '<'))
hub = dados('hub.html')
if len(hub['cursos']) != len(rows): err(f"hub {len(hub['cursos'])} != {len(rows)}")
if sum(b['n_atuais'] for b in hub['blocos']) != atual: err('n_atuais dos blocos não soma a oferta atual')
n = 0
for b in hub['blocos']:
    d = dados(b['url']); n += len(d['cursos'])
    if len(d['cursos']) != b['n_cursos']: err(f"bloco {b['nome']}: {len(d['cursos'])} != {b['n_cursos']}")
    for t in d['trilhas']:
        if not t['mods']: err(f"bloco {b['nome']} trilha {t['cod']} sem módulos")
if n != len(rows): err('soma dos blocos != linhas')
# 3) o destaque é a oferta atual: nenhum texto fala o total técnico como número de cursos
txt = ''.join(open(R + f, encoding='utf-8').read() for f in ['index.html', 'llms.txt'])
for ruim in (f'{len(rows):,}'.replace(',', '.') + ' registros de cursos', f'{len(rows):,}'.replace(',', '.') + ' cursos'):
    if ruim in txt: err('total técnico apresentado como cursos: ' + ruim)
if f'{atual:,}'.replace(',', '.') + ' registros no catálogo' not in txt: err('destaque da oferta atual ausente')
for velho in ('13.411', '13411', '4.824'):
    for f in glob.glob(R + '*.html') + glob.glob(R + 'trilhas/*.html') + [R + 'llms.txt']:
        t = re.sub(r'<script id="data".*?</script>', '', open(f, encoding='utf-8').read(), flags=re.S)
        if velho in t: err(f'{os.path.basename(f)} ainda contém {velho}')
# 3b) links marcados: cada registro marcado aparece uma vez nas trilhas e no hub
marcados = sum(1 for r in rows if r.get('url_status') in ('quebrado', 'redireciona_inicio'))
nas_trilhas = sum(len(re.findall(r'link com problema em|link leva à página inicial', open(f, encoding='utf-8').read())) for f in glob.glob(R + 'trilhas/*.html'))
if nas_trilhas != marcados: err(f'marcas nas trilhas {nas_trilhas} != {marcados}')
if sum(1 for c in hub['cursos'] if len(c) > 9) != marcados: err('marcas no hub divergem dos dados')
# 4) sitemap só aponta para arquivos existentes e cobre todas as páginas
urls = re.findall(r'<loc>https://projetoindustrial.github.io/catalogo-cursos-gratuitos/(.*?)</loc>', open(R + 'sitemap.xml', encoding='utf-8').read())
for u in urls:
    p = R + (u or 'index.html'); p = p + 'index.html' if p.endswith('/') else p
    if not os.path.exists(p): err('sitemap aponta para arquivo inexistente: ' + u)
paginas = {os.path.relpath(f, R) for f in glob.glob(R + 'trilhas/*.html') if not f.endswith('index.html') and 'http-equiv="refresh"' not in open(f, encoding='utf-8').read()} | {b['url'] for b in hub['blocos']} | {'hub.html'}
falta = paginas - set(urls)
if falta: err(f'páginas fora do sitemap: {sorted(falta)[:5]}')
# 5) links internos das trilhas
for f in glob.glob(R + 'trilhas/*.html'):
    for l in re.findall(r'href="([a-z0-9-]+\.html)"', open(f, encoding='utf-8').read()):
        if not os.path.exists(R + 'trilhas/' + l): err(f'{os.path.basename(f)} -> {l} inexistente')
print(f'{atual} atuais + {hist} PNP = {len(rows)} linhas; {len(urls)} URLs no sitemap;', 'OK' if not erros else f'{len(erros)} erro(s)')
sys.exit(1 if erros else 0)
