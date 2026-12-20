from core import *

# ---------------------------------------------------------------- RÈGLE DE TROIS
pages["regle-de-trois"] = tool_page(
    "regle-de-trois",
    "Règle de trois",
    "Règle de trois en ligne : calcul de proportion (produit en croix)",
    "Calcule une règle de trois (produit en croix) en ligne : entre trois valeurs, obtiens la quatrième instantanément, avec le détail du calcul.",
    "Remplis trois cases : la quatrième se calcule toute seule, avec le détail du produit en croix.",
    """
<div class="r3">
  <input id="a" inputmode="decimal" placeholder="A" aria-label="Valeur A"><span class="r3-arrow">→</span><input id="b" inputmode="decimal" placeholder="B" aria-label="Valeur B">
  <input id="c" inputmode="decimal" placeholder="C" aria-label="Valeur C"><span class="r3-arrow">→</span><output id="x" class="r3-x">?</output>
</div>
<p class="hint" id="how">Exemple : si 3 croissants coûtent 3,60 €, combien coûtent 5 croissants ? A = 3, B = 3,60, C = 5.</p>
""",
    """
<h2>Qu'est-ce que la règle de trois ?</h2>
<p>La règle de trois (ou <strong>produit en croix</strong>) sert à trouver une valeur inconnue quand deux grandeurs sont <strong>proportionnelles</strong>. Si A correspond à B, alors C correspond à <strong>X = B × C ÷ A</strong>.</p>
<p>Exemple : 4 kg de pommes coûtent 10 €. Pour 6 kg, on calcule 10 × 6 ÷ 4 = <strong>15 €</strong>.</p>
<h2>Quand l'utiliser ?</h2>
<p>Pour adapter une recette au nombre d'invités, calculer un prix au kilo, convertir une distance sur une carte à l'échelle, trouver une quantité de peinture selon la surface ou calculer un pourcentage.</p>
<h2>Attention aux situations non proportionnelles</h2>
<p>La règle de trois ne marche que si les grandeurs sont proportionnelles. Si 2 personnes mettent 6 heures pour peindre un mur, 4 personnes ne mettront pas 12 heures mais plutôt 3 heures : c'est une proportion <em>inverse</em>.</p>
""",
    [
        ("Comment faire un produit en croix ?", "On multiplie les deux valeurs en diagonale (B × C) puis on divise par la troisième (A)."),
        ("Puis-je utiliser des nombres à virgule ?", "Oui, avec une virgule ou un point : 3,5 et 3.5 sont acceptés."),
    ],
    r"""
const $=id=>document.getElementById(id),num=s=>parseFloat(String(s).replace(/\s/g,"").replace(",","."));
const f=n=>(Math.round(n*1e6)/1e6).toLocaleString("fr-FR",{maximumFractionDigits:6});
function up(){const a=num($("a").value),b=num($("b").value),c=num($("c").value);
 if([a,b,c].some(isNaN)){$("x").textContent="?";return;}
 if(a===0){$("x").textContent="?";$("how").textContent="A ne peut pas être égal à 0.";return;}
 const x=b*c/a;$("x").textContent=f(x);$("how").textContent=`Calcul : ${f(b)} × ${f(c)} ÷ ${f(a)} = ${f(x)}`;}
["a","b","c"].forEach(i=>$(i).oninput=up);
""",
)

# ---------------------------------------------------------------- TVA
pages["calcul-tva"] = tool_page(
    "calcul-tva",
    "Calcul de TVA",
    "Calcul de TVA : convertir un prix HT en TTC et TTC en HT (20 %, 10 %, 5,5 %)",
    "Calculateur de TVA gratuit : passe d'un montant HT à TTC ou de TTC à HT avec les taux français (20 %, 10 %, 5,5 %, 2,1 %) ou un taux personnalisé.",
    "Entre un montant, choisis s'il est HT ou TTC et le taux : tu obtiens le HT, la TVA et le TTC.",
    """
<div class="seg" role="tablist"><button class="on" data-m="ht">Montant HT → TTC</button><button data-m="ttc">Montant TTC → HT</button></div>
<div class="row">
  <label>Montant (€) <input id="m" inputmode="decimal" placeholder="100"></label>
  <label>Taux de TVA
    <select id="t"><option value="20">20 % (normal)</option><option value="10">10 % (intermédiaire)</option><option value="5.5">5,5 % (réduit)</option><option value="2.1">2,1 % (particulier)</option><option value="x">Autre taux…</option></select>
  </label>
  <label id="ol" hidden>Taux (%) <input id="o" inputmode="decimal" placeholder="8,5"></label>
</div>
<div class="stats"><div><b id="ht">—</b><span>Montant HT</span></div><div><b id="tva">—</b><span>TVA</span></div><div><b id="ttc">—</b><span>Montant TTC</span></div></div>
""",
    """
<h2>Les taux de TVA en France</h2>
<p><strong>20 %</strong> : le taux normal, pour la plupart des produits et services. <strong>10 %</strong> : restauration, transports, travaux de rénovation. <strong>5,5 %</strong> : produits alimentaires, livres, énergie. <strong>2,1 %</strong> : médicaments remboursés, presse. Les taux sont différents en Corse et en outre-mer : choisis « Autre taux » dans ce cas.</p>
<h2>Comment passer du HT au TTC ?</h2>
<p>On multiplie le prix HT par (1 + taux). Avec une TVA à 20 % : 100 € HT × 1,20 = <strong>120 € TTC</strong>.</p>
<h2>Comment passer du TTC au HT ?</h2>
<p>On <strong>divise</strong> le prix TTC par (1 + taux). 120 € TTC ÷ 1,20 = <strong>100 € HT</strong>. Attention : enlever 20 % au prix TTC donne un résultat faux (120 − 20 % = 96 €).</p>
""",
    [
        ("Un micro-entrepreneur doit-il facturer la TVA ?", "Non, tant qu'il reste sous le seuil de la franchise en base de TVA. Il indique alors sur ses factures « TVA non applicable, art. 293 B du CGI »."),
        ("Que veulent dire HT et TTC ?", "HT veut dire hors taxes, et TTC toutes taxes comprises : le TTC est le prix que paie le client, TVA incluse."),
    ],
    r"""
const $=id=>document.getElementById(id),num=s=>parseFloat(String(s).replace(/\s/g,"").replace(",","."));
const eur=n=>n.toLocaleString("fr-FR",{style:"currency",currency:"EUR"});let mode="ht";
document.querySelectorAll(".seg button").forEach(b=>b.onclick=()=>{document.querySelectorAll(".seg button").forEach(x=>x.classList.toggle("on",x===b));mode=b.dataset.m;up();});
$("t").onchange=()=>{$("ol").hidden=$("t").value!=="x";up();};
function up(){const m=num($("m").value),r=($("t").value==="x"?num($("o").value):num($("t").value))/100;
 if(isNaN(m)||isNaN(r)){["ht","tva","ttc"].forEach(i=>$(i).textContent="—");return;}
 const ht=mode==="ht"?m:m/(1+r),ttc=mode==="ht"?m*(1+r):m;
 $("ht").textContent=eur(ht);$("tva").textContent=eur(ttc-ht);$("ttc").textContent=eur(ttc);}
$("m").oninput=up;$("o").oninput=up;
""",
)

# ---------------------------------------------------------------- IMC
pages["calcul-imc"] = tool_page(
    "calcul-imc",
    "Calcul d'IMC",
    "Calcul d'IMC : calculer son indice de masse corporelle",
    "Calcule ton IMC (indice de masse corporelle) à partir de ton poids et de ta taille, et situe-le sur l'échelle de l'Organisation mondiale de la santé.",
    "Entre ton poids et ta taille : ton IMC s'affiche avec sa position sur l'échelle de l'OMS (pour les adultes).",
    """
<div class="row">
  <label>Poids (kg) <input id="p" inputmode="decimal" placeholder="70"></label>
  <label>Taille (cm) <input id="h" inputmode="decimal" placeholder="175"></label>
</div>
<div class="bmi"><p class="big" id="v">—</p><p id="cat" class="bmi-cat"></p>
<div class="gauge"><span style="--w:14%">Maigreur</span><span style="--w:26%">Normal</span><span style="--w:20%">Surpoids</span><span style="--w:40%">Obésité</span><i id="pin" hidden></i></div>
<div class="gauge-l"><span style="left:14%">18,5</span><span style="left:40%">25</span><span style="left:60%">30</span></div></div>
<p class="hint">L'IMC est une indication, pas un diagnostic. Il ne s'applique pas tel quel aux moins de 18 ans, aux femmes enceintes ni aux sportifs très musclés. Pour un avis sur ta santé, parles-en à un médecin.</p>
""",
    """
<h2>Comment calcule-t-on l'IMC ?</h2>
<p>L'indice de masse corporelle se calcule en divisant le poids (en kg) par la taille (en mètres) au carré : <strong>IMC = poids ÷ taille²</strong>. Pour 70 kg et 1,75 m : 70 ÷ (1,75 × 1,75) = <strong>22,9</strong>.</p>
<h2>L'échelle de l'OMS pour les adultes</h2>
<p>Moins de 18,5 : maigreur. De 18,5 à 25 : corpulence normale. De 25 à 30 : surpoids. 30 et plus : obésité.</p>
<h2>Les limites de l'IMC</h2>
<p>L'IMC ne distingue pas les muscles de la graisse et ne tient pas compte de l'âge ni du sexe. Chez les enfants et les adolescents, on utilise des courbes de corpulence selon l'âge, disponibles dans le carnet de santé.</p>
""",
    [
        ("L'IMC est-il valable pour les ados ?", "Non, pas avec les mêmes seuils. Avant 18 ans, l'IMC se lit sur les courbes de corpulence du carnet de santé, selon l'âge et le sexe."),
        ("Mes données sont-elles enregistrées ?", "Non, le calcul se fait dans ton navigateur et rien n'est envoyé."),
    ],
    r"""
const $=id=>document.getElementById(id),num=s=>parseFloat(String(s).replace(",","."));
function up(){const p=num($("p").value),h=num($("h").value)/100;
 if(!(p>0)||!(h>0.5)){$("v").textContent="—";$("cat").textContent="";$("pin").hidden=true;return;}
 const b=p/(h*h);$("v").textContent=b.toLocaleString("fr-FR",{maximumFractionDigits:1});
 $("cat").textContent=b<18.5?"Maigreur":b<25?"Corpulence normale":b<30?"Surpoids":"Obésité";
 const pos=b<18.5?Math.max(0,(b-13)/5.5*14):b<25?14+(b-18.5)/6.5*26:b<30?40+(b-25)/5*20:Math.min(100,60+(b-30)/10*40);
 $("pin").hidden=false;$("pin").style.left=pos+"%";}
$("p").oninput=up;$("h").oninput=up;
""",
)

# ---------------------------------------------------------------- UNITÉS
pages["convertisseur-unites"] = tool_page(
    "convertisseur-unites",
    "Convertisseur d'unités",
    "Convertisseur d'unités en ligne : longueur, masse, volume, température…",
    "Convertis facilement des longueurs, masses, volumes, surfaces, vitesses, températures, durées et tailles de fichiers. Gratuit et instantané.",
    "Choisis un type de mesure, entre une valeur : la conversion s'affiche aussitôt, avec un tableau vers toutes les autres unités.",
    """
<div class="row">
  <label>Type de mesure <select id="k"></select></label>
</div>
<div class="conv">
  <label>Valeur <input id="v" inputmode="decimal" value="1"></label>
  <label>De <select id="from"></select></label>
  <button class="swap" id="sw" aria-label="Inverser les unités" type="button">⇄</button>
  <label>Vers <select id="to"></select></label>
</div>
<p class="big" id="r">—</p>
<div class="all" id="all"></div>
""",
    """
<h2>Les unités du système métrique</h2>
<p>Le système métrique fonctionne par multiples de 10 : 1 kilomètre = 1 000 mètres, 1 mètre = 100 centimètres. Pour les surfaces, c'est par 100 (1 m² = 10 000 cm²), et pour les volumes par 1 000 (1 m³ = 1 000 litres).</p>
<h2>Unités anglo-saxonnes</h2>
<p>Un pouce (inch) mesure 2,54 cm, un pied (foot) 30,48 cm, un mile 1,609 km. Une livre (pound) pèse 453,6 g. Utile pour la taille d'un écran (en pouces) ou un trajet aux États-Unis (en miles).</p>
<h2>Les températures</h2>
<p>Pour passer des degrés Celsius aux Fahrenheit : °F = °C × 9 ÷ 5 + 32. L'eau gèle à 0 °C (32 °F) et bout à 100 °C (212 °F).</p>
<h2>Les tailles de fichiers</h2>
<p>Ce convertisseur utilise les unités binaires de l'informatique : 1 Ko = 1 024 octets, 1 Mo = 1 024 Ko. Les fabricants de disques durs comptent souvent par 1 000, ce qui explique qu'un disque de 1 To affiche environ 931 Go.</p>
""",
    [
        ("Combien de centimètres dans un pouce ?", "Un pouce mesure exactement 2,54 cm."),
        ("Combien de litres dans un mètre cube ?", "Un mètre cube contient 1 000 litres."),
    ],
    r"""
const U={
 "Longueur":{u:{"mm":0.001,"cm":0.01,"m":1,"km":1000,"pouce (in)":0.0254,"pied (ft)":0.3048,"yard":0.9144,"mile":1609.344,"mille marin":1852},d:["m","cm"]},
 "Masse":{u:{"mg":1e-6,"g":0.001,"kg":1,"tonne":1000,"once (oz)":0.028349523125,"livre (lb)":0.45359237},d:["kg","g"]},
 "Volume":{u:{"ml":0.001,"cl":0.01,"dl":0.1,"litre":1,"m³":1000,"cuillère à café":0.005,"cuillère à soupe":0.015,"tasse (US)":0.2365882365,"gallon (US)":3.785411784},d:["litre","ml"]},
 "Surface":{u:{"mm²":1e-6,"cm²":1e-4,"m²":1,"are":100,"hectare":10000,"km²":1e6,"pied² (ft²)":0.09290304,"acre":4046.8564224},d:["m²","cm²"]},
 "Vitesse":{u:{"m/s":1,"km/h":1/3.6,"mph":0.44704,"nœud":1852/3600},d:["km/h","m/s"]},
 "Température":{t:1,u:{"°C":0,"°F":0,"K":0},d:["°C","°F"]},
 "Durée":{u:{"seconde":1,"minute":60,"heure":3600,"jour":86400,"semaine":604800,"année (365 j)":31536000},d:["heure","minute"]},
 "Données":{u:{"octet":1,"Ko":1024,"Mo":1048576,"Go":1073741824,"To":1099511627776},d:["Go","Mo"]}
};
const $=id=>document.getElementById(id),num=s=>parseFloat(String(s).replace(/\s/g,"").replace(",","."));
const esc=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const fmt=n=>Math.abs(n)>=1e15||(n!==0&&Math.abs(n)<1e-6)?n.toExponential(4).replace(".",","):(+n.toPrecision(10)).toLocaleString("fr-FR",{maximumFractionDigits:8});
function toC(v,u){return u==="°C"?v:u==="°F"?(v-32)*5/9:v-273.15;}function fromC(v,u){return u==="°C"?v:u==="°F"?v*9/5+32:v+273.15;}
function cv(v,a,b,k){const K=U[k];return K.t?fromC(toC(v,a),b):v*K.u[a]/K.u[b];}
$("k").innerHTML=Object.keys(U).map(k=>`<option>${k}</option>`).join("");
function fill(){const K=U[$("k").value],o=Object.keys(K.u).map(u=>`<option>${esc(u)}</option>`).join("");$("from").innerHTML=o;$("to").innerHTML=o;$("from").value=K.d[0];$("to").value=K.d[1];up();}
function up(){const k=$("k").value,v=num($("v").value),a=$("from").value,b=$("to").value;
 if(isNaN(v)){$("r").textContent="—";$("all").innerHTML="";return;}
 $("r").textContent=fmt(v)+" "+a+" = "+fmt(cv(v,a,b,k))+" "+b;
 $("all").innerHTML=Object.keys(U[k].u).filter(u=>u!==a).map(u=>`<div><span>${esc(u)}</span><b>${fmt(cv(v,a,u,k))}</b></div>`).join("");}
$("k").onchange=fill;["v","from","to"].forEach(i=>$(i).oninput=up);
$("sw").onclick=()=>{const a=$("from").value;$("from").value=$("to").value;$("to").value=a;up();};
fill();
""",
)

# ---------------------------------------------------------------- MINUTEUR / CHRONO
pages["minuteur-chronometre"] = tool_page(
    "minuteur-chronometre",
    "Minuteur et chronomètre",
    "Minuteur en ligne avec alarme et chronomètre avec tours",
    "Minuteur en ligne gratuit avec sonnerie (1, 5, 10, 25 minutes ou durée libre) et chronomètre précis avec temps au tour. Fonctionne sur téléphone et ordinateur.",
    "Un minuteur qui sonne à la fin et un chronomètre au centième de seconde, avec les temps au tour.",
    """
<div class="seg" role="tablist"><button class="on" data-p="min">Minuteur</button><button data-p="chr">Chronomètre</button></div>
<div id="pmin">
  <div class="presets">""" + "".join(f'<button class="chip" data-s="{m*60}">{m} min</button>' for m in (1, 3, 5, 10, 15, 25, 30, 60)) + """</div>
  <div class="row">
    <label>Minutes <input id="mm" type="number" min="0" max="999" value="5"></label>
    <label>Secondes <input id="ss" type="number" min="0" max="59" value="0"></label>
  </div>
  <p class="clock" id="tdisp">05:00</p>
  <div class="btns"><button class="btn" id="tgo">Démarrer</button><button class="btn ghost" id="treset">Réinitialiser</button></div>
</div>
<div id="pchr" hidden>
  <p class="clock" id="cdisp">00:00,00</p>
  <div class="btns"><button class="btn" id="cgo">Démarrer</button><button class="btn ghost" id="clap" disabled>Tour</button><button class="btn ghost" id="creset">Réinitialiser</button></div>
  <ol class="laps" id="laps"></ol>
</div>
""",
    """
<h2>Un minuteur en ligne pour tout</h2>
<p>Cuisine, sieste, devoirs, séance de sport, temps d'écran… Choisis une durée toute prête ou règle-la toi-même. Une sonnerie retentit à la fin, et le temps restant s'affiche aussi dans l'onglet du navigateur.</p>
<h2>La méthode Pomodoro</h2>
<p>Pour réviser ou travailler efficacement, la méthode Pomodoro alterne <strong>25 minutes de travail</strong> concentré et <strong>5 minutes de pause</strong>. Après quatre séances, fais une pause plus longue de 15 à 30 minutes. Les boutons 25 min et 5 min sont là pour ça.</p>
<h2>Le chronomètre avec tours</h2>
<p>Le chronomètre mesure le temps au centième de seconde. Le bouton « Tour » enregistre un temps intermédiaire sans arrêter le chrono : pratique pour une course, des longueurs de piscine ou un entraînement fractionné.</p>
""",
    [
        ("Le minuteur sonne-t-il si je change d'onglet ?", "Oui, tant que la page reste ouverte. Sur téléphone, garde l'écran allumé pour être sûr d'entendre la sonnerie."),
        ("Pourquoi je n'entends pas la sonnerie ?", "Vérifie que ton téléphone n'est pas en silencieux et que le volume est monté."),
    ],
    r"""
const $=id=>document.getElementById(id),p2=n=>String(n).padStart(2,"0");
document.querySelectorAll(".seg button").forEach(b=>b.onclick=()=>{document.querySelectorAll(".seg button").forEach(x=>x.classList.toggle("on",x===b));$("pmin").hidden=b.dataset.p!=="min";$("pchr").hidden=b.dataset.p!=="chr";});
let ac;function beep(){try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();[0,.35,.7,1.4,1.75,2.1].forEach(t=>{const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=880;o.connect(g);g.connect(ac.destination);g.gain.setValueAtTime(.001,ac.currentTime+t);g.gain.exponentialRampToValueAtTime(.4,ac.currentTime+t+.02);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+t+.3);o.start(ac.currentTime+t);o.stop(ac.currentTime+t+.32);});}catch(e){}}
const T0=document.title;let total=300,left=300,end=0,run=false,iv;
const show=s=>{const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return (h?h+":"+p2(m):p2(m))+":"+p2(x);};
function draw(){$("tdisp").textContent=show(left);document.title=run?show(left)+" · Minuteur":T0;}
function set(s){total=left=s;$("mm").value=Math.floor(s/60);$("ss").value=s%60;stop();draw();}
function stop(){run=false;clearInterval(iv);$("tgo").textContent=left>0&&left<total?"Reprendre":"Démarrer";}
function tick(){left=Math.max(0,Math.ceil((end-Date.now())/1000));draw();if(!left){stop();$("tgo").textContent="Démarrer";$("tdisp").classList.add("done");beep();document.title="Terminé ! · Minuteur";}}
$("tgo").onclick=()=>{if(ac&&ac.state==="suspended")ac.resume();if(!ac)try{ac=new (window.AudioContext||window.webkitAudioContext)();}catch(e){}
 if(run){stop();return;}if(!left){left=total;}if(!left)return;$("tdisp").classList.remove("done");run=true;end=Date.now()+left*1000;$("tgo").textContent="Pause";iv=setInterval(tick,250);draw();};
$("treset").onclick=()=>{$("tdisp").classList.remove("done");set(total);};
const fromInputs=()=>set(Math.max(0,(parseInt($("mm").value)||0)*60+Math.min(59,parseInt($("ss").value)||0)));
$("mm").onchange=fromInputs;$("ss").onchange=fromInputs;
document.querySelectorAll(".chip").forEach(b=>b.onclick=()=>{$("tdisp").classList.remove("done");set(+b.dataset.s);});
let cs=0,acc=0,crun=false,raf,last=0;const laps=[];
const fc=ms=>{const t=Math.floor(ms/10),h=Math.floor(t/360000),m=Math.floor(t%360000/6000),s=Math.floor(t%6000/100),c=t%100;return (h?h+":"+p2(m):p2(m))+":"+p2(s)+","+p2(c);};
const now=()=>acc+(crun?performance.now()-cs:0);
function loop(){$("cdisp").textContent=fc(now());raf=requestAnimationFrame(loop);}
$("cgo").onclick=()=>{if(crun){acc+=performance.now()-cs;crun=false;cancelAnimationFrame(raf);$("cdisp").textContent=fc(acc);$("cgo").textContent="Reprendre";$("clap").disabled=true;}
 else{cs=performance.now();crun=true;loop();$("cgo").textContent="Pause";$("clap").disabled=false;}};
$("clap").onclick=()=>{const t=now();laps.unshift([t-last,t]);last=t;$("laps").innerHTML=laps.map((l,i)=>`<li><span>Tour ${laps.length-i}</span><b>${fc(l[0])}</b><span>${fc(l[1])}</span></li>`).join("");};
$("creset").onclick=()=>{crun=false;cancelAnimationFrame(raf);acc=0;last=0;laps.length=0;$("laps").innerHTML="";$("cdisp").textContent=fc(0);$("cgo").textContent="Démarrer";$("clap").disabled=true;};
draw();
""",
)

# ---------------------------------------------------------------- NOMBRE EN LETTRES
pages["nombre-en-lettres"] = tool_page(
    "nombre-en-lettres",
    "Nombre en lettres",
    "Écrire un nombre en lettres : convertisseur chiffres en lettres (chèque, montant)",
    "Convertis un nombre ou un montant en toutes lettres en français, pour un chèque, une facture ou un contrat. Orthographe traditionnelle ou réforme de 1990.",
    "Tape un nombre ou un montant : il s'écrit en toutes lettres, avec les bons accords. Pratique pour remplir un chèque.",
    """
<div class="row">
  <label class="grow">Nombre <input id="n" inputmode="decimal" placeholder="1 280,50" value="1280,50"></label>
  <label>Format
    <select id="mode"><option value="eur">Montant en euros</option><option value="num">Nombre</option></select>
  </label>
  <label>Orthographe
    <select id="ortho"><option value="trad">Traditionnelle</option><option value="1990">Réformée (1990)</option></select>
  </label>
</div>
<div class="out-box"><p id="out" class="words"></p><button class="btn small" id="copy">Copier</button></div>
<p class="hint" id="err"></p>
""",
    """
<h2>Les règles pour écrire les nombres en lettres</h2>
<p><strong>Vingt et cent</strong> prennent un « s » quand ils sont multipliés et qu'ils terminent le nombre : quatre-vingts, deux cents. Mais : quatre-vingt-un, deux cent trois. Devant « mille », ils restent invariables : quatre-vingt mille, deux cent mille.</p>
<p><strong>Mille</strong> est toujours invariable : trois mille. <strong>Million</strong> et <strong>milliard</strong> sont des noms et prennent un « s » au pluriel : deux millions.</p>
<p>On écrit « et » dans vingt et un, trente et un, quarante et un, cinquante et un, soixante et un et soixante et onze, mais pas dans quatre-vingt-un ni quatre-vingt-onze.</p>
<h2>Orthographe traditionnelle ou réformée ?</h2>
<p>Traditionnellement, on met un trait d'union seulement entre les nombres plus petits que cent : vingt-deux, mais deux cent deux. Depuis la réforme de 1990, on peut mettre des traits d'union partout : deux-cent-deux, vingt-et-un. Les deux sont acceptées.</p>
<h2>Remplir un chèque</h2>
<p>Sur un chèque, le montant en lettres fait foi en cas de différence avec le montant en chiffres. Pour 45,90 €, écris : « quarante-cinq euros et quatre-vingt-dix centimes ».</p>
""",
    [
        ("Jusqu'à quel nombre l'outil fonctionne-t-il ?", "Jusqu'à 999 999 999 999 (presque mille milliards), avec deux décimales pour les montants."),
        ("Faut-il écrire « euros » avec un s ?", "Oui, dès deux euros. On écrit « un euro », « deux euros », et « un million d'euros »."),
    ],
    r"""
const $=id=>document.getElementById(id);
const U=["zéro","un","deux","trois","quatre","cinq","six","sept","huit","neuf","dix","onze","douze","treize","quatorze","quinze","seize"];
const D=["","dix","vingt","trente","quarante","cinquante","soixante"];
function u100(n){if(n<17)return U[n];if(n<20)return "dix-"+U[n-10];const t=Math.floor(n/10),u=n%10;
 if(t===7||t===9){const r=n-(t===7?60:80);return t===7&&r===11?"soixante et onze":(t===7?"soixante":"quatre-vingt")+"-"+u100(r);}
 if(t===8)return u?"quatre-vingt-"+U[u]:"quatre-vingts";
 return u===0?D[t]:u===1?D[t]+" et un":D[t]+"-"+U[u];}
function u1000(n,fin){const c=Math.floor(n/100),r=n%100;let s="";
 if(c)s=(c>1?U[c]+" ":"")+"cent"+(c>1&&r===0&&fin?"s":"");
 if(r)s+=(s?" ":"")+u100(r);if(!fin)s=s.replace(/quatre-vingts$/,"quatre-vingt");return s;}
function words(n,r90){if(n===0)return "zéro";const g=[[1e9,"milliard"],[1e6,"million"]];let out=[];
 for(const[v,w]of g){const q=Math.floor(n/v);n%=v;if(q)out.push(u1000(q,true)+" "+w+(q>1?"s":""));}
 const m=Math.floor(n/1000);n%=1000;if(m)out.push(m===1?"mille":u1000(m,false)+" mille");if(n)out.push(u1000(n,true));
 let s=out.join(" ");if(r90){const M=/^(millions?|milliards?)$/,t=s.split(" ");s=t.reduce((a,w,i)=>i?a+(M.test(w)||M.test(t[i-1])?" ":"-")+w:w,"");}
 return s;}
function up(){$("err").textContent="";let raw=$("n").value.replace(/[\s ]/g,"").replace(",",".");
 if(!raw){$("out").textContent="";return;}
 if(!/^\d+(\.\d+)?$/.test(raw)){$("out").textContent="";$("err").textContent="Écris un nombre positif, par exemple 1280 ou 45,90.";return;}
 let[i,d=""]=raw.split(".");const n=parseInt(i,10);if(n>999999999999){$("out").textContent="";$("err").textContent="Le nombre est trop grand (maximum 999 999 999 999).";return;}
 const r90=$("ortho").value==="1990";let s;
 if($("mode").value==="eur"){d=(d+"00").slice(0,2);const c=parseInt(d,10);const e=words(n,r90);
  const unit=n%1e6===0&&n>=1e6?"d'euros":n>1?"euros":"euro";
  s=e+" "+unit;if(raw.split(".")[1]&&raw.split(".")[1].length>2)$("err").textContent="Seuls les deux premiers chiffres après la virgule sont pris en compte (centimes).";
  if(c)s=(n?s+" et ":"")+words(c,r90)+" centime"+(c>1?"s":"");}
 else{s=words(n,r90);if(d){const z=d.match(/^0*/)[0].length;s+=" virgule "+Array(z).fill("zéro").concat(d.slice(z)?[words(parseInt(d.slice(z),10),r90)]:[]).join(" ");}}
 $("out").textContent=s.charAt(0).toUpperCase()+s.slice(1);}
["n","mode","ortho"].forEach(i=>$(i).oninput=up);
$("copy").onclick=()=>{navigator.clipboard.writeText($("out").textContent);$("copy").textContent="Copié !";setTimeout(()=>$("copy").textContent="Copier",1500);};
up();
""",
)

# ---------------------------------------------------------------- CHIFFRES ROMAINS
pages["chiffres-romains"] = tool_page(
    "chiffres-romains",
    "Chiffres romains",
    "Convertisseur de chiffres romains : nombre en chiffres romains et inversement",
    "Convertis un nombre en chiffres romains (de 1 à 3999) ou un nombre romain en chiffres arabes. Avec les règles d'écriture et un tableau des symboles.",
    "Écris dans une case : l'autre se remplit toute seule. Fonctionne de 1 à 3 999.",
    """
<div class="conv two">
  <label>Nombre <input id="ar" inputmode="numeric" placeholder="2027" value="2027"></label>
  <span class="swap" aria-hidden="true">⇄</span>
  <label>Chiffres romains <input id="ro" placeholder="MMXXVII" autocapitalize="characters" spellcheck="false"></label>
</div>
<p class="hint" id="err"></p>
<div class="all romans">""" + "".join(f"<div><b>{r}</b><span>{a}</span></div>" for r, a in (("I", 1), ("V", 5), ("X", 10), ("L", 50), ("C", 100), ("D", 500), ("M", "1 000"))) + """</div>
""",
    """
<h2>Les sept symboles romains</h2>
<p>I = 1, V = 5, X = 10, L = 50, C = 100, D = 500 et M = 1 000. On les additionne de gauche à droite, du plus grand au plus petit : XVI = 10 + 5 + 1 = 16.</p>
<h2>La règle de la soustraction</h2>
<p>Un symbole plus petit placé <strong>avant</strong> un plus grand se soustrait : IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900. On ne répète jamais un symbole plus de trois fois de suite : 4 s'écrit IV et non IIII (sauf sur certaines horloges).</p>
<h2>Où trouve-t-on des chiffres romains ?</h2>
<p>Pour les siècles (le XXIe siècle), les rois et les papes (Louis XIV), les chapitres d'un livre, les cadrans de montre, ou l'année de sortie d'un film dans son générique.</p>
""",
    [
        ("Comment écrit-on 2027 en chiffres romains ?", "MMXXVII : MM (2 000) + XX (20) + VII (7)."),
        ("Pourquoi s'arrêter à 3999 ?", "Avec les symboles classiques, on ne peut pas écrire M plus de trois fois. Pour aller au-delà, les Romains utilisaient une barre au-dessus des lettres."),
    ],
    r"""
const $=id=>document.getElementById(id);
const R=[[1000,"M"],[900,"CM"],[500,"D"],[400,"CD"],[100,"C"],[90,"XC"],[50,"L"],[40,"XL"],[10,"X"],[9,"IX"],[5,"V"],[4,"IV"],[1,"I"]];
const V={I:1,V:5,X:10,L:50,C:100,D:500,M:1000};
function toR(n){let s="";for(const[v,r]of R)while(n>=v){s+=r;n-=v;}return s;}
function fromR(s){let t=0;for(let i=0;i<s.length;i++){const a=V[s[i]],b=V[s[i+1]]||0;t+=a<b?-a:a;}return t;}
$("ar").oninput=()=>{$("err").textContent="";const v=$("ar").value.trim();if(!v){$("ro").value="";return;}
 const n=parseInt(v.replace(/\s/g,""),10);if(!/^\d[\d\s]*$/.test(v)||n<1||n>3999){$("ro").value="";$("err").textContent="Entre un nombre entier entre 1 et 3 999.";return;}$("ro").value=toR(n);};
$("ro").oninput=()=>{$("err").textContent="";const s=$("ro").value.trim().toUpperCase();if(!s){$("ar").value="";return;}
 if(!/^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$/.test(s)){$("ar").value="";$("err").textContent="Ce n'est pas un nombre romain valide (exemple : MMXXVII).";return;}
 $("ar").value=fromR(s);};
$("ar").oninput();
""",
)

# ---------------------------------------------------------------- ROUE
pages["roue-de-la-fortune"] = tool_page(
    "roue-de-la-fortune",
    "Roue de la fortune",
    "Roue de la fortune en ligne : roue aléatoire pour tirer au sort",
    "Crée ta roue de la fortune en ligne avec tes propres choix, fais-la tourner et laisse le hasard décider. Gratuit, idéal pour les jeux, la classe ou les concours.",
    "Écris tes choix, un par ligne, puis fais tourner la roue. Parfait pour décider qui commence, quoi manger ou qui gagne.",
    """
<div class="wheel-wrap">
  <div class="wheel-box"><canvas id="w" width="640" height="640" aria-label="Roue de la fortune"></canvas><span class="wheel-ptr" aria-hidden="true"></span>
    <button class="wheel-btn" id="spin">Tourner</button></div>
  <div class="wheel-side">
    <label>Choix (un par ligne)<textarea id="items" rows="9">Pizza
Sushis
Burger
Tacos
Crêpes
Pâtes</textarea></label>
    <label class="check"><input id="rm" type="checkbox"> Retirer le choix gagnant après chaque tour</label>
  </div>
</div>
<p class="big center" id="res" aria-live="polite"></p>
""",
    """
<h2>Comment utiliser la roue ?</h2>
<p>Écris tes options dans la zone de texte, une par ligne : prénoms, idées de repas, défis, questions… La roue se met à jour aussitôt. Clique sur « Tourner » : elle ralentit puis s'arrête sur un choix au hasard, indiqué par le triangle.</p>
<h2>Idées d'utilisation</h2>
<p>Désigner l'élève qui passe au tableau, choisir un film pour la soirée, faire des défis entre amis ou en stream, choisir le gagnant d'un concours, décider de la corvée de vaisselle…</p>
<h2>Est-ce vraiment le hasard ?</h2>
<p>Oui. L'angle d'arrêt est tiré avec le générateur aléatoire sécurisé de ton navigateur, et chaque part a exactement la même taille : chaque choix a donc la même chance de sortir.</p>
""",
    [
        ("Combien de choix puis-je mettre ?", "Autant que tu veux, mais au-delà de 30 environ les textes deviennent petits."),
        ("Puis-je retirer le gagnant ?", "Oui, coche « Retirer le choix gagnant » : il disparaît de la liste après chaque tour."),
    ],
    r"""
const $=id=>document.getElementById(id),cv=$("w"),ctx=cv.getContext("2d");
const COL=["#1f6b57","#e8743b","#2f8f9d","#f2b33d","#6c5fa7","#d1495b","#4c9a2a","#3b6fb6"];
let rot=0,spinning=false;const items=()=>$("items").value.split("\n").map(s=>s.trim()).filter(Boolean);
function draw(){const L=items(),n=L.length,R=cv.width/2;ctx.clearRect(0,0,cv.width,cv.height);
 if(!n){ctx.fillStyle="#ccc";ctx.beginPath();ctx.arc(R,R,R-4,0,7);ctx.fill();return;}
 const a=2*Math.PI/n;L.forEach((t,i)=>{const s=rot+i*a-Math.PI/2;ctx.beginPath();ctx.moveTo(R,R);ctx.arc(R,R,R-4,s,s+a);ctx.closePath();
  ctx.fillStyle=n>1&&i===n-1&&i%COL.length===0?COL[1]:COL[i%COL.length];ctx.fill();ctx.strokeStyle="#fff";ctx.lineWidth=3;ctx.stroke();
  ctx.save();ctx.translate(R,R);ctx.rotate(s+a/2);ctx.fillStyle="#fff";ctx.textAlign="right";ctx.textBaseline="middle";
  const fs=Math.max(14,Math.min(34,260/n+10));ctx.font=`700 ${fs}px Inter,system-ui,sans-serif`;let txt=t;while(ctx.measureText(txt).width>R-90&&txt.length>2)txt=txt.slice(0,-2)+"…";ctx.fillText(txt,R-28,0);ctx.restore();});}
function rnd(){const a=new Uint32Array(1);crypto.getRandomValues(a);return a[0]/4294967296;}
$("spin").onclick=()=>{const L=items();if(spinning||L.length<2){if(L.length<2)$("res").textContent="Ajoute au moins deux choix.";return;}
 spinning=true;$("res").textContent="";const start=rot,delta=2*Math.PI*(6+rnd()*4)+rnd()*2*Math.PI,dur=4800,t0=performance.now();
 const red=matchMedia("(prefers-reduced-motion: reduce)").matches;
 function step(t){const k=red?1:Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,4);rot=start+delta*e;draw();
  if(k<1)requestAnimationFrame(step);else{spinning=false;const n=L.length,a=2*Math.PI/n,ang=((-rot)%(2*Math.PI)+2*Math.PI)%(2*Math.PI),i=Math.floor(ang/a)%n;
   $("res").textContent="🎉 "+L[i];if($("rm").checked){const all=$("items").value.split("\n");const j=all.findIndex(x=>x.trim()===L[i]);all.splice(j,1);$("items").value=all.join("\n");rot=0;setTimeout(draw,1200);}}}
 requestAnimationFrame(step);};
$("items").oninput=draw;document.fonts&&document.fonts.ready.then(draw);draw();
""",
)

# ---------------------------------------------------------------- PILE OU FACE / DÉS
pages["pile-ou-face"] = tool_page(
    "pile-ou-face",
    "Pile ou face et lancer de dés",
    "Pile ou face en ligne et lancer de dés virtuels",
    "Lance une pièce pour jouer à pile ou face, ou lance jusqu'à 10 dés virtuels (6, 8, 10, 12 ou 20 faces). Hasard équitable, statistiques des lancers.",
    "Une pièce pour trancher en une seconde, et des dés pour tous tes jeux de société ou de rôle.",
    """
<div class="seg" role="tablist"><button class="on" data-p="coin">Pile ou face</button><button data-p="dice">Dés</button></div>
<div id="pcoin" class="center">
  <div class="coin" id="coin"><div class="f pile">PILE</div><div class="f face">FACE</div></div>
  <p class="big" id="cres" aria-live="polite">&nbsp;</p>
  <button class="btn" id="flip">Lancer la pièce</button>
  <p class="hint" id="cstat">Pile : 0 · Face : 0</p>
</div>
<div id="pdice" hidden>
  <div class="row">
    <label>Nombre de dés <select id="dn">""" + "".join(f"<option{' selected' if i == 2 else ''}>{i}</option>" for i in range(1, 11)) + """</select></label>
    <label>Faces <select id="df"><option>4</option><option selected>6</option><option>8</option><option>10</option><option>12</option><option>20</option><option>100</option></select></label>
  </div>
  <div class="dice" id="dice" aria-live="polite"></div>
  <p class="big center" id="dtot"></p>
  <div class="center"><button class="btn" id="roll">Lancer les dés</button></div>
</div>
""",
    """
<h2>Pile ou face : une chance sur deux</h2>
<p>Avec une vraie pièce équilibrée, pile et face ont chacun <strong>50 % de chances</strong> de sortir. Notre pièce virtuelle utilise le générateur de hasard sécurisé de ton navigateur : elle est parfaitement équitable. Même après cinq « pile » de suite, le lancer suivant a toujours une chance sur deux d'être face.</p>
<h2>Des dés pour tous les jeux</h2>
<p>Dés à 6 faces pour les jeux de société classiques, et dés à 4, 8, 10, 12, 20 ou 100 faces pour les jeux de rôle. Tu peux lancer jusqu'à 10 dés à la fois : le total s'affiche automatiquement.</p>
""",
    [
        ("La pièce est-elle vraiment équitable ?", "Oui, chaque lancer est tiré avec crypto.getRandomValues : pile et face ont exactement la même probabilité."),
        ("Puis-je lancer un dé à 20 faces ?", "Oui, choisis 20 dans « Faces ». On peut aussi lancer des dés à 4, 8, 10, 12 et 100 faces."),
    ],
    r"""
const $=id=>document.getElementById(id);const rnd=n=>{const a=new Uint32Array(1);crypto.getRandomValues(a);return a[0]%n;};
document.querySelectorAll(".seg button").forEach(b=>b.onclick=()=>{document.querySelectorAll(".seg button").forEach(x=>x.classList.toggle("on",x===b));$("pcoin").hidden=b.dataset.p!=="coin";$("pdice").hidden=b.dataset.p!=="dice";});
let deg=0,P=0,F=0,busy=false;
$("flip").onclick=()=>{if(busy)return;busy=true;$("cres").innerHTML="&nbsp;";const face=rnd(2)===1;deg+=1800+(((face?180:0)-deg%360)+360)%360;
 $("coin").style.transform=`rotateY(${deg}deg)`;setTimeout(()=>{face?F++:P++;$("cres").textContent=face?"Face !":"Pile !";$("cstat").textContent=`Pile : ${P} · Face : ${F}`;busy=false;},matchMedia("(prefers-reduced-motion: reduce)").matches?0:1100);};
const PIPS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
function die(v,f){if(f===6)return `<div class="die">${Array.from({length:9},(_,i)=>`<i${PIPS[v].includes(i)?' class="on"':""}></i>`).join("")}</div>`;return `<div class="die num"><b>${v}</b><small>d${f}</small></div>`;}
$("roll").onclick=()=>{const n=+$("dn").value,f=+$("df").value,v=Array.from({length:n},()=>rnd(f)+1);
 $("dice").innerHTML=v.map(x=>die(x,f)).join("");$("dice").classList.remove("shake");void $("dice").offsetWidth;$("dice").classList.add("shake");
 $("dtot").textContent=n>1?"Total : "+v.reduce((a,b)=>a+b,0):"";};
""",
)

# ---------------------------------------------------------------- QR CODE
pages["generateur-qr-code"] = tool_page(
    "generateur-qr-code",
    "Générateur de QR code",
    "Générateur de QR code gratuit : lien, texte, Wi-Fi (sans inscription)",
    "Crée un QR code gratuit et illimité pour un lien, un texte ou ton Wi-Fi. Choisis la couleur et télécharge-le en image PNG ou SVG. Sans inscription, sans date d'expiration.",
    "Choisis ce que tu veux partager : ton QR code se crée en direct. Il n'expire jamais et ne passe par aucun serveur.",
    """
<div class="seg" role="tablist"><button class="on" data-t="url">Lien</button><button data-t="txt">Texte</button><button data-t="wifi">Wi-Fi</button></div>
<div class="qr-wrap">
  <div class="qr-form">
    <div data-f="url"><label>Adresse du lien <input id="url" type="url" value="https://" spellcheck="false"></label></div>
    <div data-f="txt" hidden><label>Texte <textarea id="txt" rows="4" placeholder="Ton texte…"></textarea></label></div>
    <div data-f="wifi" hidden>
      <label>Nom du réseau (SSID) <input id="ssid" spellcheck="false"></label>
      <label>Mot de passe Wi-Fi <input id="wpw" spellcheck="false" autocomplete="off"></label>
      <label>Sécurité <select id="wsec"><option value="WPA">WPA / WPA2 / WPA3</option><option value="WEP">WEP</option><option value="nopass">Aucune</option></select></label>
    </div>
    <div class="row">
      <label>Couleur <input id="col" type="color" value="#111111"></label>
      <label>Fond <input id="bg" type="color" value="#ffffff"></label>
    </div>
  </div>
  <div class="qr-out"><div id="qr" class="qr"></div>
    <div class="btns center"><button class="btn small" id="png">Télécharger PNG</button><button class="btn small ghost" id="svg">Télécharger SVG</button></div></div>
</div>
<p class="hint" id="err"></p>
""",
    """
<h2>Un QR code gratuit et sans limite</h2>
<p>Beaucoup de sites proposent des QR codes « gratuits » qui cessent de fonctionner au bout de quelques semaines, sauf si tu prends un abonnement. Ici, le QR code contient directement ton lien ou ton texte : il <strong>fonctionnera pour toujours</strong>, sans compte ni abonnement.</p>
<h2>Le QR code Wi-Fi</h2>
<p>Avec l'onglet Wi-Fi, tes invités se connectent en scannant le code avec l'appareil photo de leur téléphone, sans taper le mot de passe. Imprime-le et pose-le dans l'entrée ou sur le frigo.</p>
<h2>Conseils pour un QR code qui scanne bien</h2>
<p>Garde un <strong>fort contraste</strong> : code foncé sur fond clair. Imprime-le en au moins 2 cm de côté, et laisse une marge blanche autour. Teste-le toujours avec ton téléphone avant de l'imprimer en grand nombre.</p>
""",
    [
        ("Le QR code expire-t-il ?", "Non. Il contient directement ton information, il ne dépend d'aucun service en ligne et fonctionnera toujours."),
        ("Puis-je l'utiliser pour mon commerce ?", "Oui, les QR codes créés ici sont libres d'utilisation, y compris pour un usage commercial."),
    ],
    r"""
const $=id=>document.getElementById(id);qrcode.stringToBytes=qrcode.stringToBytesFuncs["UTF-8"];let type="url",last=null;
document.querySelectorAll(".seg button").forEach(b=>b.onclick=()=>{document.querySelectorAll(".seg button").forEach(x=>x.classList.toggle("on",x===b));type=b.dataset.t;document.querySelectorAll("[data-f]").forEach(d=>d.hidden=d.dataset.f!==type);up();});
const we=s=>s.replace(/([\\;,:"])/g,"\\$1");
function data(){if(type==="url")return $("url").value.trim();if(type==="txt")return $("txt").value;
 if(!$("ssid").value)return "";return `WIFI:T:${$("wsec").value};S:${we($("ssid").value)};${$("wsec").value==="nopass"?"":"P:"+we($("wpw").value)+";"};`;}
function up(){$("err").textContent="";const d=data();if(!d||d==="https://"){$("qr").innerHTML='<p class="hint">Ton QR code apparaîtra ici.</p>';last=null;return;}
 try{const q=qrcode(0,"M");q.addData(d);q.make();last=q;}catch(e){$("err").textContent="Le texte est trop long pour un QR code.";last=null;return;}
 const n=last.getModuleCount(),m=4,S=n+2*m;let p="";for(let r=0;r<n;r++)for(let c=0;c<n;c++)if(last.isDark(r,c))p+=`M${c+m} ${r+m}h1v1h-1z`;
 $("qr").innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${S} ${S}" shape-rendering="crispEdges"><rect width="${S}" height="${S}" fill="${$("bg").value}"/><path d="${p}" fill="${$("col").value}"/></svg>`;}
["url","txt","ssid","wpw","wsec","col","bg"].forEach(i=>$(i).oninput=up);
function dl(href,name){const a=document.createElement("a");a.href=href;a.download=name;document.body.appendChild(a);a.click();a.remove();}
$("svg").onclick=()=>{const s=$("qr").querySelector("svg");if(!s)return;dl(URL.createObjectURL(new Blob([s.outerHTML],{type:"image/svg+xml"})),"qr-code.svg");};
$("png").onclick=()=>{const s=$("qr").querySelector("svg");if(!s)return;const img=new Image(),c=document.createElement("canvas");c.width=c.height=1024;
 img.onload=()=>{c.getContext("2d").drawImage(img,0,0,1024,1024);dl(c.toDataURL("image/png"),"qr-code.png");};img.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(s.outerHTML);};
$("url").value="https://example.com";up();
""",
    head_extra='<script src="qrcode.js"></script>',
)
