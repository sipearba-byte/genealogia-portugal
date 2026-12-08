#!/usr/bin/env python3
"""Gera uma árvore genealógica interativa (uma página HTML, funciona sem internet).

Uso:
  python gerar_arvore_html.py arvore.json arvore.html --raiz <id> [--titulo "..."] [--incluir-vivos]

Na página: a árvore de cima para baixo (a pessoa-raiz no topo, os pais por baixo, depois os
avós, e assim até onde o registo chega), com uma etiqueta por geração. Carregar numa pessoa abre
um painel com datas, lugares, ofício, curiosidades, grau de certeza e fontes. Há também uma
«Ficha» para navegar pai a pai/filho a filho, e pesquisa por nome.

Por defeito esconde os dados de quem pode estar vivo (sem óbito e nascido há menos de 100 anos, ou
sem datas e sem filho nascido há mais de 100 anos): aparece só "Pessoa viva". Os identificadores
são substituídos por códigos neutros. --incluir-vivos desliga a proteção.
Ligações com certeza 'refut' (refutadas) não são desenhadas.
Só usa a biblioteca padrão.
"""
import argparse
import datetime
import html
import json
import re

CERTEZA = {
    "orig": ["Provada no original", "#2e7d32"],
    "prov": ["Provada", "#2e7d32"],
    "indice": ["Só em índice", "#1565c0"],
    "prob": ["Provável", "#f9a825"],
    "hip": ["Hipótese", "#8e24aa"],
    "duv": ["Em dúvida", "#e65100"],
}


def _ano(p):
    m = re.search(r"(\d{4})", str((p.get("nascimento") or {}).get("data", "")))
    return int(m.group(1)) if m else None


def possivelmente_vivo(p, pessoas=None):
    """Na dúvida, trata como vivo. Sem óbito: vivo se nasceu há menos de 100 anos; sem data de
    nascimento, só é dado como falecido se tiver um descendente nascido há mais de 100 anos."""
    if p.get("obito"):
        return False
    hoje = datetime.date.today().year
    a = _ano(p)
    if a is not None:
        return hoje - a < 100
    if pessoas:
        fila, vistos = [p.get("id")], set()
        while fila:  # filhos, netos, ...
            pid = fila.pop()
            for q in pessoas.values():
                if pid in (q.get("pai"), q.get("mae")) and q.get("id") not in vistos:
                    vistos.add(q.get("id"))
                    fila.append(q.get("id"))
                    aq = _ano(q)
                    if aq is not None and hoje - aq >= 100:
                        return False
    return True


def preparar(pessoas, so_falecidos):
    out = {}
    for pid, p in pessoas.items():
        vivo = so_falecidos and possivelmente_vivo(p, pessoas)
        q = {"id": pid}
        if vivo:
            q.update({"nome": "Pessoa viva", "privado": True, "sexo": p.get("sexo")})
        else:
            for k in ("nome", "sexo", "nascimento", "obito", "casamento", "oficio", "sitio",
                      "curiosidades", "notas", "factos", "certeza_pai", "certeza_mae"):
                if p.get(k):
                    q[k] = p[k]
        for campo in ("pai", "mae"):
            ref = p.get(campo)
            if ref in pessoas and p.get(f"certeza_{campo}") != "refut":
                q[campo] = ref
        out[pid] = q
    # filhos
    for pid, q in out.items():
        for campo in ("pai", "mae"):
            if q.get(campo):
                out[q[campo]].setdefault("filhos", []).append(pid)
    # ids neutros: os identificadores do ficheiro podem conter nomes ou anos de nascimento
    novo = {pid: f"p{n}" for n, pid in enumerate(out, 1)}
    res = {}
    for pid, q in out.items():
        q = dict(q); q["id"] = novo[pid]
        for c in ("pai", "mae"):
            if q.get(c): q[c] = novo[q[c]]
        if q.get("filhos"): q["filhos"] = [novo[f] for f in q["filhos"]]
        if q.get("casamento"):
            q["casamento"] = [dict(c, conjuge=novo.get(c.get("conjuge"), c.get("conjuge"))) for c in q["casamento"]]
        res[novo[pid]] = q
    PREP_IDS.update(novo)
    return res


PREP_IDS = {}
PAGINA = r"""<!DOCTYPE html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITULO__</title>
<style>
:root{--fundo:#f6f1e7;--papel:#fffdf8;--tinta:#2b2118;--suave:#7a6a58;--linha:#d9cdb8;--acento:#8a5a2b}
*{box-sizing:border-box}
body{margin:0;font-family:Georgia,"Times New Roman",serif;background:var(--fundo);color:var(--tinta)}
header{padding:10px 16px 0;text-align:center}
h1{margin:0;font-size:1.3rem;font-weight:normal;letter-spacing:.02em}
.sub{color:var(--suave);font-size:.85rem;margin-top:2px}
.barra{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;padding:6px 16px}
input{font:inherit;padding:8px 12px;border:1px solid var(--linha);border-radius:20px;width:min(360px,90vw);background:var(--papel)}
button{font:inherit;padding:7px 14px;border:1px solid var(--linha);border-radius:20px;background:var(--papel);cursor:pointer;color:var(--tinta)}
button:hover{border-color:var(--acento)}
#resultados{max-width:420px;margin:0 auto;padding:0 16px}
#resultados div{padding:6px 10px;border-bottom:1px solid var(--linha);cursor:pointer;background:var(--papel)}
main{max-width:860px;margin:0 auto;padding:8px 16px 40px}
.nivel{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin:10px 0}
.mini{background:var(--papel);border:1px solid var(--linha);border-radius:10px;padding:10px 14px;min-width:200px;max-width:280px;cursor:pointer;text-align:center;transition:transform .1s}
.mini:hover{transform:translateY(-2px);border-color:var(--acento)}
.mini .papel{font-size:.75rem;text-transform:uppercase;letter-spacing:.08em;color:var(--suave)}
.mini .n{font-size:1.05rem;margin:2px 0}
.mini .d{font-size:.85rem;color:var(--suave)}
.vazio{border-style:dashed;cursor:default;color:var(--suave)}
.vazio:hover{transform:none;border-color:var(--linha)}
.seta{text-align:center;color:var(--linha);font-size:1.4rem;line-height:1}
.cartao{background:var(--papel);border:2px solid var(--acento);border-radius:14px;padding:18px 20px;margin:8px auto;max-width:640px;box-shadow:0 2px 10px rgba(80,50,20,.08)}
.cartao h2{margin:0 0 4px;font-weight:normal;font-size:1.6rem}
.ger{color:var(--suave);font-size:.9rem;margin-bottom:10px}
.linha{margin:4px 0}
.rot{color:var(--suave)}
.selo{display:inline-block;font-size:.75rem;padding:2px 8px;border-radius:10px;color:#fff;margin-left:6px;vertical-align:middle}
.curios{margin:12px 0 4px;padding-left:18px}
.curios li{margin:4px 0}
details{margin-top:12px}
summary{cursor:pointer;color:var(--acento)}
.fonte{font-size:.85rem;margin:6px 0;padding:6px 8px;background:var(--fundo);border-radius:6px}
.fonte i{color:var(--suave)}

#cima{max-width:1400px;margin:0 auto;padding:0 8px 30px}
#cima[hidden]{display:none}
.ferr{display:flex;gap:6px;flex-wrap:wrap;justify-content:center;align-items:center;margin:3px 0 5px}
.ferr button{padding:5px 12px;font-size:.92rem}
.ferr .dica{flex-basis:100%;text-align:center;font-size:.8rem;color:var(--suave);line-height:1.25}
.barra button.on{background:var(--acento);color:#fff;border-color:var(--acento)}
.area{display:grid;grid-template-columns:1fr;gap:10px}
@media(min-width:900px){.area.com{grid-template-columns:1fr 370px}}
#arv{width:100%;height:clamp(420px,calc(100vh - 215px),900px);display:block;background:var(--papel);border:1px solid var(--linha);border-radius:12px;touch-action:none;cursor:grab}
#arv:active{cursor:grabbing}
#arv .banda{fill:#f3ecdd;opacity:.55}
#arv .ed{fill:none;stroke:#cbbfa8;stroke-width:1.6}
#arv .ed.cam{stroke:#8a5a2b;stroke-width:3.2}
#arv .no{cursor:pointer}
#arv .no text{font-family:Georgia,"Times New Roman",serif;fill:#2b2118;pointer-events:none}
#arv .no .d{fill:#7a6a58}
#arv .no rect.f{stroke:#cdbfa6;stroke-width:1.3}
#arv .no:hover rect.f{stroke:#8a5a2b;stroke-width:2}
#arv .no.cam rect.f{stroke:#8a5a2b;stroke-width:2.6}
#arv .no.hl rect.f{stroke:#b8860b;stroke-width:3}
#arv .no.sel rect.f{stroke:#000;stroke-width:3.4}
#arv .no.priv rect.f{stroke-dasharray:5 4}
#arv .mais{cursor:pointer}
#arv .mais:hover circle{fill:#5c3a18}
#arv .gl text{font-family:Georgia,serif;fill:#5a4a38;paint-order:stroke;stroke:#fffdf8;stroke-width:5px;stroke-linejoin:round;pointer-events:none}
#arv .gl .t{font-size:12px;font-weight:bold}
#arv .gl .s{font-size:11px;fill:#8a7a68}
#painel{background:var(--papel);border:2px solid var(--acento);border-radius:14px;padding:14px 18px 16px;overflow:auto;max-height:78vh;box-shadow:0 2px 10px rgba(80,50,20,.12)}
#painel[hidden]{display:none}
#painel h2{margin:0 26px 4px 0;font-weight:normal;font-size:1.35rem}
#painel .fecha{float:right;border:none;background:none;font-size:1.5rem;line-height:1;padding:0 4px;color:var(--suave)}
#painel .acoes{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
@media(max-width:899px){#painel{position:fixed;left:8px;right:8px;bottom:8px;max-height:50vh;z-index:5;box-shadow:0 4px 24px rgba(0,0,0,.28)}}
#arvleg{display:flex;gap:6px 16px;flex-wrap:wrap;justify-content:center;font-size:.82rem;color:var(--suave);margin-top:8px}
#arvleg span{display:inline-flex;align-items:center;gap:6px}
#arvleg i{display:inline-block;width:14px;height:14px;border-radius:4px;border:1px solid #cdbfa6}
@media print{header,.barra,#resultados,footer,.ferr,#painel,#arvleg{display:none!important}#arv{height:95vh;border:none}}
footer{text-align:center;color:var(--suave);font-size:.8rem;padding:20px}
</style>
</head>
<body>
<header>
  <h1>__TITULO__</h1>
  <div class="sub" id="contagem"></div>
</header>
<div class="barra">
  <input id="procura" placeholder="Procurar um nome…" autocomplete="off">
  <button id="t-arv" class="on">🌳 Árvore</button>
  <button id="t-fic">📄 Ficha</button>
  <span id="navfic" hidden><button id="voltar">← Voltar</button> <button id="inicio">Ponto de partida</button></span>
</div>
<div id="resultados"></div>
<main id="vista" hidden></main>
<section id="cima">
  <div class="ferr" id="ferr"></div>
  <div class="area" id="area">
    <svg id="arv" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Árvore de antepassados"><g id="arvg"></g><g id="arvlab"></g></svg>
    <aside id="painel" hidden></aside>
  </div>
  <div id="arvleg"></div>
</section>
<footer>Carrega numa pessoa para ver os detalhes. Cada facto indica a fonte e o grau de certeza.<br>Gerado com a skill genealogia-portuguesa.</footer>
<script>
const P = __DADOS__;
const RAIZ = "__RAIZ__";
const CERT = __CERTEZA__;
const hist = [];
let atual = RAIZ;
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const ano = e => { if(!e) return ""; const m = String(e.data||e).match(/\d{4}/); return m ? m[0] : ""; };
const datas = p => { const n = ano(p.nascimento), o = ano(p.obito); return (n||o) ? `${n||"?"} – ${o||""}` : ""; };
const GM = ["","pai","avô","bisavô","trisavô","tetravô","pentavô","hexavô","heptavô","octavô"];
const GF = ["","mãe","avó","bisavó","trisavó","tetravó","pentavó","hexavó","heptavó","octavó"];
const nomeGer = (g, s) => (s === "F" ? GF : s === "M" ? GM : GM.map((m, i) => i ? m + "/" + GF[i] : ""))[g] || `antepassado da ${g}.ª geração`;

function geracoes(){
  const g = {}; g[RAIZ] = 0; const fila = [RAIZ];
  while(fila.length){ const id = fila.shift(); const p = P[id];
    for(const c of ["pai","mae"]) if(p && p[c] && !(p[c] in g)){ g[p[c]] = g[id]+1; fila.push(p[c]); } }
  return g;
}
const GER = geracoes();
document.getElementById("contagem").textContent =
  `${Object.keys(GER).length - 1} antepassados registados · ${Math.max(...Object.values(GER))} gerações`;

function selo(c){ if(!c || !CERT[c]) return ""; return `<span class="selo" style="background:${CERT[c][1]}">${CERT[c][0]}</span>`; }
function mini(id, papel, cert){
  if(!id) return `<div class="mini vazio"><div class="papel">${papel}</div><div class="n">Ainda por descobrir</div></div>`;
  const p = P[id];
  return `<div class="mini" onclick="ir('${id}')"><div class="papel">${papel}${selo(cert)}</div><div class="n">${esc(p.nome)}</div><div class="d">${esc(datas(p))}</div></div>`;
}
function evento(rot, e){
  if(!e) return "";
  const partes = [e.data, e.local].filter(Boolean).map(esc).join(", ");
  const tipo = e.tipo === "batismo" ? "Batismo" : rot;
  return `<div class="linha"><span class="rot">${tipo}:</span> ${partes}</div>`;
}
function ir(id){ if(id === atual) return; hist.push(atual); atual = id; desenhar(); window.scrollTo({top:0,behavior:"smooth"}); }
function fichaCorpo(p){
  if(p.privado) return `<div class="linha">Dados privados (pessoa possivelmente viva).</div>`;
  let h = evento("Nascimento", p.nascimento);
  (p.casamento||[]).forEach(c => { const cj = c.conjuge && P[c.conjuge] ? ` com ${esc(P[c.conjuge].nome)}` : "";
    h += `<div class="linha"><span class="rot">Casamento:</span> ${esc([c.data,c.local].filter(Boolean).join(", "))}${cj}</div>`; });
  h += evento("Óbito", p.obito);
  if(p.oficio) h += `<div class="linha"><span class="rot">Ofício:</span> ${esc(p.oficio)}</div>`;
  if(p.sitio) h += `<div class="linha"><span class="rot">Onde vivia:</span> ${esc(p.sitio)}</div>`;
  if(p.curiosidades && p.curiosidades.length) h += `<ul class="curios">${p.curiosidades.map(c => `<li>${esc(c)}</li>`).join("")}</ul>`;
  if(p.notas) h += `<div class="linha"><span class="rot">Notas:</span> ${esc(p.notas)}</div>`;
  if(p.factos && p.factos.length){
    h += `<details><summary>Fontes (${p.factos.length})</summary>` + p.factos.map(f =>
      `<div class="fonte"><b>${esc(f.tipo||"")}</b> ${esc(f.data||"")} — ${esc(f.fonte||"")}${f.nivel ? ` <i>(${esc(f.nivel)})</i>` : ""}${f.texto ? `<br><i>«${esc(f.texto)}»</i>` : ""}</div>`).join("") + `</details>`;
  }
  return h;
}
function desenhar(){
  const p = P[atual]; const g = GER[atual];
  let h = `<div class="nivel">${mini(p.pai, "Pai", p.certeza_pai)}${mini(p.mae, "Mãe", p.certeza_mae)}</div><div class="seta">↑</div>`;
  h += `<div class="cartao"><h2>${esc(p.nome)}</h2>`;
  if(g !== undefined) h += `<div class="ger">${g === 0 ? "Ponto de partida" : nomeGer(g, p.sexo) + " · geração " + g}</div>`;
  h += fichaCorpo(p) + `</div>`;
  if(p.filhos && p.filhos.length){
    h += `<div class="seta">↓</div><div class="nivel">` + p.filhos.map(f => mini(f, P[f].sexo === "F" ? "Filha" : "Filho")).join("") + `</div>`;
  }
  document.getElementById("vista").innerHTML = h;
}
document.getElementById("voltar").onclick = () => { if(hist.length){ atual = hist.pop(); desenhar(); } };
document.getElementById("inicio").onclick = () => { if(atual !== RAIZ){ hist.push(atual); atual = RAIZ; desenhar(); } };
const sem = s => s.normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase();
function buscar(id){
  document.getElementById("resultados").innerHTML = ""; document.getElementById("procura").value = "";
  if(document.getElementById("cima").hidden) ir(id);
  else if(!ARV.escolherId(id)){ ARV.mostrar("ficha"); ir(id); }
}
document.getElementById("procura").oninput = e => {
  const q = sem(e.target.value.trim()); const r = document.getElementById("resultados");
  if(q.length < 2){ r.innerHTML = ""; return; }
  const ach = Object.values(P).filter(p => !p.privado && sem(p.nome||"").includes(q)).slice(0, 12);
  r.innerHTML = ach.map(p => `<div onclick="buscar('${p.id}')">${esc(p.nome)} <span style="color:var(--suave)">${esc(datas(p))}</span></div>`).join("") || "<div>Sem resultados</div>";
};

/* ===== Árvore de cima para baixo: tu no topo, os pais por baixo, depois os avós, e assim até ao fim ===== */
const ARV = (() => {
  const NS = "http://www.w3.org/2000/svg";
  const svg = document.getElementById("arv"), g = document.getElementById("arvg"), gl = document.getElementById("arvlab");
  const NW = 186, NH = 60, GX = 18, PITCH = NH + 66, LAB = 12;
  const GL = ["Ponto de partida", "Pais", "Avós", "Bisavós", "Trisavós", "Tetravós", "Pentavós", "Hexavós", "Heptavós", "Octavós"];
  const nos = [], porId = {};
  let notaLados = "", vis = [], rotulos = [], maxG = 0, prof = 0, foco = null, profF = 2, sel = null, T = {x: 0, y: 0, k: 1}, arrastou = false, feito = false;
  const el = (tag, at, pai) => { const e = document.createElementNS(NS, tag); for(const k in at) e.setAttribute(k, at[k]); if(pai) pai.appendChild(e); return e; };
  const linhas = nome => {  // até 2 linhas de ~24 caracteres
    const pal = String(nome || "?").split(/\s+/), out = [""]; const M = 24;
    pal.forEach(w => { const l = out[out.length - 1];
      if((l + " " + w).trim().length <= M) out[out.length - 1] = (l + " " + w).trim();
      else if(out.length < 2) out.push(w); else out[1] = (out[1] + " " + w); });
    return out.map(l => l.length > M ? l.slice(0, M - 1) + "…" : l);
  };
  function dados(){
    const raiz = {id: RAIZ, g: 0, par: null, kids: [], cert: null, lado: null};
    nos.push(raiz); const pilha = [raiz];
    while(pilha.length){
      const s = pilha.pop(), p = P[s.id];
      [["pai", "certeza_pai", "p"], ["mae", "certeza_mae", "m"]].forEach(([c, cc, l]) => {
        const id = p[c]; if(!id || !P[id]) return;
        for(let a = s; a; a = a.par) if(a.id === id) return;  // protege contra ciclos nos dados
        const k = {id, g: s.g + 1, par: s, kids: [], cert: p[cc] || null, lado: s.g === 0 ? l : s.lado};
        s.kids.push(k); nos.push(k); pilha.push(k);
      });
    }
    nos.forEach(s => { (porId[s.id] = porId[s.id] || []).push(s); maxG = Math.max(maxG, s.g); const p = P[s.id]; s.fim = !(p.pai && P[p.pai]) && !(p.mae && P[p.mae]); });
    for(let i = nos.length - 1; i >= 0; i--){ const s = nos[i]; s.total = s.kids.reduce((a, k) => a + 1 + k.total, 0); }  // nos está em pré-ordem: filhos vêm depois
    let ocultas = 0; while(ocultas < maxG && nos.every(s => s.g !== ocultas || P[s.id].privado)) ocultas++;  // gerações só com pessoas vivas ocultas
    prof = Math.min(2 + ocultas, maxG);  // ao abrir: duas gerações com nomes à vista; o resto abre-se a pedido
    nos.forEach(s => s.aberto = s.g < prof);
  }
  const filhos = s => !s.aberto ? [] : (foco && s.emCam && s !== foco ? s.kids.filter(k => k.emCam) : s.kids);  // com um ramo em foco, só se vê esse caminho
  const sub = (n, f) => { f(n); n.kids.forEach(k => sub(k, f)); };
  function desenhar_(){
    g.textContent = ""; gl.textContent = ""; vis = []; rotulos = [];
    (function ver(s){ vis.push(s); filhos(s).forEach(ver); })(nos[0]);
    let cursor = 0;
    (function lay(s){
      const k = filhos(s);
      if(!k.length){ s.x = cursor; cursor += NW + GX; } else { k.forEach(lay); s.x = k.reduce((a, c) => a + c.x, 0) / k.length; }
      s.y = s.g * PITCH;
    })(nos[0]);
    const topo = Math.max(...vis.map(s => s.g));
    const minx = Math.min(...vis.map(s => s.x)), maxx = Math.max(...vis.map(s => s.x)) + NW;
    for(let i = 0; i <= topo; i += 2) el("rect", {class: "banda", x: minx - 4000, y: i * PITCH - 33, width: maxx - minx + 8000, height: PITCH}, g);
    vis.forEach(s => { if(s.par){
      const x1 = s.par.x + NW / 2, y1 = s.par.y + NH, x2 = s.x + NW / 2, y2 = s.y, m = (y1 + y2) / 2;
      s.ed = el("path", {class: "ed", d: `M${x1} ${y1}C${x1} ${m} ${x2} ${m} ${x2} ${y2}`}, g);
    } });
    vis.forEach(s => {
      const p = P[s.id], priv = !!p.privado, dup = porId[s.id].length > 1, escondidos = !s.aberto ? s.total : 0;
      const gr = el("g", {class: "no" + (priv ? " priv" : ""), transform: `translate(${s.x} ${s.y})`}, g);
      el("rect", {class: "f", width: NW, height: NH, rx: 10, fill: s.g === 0 ? "#fff6e0" : (s.lado === "p" ? "#e6eef7" : "#f8ead6")}, gr);
      const cor = s.cert && CERT[s.cert] ? CERT[s.cert][1] : (s.g === 0 ? "#8a5a2b" : "#2e7d32");
      el("rect", {x: 0, y: 8, width: 5, height: NH - 16, rx: 2.5, fill: cor}, gr);
      const nl = linhas(p.nome), d = datas(p), ys = nl.length === 2 ? [20, 35] : [d ? 24 : 35];
      nl.forEach((t, i) => { el("text", {x: 16, y: ys[i], "font-size": 14}, gr).textContent = t; });
      if(d) el("text", {class: "d", x: 16, y: nl.length === 2 ? 51 : 45, "font-size": 12}, gr).textContent = d;
      if(dup){ el("circle", {cx: NW - 6, cy: 6, r: 9, fill: "#b8860b"}, gr);
        el("text", {x: NW - 6, y: 10, "font-size": 10, "text-anchor": "middle", style: "fill:#fff;font-weight:bold"}, gr).textContent = porId[s.id].length + "×"; }
      if(escondidos){  // há antepassados escondidos: botão para os mostrar
        const b = el("g", {class: "mais", transform: `translate(${s.x + NW / 2} ${s.y + NH + 20})`}, g);
        el("circle", {r: 15, fill: "#8a5a2b"}, b); el("text", {y: 4, "text-anchor": "middle", "font-size": 12, style: "fill:#fff;font-family:Georgia,serif"}, b).textContent = "+" + escondidos;
        b.addEventListener("click", ev => { ev.stopPropagation(); if(!arrastou) abrir(s); });
        el("path", {d: `M${NW / 2} ${NH}v3`, stroke: "#8a5a2b", "stroke-width": 2}, gr);
      } else if(s.fim){
        el("path", {d: `M${NW / 2} ${NH}v16`, stroke: "#d9692f", "stroke-width": 2, "stroke-dasharray": "3 3"}, gr);
        el("circle", {cx: NW / 2, cy: NH + 20, r: 4, fill: "#d9692f"}, gr);
      }
      gr.addEventListener("click", () => { if(!arrastou) escolher(s); });
      gr.addEventListener("mouseenter", () => realcar(s.id, true)); gr.addEventListener("mouseleave", () => realcar(s.id, false));
      s.gr = gr;
    });
    for(let i = 0; i <= topo; i++){
      const n = nos.filter(s => s.g === i).length, nv = vis.filter(s => s.g === i).length;
      const t = el("text", {x: 10, class: "gl"}, gl);
      el("tspan", {class: "t"}, t).textContent = i === 0 ? "Ponto de partida" : (GL[i] || i + ".ª geração");
      el("tspan", {class: "s"}, t).textContent = (i === 0 || !GL[i] ? "" : " · " + i + ".ª geração") + " · " + n + (n === 1 ? " pessoa" : " pessoas") + (nv < n ? ` (${nv} à vista)` : "");
      rotulos.push(t);
    }
    legenda(); estado();
    if(sel){ if(vis.includes(sel)) marcar(sel); else fechar(); }
    aplicar();
  }
  function estado(){
    if(foco){ const n = new Set(); sub(foco, a => { if(a !== foco) n.add(a.id); });
      document.getElementById("prof").textContent = `A ver só o ramo de ${P[foco.id].nome} (${n.size} antepassado${n.size === 1 ? "" : "s"} conhecido${n.size === 1 ? "" : "s"}). Carrega em «Os dois lados» para voltar.`; return; }
    document.getElementById("prof").textContent = prof >= maxG ? `A mostrar todas as ${maxG} gerações.${nos.length > 150 ? " São muitas pessoas de uma vez: usa «Só o lado…» ou «Ver só este ramo», ou «Início» para voltar." : ""}` : `A mostrar ${prof} de ${maxG} gerações (carrega em «+» por baixo de um cartão para ver os pais dessa pessoa).`;
  }
  function legenda(){
    const v = new Set(nos.map(s => s.cert).filter(Boolean)), l = [];
    l.push(`<span><i style="background:#e6eef7"></i>linha do pai</span><span><i style="background:#f8ead6"></i>linha da mãe</span>`);
    Object.keys(CERT).filter(c => v.has(c)).forEach(c => l.push(`<span><i style="background:${CERT[c][1]}"></i>${CERT[c][0]}</span>`));
    l.push(`<span style="flex-basis:100%;justify-content:center">A barra colorida à esquerda de cada cartão mostra a certeza da ligação ao filho/filha por cima.</span>`);
    if(nos.some(s => s.fim)) l.push(`<span><i style="background:#d9692f;border-radius:50%"></i>aqui a linha pára (pais por descobrir)</span>`);
    if(Object.values(porId).some(a => a.length > 1)) l.push(`<span><i style="background:#b8860b;border-radius:50%"></i>2× = o mesmo antepassado por mais de um caminho</span>`);
    if(notaLados) l.push(`<span style="flex-basis:100%;justify-content:center">${esc(notaLados)}</span>`);
    l.push(`<span style="flex-basis:100%;justify-content:center">Carrega numa pessoa para ver os detalhes · arrasta para mover · roda ou aperta com dois dedos para ampliar.</span>`);
    document.getElementById("arvleg").innerHTML = l.join("");
  }
  function aplicar(){
    g.setAttribute("transform", `translate(${T.x} ${T.y}) scale(${T.k})`);
    const h = svg.getBoundingClientRect().height;
    rotulos.forEach((t, i) => { const y = T.y + i * PITCH * T.k - 7; t.style.display = (y < -20 || y > h + 20 || T.k < 0.3) ? "none" : ""; /* muito afastado: as etiquetas empilham-se */ t.setAttribute("transform", `translate(0 ${y})`); });
  }
  let pend = false; const agendar = () => { if(!pend){ pend = true; requestAnimationFrame(() => { pend = false; aplicar(); }); } };
  function ajustar(ate, minK){
    const b = svg.getBoundingClientRect(), lim = ate === undefined ? Math.max(...vis.map(s => s.g)) : ate;
    const sub = vis.filter(s => s.g <= lim);
    const x0 = Math.min(...sub.map(s => s.x)), x1 = Math.max(...sub.map(s => s.x)) + NW, y1 = lim * PITCH + NH + 40;
    let k = Math.min(1.1, (b.width - LAB - 16) / (x1 - x0), (b.height - 40) / y1);
    if(minK && k < minK){ k = minK; T.k = k; T.x = (b.width + LAB) / 2 - (nos[0].x + NW / 2) * k; T.y = 30; aplicar(); return; }  // pequeno demais: aproxima e centra em ti
    T.k = k; T.x = LAB + (b.width - LAB - 8 - (x1 - x0) * k) / 2 - x0 * k; T.y = 30; aplicar();
  }
  function inicio(){
    const b = svg.getBoundingClientRect(), minK = b.width < 600 ? 0.7 : 0.55, topo = Math.max(...vis.map(s => s.g));
    const x0 = Math.min(...vis.map(s => s.x)), x1 = Math.max(...vis.map(s => s.x)) + NW;
    const kTudo = Math.min((b.width - LAB - 16) / (x1 - x0), (b.height - 40) / (topo * PITCH + NH + 40));
    if(kTudo >= minK || topo <= 3) ajustar(); else ajustar(3, minK);
  }
  function zoom(f, mx, my){
    const b = svg.getBoundingClientRect(); if(mx === undefined){ mx = b.width / 2; my = b.height / 2; }
    const k = Math.min(4, Math.max(0.02, T.k * f));
    T.x = mx - (mx - T.x) * (k / T.k); T.y = my - (my - T.y) * (k / T.k); T.k = k; agendar();
  }
  function centrar(s){
    const b = svg.getBoundingClientRect(), k = Math.max(T.k, 0.8);
    T.k = k; T.x = (b.width + LAB) / 2 - (s.x + NW / 2) * k; T.y = (window.innerWidth < 900 ? b.height * 0.18 : b.height / 3) - (s.y + NH / 2) * k; aplicar();
  }
  function realcar(id, on){ (porId[id] || []).forEach(s => { if(s.gr) s.gr.classList.toggle("hl", on && porId[id].length > 1); }); }
  function mudar(fn, ancora){  // refaz a disposição mantendo um cartão no mesmo sítio do ecrã
    const ax = ancora ? T.x + ancora.x * T.k : 0, ay = ancora ? T.y + ancora.y * T.k : 0;
    fn(); desenhar_();
    if(ancora && vis.includes(ancora)){ T.x = ax - ancora.x * T.k; T.y = ay - ancora.y * T.k; aplicar(); }
  }
  function abrir(s){ mudar(() => { s.aberto = true; }, s); if(sel === s) escolher(s); }
  function recolher(s){ mudar(() => { s.aberto = false; }, s); if(sel === s) escolher(s); }
  function focar(n){
    mudar(() => {
      nos.forEach(a => a.emCam = false);
      if(!n || n === nos[0]){ foco = null; nos.forEach(a => a.aberto = a.g < prof); return; }
      foco = n; profF = 2; for(let a = n; a; a = a.par){ a.emCam = true; a.aberto = true; }
      sub(n, a => { a.aberto = a.g - n.g < profF; });
    }); inicio();
  }
  function geracoes(d){
    if(foco){ mudar(() => { profF = Math.max(1, Math.min(maxG - foco.g + 1, profF + d)); sub(foco, a => { a.aberto = a.g - foco.g < profF; }); }); if(d > 0) inicio(); return; }
    mudar(() => { prof = Math.max(1, Math.min(maxG, prof + d)); nos.forEach(s => s.aberto = s.g < prof); }); if(d > 0) inicio(); }
  function marcar(s){
    nos.forEach(a => { if(a.gr) a.gr.classList.remove("sel", "cam"); if(a.ed) a.ed.classList.remove("cam"); });
    s.gr.classList.add("sel");
    for(let a = s; a; a = a.par){ if(!a.gr) continue; a.gr.classList.add("cam"); if(a.ed){ a.ed.classList.add("cam"); g.appendChild(a.ed); } g.appendChild(a.gr); }
  }
  function escolher(s, ccentrar){
    sel = s; marcar(s);
    const p = P[s.id], rep = porId[s.id].length;
    const sub = s.g === 0 ? "Ponto de partida" : (s.g < GM.length ? `${nomeGer(s.g, p.sexo)} · ${s.g}.ª geração` : `${s.g}.ª geração`);
    let h = `<button class="fecha" aria-label="Fechar" onclick="ARV.fechar()">×</button><h2>${esc(p.nome)}</h2><div class="ger">${esc(sub)}${s.cert && CERT[s.cert] ? selo(s.cert) : ""}</div>`;
    if(datas(p)) h += `<div class="linha">${esc(datas(p))}</div>`; else if(!p.privado) h += `<div class="linha rot">Ainda sem datas conhecidas.</div>`;
    h += fichaCorpo(p);
    if(rep > 1) h += `<div class="linha" style="color:#8a5a00">Este antepassado aparece ${rep}× na árvore (famílias que se cruzam).</div>`;
    if(s.fim && s.g > 0) h += `<div class="linha" style="color:#b04a12">Aqui a linha pára: ainda não se conhecem os pais.</div>`;
    else if(s.total) h += `<div class="linha rot">${s.total} antepassado${s.total > 1 ? "s" : ""} por cima desta pessoa.</div>`;
    h += `<div class="acoes">${p.privado ? "" : `<button onclick="ARV.ficha('${s.id}')">Ver a ficha completa</button>`}` +
      (s.kids.length && s.g > 0 && s !== foco ? `<button onclick="ARV.focarSel()">Ver só este ramo</button>` : "") +
      (s.kids.length ? (s.aberto ? `<button onclick="ARV.recolher()">Esconder os antepassados</button>` : `<button onclick="ARV.abrirSel()">Mostrar os antepassados (+${s.total})</button>`) : "") +
      `<button onclick="ARV.centrarSel()">Centrar</button></div>`;
    document.getElementById("painel").innerHTML = h; document.getElementById("painel").hidden = false;
    document.getElementById("area").classList.add("com");
    if(ccentrar) centrar(s);
  }
  function fechar(){
    sel = null; nos.forEach(a => { if(a.gr) a.gr.classList.remove("sel"); });
    document.getElementById("painel").hidden = true; document.getElementById("area").classList.remove("com");
  }
  function escolherId(id){
    const lista = porId[id]; if(!lista) return false; mostrar("arvore");
    if(foco && !lista.some(a => vis.includes(a))) focar(null);  // a pessoa procurada pode estar fora do ramo em foco
    let s = lista.find(a => vis.includes(a));
    if(!s){ s = lista[0]; mudar(() => { for(let a = s.par; a; a = a.par) a.aberto = true; }); }  // abre o caminho até esta pessoa
    escolher(s, true); return true;
  }
  const ficha = id => { mostrar("ficha"); if(id !== atual){ hist.push(atual); atual = id; desenhar(); } window.scrollTo({top: 0}); };
  // zoom e arrastar (rato e toque); sem "pointer capture", para os cliques nos cartões funcionarem
  const ptrs = new Map(); let ult = null, ini = null;
  svg.addEventListener("wheel", e => { e.preventDefault(); const b = svg.getBoundingClientRect(); zoom(Math.exp(-e.deltaY * 0.0015), e.clientX - b.left, e.clientY - b.top); }, {passive: false});
  svg.addEventListener("pointerdown", e => { ptrs.set(e.pointerId, [e.clientX, e.clientY]); if(ptrs.size === 1){ ini = [e.clientX, e.clientY]; arrastou = false; } ult = null; });
  window.addEventListener("pointermove", e => {
    if(!ptrs.has(e.pointerId)) return;
    const antes = ptrs.get(e.pointerId);
    if(ptrs.size === 1){
      if(!arrastou && Math.hypot(e.clientX - ini[0], e.clientY - ini[1]) < 6) return;
      arrastou = true; ptrs.set(e.pointerId, [e.clientX, e.clientY]);
      T.x += e.clientX - antes[0]; T.y += e.clientY - antes[1]; agendar();
    } else {
      ptrs.set(e.pointerId, [e.clientX, e.clientY]); arrastou = true;
      if(ptrs.size === 2){
        const [a, b2] = [...ptrs.values()], d = Math.hypot(a[0] - b2[0], a[1] - b2[1]), cx = (a[0] + b2[0]) / 2, cy = (a[1] + b2[1]) / 2;
        if(ult){ const bb = svg.getBoundingClientRect(), mx = cx - bb.left, my = cy - bb.top, k = Math.min(4, Math.max(0.02, T.k * d / ult.d));
          T.x = mx - (mx - T.x) * (k / T.k) + (cx - ult.cx); T.y = my - (my - T.y) * (k / T.k) + (cy - ult.cy); T.k = k; agendar(); }
        ult = {d, cx, cy};
      }
    }
  });
  const fim = e => { ptrs.delete(e.pointerId); ult = null; };
  window.addEventListener("pointerup", fim); window.addEventListener("pointercancel", fim);
  let larg = 0;  // ao abrir/fechar o painel a tela muda de largura: mantém o centro onde estava
  new ResizeObserver(() => { const w = svg.getBoundingClientRect().width; if(larg && Math.abs(w - larg) > 1){ T.x += (w - larg) / 2; agendar(); } larg = w; }).observe(svg);
  function mostrar(modo){
    const arv = modo === "arvore";
    document.getElementById("cima").hidden = !arv; document.getElementById("vista").hidden = arv;
    document.getElementById("navfic").hidden = arv;
    document.getElementById("t-arv").className = arv ? "on" : ""; document.getElementById("t-fic").className = arv ? "" : "on";
    if(arv && !feito){ feito = true; dados(); rotularLados(); desenhar_(); requestAnimationFrame(inicio); }
  }
  const ferr = document.getElementById("ferr");
  [["Ver tudo", () => ajustar()], ["Início", inicio], ["+ geração", () => geracoes(1)], ["− geração", () => geracoes(-1)], ["Abrir tudo", () => geracoes(999)], ["＋", () => zoom(1.35)], ["－", () => zoom(1 / 1.35)], ["Imprimir", () => window.print()]].forEach(([n, f]) => {
    const b = document.createElement("button"); b.textContent = n; b.onclick = f; ferr.appendChild(b);
  });
  const conta = l => new Set(nos.filter(a => a.lado === l).map(a => a.id)).size;  // pessoas diferentes (um antepassado repetido conta uma vez)
  const lados = document.createElement("div"); lados.className = "ferr"; lados.id = "lados"; ferr.parentNode.insertBefore(lados, ferr);
  const botLado = [["Os dois lados", null], ["", "p"], ["", "m"]].map(([n, l]) => {
    const b = document.createElement("button"); b.textContent = n; b.dataset.lado = l || "";
    b.onclick = () => focar(l ? nos[0].kids.find(k => k.lado === l) : null); lados.appendChild(b); return b;
  });
  function rotularLados(){  // depois de dados(): só então se sabe quantos antepassados tem cada lado
    botLado.forEach(b => { const l = b.dataset.lado; if(!l) return; const tem = nos[0].kids.some(k => k.lado === l);
      b.hidden = !tem; b.textContent = `Só o lado ${l === "p" ? "do pai" : "da mãe"} (${conta(l)})`; });
    const t = new Set(nos.map(x => x.id)).size - 1, soma = conta("p") + conta("m");
    if(soma > t){ notaLados = `Alguns antepassados estão nos dois lados (famílias que se cruzam), por isso ${conta("p")} + ${conta("m")} passa dos ${t}.`; }
  }
  const dica = document.createElement("div"); dica.className = "dica"; dica.id = "prof"; ferr.appendChild(dica);
  document.getElementById("t-arv").onclick = () => mostrar("arvore");
  document.getElementById("t-fic").onclick = () => mostrar("ficha");
  window.addEventListener("resize", () => { if(feito && !document.getElementById("cima").hidden) aplicar(); });
  return {mostrar, escolherId, ficha, fechar, abrirSel: () => sel && abrir(sel), recolher: () => sel && recolher(sel), centrarSel: () => sel && centrar(sel), focarSel: () => sel && focar(sel)};
})();

desenhar();
ARV.mostrar("arvore");
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Gera uma árvore genealógica interativa em HTML.")
    ap.add_argument("json")
    ap.add_argument("saida")
    ap.add_argument("--raiz", required=True, help="id da pessoa onde a árvore começa")
    ap.add_argument("--titulo", default="A nossa família")
    ap.add_argument("--incluir-vivos", action="store_true", help="desliga a proteção de pessoas possivelmente vivas")
    ap.add_argument("--so-falecidos", action="store_true", help=argparse.SUPPRESS)  # compatibilidade; é o comportamento por defeito
    a = ap.parse_args()
    with open(a.json, encoding="utf-8") as f:
        dados = json.load(f)
    if isinstance(dados, dict):
        dados = dados.get("pessoas", [])
    pessoas = {p["id"]: p for p in dados}
    if a.raiz not in pessoas:
        raise SystemExit(f"A raiz '{a.raiz}' não existe no ficheiro.")
    prep = preparar(pessoas, not a.incluir_vivos)
    js = json.dumps(prep, ensure_ascii=False).replace("</", "<\\/")
    pagina = (PAGINA.replace("__DADOS__", js)
              .replace("__RAIZ__", PREP_IDS[a.raiz])
              .replace("__CERTEZA__", json.dumps(CERTEZA, ensure_ascii=False))
              .replace("__TITULO__", html.escape(a.titulo)))
    with open(a.saida, "w", encoding="utf-8") as f:
        f.write(pagina)
    vivos = sum(1 for p in prep.values() if p.get("privado"))
    print(f"Árvore escrita: {a.saida} ({len(prep)} pessoas, {vivos} com dados privados)")
    if vivos:
        print(f"{vivos} pessoa(s) possivelmente viva(s) ficaram ocultas na página. Para uso só teu, junta --incluir-vivos.")
    print("Aviso: a proteção só esconde as pessoas dadas como possivelmente vivas. Revê as notas, curiosidades e fontes dos falecidos (podem citar vivos) antes de partilhar.")


if __name__ == "__main__":
    main()
