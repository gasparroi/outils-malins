"""Réglages du site, liste des outils et gabarit commun à toutes les pages."""
import html, json, os, re

# ============================================================ RÉGLAGES À MODIFIER
SITE_NAME = "Outils Malins"
SITE_URL = "https://outils-malins-2syg.netlify.app"  # <- ton adresse (ou ton nom de domaine plus tard)
CONTACT_EMAIL = "contact@ton-site.fr"            # <- ton e-mail de contact
ADSENSE_CLIENT = ""                              # <- ton code AdSense, ex. "ca-pub-1234567890123456"
GOOGLE_VERIFICATION = ""                         # <- code de vérification Google Search Console (content="...")
# =================================================================================

HERE = os.path.dirname(os.path.abspath(__file__))

CATEGORIES = [
    ("calculs", "Calculs", "calculator", "Pourcentages, TVA, moyenne, règle de trois et conversions."),
    ("dates", "Dates et temps", "calendar-days", "Âges, durées, comptes à rebours et chronomètre."),
    ("texte", "Texte", "type", "Compter, convertir et écrire les nombres."),
    ("hasard", "Hasard et jeux", "dices", "Tirages au sort, roue, pile ou face et dés."),
    ("generateurs", "Générateurs", "sparkles", "Pseudos, mots de passe et QR codes."),
]

# slug, nom, icône, description courte, catégorie
TOOLS = [
    ("calcul-pourcentage", "Calcul de pourcentage", "percent", "Pourcentages, hausses, baisses et réductions.", "calculs"),
    ("regle-de-trois", "Règle de trois", "divide", "Trouve la valeur manquante d'une proportion.", "calculs"),
    ("calcul-tva", "Calcul de TVA", "receipt-euro", "Passe du HT au TTC et inversement.", "calculs"),
    ("calcul-moyenne", "Calcul de moyenne", "graduation-cap", "Ta moyenne scolaire avec coefficients.", "calculs"),
    ("calcul-imc", "Calcul d'IMC", "activity", "Ton indice de masse corporelle en un clic.", "calculs"),
    ("convertisseur-unites", "Convertisseur d'unités", "ruler", "Longueurs, masses, volumes, températures…", "calculs"),
    ("calcul-age", "Calcul d'âge", "cake", "Ton âge exact en années, mois et jours.", "dates"),
    ("jours-entre-deux-dates", "Jours entre deux dates", "calendar-range", "Jours, semaines et jours ouvrés.", "dates"),
    ("compte-a-rebours", "Compte à rebours", "hourglass", "Combien de jours avant Noël ou ta date.", "dates"),
    ("minuteur-chronometre", "Minuteur et chronomètre", "timer", "Minuteur avec alarme et chrono avec tours.", "dates"),
    ("compteur-de-mots", "Compteur de mots", "file-text", "Mots, caractères et temps de lecture.", "texte"),
    ("majuscules-minuscules", "Majuscules / minuscules", "case-sensitive", "Convertis ton texte en un clic.", "texte"),
    ("nombre-en-lettres", "Nombre en lettres", "pen-line", "Écris un nombre ou un montant en toutes lettres.", "texte"),
    ("chiffres-romains", "Chiffres romains", "landmark", "Convertis en chiffres romains et inversement.", "texte"),
    ("roue-de-la-fortune", "Roue de la fortune", "disc-3", "3 modes : classique, élimination et roues liées.", "hasard"),
    ("tirage-au-sort", "Tirage au sort", "shuffle", "Tire des gagnants ou crée des équipes.", "hasard"),
    ("pile-ou-face", "Pile ou face et dés", "coins", "Lance une pièce ou des dés virtuels.", "hasard"),
    ("generateur-pseudo", "Générateur de pseudo", "gamepad-2", "Des idées de pseudos pour jeux et réseaux.", "generateurs"),
    ("generateur-mot-de-passe", "Générateur de mot de passe", "lock-keyhole", "Un mot de passe solide en un clic.", "generateurs"),
    ("generateur-qr-code", "Générateur de QR code", "qr-code", "Crée un QR code gratuit à télécharger.", "generateurs"),
]
TOOL = {t[0]: t for t in TOOLS}
CAT = {c[0]: c for c in CATEGORIES}

pages = {}


def icon(name, cls="ic"):
    with open(os.path.join(HERE, "assets", "icons", f"{name}.svg"), encoding="utf-8") as f:
        svg = f.read()
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S).strip()
    svg = re.sub(r'\s*class="[^"]*"', "", svg)
    svg = re.sub(r'\s*(width|height)="24"', "", svg)
    svg = re.sub(r"\s+", " ", svg).replace("> <", "><")
    return svg.replace("<svg", f'<svg class="{cls}" aria-hidden="true"', 1)


AD_SLOT = '<div class="ad-slot"><!-- PUBLICITÉ : emplacement pour une annonce AdSense manuelle --></div>'

LOGO = '<svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="var(--acc)"/><path d="M16 6.5l2.6 6.9 6.9 2.6-6.9 2.6-2.6 6.9-2.6-6.9-6.9-2.6 6.9-2.6z" fill="#fff"/></svg>'


def tile(slug):
    s, n, ic, d, _ = TOOL[slug]
    return (f'<a class="tile" href="{s}.html" data-q="{html.escape((n + " " + d).lower())}">'
            f'<span class="tile-ic">{icon(ic)}</span><span class="tile-t"><b>{n}</b><span>{d}</span></span></a>')


def layout(slug, title, desc, body, script="", faq=None, head_extra="", crumbs=None):
    canonical = f"{SITE_URL}/" if slug == "index" else f"{SITE_URL}/{slug}.html"
    nav = '<a class="hot" href="roue-de-la-fortune.html">🎡 Roue</a>' + "".join(f'<a href="index.html#{c}">{n}</a>' for c, n, *_ in CATEGORIES)
    ld = []
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
        body += '<section class="faq"><h2>Questions fréquentes</h2>' + "".join(
            f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq) + "</section>"
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE_URL}/{u}"} for i, (n, u) in enumerate(crumbs)]})
    if slug == "index":
        ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/"})
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    ads = (f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>'
           if ADSENSE_CLIENT else "<!-- ADSENSE : renseigne ADSENSE_CLIENT dans core.py -->")
    gsc = f'<meta name="google-site-verification" content="{html.escape(GOOGLE_VERIFICATION)}">\n' if GOOGLE_VERIFICATION and slug == "index" else ""
    search_meta = ('<meta name="claude:search" content="Site français d\'outils en ligne gratuits : calculs, dates, texte, hasard et générateurs, vingt outils en tout. '
                   'Accueil à fond clair avec une recherche, des tuiles vertes à icônes rangées par catégorie, et une page par outil.">' if slug == "index" else "")
    foot_cols = "".join(
        f'<div><h3>{cn}</h3>' + "".join(f'<a href="{s}.html">{n}</a>' for s, n, _, _, c in TOOLS if c == ck) + "</div>"
        for ck, cn, *_ in CATEGORIES)
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
{search_meta}
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="fr_FR">
<meta name="theme-color" content="#1f6b57">
{gsc}<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
{ads}
{head_extra}
{ld_html}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
  <div class="wrap top-in">
    <a class="logo" href="index.html">{LOGO}<span>{SITE_NAME}</span></a>
    <nav class="nav" aria-label="Catégories">{nav}</nav>
  </div>
</header>
<main id="contenu" class="wrap">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand"><a class="logo" href="index.html">{LOGO}<span>{SITE_NAME}</span></a>
        <p>Des outils en ligne gratuits, simples et respectueux de ta vie privée. Tout fonctionne dans ton navigateur.</p></div>
      <div class="foot-cols">{foot_cols}</div>
    </div>
    <div class="foot-bot">
      <span>© {SITE_NAME}</span>
      <span><a href="a-propos.html">À propos</a><a href="contact.html">Contact</a><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Confidentialité</a></span>
    </div>
  </div>
</footer>
{script}
</body>
</html>
"""


def tool_page(slug, h1, title, desc, intro, tool_html, article, faq, js, head_extra=""):
    s, n, ic, d, cat = TOOL[slug]
    cname = CAT[cat][1]
    same = [t[0] for t in TOOLS if t[4] == cat and t[0] != slug]
    other = [t[0] for t in TOOLS if t[4] != cat][: max(0, 6 - len(same))]
    body = f"""
<nav class="crumbs" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a><span>›</span><a href="index.html#{cat}">{cname}</a><span>›</span><span>{n}</span></nav>
<section class="tool-head">
  <span class="badge">{icon(ic)}</span>
  <div><h1>{h1}</h1><p class="lead">{intro}</p></div>
</section>
<section class="card tool">{tool_html}</section>
<ul class="trust"><li>{icon("zap")}Gratuit et illimité</li><li>{icon("shield-check")}Rien n'est envoyé ni enregistré</li><li>{icon("smartphone")}Marche sur mobile</li></ul>
{AD_SLOT}
<article class="article">{article}</article>
"""
    tail = f'<section class="related"><h2>Outils similaires</h2><div class="tiles">{"".join(tile(x) for x in same + other)}</div></section>'
    page = layout(slug, title, desc, body, f"<script>{js}</script>", faq, head_extra,
                  crumbs=[("Accueil", ""), (n, f"{slug}.html")])
    return page.replace("</main>", tail + "\n</main>", 1)
