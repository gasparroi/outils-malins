from core import *

# ---------------------------------------------------------------- ROUE (3 modes)
pages["roue-de-la-fortune"] = tool_page(
    "roue-de-la-fortune",
    "Roue de la fortune",
    "Roue de la fortune en ligne : classique, élimination et roues liées",
    "Roue de la fortune gratuite avec 3 modes : classique, « Il n'en restera qu'un » (élimination jusqu'au dernier) et roues liées (une marque, puis ses modèles…). Modifiable et sauvegardée.",
    "Trois façons de laisser le hasard décider : la roue classique, l'élimination jusqu'au dernier survivant, et les roues liées qui s'enchaînent.",
    """
<div class="seg" id="modes" role="tablist">
  <button class="on" data-m="classic">🎯 Classique</button>
  <button data-m="elim">💀 Il n'en restera qu'un</button>
  <button data-m="chain">🔗 Roues liées</button>
</div>
<p class="hint mode-help" id="help"></p>
<div class="wheel-wrap">
  <div class="wheel-col">
    <div class="wheel-box"><canvas id="w" width="640" height="640" aria-label="Roue"></canvas><canvas id="fx" width="640" height="640" aria-hidden="true"></canvas><span class="wheel-ptr" aria-hidden="true"></span>
      <button class="wheel-btn" id="spin">Tourner</button></div>
    <div class="chain-path" id="path" hidden></div>
    <p class="big center" id="res" aria-live="polite"></p>
    <div class="btns center"><button class="chip" id="fs" type="button">⛶ Plein écran</button></div>
  </div>
  <div class="wheel-side">
    <div data-p="list">
      <label>Choix (un par ligne)<textarea id="items" rows="9"></textarea></label>
      <div class="btns"><button class="chip" id="shuffle" type="button">🔀 Mélanger</button><button class="chip" id="clear" type="button">Vider</button></div>
    </div>
    <div data-p="elim" hidden>
      <p class="elim-left" id="left"></p>
      <ol class="elim-list" id="out"></ol>
      <button class="btn small ghost" id="restart" type="button">↺ Recommencer</button>
    </div>
    <div data-p="chain" hidden>
      <label>Partir d'un modèle
        <select id="preset"><option value="">Choisir…</option><option value="voitures">🚗 Voitures : marque, puis modèle</option><option value="repas">🍔 Repas : type, puis plat</option><option value="soiree">🎉 Soirée : activité, puis détail</option><option value="vide">Roue vide</option></select>
      </label>
      <label>Roue à modifier <select id="wsel"></select></label>
      <label>Nom de cette roue <input id="wname" maxlength="40"></label>
      <ul class="rows" id="rows"></ul>
      <div class="btns"><button class="btn small ghost" id="addrow" type="button">+ Ajouter un choix</button><button class="chip" id="back" type="button">↺ Revenir à la première roue</button></div>
      <p class="hint">Appuie sur « + roue liée » à côté d'un choix pour créer la roue qui s'ouvrira quand il sortira.</p>
      <div class="saves">
        <h3>💾 Mes roues sauvegardées</h3>
        <div class="save-row"><input id="sname" maxlength="40" placeholder="Nom (ex. : Voitures entre potes)" aria-label="Nom de la sauvegarde"><button class="btn small" id="ssave" type="button">Sauvegarder</button></div>
        <ul class="slist" id="slist"></ul>
        <div class="btns"><button class="chip" id="sshare" type="button">🔗 Partager à mes amis</button><button class="chip" id="sexp" type="button">⬇ Exporter</button><button class="chip" id="simpb" type="button">⬆ Importer</button><input type="file" id="simp" accept=".json,application/json" hidden></div>
        <p class="hint" id="smsg" aria-live="polite"></p>
      </div>
    </div>
  </div>
</div>
""",
    """
<h2>Les 3 modes de la roue</h2>
<p><strong>Classique</strong> : écris tes choix, fais tourner, la roue s'arrête sur un résultat au hasard. Parfait pour choisir un film, un resto ou qui commence.</p>
<p><strong>Il n'en restera qu'un</strong> : à chaque tour, le choix tiré est <strong>éliminé</strong> et la roue se reforme sans lui. On continue jusqu'au dernier survivant. Idéal pour désigner qui fait la vaisselle, faire un classement ou un jeu entre amis.</p>
<p><strong>Roues liées</strong> : chaque choix peut ouvrir une autre roue. La roue des marques tombe sur Honda ? La roue des modèles Honda apparaît, et ainsi de suite. Le chemin complet s'affiche : Marques → Honda → Civic.</p>
<h2>Créer ses propres roues liées</h2>
<p>Dans le mode Roues liées, choisis un modèle (voitures, repas, soirée) ou pars d'une roue vide. Modifie les choix directement, puis appuie sur « + roue liée » à côté d'un choix pour créer sa roue. Tu peux imbriquer autant de niveaux que tu veux. Tes roues en cours sont enregistrées automatiquement dans ton navigateur.</p>
<h2>Sauvegarder et partager ses roues</h2>
<p>Donne un nom à tes roues et appuie sur <strong>Sauvegarder</strong> : tu peux garder autant de jeux de roues que tu veux (voitures, repas, gages…) et les rouvrir en un clic. Le bouton <strong>Partager à mes amis</strong> crée un lien qui contient toutes tes roues : tes amis l'ouvrent et retrouvent exactement les mêmes. Tu peux aussi <strong>exporter</strong> un fichier pour les garder sur un autre appareil, puis l'<strong>importer</strong>.</p>
<h2>Un hasard équitable</h2>
<p>L'angle d'arrêt est tiré avec le générateur aléatoire sécurisé de ton navigateur, et toutes les parts ont la même taille : chaque choix a exactement la même chance de sortir.</p>
""",
    [
        ("Comment marche le mode « Il n'en restera qu'un » ?", "À chaque tour, le choix sur lequel la roue s'arrête est éliminé. La roue se redessine sans lui, et le dernier choix restant est le survivant."),
        ("Comment créer des roues liées ?", "Passe en mode Roues liées, puis appuie sur « + roue liée » à côté d'un choix : une nouvelle roue est créée pour ce choix, et tu peux la remplir."),
        ("Mes roues sont-elles sauvegardées ?", "Oui. Les roues en cours sont gardées automatiquement dans ton navigateur, et tu peux en sauvegarder plusieurs sous un nom pour les rouvrir plus tard. Rien n'est envoyé sur un serveur."),
        ("Comment partager mes roues liées avec mes amis ?", "Appuie sur « Partager à mes amis » : un lien est copié (ou le menu de partage s'ouvre sur téléphone). Toutes tes roues sont contenues dans le lien, tes amis n'ont rien à installer."),
        ("Puis-je l'afficher en grand ?", "Oui, avec le bouton « Plein écran », pratique pour une soirée ou en classe."),
    ],
    r"""
{
const $=id=>document.getElementById(id),cv=$("w"),ctx=cv.getContext("2d"),fx=$("fx"),fctx=fx.getContext("2d");
const COL=["#1f6b57","#e8743b","#2f8f9d","#f2b33d","#6c5fa7","#d1495b","#4c9a2a","#3b6fb6"];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const store={get(k,d){try{const v=localStorage.getItem(k);return v?JSON.parse(v):d;}catch(e){return d;}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}};
const reduced=matchMedia("(prefers-reduced-motion: reduce)").matches;
function tree(rootName,map){const d={root:"r",wheels:{r:{name:rootName,items:[]}}};let n=0;
 for(const[k,vals]of Object.entries(map)){const id="w"+(n++);d.wheels.r.items.push({t:k,l:id});d.wheels[id]={name:k,items:vals.map(t=>({t}))};}return d;}
const PRESETS={
 voitures:()=>tree("Marques",{"Honda":["Civic","Jazz","CR-V","HR-V","ZR-V"],"Toyota":["Yaris","Corolla","C-HR","RAV4","Aygo X"],"Peugeot":["208","308","2008","3008","5008"],"Renault":["Clio","Mégane","Captur","Austral","Twingo"],"BMW":["Série 1","Série 3","X1","X3","i4"],"Tesla":["Model 3","Model Y","Model S","Model X"]}),
 repas:()=>tree("Type de repas",{"Fast-food":["McDo","Burger King","KFC","Five Guys","Quick"],"Italien":["Pizza","Pâtes carbo","Lasagnes","Risotto"],"Asiatique":["Sushis","Ramen","Pad thaï","Bo bun"],"Fait maison":["Croque-monsieur","Omelette","Crêpes","Raclette"]}),
 soiree:()=>tree("Activité",{"Film":["Action","Comédie","Horreur","Animation"],"Jeu vidéo":["Mario Kart","Fortnite","EA FC","Minecraft"],"Jeu de société":["Uno","Loup-garou","Monopoly","Time's Up"],"Sortie":["Bowling","Cinéma","Laser game","Escape game"]}),
 vide:()=>({root:"r",wheels:{r:{name:"Ma roue",items:[{t:""},{t:""}]}}})
};
const HELP={classic:"Écris tes choix, puis fais tourner la roue.",elim:"À chaque tour, le choix tiré est éliminé. Le dernier qui reste a gagné… ou perdu !",chain:"Chaque choix peut ouvrir une autre roue : la marque, puis le modèle, et ainsi de suite."};
let mode="classic",rot=0,spinning=false,gen=0;
let list=store.get("roue.list",["Léo","Inès","Nathan","Sarah","Yanis","Camille"]);
let chain=store.get("roue.chain",null);if(!chain||!chain.wheels||!chain.wheels[chain.root])chain=PRESETS.voitures();
let work=[],out=[],cur=chain.root,path=[],done=false,wsel=chain.root;
const save=()=>{store.set("roue.list",list);store.set("roue.chain",chain);};
const W=()=>chain.wheels[cur];
function labels(){if(mode==="classic")return list;if(mode==="elim")return work;return W().items.map(i=>(i.t||"…")+(i.l&&chain.wheels[i.l]?" ▸":""));}
function draw(){const L=labels(),n=L.length,R=cv.width/2;ctx.clearRect(0,0,cv.width,cv.height);
 if(!n){ctx.fillStyle="#d9d6cf";ctx.beginPath();ctx.arc(R,R,R-4,0,7);ctx.fill();ctx.fillStyle="#5a6662";ctx.font="700 30px Inter,system-ui,sans-serif";ctx.textAlign="center";ctx.fillText("Ajoute des choix",R,R+140);return;}
 const a=2*Math.PI/n;L.forEach((t,i)=>{const s=rot+i*a-Math.PI/2;ctx.beginPath();ctx.moveTo(R,R);ctx.arc(R,R,R-4,s,s+a);ctx.closePath();
  ctx.fillStyle=n>1&&i===n-1&&i%COL.length===0?COL[1]:COL[i%COL.length];ctx.fill();ctx.strokeStyle="#fff";ctx.lineWidth=n>40?1:3;ctx.stroke();
  ctx.save();ctx.translate(R,R);ctx.rotate(s+a/2);ctx.fillStyle="#fff";ctx.textAlign="right";ctx.textBaseline="middle";
  const fs=Math.max(12,Math.min(34,260/n+10));ctx.font=`700 ${fs}px Inter,system-ui,sans-serif`;let txt=t;while(ctx.measureText(txt).width>R-90&&txt.length>2)txt=txt.slice(0,-2)+"…";ctx.fillText(txt,R-28,0);ctx.restore();});}
function rnd(){const a=new Uint32Array(1);crypto.getRandomValues(a);return a[0]/4294967296;}
function confetti(){if(reduced)return;const P=Array.from({length:110},()=>({x:320,y:320,vx:(rnd()-.5)*22,vy:-rnd()*20-6,r:6+rnd()*8,c:COL[Math.floor(rnd()*COL.length)],a:rnd()*6}));const t0=performance.now();
 (function f(t){const k=(t-t0)/1600;fctx.clearRect(0,0,640,640);if(k>=1)return;P.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=.7;p.a+=.2;fctx.save();fctx.globalAlpha=1-k;fctx.translate(p.x,p.y);fctx.rotate(p.a);fctx.fillStyle=p.c;fctx.fillRect(-p.r/2,-p.r/4,p.r,p.r/2);fctx.restore();});requestAnimationFrame(f);})(t0);}
function pop(){if(!reduced&&cv.animate)cv.animate([{transform:"scale(.55) rotate(-120deg)",opacity:0},{transform:"none",opacity:1}],{duration:500,easing:"cubic-bezier(.2,.8,.2,1)"});}
const setRes=h=>{$("res").innerHTML=h;};
function spin(){if(spinning)return;
 if(mode==="chain"&&done){cur=chain.root;path=[];done=false;rot=0;draw();renderPath();}
 if(mode==="elim"&&work.length===1){resetElim();draw();}
 const L=labels();
 if(mode==="chain"&&L.length===1){land(0);return;}
 if(L.length<2){setRes(mode==="chain"?"Ajoute au moins deux choix dans cette roue.":"Ajoute au moins deux choix.");return;}
 spinning=true;setRes("");const g=gen,start=rot,delta=2*Math.PI*(6+rnd()*4)+rnd()*2*Math.PI,dur=reduced?0:4600,t0=performance.now();
 (function step(t){if(g!==gen)return;const k=dur?Math.min(1,(t-t0)/dur):1,e=1-Math.pow(1-k,4);rot=start+delta*e;draw();
  if(k<1){requestAnimationFrame(step);return;}
  const n=L.length,a=2*Math.PI/n,ang=((-rot)%(2*Math.PI)+2*Math.PI)%(2*Math.PI);land(Math.floor(ang/a)%n);})(t0);}
function land(i){
 if(mode==="classic"){spinning=false;setRes("🎉 "+esc(list[i]));confetti();return;}
 if(mode==="elim"){const name=work[i];setRes("💀 "+esc(name)+" est éliminé !");out.push(name);renderElim();
  const g=gen;setTimeout(()=>{if(g!==gen)return;work.splice(i,1);rot=0;draw();pop();spinning=false;
   if(work.length===1){setRes("🏆 "+esc(work[0])+" est le dernier survivant !");confetti();}else setRes(`Encore ${work.length} en jeu : tourne !`);renderElim();},1100);return;}
 const it=W().items[i];path.push(it.t||"…");renderPath();
 const next=it.l&&chain.wheels[it.l];
 if(next&&next.items.length){spinning=true;setRes(esc(it.t)+" ! On passe à la roue « "+esc(next.name)+" »…");
  const g=gen;setTimeout(()=>{if(g!==gen)return;cur=it.l;rot=0;draw();pop();renderPath();setRes("Tourne la roue « "+esc(next.name)+" »");spinning=false;},1200);}
 else{done=true;spinning=false;setRes("🎉 "+path.map(esc).join(" › "));confetti();renderPath();}}
function renderPath(){const el=$("path");el.hidden=mode!=="chain";if(el.hidden)return;
 const chips=[`<span class="root">${esc(chain.wheels[chain.root].name)}</span>`].concat(path.map(p=>`<span>${esc(p)}</span>`));if(!done)chips.push(`<span class="q">?</span>`);
 el.innerHTML=chips.join('<i aria-hidden="true">→</i>');}
function resetElim(){work=list.filter(s=>s.trim());out=[];renderElim();}
function renderElim(){$("left").textContent=work.length>1?`${work.length} encore en jeu`:work.length===1?"Partie terminée":"Ajoute au moins deux choix dans la liste.";
 $("out").innerHTML=out.map(x=>`<li>${esc(x)}</li>`).join("");}
function reachable(){const seen=[],q=[[chain.root,0]];const vis=new Set();while(q.length){const[id,d]=q.shift();if(vis.has(id)||!chain.wheels[id])continue;vis.add(id);seen.push([id,d]);chain.wheels[id].items.forEach(it=>{if(it.l)q.push([it.l,d+1]);});}return seen;}
function order(){const res=[],vis=new Set();(function go(id,d){if(vis.has(id)||!chain.wheels[id])return;vis.add(id);res.push([id,d]);chain.wheels[id].items.forEach(it=>it.l&&go(it.l,d+1));})(chain.root,0);return res;}
function gc(){const keep=new Set(reachable().map(x=>x[0]));for(const id of Object.keys(chain.wheels))if(!keep.has(id))delete chain.wheels[id];
 for(const w of Object.values(chain.wheels))w.items.forEach(it=>{if(it.l&&!chain.wheels[it.l])delete it.l;});if(!chain.wheels[wsel])wsel=chain.root;if(!chain.wheels[cur]){cur=chain.root;path=[];done=false;}}
function renderEditor(){renderSel();
 const w=chain.wheels[wsel];$("wname").value=w.name;
 $("rows").innerHTML=w.items.map((it,i)=>{const c=it.l&&chain.wheels[it.l];return `<li><input data-i="${i}" value="${esc(it.t)}" placeholder="Choix ${i+1}" aria-label="Choix ${i+1}"><button class="lk${c?" on":""}" data-i="${i}" type="button">${c?"→ "+esc(c.name)+" ("+c.items.length+")":"+ roue liée"}</button><button class="del" data-i="${i}" type="button" aria-label="Supprimer">✕</button></li>`;}).join("");}
function changed(){save();if(mode==="chain"){if(!chain.wheels[cur])cur=chain.root;draw();}}
$("rows").addEventListener("input",e=>{const i=e.target.dataset.i;if(e.target.tagName!=="INPUT")return;chain.wheels[wsel].items[i].t=e.target.value;changed();});
$("rows").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const w=chain.wheels[wsel],i=+b.dataset.i,it=w.items[i];
 if(b.classList.contains("del")){w.items.splice(i,1);gc();cur=chain.root;path=[];done=false;rot=0;renderPath();renderEditor();changed();return;}
 if(!it.l||!chain.wheels[it.l]){const id="w"+Date.now().toString(36)+Math.floor(rnd()*1e4);chain.wheels[id]={name:it.t||"Nouvelle roue",items:[{t:""},{t:""}]};it.l=id;}
 wsel=it.l;renderEditor();changed();const f=$("rows").querySelector("input");f&&f.focus();});
$("addrow").onclick=()=>{chain.wheels[wsel].items.push({t:""});renderEditor();changed();const ins=$("rows").querySelectorAll("input");ins[ins.length-1].focus();};
function renderSel(){const o=order();$("wsel").innerHTML=o.map(([id,d])=>`<option value="${id}">${"\u2003".repeat(d)}${d?"↳ ":""}${esc(chain.wheels[id].name||"Sans nom")}</option>`).join("");$("wsel").value=wsel;}
$("wname").oninput=()=>{chain.wheels[wsel].name=$("wname").value;changed();renderPath();renderSel();};
$("wsel").onchange=()=>{wsel=$("wsel").value;renderEditor();};
$("preset").onchange=()=>{const p=$("preset").value;if(!p)return;chain=PRESETS[p]();cur=wsel=chain.root;path=[];done=false;rot=0;$("preset").value="";save();renderEditor();renderPath();setRes("");draw();pop();};
$("back").onclick=()=>{cur=chain.root;path=[];done=false;rot=0;renderPath();setRes("");draw();pop();};
$("items").value=list.join("\n");
$("items").oninput=()=>{list=$("items").value.split("\n").map(s=>s.trim()).filter(Boolean);save();if(mode==="elim")resetElim();draw();};
$("shuffle").onclick=()=>{for(let i=list.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[list[i],list[j]]=[list[j],list[i]];}$("items").value=list.join("\n");save();if(mode==="elim")resetElim();draw();};
$("clear").onclick=()=>{list=[];$("items").value="";save();if(mode==="elim")resetElim();draw();$("items").focus();};
$("restart").onclick=()=>{resetElim();rot=0;setRes("");draw();pop();};
const HASH={classic:"",elim:"elimination",chain:"roues-liees"};
function setMode(m,push){gen++;spinning=false;mode=m;document.querySelectorAll("#modes button").forEach(b=>b.classList.toggle("on",b.dataset.m===m));
 document.querySelectorAll(".wheel-side [data-p]").forEach(p=>p.hidden=!(p.dataset.p===m||(p.dataset.p==="list"&&m!=="chain")));
 $("help").textContent=HELP[m];rot=0;setRes("");if(m==="elim")resetElim();if(m==="chain"){cur=chain.root;path=[];done=false;renderEditor();}renderPath();draw();
 if(push!==false){try{history.replaceState(null,"",HASH[m]?"#"+HASH[m]:location.pathname+location.search);}catch(e){}}}
document.querySelectorAll("#modes button").forEach(b=>b.onclick=()=>setMode(b.dataset.m));
$("spin").onclick=spin;
document.addEventListener("keydown",e=>{if((e.code==="Space"||e.key==="Enter")&&!/INPUT|TEXTAREA|SELECT|BUTTON/.test(document.activeElement.tagName)){e.preventDefault();spin();}});
$("fs").onclick=()=>{const t=document.querySelector(".tool");if(document.fullscreenElement)document.exitFullscreen();else if(t.requestFullscreen)t.requestFullscreen().catch(()=>{});};

// ---- sauvegardes ----
let saves=store.get("roue.saves",[]);if(!Array.isArray(saves))saves=[];
const smsg=t=>{$("smsg").textContent=t;};
const clone=o=>JSON.parse(JSON.stringify(o));
function clean(c){if(c&&c.chain)c=c.chain;if(!c||typeof c!=="object"||!c.wheels||typeof c.wheels!=="object")return null;
 const w={};Object.keys(c.wheels).slice(0,300).forEach(id=>{const x=c.wheels[id];if(!x||!Array.isArray(x.items))return;
  w[String(id).slice(0,40)]={name:String(x.name||"").slice(0,40),items:x.items.slice(0,200).map(it=>{const o={t:String(it&&it.t!=null?it.t:"").slice(0,80)};if(it&&typeof it.l==="string")o.l=it.l.slice(0,40);return o;})};});
 const root=String(c.root||"").slice(0,40);if(!w[root])return null;
 Object.values(w).forEach(x=>x.items.forEach(it=>{if(it.l&&!w[it.l])delete it.l;}));return{root,wheels:w};}
function loadChain(c){gen++;spinning=false;chain=clone(c);cur=wsel=chain.root;path=[];done=false;rot=0;save();if(mode!=="chain")setMode("chain");renderEditor();renderPath();setRes("");draw();pop();}
const nWheels=c=>Object.keys(c.wheels).length;
const fmtD=d=>new Date(d).toLocaleDateString("fr-FR",{day:"numeric",month:"short"});
function renderSaves(){$("slist").innerHTML=saves.length?saves.map((x,i)=>`<li><button class="sopen" data-i="${i}" type="button"><b>${esc(x.n)}</b><small>${nWheels(x.c)} roue${nWheels(x.c)>1?"s":""} · ${fmtD(x.d)}</small></button><button class="del" data-i="${i}" type="button" aria-label="Supprimer ${esc(x.n)}">✕</button></li>`).join(""):`<li class="empty">Aucune sauvegarde pour l'instant.</li>`;}
function putSave(n,c){const i=saves.findIndex(x=>x.n===n);const e={n,d:Date.now(),c:clone(c)};if(i>=0)saves.splice(i,1);saves.unshift(e);saves=saves.slice(0,40);store.set("roue.saves",saves);renderSaves();}
$("ssave").onclick=()=>{const n=($("sname").value.trim()||chain.wheels[chain.root].name||"Mes roues").slice(0,40);const ex=saves.some(x=>x.n===n);putSave(n,chain);$("sname").value="";smsg(ex?`« ${n} » mise à jour ✓`:`« ${n} » sauvegardée ✓`);};
$("sname").onkeydown=e=>{if(e.key==="Enter")$("ssave").click();};
$("slist").onclick=e=>{const b=e.target.closest("button");if(!b)return;const x=saves[+b.dataset.i];if(!x)return;
 if(b.classList.contains("del")){if(confirm(`Supprimer la sauvegarde « ${x.n} » ?`)){saves.splice(+b.dataset.i,1);store.set("roue.saves",saves);renderSaves();smsg("Sauvegarde supprimée.");}return;}
 const c=clean(x.c);if(!c){smsg("Cette sauvegarde est abîmée.");return;}loadChain(c);$("sname").value=x.n;smsg(`« ${x.n} » ouverte : à toi de jouer !`);};
const b64=u=>{let s="";for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode.apply(null,u.subarray(i,i+8192));return btoa(s).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"");};
const unb64=t=>{const s=atob(t.replace(/-/g,"+").replace(/_/g,"/"));return Uint8Array.from(s,ch=>ch.charCodeAt(0));};
async function enc(o){const u=new TextEncoder().encode(JSON.stringify(o));
 if(window.CompressionStream){try{const b=await new Response(new Blob([u]).stream().pipeThrough(new CompressionStream("deflate-raw"))).arrayBuffer();return"z"+b64(new Uint8Array(b));}catch(e){}}return"j"+b64(u);}
async function dec(t){let u=unb64(t.slice(1));if(t[0]==="z")u=new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream("deflate-raw"))).arrayBuffer());return JSON.parse(new TextDecoder().decode(u));}
$("sshare").onclick=async()=>{const name=chain.wheels[chain.root].name||"Roues";const url=location.origin+location.pathname+"#roues-liees&r="+await enc(chain);
 if(navigator.share&&matchMedia("(pointer:coarse)").matches){try{await navigator.share({title:"Roues liées : "+name,text:"Fais tourner mes roues « "+name+" » 🎡",url});return;}catch(e){if(e.name==="AbortError")return;}}
 try{await navigator.clipboard.writeText(url);smsg("Lien copié ! Colle-le dans ta conversation avec tes amis.");}catch(e){prompt("Copie ce lien et envoie-le :",url);}};
$("sexp").onclick=()=>{const name=chain.wheels[chain.root].name||"roues";const a=document.createElement("a");
 a.href=URL.createObjectURL(new Blob([JSON.stringify({app:"roue-outils-malins",v:1,chain},null,1)],{type:"application/json"}));
 a.download="roues-"+name.toLowerCase().normalize("NFD").replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")+".json";document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),2000);smsg("Fichier téléchargé.");};
$("simpb").onclick=()=>$("simp").click();
$("simp").onchange=async()=>{const f=$("simp").files[0];$("simp").value="";if(!f)return;
 try{const c=clean(JSON.parse(await f.text()));if(!c)throw 0;backup();loadChain(c);smsg("Roues importées ✓ Pense à les sauvegarder.");}catch(e){smsg("Ce fichier n'est pas une sauvegarde de roues.");}};
function backup(){const s=JSON.stringify(chain);if(saves.some(x=>JSON.stringify(x.c)===s)||Object.values(PRESETS).some(f=>JSON.stringify(f())===s))return;putSave("Mes roues d'avant · "+fmtD(Date.now())+" "+new Date().toLocaleTimeString("fr-FR",{hour:"2-digit",minute:"2-digit"}),chain);}
async function fromLink(){const m=location.hash.match(/[#&]r=([\w-]+)/);if(!m)return;
 try{const c=clean(await dec(m[1]));if(!c)throw 0;backup();loadChain(c);smsg("Roues partagées chargées 🎉 Sauvegarde-les pour les garder.");setRes("Tourne la roue « "+esc(c.wheels[c.root].name)+" »");}
 catch(e){smsg("Ce lien de partage est incomplet ou abîmé.");}
 try{history.replaceState(null,"","#roues-liees");}catch(e){}}
renderSaves();
const fromHash=()=>{const h=location.hash.slice(1).split("&")[0];return h==="elimination"?"elim":h==="roues-liees"?"chain":"classic";};
addEventListener("hashchange",()=>{setMode(fromHash(),false);fromLink();});
setMode(fromHash(),false);fromLink();document.fonts&&document.fonts.ready.then(draw);
window.__roue={get rot(){return rot;},set rot(v){rot=v;},draw,land,setMode,state:()=>({mode,work,out,cur,path,done,chain})};
}
""",
)
