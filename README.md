# Batterie de Cuisine — site statique

Guide éditorial indépendant sur les batteries de cuisine (matériaux, revêtements, induction, entretien), avec liens affiliés Amazon.fr (tracking ID `amalys-21`).

Site 100 % statique : HTML, CSS et un peu de JavaScript. Aucun serveur Node.js, aucune dépendance, aucun build côté Cloudflare.

## Déploiement

### Étape 1 — Créer un dépôt GitHub
Créez un dépôt vide (par exemple `batterie-de-cuisine`), sur la branche `main`.

### Étape 2 — Importer les fichiers
Importez **tout le contenu de ce dossier** à la racine du dépôt (y compris `tools/`, utile pour régénérer le site). Avec Git :

```bash
git init -b main
git add .
git commit -m "Site Batterie de Cuisine"
git remote add origin https://github.com/VOTRE-COMPTE/batterie-de-cuisine.git
git push -u origin main
```

### Étape 3 — Connecter le dépôt à Cloudflare Pages
Dans Cloudflare : *Workers & Pages → Create → Pages → Connect to Git*, puis choisissez le dépôt.

### Étape 4 — Configurer

```text
Production branch: main
Build command: aucune
Output directory: /
```

### Étape 5 — Lancer le premier déploiement
Cliquez sur *Save and Deploy*.

### Étape 6 — Vérifier
- accueil et menu (y compris le menu mobile) ;
- articles et recherche interne ;
- liens internes et boutons Amazon ;
- affichage mobile ;
- pages légales (mentions légales, confidentialité, cookies, affiliation, contact) ;
- `/sitemap.xml` et `/robots.txt`.

## ⚠️ Domaine : à renseigner après achat

Le domaine n'est pas encore choisi. Les adresses absolues exigées par le SEO (balise canonical, Open Graph, JSON-LD, `sitemap.xml`, `robots.txt`) contiennent donc le texte provisoire `https://DOMAINE-A-DEFINIR`. Tous les liens du site, eux, sont relatifs et fonctionnent sans domaine.

Dès que le domaine est connu, regénérez le site (Python 3.8+, aucune installation) :

```bash
python3 tools/build.py --domain https://votre-domaine.fr
```

puis poussez les fichiers modifiés (`git add . && git commit -m "Domaine" && git push`). Sans Python, une recherche/remplacement de `https://DOMAINE-A-DEFINIR` dans tous les fichiers donne le même résultat. Ensuite, déclarez `https://votre-domaine.fr/sitemap.xml` dans Google Search Console.

## Structure

```text
/
├── index.html, 404.html, robots.txt, sitemap.xml, _headers
├── batteries-de-cuisine/  materiaux/  revetements/  induction/
├── guides-achat/  conseils/  comparatifs/  articles/  faq/
├── a-propos/  politique-editoriale/  affiliation/  contact/
├── mentions-legales/  politique-confidentialite/  cookies/  recherche/
├── css/style.css   js/main.js   js/search-index.js
├── assets/illustrations/  (SVG pédagogiques)   assets/icons/
└── tools/  (générateur Python et contenus)
```

Remarque : `404.html` utilise des chemins partant de la racine (`/css/…`) car Cloudflare Pages l'affiche à n'importe quelle adresse inconnue ; c'est la seule page dans ce cas.

## Modifier le contenu

Les pages sont générées à partir de fichiers Python lisibles dans `tools/` :

| Fichier | Contenu |
|---|---|
| `content_guides.py` | Guides d'achat |
| `content_induction.py` | Articles induction |
| `content_inox.py` | Inox, fiches matériaux, conseils |
| `content_revetements.py` | Revêtements |
| `content_comparatifs.py` | Comparatifs |
| `content_pages.py` | Accueil, pages piliers, FAQ, pages légales |
| `illustrations.py` | Illustrations SVG |
| `produits.py` | Produits Amazon (vide pour l'instant) |

Après modification : `python3 tools/build.py`. Le script vérifie les liens internes, l'unicité des titres et la longueur des meta descriptions.

### Ajouter un article
Ajoutez un bloc dans l'un des fichiers `content_*.py` en copiant la structure d'un article existant (`id`, `url`, `title`, `meta_title`, `desc`, `intro`, `quick`, `sections`, `faq`, `related`…). Il apparaît automatiquement dans les listes, le sitemap et la recherche. Les liens internes s'écrivent `{{id-de-l-article|texte du lien}}`. Les sujets déjà prévus (batterie 3, 5, 7, 10 ou 12 pièces, étudiant, petit appartement, made in France, compatible four, compatible lave-vaisselle, professionnelle…) s'ajoutent de cette façon, en veillant à ce que chaque page réponde à une intention de recherche distincte.

### Ajouter des produits Amazon réels
Ouvrez `tools/produits.py`, copiez le modèle `MODELE`, renseignez **uniquement des informations vérifiées** sur la fiche Amazon.fr (ASIN réel de l'URL `…/dp/ASIN`), puis relancez le build. Le générateur construit le lien `https://www.amazon.fr/dp/ASIN?tag=amalys-21`, refuse tout ASIN invalide et ajoute la mention « Prix constaté au … — susceptible d'évoluer » si un prix est renseigné. Tant que la liste est vide, les pages affichent un lien de recherche Amazon.fr balisé `amalys-21`.

## Choix éditoriaux et garde-fous

- Aucun ASIN, prix, note, avis ou caractéristique produit inventé.
- Aucune photographie : uniquement des illustrations SVG originales.
- Aucun outil de mesure d'audience ni cookie ; la page cookies le précise et devra être mise à jour si un outil est ajouté.
- Pas de formulaire de contact (aucun backend) : l'adresse e-mail est affichée.
- Les affirmations sanitaires sont évitées ; les sujets réglementaires (PFAS) renvoient vers les sources officielles.
- Les liens Amazon portent `rel="sponsored nofollow noopener"`.
- Mention « Partenaire Amazon » en pied de page, sur la page affiliation et dans les mentions légales.
