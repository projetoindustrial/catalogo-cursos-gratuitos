<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>@@NOME@@</title>
<style>
*{box-sizing:border-box}
:root{--bg:#fafaf7;--fg:#1c1c1a;--mut:#6b6a64;--card:#fff;--bd:#dcdad2;--ac:#0b6b5d;--ac2:#e6f2ef;--warn:#8a5a00}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#161615;--fg:#eceae3;--mut:#a3a199;--card:#1f1f1d;--bd:#3a3936;--ac:#5cc4b0;--ac2:#1c2b28;--warn:#e0b45a}}
:root[data-theme="dark"]{--bg:#161615;--fg:#eceae3;--mut:#a3a199;--card:#1f1f1d;--bd:#3a3936;--ac:#5cc4b0;--ac2:#1c2b28;--warn:#e0b45a}
:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
html{background:var(--bg);scroll-padding-top:env(safe-area-inset-top,0px)}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
header{padding:20px 16px 8px;max-width:1100px;margin:0 auto}h1{margin:0 0 4px;font-size:1.4rem}.sub{color:var(--mut);margin:0}
main{max-width:1100px;margin:0 auto;padding:8px 16px 40px}
.bar{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
input[type=search],select{padding:8px 10px;border:1px solid var(--bd);border-radius:8px;background:var(--card);color:var(--fg);font:inherit;min-width:0;max-width:100%}
input[type=search]{flex:1 1 240px}select.wide{flex:1 1 100%;text-overflow:ellipsis}label.ck{display:flex;align-items:center;gap:6px;color:var(--mut)}
.mod{background:var(--card);border:1px solid var(--bd);border-radius:10px;margin:10px 0;overflow:hidden}
.mod>h3{margin:0;padding:10px 12px;font-size:.98rem;background:var(--ac2);display:flex;gap:8px;justify-content:space-between;flex-wrap:wrap}
.mod>h3 span{color:var(--mut);font-weight:400;font-size:.85rem}
ul{list-style:none;margin:0;padding:0}li{padding:9px 12px;border-top:1px solid var(--bd)}
li a{color:var(--ac);text-decoration:none;font-weight:600;overflow-wrap:anywhere}li a:hover{text-decoration:underline}
.meta{color:var(--mut);font-size:.85rem;margin-top:2px}.b{display:inline-block;border:1px solid var(--bd);border-radius:6px;padding:0 6px;margin-left:6px;font-size:.75rem;color:var(--warn)}
button.more{margin:10px 12px;padding:7px 12px;border:1px solid var(--bd);border-radius:8px;background:var(--card);color:var(--fg);cursor:pointer;font:inherit}
.note{color:var(--mut);font-size:.85rem;margin-top:24px;border-top:1px solid var(--bd);padding-top:12px}
.tt{margin:16px 0 4px;font-size:1.05rem}.tsub{color:var(--mut);font-size:.85rem;margin:0 0 6px}

</style><!-- Casca compartilhada do Projeto Industrial (menu único em /shell/nav.json) -->
<link rel="stylesheet" href="/shell/pi-shell.css">
<script src="/shell/pi-shell.js" defer data-pi-mode="full" data-pi-active="catalogo-cursos-gratuitos"></script>
<style id="ds-bridge">
/* Ponte do Design System v2 (tokens com contraste corrigido, out/2026). Remover este bloco desfaz. */
:root {
  --color-brand-deep: #08263d;
  --color-brand-petroleum: #0e5263;
  --color-brand-cyan: #009f9f;
  --color-brand-cyan-muted: #e6f7f7;
  --color-surface-page: #f4f7fa;
  --color-surface-card: #ffffff;
  --color-surface-sidebar: #ffffff;
  --color-surface-overlay: rgba(8, 38, 61, 0.45);
  --color-text-primary: #172b3a;
  --color-text-secondary: #526575;
  --color-text-inverse: #ffffff;
  --color-text-link: #0e5263;
  --color-text-link-hover: #08263d;
  --color-status-success: #136b49;
  --color-status-success-bg: #e8f5f0;
  --color-status-warning: #8a5a00;
  --color-status-warning-bg: #fdf3e3;
  --color-status-danger: #a82f2f;
  --color-status-danger-bg: #fceaea;
  --color-status-info: #0e5263;
  --color-status-info-bg: #e8eef2;
  --color-border-default: #d0d9e0;
  --color-border-strong: #7d8f9e;
  --color-border-focus: #0e5263;
  --color-focus-ring: 0 0 0 2px #ffffff, 0 0 0 4px #0e5263;
  --bg:var(--color-surface-page);--fg:var(--color-text-primary);--mut:var(--color-text-secondary);--card:var(--color-surface-card);--bd:var(--color-border-default);--ac:var(--color-text-link);--ac2:var(--color-brand-cyan-muted);--warn:var(--color-status-warning);
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --color-brand-deep: #0b1520;
    --color-brand-petroleum: #1a7a8c;
    --color-brand-cyan: #00c4c4;
    --color-brand-cyan-muted: #0d2a2e;
    --color-surface-page: #0b1520;
    --color-surface-card: #142333;
    --color-surface-sidebar: #0f1c28;
    --color-surface-overlay: rgba(0, 0, 0, 0.55);
    --color-text-primary: #e8eef2;
    --color-text-secondary: #8ba3b5;
    --color-text-inverse: #ffffff;
    --color-text-link: #5eb8c4;
    --color-text-link-hover: #00c4c4;
    --color-status-success: #2da56e;
    --color-status-success-bg: #0f2a1c;
    --color-status-warning: #d49a2a;
    --color-status-warning-bg: #2a220e;
    --color-status-danger: #e05555;
    --color-status-danger-bg: #2a1212;
    --color-status-info: #5eb8c4;
    --color-status-info-bg: #0f1c28;
    --color-border-default: #243447;
    --color-border-strong: #5f7890;
    --color-border-focus: #00c4c4;
    --color-focus-ring: 0 0 0 2px #0b1520, 0 0 0 4px #00c4c4;
    --bg:var(--color-surface-page);--fg:var(--color-text-primary);--mut:var(--color-text-secondary);--card:var(--color-surface-card);--bd:var(--color-border-default);--ac:var(--color-text-link);--ac2:var(--color-brand-cyan-muted);--warn:var(--color-status-warning);
  }
}
:root[data-theme="dark"] {
  --color-brand-deep: #0b1520;
  --color-brand-petroleum: #1a7a8c;
  --color-brand-cyan: #00c4c4;
  --color-brand-cyan-muted: #0d2a2e;
  --color-surface-page: #0b1520;
  --color-surface-card: #142333;
  --color-surface-sidebar: #0f1c28;
  --color-surface-overlay: rgba(0, 0, 0, 0.55);
  --color-text-primary: #e8eef2;
  --color-text-secondary: #8ba3b5;
  --color-text-inverse: #ffffff;
  --color-text-link: #5eb8c4;
  --color-text-link-hover: #00c4c4;
  --color-status-success: #2da56e;
  --color-status-success-bg: #0f2a1c;
  --color-status-warning: #d49a2a;
  --color-status-warning-bg: #2a220e;
  --color-status-danger: #e05555;
  --color-status-danger-bg: #2a1212;
  --color-status-info: #5eb8c4;
  --color-status-info-bg: #0f1c28;
  --color-border-default: #243447;
  --color-border-strong: #5f7890;
  --color-border-focus: #00c4c4;
  --color-focus-ring: 0 0 0 2px #0b1520, 0 0 0 4px #00c4c4;
  --bg:var(--color-surface-page);--fg:var(--color-text-primary);--mut:var(--color-text-secondary);--card:var(--color-surface-card);--bd:var(--color-border-default);--ac:var(--color-text-link);--ac2:var(--color-brand-cyan-muted);--warn:var(--color-status-warning);
}
/* DS v2.1: foco visível e alvos de toque >= 44px */
:focus-visible { outline: 2px solid var(--color-border-focus); outline-offset: 2px; }
@media (pointer: coarse) { button, select, summary, [role="button"], [role="tab"] { min-height: 44px; } }
</style>
<style id="ds-extra">
/* DS v2.4: tokens extras e componentes StatusBadge/EmptyState (ver COMPONENTES.md). Remover este bloco desfaz. */
:root{--control-height-sm:32px;--font-size-meta:0.8125rem;--font-size-caption:0.75rem;--font-weight-medium:500;--space-1:0.25rem;--space-2:0.5rem;--space-3:0.75rem;--space-4:1rem;--space-6:1.5rem;--space-12:3rem;--radius-md:8px;--radius-lg:12px;--radius-full:9999px;--font-size-h3:1.0625rem;--font-size-body:0.9375rem;--font-size-label:0.75rem;--font-weight-semibold:600;--control-height-md:40px;--control-touch-min:44px;--shadow-focus:var(--color-focus-ring);--color-surface-hover:#e8eaeb;--color-status-caution:#b84f12;--color-status-caution-bg:#fbf4f1;}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--color-surface-hover:#293746;--color-status-caution:#fa9364;--color-status-caution-bg:#31292b;}}
:root[data-theme="dark"]{--color-surface-hover:#293746;--color-status-caution:#fa9364;--color-status-caution-bg:#31292b;}
/* ---------- FilterChip ---------- */
.ds-chip { display: inline-flex; align-items: center; gap: var(--space-2); min-height: var(--control-height-sm); padding: 0 var(--space-3); border: 1px solid var(--color-border-strong); border-radius: var(--radius-full); background: var(--color-surface-card); color: var(--color-text-primary); font: inherit; font-size: var(--font-size-meta); font-weight: var(--font-weight-medium); cursor: pointer; transition: background-color .15s, border-color .15s; }
.ds-chip:hover { background: var(--color-surface-hover); }
.ds-chip[aria-pressed="true"] { background: var(--color-text-link); border-color: var(--color-text-link); color: var(--color-surface-card); font-weight: var(--font-weight-semibold); }
.ds-chip__count { font-size: var(--font-size-caption); color: var(--color-text-secondary); }
.ds-chip[aria-pressed="true"] .ds-chip__count { color: inherit; opacity: .85; }
.ds-chip:focus-visible { outline: none; box-shadow: var(--shadow-focus); }
@media (pointer: coarse) { .ds-chip { min-height: var(--control-touch-min); } }
.ds-chip-group { display: flex; flex-wrap: wrap; gap: var(--space-2); }

/* ---------- StatusBadge (sempre com texto; a cor nunca é o único sinal) ---------- */
.ds-badge { display: inline-flex; align-items: center; gap: var(--space-1); padding: 2px var(--space-2); border-radius: var(--radius-full); font-size: var(--font-size-label); font-weight: var(--font-weight-semibold); line-height: 1.4; white-space: nowrap; background: var(--color-surface-hover); color: var(--color-text-secondary); }
.ds-badge::before { content: ""; width: .5em; height: .5em; border-radius: 50%; background: currentColor; flex: none; }
.ds-badge--success { background: var(--color-status-success-bg); color: var(--color-status-success); }
.ds-badge--warning { background: var(--color-status-warning-bg); color: var(--color-status-warning); }
.ds-badge--caution { background: var(--color-status-caution-bg); color: var(--color-status-caution); }
.ds-badge--danger  { background: var(--color-status-danger-bg);  color: var(--color-status-danger); }
.ds-badge--info    { background: var(--color-status-info-bg);    color: var(--color-status-info); }

/* ---------- EmptyState (explica e oferece o próximo passo) ---------- */
.ds-empty { display: flex; flex-direction: column; align-items: center; text-align: center; gap: var(--space-2); padding: var(--space-12) var(--space-6); border: 1px dashed var(--color-border-strong); border-radius: var(--radius-lg); background: var(--color-surface-card); color: var(--color-text-secondary); }
.ds-empty__title { margin: 0; font-size: var(--font-size-h3); font-weight: var(--font-weight-semibold); color: var(--color-text-primary); }
.ds-empty__text { margin: 0; max-width: 46ch; font-size: var(--font-size-body); }
.ds-empty__action { margin-top: var(--space-3); display: inline-flex; align-items: center; justify-content: center; min-height: var(--control-height-md); padding: 0 var(--space-4); border: 1px solid var(--color-border-strong); border-radius: var(--radius-md); background: var(--color-surface-card); color: var(--color-text-link); font: inherit; font-weight: var(--font-weight-semibold); cursor: pointer; }
.ds-empty__action:hover { background: var(--color-surface-hover); }
.ds-empty__action:focus-visible { outline: none; box-shadow: var(--shadow-focus); }
@media (pointer: coarse) { .ds-empty__action { min-height: var(--control-touch-min); } }
li .ds-badge{margin-left:var(--space-2)}
</style>

<link rel="icon" type="image/svg+xml" href="favicon.svg">
<meta property="og:type" content="website">
<meta property="og:title" content="@@NOME@@">
<meta property="og:image" content="https://projetoindustrial.github.io/catalogo-cursos-gratuitos/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Catálogo de cursos gratuitos — Projeto Industrial">
<meta name="twitter:card" content="summary_large_image">
<meta name="description" content="Cursos gratuitos do bloco @@NOME@@: @@DESC@@ Lista completa também em /trilhas/.">
<link rel="canonical" href="https://projetoindustrial.github.io/catalogo-cursos-gratuitos/@@SLUG@@.html">
<link rel="alternate" type="text/plain" href="https://projetoindustrial.github.io/catalogo-cursos-gratuitos/llms.txt" title="llms.txt">
</head><body>
<header><a href="https://projetoindustrial.github.io/" style="display:block;font-size:.85rem;color:var(--ac);text-decoration:none;margin-bottom:6px">← Projeto Industrial</a><h1>@@NOME@@</h1><p class="sub">@@DESC@@ <span id="tot"></span></p></header>
<main>
<div class="bar">
 <input id="q" type="search" aria-label="Buscar curso" placeholder="Buscar por nome do curso ou instituição">
 <select id="tr" class="wide" aria-label="Trilha"></select>
 <select id="nv" aria-label="Nível"><option value="">Todos os níveis</option></select>
 <button id="hc" class="ds-chip" type="button" aria-pressed="false">Só com carga horária</button>
</div>
<div id="out"></div>
<p class="note">Sem teto de horas: todos os cursos gratuitos e abertos do bloco aparecem, curtos ou longos. Cursos restritos (exclusivos de servidor/colaborador) e pagos não entram. "Censo PNP 2023" indica oferta histórica dos Institutos Federais (2022–23), sem garantia de vaga aberta hoje. Trilhas A–K3 têm sequência curada; as demais (T…, D, K4) foram montadas por regras de palavra e estão em revisão. Fonte: catalogo_blocos v12 (2026-09-21).</p>
</main>
<script id="data" type="application/json">@@DATA@@</script>
<script>
(function(){
var D=JSON.parse(document.getElementById('data').textContent);
var C=D.cursos, TR={}, MOD={};
D.trilhas.forEach(function(t){TR[t.cod]=t;t.mods.forEach(function(m){MOD[t.cod+'|'+m[0]]=m;});});
var F={q:'',nv:'',hc:false,tr:''}, LIM=40;
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
var idx=C.map(function(c){return norm(c[1]+' '+(c[2]||''));});
var nvs={};C.forEach(function(c){nvs[c[4]]=1;});
var sel=document.getElementById('nv'), trsel=document.getElementById('tr');
Object.keys(nvs).sort().forEach(function(n){var o=el('option',null,n);o.value=n;sel.appendChild(o);});
document.getElementById('tot').textContent='· '+C.length.toLocaleString('pt-BR')+' cursos em '+D.trilhas.length+' trilhas';
function match(i){var c=C[i];
 if(F.tr&&c[6]!==F.tr)return false;
 if(F.nv&&c[4]!==F.nv)return false;
 if(F.hc&&!c[3])return false;
 if(F.q&&idx[i].indexOf(norm(F.q))<0)return false;return true;}
function match2(i){var s=F.tr;F.tr='';var r=match(i);F.tr=s;return r;}
function trilhas(){
 var cnt={};for(var i=0;i<C.length;i++){if(match2(i))cnt[C[i][6]]=(cnt[C[i][6]]||0)+1;}
 var tot=0;D.trilhas.forEach(function(t){tot+=cnt[t.cod]||0;});
 trsel.innerHTML='';
 function mk(cod,label){var o=el('option',null,label);o.value=cod;trsel.appendChild(o);}
 mk('','Todas as trilhas ('+tot+')');
 D.trilhas.forEach(function(t){if(cnt[t.cod]||t.cod===F.tr)mk(t.cod,t.cod+' · '+t.nome+' ('+(cnt[t.cod]||0)+')');});
 trsel.value=F.tr;}
function item(c){var li=el('li'),a=el('a',null,c[1]);if(c[5]){a.href=c[5];a.target='_blank';a.rel='noopener';}li.appendChild(a);
 if(c[8]==='referencia')li.appendChild(el('span','ds-badge ds-badge--info','referência'));
 if(c[8]==='alternativa_idioma')li.appendChild(el('span','ds-badge ds-badge--info','versão em outro idioma'));
 if(c[9]==='historico_pnp_2023')li.appendChild(el('span','ds-badge','censo PNP 2023'));
 var m=[];if(c[2])m.push(c[2]);m.push(c[4]);if(c[3])m.push(Math.round(c[3])+' h');if(F.tr===''&&TR[c[6]])m.push('trilha '+c[6]);
 li.appendChild(el('div','meta',m.join(' · ')));return li;}
function vazio(out,reset){var d=el('div','ds-empty'),t=el('h3','ds-empty__title','Nenhum curso encontrado'),p=el('p','ds-empty__text','Nenhum curso bate com os filtros atuais. Remova um filtro ou busque por outro termo.'),b=el('button','ds-empty__action','Limpar filtros');b.type='button';b.onclick=reset;d.appendChild(t);d.appendChild(p);d.appendChild(b);out.appendChild(d);}
function limpar(){F.q='';F.nv='';F.hc=false;F.tr='';document.getElementById('q').value='';sel.value='';document.getElementById('hc').setAttribute('aria-pressed','false');LIM=40;render();}
function render(){trilhas();var out=document.getElementById('out');out.innerHTML='';
 var ids=[];for(var i=0;i<C.length;i++)if(match(i))ids.push(i);
 if(!ids.length){vazio(out,limpar);return;}
 if(F.tr){var t=TR[F.tr];out.appendChild(el('h2','tt',t.cod+' · '+t.nome));out.appendChild(el('p','tsub',t.situacao));
  var by={};ids.forEach(function(i){var k=C[i][7];(by[k]=by[k]||[]).push(i);});
  t.mods.forEach(function(m){var l=by[m[0]];if(!l)return;
   var box=el('div','mod'),h=el('h3',null,m[1]+' — '+m[2]);h.appendChild(el('span',null,m[3]+' · '+l.length+' curso(s) neste bloco'));box.appendChild(h);
   var ul=el('ul');var n=Math.min(l.length,LIM);for(var j=0;j<n;j++)ul.appendChild(item(C[l[j]]));box.appendChild(ul);
   if(l.length>n){var b=el('button','more','Mostrar mais ('+(l.length-n)+')');b.onclick=function(){LIM+=200;render();};box.appendChild(b);}
   out.appendChild(box);});
 }else{var box=el('div','mod'),ul=el('ul');var n=Math.min(ids.length,LIM*3);
  for(var j=0;j<n;j++)ul.appendChild(item(C[ids[j]]));box.appendChild(ul);
  if(ids.length>n){var b=el('button','more','Mostrar mais ('+(ids.length-n)+')');b.onclick=function(){LIM+=100;render();};box.appendChild(b);}
  out.appendChild(box);}
}
document.getElementById('q').oninput=function(e){F.q=e.target.value;LIM=40;render();};
trsel.onchange=function(e){F.tr=e.target.value;LIM=40;render();};
sel.onchange=function(e){F.nv=e.target.value;LIM=40;render();};
document.getElementById('hc').onclick=function(){F.hc=!F.hc;this.setAttribute('aria-pressed',F.hc?'true':'false');LIM=40;render();};
render();
})();
</script></body></html>
