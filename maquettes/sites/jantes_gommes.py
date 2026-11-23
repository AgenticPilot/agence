"""Jantes & Gommes : jantes, pneus et packs montés, recherche par véhicule, livraison en Europe et outre-mer (fictif)."""
from composants import (GRIS, barre_tri, bouton, champ, contenu, entete, facettes, fil, grille, hero, img, marge, mobile, pagination, pied,
                        titre_section)
from maquette import Ecran
from sites.quai_des_jantes import dessin_jante, visuel_produit

NOM = "Jantes & Gommes"
CHARTE = "jantes-gommes"
NUIT, JAUNE = "#0F172A", "#FACC15"
T = {"nom": "Jantes & Gommes", "logo": NUIT, "primaire": NUIT, "accent": JAUNE, "sur_accent": "#0F172A", "voile": "#020617", "pied": NUIT}
LIENS = ["Jantes", "Pneus", "Packs", "Montage", "Blog"]
ACTIONS = ("Connexion", "Panier 0,00 €")
PIED = [("Boutique", ["Jantes", "Pneus", "Packs jantes + pneus", "Montage"]),
        ("Assistance", ["Suivre ma commande", "Livraison", "Retours", "Contact"]),
        ("Jantes & Gommes", ["Qui sommes-nous", "Blog", "CGV", "Mentions légales"])]
MARQUES = ["SIERRA", "BRAVA", "KOVA", "LUNAR", "MISTRAL", "ORIGO", "TERRA", "VANTA"]
PNEUS = [("Brava", "Eco Contact 2", "205/55 R16 91V", "Été", "79 €", ("B", "A", "70 dB")),
         ("Kova", "Winter Grip", "205/55 R16 94H", "Hiver", "92 €", ("C", "B", "71 dB")),
         ("Lunar", "All Season+", "205/55 R16 94V", "4 saisons", "88 €", ("C", "B", "69 dB")),
         ("Mistral", "Sport Line", "205/55 R16 91W", "Été", "104 €", ("B", "A", "72 dB")),
         ("Origo", "City Pro", "205/55 R16 91H", "Été", "64 €", ("C", "C", "70 dB")),
         ("Terra", "Trail 4x4", "215/65 R16 98H", "4 saisons", "118 €", ("C", "B", "71 dB"))]
TONS_SAISON = {"Été": "Avertissement", "Hiver": "Info", "4 saisons": "Succès"}


def dessin_pneu(e, x, y, d, couleur="#1F2937"):
    """Pneu vu de face : bande de roulement, flanc et jante argent au centre."""
    e.rect("Pneu", x, y, d, d, "#111827", rayon=d // 2)
    e.rect("Flanc", x + d * 0.08, y + d * 0.08, d * 0.84, d * 0.84, "#374151", rayon=d * 0.42)
    e.rect("Lettrage", x + d * 0.12, y + d * 0.12, d * 0.76, d * 0.76, "#1F2937", rayon=d * 0.38)
    dessin_jante(e, x + d * 0.2, y + d * 0.2, round(d * 0.6), "#C9CED6")


def carte_pneu(e, x, y, l, i):
    marque, modele, dimension, saison, prix, etiquette = PNEUS[i % len(PNEUS)]
    e.rect(f"Carte {marque} {modele}", x, y, l, 440, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
    visuel_produit(e, x + 12, y + 12, l - 24, 200, None, dessin=lambda e, xx, yy, d, c: dessin_pneu(e, xx, yy, d))
    e.instance(f"Badge/{TONS_SAISON[saison]}", x + 24, y + 24, nom=f"Badge {saison}", libelle=saison)
    yy = y + 228
    yy += e.texte(marque.upper(), x + 16, yy, l - 32, 13, 800, GRIS["doux"]) + 2
    yy += e.texte(modele, x + 16, yy, l - 32, 18, 700, GRIS["texte"]) + 4
    yy += e.texte(dimension, x + 16, yy, l - 32, 14, 400, GRIS["doux"]) + 12
    for k, (icone, val) in enumerate((("fuel", etiquette[0]), ("waves", etiquette[1]), ("zap", etiquette[2]))):
        xe = x + 16 + k * 76
        e.rect(f"Étiquette {val}", xe, yy, 68, 28, GRIS["fond"], rayon=6)
        e.icone(icone, xe + 8, yy + 6, 16, NUIT)
        e.texte(val, xe + 28, yy + 5, 40, 13, 700, NUIT)
    yy += 44
    e.texte(prix, x + 16, yy, 120, 26, 800, NUIT)
    e.texte("l'unité", x + 16 + 8 + len(prix) * 15, yy + 10, 80, 13, 400, GRIS["doux"])
    e.instance("Bouton icône/Primaire", x + l - 60, y + 380, nom="Ajouter au panier", nom_icone="shopping-cart")


def recherche_vehicule(e, titre="Choisissez votre véhicule"):
    m = marge(e)
    criteres = (("Marque", "Choisir"), ("Modèle", "Choisir"), ("Année", "Choisir"), ("Motorisation", "Choisir"))
    if mobile(e):
        e.y += 32
        e.texte(titre, m, e.y, contenu(e), 22, 800, GRIS["texte"])
        e.y += 44
        for lib, val in criteres:
            e.y += champ(e, lib, m, e.y, contenu(e), val, liste=True) + 12
        bouton(e, "Voir les produits compatibles", m, e.y, JAUNE, NUIT, l=contenu(e))
        e.y += 44
    else:
        y = e.y - 80
        e.rect("Recherche par véhicule", m, y, contenu(e), 160, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
        e.icone("car", m + 24, y + 22, 22, NUIT)
        e.texte(titre, m + 56, y + 20, 600, 20, 800, GRIS["texte"])
        l = (contenu(e) - 48 - 4 * 16 - 240) // 4
        for k, (lib, val) in enumerate(criteres):
            champ(e, lib, m + 24 + k * (l + 16), y + 60, l, val, liste=True)
        bouton(e, "Voir les produits", m + contenu(e) - 264, y + 84, JAUNE, NUIT, l=240)
        e.y += 80


def accueil(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    hero(e, T, img("jantes-gommes", "hero-montagne"), "Collection Sierra, en exclusivité",
         "Des jantes taillées pour les pistes comme pour la ville, montées et équilibrées avant l'envoi.", "Acheter maintenant",
         "Découvrir la collection", reserve=0 if mobile(e) else 80)
    recherche_vehicule(e)
    # Marques
    titre_section(e, "Nos marques", y_marge=56)

    def marque(e, x, y, l, i):
        e.rect(f"Logo {MARQUES[i]}", x, y, l, 72, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
        e.texte(MARQUES[i], x, y + 24, l, 18, 800, NUIT, "center")
    grille(e, 8, 8, marque, 72, colonnes_mobile=4, ecart=12)
    # Offres
    titre_section(e, "Prenez la route")
    offres = [("Pack jantes + pneus", "Quatre roues complètes, montées, valvées et équilibrées, prêtes à poser.", "route-vignes",
               "Composer mon pack"),
              ("Montage des jantes", "Faites poser vos roues dans l'un de nos 1 200 garages partenaires.", "voyage", "Trouver un garage")]

    def offre(e, x, y, l, i):
        titre, texte, image, cta = offres[i]
        h = 360
        e.image(f"Visuel {titre}", x, y, l, h, img("jantes-gommes", image), rayon=12)
        e.rect(f"Voile {titre}", x, y, l, h, "#020617", rayon=12, opacite=0.45)
        yy = y + h - (190 if mobile(e) else 170)
        yy += e.texte(titre, x + 28, yy, l - 56, 24 if mobile(e) else 30, 800, "#FFFFFF") + 8
        e.texte(texte, x + 28, yy, l - 56, 15, 400, "#E2E8F0")
        bouton(e, cta, x + 28, y + h - 72, JAUNE, NUIT)
    grille(e, 2, 2, offre, 360, colonnes_mobile=1, ecart=24)
    # Pneus par saison
    titre_section(e, "Pneus par saison", "Tous les pneus")
    saisons = [("Pneus été", "Adhérence et précision sur route chaude.", "sun", "#FEF3C7"),
               ("Pneus hiver", "Obligatoires en montagne du 1er novembre au 31 mars.", "waves", "#DBEAFE"),
               ("Pneus 4 saisons", "Un seul jeu de pneus toute l'année.", "leaf", "#DCFCE7")]

    def saison(e, x, y, l, i):
        titre, texte, icone, fond = saisons[i]
        e.rect(f"Saison {titre}", x, y, l, 168, fond, rayon=12)
        e.icone(icone, x + 24, y + 24, 28, NUIT)
        e.texte(titre, x + 24, y + 70, l - 48, 20, 800, NUIT)
        e.texte(texte, x + 24, y + 104, l - 48, 15, 400, "#334155")
    grille(e, 3, 3, saison, 168, colonnes_mobile=1, ecart=16)
    # Avantages
    e.y += 56
    avantages = [("truck", "Livraison en Europe et outre-mer"), ("lock", "Paiement sécurisé"), ("repeat", "Remboursement sous 14 jours")]
    h = 3 * 64 + 32 if mobile(e) else 104
    e.rect("Avantages", 0, e.y, e.largeur, h, NUIT)
    for k, (icone, txt) in enumerate(avantages):
        if mobile(e):
            x, y = m, e.y + 24 + k * 64
        else:
            x, y = m + k * (contenu(e) // 3), e.y + 38
        e.icone(icone, x, y, 26, JAUNE)
        e.texte(txt, x + 40, y + 2, 320, 17, 700, "#FFFFFF")
    e.y += h
    # Contact
    e.y += 72
    lt = contenu(e) if mobile(e) else 440
    y = e.y
    y += e.texte("Une question sur un montage ?", m, y, lt, 26 if mobile(e) else 32, 800, GRIS["texte"]) + 12
    y += e.texte("Nos conseillers vérifient la compatibilité de vos jantes et de vos pneus avec votre véhicule. Réponse sous 24 h ouvrées.",
                 m, y, lt, 16, 400, GRIS["doux"]) + 24
    if mobile(e):
        xf, yf, lf = m, y, contenu(e)
    else:
        xf, yf, lf = m + 520, e.y, contenu(e) - 520
    yf += champ(e, "Objet", xf, yf, lf, "Compatibilité de jantes", liste=True) + 16
    yf += champ(e, "Adresse e-mail", xf, yf, lf, "nom@exemple.fr") + 16
    yf += e.instance("Champ/Zone de texte", xf, yf, nom="Champ message", libelle="Message", valeur="", l=lf)[1] + 16
    bouton(e, "Envoyer", xf, yf, NUIT, l=160)
    e.y = max(y, yf + 44)
    pied(e, T, PIED)


def listing(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    fil(e, "Accueil", "Pneus")
    e.texte("Pneus", m, e.y, contenu(e), 30 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 56 if mobile(e) else 64
    # Recherche par dimension
    criteres = (("Largeur", "205"), ("Hauteur", "55"), ("Diamètre", "R16"), ("Charge et vitesse", "91V"))
    if mobile(e):
        demi = (contenu(e) - 12) // 2
        for k, (lib, val) in enumerate(criteres):
            champ(e, lib, m + (k % 2) * (demi + 12), e.y + (k // 2) * 88, demi, val, liste=True)
        e.y += 176
        bouton(e, "Rechercher", m, e.y, JAUNE, NUIT, l=contenu(e), icone="search")
        e.y += 64
    else:
        e.rect("Recherche par dimension", m, e.y, contenu(e), 120, GRIS["fond"], rayon=10)
        l = (contenu(e) - 48 - 4 * 16 - 200) // 4
        for k, (lib, val) in enumerate(criteres):
            champ(e, lib, m + 24 + k * (l + 16), e.y + 24, l, val, liste=True)
        bouton(e, "Rechercher", m + contenu(e) - 224, e.y + 48, JAUNE, NUIT, l=200, icone="search")
        e.y += 152
    groupes = [("Saison", ["Été (128)", "Hiver (74)", "4 saisons (52)"]),
               ("Type", ["Tourisme", "4x4 et SUV", "Camionnette"]),
               ("Marque", ["Brava", "Kova", "Lunar", "Mistral", "Origo"]),
               ("Freinage sur sol mouillé", ["A", "B", "C"]),
               ("Prix à l'unité", ["Moins de 70 €", "70 à 100 €", "Plus de 100 €"])]
    if mobile(e):
        demi = (contenu(e) - 12) // 2
        bouton(e, "Filtrer", m, e.y, NUIT, l=demi)
        bouton(e, "Trier", m + demi + 12, e.y, NUIT, l=demi, contour=True)
        e.y += 64
        e.texte("254 pneus en 205/55 R16", m, e.y, contenu(e), 16, 600, GRIS["texte"])
        e.y += 36
        grille(e, 4, 1, carte_pneu, 440, ecart=16, colonnes_tablette=2)
    else:
        lf = 280
        hf = facettes(e, m, e.y, lf, groupes, NUIT, set())
        x, l, y = m + lf + 40, contenu(e) - lf - 40, e.y
        y += barre_tri(e, x, y, l, "254 pneus en 205/55 R16")
        cols, ecart = 3, 24
        lc = (l - (cols - 1) * ecart) // cols
        for i in range(6):
            carte_pneu(e, x + (i % cols) * (lc + ecart), y + (i // cols) * (440 + ecart), lc, i)
        e.y = max(y + 2 * 464, e.y + hf)
    pagination(e, NUIT)
    pied(e, T, PIED)


def pack(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    fil(e, "Accueil", "Packs", "Composer mon pack")
    e.texte("Composer mon pack jantes + pneus", m, e.y, contenu(e), 28 if mobile(e) else 40, 800, GRIS["texte"], interligne=1.15)
    e.y += 84 if mobile(e) else 72
    # Étapes
    etapes = ["Véhicule", "Jantes", "Pneus", "Montage"]
    le = contenu(e) // 4
    for k, nom in enumerate(etapes):
        x = m + k * le
        fait, actif = k < 2, k == 2
        e.rect(f"Trait étape {nom}", x, e.y + 17, le, 3, NUIT if fait else GRIS["trait"])
        e.rect(f"Pastille {nom}", x, e.y, 36, 36, NUIT if fait else (JAUNE if actif else "#FFFFFF"), rayon=18,
               bordure=None if fait or actif else GRIS["trait"])
        if fait:
            e.icone("check", x + 8, e.y + 8, 20, "#FFFFFF")
        else:
            e.texte(str(k + 1), x, e.y + 8, 36, 16, 800, NUIT, "center")
        if not mobile(e) or actif:
            e.texte(nom, x, e.y + 46, 160, 15, 700 if actif else 400, GRIS["texte"])
    e.y += 96
    # Choix des pneus et du montage
    lc = contenu(e) if mobile(e) else contenu(e) - 440
    y = e.y
    e.rect("Jante choisie", m, y, lc, 112, GRIS["fond"], rayon=10)
    dessin_jante(e, m + 16, y + 16, 80, "#4B5563")
    e.texte("Jantes choisies", m + 116, y + 22, lc - 200, 13, 700, GRIS["doux"])
    e.texte('Sierra Trail 17" anthracite · 5x114,3', m + 116, y + 44, lc - 200, 17, 700, GRIS["texte"])
    if not mobile(e):
        bouton(e, "Modifier", m + lc - 136, y + 34, NUIT, contour=True, petit=True, l=112)
    y += 144
    y += e.texte("Choisissez vos pneus (225/45 R17)", m, y, lc, 22, 800, GRIS["texte"]) + 16
    choix = [("Brava Eco Contact 2", "Été · B · A · 70 dB", "79 €", True), ("Lunar All Season+", "4 saisons · C · B · 69 dB", "88 €", False),
             ("Mistral Sport Line", "Été · B · A · 72 dB", "104 €", False)]
    def option(nom, detail, prix, actif, x_texte, pneu):
        """Carte à bouton radio ; en mobile le prix passe sous le détail. Renvoie la hauteur."""
        i0 = len(e.elements)
        e.instance("Radio/Sélectionné" if actif else "Radio/Non sélectionné", m + 16, y + 18, nom=f"Radio {nom}", libelle="")
        if pneu:
            dessin_pneu(e, m + 60, y + 16, 64)
        lt = lc - x_texte - (16 if mobile(e) else 160)
        yy = y + 18
        yy += e.texte(nom, m + x_texte, yy, lt, 16, 700, GRIS["texte"]) + 4
        yy += e.texte(detail, m + x_texte, yy, lt, 14, 400, GRIS["doux"])
        if mobile(e):
            yy += e.texte(prix, m + x_texte, yy + 6, lt, 16, 800, NUIT) + 6
        else:
            e.texte(prix, m + lc - 140, y + 28, 120, 16, 800, NUIT, "right")
        h = max(yy - y + 18, 96 if pneu else 80)
        e.elements.insert(i0, {"t": "rect", "nom": f"Option {nom}", "x": m, "y": y, "l": lc, "h": h, "c": "#FFFFFF", "r": 10,
                               "b": NUIT if actif else GRIS["trait"], "o": 1})
        return h

    for nom, detail, prix, actif in choix:
        y += option(nom, detail, f"{prix} / pneu", actif, 140, True) + 12
    y += 24
    y += e.texte("Montage", m, y, lc, 22, 800, GRIS["texte"]) + 16
    options = [("Pack monté, valvé et équilibré", "Livré prêt à poser", "+ 96 €", True),
               ("Montage dans un garage partenaire", "Rendez-vous choisi après la commande", "+ 60 €", False),
               ("Sans montage", "Jantes et pneumatiques livrés à part", "0 €", False)]
    for nom, detail, prix, actif in options:
        y += option(nom, detail, prix, actif, 64, False) + 12
    # Récapitulatif
    if mobile(e):
        xr, yr, lr = m, y + 24, contenu(e)
    else:
        xr, yr, lr = m + contenu(e) - 400, e.y, 400
    hr = 400
    e.rect("Récapitulatif", xr, yr, lr, hr, NUIT, rayon=12)
    yy = yr + 28
    e.texte("Votre pack", xr + 28, yy, lr - 56, 22, 800, "#FFFFFF")
    yy += 52
    for lib, val in (("4 jantes Sierra Trail 17\"", "596 €"), ("4 pneus Brava Eco Contact 2", "316 €"), ("Montage et équilibrage", "96 €"),
                     ("Livraison", "Offerte")):
        e.texte(lib, xr + 28, yy, lr - 160, 15, 400, "#CBD5E1")
        e.texte(val, xr + lr - 128, yy, 100, 15, 700, "#FFFFFF", "right")
        yy += 34
    e.rect("Trait total", xr + 28, yy + 4, lr - 56, 1, "#334155")
    yy += 24
    e.texte("Total TTC", xr + 28, yy, 160, 18, 700, "#FFFFFF")
    e.texte("1 008 €", xr + lr - 188, yy - 6, 160, 28, 800, JAUNE, "right")
    yy += 44
    e.texte("ou 4 x 252 € sans frais", xr + 28, yy, lr - 56, 14, 400, "#CBD5E1")
    bouton(e, "Ajouter le pack au panier", xr + 28, yr + hr - 72, JAUNE, NUIT, l=lr - 56, icone="shopping-cart")
    e.y = max(y, yr + hr)
    pied(e, T, PIED)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440), Ecran("Tablette", 768), Ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Pneus", ecrans(listing)), ("Pack jantes + pneus", ecrans(pack))]
