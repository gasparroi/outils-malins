from core import *

# ---------------------------------------------------------------- ACCUEIL
sections = "".join(
    f'<section class="cat" id="{ck}"><div class="cat-h"><span class="cat-ic">{icon(ci)}</span><div><h2>{cn}</h2><p>{cd}</p></div></div>'
    f'<div class="tiles">{"".join(tile(t[0]) for t in TOOLS if t[4] == ck)}</div></section>'
    for ck, cn, ci, cd in CATEGORIES)
popular = ["roue-de-la-fortune", "calcul-moyenne", "calcul-pourcentage", "generateur-pseudo", "nombre-en-lettres", "generateur-qr-code"]
pages["index"] = layout(
    "index",
    f"{SITE_NAME} : {len(TOOLS)} outils en ligne gratuits (pourcentage, moyenne, QR code…)",
    "Outils en ligne gratuits et sans inscription : calcul de pourcentage, moyenne, TVA, règle de trois, nombre en lettres, QR code, minuteur, roue de la fortune, générateur de pseudo et bien d'autres.",
    f"""
<section class="hero">
  <div class="hero-t">
    <h1>Les petits outils du quotidien, <em>gratuits et sans inscription.</em></h1>
    <p class="lead">{len(TOOLS)} outils pour calculer, convertir, écrire et tirer au sort. Tout fonctionne directement dans ton navigateur : rien n'est envoyé ni enregistré.</p>
    <label class="search">{icon("search")}<input id="q" type="search" placeholder="Rechercher un outil : moyenne, QR code, TVA…" aria-label="Rechercher un outil" autocomplete="off"></label>
    <div class="pop"><span>Populaires :</span>{"".join(f'<a href="{s}.html">{TOOL[s][1]}</a>' for s in popular)}</div>
  </div>
</section>
<a class="feat" href="roue-de-la-fortune.html">
  <span class="feat-wheel" aria-hidden="true"></span>
  <span class="feat-t"><span class="feat-tag">Nouveau</span><b>La roue de la fortune à 3 modes</b>
  <span>🎯 Classique · 💀 Il n'en restera qu'un · 🔗 Roues liées (marque, puis modèle…)</span></span>
  <span class="feat-go">Faire tourner →</span>
</a>
<p class="noresult" id="none" hidden>Aucun outil ne correspond à ta recherche.</p>
{sections}
<section class="why">
  <div>{icon("zap")}<h3>Gratuit et illimité</h3><p>Aucun compte, aucun abonnement, aucune limite d'utilisation.</p></div>
  <div>{icon("shield-check")}<h3>Respect de ta vie privée</h3><p>Les calculs se font sur ton appareil. Tes textes et tes chiffres ne quittent jamais ton navigateur.</p></div>
  <div>{icon("smartphone")}<h3>Pensé pour le mobile</h3><p>Chaque outil s'utilise aussi bien sur téléphone que sur ordinateur.</p></div>
</section>
{AD_SLOT}
""",
    script=r"""<script>
const q=document.getElementById("q"),norm=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
q.oninput=()=>{const v=norm(q.value.trim());let any=false;
 document.querySelectorAll(".cat").forEach(c=>{let k=0;c.querySelectorAll(".tile").forEach(t=>{const ok=!v||norm(t.dataset.q).includes(v);t.hidden=!ok;if(ok)k++;});c.hidden=!k;if(k)any=true;});
 document.getElementById("none").hidden=any;};
</script>""",
)

# ---------------------------------------------------------------- À PROPOS / CONTACT / 404
pages["a-propos"] = layout(
    "a-propos", f"À propos · {SITE_NAME}", f"Qui sommes-nous ? {SITE_NAME} propose des outils en ligne gratuits, simples et respectueux de la vie privée.",
    f"""
<article class="article page">
<h1>À propos de {SITE_NAME}</h1>
<p>{SITE_NAME} rassemble des petits outils en ligne pour les besoins de tous les jours : calculer un pourcentage ou une moyenne, écrire un montant en lettres, créer un QR code, tirer au sort, lancer un minuteur…</p>
<h2>Nos principes</h2>
<p><strong>Simple.</strong> Chaque outil fait une chose et la fait bien, sans menus compliqués.</p>
<p><strong>Gratuit.</strong> Le site est financé par la publicité, ce qui permet de garder tous les outils gratuits et sans inscription.</p>
<p><strong>Privé.</strong> Les calculs sont faits directement dans ton navigateur. Ce que tu tapes n'est ni envoyé ni enregistré.</p>
<h2>Une idée d'outil ?</h2>
<p>Il manque un outil dont tu aurais besoin, ou tu as repéré une erreur ? <a href="contact.html">Écris-nous</a> : le site s'enrichit régulièrement grâce aux suggestions.</p>
</article>
""")
pages["contact"] = layout(
    "contact", f"Contact · {SITE_NAME}", f"Contacter {SITE_NAME} : suggestion d'outil, signalement d'erreur ou partenariat.",
    f"""
<article class="article page">
<h1>Contact</h1>
<p>Une question, une suggestion d'outil, une erreur à signaler ? Écris-nous à cette adresse :</p>
<p class="mail">{CONTACT_EMAIL}</p>
<p>Nous répondons généralement sous quelques jours.</p>
</article>
""")
pages["404"] = layout(
    "404", f"Page introuvable · {SITE_NAME}", "Cette page n'existe pas.",
    f"""
<section class="hero center"><h1>Oups, cette page n'existe pas.</h1><p class="lead">Elle a peut-être été déplacée. Voici nos outils les plus utilisés :</p></section>
<div class="tiles">{"".join(tile(s) for s in popular)}</div>
<p class="center"><a class="btn" href="index.html">Voir tous les outils</a></p>
""")

# ---------------------------------------------------------------- PAGES LÉGALES
pages["mentions-legales"] = layout(
    "mentions-legales", f"Mentions légales · {SITE_NAME}", f"Mentions légales du site {SITE_NAME}.",
    f"""
<article class="article page">
<h1>Mentions légales</h1>
<h2>Éditeur du site</h2>
<p>[Ton prénom et ton nom]<br>[Statut : micro-entrepreneur · SIRET : numéro]<br>Contact : {CONTACT_EMAIL}</p>
<h2>Hébergeur</h2>
<p>Netlify, Inc. (États-Unis) · netlify.com · [Recopie ici l'adresse postale indiquée dans les conditions d'utilisation de Netlify]</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, le code et la présentation de ce site appartiennent à son éditeur. Toute reproduction sans autorisation est interdite. Les icônes proviennent de Lucide (licence ISC) et la police Inter est sous licence SIL Open Font License.</p>
<h2>Responsabilité</h2>
<p>Les résultats des outils sont fournis à titre indicatif. Malgré le soin apporté, l'éditeur ne peut garantir l'absence d'erreur. Vérifie les résultats importants (montants, données de santé, dates légales) auprès d'une source officielle ou d'un professionnel.</p>
</article>
""")
pages["confidentialite"] = layout(
    "confidentialite", f"Politique de confidentialité · {SITE_NAME}", f"Politique de confidentialité et cookies du site {SITE_NAME}.",
    f"""
<article class="article page">
<h1>Politique de confidentialité</h1>
<h2>Les données que tu saisis</h2>
<p>Les outils de ce site fonctionnent entièrement dans ton navigateur. Les textes, nombres, dates, noms et mots de passe que tu saisis <strong>ne sont jamais envoyés</strong> sur un serveur ni enregistrés.</p>
<h2>Publicité et cookies</h2>
<p>Ce site peut afficher des publicités fournies par Google AdSense. Google et ses partenaires peuvent utiliser des cookies pour afficher des annonces en fonction de tes visites sur ce site et sur d'autres sites. Conformément au RGPD, ton consentement est demandé avant le dépôt de cookies publicitaires, et tu peux le retirer à tout moment.</p>
<p>Pour en savoir plus ou refuser la publicité personnalisée : <a href="https://policies.google.com/technologies/ads?hl=fr" rel="nofollow">règles de Google sur la publicité</a> et <a href="https://adssettings.google.com" rel="nofollow">paramètres des annonces Google</a>.</p>
<h2>Hébergement</h2>
<p>Le site est hébergé par Netlify, qui peut conserver des journaux techniques (adresse IP, date de visite) pour assurer la sécurité du service.</p>
<h2>Tes droits</h2>
<p>Tu disposes d'un droit d'accès, de rectification et de suppression de tes données. Pour l'exercer : {CONTACT_EMAIL}. Tu peux aussi adresser une réclamation à la CNIL (cnil.fr).</p>
</article>
""")
