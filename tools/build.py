#!/usr/bin/env python3
"""Générateur du site statique « Batterie de Cuisine ».

Usage :
    python3 tools/build.py                      # domaine temporaire
    python3 tools/build.py --domain https://mon-domaine.fr

Le script lit les contenus (tools/content_*.py), génère toutes les pages HTML,
le sitemap, robots.txt, l'index de recherche et les illustrations SVG à la
racine du dépôt, puis vérifie les liens internes.
Python 3.8+ suffit, aucune dépendance externe.
"""
import argparse
import html
import json
import os
import re
import sys
from urllib.parse import quote_plus

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import illustrations  # noqa: E402
from content_comparatifs import ARTICLES as A_COMP  # noqa: E402
from content_guides import ARTICLES as A_GUIDES  # noqa: E402
from content_induction import ARTICLES as A_IND  # noqa: E402
from content_inox import ARTICLES as A_INOX  # noqa: E402
from content_revetements import ARTICLES as A_REV  # noqa: E402
import content_pages as CP  # noqa: E402
from produits import PRODUITS  # noqa: E402

PLACEHOLDER_DOMAIN = "https://DOMAINE-A-DEFINIR"
AMAZON_TAG = "amalys-21"
SITE_NAME = "Batterie de Cuisine"
SLOGAN = "Bien choisir, bien cuisiner, bien s'équiper."
PUB_DATE = "2026-12-01"
AUTHOR = "La rédaction de Batterie de Cuisine"

DOCS = A_GUIDES + A_IND + A_INOX + A_REV + A_COMP
DOC = {d["id"]: d for d in DOCS}

CATS = {
    "batteries": ("Batteries de cuisine", "batteries-de-cuisine/"),
    "materiaux": ("Matériaux", "materiaux/"),
    "revetements": ("Revêtements", "revetements/"),
    "induction": ("Induction", "induction/"),
    "guides": ("Guides d'achat", "guides-achat/"),
    "conseils": ("Conseils", "conseils/"),
    "comparatifs": ("Comparatifs", "comparatifs/"),
}
SPECIAL = {
    "home": "",
    "faq": "faq/",
    "affiliation": "affiliation/",
    "contact": "contact/",
    "mentions": "mentions-legales/",
    "confidentialite": "politique-confidentialite/",
    "cookies": "cookies/",
    "apropos": "a-propos/",
    "editoriale": "politique-editoriale/",
    "articles": "articles/",
    "recherche": "recherche/",
}
URL = {}
URL.update({k: v[1] for k, v in CATS.items()})
URL.update(SPECIAL)
for d in DOCS:
    if d["id"] in URL:
        sys.exit("Identifiant en double : " + d["id"])
    URL[d["id"]] = d["url"]

SITE = PLACEHOLDER_DOMAIN
WARNINGS = []


# --------------------------------------------------------------------- outils
def esc(s):
    return html.escape(s, quote=True)


def inline(text):
    """Mini-balisage : **gras** et {{id|texte}} (lien interne)."""
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

    def rep(m):
        key, label = m.group(1), m.group(2)
        if key not in URL:
            sys.exit("Lien interne inconnu : " + key + " dans « " + text[:60] + " »")
        return '<a href="@@ROOT@@%s">%s</a>' % (URL[key], label)

    return re.sub(r"\{\{([A-Za-z0-9\-]+)\|(.+?)\}\}", rep, t)


def plain(text):
    t = re.sub(r"\{\{[^|]+\|(.+?)\}\}", r"\1", text)
    return t.replace("**", "")


def paras(text):
    return "".join("<p>%s</p>" % inline(p.strip()) for p in text.strip().split("\n\n") if p.strip())


def fr_date(iso):
    y, m, d = iso.split("-")
    mois = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
            "septembre", "octobre", "novembre", "décembre"]
    return ("1er" if int(d) == 1 else str(int(d))) + " " + mois[int(m) - 1] + " " + y


def amazon_search(q):
    return "https://www.amazon.fr/s?k=%s&tag=%s" % (quote_plus(q), AMAZON_TAG)


def amazon_product(asin):
    return "https://www.amazon.fr/dp/%s?tag=%s" % (asin, AMAZON_TAG)


def amz_button(label, href, extra=""):
    return ('<a class="btn btn-amz" href="%s" rel="sponsored nofollow noopener" target="_blank">%s'
            '<span class="sr-only"> (lien affilié, s\'ouvre sur Amazon.fr)</span></a>' % (esc(href), esc(label))) + extra


def abs_url(path):
    return SITE + "/" + path


# ------------------------------------------------------------------ gabarit
NAV = [("home", "Accueil"), ("batteries", "Batteries"), ("materiaux", "Matériaux"),
       ("revetements", "Revêtements"), ("induction", "Induction"), ("guides", "Guides d'achat"),
       ("conseils", "Conseils")]


def header(active, root):
    items = []
    for key, label in NAV:
        cur = ' aria-current="page"' if key == active else ""
        items.append('<li><a href="@@ROOT@@%s"%s>%s</a></li>' % (URL[key], cur, label))
    return (
        '<a class="skip" href="#contenu">Aller au contenu</a>'
        '<header class="site-header"><div class="wrap header-in">'
        '<a class="logo" href="@@ROOT@@"><img src="@@ROOT@@assets/icons/logo.svg" width="36" height="36" alt="">'
        "<span>Batterie de Cuisine</span></a>"
        '<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>'
        '<nav class="nav" id="site-nav" aria-label="Navigation principale"><ul>' + "".join(items) + "</ul></nav>"
        + search_box("hdr") +
        "</div></header>"
    )


def search_box(uid):
    return (
        '<div class="search"><form role="search" data-search action="@@ROOT@@recherche/" method="get">'
        '<label class="sr-only" for="q-%s">Rechercher dans les guides</label>'
        '<input id="q-%s" type="search" name="q" placeholder="Rechercher un guide…" autocomplete="off">'
        '<button type="submit">Rechercher</button></form>'
        '<div class="search-results" hidden aria-live="polite"></div></div>' % (uid, uid)
    )


def footer():
    def col(title, keys):
        return "<div><h2>%s</h2><ul>%s</ul></div>" % (
            title, "".join('<li><a href="@@ROOT@@%s">%s</a></li>' % (URL[k], l) for k, l in keys))

    return (
        '<footer class="site-footer"><div class="wrap"><div class="foot-grid">'
        '<div><p class="foot-brand">Batterie de Cuisine</p><p>' + esc(SLOGAN) + "</p>"
        "<p class=\"small\">Guide indépendant : matériaux, revêtements, induction et entretien.</p></div>"
        + col("Découvrir", [("batteries", "Batteries de cuisine"), ("materiaux", "Matériaux"),
                            ("revetements", "Revêtements"), ("induction", "Induction")])
        + col("Guides", [("guides", "Guides d'achat"), ("comparatifs", "Comparatifs"),
                         ("conseils", "Conseils"), ("faq", "FAQ")])
        + col("Informations", [("mentions", "Mentions légales"), ("confidentialite", "Confidentialité"),
                               ("cookies", "Cookies"), ("affiliation", "Affiliation"), ("contact", "Contact")])
        + '</div><p class="foot-small">Certains liens de ce site sont des liens affiliés Amazon.fr. '
        "En tant que Partenaire Amazon, Batterie de Cuisine réalise un bénéfice sur les achats remplissant "
        "les conditions requises. <br>© 2026 Batterie de Cuisine — Tous droits réservés.</p></div></footer>"
    )


def breadcrumb_html(crumbs):
    """crumbs : liste de (libellé, url relative au site ou None pour la page courante)."""
    li = []
    for i, (label, url) in enumerate(crumbs):
        if url is None or i == len(crumbs) - 1:
            li.append('<li aria-current="page">%s</li>' % esc(label))
        else:
            li.append('<li><a href="@@ROOT@@%s">%s</a></li>' % (url, esc(label)))
    return '<nav class="breadcrumb wrap" aria-label="Fil d\'Ariane"><ol>%s</ol></nav>' % "".join(li)


def breadcrumb_ld(crumbs, path):
    items = []
    for i, (label, url) in enumerate(crumbs):
        u = abs_url(url if url is not None else path) if (url is not None or i == len(crumbs) - 1) else abs_url(path)
        items.append({"@type": "ListItem", "position": i + 1, "name": label, "item": u})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def page(path, title, desc, body, active=None, crumbs=None, ld=None, noindex=False, root_abs=False):
    """Écrit une page complète. path : '' (accueil), 'dossier/sous-dossier/' ou '404.html'."""
    if root_abs:
        root = "/"
    else:
        depth = path.count("/")
        root = "../" * depth if depth else "./"
    canon = abs_url(path) if path != "404.html" else None
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    head = [
        '<!doctype html><html lang="fr"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width,initial-scale=1">',
        "<title>%s</title>" % esc(title),
        '<meta name="description" content="%s">' % esc(desc),
        '<meta name="robots" content="%s">' % robots,
    ]
    if canon:
        head.append('<link rel="canonical" href="%s">' % esc(canon))
        head.append('<meta property="og:url" content="%s">' % esc(canon))
    if path == "":
        head.append('<meta name="google-site-verification" content="8Eum5sM8CKG_pU2vkQdgZWC1FIMhZrVIEEI3VE8otf8" />')
    head += [
        '<meta property="og:type" content="%s">' % ("article" if ld and any(x.get("@type") == "Article" for x in ld) else "website"),
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(desc),
        '<meta property="og:site_name" content="%s">' % SITE_NAME,
        '<meta property="og:locale" content="fr_FR">',
        '<meta name="twitter:card" content="summary">',
        '<meta name="twitter:title" content="%s">' % esc(title),
        '<meta name="twitter:description" content="%s">' % esc(desc),
        '<meta name="theme-color" content="#2b2d31">',
        '<link rel="icon" href="@@ROOT@@assets/icons/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="@@ROOT@@css/style.css">',
        "<script>document.documentElement.className+=' js'</script>",
    ]
    for block in ld or []:
        head.append('<script type="application/ld+json">%s</script>' % json.dumps(block, ensure_ascii=False))
    head.append("</head>")
    html_doc = (
        "".join(head)
        + '<body data-root="%s">' % root
        + header(active, root)
        + body
        + footer()
        + '<script src="@@ROOT@@js/main.js" defer></script></body></html>'
    )
    html_doc = html_doc.replace("@@ROOT@@", root)
    dest = os.path.join(OUT, path, "index.html") if path != "404.html" else os.path.join(OUT, "404.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(html_doc)


# ------------------------------------------------------------ composants
def cat_label(d):
    return CATS[d["cat"]][0]


def card(d, label="Lire le guide"):
    href = "@@ROOT@@" + d["url"]
    return (
        '<article class="card"><span class="tag">%s</span><h3><a href="%s">%s</a></h3><p>%s</p>'
        '<a class="btn btn-ghost" href="%s">%s<span class="sr-only"> : %s</span></a></article>'
        % (esc(cat_label(d)), href, esc(d["title"]), esc(d["desc"]), href, label, esc(d["title"]))
    )


def cards(ids, label="Lire le guide"):
    return '<div class="grid">%s</div>' % "".join(card(DOC[i], label) for i in ids)


def table_html(t):
    head = "".join('<th scope="col">%s</th>' % inline(h) for h in t["head"])
    rows = []
    for r in t["rows"]:
        cells = ['<th scope="row">%s</th>' % inline(r[0])] + ["<td>%s</td>" % inline(c) for c in r[1:]]
        rows.append("<tr>%s</tr>" % "".join(cells))
    cap = "<caption>%s</caption>" % inline(t["caption"]) if t.get("caption") else ""
    label = esc(plain(t.get("caption", "Tableau comparatif")))
    return ('<div class="table-wrap" role="region" aria-label="%s" tabindex="0"><table>%s<thead><tr>%s</tr></thead>'
            "<tbody>%s</tbody></table></div>" % (label, cap, head, "".join(rows)))


def figure(ill):
    fn, alt, cap = ill
    return ('<figure class="illus"><img src="@@ROOT@@assets/illustrations/%s" alt="%s" width="800" height="450" loading="lazy">'
            "<figcaption>%s</figcaption></figure>" % (fn, esc(alt), inline(cap)))


def faq_html(faq):
    return "".join("<details><summary>%s</summary><div>%s</div></details>" % (esc(q), paras(a)) for q, a in faq)


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": plain(a).replace("\n\n", " ")}} for q, a in faq]}


def fmt_bool(v):
    return "Oui" if v is True else ("Non" if v is False else "À vérifier")


def product_card(p):
    dl = [("Marque", p.get("marque")), ("Pièces", p.get("pieces")), ("Matériau", p.get("materiau")),
          ("Revêtement", p.get("revetement")), ("Induction", fmt_bool(p.get("induction"))),
          ("Four", p.get("four") or "À vérifier"), ("Lave-vaisselle", fmt_bool(p.get("lave_vaisselle"))),
          ("Poignées", p.get("poignees")), ("Dimensions", p.get("dimensions"))]
    dl_html = "".join("<dt>%s</dt><dd>%s</dd>" % (k, esc(str(v if v not in (None, "") else "À vérifier"))) for k, v in dl)
    fortes = "".join("<li>%s</li>" % esc(x) for x in p.get("points_forts", []))
    faibles = "".join("<li>%s</li>" % esc(x) for x in p.get("points_faibles", []))
    prix = ""
    if p.get("prix"):
        prix = '<p class="small">Prix constaté au %s : %s — susceptible d\'évoluer.</p>' % (fr_date(p["prix_date"]), esc(p["prix"]))
    return (
        '<article class="prod"><h3>%s</h3><dl>%s</dl>'
        "<p><strong>Pourquoi ce produit peut convenir :</strong> %s</p>"
        "<p><strong>Pour quel utilisateur :</strong> %s</p>"
        "<p><strong>Points forts</strong></p><ul>%s</ul><p><strong>Limites</strong></p><ul>%s</ul>%s%s</article>"
        % (esc(p["nom"]), dl_html, esc(p.get("pourquoi", "")), esc(p.get("profil", "")), fortes, faibles, prix,
           amz_button("Voir le produit sur Amazon", amazon_product(p["asin"])))
    )


def validate_products():
    for p in PRODUITS:
        if not re.fullmatch(r"[A-Z0-9]{10}", p.get("asin", "")) or p["asin"] in ("XXXXXXXXXX", "0000000000"):
            sys.exit("ASIN invalide ou factice pour : " + str(p.get("nom")))
        if p.get("prix") and not p.get("prix_date"):
            sys.exit("prix_date requis pour : " + p["nom"])
        for pg in p.get("pages", []):
            if pg not in DOC:
                sys.exit("Page inconnue dans produits.py : " + pg)


# -------------------------------------------------------- pages documents
def render_sections(sections):
    out = []
    for i, s in enumerate(sections):
        out.append('<h2 id="s%d">%s</h2>' % (i + 1, esc(s["h"])))
        if s.get("p"):
            out.append(paras(s["p"]))
        if s.get("ul"):
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in s["ul"]))
        if s.get("ol"):
            out.append("<ol>%s</ol>" % "".join("<li>%s</li>" % inline(x) for x in s["ol"]))
        if s.get("table"):
            out.append(table_html(s["table"]))
        for h3, p3 in s.get("h3", []):
            out.append("<h3>%s</h3>%s" % (esc(h3), paras(p3)))
        if s.get("after"):
            out.append(paras(s["after"]))
        if s.get("illus"):
            out.append(figure(s["illus"]))
    return "".join(out)


def products_for(doc_id):
    return [p for p in PRODUITS if doc_id in p.get("pages", [])]


def render_doc(d):
    path = d["url"]
    secs = d["sections"]
    toc = [(("s%d" % (i + 1)), s["h"]) for i, s in enumerate(secs)]
    if d.get("tips"):
        toc.append(("conseils", "Conseils pratiques"))
    if d.get("mistakes"):
        toc.append(("erreurs", "Erreurs à éviter"))
    prods = products_for(d["id"])
    if d.get("amz") or prods:
        toc.append(("produits", "Produits pertinents"))
    if d.get("faq"):
        toc.append(("faq", "Questions fréquentes"))
    toc.append(("conclusion", "Conclusion"))

    body = ['<main id="contenu">', breadcrumb_html(crumbs_for(d)), '<article class="narrow">']
    body.append('<header class="article-head"><h1>%s</h1>' % esc(d["title"]))
    pub = d.get("published", PUB_DATE)
    upd = d.get("updated", PUB_DATE)
    body.append('<p class="meta">Par %s · Publié le %s · Mis à jour le %s</p>' % (AUTHOR, fr_date(pub), fr_date(upd)))
    body.append('<p class="lead">%s</p></header>' % inline(d["intro"]))
    if d.get("amz") or prods:
        body.append('<p class="small">Cette page contient des liens affiliés vers Amazon.fr. '
                    '<a href="@@ROOT@@affiliation/">En savoir plus sur l\'affiliation</a>.</p>')
    body.append('<div class="quick"><strong>Réponse rapide</strong>%s</div>' % paras(d["quick"]))
    body.append('<nav class="toc" aria-label="Sommaire"><strong>Sommaire</strong><ol>%s</ol></nav>'
                % "".join('<li><a href="#%s">%s</a></li>' % (a, esc(t)) for a, t in toc))
    ill_after = d.get("illus_after", 0)
    for i, s in enumerate(secs):
        body.append(render_sections([dict(s)]).replace('id="s1"', 'id="s%d"' % (i + 1)))
        if d.get("illus") and i == ill_after:
            body.append(figure(d["illus"]))
    if d.get("tips"):
        body.append('<section class="box tips" aria-labelledby="conseils"><h2 id="conseils">Conseils pratiques</h2><ul>%s</ul></section>'
                    % "".join("<li>%s</li>" % inline(x) for x in d["tips"]))
    if d.get("mistakes"):
        body.append('<section class="box warn" aria-labelledby="erreurs"><h2 id="erreurs">Erreurs à éviter</h2><ul>%s</ul></section>'
                    % "".join("<li>%s</li>" % inline(x) for x in d["mistakes"]))
    if prods:
        body.append('<section aria-labelledby="produits"><h2 id="produits">Produits pertinents</h2>'
                    '<div class="prod-grid">%s</div></section>' % "".join(product_card(p) for p in prods))
    elif d.get("amz"):
        body.append(
            '<section aria-labelledby="produits"><h2 id="produits">Produits pertinents</h2>'
            "<p>Nous n'avons pas encore de sélection de modèles vérifiés pour ce sujet. Pour parcourir ce qui existe, "
            "vous pouvez consulter les résultats Amazon.fr correspondants, puis appliquer les critères de ce guide "
            "(fiche produit, matériau, compatibilité, dimensions). Les prix et la disponibilité varient et ne sont pas garantis.</p>"
            '<p class="btn-row">%s</p></section>' % amz_button("Voir les options sur Amazon", amazon_search(d["amz"])))
    if d.get("faq"):
        body.append('<section aria-labelledby="faq"><h2 id="faq">Questions fréquentes</h2>%s</section>' % faq_html(d["faq"]))
    body.append('<h2 id="conclusion">Conclusion</h2>%s' % paras(d["conclusion"]))
    body.append('<p class="pubdate"><strong>Article publié le :</strong> %s<br><strong>Dernière mise à jour :</strong> %s<br>'
                "Contenu rédigé à titre informatif ; vérifiez toujours la notice de votre matériel et de votre plaque.</p>"
                % (fr_date(pub), fr_date(upd)))
    body.append("</article>")
    rel = [DOC[r] for r in d.get("related", [])]
    if rel:
        body.append('<section class="wrap" aria-labelledby="lire"><h2 id="lire">À lire également</h2>%s</section>'
                    % '<div class="grid">%s</div>' % "".join(card(r, "Lire") for r in rel))
    body.append("</main>")

    cr = crumbs_for(d)
    ld = [{
        "@context": "https://schema.org", "@type": "Article", "headline": d["title"], "description": d["desc"],
        "datePublished": pub, "dateModified": upd, "inLanguage": "fr",
        "author": {"@type": "Organization", "name": AUTHOR},
        "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE + "/"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": abs_url(path)},
    }, breadcrumb_ld(cr, path)]
    if d.get("faq"):
        ld.append(faq_ld(d["faq"]))
    page(path, d["meta_title"], d["desc"], "".join(body), active=d["cat"] if d["cat"] in dict(NAV) else None,
         crumbs=cr, ld=ld)


def crumbs_for(d):
    c = [("Accueil", "")]
    if d["cat"] != "home":
        c.append((CATS[d["cat"]][0], CATS[d["cat"]][1]))
    c.append((d.get("crumb", d["title"]), None))
    return c


# ------------------------------------------------------------ pages piliers
def render_category(key):
    cp = CP.CATEGORY_PAGES[key]
    path = URL[key]
    label = CATS[key][0]
    cr = [("Accueil", ""), (label, None)]
    body = ['<main id="contenu">', breadcrumb_html(cr), '<div class="narrow"><h1>%s</h1>' % esc(cp["h1"]),
            '<p class="lead">%s</p>' % inline(cp["intro"])]
    body.append('<div class="quick"><strong>À retenir</strong>%s</div>' % paras(cp["quick"]))
    if cp.get("illus"):
        body.append(figure(cp["illus"]))
    body.append(render_sections(cp["sections"]))
    body.append("</div>")
    for heading, ids in cp["lists"]:
        body.append('<section class="wrap"><h2>%s</h2>%s</section>' % (esc(heading), cards(ids)))
    if cp.get("amz"):
        body.append('<section class="wrap"><h2>Parcourir les options sur Amazon.fr</h2>'
                    "<p>Ces liens ouvrent des recherches Amazon.fr, sans classement ni recommandation de notre part. "
                    '<a href="@@ROOT@@affiliation/">Informations sur l\'affiliation</a>.</p><p class="btn-row">%s</p></section>'
                    % "".join(amz_button(l, amazon_search(q)) for l, q in cp["amz"]))
    if key == "comparatifs":
        body.append(comparatif_block())
    if cp.get("faq"):
        body.append('<section class="narrow"><h2>Questions fréquentes</h2>%s</section>' % faq_html(cp["faq"]))
    body.append("</main>")
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": cp["meta_title"], "description": cp["desc"],
           "inLanguage": "fr", "url": abs_url(path)}, breadcrumb_ld(cr, path)]
    if cp.get("faq"):
        ld.append(faq_ld(cp["faq"]))
    page(path, cp["meta_title"], cp["desc"], "".join(body), active=key if key in dict(NAV) else None, ld=ld)


def comparatif_block():
    if PRODUITS:
        head = ["Produit", "Marque", "Pièces", "Matériau", "Revêtement", "Induction", "Four", "Lave-vaisselle"]
        rows = [[p["nom"], p.get("marque") or "À vérifier", str(p.get("pieces") or "À vérifier"),
                 p.get("materiau") or "À vérifier", p.get("revetement") or "À vérifier", fmt_bool(p.get("induction")),
                 p.get("four") or "À vérifier", fmt_bool(p.get("lave_vaisselle"))] for p in PRODUITS]
        return ('<section class="wrap"><h2>Tableau comparatif</h2>%s<h2>Fiches détaillées</h2><div class="prod-grid">%s</div>'
                '<p class="small">Les avis éventuellement mentionnés proviennent d\'Amazon et ne sont pas collectés par ce site. '
                "Prix et disponibilité sur Amazon.fr, susceptibles d'évoluer.</p></section>"
                % (table_html({"head": head, "rows": rows, "caption": "Comparatif des produits sélectionnés"}),
                   "".join(product_card(p) for p in PRODUITS)))
    return ('<section class="wrap"><h2>Sélection de produits</h2>'
            '<div class="notice"><p><strong>Aucun produit n\'est présenté pour le moment.</strong> Nous n\'ajoutons un modèle que '
            "lorsque son existence et ses caractéristiques ont été vérifiées sur sa fiche Amazon.fr, afin de ne jamais afficher de prix, "
            "de note ou de caractéristique inventés.</p></div>"
            "<p>Voici les informations que comportera chaque fiche produit, pour que vous sachiez à quoi vous attendre :</p>%s</section>"
            % table_html({"head": ["Information", "Pourquoi elle compte"], "caption": "Contenu d'une fiche produit",
                          "rows": [
                              ["Matériau et revêtement", "Ils déterminent la cuisson, l'entretien et la durée de vie."],
                              ["Compatibilité induction", "Un fond non compatible ne chauffe pas sur une plaque à induction."],
                              ["Four et lave-vaisselle", "Les limites de température et de lavage dépendent du fabricant."],
                              ["Poignées et dimensions", "Elles conditionnent la prise en main, le rangement et les usages."],
                              ["Points forts et limites", "Chaque produit a des compromis ; nous les indiquons."],
                              ["Profil d'utilisateur", "Petit foyer, famille, induction, cuisine intensive, budget limité…"],
                          ]}))


# ------------------------------------------------------------------ accueil
def render_home():
    h = CP.HOME
    b = ['<main id="contenu"><section class="hero"><div class="wrap hero-in"><div>'
         '<p class="kicker">Guide indépendant</p><h1>Batterie de Cuisine</h1>'
         '<p class="slogan">%s</p><p class="lead">%s</p>'
         '<p class="btn-row"><a class="btn" href="@@ROOT@@guides-achat/">Découvrir les guides</a>'
         '<a class="btn btn-ghost" href="@@ROOT@@materiaux/">Comprendre les matériaux</a></p></div>'
         '<div><img src="@@ROOT@@assets/illustrations/tailles-pieces.svg" width="800" height="450" '
         'alt="Silhouettes de casseroles, d\'une poêle et d\'un faitout de tailles différentes">'
         "</div></div></section>" % (esc(SLOGAN), esc(h["hero_text"]))]
    b.append('<section class="section"><div class="narrow"><h2>%s</h2>%s</div></section>' % (esc(h["intro_h"]), paras(h["intro"])))
    # Section 1
    b.append('<section class="section alt"><div class="wrap"><h2>Comment choisir une batterie de cuisine ?</h2>'
             "<p>%s</p><div class=\"grid\">%s</div><p><a class=\"btn\" href=\"@@ROOT@@%s\">Lire le guide complet</a></p></div></section>"
             % (inline(h["criteres_intro"]),
                "".join('<article class="card"><h3>%s</h3><p>%s</p></article>' % (esc(t), inline(p)) for t, p in h["criteres"]),
                URL["g-choisir"]))
    # Section 2
    b.append('<section class="section"><div class="wrap"><h2>Comprendre les matériaux</h2><p>%s</p><div class="grid">%s</div></div></section>'
             % (inline(h["materiaux_intro"]),
                "".join('<article class="card"><h3><a href="@@ROOT@@%s">%s</a></h3><p>%s</p></article>' % (URL[i], esc(t), esc(p))
                        for i, t, p in h["materiaux"])))
    # Section 3 induction
    b.append('<section class="section"><div class="wrap"><div class="band"><div><h2>Vous cuisinez à induction ?</h2>%s'
             '<p class="btn-row"><a class="btn" href="@@ROOT@@induction/">Voir le guide induction</a></p></div>'
             '<div><img src="@@ROOT@@assets/illustrations/induction-principe.svg" width="800" height="450" loading="lazy" '
             'alt="Schéma du principe de l\'induction : une bobine chauffe le fond ferromagnétique de la casserole"></div></div></div></section>'
             % paras(h["induction"]))
    # Section pièces / besoins
    b.append('<section class="section alt"><div class="narrow"><h2>%s</h2>%s</div></section>' % (esc(h["pieces_h"]), paras(h["pieces"])))
    # Section 4 guides
    b.append('<section class="section"><div class="wrap"><h2>Nos guides d\'achat</h2>%s'
             '<p><a class="btn btn-ghost" href="@@ROOT@@guides-achat/">Tous les guides d\'achat</a></p></div></section>' % cards(h["guides"]))
    # Section 5 entretien
    b.append('<section class="section alt"><div class="wrap"><h2>Bien entretenir sa batterie de cuisine</h2><div class="grid">%s</div>'
             '<p><a class="btn btn-ghost" href="@@ROOT@@conseils/">Tous nos conseils</a></p></div></section>'
             % "".join('<article class="card"><h3><a href="@@ROOT@@%s">%s</a></h3><p>%s</p></article>' % (URL[i], esc(t), esc(p))
                       for i, t, p in h["entretien"]))
    # Section 6 FAQ
    faq = CP.FAQ_GENERALE[:8]
    b.append('<section class="section"><div class="narrow"><h2>Questions fréquentes</h2>%s'
             '<p><a href="@@ROOT@@faq/">Voir toute la FAQ</a></p></div></section>' % faq_html(faq))
    b.append('<section class="section"><div class="narrow"><div class="notice"><p><strong>Indépendance éditoriale.</strong> %s</p>'
             '<p><strong>Liens affiliés.</strong> Certains liens présents sur ce site sont des liens affiliés. Si vous effectuez un achat '
             "après avoir cliqué sur l'un de ces liens, nous pouvons percevoir une commission, sans coût supplémentaire pour vous. "
             '<a href="@@ROOT@@affiliation/">En savoir plus</a>.</p></div></div></section></main>' % esc(h["independance"]))
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE + "/", "inLanguage": "fr",
           "description": h["meta_desc"],
           "potentialAction": {"@type": "SearchAction", "target": SITE + "/recherche/?q={search_term_string}",
                               "query-input": "required name=search_term_string"}},
          {"@context": "https://schema.org", "@type": "Organization", "name": SITE_NAME, "url": SITE + "/",
           "logo": SITE + "/assets/icons/logo.svg"}]
    page("", h["meta_title"], h["meta_desc"], "".join(b), active="home", ld=ld)


# ---------------------------------------------------- pages simples / légales
def render_simple(key, extra_ld=None):
    p = CP.SIMPLE[key]
    path = URL[key]
    cr = [("Accueil", ""), (p["crumb"], None)]
    body = ('<main id="contenu">%s<div class="narrow"><h1>%s</h1>%s</div></main>'
            % (breadcrumb_html(cr), esc(p["h1"]), p["body"]))
    page(path, p["meta_title"], p["desc"], body, ld=[breadcrumb_ld(cr, path)] + (extra_ld or []), noindex=p.get("noindex", False))


def render_faq_page():
    path = URL["faq"]
    cr = [("Accueil", ""), ("FAQ", None)]
    body = ('<main id="contenu">%s<div class="narrow"><h1>Questions fréquentes sur les batteries de cuisine</h1>'
            '<p class="lead">Des réponses courtes et précises aux questions les plus posées. Chaque réponse renvoie vers un guide détaillé.</p>%s'
            "</div></main>" % (breadcrumb_html(cr), faq_html(CP.FAQ_GENERALE)))
    page(path, "FAQ batterie de cuisine : matériaux, induction, entretien",
         "Réponses claires aux questions fréquentes : meilleure matière, inox et induction, nombre de casseroles, four, entretien, poignées amovibles.",
         body, ld=[breadcrumb_ld(cr, path), faq_ld(CP.FAQ_GENERALE)])


def render_articles_hub():
    path = URL["articles"]
    cr = [("Accueil", ""), ("Tous les articles", None)]
    parts = []
    for key in ["guides", "induction", "materiaux", "revetements", "comparatifs", "conseils"]:
        ids = [d["id"] for d in DOCS if d["cat"] == key]
        parts.append('<section class="wrap"><h2>%s</h2>%s</section>' % (CATS[key][0], cards(ids)))
    body = ('<main id="contenu">%s<div class="narrow"><h1>Tous les articles</h1><p class="lead">L\'ensemble des guides, comparatifs '
            "et conseils du site, classés par thème.</p></div>%s</main>" % (breadcrumb_html(cr), "".join(parts)))
    page(path, "Tous les articles : guides, comparatifs et conseils",
         "Liste complète des guides d'achat, articles sur les matériaux, l'induction, les revêtements et conseils d'entretien des batteries de cuisine.",
         body, ld=[breadcrumb_ld(cr, path)])


def render_search_page():
    path = URL["recherche"]
    body = ('<main id="contenu"><div class="narrow"><h1>Recherche</h1>%s<p id="resultats-statut" role="status"></p>'
            '<div id="resultats" class="search-page"></div><noscript><p>La recherche nécessite JavaScript. '
            'Vous pouvez parcourir la page <a href="@@ROOT@@articles/">Tous les articles</a>.</p></noscript></div></main>'
            % search_box("page"))
    page(path, "Recherche dans les guides", "Recherche interne dans les guides, comparatifs et conseils sur les batteries de cuisine.",
         body, noindex=True)


def render_404():
    body = ('<main id="contenu"><div class="narrow" style="padding:3rem 0"><h1>Cette page n\'existe pas.</h1>'
            "<p>L'adresse est peut-être erronée ou la page a été déplacée. Voici quelques pistes :</p>"
            '<p class="btn-row"><a class="btn" href="@@ROOT@@">Retour à l\'accueil</a>'
            '<a class="btn btn-ghost" href="@@ROOT@@guides-achat/">Guides d\'achat</a>'
            '<a class="btn btn-ghost" href="@@ROOT@@batteries-de-cuisine/">Batteries de cuisine</a></p>'
            "<h2>Rechercher dans le site</h2>%s</div></main>" % search_box("404"))
    page("404.html", "Page introuvable", "Cette page n'existe pas. Retournez à l'accueil ou utilisez la recherche.", body,
         noindex=True, root_abs=True)


# --------------------------------------------------------- fichiers annexes
def write(path, content):
    dest = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(content)


def write_assets():
    for name, content in illustrations.build_all().items():
        write("assets/illustrations/" + name, content)
    write("assets/icons/logo.svg", illustrations.LOGO)
    write("assets/icons/favicon.svg", illustrations.LOGO)


def write_search_index():
    entries = []
    for d in DOCS:
        entries.append({"t": d["title"], "u": d["url"], "c": CATS[d["cat"]][0], "d": d["desc"], "k": d.get("kw", "")})
    for key, cp in CP.CATEGORY_PAGES.items():
        entries.append({"t": cp["h1"], "u": URL[key], "c": "Rubrique", "d": cp["desc"], "k": cp.get("kw", "")})
    entries.append({"t": "Questions fréquentes", "u": URL["faq"], "c": "FAQ", "d": "Réponses aux questions fréquentes sur les batteries de cuisine.",
                    "k": "faq questions réponses"})
    write("js/search-index.js", "window.SEARCH_INDEX=" + json.dumps(entries, ensure_ascii=False, separators=(",", ":")) + ";\n")


def write_sitemap_robots():
    urls = [""] + [URL[k] for k in CATS] + [URL[k] for k in ("faq", "articles", "apropos", "editoriale", "affiliation", "contact",
                                                              "mentions", "confidentialite", "cookies")] + [d["url"] for d in DOCS]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        xml.append("  <url><loc>%s</loc><lastmod>%s</lastmod></url>" % (abs_url(u), PUB_DATE))
    xml.append("</urlset>")
    write("sitemap.xml", "\n".join(xml) + "\n")
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /recherche/\nDisallow: /tools/\n\nSitemap: %s/sitemap.xml\n" % SITE)
    write("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
                      "  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"
                      "/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n"
                      "/css/*\n  Cache-Control: public, max-age=3600\n/js/*\n  Cache-Control: public, max-age=3600\n")


# ------------------------------------------------------------ vérifications
def check():
    problems = []
    titles = {}
    for d in DOCS:
        for k in ("id", "cat", "url", "title", "meta_title", "desc", "intro", "quick", "sections", "conclusion"):
            if k not in d:
                problems.append("%s : champ manquant %s" % (d.get("id"), k))
        if d["meta_title"] in titles:
            problems.append("title en double : " + d["meta_title"])
        titles[d["meta_title"]] = d["id"]
        n = len(d["desc"])
        if n < 120 or n > 165:
            WARNINGS.append("meta description %d car. : %s" % (n, d["id"]))
        if len(d["meta_title"]) > 70:
            WARNINGS.append("title long (%d) : %s" % (len(d["meta_title"]), d["id"]))
        for r in d.get("related", []):
            if r not in DOC:
                problems.append("%s : article associé inconnu %s" % (d["id"], r))
    # liens internes dans les fichiers HTML
    for dirpath, dirs, files in os.walk(OUT):
        dirs[:] = [x for x in dirs if x not in (".git", "tools")]
        for fn in files:
            if not fn.endswith(".html"):
                continue
            fp = os.path.join(dirpath, fn)
            txt = open(fp, encoding="utf-8").read()
            rel = os.path.relpath(fp, OUT)
            for m in re.finditer(r'(?:href|src)="([^"]+)"', txt):
                u = m.group(1)
                if re.match(r"(https?:|mailto:|#|data:)", u):
                    continue
                u = u.split("#")[0].split("?")[0]
                if not u:
                    continue
                base = OUT if u.startswith("/") else dirpath
                target = os.path.normpath(os.path.join(base, u.lstrip("/")))
                if not (os.path.isfile(target) or os.path.isfile(os.path.join(target, "index.html"))):
                    problems.append("%s : lien cassé %s" % (rel, u))
            if "<h1" in txt and txt.count("<h1") != 1:
                problems.append("%s : H1 non unique" % rel)
    return problems


def main():
    global SITE
    ap = argparse.ArgumentParser()
    ap.add_argument("--domain", default=PLACEHOLDER_DOMAIN, help="ex. https://mon-domaine.fr (sans / final)")
    args = ap.parse_args()
    SITE = args.domain.rstrip("/")
    validate_products()
    write_assets()
    for d in DOCS:
        render_doc(d)
    for key in CATS:
        render_category(key)
    render_home()
    for key in ("affiliation", "contact", "mentions", "confidentialite", "cookies", "apropos", "editoriale"):
        render_simple(key)
    render_faq_page()
    render_articles_hub()
    render_search_page()
    render_404()
    write_search_index()
    write_sitemap_robots()
    problems = check()
    words = 0
    for d in DOCS:
        words += len(re.findall(r"\w+", " ".join([d["intro"], d["quick"], d["conclusion"]] + [s.get("p", "") for s in d["sections"]])))
    print("Pages documents : %d | mots (approx.) : %d | domaine : %s" % (len(DOCS), words, SITE))
    for w in WARNINGS:
        print("AVERTISSEMENT", w)
    for p in problems:
        print("ERREUR", p)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
