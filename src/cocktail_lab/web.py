"""Trilingual dashboard page (EN/PT/ES), embedded, no external assets."""
PAGE_HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1926 — Cocktail Balance Lab</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 10% -10%,#fb923c33,transparent),radial-gradient(820px 520px at 112% 112%,#facc152b,transparent),#080a10;color:#f2f5f9}
.wrap{max-width:1160px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.brand{font-weight:800;letter-spacing:.14em;color:#fb923c}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#dbe7f3;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fb923c,#facc15);color:#0a0e16}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;line-height:1.08}.sub{color:#a9bccd;max-width:780px;line-height:1.55}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 24px 60px rgba(0,0,0,.35);min-width:0;margin-top:18px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:18px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:32px;display:block;overflow-wrap:anywhere;color:#fb923c}.kpi span{color:#a9bccd;font-size:13px;text-transform:uppercase;letter-spacing:.08em}
.hero-title{font-size:13px;text-transform:uppercase;letter-spacing:.12em;color:#a9bccd;margin-bottom:12px}
.verdict{font-size:clamp(20px,3vw,28px);font-weight:800;line-height:1.3}
.row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;padding:12px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px;border-left:6px solid #fb923c}
.row small{color:#a9bccd;display:block}
textarea{width:100%;min-height:170px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#050a12;color:#eef4fb;padding:14px;font-family:ui-monospace,monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#fb923c,#facc15);color:#0a0e16;cursor:pointer;margin-top:12px}
.note{color:#93a7ba;font-size:14px;line-height:1.55;margin-top:18px}
.hero{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start;justify-content:center;min-height:190px;padding-top:8px}
.unit{position:relative;flex:1 1 90px;max-width:150px;height:170px}
.unit:before{content:"";position:absolute;top:0;left:50%;width:2px;height:64px;background:rgba(255,255,255,.5)}
.unit .fill{position:absolute;left:6%;right:6%;bottom:34px;background:linear-gradient(180deg,#facc15,#fb923c);clip-path:polygon(0 0,100% 0,78% 100%,22% 100%);min-height:8px}
.unit:after{content:"";position:absolute;left:0;right:0;bottom:26px;height:10px;border-radius:50%;background:rgba(255,255,255,.28)}
.unit span{position:absolute;left:0;right:0;bottom:0;text-align:center;font-weight:800;color:#fb923c;font-size:13px}
@media(max-width:640px){.wrap{padding:14px}.card{padding:16px}}
</style></head><body><div class="wrap">
<header><div class="brand">ARA 1926</div>
<nav class="pill" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card"><div class="hero-title" data-i18n="hero"></div><div id="hero" class="hero"></div>
<div class="kpis"><div class="kpi"><b id="k1v">–</b><span data-i18n="k1"></span></div><div class="kpi"><b id="k2v">–</b><span data-i18n="k2"></span></div><div class="kpi"><b id="k3v">–</b><span data-i18n="k3"></span></div></div>
<p class="verdict" id="verdict"></p></section>
<section class="card"><div class="hero-title" data-i18n="items"></div><div id="rows"></div></section>
<section class="card"><div class="hero-title" data-i18n="try"></div><p class="sub" data-i18n="tryhint"></p>
<textarea id="input" spellcheck="false">{
 "method": "shaken",
 "ingredients": [
  {
   "name": "blanco tequila",
   "ml": 50,
   "abv": 40,
   "sweet": 1,
   "sour": 0,
   "bitter": 1
  },
  {
   "name": "orange liqueur",
   "ml": 20,
   "abv": 30,
   "sweet": 8,
   "sour": 1,
   "bitter": 2
  },
  {
   "name": "lime juice",
   "ml": 25,
   "abv": 0,
   "sweet": 1,
   "sour": 9,
   "bitter": 0
  },
  {
   "name": "agave syrup",
   "ml": 5,
   "abv": 0,
   "sweet": 10,
   "sour": 0,
   "bitter": 0
  }
 ]
}</textarea>
<button class="btn" id="run" data-i18n="run"></button><p class="note" id="status"></p></section>
<p class="note" data-i18n="limits"></p>
</div><script>
const I18N={"en":{"title":"Cocktail Balance Lab","subtitle":"Weigh sweet against sour, bitter against dilution. Enter a recipe and the lab estimates final ABV, melt-water and where the balance tips.","hero":"Balance pans · ingredient share","k1":"Balance score","k2":"Final ABV (est.)","k3":"Dilution water","items":"Highlights","try":"Try it with your own JSON","tryhint":"Edit the example and run it locally. Nothing leaves this machine.","run":"Run analysis","ok":"Done — result updated below.","err":"Could not parse that JSON. Check commas and quotes.","result":"Result","score":"Score","limits":"Honest limits: this lab is about alcoholic drinks and is for adults of legal drinking age only — drink responsibly, never drive after drinking, and treat ABV/dilution numbers as estimates (ice, temperature and technique vary). Sweet/sour/bitter scores are your own 0–10 inputs, not measurements. A balanced recipe on paper still needs your palate.","v_balanced":"Balanced: sweet, sour and dilution are pulling together.","v_sweet":"Tips sweet — add acid or cut the syrup a touch.","v_sour":"Tips sour — a little more sweetener will round it out.","v_strong":"Strong and under-diluted — shake/stir longer or add a splash of water."},"pt":{"title":"Cocktail Balance Lab","subtitle":"Pese o doce contra o ácido, o amargo contra a diluição. Informe uma receita e o laboratório estima o ABV final, a água do gelo e para onde pende o equilíbrio.","hero":"Pratos da balança · participação de cada ingrediente","k1":"Pontuação de equilíbrio","k2":"ABV final (est.)","k3":"Água de diluição","items":"Destaques","try":"Teste com seu próprio JSON","tryhint":"Edite o exemplo e rode localmente. Nada sai desta máquina.","run":"Executar análise","ok":"Pronto — resultado atualizado abaixo.","err":"Não consegui ler esse JSON. Confira vírgulas e aspas.","result":"Resultado","score":"Pontuação","limits":"Limites honestos: este laboratório trata de bebidas alcoólicas e é só para adultos em idade legal para beber — beba com responsabilidade, nunca dirija depois de beber e trate ABV/diluição como estimativas (gelo, temperatura e técnica variam). Doce/ácido/amargo são suas notas de 0–10, não medições. Uma receita equilibrada no papel ainda precisa do seu paladar.","v_balanced":"Equilibrado: doce, ácido e diluição puxando juntos.","v_sweet":"Pende para o doce — adicione acidez ou reduza um pouco o xarope.","v_sour":"Pende para o ácido — um pouco mais de adoçante arredonda.","v_strong":"Forte e pouco diluído — bata/mexa mais ou adicione um fio de água."},"es":{"title":"Cocktail Balance Lab","subtitle":"Pesa lo dulce contra lo ácido, lo amargo contra la dilución. Ingresa una receta y el laboratorio estima el ABV final, el agua del hielo y hacia dónde se inclina el equilibrio.","hero":"Platillos de la balanza · participación de cada ingrediente","k1":"Puntuación de equilibrio","k2":"ABV final (est.)","k3":"Agua de dilución","items":"Destacados","try":"Pruébalo con tu propio JSON","tryhint":"Edita el ejemplo y ejecútalo localmente. Nada sale de esta máquina.","run":"Ejecutar análisis","ok":"Listo — resultado actualizado abajo.","err":"No pude leer ese JSON. Revisa comas y comillas.","result":"Resultado","score":"Puntuación","limits":"Límites honestos: este laboratorio trata de bebidas alcohólicas y es solo para adultos en edad legal para beber — bebe con responsabilidad, nunca conduzcas después de beber y trata el ABV/la dilución como estimaciones (hielo, temperatura y técnica varían). Dulce/ácido/amargo son tus notas de 0–10, no mediciones. Una receta equilibrada en papel aún necesita tu paladar.","v_balanced":"Equilibrado: dulce, ácido y dilución tirando juntos.","v_sweet":"Se inclina a lo dulce — añade acidez o reduce un poco el jarabe.","v_sour":"Se inclina a lo ácido — un poco más de endulzante lo redondea.","v_strong":"Fuerte y poco diluido — agita/remueve más o añade un chorro de agua."}};
let lang=localStorage.getItem("ara1926-lang")||"en";if(!I18N[lang])lang="en";
let current=null;
function t(k){return I18N[lang][k]||k}
function render(d){current=d;document.getElementById("k1v").textContent=d.kpis[0];document.getElementById("k2v").textContent=d.kpis[1];document.getElementById("k3v").textContent=d.kpis[2];
document.getElementById("verdict").textContent=t("v_"+d.verdict);
const hero=document.getElementById("hero");hero.innerHTML="";
d.items.forEach(function(it,i){const u=document.createElement("div");u.className="unit";u.title=it.label;
const fill=document.createElement("div");fill.className="fill";fill.style.height=Math.max(4,Math.min(100,it.level))+"%";u.appendChild(fill);
const cap=document.createElement("span");cap.textContent=it.value;u.appendChild(cap);
if(it.x!==undefined&&it.x!==null){u.style.left=it.x+"%";u.style.top=it.y+"%"}
hero.appendChild(u)});
const rows=document.getElementById("rows");rows.innerHTML="";
d.items.forEach(function(it){const r=document.createElement("div");r.className="row";
const left=document.createElement("div");left.innerHTML="<b></b><small></small>";left.querySelector("b").textContent=it.label;left.querySelector("small").textContent=it.sub;
const right=document.createElement("b");right.textContent=it.value;r.appendChild(left);r.appendChild(right);rows.appendChild(r)})}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
document.querySelectorAll("[data-i18n]").forEach(function(el){el.textContent=t(el.getAttribute("data-i18n"))});
document.querySelectorAll("[data-lang]").forEach(function(b){b.classList.toggle("on",b.getAttribute("data-lang")===lang)});
if(current)render(current)}
document.querySelectorAll("[data-lang]").forEach(function(b){b.addEventListener("click",function(){lang=b.getAttribute("data-lang");localStorage.setItem("ara1926-lang",lang);apply()})});
document.getElementById("run").addEventListener("click",function(){
let body;try{body=JSON.parse(document.getElementById("input").value)}catch(e){document.getElementById("status").textContent=t("err");return}
fetch("/api/balance",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(body)})
.then(function(r){return r.json()}).then(function(d){if(d.error){document.getElementById("status").textContent=t("err");return}
render(d);document.getElementById("status").textContent=t("ok")})
.catch(function(){document.getElementById("status").textContent=t("err")})});
apply();
fetch("/api/demo").then(function(r){return r.json()}).then(render);
</script></body></html>
'''
