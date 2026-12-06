#!/usr/bin/env python3
"""Gera uma árvore genealógica interativa (uma página HTML, funciona sem internet).

Uso:
  python gerar_arvore_html.py arvore.json arvore.html --raiz <id> [--titulo "..."] [--so-falecidos]

Na página: começa na pessoa-raiz; carregar no pai ou na mãe sobe uma geração;
carregar num filho desce; cada pessoa tem um cartão com datas, lugares, ofício,
curiosidades, grau de certeza de cada ligação e as fontes. Há pesquisa por nome.

--so-falecidos  esconde os dados de quem pode estar vivo (sem óbito e nascido
                há menos de 100 anos): aparece só "Pessoa viva".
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


def possivelmente_vivo(p):
    if p.get("obito"):
        return False
    m = re.search(r"(\d{4})", str((p.get("nascimento") or {}).get("data", "")))
    return bool(m) and datetime.date.today().year - int(m.group(1)) < 100


def preparar(pessoas, so_falecidos):
    out = {}
    for pid, p in pessoas.items():
        vivo = so_falecidos and possivelmente_vivo(p)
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
    return out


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
</div>
<div id="resultados"></div>
<main id="vista"></main>
<footer>Carrega no pai ou na mãe para subir uma geração. Cada facto indica a fonte e o grau de certeza.<br>Gerado com a skill genealogia-portugal.</footer>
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
    ap.add_argument("--so-falecidos", action="store_true")
    a = ap.parse_args()
    with open(a.json, encoding="utf-8") as f:
        dados = json.load(f)
    if isinstance(dados, dict):
        dados = dados.get("pessoas", [])
    pessoas = {p["id"]: p for p in dados}
    if a.raiz not in pessoas:
        raise SystemExit(f"A raiz '{a.raiz}' não existe no ficheiro.")
    prep = preparar(pessoas, a.so_falecidos)
    js = json.dumps(prep, ensure_ascii=False).replace("</", "<\\/")
    pagina = (PAGINA.replace("__DADOS__", js)
              .replace("__RAIZ__", a.raiz)
              .replace("__CERTEZA__", json.dumps(CERTEZA, ensure_ascii=False))
              .replace("__TITULO__", html.escape(a.titulo)))
    with open(a.saida, "w", encoding="utf-8") as f:
        f.write(pagina)
    vivos = sum(1 for p in prep.values() if p.get("privado"))
    print(f"Árvore escrita: {a.saida} ({len(prep)} pessoas, {vivos} com dados privados)")


if __name__ == "__main__":
    main()
