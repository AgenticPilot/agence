"""RRC : réseau de concessions automobiles multimarques (fictif)."""
from composants import (GRIS, barre_tri, bouton, champ, entete, facettes, fil, grille, hero, img, marge, mobile, pagination, pied,
                        points_carrousel, puces_filtres, tablette, titre_section, contenu)
from maquette import Ecran

NOM = "RRC"
CHARTE = "rrc"
T = {"nom": "RRC", "logo": "#0B1F3A", "primaire": "#0B1F3A", "accent": "#F2B705", "sur_accent": "#0B1F3A", "voile": "#0B1F3A",
     "bandeau": "Réseau Route Concessions · 42 sites en France · Ouvert le samedi"}
LIENS = ["Acheter", "Neuf", "Occasion", "Entretien", "Reprise", "Nos sites"]
PIED = [("Acheter", ["Véhicules neufs", "Occasions", "Utilitaires", "Électrique"]),
        ("Services", ["Prendre rendez-vous", "Faire reprendre", "Financement", "Pièces"]),
        ("RRC", ["Nos concessions", "Blog", "Recrutement", "Contact"])]
VEHICULES = [("Kestrel Aura", "Essence · 2021 · 38 200 km", "18 490 €", "vehicule-1", "Occasion"),
             ("Norvik Sentier", "Hybride · 2024 · 0 km", "32 900 €", "vehicule-2", "Neuf"),
             ("Ardent Classic", "Essence · 2019 · 61 000 km", "14 990 €", "vehicule-3", "Occasion"),
             ("Kestrel Trail 4x4", "Diesel · 2022 · 24 500 km", "27 400 €", "vehicule-4", "Occasion"),
             ("Norvik Urban SUV", "Électrique · 2025 · 0 km", "36 750 €", "vehicule-5", "Neuf"),
             ("Solenne City", "Électrique · 2023 · 12 800 km", "19 900 €", "vehicule-6", "Occasion")]


STOCK_NEUF = [("Norvik Urban SUV Essentiel", "Noir Onyx · Dispo immédiate", "36 750 €", "vehicule-5", "Neuf"),
              ("Norvik Urban SUV Évolution", "Blanc Nacre · Sous 15 jours", "39 900 €", "vehicule-5", "Neuf"),
              ("Norvik Urban SUV Évolution", "Gris Titane · Dispo immédiate", "40 650 €", "vehicule-5", "Neuf"),
              ("Norvik Urban SUV Iconic", "Bleu Abysse · Sous 30 jours", "44 200 €", "vehicule-5", "Neuf")]


def carte_vehicule(e, x, y, l, i, liste=VEHICULES):
    nom, meta, prix, image, etat = liste[i % len(liste)]
    e.rect(f"Carte {nom}", x, y, l, 400, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
    e.image(f"Photo {nom}", x, y, l, 210, img("rrc", image), rayon=10)
    e.instance("Badge/Succès" if etat == "Neuf" else "Badge/Neutre", x + 12, y + 12, nom=f"Badge {etat}", libelle=etat)
    e.instance("Bouton icône/Contour", x + l - 56, y + 12, nom="Ajouter aux favoris", nom_icone="heart")
    yy = y + 228
    yy += e.texte(nom, x + 20, yy, l - 40, 20, 700, GRIS["texte"]) + 8
    yy += e.texte(meta, x + 20, yy, l - 40, 15, 400, GRIS["doux"]) + 16
    yy += e.texte(prix, x + 20, yy, l - 40, 26, 800, T["primaire"]) + 4
    e.texte("ou 289 €/mois*", x + 20, yy, l - 40, 14, 400, GRIS["doux"])


def accueil(e):
    entete(e, T, LIENS)
    hero(e, T, img("rrc", "coucher"), "Votre prochaine voiture est près de chez vous",
         "Plus de 3 000 véhicules neufs et d'occasion, garantis et révisés dans nos ateliers.", "Voir les véhicules", "Faire estimer ma voiture",
         reserve=0 if mobile(e) else 60)
    # Recherche rapide en surimpression
    m = marge(e)
    if mobile(e):
        e.y += 24
        for k, (lib, val) in enumerate((("Marque", "Toutes les marques"), ("Budget max", "25 000 €"))):
            e.y += champ(e, lib, m, e.y, contenu(e), val) + 12
        bouton(e, "Rechercher 1 248 véhicules", m, e.y, T["primaire"], l=contenu(e))
        e.y += 48
    else:
        y = e.y - 60
        e.rect("Recherche rapide", m, y, contenu(e), 140, "#FFFFFF", rayon=12, bordure=GRIS["trait"])
        l = (contenu(e) - 48 - 3 * 16 - 260) // 3
        for k, (lib, val) in enumerate((("Marque", "Toutes les marques"), ("Modèle", "Tous les modèles"), ("Budget max", "25 000 €"))):
            champ(e, lib, m + 24 + k * (l + 16), y + 28, l, val)
        bouton(e, "Rechercher 1 248 véhicules", m + contenu(e) - 284, y + 52, T["primaire"], l=260)
        e.y += 80
    # Raccourcis
    titre_section(e, "Que souhaitez-vous faire ?")
    raccourcis = ["Acheter neuf", "Acheter d'occasion", "Prendre RDV atelier", "Faire reprendre", "Trouver un site", "Pièces et accessoires"]
    pictos = ["star", "search", "calendar", "arrow-right", "map-pin", "package"]

    def raccourci(e, x, y, l, i):
        e.rect(f"Raccourci {raccourcis[i]}", x, y, l, 112, GRIS["fond"], rayon=10)
        e.rect("Pastille pictogramme", x + 16, y + 16, 40, 40, T["accent"], rayon=20)
        e.icone(pictos[i], x + 26, y + 26, 20, T["primaire"])
        e.texte(raccourcis[i], x + 16, y + 70, l - 32, 16, 700, GRIS["texte"])
    grille(e, 6, 6, raccourci, 112, colonnes_mobile=2, ecart=16, colonnes_tablette=3)
    # Stock
    titre_section(e, "Nos véhicules du moment", "Tout le stock")
    grille(e, 4, 4, carte_vehicule, 400, defilement=True)
    points_carrousel(e, 4, T["primaire"])
    # Marques
    titre_section(e, "Les marques du réseau")
    marques = ["KESTREL", "NORVIK", "ARDENT", "SOLENNE", "VOLTA", "ORIA"]

    def marque(e, x, y, l, i):
        e.rect(f"Logo {marques[i]}", x, y, l, 88, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
        e.texte(marques[i], x, y + 30, l, 20, 800, GRIS["doux"], "center")
    grille(e, 6, 6, marque, 88, colonnes_mobile=3, ecart=16)
    # Atelier
    e.y += 72
    h = 640 if mobile(e) else 420
    e.rect("Bloc atelier", 0, e.y, e.largeur, h, GRIS["fond"])
    if mobile(e):
        e.image("Photo atelier", m, e.y + 32, contenu(e), 220, img("rrc", "atelier"), rayon=12)
        y = e.y + 276
    else:
        e.image("Photo atelier", e.largeur // 2, e.y + 48, e.largeur // 2 - m, 324, img("rrc", "atelier"), rayon=12)
        y = e.y + 80
    l = contenu(e) if mobile(e) else 520
    y += e.texte("Entretien et réparation toutes marques", m, y, l, 30, 800, GRIS["texte"]) + 16
    y += e.texte("Révision, pneus, freins, climatisation : réservez un créneau en ligne et récupérez votre véhicule le soir même.",
                 m, y, l, 18, 400, GRIS["doux"]) + 28
    bouton(e, "Prendre rendez-vous", m, y, T["primaire"])
    e.y += h
    # Avis
    titre_section(e, "Ils nous ont fait confiance")
    avis = [("Camille R.", "Livraison à l'heure, véhicule impeccable et vendeur à l'écoute."),
            ("Hugo B.", "Reprise de mon ancienne voiture au juste prix, tout réglé en une visite."),
            ("Inès T.", "Atelier rapide, devis respecté. Je recommande.")]

    def carte_avis(e, x, y, l, i):
        e.rect(f"Avis {avis[i][0]}", x, y, l, 180, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
        e.texte("★★★★★", x + 24, y + 24, 200, 20, 700, T["accent"])
        e.texte(f"« {avis[i][1]} »", x + 24, y + 60, l - 48, 16, 400, GRIS["texte"])
        e.texte(avis[i][0], x + 24, y + 140, l - 48, 15, 700, GRIS["doux"])
    grille(e, 3, 3, carte_avis, 180, defilement=True)
    # Blog
    titre_section(e, "Conseils et actualités", "Le blog")
    articles = [("route", "Bien préparer un long trajet en voiture électrique"), ("interieur", "Leasing ou achat : comment choisir"),
                ("entretien", "Les 5 points à vérifier avant l'hiver")]

    def carte_article(e, x, y, l, i, h_img=200):
        e.image(f"Visuel {articles[i][1]}", x, y, l, h_img, img("rrc", articles[i][0]), rayon=10)
        e.texte("Conseil · 4 min", x, y + h_img + 16, l, 14, 600, GRIS["doux"])
        e.texte(articles[i][1], x, y + h_img + 44, l, 20, 700, GRIS["texte"])
    grille(e, 3, 3, carte_article, 300, une=200)
    pied(e, T, PIED)


def listing(e):
    entete(e, T, LIENS)
    fil(e, "Accueil", "Acheter", "Occasion")
    m = marge(e)
    e.texte("Véhicules d'occasion", m, e.y, contenu(e), 30 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 64
    groupes = [("Marque", ["Kestrel (412)", "Norvik (318)", "Ardent (205)", "Solenne (96)"]),
               ("Énergie", ["Électrique", "Hybride", "Essence", "Diesel"]),
               ("Prix", ["Moins de 15 000 €", "15 000 à 25 000 €", "Plus de 25 000 €"]),
               ("Boîte", ["Automatique", "Manuelle"])]
    if mobile(e):
        bouton(e, "Filtrer (2)", m, e.y, T["primaire"], l=(contenu(e) - 12) // 2)
        bouton(e, "Trier", m + (contenu(e) + 12) // 2, e.y, T["primaire"], l=(contenu(e) - 12) // 2, contour=True)
        e.y += 64
        e.texte("1 031 véhicules", m, e.y, contenu(e), 16, 600, GRIS["texte"])
        e.y += 36
        grille(e, 4, 1, carte_vehicule, 400, ecart=16, colonnes_tablette=2)
    else:
        largeur_filtres = 280
        facettes(e, m, e.y, largeur_filtres, groupes, T["primaire"], {"Kestrel (412)", "Électrique"})
        x = m + largeur_filtres + 40
        l = contenu(e) - largeur_filtres - 40
        y = e.y
        y += barre_tri(e, x, y, l, "1 031 véhicules", T["primaire"])
        y += puces_filtres(e, x, y, ["Kestrel", "Électrique"], T["primaire"])
        cols, ecart = 3, 24
        lc = (l - (cols - 1) * ecart) // cols
        for i in range(9):
            carte_vehicule(e, x + (i % cols) * (lc + ecart), y + (i // cols) * (400 + ecart), lc, i)
        e.y = y + 3 * 424
    pagination(e, T["primaire"])
    pied(e, T, PIED)


def fiche(e):
    entete(e, T, LIENS)
    fil(e, "Accueil", "Occasion", "Kestrel", "Kestrel Trail 4x4")
    m = marge(e)
    l_galerie = (contenu(e) - 24) // 2 if tablette(e) else contenu(e) if mobile(e) else 760
    e.image("Photo principale", m, e.y, l_galerie, 300 if mobile(e) else 500, img("rrc", "vehicule-4"), rayon=12)
    y_vignettes = e.y + (300 if mobile(e) else 500) + 12
    for k, v in enumerate(["vehicule-4", "interieur", "route", "coucher"]):
        lv = (l_galerie - 36) // 4
        e.image(f"Vignette {k + 1}", m + k * (lv + 12), y_vignettes, lv, 90 if not mobile(e) else 60, img("rrc", v), rayon=8)
    x = m + l_galerie + 24 if tablette(e) else m if mobile(e) else m + 800
    l = contenu(e) - (x - m)
    y = y_vignettes + 100 if mobile(e) and not tablette(e) else e.y
    e.rect("Encart prix", x, y, l, 470, "#FFFFFF", rayon=12, bordure=GRIS["trait"])
    e.texte("Occasion · Garantie 12 mois", x + 24, y + 24, l - 48, 14, 700, GRIS["doux"])
    e.texte("Kestrel Trail 4x4", x + 24, y + 52, l - 48, 30, 800, GRIS["texte"])
    e.texte("2.0 Diesel 150 ch · Boîte automatique", x + 24, y + 96, l - 48, 16, 400, GRIS["doux"])
    e.texte("27 400 €", x + 24, y + 140, l - 48, 38, 800, T["primaire"])
    e.texte("ou 349 €/mois sur 60 mois*", x + 24, y + 192, l - 48, 15, 400, GRIS["doux"])
    bouton(e, "Réserver en ligne (300 €)", x + 24, y + 236, T["accent"], T["primaire"], l - 48)
    bouton(e, "Être rappelé", x + 24, y + 296, T["primaire"], l=l - 48, contour=True)
    e.texte("Disponible à RRC Lyon Est · Retrait sous 7 jours\nReprise de votre véhicule possible", x + 24, y + 372, l - 48, 15, 400,
            GRIS["texte"], interligne=1.6)
    e.y = max(y + 470, y_vignettes + 100) + 24
    titre_section(e, "Caractéristiques", y_marge=32)
    caracteristiques = [("Année", "2022"), ("Kilométrage", "24 500 km"), ("Énergie", "Diesel"), ("Boîte", "Automatique"),
                        ("Puissance", "150 ch"), ("Couleur", "Bleu ciel"), ("Portes", "5"), ("Crit'Air", "2")]

    def caract(e, x, y, l, i):
        e.rect(f"Caractéristique {caracteristiques[i][0]}", x, y, l, 84, GRIS["fond"], rayon=10)
        e.texte(caracteristiques[i][0], x + 16, y + 16, l - 32, 14, 400, GRIS["doux"])
        e.texte(caracteristiques[i][1], x + 16, y + 42, l - 32, 18, 700, GRIS["texte"])
    grille(e, 8, 4, caract, 84, colonnes_mobile=2, ecart=16)
    titre_section(e, "Véhicules similaires")
    grille(e, 4, 4, carte_vehicule, 400, defilement=True)
    pied(e, T, PIED)


def vitrine(e):
    entete(e, T, LIENS)
    m = marge(e)
    hero(e, T, img("rrc", "vehicule-5"), "Norvik Urban SUV 100 % électrique",
         "Jusqu'à 450 km d'autonomie, recharge 10-80 % en 30 min. À partir de 36 750 € ou 329 €/mois*.", "Configurer", "Demander un essai")
    # Sous-navigation de la page
    e.rect("Sous-navigation", 0, e.y, e.largeur, 64, "#FFFFFF", bordure=GRIS["trait"])
    x = m
    for k, ancre in enumerate(["Présentation", "Finitions", "Couleurs", "Équipements", "En stock", "Essai"][:4 if mobile(e) else 6]):
        e.texte(ancre, x, e.y + 21, 160, 15 if mobile(e) else 16, 700, T["primaire"] if k == 0 else GRIS["doux"])
        if k == 0:
            e.rect("Ancre active", x, e.y + 60, len(ancre) * 8 + 8, 4, T["accent"])
        x += len(ancre) * (7 if mobile(e) else 8) + (20 if mobile(e) else 44)
    e.y += 64
    # Chiffres clés
    titre_section(e, "L'essentiel")
    chiffres = [("450 km", "d'autonomie WLTP"), ("30 min", "recharge 10-80 %"), ("218 ch", "puissance"), ("520 L", "de coffre")]

    def chiffre(e, x, y, l, i):
        e.rect(f"Chiffre {chiffres[i][0]}", x, y, l, 120, GRIS["fond"], rayon=10)
        e.texte(chiffres[i][0], x + 20, y + 24, l - 40, 32, 800, T["primaire"])
        e.texte(chiffres[i][1], x + 20, y + 72, l - 40, 15, 400, GRIS["doux"])
    grille(e, 4, 4, chiffre, 120, colonnes_mobile=2, ecart=16)
    # Finitions
    titre_section(e, "Choisissez votre finition")
    finitions = [("Essentiel", "36 750 €", "329 €/mois*", ["Écran 12 pouces", "Aide au stationnement", "Jantes 17 pouces"]),
                 ("Évolution", "39 900 €", "369 €/mois*", ["Caméra 360°", "Sièges chauffants", "Jantes 18 pouces"]),
                 ("Iconic", "44 200 €", "419 €/mois*", ["Toit panoramique", "Son premium", "Conduite semi-autonome"])]

    def finition(e, x, y, l, i):
        nom, prix, loyer, points = finitions[i]
        mise_en_avant = i == 1
        e.rect(f"Finition {nom}", x, y, l, 380, "#FFFFFF", rayon=12, bordure=T["primaire"] if mise_en_avant else GRIS["trait"])
        if mise_en_avant:
            e.instance("Badge/Succès", x + 24, y - 12, nom="Badge recommandée", libelle="La plus choisie")
        e.texte(nom, x + 24, y + 32, l - 48, 24, 800, GRIS["texte"])
        e.texte(f"À partir de {prix}", x + 24, y + 74, l - 48, 20, 700, T["primaire"])
        e.texte(f"ou {loyer}", x + 24, y + 104, l - 48, 15, 400, GRIS["doux"])
        e.texte("\n".join(f"✓  {p}" for p in points), x + 24, y + 148, l - 48, 16, 400, GRIS["texte"], interligne=1.9)
        bouton(e, "Configurer", x + 24, y + 300, T["primaire"], l=l - 48, contour=not mise_en_avant)
    e.y += 14
    grille(e, 3, 3, finition, 380, ecart=24 if not mobile(e) else 32)
    # Couleurs
    titre_section(e, "Couleurs")
    l_visuel = contenu(e) if mobile(e) else 760
    e.image("Visuel couleur", m, e.y, l_visuel, 240 if mobile(e) else 420, img("rrc", "vehicule-5"), rayon=12)
    x = m if mobile(e) else m + 820
    y = e.y + (264 if mobile(e) else 40)
    e.texte("Noir Onyx · métallisé", x, y, 340, 20, 700, GRIS["texte"])
    e.texte("+ 750 €", x, y + 32, 340, 16, 400, GRIS["doux"])
    for k, c in enumerate(["#15171C", "#E9EAEC", "#7C8590", "#1F4E8C", "#9C2B2B"]):
        e.rect(f"Pastille {c}", x + k * 56, y + 76, 44, 44, c, rayon=22, bordure=T["accent"] if k == 0 else GRIS["trait"])
    e.y += 400 if mobile(e) else 420
    # Équipements
    titre_section(e, "Pensé pour le quotidien")
    equipements = [("interieur", "Un habitacle connecté", "Écran 12 pouces, navigation avec planification des recharges."),
                   ("route", "Serein sur la route", "Régulateur adaptatif et maintien dans la voie de série dès Évolution."),
                   ("coucher", "Recharge simplifiée", "Carte de recharge offerte et wallbox posée par nos partenaires.")]

    def equipement(e, x, y, l, i):
        image, titre, texte = equipements[i]
        e.image(f"Visuel {titre}", x, y, l, 200, img("rrc", image), rayon=10)
        e.texte(titre, x, y + 220, l, 20, 700, GRIS["texte"])
        e.texte(texte, x, y + 254, l, 16, 400, GRIS["doux"])
    grille(e, 3, 3, equipement, 310)
    # Stock du modèle
    titre_section(e, "Disponibles près de chez vous", "Tout le stock neuf")
    grille(e, 4, 4, lambda e, x, y, l, i: carte_vehicule(e, x, y, l, i, STOCK_NEUF), 400, defilement=True)
    points_carrousel(e, 4, T["primaire"])
    # Financement
    e.y += 72
    h = 240 if mobile(e) else 180
    e.rect("Bandeau financement", 0, e.y, e.largeur, h, T["primaire"])
    e.texte("LOA dès 329 €/mois*", m, e.y + 40, 600, 30, 800, "#FFFFFF")
    e.texte("Premier loyer de 3 000 €, 37 mois, 30 000 km. Entretien inclus.", m, e.y + 86, contenu(e) if mobile(e) else 640, 17, 400, "#FFFFFF")
    bouton(e, "Simuler mon financement", m if mobile(e) else e.largeur - m - 280, e.y + (160 if mobile(e) else 66), T["accent"], T["primaire"],
           l=contenu(e) if mobile(e) else 280)
    e.y += h
    # Demande d'essai
    titre_section(e, "Essayez-le près de chez vous")
    if mobile(e):
        for lib, val in (("Concession", "RRC Lyon Est"), ("Date souhaitée", "Samedi 24 octobre"), ("E-mail", "")):
            e.y += champ(e, lib, m, e.y, contenu(e), val) + 12
        bouton(e, "Réserver mon essai", m, e.y + 8, T["primaire"], l=contenu(e))
        e.y += 56
    else:
        l = (contenu(e) - 3 * 16 - 240) // 3
        for k, (lib, val) in enumerate((("Concession", "RRC Lyon Est"), ("Date souhaitée", "Samedi 24 octobre"), ("E-mail", ""))):
            champ(e, lib, m + k * (l + 16), e.y, l, val)
        bouton(e, "Réserver mon essai", m + contenu(e) - 240, e.y + 24, T["primaire"], l=240)
        e.y += 72
    e.texte("* Offre de location avec option d'achat, sous réserve d'acceptation. Exemple fictif.", m, e.y + 24, contenu(e), 13, 400,
            GRIS["doux"])
    e.y += 48
    pied(e, T, PIED)


def pages():
    def ecrans(f, mobile_aussi=True):
        liste = [Ecran("Desktop", 1440)] + ([Ecran("Tablette", 768), Ecran("Mobile", 390)] if mobile_aussi else [])
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Vitrine véhicule neuf", ecrans(vitrine)), ("Listing occasion", ecrans(listing)),
            ("Fiche occasion", ecrans(fiche))]
