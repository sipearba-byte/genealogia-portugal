#!/usr/bin/env python3
"""Gera uma árvore genealógica interativa (uma página HTML, funciona sem internet).

Uso:
  python gerar_arvore_html.py arvore.json arvore.html --raiz <id> [--titulo "..."] [--incluir-vivos]

Na página: começa na pessoa-raiz; carregar no pai ou na mãe sobe uma geração;
carregar num filho desce; cada pessoa tem um cartão com datas, lugares, ofício,
curiosidades, grau de certeza de cada ligação e as fontes. Há pesquisa por nome.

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
    "indice": ["Só em índice", "#558b2f"],
    "prob": ["Provável", "#f9a825"],
    "hip": ["Hipótese", "#8e24aa"],
    "duv": ["Em dúvida", "#e65100"],
}


def _ano(p):
    m = re.search(r"(\d{4})", str((p.get("nascimento") or {}).get("data", "")))
    return int(m.group(1)) if m else None


def possivelmente_vivo(p, pessoas=None):
    """Na dúvida, trata como vivo. Sem óbito: vivo se nasceu há menos de 100 anos; sem data de
    nascimento, só é dado como falecido se tiver um filho nascido há mais de 100 anos."""
    if p.get("obito"):
        return False
    hoje = datetime.date.today().year
    a = _ano(p)
    if a is not None:
        return hoje - a < 100
    if pessoas:
        for q in pessoas.values():
            if p.get("id") in (q.get("pai"), q.get("mae")):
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
header{padding:18px 16px 8px;text-align:center}
h1{margin:0;font-size:1.5rem;font-weight:normal;letter-spacing:.02em}
.sub{color:var(--suave);font-size:.9rem;margin-top:4px}
.barra{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;padding:8px 16px}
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

#leque{max-width:1100px;margin:0 auto;padding:0 8px 30px}
#leque[hidden]{display:none}
.ferr{display:flex;gap:6px;flex-wrap:wrap;justify-content:center;margin:4px 0 8px}
.ferr button.on{background:var(--acento);color:#fff;border-color:var(--acento)}
#lq{width:100%;height:min(78vh,820px);background:var(--papel);border:1px solid var(--linha);border-radius:12px;touch-action:none;cursor:grab}
#lq text{pointer-events:none;font-family:Georgia,serif;fill:#2b2118}
#lq path{stroke:#fffdf8;stroke-width:.6;vector-effect:non-scaling-stroke}
#lq path.dup{stroke:#b8860b;stroke-width:.9}
#lq path.sel{stroke:#000;stroke-width:2.4}
#lq path.hl{stroke:#b8860b;stroke-width:2.6}
#lqinfo{margin:8px auto;max-width:640px;background:var(--papel);border:1px solid var(--linha);border-radius:10px;padding:10px 14px;min-height:48px;font-size:.95rem}
#leg{font-size:.8rem;color:var(--suave);text-align:center;margin-top:4px}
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
  <button id="voltar">← Voltar</button>
  <button id="inicio">Início</button>
  <button id="alterna">🌳 Vista de cima</button>
</div>
<div id="resultados"></div>
<main id="vista"></main>
<section id="leque" hidden>
  <div class="ferr" id="ferr"></div>
  <svg id="lq" xmlns="http://www.w3.org/2000/svg"><g id="lqg"></g></svg>
  <div id="lqinfo">Carrega numa pessoa para a ver. Roda para ampliar, arrasta para mover. Contorno dourado = o mesmo antepassado aparece por mais de um caminho.</div>
  <div id="leg"></div>
</section>
<footer>Carrega no pai ou na mãe para subir uma geração. Cada facto indica a fonte e o grau de certeza.<br>Gerado com a skill genealogia-portuguesa.</footer>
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
function desenhar(){
  const p = P[atual]; const g = GER[atual];
  let h = `<div class="nivel">${mini(p.pai, "Pai", p.certeza_pai)}${mini(p.mae, "Mãe", p.certeza_mae)}</div><div class="seta">↑</div>`;
  h += `<div class="cartao"><h2>${esc(p.nome)}</h2>`;
  if(g !== undefined) h += `<div class="ger">${g === 0 ? "Ponto de partida" : nomeGer(g, p.sexo) + " · geração " + g}</div>`;
  if(p.privado){ h += `<div class="linha">Dados privados (pessoa possivelmente viva).</div>`; }
  else {
    h += evento("Nascimento", p.nascimento);
    (p.casamento||[]).forEach(c => { const cj = c.conjuge && P[c.conjuge] ? ` com <a href="#" onclick="ir('${c.conjuge}');return false">${esc(P[c.conjuge].nome)}</a>` : "";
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
  }
  h += `</div>`;
  if(p.filhos && p.filhos.length){
    h += `<div class="seta">↓</div><div class="nivel">` + p.filhos.map(f => mini(f, P[f].sexo === "F" ? "Filha" : "Filho")).join("") + `</div>`;
  }
  document.getElementById("vista").innerHTML = h;
}
document.getElementById("voltar").onclick = () => { if(hist.length){ atual = hist.pop(); desenhar(); } };
document.getElementById("inicio").onclick = () => { if(atual !== RAIZ){ hist.push(atual); atual = RAIZ; desenhar(); } };
const sem = s => s.normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase();
document.getElementById("procura").oninput = e => {
  const q = sem(e.target.value.trim()); const r = document.getElementById("resultados");
  if(q.length < 2){ r.innerHTML = ""; return; }
  const ach = Object.values(P).filter(p => !p.privado && sem(p.nome||"").includes(q)).slice(0, 12);
  r.innerHTML = ach.map(p => `<div onclick="ir('${p.id}');document.getElementById('resultados').innerHTML='';document.getElementById('procura').value=''">${esc(p.nome)} <span style="color:var(--suave)">${esc(datas(p))}</span></div>`).join("") || "<div>Sem resultados</div>";
};

/* ===== Vista de cima (leque de todos os antepassados) ===== */
const LQ = (() => {
  const svg = document.getElementById("lq"), g = document.getElementById("lqg");
  const NS = "http://www.w3.org/2000/svg";
  const R0 = 60, W = 86, TAU = Math.PI * 2;
  const slots = [], porId = {};
  let modo = "ramo", construido = false, sel = null;
  let T = {x: 0, y: 0, k: 1};
  const pt = (r, a) => [r * Math.sin(a), -r * Math.cos(a)];
  function setor(r1, r2, a0, a1){
    const [x1, y1] = pt(r2, a0), [x2, y2] = pt(r2, a1), [x3, y3] = pt(r1, a1), [x4, y4] = pt(r1, a0);
    const grande = (a1 - a0) > Math.PI ? 1 : 0;
    return `M${x1} ${y1}A${r2} ${r2} 0 ${grande} 1 ${x2} ${y2}L${x3} ${y3}A${r1} ${r1} 0 ${grande} 0 ${x4} ${y4}Z`;
  }
  function construir(){
    const fila = [{id: RAIZ, g: 0, a0: 0, a1: TAU, cert: null, ramo: 0}];
    while(fila.length){
      const s = fila.shift(), p = P[s.id]; if(!p) continue;
      slots.push(s); (porId[s.id] = porId[s.id] || []).push(s);
      const meio = (s.a0 + s.a1) / 2;
      [["pai", s.a0, meio, "certeza_pai"], ["mae", meio, s.a1, "certeza_mae"]].forEach(([c, a0, a1, cc], i) => {
        if(p[c] && P[p[c]]){
          const ng = s.g + 1;
          const ramo = ng === 1 ? i : (ng === 2 ? s.ramo * 2 + i : (ng === 3 ? s.ramo * 2 + i : s.ramo));
          fila.push({id: p[c], g: ng, a0, a1, cert: p[cc] || null, ramo});
        }
      });
    }
    slots.forEach(s => {
      const p = P[s.id];
      s.fim = !(p.pai && P[p.pai]) && !(p.mae && P[p.mae]);
      s.r1 = s.g === 0 ? 0 : R0 + (s.g - 1) * W; s.r2 = R0 + s.g * W;
      s.dup = porId[s.id].length > 1;
      const el = document.createElementNS(NS, "path");
      el.setAttribute("d", s.g === 0 ? `M${-R0} 0A${R0} ${R0} 0 1 1 ${R0} 0A${R0} ${R0} 0 1 1 ${-R0} 0Z` : setor(s.r1, s.r2, s.a0, s.a1));
      if(s.dup) el.setAttribute("class", "dup");
      el.onclick = ev => { ev.stopPropagation(); escolher(s); };
      el.onmouseenter = () => realcar(s.id, true); el.onmouseleave = () => realcar(s.id, false);
      s.el = el; g.appendChild(el);
    });
    slots.forEach(s => {
      const t = document.createElementNS(NS, "text");
      t.setAttribute("text-anchor", "middle"); t.style.display = "none";
      const nome = P[s.id].nome || "?";
      t.textContent = nome; s.tx = t; s.nome = nome; g.appendChild(t);
    });
    construido = true;
  }
  const cor = s => {
    if(modo === "ger") return `hsl(${(30 + s.g * 24) % 360},48%,${86 - Math.min(s.g, 10) * 2}%)`;
    if(modo === "cert") return s.g === 0 ? "#e8dcc4" : (s.cert && CERT[s.cert] ? CERT[s.cert][1] : "#2e7d32");
    if(modo === "pontas") return s.fim ? "#d9692f" : "#e6dfd0";
    const OI = ["#E69F00", "#56B4E9", "#009E73", "#D55E00", "#0072B2", "#CC79A7", "#F0E442", "#8c8c8c"];
    return s.g === 0 ? "#e8dcc4" : OI[s.ramo % 8];
  };
  function pintar(){ slots.forEach(s => { s.el.setAttribute("fill", cor(s)); s.el.setAttribute("fill-opacity", modo === "ramo" ? Math.max(0.45, 0.95 - s.g * 0.04) : 1); }); legenda(); }
  function legenda(){
    const m = {ramo: "Cada cor é um ramo (os 8 bisavós; paleta segura para daltónicos); quanto mais longe, mais clara.",
               ger: "Cor por geração, do centro para fora.",
               cert: "Verde: provada · amarelo: provável · roxo: hipótese · laranja: em dúvida.",
               pontas: "Laranja: onde a linha pára (sem pais conhecidos). O espaço em branco é o que falta descobrir."};
    document.getElementById("leg").textContent = m[modo] + ` ${slots.length} lugares no leque; ${Object.keys(porId).length} pessoas diferentes.`;
  }
  function aplicar(){
    g.setAttribute("transform", `translate(${T.x} ${T.y}) scale(${T.k})`);
    if(!construido) return;
    slots.forEach(s => {
      const arco = ((s.a1 - s.a0) * (s.r1 + s.r2) / 2);
      const fs = Math.min(arco * 0.62, W * 0.2, (W - 6) / (s.nome.length * 0.52));
      const ver = s.g > 0 && fs * T.k >= 6.5;
      if(!ver){ s.tx.style.display = "none"; return; }
      const ang = (s.a0 + s.a1) / 2, rm = (s.r1 + s.r2) / 2, [cx, cy] = pt(rm, ang);
      let rot = ang * 180 / Math.PI - 90; if(Math.cos(ang - Math.PI / 2) < 0 && Math.sin(ang) < 0) rot += 180;
      if(Math.sin(ang) < 0) rot += 180;
      s.tx.setAttribute("font-size", fs); s.tx.setAttribute("transform", `translate(${cx} ${cy}) rotate(${rot}) translate(0 ${fs * 0.35})`);
      s.tx.style.display = "";
    });
  }
  let pend = false; const agendar = () => { if(!pend){ pend = true; requestAnimationFrame(() => { pend = false; aplicar(); }); } };
  function ajustar(){
    const b = svg.getBoundingClientRect(); const maxR = R0 + (Math.max(...slots.map(s => s.g))) * W + 10;
    T.k = Math.min(b.width, b.height) / (2 * maxR); T.x = b.width / 2; T.y = b.height / 2; aplicar();
  }
  function realcar(id, on){ (porId[id] || []).forEach(s => s.el.classList.toggle("hl", on)); }
  function escolher(s){
    if(sel) sel.el.classList.remove("sel");
    sel = s; s.el.classList.add("sel");
    const p = P[s.id], gg = GER[s.id];
    const rep = s.dup ? ` · aparece ${porId[s.id].length}× na árvore (mesmo antepassado por vários caminhos)` : "";
    document.getElementById("lqinfo").innerHTML = `<b>${esc(p.nome)}</b> <span style="color:var(--suave)">${esc(datas(p))}</span><br>` +
      `${s.g === 0 ? "Ponto de partida" : nomeGer(s.g, p.sexo) + " · geração " + s.g}${rep}${s.fim && s.g > 0 ? " · aqui a linha pára" : ""}` +
      `<br><button onclick="LQ.abrir('${s.id}')">Abrir a ficha</button>`;
  }
  function abrir(id){ mostrar(false); if(id !== atual){ hist.push(atual); atual = id; desenhar(); } window.scrollTo({top: 0}); }
  // zoom e arrastar (rato e toque)
  const ptrs = new Map(); let ult = null;
  svg.addEventListener("wheel", e => {
    e.preventDefault(); const b = svg.getBoundingClientRect(), mx = e.clientX - b.left, my = e.clientY - b.top;
    const f = Math.exp(-e.deltaY * 0.0015), k = Math.min(60, Math.max(0.05, T.k * f));
    T.x = mx - (mx - T.x) * (k / T.k); T.y = my - (my - T.y) * (k / T.k); T.k = k; agendar();
  }, {passive: false});
  svg.addEventListener("pointerdown", e => { svg.setPointerCapture(e.pointerId); ptrs.set(e.pointerId, [e.clientX, e.clientY]); ult = null; });
  svg.addEventListener("pointermove", e => {
    if(!ptrs.has(e.pointerId)) return;
    const antes = ptrs.get(e.pointerId); ptrs.set(e.pointerId, [e.clientX, e.clientY]);
    if(ptrs.size === 1){ T.x += e.clientX - antes[0]; T.y += e.clientY - antes[1]; agendar(); }
    else if(ptrs.size === 2){
      const [a, b2] = [...ptrs.values()], d = Math.hypot(a[0] - b2[0], a[1] - b2[1]), cx = (a[0] + b2[0]) / 2, cy = (a[1] + b2[1]) / 2;
      if(ult){ const bb = svg.getBoundingClientRect(), mx = cx - bb.left, my = cy - bb.top, k = Math.min(60, Math.max(0.05, T.k * d / ult.d));
        T.x = mx - (mx - T.x) * (k / T.k) + (cx - ult.cx); T.y = my - (my - T.y) * (k / T.k) + (cy - ult.cy); T.k = k; agendar(); }
      ult = {d, cx, cy};
    }
  });
  const fim = e => { ptrs.delete(e.pointerId); ult = null; };
  svg.addEventListener("pointerup", fim); svg.addEventListener("pointercancel", fim);
  function mostrar(sim){
    document.getElementById("leque").hidden = !sim; document.getElementById("vista").hidden = sim;
    document.getElementById("alterna").textContent = sim ? "← Voltar à ficha" : "🌳 Vista de cima";
    if(sim){ if(!construido){ construir(); pintar(); } setTimeout(ajustar, 30); }
  }
  const ferr = document.getElementById("ferr");
  [["ramo", "Ramos"], ["ger", "Gerações"], ["cert", "Certeza"], ["pontas", "Onde pára"]].forEach(([k, n]) => {
    const b = document.createElement("button"); b.textContent = n; if(k === modo) b.className = "on";
    b.onclick = () => { modo = k; [...ferr.children].forEach(x => x.className = ""); b.className = "on"; if(construido) pintar(); };
    ferr.appendChild(b);
  });
  const rb = document.createElement("button"); rb.textContent = "Ver tudo"; rb.onclick = ajustar; ferr.appendChild(rb);
  const zm = document.createElement("button"); zm.textContent = "Imprimir"; zm.onclick = () => window.print(); ferr.appendChild(zm);
  document.getElementById("alterna").onclick = () => mostrar(document.getElementById("leque").hidden);
  window.addEventListener("resize", () => { if(!document.getElementById("leque").hidden) ajustar(); });
  return {abrir, mostrar};
})();

desenhar();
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
