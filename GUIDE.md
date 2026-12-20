# Ton site « Outils Malins » : guide

## Ce que contient le site
20 outils gratuits rangés en 5 catégories, une page d'accueil avec recherche, et les pages
À propos, Contact, Mentions légales, Confidentialité et 404. Le site s'adapte au mode sombre et au téléphone.

## Mettre à jour le site sur Netlify
1. Dézippe `site-outils-malins.zip`.
2. Sur Netlify, ouvre ton site, puis cherche la zone de dépôt (« Deploys » ou « Activity », avec le texte
   « Drag and drop your project folder here »). Dans « Find a setting », tu peux aussi taper « deploy ».
3. Glisse le dossier dézippé dedans. L'ancienne version est remplacée, et l'adresse ne change pas.

## Les réglages (fichier core.py, en haut)
- `SITE_URL` : l'adresse de ton site (à changer quand tu auras un nom de domaine).
- `CONTACT_EMAIL` : ton e-mail de contact.
- `ADSENSE_CLIENT` : ton code AdSense (`ca-pub-…`). Une fois rempli, la pub et le fichier ads.txt
  sont ajoutés automatiquement sur toutes les pages.
Après une modification, lance `python3 build.py` : le site est régénéré dans le dossier `site/`.
Le plus simple est de m'envoyer ces informations : je m'en occupe.

## Avant de demander AdSense
- Complète `mentions-legales` (dans pages_site.py) : ton nom, ton SIRET, l'adresse de Netlify.
- Il te faut un nom de domaine à toi (environ 10 € par an) : Google refuse les adresses .netlify.app.
- Inscris le site sur Google Search Console et envoie `sitemap.xml`.

## Ce que ça rapporte, honnêtement
Environ 2 à 6 € pour 1 000 pages vues. Pour 100 à 200 € par mois, il faut 30 000 à 60 000 visites
par mois, ce qui prend en général 6 à 12 mois. Partage le site (TikTok, Discord, amis) pour accélérer.
