from core import *

# ---------------------------------------------------------------- PSEUDO
pages["generateur-pseudo"] = tool_page(
    "generateur-pseudo",
    "Générateur de pseudo",
    "Générateur de pseudo gratuit : idées de pseudos gaming, stylés et mignons",
    "Trouve un pseudo original en un clic : pseudos gaming, stylés ou mignons pour Fortnite, Minecraft, TikTok, Instagram ou Discord. Gratuit et illimité.",
    "Choisis un style, clique, et repars avec dix idées de pseudos uniques. Clique sur un pseudo pour le copier.",
    """
<div class="row">
  <label>Style
    <select id="style">
      <option value="gaming">Gaming</option>
      <option value="stylé">Stylé</option>
      <option value="mignon">Mignon</option>
      <option value="drôle">Drôle</option>
    </select>
  </label>
  <label>Mot à inclure (facultatif)
    <input id="word" type="text" maxlength="14" placeholder="ex. Léo">
  </label>
  <label class="check"><input id="nums" type="checkbox"> Ajouter des chiffres</label>
</div>
<button class="btn" id="gen">Générer des pseudos</button>
<ul class="results" id="out"></ul>
<p class="hint" id="copied"></p>
""",
    """
<h2>Comment choisir un bon pseudo ?</h2>
<p>Un bon pseudo est <strong>court</strong>, <strong>facile à retenir</strong> et <strong>facile à écrire</strong>. Vise entre 6 et 14 caractères : au-delà, tes amis auront du mal à te retrouver dans un jeu ou sur un réseau social.</p>
<p>Évite les suites de chiffres trop longues et les caractères spéciaux difficiles à taper. Si le pseudo que tu veux est déjà pris, ajoute un petit mot (« Le », « Mr », « TV ») ou deux chiffres qui ont un sens pour toi.</p>
<h2>Un pseudo pour chaque plateforme</h2>
<p>Sur <strong>Fortnite, Valorant ou Call of Duty</strong>, les pseudos courts et percutants sont les plus marquants. Sur <strong>TikTok et Instagram</strong>, un pseudo qui reprend ton prénom ou ta passion aide les gens à te trouver. Sur <strong>Discord</strong>, tout est permis !</p>
<p>Pense aussi à ta sécurité : n'utilise pas ton nom de famille, ta date de naissance ou ta ville dans ton pseudo.</p>
""",
    [
        ("Le générateur de pseudo est-il gratuit ?", "Oui, il est entièrement gratuit et illimité. Tu peux générer autant de pseudos que tu veux, sans inscription."),
        ("Les pseudos générés sont-ils libres ?", "Les pseudos sont créés au hasard, mais ils peuvent déjà être utilisés sur certaines plateformes. Vérifie sur le jeu ou le réseau social avant de l'adopter."),
        ("Comment rendre mon pseudo unique ?", "Ajoute ton prénom ou un mot qui te représente dans le champ « Mot à inclure », ou coche l'option chiffres."),
    ],
    r"""
const W={
 gaming:{a:["Shadow","Dark","Ghost","Toxic","Neo","Cyber","Frost","Blaze","Storm","Venom","Night","Iron","Silent","Turbo","Rapid","Crazy","Hyper","Nova","Rogue","Alpha","Omega","Zero","Pixel","Glitch"],b:["Sniper","Wolf","Hunter","Killer","Ninja","Dragon","Reaper","Viper","Phoenix","Knight","Raptor","Slayer","Falcon","Titan","Rider","Spectre","Tiger","Beast","Gamer","Striker"]},
 "stylé":{a:["Lune","Velvet","Noir","Silver","Golden","Midnight","Mystic","Royal","Solar","Urban","Wild","Crystal","Lunar","Echo","Smooth","Sky","Moon","Saint"],b:["Soul","Vibes","Dream","Wave","Shadow","Rose","Club","Flow","Line","Mood","Star","Muse","Aura","Zone","Light","Chill"]},
 mignon:{a:["Petit","Mini","Doux","Sweet","Bubble","Cookie","Honey","Cloud","Sunny","Lili","Peach","Candy","Pinky","Fluffy","Cherry","Coco"],b:["Panda","Chaton","Lapin","Nuage","Bisou","Mochi","Bunny","Kitty","Poussin","Licorne","Câlin","Muffin","Koala","Bonbon","Fraise","Pompon"]},
 "drôle":{a:["Captain","Monsieur","Tonton","Sir","Professeur","Docteur","Mamie","Papy","Agent","Baron","Chef","Roi"],b:["Croquette","Patate","Raclette","Chaussette","Baguette","Nouille","Tartiflette","Brioche","Cornichon","Saucisson","Moustache","Camembert","Tacos","Crêpe"]}
};
const r=a=>a[Math.floor(Math.random()*a.length)];
const strip=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[^A-Za-z0-9]/g,"");
function one(){
 const s=W[document.getElementById("style").value];
 const w=strip(document.getElementById("word").value.trim());
 let p;
 const k=Math.random();
 if(w){p=k<.33?r(s.a)+w:k<.66?w+r(s.b):r(s.a)+w+r(["","_","x"]);}
 else{p=k<.6?r(s.a)+r(s.b):k<.8?r(s.a)+"_"+r(s.b):r(["x","Le","The","Mr",""])+r(s.b)+r(["","x","TV","YT"]);}
 if(document.getElementById("nums").checked)p+=Math.floor(Math.random()*99+1);
 return p;
}
function gen(){
 const out=document.getElementById("out");out.innerHTML="";
 const set=new Set();let i=0;while(set.size<10&&i++<100)set.add(one());
 set.forEach(p=>{const li=document.createElement("li");li.textContent=p;li.title="Cliquer pour copier";
  li.onclick=()=>{navigator.clipboard.writeText(p);document.getElementById("copied").textContent="« "+p+" » copié !";};out.appendChild(li);});
}
document.getElementById("gen").onclick=gen;gen();
""",
)

# ---------------------------------------------------------------- MOT DE PASSE
pages["generateur-mot-de-passe"] = tool_page(
    "generateur-mot-de-passe",
    "Générateur de mot de passe",
    "Générateur de mot de passe sécurisé gratuit et aléatoire",
    "Crée un mot de passe fort et aléatoire en un clic. Choisis la longueur, les chiffres et les symboles. Généré dans ton navigateur, jamais envoyé.",
    "Un mot de passe solide, créé directement sur ton appareil. Il n'est envoyé nulle part et n'est jamais enregistré.",
    """
<div class="pw-box"><output id="pw" class="pw"></output><button class="btn small" id="copy">Copier</button></div>
<div class="meter"><div id="bar"></div></div><p class="hint" id="strength"></p>
<div class="row">
  <label>Longueur : <strong id="lenv">16</strong>
    <input id="len" type="range" min="6" max="40" value="16">
  </label>
  <label class="check"><input id="up" type="checkbox" checked> Majuscules</label>
  <label class="check"><input id="num" type="checkbox" checked> Chiffres</label>
  <label class="check"><input id="sym" type="checkbox" checked> Symboles</label>
</div>
<button class="btn" id="gen">Générer un nouveau mot de passe</button>
""",
    """
<h2>Qu'est-ce qu'un mot de passe sécurisé ?</h2>
<p>Un mot de passe solide fait <strong>au moins 12 caractères</strong> et mélange majuscules, minuscules, chiffres et symboles. Plus il est long, plus il faut de temps à un pirate pour le deviner.</p>
<p>Ce générateur utilise la fonction de hasard cryptographique de ton navigateur (<code>crypto.getRandomValues</code>). Le mot de passe est créé sur ton appareil : il ne passe par aucun serveur.</p>
<h2>Les bons réflexes</h2>
<p>Utilise <strong>un mot de passe différent pour chaque site</strong>. Si un site se fait pirater, tes autres comptes restent protégés. Pour t'en souvenir, utilise un gestionnaire de mots de passe, et active la double authentification sur tes comptes importants (e-mail, banque, réseaux sociaux).</p>
""",
    [
        ("Ce générateur enregistre-t-il mes mots de passe ?", "Non. Le mot de passe est créé dans ton navigateur et n'est jamais envoyé ni enregistré."),
        ("Quelle longueur choisir ?", "Au moins 12 caractères. 16 caractères ou plus, c'est encore mieux pour tes comptes importants."),
    ],
    r"""
const $=id=>document.getElementById(id);
function gen(){
 let c="abcdefghijkmnopqrstuvwxyz";if($("up").checked)c+="ABCDEFGHJKLMNPQRSTUVWXYZ";if($("num").checked)c+="23456789";if($("sym").checked)c+="!@#$%&*?-_+=";
 const n=+$("len").value,a=new Uint32Array(n);crypto.getRandomValues(a);
 $("pw").textContent=Array.from(a,x=>c[x%c.length]).join("");
 const bits=n*Math.log2(c.length),pct=Math.min(100,bits/1.28);
 $("bar").style.width=pct+"%";$("bar").style.background=bits<50?"#d9534f":bits<80?"#f0ad4e":"#2f9e6e";
 $("strength").textContent=bits<50?"Faible":bits<80?"Correct":"Très solide";
}
$("len").oninput=()=>{$("lenv").textContent=$("len").value;gen();};
["up","num","sym"].forEach(i=>$(i).onchange=gen);$("gen").onclick=gen;
$("copy").onclick=()=>{navigator.clipboard.writeText($("pw").textContent);$("copy").textContent="Copié !";setTimeout(()=>$("copy").textContent="Copier",1500);};
gen();
""",
)

# ---------------------------------------------------------------- COMPTEUR
pages["compteur-de-mots"] = tool_page(
    "compteur-de-mots",
    "Compteur de mots et de caractères",
    "Compteur de mots et de caractères en ligne gratuit",
    "Compte instantanément les mots, caractères (avec et sans espaces), phrases et paragraphes de ton texte, avec le temps de lecture. Gratuit.",
    "Colle ou tape ton texte : le compte se met à jour en direct. Pratique pour une dissertation, un CV, un post ou une bio.",
    """
<textarea id="t" rows="9" placeholder="Colle ton texte ici…"></textarea>
<div class="stats">
  <div><b id="w">0</b><span>mots</span></div>
  <div><b id="c">0</b><span>caractères</span></div>
  <div><b id="cs">0</b><span>sans espaces</span></div>
  <div><b id="s">0</b><span>phrases</span></div>
  <div><b id="p">0</b><span>paragraphes</span></div>
  <div><b id="rt">0 s</b><span>de lecture</span></div>
</div>
""",
    """
<h2>À quoi sert un compteur de mots ?</h2>
<p>Beaucoup de textes ont une limite : une dissertation de 1 000 mots, une lettre de motivation d'une page, une bio Instagram de 150 caractères, un post X (Twitter) de 280 caractères… Le compteur te dit en direct où tu en es.</p>
<h2>Comment le temps de lecture est-il calculé ?</h2>
<p>On compte en moyenne <strong>230 mots par minute</strong> pour une lecture silencieuse. Le temps affiché est une estimation : un texte technique se lit plus lentement.</p>
<h2>Quelques limites utiles à connaître</h2>
<p>Bio Instagram : 150 caractères. Bio TikTok : 80 caractères. Post X : 280 caractères. Titre de page pour Google : environ 60 caractères. Méta-description : environ 155 caractères.</p>
""",
    [
        ("Mon texte est-il envoyé quelque part ?", "Non, le texte reste dans ton navigateur. Rien n'est enregistré ni envoyé."),
        ("Comment sont comptés les mots avec apostrophe ?", "« l'école » compte pour deux mots (l' et école), comme dans la plupart des traitements de texte."),
    ],
    r"""
const t=document.getElementById("t"),$=id=>document.getElementById(id);
function up(){const v=t.value;const w=(v.match(/[\p{L}\p{N}]+/gu)||[]).length;
$("w").textContent=w;$("c").textContent=v.length;$("cs").textContent=v.replace(/\s/g,"").length;
$("s").textContent=(v.match(/[^.!?…]+[.!?…]+|[^.!?…]+$/g)||[]).filter(x=>x.trim()).length;
$("p").textContent=v.split(/\n\s*\n/).filter(x=>x.trim()).length;
const sec=Math.round(w/230*60);$("rt").textContent=sec<60?sec+" s":Math.floor(sec/60)+" min "+(sec%60?sec%60+" s":"");}
t.oninput=up;
""",
)

# ---------------------------------------------------------------- POURCENTAGE
pages["calcul-pourcentage"] = tool_page(
    "calcul-pourcentage",
    "Calcul de pourcentage",
    "Calcul de pourcentage en ligne : réduction, hausse, baisse et taux",
    "Calcule un pourcentage facilement : X % d'un nombre, quel pourcentage représente une valeur, taux d'évolution et prix après réduction. Gratuit.",
    "Quatre calculatrices en une. Remplis les cases, le résultat s'affiche tout seul.",
    """
<div class="calc"><p>Combien font <input id="a1" type="number" step="any"> % de <input id="a2" type="number" step="any"> ?</p><p class="res" id="r1">—</p></div>
<div class="calc"><p><input id="b1" type="number" step="any"> représente quel pourcentage de <input id="b2" type="number" step="any"> ?</p><p class="res" id="r2">—</p></div>
<div class="calc"><p>Évolution de <input id="c1" type="number" step="any"> à <input id="c2" type="number" step="any"></p><p class="res" id="r3">—</p></div>
<div class="calc"><p>Prix de <input id="d1" type="number" step="any"> € avec une réduction de <input id="d2" type="number" step="any"> %</p><p class="res" id="r4">—</p></div>
""",
    """
<h2>Comment calculer un pourcentage ?</h2>
<p>Pour calculer <strong>X % d'un nombre</strong>, multiplie le nombre par X puis divise par 100. Exemple : 20 % de 50 = 50 × 20 ÷ 100 = <strong>10</strong>.</p>
<p>Pour savoir <strong>quel pourcentage représente une valeur</strong>, divise la valeur par le total puis multiplie par 100. Exemple : 15 sur 60 = 15 ÷ 60 × 100 = <strong>25 %</strong>.</p>
<h2>Calculer une hausse ou une baisse</h2>
<p>Le taux d'évolution se calcule ainsi : (valeur d'arrivée − valeur de départ) ÷ valeur de départ × 100. Si un prix passe de 40 € à 50 €, il augmente de (50 − 40) ÷ 40 × 100 = <strong>25 %</strong>.</p>
<h2>Calculer un prix soldé</h2>
<p>Pour un article à 80 € soldé à −30 %, la réduction est de 80 × 30 ÷ 100 = 24 €. Le prix final est donc 80 − 24 = <strong>56 €</strong>. Astuce : tu peux aussi faire directement 80 × 0,70.</p>
""",
    [
        ("Comment calculer 10 % d'un prix ?", "Divise le prix par 10. Par exemple, 10 % de 45 € = 4,50 €."),
        ("Une hausse de 50 % puis une baisse de 50 % ramènent-elles au prix de départ ?", "Non. 100 € + 50 % = 150 €, puis 150 € − 50 % = 75 €. Les pourcentages ne s'annulent pas."),
    ],
    r"""
const v=id=>parseFloat(document.getElementById(id).value),o=(id,s)=>document.getElementById(id).textContent=s;
const f=n=>(Math.round(n*100)/100).toLocaleString("fr-FR");
function up(){
 const a1=v("a1"),a2=v("a2");o("r1",isNaN(a1)||isNaN(a2)?"—":"= "+f(a1*a2/100));
 const b1=v("b1"),b2=v("b2");o("r2",isNaN(b1)||isNaN(b2)||!b2?"—":"= "+f(b1/b2*100)+" %");
 const c1=v("c1"),c2=v("c2");if(isNaN(c1)||isNaN(c2)||!c1)o("r3","—");else{const e=(c2-c1)/Math.abs(c1)*100;o("r3",(e>=0?"Hausse de +":"Baisse de ")+f(e)+" %");}
 const d1=v("d1"),d2=v("d2");o("r4",isNaN(d1)||isNaN(d2)?"—":"Prix final : "+f(d1*(1-d2/100))+" € (tu économises "+f(d1*d2/100)+" €)");
}
document.querySelectorAll(".calc input").forEach(i=>i.oninput=up);
""",
)

# ---------------------------------------------------------------- TIRAGE
pages["tirage-au-sort"] = tool_page(
    "tirage-au-sort",
    "Tirage au sort en ligne",
    "Tirage au sort en ligne gratuit : noms, gagnants et équipes",
    "Fais un tirage au sort équitable en ligne : choisis un ou plusieurs gagnants dans une liste de noms, ou crée des équipes au hasard. Gratuit.",
    "Écris un nom par ligne, choisis le mode, et laisse le hasard décider. Idéal pour un concours, un jeu ou une classe.",
    """
<textarea id="names" rows="8" placeholder="Un nom par ligne&#10;Léa&#10;Hugo&#10;Inès&#10;Nathan"></textarea>
<div class="row">
  <label>Mode
    <select id="mode"><option value="win">Tirer des gagnants</option><option value="team">Faire des équipes</option></select>
  </label>
  <label><span id="nlabel">Nombre de gagnants</span>
    <input id="n" type="number" min="1" value="1">
  </label>
</div>
<button class="btn" id="go">Lancer le tirage</button>
<div id="res" class="draw"></div>
""",
    """
<h2>Un tirage au sort vraiment équitable</h2>
<p>Le tirage utilise le générateur de hasard cryptographique de ton navigateur et le <strong>mélange de Fisher-Yates</strong>, une méthode qui donne exactement la même chance à chaque participant.</p>
<h2>Idées d'utilisation</h2>
<p>Désigner le gagnant d'un <strong>concours Instagram</strong>, choisir qui commence une partie, répartir une classe en <strong>groupes de travail</strong>, former des équipes équilibrées pour un match de foot entre amis, ou organiser un Secret Santa.</p>
<p>Astuce pour les concours : fais une capture d'écran ou un enregistrement de ton écran pendant le tirage pour prouver qu'il était honnête.</p>
""",
    [
        ("Le tirage est-il vraiment aléatoire ?", "Oui. Il utilise crypto.getRandomValues, la source de hasard la plus sûre disponible dans un navigateur."),
        ("Combien de noms puis-je mettre ?", "Autant que tu veux : quelques noms ou plusieurs milliers."),
    ],
    r"""
const $=id=>document.getElementById(id);
const rnd=n=>{const a=new Uint32Array(1);crypto.getRandomValues(a);return a[0]%n;};
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
const esc=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
$("mode").onchange=()=>$("nlabel").textContent=$("mode").value==="win"?"Nombre de gagnants":"Nombre d'équipes";
$("go").onclick=()=>{
 const L=shuffle($("names").value.split("\n").map(s=>s.trim()).filter(Boolean));const n=Math.max(1,parseInt($("n").value)||1);
 if(!L.length){$("res").innerHTML="<p>Ajoute au moins un nom.</p>";return;}
 if($("mode").value==="win"){$("res").innerHTML="<h3>🎉 "+(n>1?"Les gagnants":"Le gagnant")+"</h3><ol>"+L.slice(0,n).map(x=>"<li>"+esc(x)+"</li>").join("")+"</ol>";}
 else{const T=Array.from({length:n},()=>[]);L.forEach((x,i)=>T[i%n].push(x));
  $("res").innerHTML='<div class="teams">'+T.map((t,i)=>"<div><h3>Équipe "+(i+1)+"</h3><ul>"+t.map(x=>"<li>"+esc(x)+"</li>").join("")+"</ul></div>").join("")+"</div>";}
};
""",
)

# ---------------------------------------------------------------- COMPTE A REBOURS
pages["compte-a-rebours"] = tool_page(
    "compte-a-rebours",
    "Compte à rebours",
    "Compte à rebours : combien de jours avant Noël, le Nouvel An, les vacances",
    "Compte à rebours en direct : combien de jours, heures et minutes avant Noël, le Nouvel An, les vacances d'été ou la date de ton choix.",
    "Choisis un événement ou entre ta propre date : le compte à rebours se met à jour à chaque seconde.",
    """
<div class="row">
  <label>Événement
    <select id="ev">
      <option value="noel">Noël</option>
      <option value="nouvel-an">Nouvel An</option>
      <option value="saint-valentin">Saint-Valentin</option>
      <option value="ete">Vacances d'été (6 juillet)</option>
      <option value="halloween">Halloween</option>
      <option value="perso">Ma propre date…</option>
    </select>
  </label>
  <label id="custom" hidden>Date
    <input id="d" type="datetime-local">
  </label>
</div>
<p class="target" id="label"></p>
<div class="cd"><div><b id="dd">0</b><span>jours</span></div><div><b id="hh">0</b><span>heures</span></div><div><b id="mm">0</b><span>minutes</span></div><div><b id="ss">0</b><span>secondes</span></div></div>
""",
    """
<h2>Un compte à rebours toujours à jour</h2>
<p>Le compte à rebours se base sur l'heure de ton appareil. Quand un événement est passé, l'outil passe automatiquement à l'année suivante : pas besoin de changer la date chaque année.</p>
<h2>Compte à rebours personnalisé</h2>
<p>Choisis « Ma propre date » pour suivre n'importe quel événement : un anniversaire, un voyage, la fin des examens, un concert… Garde la page ouverte, ou ajoute-la à tes favoris pour revenir voir le temps qu'il reste.</p>
""",
    [
        ("Combien de jours avant Noël ?", "Choisis « Noël » dans la liste : le nombre exact de jours, d'heures et de minutes s'affiche en direct."),
        ("Le compte à rebours fonctionne-t-il sur téléphone ?", "Oui, il fonctionne sur téléphone, tablette et ordinateur."),
    ],
    r"""
const $=id=>document.getElementById(id);
function next(m,d){const n=new Date();let t=new Date(n.getFullYear(),m,d);if(t<=n)t=new Date(n.getFullYear()+1,m,d);return t;}
const EV={noel:["Noël",()=>next(11,25)],"nouvel-an":["le Nouvel An",()=>next(0,1)],"saint-valentin":["la Saint-Valentin",()=>next(1,14)],ete:["les vacances d'été",()=>next(6,6)],halloween:["Halloween",()=>next(9,31)]};
$("ev").onchange=()=>{$("custom").hidden=$("ev").value!=="perso";tick();};$("d").oninput=tick;
function tick(){
 const k=$("ev").value;let t,name;
 if(k==="perso"){if(!$("d").value){$("label").textContent="Choisis une date.";return;}t=new Date($("d").value);name="ta date";}
 else{[name,t]=[EV[k][0],EV[k][1]()];}
 $("label").textContent="Temps restant avant "+name+" ("+t.toLocaleDateString("fr-FR",{weekday:"long",day:"numeric",month:"long",year:"numeric"})+")";
 let s=Math.max(0,Math.floor((t-new Date())/1000));
 $("dd").textContent=Math.floor(s/86400);$("hh").textContent=Math.floor(s%86400/3600);$("mm").textContent=Math.floor(s%3600/60);$("ss").textContent=s%60;
}
setInterval(tick,1000);tick();
""",
)

# ---------------------------------------------------------------- ÂGE
pages["calcul-age"] = tool_page(
    "calcul-age",
    "Calcul d'âge",
    "Calcul d'âge en ligne : quel âge ai-je exactement ?",
    "Calcule ton âge exact en années, mois et jours à partir de ta date de naissance, le jour de la semaine de ta naissance et le temps avant ton prochain anniversaire.",
    "Entre ta date de naissance : tu sauras ton âge exact, combien de jours tu as vécu et dans combien de temps tombe ton prochain anniversaire.",
    """
<div class="row">
  <label>Date de naissance <input id="b" type="date"></label>
  <label>Âge à la date du <input id="ref" type="date"></label>
</div>
<div id="out" class="age-out"><p class="hint">Choisis une date de naissance.</p></div>
""",
    """
<h2>Comment calcule-t-on un âge exact ?</h2>
<p>On compte d'abord les années complètes depuis la naissance, puis les mois complets depuis le dernier anniversaire, et enfin les jours restants. Le calcul tient compte des années bissextiles et de la longueur réelle de chaque mois.</p>
<h2>Calculer un âge à une autre date</h2>
<p>Le champ « Âge à la date du » permet de savoir quel âge tu auras (ou avais) à une date précise : le jour d'un examen, d'un voyage ou d'une inscription. C'est utile pour vérifier une condition d'âge, par exemple pour passer le permis ou s'inscrire à une compétition.</p>
<h2>Né un 29 février ?</h2>
<p>Les années non bissextiles, l'outil considère que ton anniversaire tombe le 1er mars, comme le prévoit le plus souvent l'état civil.</p>
""",
    [
        ("Mes données sont-elles enregistrées ?", "Non, le calcul se fait dans ton navigateur. Ta date de naissance n'est envoyée nulle part."),
        ("Puis-je calculer l'âge de quelqu'un d'autre ?", "Oui, entre simplement sa date de naissance."),
    ],
    r"""
const $=id=>document.getElementById(id);
const iso=d=>d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
const parse=s=>{const[y,m,d]=s.split("-").map(Number);return new Date(y,m-1,d);};
const dim=(y,m)=>new Date(y,m+1,0).getDate();
function anniv(b,y){const m=b.getMonth(),d=b.getDate();return d>dim(y,m)?new Date(y,m+1,1):new Date(y,m,d);}
$("ref").value=iso(new Date());
function up(){
 if(!$("b").value||!$("ref").value)return;
 const b=parse($("b").value),r=parse($("ref").value);
 if(b>r){$("out").innerHTML='<p class="hint">La date de naissance doit être avant la date de référence.</p>';return;}
 let y=r.getFullYear()-b.getFullYear();if(anniv(b,r.getFullYear())>r)y--;
 const last=anniv(b,b.getFullYear()+y);let m=0,c=new Date(last);
 while(true){const n=new Date(c.getFullYear(),c.getMonth()+1,Math.min(last.getDate(),dim(c.getFullYear(),c.getMonth()+1)));if(n>r)break;c=n;m++;}
 const d=Math.round((r-c)/864e5),tot=Math.round((r-b)/864e5);
 let nx=anniv(b,r.getFullYear());if(nx<=r)nx=anniv(b,r.getFullYear()+1);const left=Math.round((nx-r)/864e5);
 const day=b.toLocaleDateString("fr-FR",{weekday:"long"});
 $("out").innerHTML=`<p class="big">${y} ans, ${m} mois et ${d} jour${d>1?"s":""}</p>
 <div class="stats"><div><b>${tot.toLocaleString("fr-FR")}</b><span>jours vécus</span></div><div><b>${Math.floor(tot/7).toLocaleString("fr-FR")}</b><span>semaines</span></div><div><b>${(y*12+m).toLocaleString("fr-FR")}</b><span>mois</span></div><div><b>${left}</b><span>jours avant ton anniversaire</span></div></div>
 <p class="hint">Tu es né(e) un <strong>${day}</strong>. Ton prochain anniversaire (${y+1} ans) tombe un ${nx.toLocaleDateString("fr-FR",{weekday:"long",day:"numeric",month:"long",year:"numeric"})}.</p>`;
}
$("b").oninput=up;$("ref").oninput=up;
""",
)

# ---------------------------------------------------------------- MOYENNE
pages["calcul-moyenne"] = tool_page(
    "calcul-moyenne",
    "Calcul de moyenne",
    "Calcul de moyenne scolaire avec coefficients (sur 20)",
    "Calcule ta moyenne scolaire sur 20 avec coefficients : notes sur 10, sur 20 ou sur 100, ajout illimité de notes. Idéal pour le collège, le lycée, le bac et la fac.",
    "Ajoute tes notes et leurs coefficients. Tu peux mélanger des notes sur 10, sur 20 ou sur 100 : tout est ramené sur 20.",
    """
<table class="grades">
  <thead><tr><th>Note</th><th>Sur</th><th>Coef.</th><th></th></tr></thead>
  <tbody id="rows"></tbody>
</table>
<button class="btn small ghost" id="add">+ Ajouter une note</button>
<div class="avg"><span>Ta moyenne</span><b id="avg">—</b><small id="detail"></small></div>
""",
    """
<h2>Comment calculer une moyenne avec coefficients ?</h2>
<p>On multiplie chaque note par son coefficient, on additionne le tout, puis on divise par la somme des coefficients.</p>
<p>Exemple : 12 (coef. 2) et 15 (coef. 1). On calcule (12 × 2 + 15 × 1) ÷ (2 + 1) = 39 ÷ 3 = <strong>13 sur 20</strong>.</p>
<h2>Et si mes notes ne sont pas sur 20 ?</h2>
<p>Une note sur 10 se multiplie par 2 pour passer sur 20. Une note sur 100 se divise par 5. L'outil le fait automatiquement : choisis simplement « sur 10 », « sur 20 » ou « sur 100 » à côté de chaque note.</p>
<h2>Quelle moyenne pour avoir une mention au bac ?</h2>
<p>Il faut 10 sur 20 pour être admis, 12 pour la mention Assez bien, 14 pour Bien, 16 pour Très bien et 18 pour les félicitations du jury.</p>
""",
    [
        ("Puis-je mettre des demi-points ?", "Oui, tu peux écrire 12,5 ou 12.5."),
        ("Mes notes sont-elles enregistrées ?", "Non, tout reste dans ton navigateur. Si tu fermes la page, les notes disparaissent."),
    ],
    r"""
const $=id=>document.getElementById(id);
const num=s=>parseFloat(String(s).replace(",","."));
function row(n="",s=20,c=1){const tr=document.createElement("tr");
 tr.innerHTML=`<td><input class="n" inputmode="decimal" value="${n}" placeholder="12"></td><td><select class="s"><option>10</option><option>20</option><option>100</option></select></td><td><input class="c" inputmode="decimal" value="${c}"></td><td><button class="del" title="Supprimer">✕</button></td>`;
 tr.querySelector(".s").value=s;tr.querySelectorAll("input,select").forEach(e=>e.oninput=up);tr.querySelector(".del").onclick=()=>{tr.remove();up();};$("rows").appendChild(tr);}
function up(){let t=0,w=0,k=0;
 $("rows").querySelectorAll("tr").forEach(tr=>{const n=num(tr.querySelector(".n").value),s=num(tr.querySelector(".s").value),c=num(tr.querySelector(".c").value);
  if(!isNaN(n)&&!isNaN(c)&&c>0){t+=n/s*20*c;w+=c;k++;}});
 if(!w){$("avg").textContent="—";$("detail").textContent="";return;}
 const a=t/w;$("avg").textContent=(Math.round(a*100)/100).toLocaleString("fr-FR")+" / 20";
 $("detail").textContent=k+" note"+(k>1?"s":"")+" · total des coefficients : "+w.toLocaleString("fr-FR")+(a>=16?" · Très bien 🎉":a>=14?" · Bien":a>=12?" · Assez bien":a>=10?" · Moyenne atteinte":"");}
$("add").onclick=()=>{row();$("rows").lastChild.querySelector(".n").focus();};
row();row();row();
""",
)

# ---------------------------------------------------------------- JOURS ENTRE DATES
pages["jours-entre-deux-dates"] = tool_page(
    "jours-entre-deux-dates",
    "Nombre de jours entre deux dates",
    "Calculer le nombre de jours entre deux dates (et les jours ouvrés)",
    "Calcule le nombre de jours, de semaines et de mois entre deux dates, ainsi que les jours ouvrés (hors week-ends et jours fériés français). Gratuit.",
    "Choisis deux dates : tu obtiens le nombre de jours, de semaines, de mois et de jours ouvrés entre elles.",
    """
<div class="row">
  <label>Date de début <input id="a" type="date"></label>
  <label>Date de fin <input id="z" type="date"></label>
  <label class="check"><input id="inc" type="checkbox"> Compter le dernier jour</label>
</div>
<div id="out"><p class="hint">Choisis deux dates.</p></div>
""",
    """
<h2>Jours calendaires et jours ouvrés</h2>
<p>Les <strong>jours calendaires</strong> sont tous les jours du calendrier, week-ends compris. Les <strong>jours ouvrés</strong> sont les jours normalement travaillés : du lundi au vendredi, sans les jours fériés.</p>
<p>L'outil retire automatiquement les 11 jours fériés de France métropolitaine : 1er janvier, lundi de Pâques, 1er mai, 8 mai, Ascension, lundi de Pentecôte, 14 juillet, 15 août, 1er novembre, 11 novembre et 25 décembre.</p>
<h2>Faut-il compter le dernier jour ?</h2>
<p>Par défaut, l'outil calcule l'écart entre les deux dates : du lundi au mercredi, il y a 2 jours. Coche « Compter le dernier jour » si tu veux inclure la date de fin, par exemple pour la durée d'un séjour ou d'un congé (du lundi au mercredi inclus = 3 jours).</p>
""",
    [
        ("Les jours fériés d'Alsace-Moselle sont-ils comptés ?", "Non, l'outil utilise les 11 jours fériés nationaux. En Alsace-Moselle, le Vendredi saint et le 26 décembre sont aussi fériés."),
        ("Puis-je mettre une date de fin avant la date de début ?", "Oui, l'outil inverse automatiquement les deux dates."),
    ],
    r"""
const $=id=>document.getElementById(id);
const parse=s=>{const[y,m,d]=s.split("-").map(Number);return new Date(y,m-1,d);};
function easter(y){const a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),mo=Math.floor((h+l-7*m+114)/31),da=(h+l-7*m+114)%31+1;return new Date(y,mo-1,da);}
const HC={};
function holidays(y){if(HC[y])return HC[y];const e=easter(y),add=n=>{const d=new Date(e);d.setDate(d.getDate()+n);return d;};
 const L=[new Date(y,0,1),add(1),new Date(y,4,1),new Date(y,4,8),add(39),add(50),new Date(y,6,14),new Date(y,7,15),new Date(y,10,1),new Date(y,10,11),new Date(y,11,25)];
 return HC[y]=new Set(L.map(d=>d.toDateString()));}
function up(){
 if(!$("a").value||!$("z").value)return;
 let a=parse($("a").value),z=parse($("z").value);if(a>z)[a,z]=[z,a];
 const inc=$("inc").checked;let days=Math.round((z-a)/864e5)+(inc?1:0);
 let work=0,we=0,fer=0;const d=new Date(a),end=new Date(z);if(!inc)end.setDate(end.getDate()-1);
 for(;d<=end;d.setDate(d.getDate()+1)){const w=d.getDay();if(w===0||w===6)we++;else if(holidays(d.getFullYear()).has(d.toDateString()))fer++;else work++;}
 let months=(z.getFullYear()-a.getFullYear())*12+z.getMonth()-a.getMonth();if(z.getDate()<a.getDate())months--;
 const f=n=>n.toLocaleString("fr-FR");
 $("out").innerHTML=`<p class="big">${f(days)} jour${days>1?"s":""}</p>
 <div class="stats"><div><b>${f(Math.floor(days/7))}</b><span>semaines${days%7?" et "+days%7+" j":""}</span></div><div><b>${f(Math.max(0,months))}</b><span>mois complets</span></div><div><b>${f(work)}</b><span>jours ouvrés</span></div><div><b>${f(we)}</b><span>jours de week-end</span></div><div><b>${f(fer)}</b><span>jours fériés en semaine</span></div></div>`;
}
["a","z","inc"].forEach(i=>$(i).oninput=up);
""",
)

# ---------------------------------------------------------------- MAJUSCULES
pages["majuscules-minuscules"] = tool_page(
    "majuscules-minuscules",
    "Convertir en majuscules ou minuscules",
    "Convertir un texte en majuscules, minuscules ou première lettre en majuscule",
    "Convertis ton texte en MAJUSCULES, minuscules, Première Lettre En Majuscule ou majuscule en début de phrase. Supprime aussi les espaces en trop et les accents. Gratuit.",
    "Colle ton texte, puis clique sur la conversion voulue. Le résultat remplace le texte, prêt à être copié.",
    """
<textarea id="t" rows="8" placeholder="Colle ton texte ici…"></textarea>
<div class="btns">
  <button class="btn small ghost" data-op="up">MAJUSCULES</button>
  <button class="btn small ghost" data-op="low">minuscules</button>
  <button class="btn small ghost" data-op="title">Première Lettre</button>
  <button class="btn small ghost" data-op="sent">Début de phrase</button>
  <button class="btn small ghost" data-op="inv">iNVERSER</button>
  <button class="btn small ghost" data-op="sp">Espaces en trop</button>
  <button class="btn small ghost" data-op="acc">Sans accents</button>
</div>
<div class="btns"><button class="btn small" id="copy">Copier le texte</button><button class="btn small ghost" id="undo">Annuler</button></div>
""",
    """
<h2>Pourquoi convertir la casse d'un texte ?</h2>
<p>Tu as tapé un texte entier avec la touche Verr. Maj. enfoncée ? Tu veux mettre un titre en majuscules, ou corriger une liste de noms écrits n'importe comment ? Pas besoin de tout retaper : un clic suffit.</p>
<h2>Les différentes conversions</h2>
<p><strong>MAJUSCULES</strong> : tout le texte en capitales. <strong>minuscules</strong> : tout en petites lettres. <strong>Première Lettre</strong> : une majuscule au début de chaque mot, pratique pour les titres et les noms. <strong>Début de phrase</strong> : une majuscule seulement au début de chaque phrase, comme dans un texte normal.</p>
<p><strong>Espaces en trop</strong> retire les doubles espaces et les espaces en début et fin de ligne. <strong>Sans accents</strong> transforme « é » en « e », « ç » en « c », etc., utile pour un nom de fichier ou une adresse e-mail.</p>
<h2>Les accents sur les majuscules</h2>
<p>En français, les majuscules gardent leurs accents : « ÉCOLE », « À BIENTÔT ». L'outil les conserve automatiquement.</p>
""",
    [
        ("Mon texte est-il envoyé quelque part ?", "Non, toute la conversion se fait dans ton navigateur."),
        ("Puis-je revenir en arrière ?", "Oui, le bouton « Annuler » rétablit le texte d'avant la dernière conversion."),
    ],
    r"""
const t=document.getElementById("t");let prev=null;
const OPS={
 up:s=>s.toLocaleUpperCase("fr-FR"),
 low:s=>s.toLocaleLowerCase("fr-FR"),
 title:s=>s.toLocaleLowerCase("fr-FR").replace(/(^|[\s\-'’(«"])(\p{L})/gu,(m,a,b)=>a+b.toLocaleUpperCase("fr-FR")),
 sent:s=>s.toLocaleLowerCase("fr-FR").replace(/(^\s*|[.!?…]\s+|\n\s*)(\p{L})/gu,(m,a,b)=>a+b.toLocaleUpperCase("fr-FR")),
 inv:s=>[...s].map(c=>c===c.toLocaleUpperCase("fr-FR")?c.toLocaleLowerCase("fr-FR"):c.toLocaleUpperCase("fr-FR")).join(""),
 sp:s=>s.split("\n").map(l=>l.replace(/[ \t]+/g," ").trim()).join("\n"),
 acc:s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/œ/g,"oe").replace(/Œ/g,"OE").replace(/æ/g,"ae").replace(/Æ/g,"AE")
};
document.querySelectorAll("[data-op]").forEach(b=>b.onclick=()=>{prev=t.value;t.value=OPS[b.dataset.op](t.value);});
document.getElementById("undo").onclick=()=>{if(prev!==null){t.value=prev;prev=null;}};
const c=document.getElementById("copy");c.onclick=()=>{navigator.clipboard.writeText(t.value);c.textContent="Copié !";setTimeout(()=>c.textContent="Copier le texte",1500);};
""",
)

