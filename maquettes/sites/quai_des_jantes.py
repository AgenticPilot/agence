"""Quai des Jantes : vente en ligne de jantes alu, jantes tôle et pneus, montage en centres partenaires (fictif)."""
from composants import (GRIS, barre_tri, bouton, champ, contenu, entete, facettes, fil, grille, hero, img, marge, mobile, pagination, pied,
                        puces_filtres, tablette, titre_section)
from chartes import luminance
from maquette import Ecran

NOM = "Quai des Jantes"
CHARTE = "quai-des-jantes"
ANTHRACITE, ROUGE = "#1F2937", "#E11D48"
T = {"nom": "QUAI DES JANTES", "logo": ANTHRACITE, "primaire": ANTHRACITE, "accent": ROUGE, "sur_accent": "#FFFFFF", "voile": "#000000",
     "pied": ANTHRACITE, "bandeau": "Service commercial du lundi au samedi · Paiement en 3 ou 4 fois · Packs montés, valvés et équilibrés"}
LIENS = ["Jantes alu", "Jantes tôle", "Roues de secours", "Pneus", "Accessoires", "Marques"]
ACTIONS = ("Compte", "Panier (0)")
PIED = [("Boutique", ["Jantes alu", "Jantes tôle", "Pneus", "Accessoires"]),
        ("Conseils", ["Choisir son entraxe", "Jantes et hiver", "Jantes 4x4", "Blog"]),
        ("Quai des Jantes", ["La société", "Livraison", "Nos engagements", "Contact"])]
FINITIONS = {"Argent": "#C9CED6", "Noir brillant": "#1F2937", "Anthracite": "#4B5563", "Bronze": "#A16207", "Gris mat": "#8B9099",
             "Noir face polie": "#111827"}
JANTES = [("Velox Strada", "Argent", '17"', "119 €", "476 €", 12), ("Norda Arctic", "Noir brillant", '18"', "149 €", "596 €", 3),
          ("Kress Monza", "Anthracite", '17"', "132 €", "528 €", 20), ("Targa Dune 4x4", "Bronze", '18"', "189 €", "756 €", 6),
          ("Omni City", "Gris mat", '16"', "94 €", "376 €", 34), ("Altra RS", "Noir face polie", '19"', "219 €", "876 €", 2)]
MARQUES = ["ALTRA", "VELOX", "NORDA", "KRESS", "OMNI", "TARGA"]


def dessin_jante(e, x, y, d, couleur):
    """Jante vue de face en formes simples : jante, voile, cinq ouvertures, moyeu et écrous."""
    e.rect("Jante", x, y, d, d, couleur, rayon=d // 2)
    e.rect("Gorge", x + d * 0.05, y + d * 0.05, d * 0.9, d * 0.9, "#0F172A", rayon=d * 0.45, opacite=0.35)
    e.rect("Voile", x + d * 0.1, y + d * 0.1, d * 0.8, d * 0.8, couleur, rayon=d * 0.4)
    c = d / 2
    creux = "#9CA3AF" if luminance(couleur) < 0.05 else "#111827"
    for dx, dy in ((0, -0.27), (0.257, -0.083), (0.159, 0.218), (-0.159, 0.218), (-0.257, -0.083)):
        e.rect("Ouverture", x + c + dx * d - d * 0.1, y + c + dy * d - d * 0.1, d * 0.2, d * 0.2, creux, rayon=d * 0.1, opacite=0.75)
    e.rect("Moyeu", x + c - d * 0.1, y + c - d * 0.1, d * 0.2, d * 0.2, "#E5E7EB", rayon=d * 0.1, bordure="#6B7280")
    e.rect("Cache-moyeu", x + c - d * 0.04, y + c - d * 0.04, d * 0.08, d * 0.08, couleur, rayon=d * 0.04)


def visuel_produit(e, x, y, l, h, couleur, dessin=None):
    e.rect("Fond visuel", x, y, l, h, GRIS["fond"], rayon=8)
    d = min(l, h) * 0.78
    (dessin or dessin_jante)(e, x + (l - d) / 2, y + (h - d) / 2, round(d), couleur)


def carte_jante(e, x, y, l, i):
    nom, finition, taille, prix, set4, stock = JANTES[i % len(JANTES)]
    e.rect(f"Carte {nom}", x, y, l, 420, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
    visuel_produit(e, x + 12, y + 12, l - 24, 220, FINITIONS[finition])
    if stock <= 3:
        e.instance("Badge/Avertissement", x + 24, y + 24, nom="Badge stock", libelle=f"Plus que {stock}")
    yy = y + 248
    yy += e.texte(f"{nom} {taille}", x + 16, yy, l - 32, 18, 700, GRIS["texte"]) + 4
    yy += e.texte(f"{finition} · 7,5 x {taille[:-1]} · 5x112", x + 16, yy, l - 32, 14, 400, GRIS["doux"]) + 12
    e.texte(prix, x + 16, yy, 120, 26, 800, ROUGE)
    e.texte("l'unité", x + 16 + 8 + len(prix) * 15, yy + 10, 80, 13, 400, GRIS["doux"])
    yy += 40
    e.texte(f"soit {set4} les 4", x + 16, yy, l - 32, 14, 600, GRIS["texte"])
    e.icone("circle-check", x + 16, y + 384, 16, "#15803D")
    e.texte(f"En stock · {stock} disponibles", x + 40, y + 383, l - 56, 13, 600, "#15803D")


def accueil(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    hero(e, T, img("quai-des-jantes", "hero-roue"), "Jantes alu et pneus au juste prix",
         "Plus de 4 000 jantes en stock, livrées montées et équilibrées ou posées dans l'un de nos 5 000 centres partenaires.",
         "Trouver mes jantes", "Voir les packs", reserve=0 if mobile(e) else 80)
    # Recherche par dimension
    criteres = (("Diamètre", '17"'), ("Largeur", "7,5"), ("Entraxe", "5x112"), ("Déport", "ET 45"))
    if mobile(e):
        e.y += 32
        e.texte("Rechercher par dimension", m, e.y, contenu(e), 22, 800, GRIS["texte"])
        e.y += 44
        demi = (contenu(e) - 12) // 2
        for k, (lib, val) in enumerate(criteres):
            champ(e, lib, m + (k % 2) * (demi + 12), e.y + (k // 2) * 88, demi, val, liste=True)
        e.y += 176
        bouton(e, "Voir les 86 jantes", m, e.y, ROUGE, l=contenu(e))
        e.y += 44
    else:
        y = e.y - 80
        e.rect("Recherche par dimension", m, y, contenu(e), 160, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
        e.texte("Rechercher par dimension", m + 24, y + 20, 600, 20, 800, GRIS["texte"])
        l = (contenu(e) - 48 - 4 * 16 - 240) // 4
        for k, (lib, val) in enumerate(criteres):
            champ(e, lib, m + 24 + k * (l + 16), y + 60, l, val, liste=True)
        bouton(e, "Voir les 86 jantes", m + contenu(e) - 264, y + 84, ROUGE, l=240)
        e.y += 80
    titre_section(e, "Notre sélection du moment", "Toutes les jantes alu")
    grille(e, 6, 3, carte_jante, 420, colonnes_mobile=1, ecart=24, defilement=True)
    # Bannière 4x4
    e.y += 72
    h = 520 if mobile(e) else 380
    e.rect("Bannière 4x4", 0, e.y, e.largeur, h, ANTHRACITE)
    if mobile(e):
        e.image("Visuel 4x4", 0, e.y, e.largeur, 200, img("quai-des-jantes", "roue-bleue"))
        y, l = e.y + 228, contenu(e)
    else:
        e.image("Visuel 4x4", e.largeur // 2, e.y, e.largeur // 2, h, img("quai-des-jantes", "roue-bleue"))
        y, l = e.y + 72, 540
    y += e.texte("Jantes sport, SUV et 4x4 : un savoir-faire reconnu", m, y, l, 26 if mobile(e) else 40, 800, "#FFFFFF", interligne=1.1) + 16
    y += e.texte("Charges renforcées, déports adaptés, homologation TÜV : nos conseillers vérifient chaque montage avant l'envoi.",
                 m, y, l, 16 if mobile(e) else 18, 400, "#D1D5DB") + 28
    bouton(e, "Voir les jantes 4x4", m, y, ROUGE)
    e.y += h
    # Réassurance
    titre_section(e, "Achetez l'esprit tranquille")
    arguments = [("Montage partenaire", "5 000 centres en France, dont 400 sélectionnés Premium.", "wrench"),
                 ("Paiement en 3 ou 4 fois", "Sans frais dès 300 € d'achat.", "credit-card"),
                 ("Remboursement 14 jours", "Retour gratuit si la jante ne convient pas.", "repeat"),
                 ("Packs prêts à poser", "Montés, valvés et équilibrés dans notre atelier.", "package")]

    def argument(e, x, y, l, i):
        titre, texte, icone = arguments[i]
        e.rect(f"Argument {titre}", x, y, l, 150, GRIS["fond"], rayon=8)
        e.icone(icone, x + 20, y + 22, 28, ROUGE)
        hh = e.texte(titre, x + 20, y + 68, l - 40, 17, 700, GRIS["texte"])
        e.texte(texte, x + 20, y + 74 + hh, l - 40, 14, 400, GRIS["doux"])
    grille(e, 4, 4, argument, 150, colonnes_mobile=1, ecart=16)
    # Marques
    titre_section(e, "Nos marques de jantes")

    def marque(e, x, y, l, i):
        e.rect(f"Logo {MARQUES[i]}", x, y, l, 80, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
        e.texte(MARQUES[i], x, y + 27, l, 20, 800, ANTHRACITE, "center")
    grille(e, 6, 6, marque, 80, colonnes_mobile=3, ecart=16)
    pied(e, T, PIED)


def listing(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    fil(e, "Accueil", "Jantes alu")
    e.texte("Jantes alu", m, e.y, contenu(e), 30 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 56 if mobile(e) else 64
    e.y += e.texte("Jantes alu pour voitures, SUV et 4x4, du 15 au 20 pouces, livrées seules ou en pack monté avec pneus.", m, e.y,
                   contenu(e) if mobile(e) else 760, 16, 400, GRIS["doux"]) + 28
    groupes = [("Diamètre", ['16" (54)', '17" (96)', '18" (61)', '19" (37)']),
               ("Entraxe", ["4x100", "5x108", "5x112", "5x114,3"]),
               ("Finition", ["Argent", "Noir brillant", "Anthracite", "Bronze"]),
               ("Marque", ["Altra", "Velox", "Norda", "Kress"]),
               ("Prix à l'unité", ["Moins de 100 €", "100 à 150 €", "Plus de 150 €"])]
    if mobile(e):
        demi = (contenu(e) - 12) // 2
        bouton(e, "Filtrer (1)", m, e.y, ANTHRACITE, l=demi)
        bouton(e, "Trier", m + demi + 12, e.y, ANTHRACITE, l=demi, contour=True)
        e.y += 64
        e.texte("96 jantes", m, e.y, contenu(e), 16, 600, GRIS["texte"])
        e.y += 36
        grille(e, 4, 1, carte_jante, 420, ecart=16, colonnes_tablette=2)
    else:
        lf = 280
        hf = facettes(e, m, e.y, lf, groupes, ROUGE, {'17" (96)', "5x112"})
        x, l, y = m + lf + 40, contenu(e) - lf - 40, e.y
        y += barre_tri(e, x, y, l, "96 jantes")
        y += puces_filtres(e, x, y, ['17"', "5x112"], ANTHRACITE)
        cols, ecart = 3, 24
        lc = (l - (cols - 1) * ecart) // cols
        for i in range(9):
            carte_jante(e, x + (i % cols) * (lc + ecart), y + (i // cols) * (420 + ecart), lc, i)
        e.y = max(y + 3 * 444, e.y + hf)
    pagination(e, ROUGE)
    pied(e, T, PIED)


def fiche(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    nom, finition, taille, prix, set4, stock = JANTES[0]
    fil(e, "Accueil", "Jantes alu", "Velox", f"{nom} {taille}")
    couleur = FINITIONS[finition]
    # Galerie
    if tablette(e):
        lg, hg = (contenu(e) - 24) // 2, 300
    elif mobile(e):
        lg, hg = contenu(e), 300
    else:
        lg, hg = 620, 520
    visuel_produit(e, m, e.y, lg, hg, couleur)
    yv = e.y + hg + 16
    lv = (lg - 3 * 12) // 4
    for k in range(4):
        e.rect(f"Vignette {k + 1}", m + k * (lv + 12), yv, lv, lv * 0.8, GRIS["fond"], rayon=8, bordure=ROUGE if k == 0 else GRIS["trait"])
        dessin_jante(e, m + k * (lv + 12) + lv * 0.2, yv + lv * 0.1, round(lv * 0.6), couleur)
    fin_galerie = yv + lv * 0.8
    # Informations d'achat
    if tablette(e):
        x, y, l = m + lg + 24, e.y, contenu(e) - lg - 24
    elif mobile(e):
        x, y, l = m, fin_galerie + 32, contenu(e)
    else:
        x, y, l = m + lg + 56, e.y, contenu(e) - lg - 56
    y += e.texte("VELOX", x, y, l, 14, 800, GRIS["doux"]) + 4
    y += e.texte(f"{nom} {taille} {finition}", x, y, l, 26 if mobile(e) else 34, 800, GRIS["texte"], interligne=1.15) + 12
    for k in range(5):
        e.icone("star", x + k * 22, y, 18, "#F59E0B")
    e.texte("4,6 · 38 avis", x + 120, y, 200, 14, 600, GRIS["doux"])
    y += 36
    e.texte(prix, x, y, 140, 36, 800, ROUGE)
    e.texte("l'unité TTC", x + 110, y + 16, 140, 14, 400, GRIS["doux"])
    y += 52
    y += e.texte(f"soit {set4} le set de 4 · ou 4 x 119 € sans frais", x, y, l, 15, 600, GRIS["texte"]) + 24
    e.texte("Diamètre", x, y, l, 15, 700, GRIS["texte"])
    y += 30
    for k, d in enumerate(('16"', '17"', '18"')):
        e.rect(f"Diamètre {d}", x + k * 84, y, 72, 44, ANTHRACITE if k == 1 else "#FFFFFF", rayon=8, bordure=ANTHRACITE)
        e.texte(d, x + k * 84, y + 12, 72, 16, 700, "#FFFFFF" if k == 1 else ANTHRACITE, "center")
    y += 64
    demi = (l - 16) // 2
    champ(e, "Entraxe", x, y, demi, "5x112", liste=True)
    y += champ(e, "Déport", x + demi + 16, y, demi, "ET 45", liste=True) + 20
    e.instance("Alerte/Succès", x, y, nom="Compatibilité", titre="Compatible avec votre véhicule", message="Clio V 1.0 TCe 2021, alésage 57,1 mm.",
               l=l)
    y += 92
    e.texte("Quantité", x, y + 12, 90, 15, 700, GRIS["texte"])
    e.instance("Bouton icône/Contour", x + 96, y, nom="Moins", nom_icone="minus")
    e.rect("Quantité", x + 148, y, 56, 44, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
    e.texte("4", x + 148, y + 12, 56, 16, 700, GRIS["texte"], "center")
    e.instance("Bouton icône/Contour", x + 212, y, nom="Plus", nom_icone="plus")
    y += 64
    y += e.instance("Case à cocher/Non cochée", x, y, nom="Option pack", libelle="En pack monté avec 4 pneus été (+ 312 €)")[1] + 16
    bouton(e, "Ajouter au panier", x, y, ROUGE, l=l, icone="shopping-cart")
    y += 64
    for icone, txt in (("truck", "Livraison offerte en 48 h, colis suivi"), ("wrench", "Montage dans un centre partenaire près de chez vous"),
                       ("repeat", "Remboursement sous 14 jours")):
        e.icone(icone, x, y, 20, ANTHRACITE)
        y += e.texte(txt, x + 32, y, l - 32, 15, 400, GRIS["texte"]) + 12
    e.y = max(fin_galerie, y)
    # Caractéristiques et avis
    titre_section(e, "Caractéristiques")
    lignes = [("Diamètre", '17 pouces'), ("Largeur", "7,5 pouces"), ("Entraxe", "5x112"), ("Déport", "ET 45"), ("Alésage", "57,1 mm"),
              ("Charge maximale", "690 kg"), ("Homologation", "TÜV, rapport fourni")]
    lt = contenu(e) if mobile(e) else 760
    for k, (cle, val) in enumerate(lignes):
        e.rect(f"Ligne {cle}", m, e.y, lt, 48, GRIS["fond"] if k % 2 == 0 else "#FFFFFF")
        e.texte(cle, m + 16, e.y + 14, lt // 2, 15, 600, GRIS["doux"])
        e.texte(val, m + lt // 2, e.y + 14, lt // 2 - 16, 15, 700, GRIS["texte"])
        e.y += 48
    titre_section(e, "Avis clients")
    avis = [("Julien M.", "Montage impeccable au centre partenaire, rendu superbe sur ma Clio.", "il y a 2 semaines"),
            ("Sonia R.", "Livrées en 48 h, bien emballées. Le conseiller a vérifié le déport avec moi.", "il y a 1 mois")]

    def carte_avis(e, x, y, l, i):
        auteur, texte, date = avis[i]
        e.rect(f"Avis {auteur}", x, y, l, 160, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
        for k in range(5):
            e.icone("star", x + 20 + k * 20, y + 20, 16, "#F59E0B")
        e.texte(texte, x + 20, y + 52, l - 40, 15, 400, GRIS["texte"])
        e.texte(f"{auteur} · {date}", x + 20, y + 120, l - 40, 13, 700, GRIS["doux"])
    grille(e, 2, 2, carte_avis, 160, colonnes_mobile=1, ecart=24)
    pied(e, T, PIED)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440), Ecran("Tablette", 768), Ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Jantes alu", ecrans(listing)), ("Fiche jante", ecrans(fiche))]
