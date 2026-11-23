"""PHL fast : envoi de colis express en ligne pour particuliers et professionnels (fictif)."""
from bibli import taille
from composants import GRIS, bouton, champ, contenu, entete, fil, grille, img, marge, mobile, newsletter, pied, titre_section
from maquette import Ecran, police

NOM = "PHL fast"
CHARTE = "phl"
BLEU, CITRON, NUIT = "#1A3DB8", "#C6F432", "#0E1F5C"
T = {"nom": "PHL fast", "logo": BLEU, "primaire": BLEU, "accent": CITRON, "sur_accent": NUIT, "pied": NUIT,
     "bandeau": "Livraison express partout en France · Enlèvement à domicile offert dès 3 colis"}
LIENS = ["Envoyer un colis", "Suivre un colis", "Professionnels", "Tarifs", "Aide"]
ACTIONS = ("Mon compte",)
PIED = [("Envoyer", ["Colis express", "Palette et gros volume", "International", "Tarifs"]),
        ("Professionnels", ["Ouvrir un compte pro", "Intégration e-commerce", "Enlèvements réguliers", "Facturation"]),
        ("PHL fast", ["Qui sommes-nous", "Nos agences", "Recrutement", "Contact"])]


def accueil(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    # Hero avec devis intégré
    h = 360 if mobile(e) else 620
    e.image("Visuel hero", 0, e.y, e.largeur, h, img("phl", "camion-route"))
    e.rect("Voile hero", 0, e.y, e.largeur, h, BLEU, opacite=0.6)
    lt = contenu(e) if mobile(e) else 560
    y = e.y + (48 if mobile(e) else 110)
    e.instance("Badge/Succès", m, y, nom="Étiquette hero", libelle="Enlèvement dès demain")
    y += 50
    y += e.texte("Vos colis livrés en express, partout en France", m, y, lt, 32 if mobile(e) else 52, 800, "#FFFFFF", interligne=1.1) + 16
    e.texte("Prix fixé en ligne en 30 secondes, enlèvement chez vous et suivi en temps réel jusqu'à la remise.", m, y, lt,
            16 if mobile(e) else 20, 400, "#FFFFFF")
    if not mobile(e):
        e.texte("✓ Livraison avant 9 h, 12 h ou dans la journée\n✓ Assurance incluse jusqu'à 200 €\n✓ 4,7/5 sur 12 800 avis clients",
                m, y + 96, lt, 17, 600, CITRON, interligne=1.8)
    hf = (412 if mobile(e) else 328) + 105
    if mobile(e):
        xf, lf, yf = m, contenu(e), e.y + h - 24
    else:
        xf, lf, yf = m + contenu(e) - 500, 500, e.y + (h - hf) // 2
    e.rect("Formulaire devis", xf, yf, lf, hf, "#FFFFFF", rayon=12, bordure=GRIS["trait"])
    x, l = xf + 24, lf - 48
    e.texte("Obtenir un prix", x, yf + 24, l, 22, 800, GRIS["texte"])
    yy = yf + 68
    yy += champ(e, "Départ", x, yy, l, "13100 Aix-en-Provence") + 12
    yy += champ(e, "Arrivée", x, yy, l, "69002 Lyon") + 12
    if mobile(e):
        yy += champ(e, "Poids", x, yy, l, "4,5 kg") + 12
        yy += champ(e, "Dimensions (cm)", x, yy, l, "40 × 30 × 20") + 20
    else:
        lp = 140
        champ(e, "Poids", x, yy, lp, "4,5 kg")
        yy += champ(e, "Dimensions (cm)", x + lp + 16, yy, l - lp - 16, "40 × 30 × 20") + 20
    bouton(e, "Obtenir un prix", x, yy, CITRON, NUIT, l)
    e.texte("Sans engagement · Prix TTC affiché avant paiement", x, yy + 60, l, 13, 400, GRIS["doux"], "center")
    e.y = (yf + hf) if mobile(e) else e.y + h
    # Suivi
    e.y += 40 if mobile(e) else 56
    hs = 236 if mobile(e) else 136
    e.rect("Bloc suivi", m, e.y, contenu(e), hs, "#EEF2FF", rayon=12)
    x, y = m + (20 if mobile(e) else 40), e.y + (24 if mobile(e) else 32)
    e.texte("Suivre mon colis", x, y, 360, 24, 800, NUIT)
    e.texte("Numéro à 12 caractères reçu par e-mail ou SMS", x, y + 38, 360 if not mobile(e) else contenu(e) - 40, 15, 400, GRIS["doux"])
    if mobile(e):
        hc = champ(e, "Numéro de suivi", x, y + 80, contenu(e) - 40, "Ex. : PH4827 39015 FR")
        bouton(e, "Suivre", x, y + 80 + hc + 12, BLEU, l=contenu(e) - 40)
    else:
        hc = champ(e, "Numéro de suivi", m + 460, y - 4, 480, "Ex. : PH4827 39015 FR")
        bouton(e, "Suivre", m + 956, y - 4 + hc - 44, BLEU, l=204)
    e.y += hs
    # Services
    titre_section(e, "Un envoi pour chaque besoin")
    services = [("emballage", "Particuliers", "Un cadeau, une vente entre particuliers, un oubli à renvoyer : déposez ou faites enlever.", "Envoyer un colis"),
                ("autoroute", "Professionnels", "Tarifs dégressifs, enlèvements réguliers et facturation mensuelle.", "Ouvrir un compte pro"),
                ("ville", "E-commerçants", "Module pour votre boutique en ligne, étiquettes et retours automatisés.", "Connecter ma boutique")]

    def carte_service(e, x, y, l, i):
        image, titre, texte, lien = services[i]
        e.rect(f"Service {titre}", x, y, l, 360, "#FFFFFF", rayon=12, bordure=GRIS["trait"])
        e.image(f"Visuel {titre}", x, y, l, 200, img("phl", image), rayon=12)
        h = e.texte(titre, x + 24, y + 224, l - 48, 22, 800, GRIS["texte"])
        e.texte(texte, x + 24, y + 234 + h, l - 48, 15, 400, GRIS["doux"])
        ll = e.instance("Lien/Lien", x + 24, y + 312, nom=f"Lien {lien}", libelle=lien)[0]
        e.icone("arrow-right", x + 24 + ll + 6, y + 314, 16, BLEU)
    grille(e, 3, 3, carte_service, 360, ecart=24, colonnes_mobile=1)
    # Options
    titre_section(e, "Options à la carte")
    options = [("Assurance renforcée", "Jusqu'à 2 000 € déclarés", "dès 3,50 €", "shield-check"),
               ("Livraison le samedi", "Remise avant 13 h", "+ 6,90 €", "calendar"),
               ("Remise contre signature", "Preuve de livraison horodatée", "+ 1,50 €", "file-text"),
               ("Enlèvement à domicile", "Créneau de 2 h au choix", "+ 4,90 €", "house"),
               ("Emballage fourni", "Carton apporté par le livreur", "dès 2,90 €", "package"),
               ("Retour prépayé", "Étiquette retour incluse", "+ 3,90 €", "repeat")]

    def option(e, x, y, l, i):
        titre, detail, prix, icone = options[i]
        e.rect(f"Option {titre}", x, y, l, ho, GRIS["fond"], rayon=10)
        e.rect("Pastille pictogramme", x + 20, y + 28, 48, 48, BLEU, rayon=24)
        e.icone(icone, x + 32, y + 40, 24, "#FFFFFF")
        h = e.texte(titre, x + 84, y + 24, l - (104 if mobile(e) else 200), 17, 700, GRIS["texte"])
        e.texte(detail, x + 84, y + 30 + h, l - (104 if mobile(e) else 200), 14, 400, GRIS["doux"])
        xp, yp = (x + 84, y + 88) if mobile(e) else (x + l - 20 - taille("Badge/Info", libelle=prix)[0], y + 40)
        e.instance("Badge/Info", xp, yp, nom="Prix option", libelle=prix)
    ho = 140 if mobile(e) else 104
    grille(e, 6, 2, option, ho, colonnes_mobile=1, ecart=16)
    # Actualités
    titre_section(e, "Actualités", "Toutes les actualités")
    articles = [("camion-montagne", "Réseau · 12 septembre", "Trois nouvelles agences ouvrent dans le Grand Ouest"),
                ("boites-lettres", "Conseil · 4 min", "Bien emballer un objet fragile en cinq étapes"),
                ("boite-murale", "Service · 2 octobre", "Le dépôt en boîte à colis arrive dans 400 communes")]

    def carte_article(e, x, y, l, i, h_img=200):
        image, meta, titre = articles[i]
        e.image(f"Visuel {titre}", x, y, l, h_img, img("phl", image), rayon=10)
        h = e.texte(meta, x, y + h_img + 16, l, 14, 600, BLEU)
        e.texte(titre, x, y + h_img + 26 + h, l, 20, 700, GRIS["texte"])
    grille(e, 3, 3, carte_article, 300, une=200)
    newsletter(e, T, "Les bons plans PHL fast", "Codes promo et nouveautés, une fois par mois.")
    pied(e, T, PIED)


def entete_tunnel(e):
    m = marge(e)
    h = 64 if mobile(e) else 80
    e.rect("En-tête tunnel", 0, e.y, e.largeur, h, "#FFFFFF", bordure=GRIS["trait"])
    e.texte(T["nom"], m, e.y + (16 if mobile(e) else 22), 200, 26 if mobile(e) else 30, 800, BLEU)
    if mobile(e):
        e.icone("lock", e.largeur - m - 20, e.y + 22, 20, GRIS["doux"])
    else:
        e.icone("lock", e.largeur - m - round(police(600, 15).getlength("Paiement sécurisé")) - 28, e.y + 30, 20, GRIS["doux"])
        e.texte("Paiement sécurisé", e.largeur - m - 140, e.y + 29, 140, 15, 600, GRIS["doux"], "right")
    e.y += h


def stepper(e, actif):
    m = marge(e)
    etapes = ["Colis", "Offre", "Adresses", "Paiement"]
    e.y += 32
    l = contenu(e) // 4
    e.rect("Ligne stepper", m + l // 2, e.y + 17, l * 3, 2, GRIS["trait"])
    e.rect("Ligne stepper faite", m + l // 2, e.y + 17, l * (actif - 1), 2, BLEU)
    for k, nom in enumerate(etapes, 1):
        cx = m + k * l - l // 2
        fond = BLEU if k < actif else CITRON if k == actif else "#FFFFFF"
        e.rect(f"Étape {k}", cx - 18, e.y, 36, 36, fond, rayon=18, bordure=None if k <= actif else GRIS["trait"])
        e.texte("✓" if k < actif else str(k), cx - 18, e.y + 8, 36, 16, 800,
                "#FFFFFF" if k < actif else NUIT if k == actif else GRIS["doux"], "center")
        e.texte(nom if mobile(e) else f"{k}. {nom}", cx - l // 2, e.y + 46, l, 14 if mobile(e) else 15, 700 if k == actif else 400,
                GRIS["texte"] if k <= actif else GRIS["doux"], "center")
    e.y += 104


def fin_tunnel(e, retour, l):
    """Lien de retour, bouton Continuer aligné à droite sur la largeur l (pleine largeur en mobile), pied de tunnel."""
    m = marge(e)
    if mobile(e):
        bouton(e, "Continuer", m, e.y, CITRON, NUIT, contenu(e))
        lr = taille("Lien/Lien", libelle=retour)[0]
        e.instance("Lien/Lien", m + (contenu(e) - lr) // 2, e.y + 68, nom="Lien retour", libelle=retour)
        e.y += 92
    else:
        e.instance("Lien/Lien", m, e.y + 12, nom="Lien retour", libelle=retour)
        bouton(e, "Continuer", m + l - 240, e.y, CITRON, NUIT, 240)
        e.y += 48
    e.y += 56
    e.rect("Pied tunnel", 0, e.y, e.largeur, 72, NUIT)
    e.texte("Besoin d'aide ? 04 00 00 00 00 · du lundi au samedi, 8 h à 19 h", m, e.y + (18 if mobile(e) else 26), contenu(e), 15, 400,
            "#FFFFFF", "center" if mobile(e) else "left")
    e.y += 72


def tunnel(e):
    m = marge(e)
    entete_tunnel(e)
    stepper(e, 2)
    e.texte("Choisissez votre offre", m, e.y, contenu(e), 28 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 48 if mobile(e) else 60
    e.texte("Livraison en France métropolitaine, enlèvement demain mardi 14 octobre entre 9 h et 18 h.", m, e.y, contenu(e) if mobile(e) else 760,
            16, 400, GRIS["doux"])
    e.y += 64 if mobile(e) else 48
    offres = [("Express 9h", "Livré demain avant 9 h", "34,90 €", ["Remise contre signature", "Assurance 500 € incluse", "Notification SMS et e-mail"]),
              ("Express 12h", "Livré demain avant 12 h", "22,50 €", ["Assurance 200 € incluse", "Point relais si absent", "Notification SMS et e-mail"]),
              ("Express journée", "Livré demain avant 18 h", "14,90 €", ["Assurance 200 € incluse", "Point relais si absent", "Notification e-mail"])]
    lo = contenu(e) if mobile(e) else 800
    ho = 304
    y0 = e.y
    if mobile(e):
        positions = [(m, y0 + k * (ho + 32), lo) for k in range(3)]
        bas_offres = y0 + 3 * (ho + 32) - 32
    else:
        lc = (lo - 2 * 16) // 3
        positions = [(m + k * (lc + 16), y0, lc) for k in range(3)]
        bas_offres = y0 + ho
    for k, ((nom, delai, prix, avantages), (x, y, l)) in enumerate(zip(offres, positions)):
        choisi = k == 1
        e.rect(f"Offre {nom}", x, y, l, ho, "#F5F8FF" if choisi else "#FFFFFF", rayon=12, bordure=BLEU if choisi else GRIS["trait"])
        if choisi:
            e.instance("Badge/Succès", x + 20, y - 12, nom="Badge recommandé", libelle="Le plus choisi")
        e.instance("Radio/Sélectionné" if choisi else "Radio/Non sélectionné", x + l - 46, y + 14, nom=f"Radio {nom}", libelle="")
        e.texte(nom, x + 20, y + 26, l - 80, 22, 800, NUIT)
        e.texte(delai, x + 20, y + 60, l - 40, 15, 600, BLEU)
        e.texte(prix, x + 20, y + 96, l - 40, 34, 800, GRIS["texte"])
        e.texte("TTC", x + 20, y + 140, l - 40, 13, 400, GRIS["doux"])
        e.rect("Séparateur offre", x + 20, y + 172, l - 40, 1, GRIS["trait"])
        e.texte("\n".join("✓  " + a for a in avantages), x + 20, y + 190, l - 40, 14, 400, GRIS["texte"], interligne=2)
    # Récapitulatif
    xr = m if mobile(e) else m + 840
    lr = contenu(e) if mobile(e) else contenu(e) - 840
    yr = bas_offres + 32 if mobile(e) else y0 - 14
    hr = 384
    e.rect("Récapitulatif envoi", xr, yr, lr, hr, GRIS["fond"], rayon=12)
    e.texte("Votre envoi", xr + 24, yr + 24, lr - 48, 20, 800, GRIS["texte"])
    e.instance("Lien/Lien", xr + lr - 24 - taille("Lien/Lien", libelle="Modifier", taille=14)[0], yr + 28, nom="Modifier l'envoi",
               libelle="Modifier", taille=14)
    lignes = [("Départ", "13100 Aix-en-Provence"), ("Arrivée", "69002 Lyon"), ("Colis", "1 colis · 4,5 kg"),
              ("Dimensions", "40 × 30 × 20 cm"), ("Enlèvement", "Mardi 14 octobre"), ("Offre", "Express 12h")]
    yl = yr + 72
    for lib, val in lignes:
        e.texte(lib, xr + 24, yl, 120, 15, 400, GRIS["doux"])
        e.texte(val, xr + 140, yl, lr - 164, 15, 700, GRIS["texte"], "right")
        yl += 34
    e.rect("Séparateur total", xr + 24, yl + 4, lr - 48, 1, GRIS["trait"])
    e.texte("Total TTC", xr + 24, yl + 22, 140, 20, 800, GRIS["texte"])
    e.texte("22,50 €", xr + lr - 184, yl + 18, 160, 26, 800, BLEU, "right")
    e.texte("Options ajoutées à l'étape suivante", xr + 24, yl + 62, lr - 48, 13, 400, GRIS["doux"])
    e.y = max(bas_offres, yr + hr) + 40
    fin_tunnel(e, "‹  Retour au colis", lo)


POINTS = [("PHL Point Aix Centre", "Consigne 24h/24", "8 cours Sextius, 13100 Aix-en-Provence", "350 m", "Ouvert 24h/24", True),
          ("Tabac-presse Le Mirabeau", "Commerçant", "41 cours Mirabeau, 13100 Aix-en-Provence", "600 m", "Ouvert jusqu'à 19 h 30", True),
          ("Agence PHL fast Aix", "Agence", "15 avenue des Belges, 13100 Aix-en-Provence", "900 m", "Ouvert jusqu'à 18 h", True),
          ("Épicerie du Pigonnet", "Commerçant", "112 avenue du Pigonnet, 13090 Aix-en-Provence", "1,8 km", "Fermé, ouvre à 14 h", False),
          ("PHL Point Jas de Bouffan", "Consigne 24h/24", "Centre commercial, 13090 Aix-en-Provence", "2,6 km", "Ouvert 24h/24", True),
          ("Librairie des Milles", "Commerçant", "3 place de l'Église, 13290 Les Milles", "5,1 km", "Ouvert jusqu'à 19 h", True)]


def carte_point(e, x, y, l, i, choisi):
    nom, type_, adresse, distance, horaire, ouvert = POINTS[i]
    cadre = fond(e, f"Point {nom}", x, y, l, "#F5F8FF" if choisi else "#FFFFFF", rayon=12, bordure=BLEU if choisi else GRIS["trait"])
    e.instance("Radio/Sélectionné" if choisi else "Radio/Non sélectionné", x + 12, y + 8, nom=f"Radio {nom}", libelle="")
    yt = y + 18 + e.texte(f"{i + 1}. {nom}", x + 52, y + 18, l - 52 - 92, 17, 700, NUIT) + 4
    e.texte(distance, x + l - 92, y + 20, 72, 15, 600, GRIS["doux"], "right")
    yt += e.texte(adresse, x + 52, yt, l - 72, 14, 400, GRIS["doux"]) + 12
    lb, hb = e.instance("Badge/Info" if type_ == "Consigne 24h/24" else "Badge/Neutre", x + 52, yt, nom=f"Type {nom}", libelle=type_)
    xb, yb = (x + 52, yt + hb + 8) if mobile(e) else (x + 52 + lb + 8, yt)
    e.instance("Badge/Succès" if ouvert else "Badge/Erreur", xb, yb, nom=f"Horaire {nom}", libelle=horaire)
    cadre["h"] = yb + hb + 20 - y
    return cadre["h"]


def fond(e, nom, x, y, l, couleur, **kw):
    """Rectangle posé avant son contenu, hauteur fixée après coup."""
    e.rect(nom, x, y, l, 0, couleur, **kw)
    return e.elements[-1]


def plan(e, x, y, l, h):
    """Carte schématique : fond, voies et repères numérotés des points de dépôt."""
    e.rect("Carte", x, y, l, h, "#E8EEF5", rayon=12)
    for k, (vx, vy, vl, vh) in enumerate([(0, 0.35, 1, 0.02), (0, 0.7, 1, 0.015), (0.3, 0, 0.015, 1), (0.68, 0, 0.02, 1)]):
        e.rect(f"Voie {k + 1}", x + round(vx * l), y + round(vy * h), round(vl * l), round(vh * h), "#FFFFFF")
    e.rect("Parc", x + round(0.75 * l), y + round(0.08 * h), round(0.18 * l), round(0.2 * h), "#D3E8D0", rayon=8)
    for k, (px, py) in enumerate([(0.42, 0.42), (0.55, 0.3), (0.2, 0.55), (0.62, 0.8), (0.12, 0.2), (0.85, 0.62)]):
        cx, cy = x + round(px * l), y + round(py * h)
        e.rect(f"Repère {k + 1}", cx - 16, cy - 16, 32, 32, CITRON if k == 0 else BLEU, rayon=16, bordure="#FFFFFF")
        e.texte(str(k + 1), cx - 16, cy - 9, 32, 14, 800, NUIT if k == 0 else "#FFFFFF", "center")
    e.instance("Bouton icône/Contour", x + l - 60, y + h - 108, nom="Zoom avant", nom_icone="plus")
    e.instance("Bouton icône/Contour", x + l - 60, y + h - 60, nom="Zoom arrière", nom_icone="minus")


def depot(e):
    m = marge(e)
    entete_tunnel(e)
    stepper(e, 3)
    e.y += e.texte("Où déposez-vous votre colis\u00a0?", m, e.y, contenu(e), 28 if mobile(e) else 40, 800, GRIS["texte"], interligne=1.15) + 12
    e.y += e.texte("Déposez-le dans l'un de nos 4 200 points en France, ou faites-le enlever chez vous.", m, e.y,
                   contenu(e) if mobile(e) else 760, 16, 400, GRIS["doux"]) + 28
    # Mode de remise
    modes = [("Déposer en point PHL", "Gratuit · dès aujourd'hui", True), ("Enlèvement à domicile", "+ 4,90 € · demain entre 9 h et 18 h", False)]
    lm = contenu(e) if mobile(e) else (contenu(e) - 16) // 2
    for k, (titre, detail, choisi) in enumerate(modes):
        x, y = (m, e.y + k * 96) if mobile(e) else (m + k * (lm + 16), e.y)
        e.rect(f"Mode {titre}", x, y, lm, 80, "#F5F8FF" if choisi else "#FFFFFF", rayon=12, bordure=BLEU if choisi else GRIS["trait"])
        e.instance("Radio/Sélectionné" if choisi else "Radio/Non sélectionné", x + 12, y + 18, nom=f"Radio {titre}", libelle="")
        e.texte(titre, x + 52, y + 16, lm - 72, 18, 700, NUIT)
        e.texte(detail, x + 52, y + 44, lm - 72, 14, 400, GRIS["doux"])
    e.y += (2 * 96 - 16 if mobile(e) else 80) + 40
    # Recherche et filtres
    if mobile(e):
        e.y += champ(e, "Adresse ou code postal", m, e.y, contenu(e), "13100 Aix-en-Provence") + 12
        bouton(e, "Rechercher", m, e.y, BLEU, l=contenu(e), icone="search")
        e.y += 44 + 16
    else:
        hc = champ(e, "Adresse ou code postal", m, e.y, 480, "13100 Aix-en-Provence")
        bouton(e, "Rechercher", m + 496, e.y + hc - 44, BLEU, icone="search")
        bouton(e, "Me localiser", m + 664, e.y + hc - 44, BLEU, contour=True, icone="map-pin")
        e.y += hc + 16
    x = m
    for k, f in enumerate(["Ouvert maintenant", "Ouvert le samedi", "Consigne 24h/24"]):
        lf = e.instance("Case à cocher/Cochée" if k == 0 else "Case à cocher/Non cochée", x if not mobile(e) else m,
                        e.y + (k * 40 if mobile(e) else 0), nom=f"Filtre {f}", libelle=f)[0]
        x += lf + 32
    e.y += (3 * 40 + 4 if mobile(e) else 44) + 16
    e.texte("6 points de dépôt à moins de 6 km", m, e.y, contenu(e), 16, 600, GRIS["texte"])
    e.y += 40
    # Liste et carte
    if mobile(e):
        e.instance("Onglet/Actif", m, e.y, nom="Onglet Liste", libelle="Liste")
        e.instance("Onglet/Inactif", m + 84, e.y, nom="Onglet Carte", libelle="Carte")
        e.rect("Ligne onglets", m, e.y + 43, contenu(e), 1, GRIS["trait"])
        e.y += 60
        for i in range(4):
            e.y += carte_point(e, m, e.y, contenu(e), i, i == 0) + 12
        bouton(e, "Afficher plus de points", m, e.y + 4, BLEU, l=contenu(e), contour=True)
        e.y += 48 + 32
    else:
        ll = 560
        y0 = e.y
        for i in range(6):
            e.y += carte_point(e, m, e.y, ll, i, i == 0) + 12
        bouton(e, "Afficher plus de points", m, e.y + 4, BLEU, l=ll, contour=True)
        e.y += 48
        plan(e, m + ll + 24, y0, contenu(e) - ll - 24, e.y - y0)
        e.y += 40
    # Point choisi et suite
    hr = 168 if mobile(e) else 104
    e.rect("Point choisi", m, e.y, contenu(e), hr, GRIS["fond"], rayon=12)
    e.texte("Point choisi", m + 24, e.y + 20, 300, 14, 600, GRIS["doux"])
    e.texte(f"{POINTS[0][0]} · {POINTS[0][2]}", m + 24, e.y + 44, contenu(e) - 48 if mobile(e) else 760, 17, 700, NUIT)
    e.texte("Déposez votre colis avec le code reçu par e-mail, sous 7 jours.", m + 24, e.y + (100 if mobile(e) else 72),
            contenu(e) - 48, 14, 400, GRIS["doux"])
    e.y += hr + 40
    fin_tunnel(e, "‹  Retour à l'offre", contenu(e))


def suivi(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    fil(e, "Accueil", "Suivre un colis")
    e.texte("Suivre un colis", m, e.y, contenu(e), 28 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 64
    if mobile(e):
        e.y += champ(e, "Numéro de suivi", m, e.y, contenu(e), "PH4827 39015 FR") + 12
        bouton(e, "Actualiser", m, e.y, BLEU, l=contenu(e))
        e.y += 44 + 56
    else:
        hc = champ(e, "Numéro de suivi", m, e.y, 480, "PH4827 39015 FR")
        bouton(e, "Actualiser", m + 496, e.y + hc - 44, BLEU, l=160)
        e.y += hc + 56
    # Statut actuel
    hs = 260 if mobile(e) else 200
    e.rect("Statut actuel", m, e.y, contenu(e), hs, BLEU, rayon=12)
    x, l = m + (20 if mobile(e) else 40), contenu(e) - (40 if mobile(e) else 80)
    e.instance("Badge/Succès", x, e.y + 30, nom="Étiquette statut", libelle="Aujourd'hui")
    hl = e.texte("En cours de livraison", x, e.y + 72, l if mobile(e) else 640, 30 if mobile(e) else 44, 800, "#FFFFFF", interligne=1.1)
    e.texte("Votre colis est dans le véhicule du livreur. Livraison prévue avant 12 h.", x, e.y + 84 + hl, l if mobile(e) else 640,
            16 if mobile(e) else 18, 400, "#E1E7FF")
    if mobile(e):
        e.rect("Barre progression", x, e.y + 196, l, 8, "#3E5CCB", rayon=4)
        e.rect("Barre progression faite", x, e.y + 196, l * 4 // 5, 8, CITRON, rayon=4)
        e.texte("Étape 4 sur 5 · Express 12h", x, e.y + 214, l, 14, 400, "#E1E7FF")
    else:
        e.texte("Express 12h · 1 colis · 4,5 kg", m + contenu(e) - 340, e.y + 34, 300, 15, 600, "#E1E7FF", "right")
        e.rect("Barre progression", m + contenu(e) - 340, e.y + 120, 300, 8, "#3E5CCB", rayon=4)
        e.rect("Barre progression faite", m + contenu(e) - 340, e.y + 120, 240, 8, CITRON, rayon=4)
        e.texte("Étape 4 sur 5", m + contenu(e) - 340, e.y + 140, 300, 14, 400, "#E1E7FF", "right")
    e.y += hs + 56
    # Frise et adresse
    lf = contenu(e) if mobile(e) else 700
    y0 = e.y
    e.texte("Historique", m, e.y, lf, 24, 800, GRIS["texte"])
    e.y += 52
    etapes = [("Mardi 14 oct. · 7 h 42", "En cours de livraison", "Agence PHL fast Lyon Gerland", "actuel"),
              ("Mardi 14 oct. · 5 h 10", "Arrivé à l'agence de livraison", "Lyon Gerland (69)", "fait"),
              ("Lundi 13 oct. · 22 h 35", "En transit", "Plateforme de tri de Saint-Priest (69)", "fait"),
              ("Lundi 13 oct. · 16 h 05", "Colis enlevé", "Aix-en-Provence (13)", "fait"),
              ("—", "Livré", "Remise contre signature", "a_venir")]
    pas = 92
    e.rect("Fil frise", m + 11, e.y + 12, 2, pas * (len(etapes) - 1), GRIS["trait"])
    e.rect("Fil frise fait", m + 11, e.y + 12, 2, pas * (len(etapes) - 2), BLEU)
    for date, statut, lieu, etat in etapes:
        fond = CITRON if etat == "actuel" else BLEU if etat == "fait" else "#FFFFFF"
        e.rect(f"Point {statut}", m, e.y, 24, 24, fond, rayon=12, bordure=BLEU if etat == "actuel" else GRIS["trait"] if etat == "a_venir" else None)
        h = e.texte(statut, m + 44, e.y, lf - 44, 18, 800 if etat == "actuel" else 700, GRIS["texte"] if etat != "a_venir" else GRIS["doux"])
        e.texte(f"{date} · {lieu}" if date != "—" else lieu, m + 44, e.y + h + 6, lf - 44, 14, 400, GRIS["doux"])
        e.y += pas
    e.y -= pas - 40
    xa = m if mobile(e) else m + 760
    la = contenu(e) if mobile(e) else contenu(e) - 760
    ya = e.y + 64 if mobile(e) else y0
    ha = 412
    e.rect("Encart livraison", xa, ya, la, ha, "#FFFFFF", rayon=12, bordure=GRIS["trait"])
    e.texte("Adresse de livraison", xa + 24, ya + 24, la - 48, 20, 800, GRIS["texte"])
    e.texte("M. J*** D*****\n12 rue des T****** \n69002 Lyon", xa + 24, ya + 64, la - 48, 16, 400, GRIS["texte"], interligne=1.6)
    e.texte("Adresse masquée pour protéger le destinataire.", xa + 24, ya + 150, la - 48, 13, 400, GRIS["doux"])
    e.rect("Séparateur adresse", xa + 24, ya + 188, la - 48, 1, GRIS["trait"])
    e.texte("Ne ratez pas votre livreur", xa + 24, ya + 208, la - 48, 17, 700, GRIS["texte"])
    e.texte("Créneau d'une heure envoyé ce matin, puis alerte 10 minutes avant le passage.", xa + 24, ya + 238, la - 48, 14, 400,
            GRIS["doux"])
    bouton(e, "Recevoir les notifications", xa + 24, ya + 300, CITRON, NUIT, la - 48)
    ll = taille("Lien/Lien", libelle="Modifier la livraison", taille=15)[0]
    e.instance("Lien/Lien", xa + (la - ll - 22) // 2, ya + 368, nom="Modifier la livraison", libelle="Modifier la livraison", taille=15)
    e.icone("arrow-right", xa + (la - ll - 22) // 2 + ll + 6, ya + 369, 16, BLEU)
    e.y = max(e.y, ya + ha) if not mobile(e) else ya + ha
    pied(e, T, PIED)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440), Ecran("Tablette", 768), Ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Envoi étape 2 offre", ecrans(tunnel)),
            ("Envoi étape 3 point de dépôt", ecrans(depot)), ("Suivi de colis", ecrans(suivi))]
