#!/usr/bin/env python3
"""Génère le site complet dans le dossier ./site

    python3 build.py

Pour changer le nom du site, l'adresse, l'e-mail ou ajouter ton code AdSense :
modifie le haut du fichier core.py, puis relance cette commande.

Fichiers :
  core.py        réglages, liste des outils, gabarit commun
  outils_1.py    les 10 premiers outils
  outils_2.py    les outils suivants
  roue.py        la roue de la fortune (3 modes)
  pages_site.py  accueil, à propos, contact, 404, pages légales
  assets/        style, police, icônes, bibliothèque QR code
"""
import os, shutil
import outils_1, outils_2, roue, pages_site  # noqa: F401  (chaque fichier ajoute ses pages)
from core import pages, TOOLS, SITE_URL, ADSENSE_CLIENT, HERE

OUT = os.path.join(HERE, "site")
missing = [t[0] for t in TOOLS if t[0] not in pages]
assert not missing, f"Outils sans page : {missing}"

if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
for slug, content in pages.items():
    with open(os.path.join(OUT, f"{slug}.html"), "w", encoding="utf-8") as f:
        f.write(content)
for name in ("style.css", "inter.woff2", "qrcode.js", "favicon.svg"):
    shutil.copy(os.path.join(HERE, "assets", name), OUT)
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
urls = [f"{SITE_URL}/"] + [f"{SITE_URL}/{t[0]}.html" for t in TOOLS] + [f"{SITE_URL}/{p}.html" for p in ("a-propos", "contact")]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    f.writelines(f"  <url><loc>{u}</loc></url>\n" for u in urls)
    f.write("</urlset>\n")
with open(os.path.join(OUT, "ads.txt"), "w") as f:
    if ADSENSE_CLIENT:
        f.write(f"google.com, {ADSENSE_CLIENT.replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n")
    else:
        f.write("# Rempli automatiquement quand ADSENSE_CLIENT est renseigné dans core.py\n")
print(f"{len(pages)} pages générées dans {OUT}")
