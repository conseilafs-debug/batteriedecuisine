"""Illustrations pédagogiques originales (SVG) du site Batterie de Cuisine.

Chaque fonction retourne un document SVG complet. Le fichier est exécuté par
build.py, qui écrit les résultats dans assets/illustrations/.
Palette : blanc cassé, beige, anthracite, terre cuite / cuivre.
"""

BG = "#FBF8F3"
BEIGE = "#F3ECE0"
LINE = "#D9CDBA"
INK = "#2B2D31"
MUTED = "#5E6166"
COPPER = "#B5651D"
TERRA = "#A9532F"
STEEL = "#9AA0A6"
STEEL_D = "#6B7076"
STEEL_L = "#D5D9DC"
SERIF = "font-family=\"Georgia,'Times New Roman',serif\""
SANS = "font-family=\"system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif\""


def svg(title, desc, body, w=800, h=450):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>'
        f'<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>'
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="13" fill="none" stroke="{LINE}" stroke-width="2"/>'
        f"{body}</svg>"
    )


def t(x, y, s, size=16, anchor="start", weight=400, fill=INK, serif=False):
    fam = SERIF if serif else SANS
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
        f'font-weight="{weight}" fill="{fill}" {fam}>{s}</text>'
    )


def heading(s):
    return t(40, 48, s, 24, "start", 700, INK, True) + f'<rect x="40" y="58" width="60" height="4" rx="2" fill="{COPPER}"/>'


def leader(x1, y1, x2, y2, tx, ty, s, anchor="start"):
    return (
        f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{MUTED}" stroke-width="1.5" fill="none"/>'
        f'<circle cx="{x1}" cy="{y1}" r="3.5" fill="{MUTED}"/>' + t(tx, ty, s, 15, anchor)
    )


def pan_side(x, y, w, h, fill=BEIGE, handle=True, lid=False, base=STEEL_D):
    """Casserole vue de côté (x,y = coin haut gauche du corps)."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
    out += f'<rect x="{x}" y="{y+h}" width="{w}" height="7" rx="2" fill="{base}"/>'
    if handle:
        out += f'<rect x="{x+w}" y="{y+8}" width="{max(26, w*0.45):.0f}" height="9" rx="4" fill="{INK}"/>'
    if lid:
        out += f'<path d="M{x-4} {y} Q{x+w/2} {y-26} {x+w+4} {y} Z" fill="{STEEL_L}" stroke="{INK}" stroke-width="2"/>'
    return out


def induction_principe():
    b = heading("Principe de la cuisson à induction")
    b += f'<rect x="120" y="318" width="560" height="16" rx="3" fill="{INK}"/>'
    for i, (rx, ry) in enumerate([(250, 20), (190, 15), (130, 11), (70, 7)]):
        b += f'<ellipse cx="400" cy="366" rx="{rx}" ry="{ry}" fill="none" stroke="{COPPER}" stroke-width="3"/>'
    for x in (300, 400, 500):
        b += f'<path d="M{x} 350 C {x} 332, {x-8} 322, {x-14} 304" stroke="{TERRA}" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/>'
    b += f'<rect x="250" y="170" width="300" height="118" rx="8" fill="{BEIGE}" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="250" y="288" width="300" height="14" rx="3" fill="{STEEL_D}"/>'
    b += f'<rect x="550" y="186" width="120" height="12" rx="5" fill="{INK}"/>'
    b += leader(250, 295, 130, 255, 40, 245, "Fond de casserole")
    b += t(40, 265, "ferromagnétique", 15)
    b += leader(400, 326, 640, 300, 650, 296, "Plaque en vitrocéramique")
    b += leader(660, 366, 660, 366, 632, 394, "Bobine (inducteur)", "start")
    b += leader(440, 322, 620, 238, 630, 234, "Champ magnétique")
    b += t(400, 430, "Le courant dans la bobine crée un champ qui échauffe directement le fond, pas la plaque.", 15, "middle", 400, MUTED)
    return svg(
        "Principe de l'induction",
        "Schéma en coupe : une bobine sous la plaque crée un champ magnétique qui chauffe le fond ferromagnétique de la casserole.",
        b,
    )


def test_aimant():
    b = heading("Le test de l'aimant")
    # gauche : compatible
    b += f'<rect x="70" y="190" width="260" height="22" rx="4" fill="{STEEL_D}"/>'
    b += f'<rect x="170" y="150" width="60" height="40" rx="4" fill="{TERRA}"/>' + t(200, 176, "N S", 15, "middle", 700, "#fff")
    b += t(200, 245, "L'aimant adhère", 18, "middle", 700)
    b += t(200, 270, "fond a priori compatible", 15, "middle", 400, MUTED)
    b += f'<circle cx="200" cy="320" r="22" fill="{COPPER}"/><path d="M190 320 l8 9 l14 -17" stroke="#fff" stroke-width="4" fill="none"/>'
    # droite : non compatible
    b += f'<rect x="470" y="190" width="260" height="22" rx="4" fill="{STEEL_L}" stroke="{STEEL}"/>'
    b += f'<rect x="570" y="100" width="60" height="40" rx="4" fill="{TERRA}"/>' + t(600, 126, "N S", 15, "middle", 700, "#fff")
    b += f'<path d="M600 145 L600 180" stroke="{MUTED}" stroke-width="2" stroke-dasharray="4 4"/>'
    b += t(600, 245, "L'aimant n'adhère pas", 18, "middle", 700)
    b += t(600, 270, "fond non compatible", 15, "middle", 400, MUTED)
    b += f'<circle cx="600" cy="320" r="22" fill="{INK}"/><path d="M590 310 l20 20 M610 310 l-20 20" stroke="#fff" stroke-width="4"/>'
    b += t(400, 420, "Un aimant qui tient mal ou qui glisse : le fond peut être trop peu magnétique.", 15, "middle", 400, MUTED)
    return svg(
        "Test de l'aimant",
        "Deux fonds de casserole : l'aimant adhère au premier, signe de compatibilité, et n'adhère pas au second.",
        b,
    )


def symbole_induction():
    b = heading("Repérer le symbole induction")
    b += f'<rect x="300" y="110" width="200" height="200" rx="26" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    b += f'<path d="M345 260 C 345 235, 375 235, 375 260 S 405 285, 405 260 S 435 235, 435 260 S 465 285, 465 260" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b += f'<path d="M345 215 C 345 190, 375 190, 375 215 S 405 240, 405 215 S 435 190, 435 215 S 465 240, 465 215" stroke="{COPPER}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b += t(400, 345, "Pictogramme type, sous la casserole ou sur l'emballage", 15, "middle")
    b += t(400, 395, "Le dessin exact varie selon les marques : en cas de doute, voir la notice.", 15, "middle", 400, MUTED)
    return svg(
        "Symbole induction",
        "Pictogramme stylisé représentant une boucle de fil, utilisé pour indiquer qu'un ustensile est compatible induction.",
        b,
    )


def coupe_multicouche():
    b = heading("Coupe d'un fond multicouche")
    layers = [
        (STEEL_L, "Inox intérieur", "au contact des aliments"),
        (COPPER, "Cœur conducteur", "aluminium (parfois cuivre)"),
        (STEEL_D, "Couche extérieure", "ferromagnétique : compatible induction"),
    ]
    y = 120
    for fill, a, c in layers:
        b += f'<rect x="120" y="{y}" width="330" height="{54 if fill!=COPPER else 80}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
        hh = 54 if fill != COPPER else 80
        b += t(480, y + hh / 2 - 2, a, 18, "start", 700)
        b += t(480, y + hh / 2 + 20, c, 15, "start", 400, MUTED)
        y += hh
    b += t(285, 105, "Aliments", 15, "middle", 400, MUTED)
    b += t(285, y + 30, "Plaque de cuisson", 15, "middle", 400, MUTED)
    b += t(400, 430, "Épaisseurs non représentées à l'échelle. La structure varie selon les fabricants.", 14, "middle", 400, MUTED)
    return svg(
        "Fond multicouche",
        "Coupe schématique : inox à l'intérieur, cœur en aluminium ou cuivre, couche ferromagnétique à l'extérieur.",
        b,
    )


def coupe_antiadhesif():
    b = heading("Coupe d'une poêle antiadhésive")
    b += f'<rect x="120" y="120" width="330" height="26" fill="{TERRA}" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="120" y="146" width="330" height="14" fill="{COPPER}" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="120" y="160" width="330" height="90" fill="{STEEL_L}" stroke="{INK}" stroke-width="2"/>'
    b += t(480, 138, "Revêtement antiadhésif", 18, "start", 700)
    b += t(480, 158, "couche en contact avec les aliments", 14, "start", 400, MUTED)
    b += t(480, 188, "Couche d'accroche", 18, "start", 700)
    b += t(480, 206, "fixe le revêtement sur le métal", 14, "start", 400, MUTED)
    b += t(480, 222, "", 14)
    b += t(480, 232, "Corps métallique", 18, "start", 700)
    b += t(480, 252, "souvent de l'aluminium", 14, "start", 400, MUTED)
    b += t(285, 105, "Aliments", 15, "middle", 400, MUTED)
    b += t(400, 340, "Le revêtement est très fin : c'est lui qui s'use en premier.", 16, "middle", 400, INK)
    b += t(400, 395, "Schéma simplifié, épaisseurs non représentées à l'échelle.", 14, "middle", 400, MUTED)
    return svg(
        "Coupe d'un revêtement antiadhésif",
        "Trois couches : revêtement antiadhésif, couche d'accroche et corps métallique.",
        b,
    )


def tailles_pieces():
    b = heading("Tailles courantes d'une batterie")
    base_y = 330
    items = [
        ("Casserole", "16 cm", 96, 84, 40),
        ("Casserole", "18 cm", 108, 92, 190),
        ("Casserole", "20 cm", 120, 100, 350),
        ("Poêle", "24 cm", 144, 34, 520),
        ("Poêle", "28 cm", 168, 38, 520),
    ]
    # casseroles
    for name, d, w, h, x in items[:3]:
        b += pan_side(x - 20, base_y - h - 7, w, h, lid=False)
        b += t(x - 20 + w / 2, base_y + 32, name, 15, "middle", 700)
        b += t(x - 20 + w / 2, base_y + 52, d, 15, "middle", 400, MUTED)
    # poêles (empilées visuellement côte à côte)
    b += pan_side(520, base_y - 34 - 7, 120, 34)
    b += t(580, base_y + 32, "Poêle", 15, "middle", 700)
    b += t(580, base_y + 52, "24 cm", 15, "middle", 400, MUTED)
    b += pan_side(40, 120, 0, 0, handle=False)  # placeholder invisible
    b += t(400, 100, "Repères indicatifs : les dimensions varient selon les fabricants.", 15, "middle", 400, MUTED)
    b += pan_side(640, base_y - 60 - 7, 90, 60, handle=False)
    b += t(685, base_y + 32, "Faitout", 15, "middle", 700)
    b += t(685, base_y + 52, "20 à 24 cm", 15, "middle", 400, MUTED)
    return svg(
        "Tailles courantes",
        "Silhouettes de casseroles de 16, 18 et 20 cm, d'une poêle de 24 cm et d'un faitout.",
        b,
    )


def criteres_choix():
    b = heading("Les 7 critères pour choisir")
    items = [
        ("1", "Matériau", "inox, alu, fonte…"),
        ("2", "Revêtement", "avec ou sans"),
        ("3", "Pièces", "utiles, pas nombreuses"),
        ("4", "Induction", "fond compatible"),
        ("5", "Poignées", "fixes ou amovibles"),
        ("6", "Entretien", "à la main ou au lave-vaisselle"),
        ("7", "Budget", "durée d'usage"),
    ]
    pos = [(40, 100), (230, 100), (420, 100), (610, 100), (40, 250), (230, 250), (420, 250)]
    for (n, a, c), (x, y) in zip(items, pos):
        b += f'<rect x="{x}" y="{y}" width="170" height="125" rx="12" fill="#fff" stroke="{LINE}" stroke-width="2"/>'
        b += f'<circle cx="{x+30}" cy="{y+32}" r="17" fill="{TERRA}"/>' + t(x + 30, y + 38, n, 17, "middle", 700, "#fff")
        b += t(x + 14, y + 78, a, 19, "start", 700, INK, True)
        b += t(x + 14, y + 102, c, 14, "start", 400, MUTED)
    b += f'<rect x="610" y="250" width="170" height="125" rx="12" fill="{BEIGE}" stroke="{LINE}" stroke-width="2"/>'
    b += t(695, 300, "Votre façon", 17, "middle", 700, INK, True) + t(695, 324, "de cuisiner", 17, "middle", 700, INK, True)
    b += t(695, 350, "décide de l'ordre", 14, "middle", 400, MUTED)
    return svg(
        "Critères de choix",
        "Sept critères présentés sous forme de cartes numérotées : matériau, revêtement, pièces, induction, poignées, entretien, budget.",
        b,
    )


def materiaux_comparaison():
    b = heading("Tendances générales selon le matériau")
    cols = ["Réactivité à la chaleur", "Rétention de chaleur", "Poids"]
    rows = [
        ("Aluminium", [3, 1, 1]),
        ("Cuivre", [3, 2, 2]),
        ("Inox multicouche", [2, 2, 2]),
        ("Fonte", [1, 3, 3]),
    ]
    b += t(40, 110, "", 14)
    for i, c in enumerate(cols):
        b += t(290 + i * 170, 100, c, 14, "middle", 700)
    y = 140
    for name, vals in rows:
        b += f'<rect x="40" y="{y-26}" width="720" height="56" rx="8" fill="#fff" stroke="{LINE}"/>'
        b += t(56, y + 6, name, 18, "start", 700, INK, True)
        for i, v in enumerate(vals):
            for k in range(3):
                col = TERRA if k < v else STEEL_L
                b += f'<circle cx="{255 + i*170 + k*34}" cy="{y}" r="11" fill="{col}"/>'
        y += 72
    b += t(400, 432, "Plus il y a de points, plus la caractéristique est marquée. Ordres de grandeur qualitatifs, variables selon l'épaisseur.", 13, "middle", 400, MUTED)
    return svg(
        "Tendances par matériau",
        "Tableau à points comparant aluminium, cuivre, inox multicouche et fonte sur la réactivité, la rétention de chaleur et le poids.",
        b,
    )


def fond_plat_bombe():
    b = heading("Un fond plat chauffe mieux")
    # gauche : plat
    b += f'<rect x="60" y="300" width="300" height="14" rx="3" fill="{INK}"/>'
    b += f'<rect x="90" y="270" width="240" height="30" fill="{STEEL_D}"/>'
    b += f'<rect x="90" y="190" width="240" height="80" rx="6" fill="{BEIGE}" stroke="{INK}" stroke-width="2"/>'
    b += t(210, 350, "Fond plat", 18, "middle", 700)
    b += t(210, 374, "contact sur toute la surface", 15, "middle", 400, MUTED)
    # droite : déformé
    b += f'<rect x="440" y="300" width="300" height="14" rx="3" fill="{INK}"/>'
    b += f'<path d="M470 270 L710 270 L710 290 Q590 308 470 290 Z" fill="{STEEL_D}"/>'
    b += f'<path d="M470 290 Q590 308 710 290 L710 300 L470 300 Z" fill="{BG}" stroke="{TERRA}" stroke-width="1.5" stroke-dasharray="4 3"/>'
    b += f'<rect x="470" y="190" width="240" height="80" rx="6" fill="{BEIGE}" stroke="{INK}" stroke-width="2"/>'
    b += t(590, 350, "Fond déformé", 18, "middle", 700)
    b += t(590, 374, "contact partiel, chauffe inégale", 15, "middle", 400, MUTED)
    b += t(400, 425, "Sur induction, un fond qui ne touche pas bien la plaque peut aussi gêner la détection.", 14, "middle", 400, MUTED)
    return svg(
        "Fond plat et fond déformé",
        "Deux casseroles sur une plaque : l'une avec un fond plat en contact complet, l'autre avec un fond déformé laissant un espace.",
        b,
    )


def steps_svg(title, desc, head, steps, foot=""):
    n = len(steps)
    b = heading(head)
    w = 720 / n
    for i, (a, l1, l2) in enumerate(steps):
        cx = 40 + w * i + w / 2
        b += f'<rect x="{cx - w/2 + 8:.0f}" y="100" width="{w-16:.0f}" height="250" rx="12" fill="#fff" stroke="{LINE}" stroke-width="2"/>'
        b += f'<circle cx="{cx:.0f}" cy="140" r="20" fill="{TERRA}"/>' + t(cx, 147, str(i + 1), 20, "middle", 700, "#fff")
        b += f'<rect x="{cx-34:.0f}" y="190" width="68" height="34" rx="5" fill="{BEIGE}" stroke="{INK}" stroke-width="2"/>'
        b += f'<rect x="{cx+34:.0f}" y="198" width="26" height="8" rx="4" fill="{INK}"/>'
        b += t(cx, 262, a, 17, "middle", 700, INK, True)
        b += t(cx, 288, l1, 14, "middle", 400, MUTED)
        b += t(cx, 306, l2, 14, "middle", 400, MUTED)
    if foot:
        b += t(400, 410, foot, 14, "middle", 400, MUTED)
    return svg(title, desc, b)


def poignee_amovible():
    b = heading("Poignée amovible : le principe")
    b += pan_side(80, 200, 200, 80, handle=False)
    b += f'<rect x="300" y="214" width="150" height="12" rx="6" fill="{INK}"/>'
    b += f'<rect x="280" y="208" width="20" height="24" rx="4" fill="{COPPER}"/>'
    b += t(190, 330, "Casserole sans poignée", 15, "middle", 700)
    b += t(375, 260, "Poignée", 15, "middle", 700)
    b += t(375, 280, "à fixer", 14, "middle", 400, MUTED)
    b += f'<path d="M290 160 L290 190" stroke="{TERRA}" stroke-width="3"/><path d="M282 182 L290 192 L298 182" stroke="{TERRA}" stroke-width="3" fill="none"/>'
    b += t(290, 148, "clic de verrouillage", 14, "middle", 400, MUTED)
    # empilage
    for i in range(3):
        b += pan_side(540, 330 - i * 40, 170 - i * 20 + 20 * 0, 34, handle=False)
    b += t(625, 108, "Sans poignée,", 15, "middle", 700) + t(625, 128, "elles s'empilent", 15, "middle", 700)
    b += t(400, 420, "À vérifier : verrouillage sûr, tenue en main, résistance de la poignée au four.", 14, "middle", 400, MUTED)
    return svg(
        "Poignée amovible",
        "Une casserole sans poignée, une poignée à fixer avec un verrouillage, et des casseroles empilées gain de place.",
        b,
    )


def rangement_empilable():
    b = heading("Empiler sans abîmer")
    b += pan_side(120, 300, 260, 50, handle=False)
    b += f'<rect x="135" y="288" width="230" height="12" rx="3" fill="{COPPER}"/>'
    b += pan_side(140, 236, 220, 46, handle=False)
    b += f'<rect x="155" y="224" width="190" height="12" rx="3" fill="{COPPER}"/>'
    b += pan_side(160, 176, 180, 42, handle=False)
    b += leader(135, 294, 90, 250, 40, 240, "Protège-poêle")
    b += t(40, 260, "ou torchon plié", 15)
    b += t(400, 150, "", 14)
    b += t(450, 190, "Le fond d'une casserole peut rayer", 16, "start", 700)
    b += t(450, 214, "l'intérieur de celle du dessous :", 16, "start", 700)
    b += t(450, 238, "intercalez un feutre, un protège-poêle", 15, "start", 400, MUTED)
    b += t(450, 258, "ou un torchon, surtout avec un", 15, "start", 400, MUTED)
    b += t(450, 278, "revêtement antiadhésif.", 15, "start", 400, MUTED)
    return svg(
        "Empiler des casseroles",
        "Trois casseroles empilées avec des protections intercalaires entre chaque pièce.",
        b,
    )


def ensemble_vs_unite():
    b = heading("Ensemble complet ou achat à l'unité")
    b += f'<path d="M400 120 L400 330" stroke="{INK}" stroke-width="5"/>'
    b += f'<path d="M250 150 L550 150" stroke="{INK}" stroke-width="5"/>'
    b += f'<rect x="340" y="330" width="120" height="14" rx="4" fill="{INK}"/>'
    # plateaux
    b += f'<path d="M205 150 L205 205 M295 150 L295 205" stroke="{MUTED}" stroke-width="2"/><path d="M180 205 Q250 245 320 205 Z" fill="{BEIGE}" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M505 150 L505 205 M595 150 L595 205" stroke="{MUTED}" stroke-width="2"/><path d="M480 205 Q550 245 620 205 Z" fill="{BEIGE}" stroke="{INK}" stroke-width="2"/>'
    b += t(250, 270, "Ensemble", 18, "middle", 700) + t(250, 292, "cohérent, prêt à l'emploi", 14, "middle", 400, MUTED)
    b += t(550, 270, "À l'unité", 18, "middle", 700) + t(550, 292, "choix pièce par pièce", 14, "middle", 400, MUTED)
    b += t(400, 410, "Le bon choix dépend de ce que vous cuisinez et de ce que vous possédez déjà.", 15, "middle", 400, MUTED)
    return svg(
        "Ensemble ou achat à l'unité",
        "Balance comparant un ensemble complet et des pièces achetées à l'unité, sans verdict : tout dépend de l'usage.",
        b,
    )


def alu_vs_inox():
    b = heading("Aluminium ou inox : deux logiques")
    b += f'<rect x="60" y="140" width="320" height="110" fill="{STEEL_L}" stroke="{INK}" stroke-width="2"/>'
    b += t(220, 192, "Aluminium", 20, "middle", 700, INK, True)
    b += t(220, 216, "léger, chauffe vite", 15, "middle", 400, MUTED)
    b += f'<rect x="420" y="140" width="320" height="26" fill="{STEEL_D}"/><rect x="420" y="166" width="320" height="58" fill="{COPPER}"/><rect x="420" y="224" width="320" height="26" fill="{STEEL_D}"/>'
    b += t(580, 192, "Inox multicouche", 20, "middle", 700, "#fff", True)
    b += t(580, 214, "", 14)
    b += t(220, 285, "Souvent plus léger et plus réactif", 15, "middle")
    b += t(220, 307, "Non magnétique : fond spécial pour l'induction", 14, "middle", 400, MUTED)
    b += t(580, 285, "Robuste, neutre au contact des aliments", 15, "middle")
    b += t(580, 307, "Cœur conducteur pour répartir la chaleur", 14, "middle", 400, MUTED)
    b += t(400, 400, "Coupes schématiques, épaisseurs non représentées à l'échelle.", 14, "middle", 400, MUTED)
    return svg(
        "Aluminium et inox",
        "Deux coupes schématiques : un fond en aluminium massif et un fond en inox multicouche avec cœur conducteur.",
        b,
    )


def build_all():
    out = {}
    out["induction-principe.svg"] = induction_principe()
    out["test-aimant.svg"] = test_aimant()
    out["symbole-induction.svg"] = symbole_induction()
    out["coupe-multicouche.svg"] = coupe_multicouche()
    out["coupe-antiadhesif.svg"] = coupe_antiadhesif()
    out["tailles-pieces.svg"] = tailles_pieces()
    out["criteres-choix.svg"] = criteres_choix()
    out["materiaux-comparaison.svg"] = materiaux_comparaison()
    out["fond-plat-bombe.svg"] = fond_plat_bombe()
    out["poignee-amovible.svg"] = poignee_amovible()
    out["rangement-empilable.svg"] = rangement_empilable()
    out["ensemble-vs-unite.svg"] = ensemble_vs_unite()
    out["alu-vs-inox.svg"] = alu_vs_inox()
    out["etapes-cuisson-inox.svg"] = steps_svg(
        "Cuire à la poêle inox",
        "Quatre étapes : préchauffer, ajouter la matière grasse, déposer l'aliment, attendre qu'il se décolle.",
        "Cuire à la poêle inox en 4 étapes",
        [
            ("Préchauffer", "à feu moyen,", "poêle vide"),
            ("Graisser", "une fine couche", "de matière grasse"),
            ("Déposer", "l'aliment sec,", "à température"),
            ("Patienter", "il se décolle", "tout seul"),
        ],
        "Repères généraux : l'intensité exacte dépend de votre plaque et de l'épaisseur de la poêle.",
    )
    out["nettoyage-inox.svg"] = steps_svg(
        "Nettoyer l'inox",
        "Quatre étapes : laisser tremper, frotter avec une éponge non abrasive, traiter les traces au vinaigre ou au bicarbonate, sécher.",
        "Nettoyer l'inox en 4 gestes",
        [
            ("Tremper", "eau chaude", "et liquide vaisselle"),
            ("Frotter", "éponge", "non abrasive"),
            ("Détartrer", "vinaigre blanc", "ou bicarbonate"),
            ("Sécher", "chiffon doux", "pour éviter les traces"),
        ],
    )
    out["entretien-antiadhesif.svg"] = steps_svg(
        "Entretenir l'antiadhésif",
        "Quatre gestes : chauffer doucement, utiliser des ustensiles adaptés, laver sans abrasif, ranger avec protection.",
        "Préserver un revêtement antiadhésif",
        [
            ("Chauffer", "doucement,", "jamais à vide"),
            ("Ustensiles", "bois, silicone", "ou nylon"),
            ("Laver", "éponge douce,", "sans abrasif"),
            ("Ranger", "avec un feutre", "intercalaire"),
        ],
    )
    out["signes-usure.svg"] = steps_svg(
        "Signes d'usure d'un revêtement",
        "Quatre signes à surveiller : rayures profondes, écaillage, aliments qui accrochent, fond déformé.",
        "Quatre signes d'un revêtement fatigué",
        [
            ("Rayures", "profondes,", "métal visible"),
            ("Écailles", "ou cloques", "du revêtement"),
            ("Accroche", "malgré la", "matière grasse"),
            ("Fond", "déformé", "ou bombé"),
        ],
        "Un seul de ces signes, s'il est marqué, justifie de s'interroger sur le remplacement.",
    )
    out["longevite.svg"] = steps_svg(
        "Faire durer sa batterie",
        "Quatre habitudes : adapter le feu, éviter les chocs thermiques, nettoyer rapidement, ranger avec soin.",
        "Quatre habitudes qui font durer",
        [
            ("Feu adapté", "pas plus fort", "que nécessaire"),
            ("Pas de choc", "laisser tiédir", "avant l'eau froide"),
            ("Nettoyer", "sans attendre", "que ça sèche"),
            ("Ranger", "sans entasser", "ni frotter"),
        ],
    )
    return out


LOGO = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="Batterie de Cuisine">'
    f'<rect width="64" height="64" rx="14" fill="{INK}"/>'
    f'<rect x="12" y="26" width="30" height="20" rx="4" fill="{BG}"/>'
    f'<rect x="42" y="31" width="14" height="5" rx="2.5" fill="{COPPER}"/>'
    f'<rect x="12" y="46" width="30" height="4" rx="2" fill="{COPPER}"/>'
    f'<path d="M20 20 q-3 -4 0 -8 M27 20 q-3 -4 0 -8 M34 20 q-3 -4 0 -8" stroke="{BG}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    "</svg>"
)
