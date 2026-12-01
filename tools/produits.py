"""Produits Amazon.fr affichés dans les comparatifs et les articles.

La liste est volontairement VIDE : aucun produit n'a été vérifié à ce jour.
Le site fonctionne sans produit (les pages affichent alors un lien de
recherche Amazon.fr balisé avec l'identifiant de suivi amalys-21).

Pour ajouter un produit RÉEL, après avoir vérifié sur Amazon.fr qu'il existe,
copier le modèle ci-dessous dans PRODUITS, remplacer chaque valeur, puis
relancer :  python3 tools/build.py

Règles :
  - « asin » : les 10 caractères réels de l'URL Amazon.fr (…/dp/ASIN). Ne
    jamais en inventer. Le générateur refuse tout ASIN au format invalide.
  - Ne renseigner que des informations vérifiées sur la fiche du produit.
    Une valeur laissée à None est affichée « À vérifier ».
  - « prix » est facultatif. S'il est renseigné, « prix_date » (AAAA-MM-JJ)
    l'est aussi : la mention « Prix constaté au … — susceptible d'évoluer »
    est ajoutée automatiquement.
  - « pages » : identifiants des articles où le produit doit apparaître en
    plus de la page Comparatifs (ex. "i-choisir", "g-famille").

MODELE = {
    "nom": "…",
    "marque": "…",
    "asin": "XXXXXXXXXX",
    "pieces": 10,
    "materiau": "…",
    "revetement": "…",
    "induction": True,        # True / False / None (à vérifier)
    "four": "…",              # ex. « jusqu'à … °C » ou None
    "lave_vaisselle": None,   # True / False / None
    "poignees": "…",
    "dimensions": "…",
    "points_forts": ["…"],
    "points_faibles": ["…"],
    "profil": "…",            # pour quel utilisateur
    "pourquoi": "…",          # pourquoi ce produit peut convenir
    "prix": None,             # ex. "99,90 €"
    "prix_date": None,        # ex. "2026-12-01"
    "pages": [],
}
"""

PRODUITS = []
