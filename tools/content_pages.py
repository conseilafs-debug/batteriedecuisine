"""Accueil, pages piliers, FAQ générale et pages simples / légales."""

# ----------------------------------------------------------------- ACCUEIL
HOME = {
    "meta_title": "Batterie de cuisine : guide pour bien choisir et bien cuisiner",
    "meta_desc": "Comment choisir une batterie de cuisine ? Matériaux, revêtements, induction, entretien : guides indépendants et comparatifs pour bien vous équiper.",
    "hero_text": "Guides, conseils et comparatifs pour comprendre les batteries de cuisine et choisir les équipements adaptés à votre façon de cuisiner.",
    "intro_h": "Une batterie de cuisine adaptée à votre façon de cuisiner",
    "intro": (
        "Choisir une batterie de cuisine ne consiste pas seulement à compter le nombre de casseroles. Le matériau, le type de revêtement, la compatibilité avec l'induction, les dimensions et la qualité des poignées peuvent avoir beaucoup plus d'importance.\n\n"
        "Ce site est un guide éditorial indépendant : il explique les notions techniques avec des mots simples et des illustrations, compare les options et vous aide à décider selon vos besoins, votre plaque de cuisson et votre budget. "
        "Il ne s'agit pas d'un catalogue : chaque page répond à une question précise."
    ),
    "criteres_intro": "Sept critères suffisent à faire le tour de la question. Voici ce que chacun change concrètement.",
    "criteres": [
        ("Le matériau", "Inox, aluminium, fonte, cuivre ou multicouche : il détermine la chauffe, le poids et l'entretien."),
        ("Le revêtement", "Antiadhésif, céramique ou sans revêtement : il influence l'adhérence des aliments et la durée de vie."),
        ("Le nombre de pièces", "Un chiffre trompeur : couvercles et ustensiles sont souvent comptés. Regardez les récipients utiles."),
        ("L'induction", "Un fond compatible est indispensable sur une plaque à induction."),
        ("Les poignées", "Fixes, amovibles, résistantes au four : elles conditionnent la prise en main et le rangement."),
        ("L'entretien", "Lave-vaisselle, nettoyage à la main, précautions : un bon matériel est un matériel qu'on entretient."),
        ("Le budget", "Raisonnez en coût par année d'usage plutôt qu'en prix d'achat."),
    ],
    "materiaux_intro": "Chaque matériau a ses forces et ses limites. Voici les principaux, avec un tableau comparatif complet sur la {{materiaux|page matériaux}}.",
    "materiaux": [
        ("m-inox", "Inox", "Robuste, neutre et durable, avec un petit apprentissage pour la cuisson."),
        ("f-aluminium", "Aluminium", "Léger et réactif, très présent dans les poêles à revêtement."),
        ("f-fonte", "Fonte", "Lourde et lente à chauffer, excellente pour mijoter et saisir."),
        ("f-cuivre", "Cuivre", "Très réactif mais exigeant à entretenir."),
        ("m-multicouche", "Multicouche", "Inox complété par un cœur conducteur pour une chauffe régulière."),
    ],
    "induction": (
        "Sur une plaque à induction, seule une casserole au fond ferromagnétique chauffe. Pictogramme, test de l'aimant, diamètre du fond : quelques vérifications suffisent pour éviter une mauvaise surprise.\n\n"
        "Notre guide explique le fonctionnement de l'induction, les matériaux compatibles et les erreurs fréquentes."
    ),
    "pieces_h": "Quelle batterie choisir selon vos besoins, et pourquoi le nombre de pièces ne suffit pas",
    "pieces": (
        "Une batterie annoncée « 10 pièces » peut contenir quatre ou cinq récipients de cuisson : les couvercles, les ustensiles et les poignées amovibles sont souvent comptés. Pour comparer, regardez la liste détaillée et la qualité des pièces, pas le chiffre.\n\n"
        "**Pour une ou deux personnes**, deux casseroles, une poêle et un petit faitout suffisent généralement. **Pour une famille**, privilégiez des diamètres plus grands et un faitout généreux. **Pour débuter**, trois pièces polyvalentes valent mieux qu'un grand lot. "
        "**Pour une cuisine intensive**, orientez-vous vers des matériaux sans revêtement fragile.\n\n"
        "Notre guide {{g-pieces|combien de pièces faut-il ?}} détaille ces repères."
    ),
    "guides": ["g-choisir", "g-famille", "g-pieces", "g-debuter", "g-durable", "g-criteres", "g-quotidien", "g-budget"],
    "entretien": [
        ("c-nettoyer-inox", "Nettoyer l'inox", "Eau chaude, éponge non abrasive, bicarbonate ou vinaigre selon les traces."),
        ("r-entretien", "Préserver l'antiadhésif", "Feu moyen, ustensiles non métalliques, lavage doux."),
        ("c-durer", "Faire durer sa batterie", "Éviter les chocs thermiques, nettoyer à temps, ranger avec soin."),
        ("c-ranger", "Bien ranger ses casseroles", "Feutres, supports à couvercles, empilement protégé."),
    ],
    "independance": "Ce site est un guide éditorial indépendant. Ses contenus visent à informer ; aucun fabricant n'intervient dans leur rédaction. Il peut contenir des liens affiliés, signalés comme tels.",
}

# ------------------------------------------------------------- FAQ GÉNÉRALE
FAQ_GENERALE = [
    ("Quelle est la meilleure matière pour une batterie de cuisine ?", "Il n'existe pas de matière universellement meilleure. L'inox multicouche est un excellent polyvalent, la fonte est idéale pour mijoter, l'aluminium convient aux poêles légères. Voir la page {{materiaux|matériaux}}."),
    ("L'inox est-il adapté à l'induction ?", "Souvent oui, lorsque le fond comporte une couche ferromagnétique. Certaines nuances, comme le 18/10, sont très peu magnétiques et nécessitent ce fond ajouté. Voir {{i-materiau|le guide des matériaux pour l'induction}}."),
    ("Combien de casseroles faut-il ?", "Pour la plupart des foyers, deux ou trois casseroles de diamètres différents, un faitout et une ou deux poêles suffisent. Voir {{g-pieces|combien de pièces}}."),
    ("Une batterie de cuisine est-elle plus intéressante qu'un achat à l'unité ?", "Cela dépend. Un ensemble est cohérent et pratique ; l'achat à l'unité évite les pièces inutiles. Voir {{x-complete|le comparatif}}."),
    ("Comment entretenir l'inox ?", "Eau chaude et éponge non abrasive pour l'usage courant, bicarbonate pour les résidus, vinaigre blanc pour le calcaire, puis séchage. Voir {{c-nettoyer-inox|l'entretien de l'inox}}."),
    ("Quelle différence entre inox et aluminium ?", "L'aluminium est léger et chauffe vite ; l'inox est plus robuste et plus neutre mais conduit moins bien la chaleur en monocouche. Voir {{x-alu-inox|aluminium ou inox}}."),
    ("Peut-on mettre une batterie de cuisine au four ?", "Cela dépend du matériau, des poignées et des couvercles : la température maximale est indiquée par le fabricant. Vérifiez la notice avant d'enfourner."),
    ("Les poignées amovibles sont-elles pratiques ?", "Elles économisent de la place et facilitent le passage au four, mais le mécanisme doit être solide. Voir {{x-poignees|les poignées amovibles}}."),
    ("Quelle batterie pour une petite cuisine ?", "Privilégiez des pièces polyvalentes et empilables, éventuellement à poignées amovibles. Voir {{x-empilable|les batteries empilables}}."),
    ("Comment choisir une batterie durable ?", "Misez sur des matériaux sans revêtement fragile, un fond épais, des poignées bien fixées et une garantie claire. Voir {{g-durable|le guide durabilité}}."),
]

# ---------------------------------------------------------- PAGES PILIERS
CATEGORY_PAGES = {
    "batteries": {
        "h1": "Batteries de cuisine : formats, pièces, matériaux et durabilité",
        "meta_title": "Batteries de cuisine : guides d'achat, matériaux et pièces",
        "desc": "Tout comprendre pour choisir une batterie de cuisine : formats, nombre de pièces, matériaux, compatibilité avec les plaques, rangement et durabilité.",
        "kw": "batterie de cuisine formats pièces matériaux plaques rangement durabilité",
        "intro": "Cette page rassemble les points essentiels pour choisir une batterie de cuisine : quels formats, combien de pièces, quels matériaux, quelle compatibilité avec votre plaque et comment la ranger.",
        "quick": "Partez de votre plaque, puis de ce que vous cuisinez. Le matériau, le fond et les dimensions comptent plus que le nombre de pièces annoncé.",
        "illus": ("tailles-pieces.svg", "Silhouettes de casseroles de 16, 18 et 20 cm, d'une poêle et d'un faitout.", "Tailles courantes d'une batterie de cuisine, à titre indicatif."),
        "sections": [
            {"h": "Les formats et les pièces", "p": "Casseroles, poêles, faitouts, sauteuses : chaque pièce a un rôle. Une batterie complète en réunit plusieurs, mais le nombre annoncé inclut parfois couvercles et accessoires. Voir {{g-pieces|combien de pièces}}."},
            {"h": "Les matériaux et les plaques", "p": "Le matériau détermine la chauffe et l'entretien, la plaque détermine la compatibilité. Voir la page {{materiaux|matériaux}} et la page {{induction|induction}}."},
            {"h": "Rangement et durabilité", "p": "Des pièces empilables ou à poignées amovibles gagnent de la place ; des matériaux robustes et un bon entretien font durer l'ensemble. Voir {{g-durable|la durabilité}}."},
        ],
        "lists": [("Les guides pour bien choisir", ["g-choisir", "g-famille", "g-pieces", "g-debuter", "g-durable", "g-criteres", "g-quotidien", "g-budget"]),
                  ("Formats et rangement", ["x-complete", "x-poignees", "x-empilable", "c-ranger"])],
        "amz": [("Voir les options sur Amazon : batterie de cuisine", "batterie de cuisine"), ("Voir les options sur Amazon : induction", "batterie de cuisine induction")],
    },
    "materiaux": {
        "h1": "Matériaux d'une batterie de cuisine : inox, aluminium, fonte, cuivre",
        "meta_title": "Matériaux d'une batterie de cuisine : inox, alu, fonte, cuivre",
        "desc": "Inox, aluminium, fonte, cuivre, acier et multicouche : comparatif simple des matériaux de batterie de cuisine, avec chauffe, durabilité, entretien et induction.",
        "kw": "matériaux batterie de cuisine inox aluminium fonte cuivre acier multicouche comparatif",
        "intro": "Le matériau décide de la façon dont la casserole chauffe, de son poids, de son entretien et de sa compatibilité avec l'induction. Voici les principaux, présentés simplement.",
        "quick": "Il n'y a pas de matériau idéal : l'inox multicouche est un polyvalent, la fonte excelle pour mijoter, l'aluminium est léger et réactif, le cuivre est exigeant. Les valeurs du tableau sont des tendances générales ; chaque produit reste à vérifier.",
        "illus": ("materiaux-comparaison.svg", "Tableau à points comparant aluminium, cuivre, inox multicouche et fonte sur la réactivité, la rétention de chaleur et le poids.", "Tendances générales, variables selon l'épaisseur et la construction."),
        "sections": [
            {"h": "Tableau comparatif", "p": "Ce tableau résume des tendances générales. Les caractéristiques exactes dépendent de l'épaisseur, de la construction et du fabricant.", "table": {"caption": "Comparatif général des matériaux", "head": ["Matériau", "Chauffe", "Durabilité", "Entretien", "Induction"], "rows": [
                ["Inox", "Moyenne en monocouche, régulière en multicouche", "Très bonne", "Simple, souvent lave-vaisselle", "Selon la nuance et le fond"],
                ["Aluminium", "Rapide et réactive", "Moyenne : sensible aux rayures et déformations", "Variable (aluminium nu plus sensible)", "Non, sauf fond ajouté"],
                ["Fonte", "Lente à monter, très bonne rétention", "Très longue si bien entretenue", "Fonte brute à huiler et sécher ; émaillée plus simple", "Oui"],
                ["Cuivre", "Très rapide et réactive", "Longue, mais exigeante", "Exigeant (ternissement, doublure)", "Non, sauf fond ajouté"],
                ["Acier", "Rapide", "Longue", "À culotter, à sécher soigneusement", "Oui"],
                ["Multicouche", "Régulière grâce au cœur conducteur", "Très bonne", "Simple", "Oui si couche extérieure ferromagnétique"]]}},
            {"h": "Comment choisir", "p": "Pensez d'abord à votre plaque et à votre façon de cuisiner. Pour mijoter et saisir, la fonte est une valeur sûre ; pour une cuisine variée et durable, l'inox multicouche est un bon compromis ; pour des poêles légères, l'aluminium est courant. Voir aussi {{i-materiau|le guide induction}} et {{x-alu-inox|aluminium ou inox}}."},
        ],
        "lists": [("Les matériaux en détail", ["m-inox", "m-multicouche", "m-inox1810", "f-aluminium", "f-fonte", "f-cuivre", "f-acier"]),
                  ("À lire aussi", ["i-materiau", "x-alu-inox", "r-sans"])],
        "amz": [("Voir les options sur Amazon : batterie inox", "batterie de cuisine inox"), ("Voir les options sur Amazon : fonte", "cocotte fonte")],
    },
    "revetements": {
        "h1": "Revêtements : antiadhésif, céramique, PTFE ou sans revêtement",
        "meta_title": "Revêtements de batterie de cuisine : antiadhésif, céramique",
        "desc": "Antiadhésif, céramique, PTFE, sans revêtement : comprendre les différents revêtements de poêles et casseroles, leurs avantages, leurs précautions et leur entretien.",
        "kw": "revêtement antiadhésif céramique PTFE sans revêtement entretien poêle",
        "intro": "Un revêtement est une couche très fine appliquée sur le métal pour limiter l'adhérence des aliments. Il apporte du confort, mais c'est une pièce d'usure. Voici les principales familles.",
        "quick": "Antiadhésif et céramique facilitent la cuisson mais s'usent ; sans revêtement, la batterie dure plus longtemps mais demande un peu de technique. Ce site ne donne pas de conseil sanitaire : pour toute question réglementaire, consultez les sources officielles.",
        "illus": ("coupe-antiadhesif.svg", "Coupe schématique d'une poêle antiadhésive : revêtement, couche d'accroche, corps métallique.", "Un revêtement est une couche très fine posée sur un corps métallique."),
        "sections": [
            {"h": "Les familles de revêtements", "table": {"caption": "Comparatif pédagogique des revêtements", "head": ["Revêtement", "Principe", "Atouts", "Précautions"], "rows": [
                ["Antiadhésif (PTFE)", "Polymère fluoré en fines couches", "Cuisson facile, nettoyage rapide", "Éviter surchauffe, rayures, ustensiles métalliques"],
                ["Céramique (minéral)", "Couche minérale", "Présentée comme alternative sans PTFE", "Éviter chocs thermiques et abrasifs"],
                ["Revêtements renforcés", "Couches multiples ou particules ajoutées", "Annoncés plus résistants par les fabricants", "Mêmes précautions : vérifier la garantie"],
                ["Sans revêtement", "Métal nu : inox, fonte, acier", "Très durable, supporte les ustensiles métalliques", "Maîtriser la chauffe et la matière grasse"]]}},
            {"h": "Bien choisir", "p": "Pour les cuissons délicates, un revêtement apporte du confort ; pour la durabilité, privilégiez des matériaux sans revêtement. Comparez dans {{x-inox-anti|inox ou antiadhésif}}."},
            {"h": "Entretien", "p": "Un revêtement se préserve avec des gestes simples : {{r-entretien|voir l'entretien d'une batterie antiadhésive}}, et {{r-usure|les signes d'usure}} pour savoir quand le remplacer."},
        ],
        "lists": [("Les guides sur les revêtements", ["r-antiadhesif", "r-ceramique", "f-ptfe", "r-sans", "r-entretien", "r-usure"])],
        "amz": [("Voir les options sur Amazon : poêle antiadhésive", "poêle antiadhésive"), ("Voir les options sur Amazon : poêle céramique", "poêle céramique")],
    },
    "induction": {
        "h1": "Batterie de cuisine pour induction : le guide complet",
        "meta_title": "Batterie de cuisine induction : compatibilité et choix",
        "desc": "Fonctionnement de l'induction, aimant, fond de casserole, symboles et matériaux compatibles : tout pour choisir une batterie de cuisine compatible induction.",
        "kw": "batterie de cuisine induction compatibilité aimant fond symbole matériaux plaque",
        "intro": "Une plaque à induction chauffe directement le fond de la casserole grâce à un champ magnétique. Encore faut-il que le fond y réagisse : voici comment vérifier, choisir et éviter les mauvaises surprises.",
        "quick": "Pour l'induction, il faut un fond ferromagnétique, plat, de diamètre adapté. Le pictogramme, le test de l'aimant et la notice de la plaque permettent de s'en assurer.",
        "illus": ("induction-principe.svg", "Schéma du principe de l'induction : une bobine sous la plaque crée un champ magnétique qui chauffe le fond ferromagnétique de la casserole.", "Sur induction, le fond de la casserole chauffe directement."),
        "sections": [
            {"h": "Comment fonctionne l'induction", "p": "Sous la vitrocéramique, une bobine parcourue par un courant alternatif crée un champ magnétique variable. Dans un fond ferromagnétique, ce champ génère des courants qui échauffent le fond. La plaque elle-même chauffe peu ; la détection du récipient se fait automatiquement."},
            {"h": "Reconnaître une casserole compatible", "p": "Trois repères : le pictogramme sous le fond ou sur la notice, le test de l'aimant sur l'extérieur du fond et la mention du fabricant. Détails dans {{i-compatible|le guide de la compatibilité}}.", "illus": ("symbole-induction.svg", "Pictogramme stylisé en forme de boucle indiquant la compatibilité induction.", "Le pictogramme induction, ici dans une version stylisée.")},
            {"h": "Le fond de casserole", "p": "Il doit être plat, suffisamment épais et de diamètre proche de la zone de cuisson. Un fond déformé chauffe mal et peut empêcher la détection. Voir {{i-pourquoi|pourquoi une casserole ne fonctionne pas}}."},
            {"h": "Les matériaux compatibles", "p": "Fonte, acier et inox multicouche à couche ferromagnétique fonctionnent bien ; l'aluminium et le cuivre nécessitent un fond ajouté. Voir {{i-materiau|le tableau des matériaux}}."},
            {"h": "Les problèmes fréquents", "p": "Bruit, casserole non détectée, rayures sur la plaque : voir {{i-erreurs|les erreurs à éviter}}."},
        ],
        "lists": [("Tous les guides induction", ["i-choisir", "i-compatible", "i-materiau", "i-pourquoi", "i-erreurs"])],
        "amz": [("Voir les options sur Amazon : batterie induction", "batterie de cuisine induction"), ("Voir les options sur Amazon : poêle induction", "poêle induction")],
    },
    "guides": {
        "h1": "Guides d'achat : choisir sa batterie de cuisine",
        "meta_title": "Guides d'achat batterie de cuisine : tous nos guides",
        "desc": "Tous les guides d'achat pour choisir sa batterie de cuisine : famille, débutant, durabilité, budget, nombre de pièces, critères de comparaison.",
        "kw": "guides d'achat batterie de cuisine choisir famille débutant budget durable",
        "intro": "Chaque guide répond à une question précise, avec une réponse rapide, un tableau quand c'est utile, une illustration pédagogique et une FAQ.",
        "quick": "Commencez par {{g-choisir|Comment choisir une batterie de cuisine ?}}, puis passez aux guides qui correspondent à votre situation : famille, débutant, budget, durabilité.",
        "sections": [
            {"h": "Par où commencer", "p": "Si vous hésitez, lisez d'abord le guide général, puis choisissez selon votre situation. Les guides sur l'induction, les matériaux et les revêtements complètent la réflexion."},
        ],
        "lists": [("Les guides d'achat", ["g-choisir", "g-famille", "g-pieces", "g-debuter", "g-durable", "g-criteres", "g-quotidien", "g-budget"]),
                  ("Pour aller plus loin", ["i-choisir", "m-inox", "x-inox-anti", "r-antiadhesif", "x-complete"])],
        "amz": [("Voir les options sur Amazon : batterie de cuisine", "batterie de cuisine")],
    },
    "conseils": {
        "h1": "Conseils : utiliser, nettoyer et faire durer ses casseroles",
        "meta_title": "Conseils cuisine : utiliser et entretenir sa batterie",
        "desc": "Utilisation, nettoyage, rangement, longévité, erreurs courantes : conseils pratiques pour tirer le meilleur de votre batterie de cuisine et la faire durer.",
        "kw": "conseils entretien nettoyage rangement longévité erreurs courantes casseroles",
        "intro": "Un bon matériel mal utilisé s'abîme vite ; un matériel simple bien entretenu dure longtemps. Voici les conseils pratiques du site.",
        "quick": "Chauffez avec modération, évitez les chocs thermiques, nettoyez sans abrasif inadapté, rangez avec protection et suivez la notice du fabricant.",
        "sections": [
            {"h": "Ce que vous trouverez ici", "p": "Des conseils d'utilisation (cuisiner à la poêle inox), d'entretien (inox, antiadhésif), de rangement et de longévité, ainsi que les erreurs courantes à éviter."},
        ],
        "lists": [("Conseils pratiques", ["c-poele-inox", "c-inox-accroche", "c-nettoyer-inox", "r-entretien", "r-usure", "c-ranger", "c-durer", "i-erreurs"])],
    },
    "comparatifs": {
        "h1": "Comparatifs : inox, antiadhésif, aluminium, gammes et formats",
        "meta_title": "Comparatifs batterie de cuisine : inox, aluminium, gammes",
        "desc": "Inox ou antiadhésif, aluminium ou inox, haut de gamme ou entrée de gamme, poignées amovibles : nos comparatifs expliquent les différences sans classement artificiel.",
        "kw": "comparatif batterie de cuisine inox antiadhésif aluminium gamme poignées amovibles",
        "intro": "Nos comparatifs expliquent les différences, puis vous aident à choisir selon votre profil. Ils ne classent pas les produits de 1 à 5 sans justification.",
        "quick": "Chaque comparatif répond à une question : pourquoi une option peut convenir, pour quel utilisateur, avec quelles limites. Les fiches produits ne contiennent que des modèles dont l'existence a été vérifiée.",
        "sections": [
            {"h": "Notre méthode", "p": "Nous comparons des critères, pas des marques : matériau, fond, induction, four, lave-vaisselle, poignées, entretien. Chaque produit présenté (lorsqu'il y en a) indique pourquoi il peut convenir et pour quel utilisateur : petit foyer, famille, induction, cuisine intensive, budget limité, recherche de durabilité."},
            {"h": "Indépendance et affiliation", "p": "Certains liens sont des liens affiliés Amazon.fr : si vous achetez après un clic, nous pouvons percevoir une commission, sans coût supplémentaire pour vous. Elle n'influence pas les explications. Voir {{affiliation|la page affiliation}}."},
        ],
        "lists": [("Les comparatifs", ["x-inox-anti", "x-alu-inox", "x-gamme", "x-complete", "x-poignees", "x-empilable"])],
        "amz": [("Voir les options sur Amazon : batterie inox", "batterie de cuisine inox"), ("Voir les options sur Amazon : poêle antiadhésive", "poêle antiadhésive"), ("Voir les options sur Amazon : induction", "batterie de cuisine induction")],
    },
}

# --------------------------------------------------- PAGES SIMPLES / LÉGALES
AMAZON_MENTION = "En tant que Partenaire Amazon, Batterie de Cuisine réalise un bénéfice sur les achats remplissant les conditions requises."

SIMPLE = {
    "affiliation": {
        "crumb": "Affiliation Amazon", "h1": "Informations sur l'affiliation Amazon",
        "meta_title": "Affiliation Amazon : transparence sur les liens du site",
        "desc": "Comment fonctionne l'affiliation Amazon.fr sur Batterie de Cuisine : liens signalés, commission sans surcoût, prix et disponibilité non garantis.",
        "body": (
            "<p class=\"lead\">Certains liens présents sur ce site sont des liens affiliés. Si vous effectuez un achat après avoir cliqué sur l'un de ces liens, nous pouvons percevoir une commission, sans coût supplémentaire pour vous.</p>"
            "<h2>Notre participation au programme Partenaires Amazon</h2>"
            "<p>" + AMAZON_MENTION + " Les liens vers Amazon.fr sont identifiés par des boutons du type « Voir sur Amazon » ou « Voir les options sur Amazon » et sont balisés comme liens sponsorisés.</p>"
            "<h2>Ce que cela change, et ce que cela ne change pas</h2>"
            "<ul><li>Le prix que vous payez est le même que si vous alliez directement sur Amazon.fr.</li>"
            "<li>Nous ne vendons aucun produit : l'achat s'effectue sur Amazon.fr, selon ses conditions.</li>"
            "<li>L'affiliation ne doit pas influencer les explications techniques ; si elle influençait une sélection, nous l'indiquerions clairement.</li></ul>"
            "<h2>Prix, disponibilité et avis</h2>"
            "<p>Nous ne garantissons ni les prix ni la disponibilité des produits sur Amazon.fr. Lorsqu'un prix est affiché, il est accompagné de sa date de constatation et reste susceptible d'évoluer. Les avis éventuellement mentionnés sont ceux d'Amazon : ils ne sont pas collectés par ce site.</p>"
            "<h2>Produits présentés</h2>"
            "<p>Nous ne présentons un produit que lorsque son existence et ses caractéristiques ont été vérifiées. Les liens de recherche Amazon.fr permettent de parcourir les modèles disponibles sans recommandation de notre part.</p>"
            "<p>Voir aussi notre <a href=\"@@ROOT@@politique-editoriale/\">politique éditoriale</a>.</p>"
        ),
    },
    "contact": {
        "crumb": "Contact", "h1": "Contact",
        "meta_title": "Contact : écrire à Batterie de Cuisine",
        "desc": "Une question, une correction à signaler ou une demande concernant ce site ? Écrivez-nous par e-mail à contact@athena-office.fr.",
        "body": (
            "<p class=\"lead\">Pour toute question sur le site, une correction à nous signaler ou une demande liée à vos données, écrivez-nous par e-mail.</p>"
            "<p><a class=\"btn\" href=\"mailto:contact@athena-office.fr\">contact@athena-office.fr</a></p>"
            "<p>Nous ne proposons pas de formulaire en ligne : ce site est un site statique qui n'envoie aucun message à travers son propre serveur. Votre message est donc traité uniquement lorsqu'il arrive dans notre boîte e-mail.</p>"
            "<p>Nous ne pouvons pas donner de conseil personnalisé sur un produit précis ni de conseil médical ou sanitaire.</p>"
        ),
    },
    "mentions": {
        "crumb": "Mentions légales", "h1": "Mentions légales",
        "meta_title": "Mentions légales | Batterie de Cuisine",
        "desc": "Mentions légales du site Batterie de Cuisine : éditeur, SIREN, contact, directeur de la publication et hébergeur.",
        "body": (
            "<h2>Éditeur du site</h2>"
            "<p>Le site <strong>Batterie de Cuisine</strong> est édité par :</p>"
            "<p><strong>Tiffany Lesieur EI</strong>, sous le nom commercial <strong>Athéna Office</strong><br>Entreprise individuelle, micro-entreprise.</p>"
            "<p><strong>Adresse :</strong><br>2 résidence Pierre Jacques, rue des Chardonnerets, 62600 Groffliers, France</p>"
            "<p><strong>SIREN :</strong> 105 858 328</p>"
            "<p><strong>TVA :</strong> TVA non applicable, art. 293 B du CGI.</p>"
            "<p><strong>Contact :</strong> <a href=\"mailto:contact@athena-office.fr\">contact@athena-office.fr</a></p>"
            "<p><strong>Directeur de la publication :</strong> Philippe Lesieur</p>"
            "<h2>Hébergeur</h2>"
            "<p><strong>Cloudflare, Inc.</strong><br>101 Townsend St<br>San Francisco, CA 94107<br>États-Unis</p>"
            "<p>Site : <a href=\"https://www.cloudflare.com/\" rel=\"noopener\">cloudflare.com</a></p>"
            "<h2>Propriété intellectuelle</h2>"
            "<p>Les textes et illustrations de ce site sont originaux. Toute reproduction ou réutilisation sans autorisation préalable est interdite, sauf courte citation avec mention de la source.</p>"
            "<h2>Responsabilité</h2>"
            "<p>Les informations de ce site sont fournies à titre indicatif. Malgré le soin apporté à leur rédaction, elles peuvent contenir des erreurs ou évoluer ; les notices des fabricants font foi pour l'usage de vos équipements. Les prix et la disponibilité des produits sur Amazon.fr ne sont pas garantis.</p>"
            "<h2>Liens affiliés</h2>"
            "<p>" + AMAZON_MENTION + " Voir la page <a href=\"@@ROOT@@affiliation/\">affiliation</a>.</p>"
            "<h2>Données personnelles et cookies</h2>"
            "<p>Voir la <a href=\"@@ROOT@@politique-confidentialite/\">politique de confidentialité</a> et la page <a href=\"@@ROOT@@cookies/\">cookies</a>.</p>"
        ),
    },
    "confidentialite": {
        "crumb": "Politique de confidentialité", "h1": "Politique de confidentialité",
        "meta_title": "Politique de confidentialité | Batterie de Cuisine",
        "desc": "Quelles données sont (ou ne sont pas) collectées sur Batterie de Cuisine : contact, données techniques, cookies, liens externes, droits des utilisateurs.",
        "body": (
            "<p class=\"lead\">Ce site est conçu pour collecter le moins de données possible. Cette page décrit ce qui est effectivement traité.</p>"
            "<h2>Responsable du traitement</h2>"
            "<p>Tiffany Lesieur EI (nom commercial Athéna Office), 2 résidence Pierre Jacques, rue des Chardonnerets, 62600 Groffliers, France. Contact : <a href=\"mailto:contact@athena-office.fr\">contact@athena-office.fr</a>.</p>"
            "<h2>Données éventuellement collectées</h2>"
            "<p>Le site ne demande aucune inscription et ne comporte ni compte utilisateur ni newsletter.</p>"
            "<h2>Formulaire de contact</h2>"
            "<p>Il n'existe pas de formulaire de contact. Si vous nous écrivez par e-mail, nous recevons votre adresse e-mail et le contenu de votre message, utilisés uniquement pour vous répondre.</p>"
            "<h2>Cookies</h2>"
            "<p>Le site ne dépose pas de cookies de mesure d'audience ni de cookies publicitaires. Voir la page <a href=\"@@ROOT@@cookies/\">cookies</a>.</p>"
            "<h2>Données techniques</h2>"
            "<p>Comme tout site web, les pages sont servies par un hébergeur (Cloudflare, Inc.), qui peut traiter des données techniques (adresse IP, journaux de connexion) pour assurer le fonctionnement et la sécurité du service. Consultez la politique de l'hébergeur pour plus de détails.</p>"
            "<h2>Statistiques</h2>"
            "<p>Aucun outil de statistiques n'est installé à ce jour. Si un outil devait être ajouté, cette page et la page cookies seraient mises à jour, avec un recueil du consentement lorsque la réglementation l'exige.</p>"
            "<h2>Recherche interne</h2>"
            "<p>La recherche s'effectue dans votre navigateur, sur un index de pages chargé localement. Les termes que vous saisissez ne sont pas envoyés à un serveur de ce site.</p>"
            "<h2>Liens externes et affiliation</h2>"
            "<p>Les liens vers Amazon.fr mènent vers un site tiers, qui applique sa propre politique de confidentialité et ses propres cookies, notamment pour suivre les achats réalisés via un lien affilié. " + AMAZON_MENTION + "</p>"
            "<h2>Durée de conservation</h2>"
            "<p>Les e-mails reçus sont conservés le temps nécessaire au traitement de votre demande, puis supprimés lorsque cela n'est plus utile.</p>"
            "<h2>Vos droits</h2>"
            "<p>Vous disposez d'un droit d'accès, de rectification, d'effacement, d'opposition, de limitation et de portabilité sur vos données, dans les conditions prévues par le RGPD. Pour les exercer, écrivez à <a href=\"mailto:contact@athena-office.fr\">contact@athena-office.fr</a>. Vous pouvez aussi introduire une réclamation auprès de la CNIL (<a href=\"https://www.cnil.fr/\" rel=\"noopener\">cnil.fr</a>).</p>"
            "<h2>Contact</h2>"
            "<p>Pour toute question : <a href=\"mailto:contact@athena-office.fr\">contact@athena-office.fr</a>.</p>"
        ),
    },
    "cookies": {
        "crumb": "Cookies", "h1": "Politique des cookies",
        "meta_title": "Cookies : ce que le site Batterie de Cuisine utilise",
        "desc": "Le site Batterie de Cuisine n'utilise aucun cookie de mesure d'audience ni publicitaire. Informations sur les cookies de sites tiers (Amazon.fr).",
        "body": (
            "<p class=\"lead\">À ce jour, ce site ne dépose aucun cookie de mesure d'audience, de publicité ou de réseau social.</p>"
            "<h2>Ce qui est utilisé</h2>"
            "<ul><li>Aucun outil d'analyse (pas de Google Analytics, pas de pixel publicitaire).</li>"
            "<li>Aucune police ou ressource chargée depuis un serveur tiers pour l'affichage des pages.</li>"
            "<li>Aucun stockage local n'est utilisé pour vous suivre.</li></ul>"
            "<h2>Sites tiers</h2>"
            "<p>Lorsque vous cliquez sur un lien vers Amazon.fr, vous quittez ce site. Amazon peut alors déposer ses propres cookies, notamment pour attribuer un achat au programme d'affiliation. Nous n'avons pas de contrôle sur ces cookies : consultez la politique d'Amazon.</p>"
            "<h2>Gérer les cookies</h2>"
            "<p>Vous pouvez refuser ou supprimer les cookies depuis les paramètres de votre navigateur.</p>"
            "<h2>Évolutions</h2>"
            "<p>Si un outil de mesure d'audience ou de publicité était ajouté ultérieurement, un système de consentement conforme serait mis en place et cette page serait mise à jour avant son activation.</p>"
        ),
    },
    "apropos": {
        "crumb": "À propos", "h1": "À propos de Batterie de Cuisine",
        "meta_title": "À propos : un guide indépendant sur les batteries de cuisine",
        "desc": "Batterie de Cuisine est un guide indépendant consacré aux matériaux, aux revêtements, à l'induction et à l'entretien des casseroles, poêles et faitouts.",
        "body": (
            "<p class=\"lead\">Batterie de Cuisine est un guide indépendant consacré aux casseroles, poêles et faitouts.</p>"
            "<p>Son but : vous aider à comprendre les matériaux, à choisir les bons ustensiles, à comparer les caractéristiques et à mieux entretenir votre matériel. Les pages sont rédigées pour répondre à des questions précises, sans jargon inutile.</p>"
            "<h2>Ce que vous trouverez</h2>"
            "<ul><li>Des guides d'achat et des comparatifs fondés sur des critères.</li>"
            "<li>Des explications illustrées sur les matériaux, les revêtements et l'induction.</li>"
            "<li>Des conseils d'utilisation et d'entretien.</li></ul>"
            "<h2>Ce que ce site n'est pas</h2>"
            "<p>Ce n'est pas une boutique : l'achat s'effectue sur Amazon.fr. Ce n'est pas non plus un laboratoire d'essais : les informations sont pédagogiques et générales, et la notice de chaque produit fait foi.</p>"
            "<h2>Éditeur</h2>"
            "<p>Le site est édité par Tiffany Lesieur EI (nom commercial Athéna Office). Voir les <a href=\"@@ROOT@@mentions-legales/\">mentions légales</a>. Notre fonctionnement éditorial est décrit dans la <a href=\"@@ROOT@@politique-editoriale/\">politique éditoriale</a>.</p>"
        ),
    },
    "editoriale": {
        "crumb": "Politique éditoriale", "h1": "Politique éditoriale",
        "meta_title": "Politique éditoriale | Batterie de Cuisine",
        "desc": "Principes éditoriaux de Batterie de Cuisine : informations utiles, corrections, liens affiliés, prix et disponibilité Amazon non garantis.",
        "body": (
            "<p class=\"lead\">Voici les principes qui guident la rédaction du site.</p>"
            "<h2>Nos engagements</h2>"
            "<ul><li>Fournir des informations et des conseils clairs, utiles et rédigés avec nos propres mots.</li>"
            "<li>Ne pas inventer de prix, de notes, d'avis ou de caractéristiques de produits.</li>"
            "<li>Indiquer la date de publication et de mise à jour de chaque article.</li>"
            "<li>Signaler les liens affiliés.</li></ul>"
            "<h2>Liens affiliés</h2>"
            "<p>Ce site peut contenir des liens affiliés Amazon.fr, qui peuvent nous rapporter une commission sans surcoût pour vous. Voir la page <a href=\"@@ROOT@@affiliation/\">affiliation</a>.</p>"
            "<h2>Prix et disponibilité</h2>"
            "<p>Nous ne garantissons pas les prix Amazon ni la disponibilité des produits : vérifiez toujours sur Amazon.fr avant d'acheter.</p>"
            "<h2>Corrections et mises à jour</h2>"
            "<p>Les contenus peuvent évoluer ou être corrigés. Pour signaler une erreur, écrivez à <a href=\"mailto:contact@athena-office.fr\">contact@athena-office.fr</a>.</p>"
            "<h2>Limites</h2>"
            "<p>Les informations sont générales. Elles ne remplacent ni la notice du fabricant, ni l'avis d'un professionnel pour un sujet sanitaire ou réglementaire.</p>"
        ),
    },
}
