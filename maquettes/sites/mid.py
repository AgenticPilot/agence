"""TID e-shop : plateforme B2B de commande en ligne pour les professionnels du bâtiment (fictif)."""
from composants import (GRIS, bouton, champ, contenu, entete, fil, grille, img, marge, mobile, pagination, pied,
                        points_carrousel, tablette, titre_section)
from bibli import taille
from maquette import Ecran

NOM = "TID e-shop"
CHARTE = "mid"
MINIATURE = ("Accueil connecté", "Desktop")
VERT, SABLE, ANTHRACITE = "#0F6E4F", "#F3E9D2", "#2B2F33"
VERT_CLAIR = "#E1F0E9"
T = {"nom": "TID e-shop", "logo": VERT, "primaire": VERT, "accent": SABLE, "sur_accent": ANTHRACITE, "voile": VERT, "pied": ANTHRACITE,
     "bandeau": "Espace professionnel · Livraison sur chantier dès le lendemain · Franco de port dès 450 € HT"}
LIENS = ["Catalogue", "Commandes   ", "Devis", "Factures"]
ACTIONS = ("Martin D.", "Panier (4)")
PIED = [("Commander", ["Catalogue", "Commande rapide", "Listes d'achat", "Devis"]),
        ("Mon compte", ["Mes commandes", "Mes factures", "Adresses de chantier", "Utilisateurs du compte"]),
        ("Aide", ["Contacter mon commercial", "Livraison et retrait", "Retours", "Conditions générales de vente"])]
PRODUITS = [("perceuse", "TID-EL-18204", "Perceuse-visseuse 18 V, 2 batteries", "À l'unité", "En stock (20)", "204,18 € HT", True),
            ("vis", "TID-QV-55050", "Vis bois tête fraisée 5 × 50 mm", "Boîte de 200", "En stock (340)", "11,40 € HT", True),
            ("tube", "TID-PL-10040", "Tube PVC évacuation Ø 100, 4 m", "À l'unité", "En stock (62)", "9,85 € HT", True),
            ("cles", "TID-OM-30312", "Lot clés à molette et pince-étau", "Lot de 3", "En stock (18)", "38,90 € HT", True),
            ("douilles", "TID-OM-94120", "Coffret douilles 1/4 et 1/2, 94 pièces", "Coffret", "Sur commande, 5 jours", "72,50 € HT", False),
            ("marteau", "TID-OM-60022", "Marteau 600 g et 2 tournevis", "Lot", "En stock (27)", "19,90 € HT", True),
            ("epi", "TID-EP-10003", "Kit EPI chantier : casque, gants, lunettes", "Kit", "En stock (45)", "27,60 € HT", True),
            ("casier", "TID-QV-12000", "Assortiment de vis en casier, 1 200 pièces", "Casier", "Stock faible (3)", "34,20 € HT", True),
            ("outillage", "TID-OM-24010", "Kit outillage de base, 24 pièces", "Coffret", "En stock (11)", "46,80 € HT", True)]
STATUTS = {"En préparation": "Avertissement", "Expédiée": "Info", "Livrée": "Succès", "Facturée": "Neutre"}
COMMANDES = [("CMD-2026-10502", "12/10/2026", "Villa Puyricard", "412,80 €", "En préparation"),
             ("CMD-2026-10482", "09/10/2026", "Chantier Les Restanques", "1 284,50 €", "Expédiée"),
             ("CMD-2026-10391", "02/10/2026", "Atelier Duroc", "642,10 €", "Livrée"),
             ("CMD-2026-10377", "30/09/2026", "Lot 4 plomberie", "2 018,00 €", "Livrée"),
             ("CMD-2026-10260", "18/09/2026", "Stock dépôt", "3 106,40 €", "Facturée")]


def recherche(e):
    m = marge(e)
    h = 72 if mobile(e) else 80
    e.rect("Barre de recherche", 0, e.y, e.largeur, h, GRIS["fond"])
    l = contenu(e) if mobile(e) else 760
    y = e.y + (h - 44) // 2
    e.instance("Champ/Texte sans libellé", m, y, nom="Champ recherche", l=l - 52,
               libelle="Référence, désignation, famille…" if mobile(e) else "Rechercher une référence, une désignation, une famille de produits")
    e.instance("Bouton icône/Primaire", m + l - 44, y, nom="Rechercher", nom_icone="search")
    if not mobile(e):
        e.texte("Commande rapide par référence  →", m + 800, e.y + 30, 400, 16, 700, VERT, "right")
    e.y += h


def statut(e, x, y, s):
    return e.instance(f"Badge/{STATUTS[s]}", x, y, nom=f"Statut {s}", libelle=s)


def quantite(e, x, y, valeur="1", l=48, libelle="Qté"):
    """Bouton moins, champ et bouton plus ; les boutons s'alignent sur la saisie, sous le libellé. Renvoie la largeur."""
    _, h = e.instance("Champ/Texte", x + 52, y, nom="Quantité", libelle=libelle, valeur=valeur, l=l)
    e.instance("Bouton icône/Contour", x, y + h - 44, nom="Diminuer la quantité", nom_icone="minus")
    e.instance("Bouton icône/Contour", x + 60 + l, y + h - 44, nom="Augmenter la quantité", nom_icone="plus")
    return 104 + l


def stock(e, x, y, l, txt, dispo=True):
    couleur = VERT if txt.startswith("En stock") else ("#C77700" if dispo else GRIS["doux"])
    icone = "circle-check" if txt.startswith("En stock") else ("triangle-alert" if dispo else "clock")
    e.icone(icone, x, y + 1, 16, couleur)
    e.texte(txt, x + 22, y, l - 22, 14, 600, couleur)


def carte_produit(e, x, y, l, i):
    image, ref, nom, cond, dispo, prix, en_stock = PRODUITS[i % len(PRODUITS)]
    e.rect(f"Carte {nom}", x, y, l, H_PRODUIT, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
    e.image(f"Photo {nom}", x, y, l, 180, img("mid", image), rayon=10)
    e.texte(f"Réf. {ref}", x + 16, y + 196, l - 32, 13, 600, GRIS["doux"])
    yy = y + 218 + e.texte(nom, x + 16, y + 218, l - 32, 17, 700, GRIS["texte"]) + 6
    e.texte(cond, x + 16, yy, l - 32, 14, 400, GRIS["doux"])
    stock(e, x + 16, yy + 24, l - 32, dispo, en_stock)
    e.texte(prix, x + 16, y + 322, l - 32, 24, 800, VERT)
    lq = quantite(e, x + 16, y + 368)
    bouton(e, "Ajouter", x + 24 + lq, y + 391, VERT, l=l - 40 - lq)


H_PRODUIT = 459


def pied_simple(e):
    m = marge(e)
    h = 96 if mobile(e) else 72
    e.rect("Pied de page", 0, e.y, e.largeur, h, ANTHRACITE)
    e.texte("Mentions légales · Données personnelles · Accessibilité : partiellement conforme · Conditions générales de vente",
            m, e.y + 24, contenu(e), 14, 400, "#B8BCC6")
    e.y += h


# ---------- Pages ----------

def connexion(e):
    m = marge(e)
    h = 64 if mobile(e) else 80
    e.rect("En-tête", 0, 0, e.largeur, h, "#FFFFFF", bordure=GRIS["trait"])
    e.texte(T["nom"], m, 16 if mobile(e) else 22, 260, 26 if mobile(e) else 30, 800, VERT)
    if not mobile(e):
        e.texte("Pas encore client ?  Demander l'ouverture d'un compte  →", e.largeur - m - 520, 30, 520, 16, 700, VERT, "right")
    e.y = h
    if mobile(e):
        e.image("Visuel connexion", 0, e.y, e.largeur, 220, img("mid", "connexion"))
        e.rect("Voile", 0, e.y, e.largeur, 220, VERT, opacite=0.6)
        e.texte("La commande en ligne des pros du bâtiment", m, e.y + 120, contenu(e), 26, 800, "#FFFFFF", interligne=1.15)
        e.y += 220 + 32
        x, l = m, contenu(e)
    else:
        hc = 760
        e.image("Visuel connexion", 0, e.y, 720, hc, img("mid", "connexion"))
        e.rect("Voile", 0, e.y, 720, hc, VERT, opacite=0.62)
        y = e.y + 300
        y += e.texte("La commande en ligne réservée aux professionnels du bâtiment", m, y, 520, 40, 800, "#FFFFFF", interligne=1.15) + 32
        for arg in ("Vos prix nets négociés, sur tout le catalogue", "Le stock en temps réel de nos trois dépôts",
                    "Livraison sur chantier dès le lendemain"):
            e.icone("check", m, y + 1, 20, SABLE)
            e.texte(arg, m + 28, y, 480, 18, 600, "#FFFFFF")
            y += 40
        x, l = 720 + 140, 440
        e.y += 120
    y = e.y
    y += e.texte("Connexion à votre espace", x, y, l, 28 if mobile(e) else 34, 800, GRIS["texte"]) + 12
    y += e.texte("Accès réservé aux clients professionnels titulaires d'un compte TID.", x, y, l, 16, 400, GRIS["doux"]) + 32
    y += champ(e, "Adresse e-mail", x, y, l, "martin.duroc@exemple.fr") + 20
    y += champ(e, "Mot de passe", x, y, l, "••••••••••••") + 8
    e.instance("Case à cocher/Non cochée", x, y, nom="Case rester connecté", libelle="Rester connecté")
    ll, hl = taille("Lien/Lien", libelle="Mot de passe oublié ?")
    e.instance("Lien/Lien", x + l - ll, y + (44 - hl) // 2, nom="Mot de passe oublié", libelle="Mot de passe oublié ?")
    y += 44 + 24
    bouton(e, "Se connecter", x, y, VERT, l=l)
    y += 44 + 32
    e.instance("Séparateur/Horizontal", x, y, l=l)
    y += 24
    y += e.texte("Première connexion ? Activez votre compte avec le code client reçu par courrier.", x, y, l, 15, 400, GRIS["texte"]) + 16
    bouton(e, "Activer mon compte", x, y, VERT, l=l if mobile(e) else 220, contour=True)
    y += 48
    if mobile(e):
        y += 24
        e.texte("Pas encore client ?  Demander l'ouverture d'un compte  →", x, y, l, 15, 700, VERT)
        y += 60
    e.y = y + 40 if mobile(e) else max(y + 60, 80 + 760)
    pied_simple(e)


def accueil(e):
    entete(e, T, LIENS, ACTIONS)
    recherche(e)
    m = marge(e)
    # Bienvenue
    h = 520 if mobile(e) else 240
    e.rect("Bandeau bienvenue", 0, e.y, e.largeur, h, SABLE)
    y = e.y + 40
    y += e.texte("Bonjour Martin", m, y, 600, 32 if mobile(e) else 40, 800, GRIS["texte"]) + 8
    y += e.texte("Établissements Duroc · Compte client 402187", m, y, contenu(e) if mobile(e) else 600, 16 if mobile(e) else 17, 400,
                 GRIS["texte"]) + 28
    if mobile(e):
        bouton(e, "Voir le catalogue", m, y, VERT, l=contenu(e))
        bouton(e, "Contacter mon commercial", m, y + 60, VERT, l=contenu(e), contour=True)
        y += 140
    else:
        x = m + bouton(e, "Voir le catalogue", m, y, VERT) + 12
        bouton(e, "Contacter mon commercial", x, y, VERT, contour=True)
    tuiles = [("Commandes en cours", "3"), ("Encours disponible", "12 400 € HT"), ("Factures à échéance", "2")]
    for k, (lib, val) in enumerate(tuiles):
        if mobile(e):
            ty = y + k * 64
            e.rect(f"Indicateur {lib}", m, ty, contenu(e), 56, "#FFFFFF", rayon=10)
            e.texte(lib, m + 16, ty + 17, 200, 15, 400, GRIS["doux"])
            e.texte(val, m + 160, ty + 13, contenu(e) - 176, 20, 800, VERT, "right")
        else:
            l = 176
            tx = e.largeur - m - 3 * l - 2 * 16 + k * (l + 16)
            e.rect(f"Indicateur {lib}", tx, e.y + 48, l, 144, "#FFFFFF", rayon=10)
            e.texte(lib, tx + 20, e.y + 72, l - 40, 15, 400, GRIS["doux"])
            e.texte(val, tx + 20, e.y + 128, l - 40, 24 if len(val) < 6 else 20, 800, VERT)
    e.y += h
    # Commandes et commercial
    e.y += 56
    lt = contenu(e) if mobile(e) else 800
    e.texte("Mes dernières commandes", m, e.y, lt, 24 if mobile(e) else 28, 800, GRIS["texte"])
    if not mobile(e):
        e.texte("Toutes mes commandes  →", m + lt - 300, e.y + 8, 300, 16, 700, VERT, "right")
    y0 = e.y + 56
    if mobile(e):
        y = y0
        for num, date, ref, montant, s in COMMANDES[:3]:
            e.rect(f"Commande {num}", m, y, lt, 120, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
            e.texte(num, m + 16, y + 16, 200, 16, 700, GRIS["texte"])
            e.texte(date, m + lt - 136, y + 17, 120, 14, 400, GRIS["doux"], "right")
            e.texte(ref, m + 16, y + 44, lt - 32, 15, 400, GRIS["doux"])
            e.texte(f"{montant} HT", m + 16, y + 80, 180, 17, 800, GRIS["texte"])
            statut(e, m + lt - 16 - taille(f"Badge/{STATUTS[s]}", libelle=s)[0], y + 79, s)
            y += 132
        e.texte("Toutes mes commandes  →", m, y + 4, lt, 16, 700, VERT)
        e.y = y + 40
    else:
        cols = [("N° de commande", 180), ("Date", 110), ("Référence chantier", 210), ("Montant HT", 130), ("Statut", 150)]
        e.rect("Tableau commandes", m, y0, lt, 48 + 5 * 64, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
        e.rect("En-tête tableau", m, y0, lt, 48, GRIS["fond"], rayon=10)
        x = m + 20
        for titre, l in cols:
            e.texte(titre, x, y0 + 14, l - 16, 14, 700, GRIS["doux"])
            x += l
        for r, ligne in enumerate(COMMANDES):
            ry = y0 + 48 + r * 64
            if r:
                e.rect(f"Séparateur ligne {r}", m, ry, lt, 1, GRIS["trait"])
            x = m + 20
            for k, (titre, l) in enumerate(cols):
                if k == 4:
                    statut(e, x, ry + 20, ligne[k])
                else:
                    e.texte(ligne[k], x, ry + 21, l - 16, 15, 700 if k in (0, 3) else 400, GRIS["texte"])
                x += l
        e.y = y0 + 48 + 5 * 64
    # Mon commercial
    if mobile(e):
        e.y += 40
        xc, lc, yc = m, contenu(e), e.y
        e.texte("Mon commercial", xc, yc, lc, 24, 800, GRIS["texte"])
        yc += 56
    else:
        xc, lc, yc = m + 824, contenu(e) - 824, y0 - 56
        e.texte("Mon commercial", xc, yc, lc, 28, 800, GRIS["texte"])
        yc = y0
    debut = len(e.elements)
    e.instance("Avatar/Grand", xc + 24, yc + 24, nom="Avatar Sophie Lemoine", initiales="SL")
    e.texte("Sophie Lemoine", xc + 104, yc + 30, lc - 128, 20, 700, GRIS["texte"])
    e.texte("Commerciale, secteur Pays d'Aix", xc + 104, yc + 60, lc - 128, 15, 400, GRIS["doux"])
    e.instance("Séparateur/Horizontal", xc + 24, yc + 112, nom="Séparateur commercial", l=lc - 48)
    y = yc + 136 + e.texte("Prochain passage prévu le jeudi 16 octobre.\nJoignable du lundi au vendredi, de 7 h 30 à 17 h.", xc + 24,
                           yc + 136, lc - 48, 15, 400, GRIS["texte"], interligne=1.6) + 24
    lb = (lc - 48 - 12) // 2
    bouton(e, "Appeler", xc + 24, y, VERT, l=lb)
    bouton(e, "Écrire", xc + 36 + lb, y, VERT, l=lb, contour=True)
    y += 44 + 20
    y += e.texte("Réponse sous 2 heures ouvrées en moyenne.", xc + 24, y, lc - 48, 14, 400, GRIS["doux"]) + 24
    hc = y - yc if mobile(e) else max(y - yc, 368)
    e.rect("Encart commercial", xc, yc, lc, hc, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
    e.elements.insert(debut, e.elements.pop())
    e.y = max(e.y, yc + hc)
    # Vus récemment
    titre_section(e, "Vus récemment", "Tout l'historique")
    grille(e, 4, 4, lambda e, x, y, l, i: carte_produit(e, x, y, l, [0, 6, 2, 7][i]), H_PRODUIT, defilement=True)
    points_carrousel(e, 3, VERT)
    pied(e, T, PIED)


AMBRE, AMBRE_CLAIR = "#F2B33D", "#FDF3DC"
RACCORDS = [("robinet-laiton", "Robinet de puisage laiton 15 × 21", "Hydrolis", "8,40 € HT", "negocie"),
            ("brasure-cuivre", "Manchon cuivre à braser Ø 16", "Cuprel", "0,92 € HT", "negocie"),
            ("raccord-evacuation", "Coude PVC 87° 30, Ø 40", "Aquanor", "1,35 € HT", "negocie"),
            ("tuyauterie-inox", "Raccord à sertir inox Ø 22", "Ferrac", None, "demande"),
            ("vannes", "Vanne d'arrêt quart de tour 1/2", "Ferrac", "14,60 € HT", "rupture"),
            ("tube", "Manchon PVC évacuation Ø 100", "Aquanor", "2,10 € HT", "negocie"),
            ("robinet-puisage", "Robinet de puisage chromé, nez fileté", "Hydrolis", "11,90 € HT", "negocie"),
            ("brasure-cuivre", "Té égal cuivre à braser Ø 14", "Cuprel", "1,48 € HT", "negocie"),
            ("casier", "Assortiment de joints fibre, 150 pièces", "Cuprel", None, "demande")]


def carte_raccord(e, x, y, l, i):
    image, nom, marque, prix, etat = RACCORDS[i % len(RACCORDS)]
    e.rect(f"Carte {nom}", x, y, l, H_RACCORD, "#FFFFFF", rayon=16, bordure=GRIS["trait"])
    e.image(f"Photo {nom}", x, y, l, 200, img("mid", image), rayon=16)
    if etat == "rupture":
        e.rect("Image atténuée", x, y, l, 200, "#FFFFFF", rayon=16, opacite=0.55)
        lb = taille("Badge/Erreur", libelle="Rupture")[0]
        e.instance("Badge/Erreur", x + l - 12 - lb, y + 12, nom="Badge rupture", libelle="Rupture")
    hn = e.texte(nom, x + 16, y + 216, l - 32, 17, 700, GRIS["texte"])
    e.texte(marque, x + 16, y + 220 + hn, l - 32, 14, 400, GRIS["doux"])
    if prix:
        e.texte(prix, x + 16, y + 296, 140, 24, 800, GRIS["texte"])
        lb = taille("Badge/Avertissement", libelle="Prix négocié")[0]
        e.instance("Badge/Avertissement", x + l - 16 - lb, y + 300, nom="Badge prix négocié", libelle="Prix négocié")
    else:
        e.instance("Badge/Neutre", x + 16, y + 300, nom="Badge tarif sur demande", libelle="Tarif sur demande")
    quantite(e, x + 16, y + 340)
    bouton(e, "Ajouter au panier", x + 16, y + 423, "#B8BCC6" if etat == "rupture" else VERT, l=l - 32)


H_RACCORD = 491


def bascule_vue(e, x, y):
    e.instance("Bouton icône/Primaire", x, y, nom="Vue grille", nom_icone="layout-grid")
    e.instance("Bouton icône/Contour", x + 52, y, nom="Vue liste", nom_icone="rows-3")


def catalogue(e):
    entete(e, T, LIENS, ACTIONS)
    recherche(e)
    fil(e, "Accueil", "Plomberie", "Raccords")
    m = marge(e)
    # Catégories sœurs
    x = m
    for c in ["Tubes", "Raccords", "Robinetterie", "Évacuation", "Fixations", "Outillage plombier"]:
        x += e.instance("Onglet/Actif" if c == "Raccords" else "Onglet/Inactif", x, e.y, nom=f"Catégorie {c}", libelle=c)[0]
    e.y += 44 + 28
    # Barre de titre
    e.texte("Raccords", m, e.y, 400, 30 if mobile(e) else 40, 800, GRIS["texte"])
    if mobile(e):
        e.y += 52
        e.y += champ(e, "Rechercher dans le catalogue", m, e.y, contenu(e)) + 16
        bouton(e, "Filtres", m, e.y, VERT, contour=True, icone="funnel")
        bascule_vue(e, m + contenu(e) - 96, e.y)
        e.y += 64
        e.texte("128 produits", m, e.y, contenu(e), 15, 600, GRIS["doux"])
        e.y += 32
        grille(e, 4, 1, carte_raccord, H_RACCORD, ecart=16, colonnes_tablette=2)
    else:
        bascule_vue(e, m + contenu(e) - 96, e.y + 4)
        e.y += 72
        # Colonne de filtres
        lf, y = 280, e.y
        e.texte("Filtres", m, y, lf, 22, 800, GRIS["texte"])
        y += 44
        y += champ(e, "Rechercher dans le catalogue", m, y, lf) + 24
        e.rect("Encart mes produits", m, y, lf, 240, AMBRE_CLAIR, rayon=16, bordure=AMBRE)
        e.instance("Interrupteur/Désactivé", m + 20, y + 12, nom="Interrupteur mes produits", libelle="Mes produits")
        e.texte("Afficher uniquement les produits déjà commandés.", m + 20, y + 60, lf - 40, 14, 400, GRIS["doux"])
        bouton(e, "Voir le catalogue", m + 20, y + 112, VERT, l=lf - 40)
        bouton(e, "Contacter mon commercial", m + 20, y + 172, VERT, l=lf - 40, contour=True)
        y += 240 + 32
        e.texte("Catégories", m, y, lf, 17, 700, GRIS["texte"])
        y += 30
        for c in ["Raccords laiton (42)", "Raccords cuivre (31)", "Raccords PVC (27)", "Raccords à sertir (18)",
                  "Robinets de puisage (6)", "Joints et étanchéité (4)"]:
            e.instance("Case à cocher/Non cochée", m, y, nom=f"Case {c}", libelle=c)
            y += 36
        # Grille
        x, l = m + lf + 24, contenu(e) - lf - 24
        e.texte("128 produits", m + contenu(e) - 340, e.y - 58, 228, 15, 600, GRIS["doux"], "right")
        cols, ecart = 3, 24
        lc = (l - (cols - 1) * ecart) // cols
        for i in range(9):
            carte_raccord(e, x + (i % cols) * (lc + ecart), e.y + (i // cols) * (H_RACCORD + ecart), lc, i)
        e.y = max(e.y + 3 * (H_RACCORD + ecart) - ecart, y)
    pagination(e, VERT)
    pied(e, T, PIED)


def fiche(e):
    entete(e, T, LIENS, ACTIONS)
    recherche(e)
    fil(e, *(("Catalogue", "Électroportatif") if mobile(e) else ("Accueil", "Catalogue", "Électroportatif", "Perceuse-visseuse 18 V")))
    m = marge(e)
    lg = (contenu(e) - 24) // 2 if tablette(e) else contenu(e) if mobile(e) else 640
    hg = 300 if mobile(e) else 560
    e.image("Photo principale", m, e.y, lg, hg, img("mid", "perceuse"), rayon=12)
    hv = 64 if mobile(e) else 100
    for k, v in enumerate(["perceuse", "connexion", "vis", "outillage"]):
        lv = (lg - 36) // 4
        e.image(f"Vignette {k + 1}", m + k * (lv + 12), e.y + hg + 12, lv, hv, img("mid", v), rayon=8)
        if k == 0:
            e.rect("Vignette active", m, e.y + hg + 12, lv, hv, "#FFFFFF", rayon=8, bordure=VERT, opacite=0)
    x = m + lg + 24 if tablette(e) else m if mobile(e) else m + 680
    l = contenu(e) - (x - m)
    y = e.y + hg + hv + 36 if mobile(e) and not tablette(e) else e.y
    y += e.texte("Réf. TID-EL-18204 · Électroportatif", x, y, l, 14, 600, GRIS["doux"]) + 8
    y += e.texte("Perceuse-visseuse 18 V, 2 batteries 4 Ah et chargeur", x, y, l, 26 if mobile(e) else 30, 800, GRIS["texte"]) + 8
    y += e.texte("Mandrin autoserrant 13 mm, deux vitesses, livrée en coffret.", x, y, l, 16, 400, GRIS["doux"]) + 24
    e.texte("Prix public : 249,00 € HT", x, y, l, 15, 400, GRIS["doux"])
    y += 28
    e.texte("204,18 € HT", x, y, 260, 38, 800, VERT)
    e.instance("Badge/Succès", x + 248, y + 14, nom="Badge remise", libelle="Remise 18 %")
    y += 56
    e.texte("soit 245,02 € TTC, prix net de votre compte", x, y, l, 15, 400, GRIS["doux"])
    y += 44
    # Paliers
    e.texte("Prix dégressifs", x, y, l, 17, 700, GRIS["texte"])
    y += 36
    paliers = [("Quantité", "Prix unitaire HT"), ("1 à 4", "204,18 €"), ("5 à 9", "196,00 €"), ("10 et plus", "187,90 €")]
    e.rect("Tableau paliers", x, y, l, 4 * 40, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
    for k, (q, p) in enumerate(paliers):
        ry = y + k * 40
        if k == 0:
            e.rect("En-tête paliers", x, ry, l, 40, GRIS["fond"], rayon=8)
        elif k == 1:
            e.rect("Palier actuel", x + 1, ry, l - 2, 40, VERT_CLAIR)
        e.texte(q, x + 16, ry + 11, l // 2 - 16, 15, 700 if k == 0 else 400, GRIS["doux"] if k == 0 else GRIS["texte"])
        e.texte(p, x + l // 2, ry + 11, l // 2 - 16, 15, 700, GRIS["doux"] if k == 0 else GRIS["texte"], "right")
    y += 160 + 32
    # Stock par dépôt
    e.texte("Stock par dépôt", x, y, l, 17, 700, GRIS["texte"])
    y += 36
    depots = [("Aix-en-Provence, Les Milles", "14 disponibles", "En stock"), ("Marseille, Saint-Henri", "6 disponibles", "En stock"),
              ("Avignon, Courtine", "Retour le 16/10", "Sur commande")]
    for nom, qte, etat in depots:
        if etat == "En stock":
            e.icone("circle-check", x, y + 1, 16, VERT)
        else:
            e.icone("clock", x, y + 1, 16, GRIS["doux"])
        e.texte(nom, x + 22, y, l // 2 + 16, 14, 400, GRIS["texte"])
        e.texte(qte, x + l // 2, y, l // 2, 14, 700, GRIS["texte"], "right")
        y += 30
    e.texte("Livraison sur chantier demain avant 12 h pour toute commande passée avant 16 h.", x, y + 6, l, 14, 400, GRIS["doux"])
    y += 64
    # Quantité et ajout
    lq = quantite(e, x, y, "2", 64, "Quantité")
    bouton(e, "Ajouter au panier", x + lq + 16, y + 23, VERT, l=l - lq - 16)
    y += 67 + 20
    y += e.instance("Lien/Lien", x, y, nom="Ajouter à une liste d'achat", libelle="Ajouter à une liste d'achat")[1]
    e.y = max(y, e.y + hg + hv + 12) + 24
    titre_section(e, "Caractéristiques", y_marge=40)
    caracts = [("Tension", "18 V"), ("Batteries", "2 × 4 Ah"), ("Couple maxi", "60 N·m"), ("Mandrin", "13 mm"),
               ("Vitesses", "2"), ("Poids", "1,7 kg"), ("Garantie", "3 ans"), ("Conditionnement", "À l'unité")]

    def caract(e, x, y, l, i):
        e.rect(f"Caractéristique {caracts[i][0]}", x, y, l, 84, GRIS["fond"], rayon=10)
        e.texte(caracts[i][0], x + 16, y + 16, l - 32, 14, 400, GRIS["doux"])
        e.texte(caracts[i][1], x + 16, y + 42, l - 32, 18, 700, GRIS["texte"])
    grille(e, 8, 4, caract, 84, colonnes_mobile=2, ecart=16)
    titre_section(e, "Souvent commandés avec")
    grille(e, 4, 4, lambda e, x, y, l, i: carte_produit(e, x, y, l, [1, 8, 6, 4][i]), H_PRODUIT, defilement=True)
    pied(e, T, PIED)


def panier(e):
    entete(e, T, LIENS, ACTIONS)
    fil(e, "Accueil", "Panier")
    m = marge(e)
    e.texte("Mon panier", m, e.y, contenu(e), 30 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 48 if mobile(e) else 64
    lignes = [(0, "2", "408,36 €"), (1, "10", "114,00 €"), (2, "12", "118,20 €"), (6, "4", "110,40 €")]
    lt = contenu(e) if mobile(e) else 800
    y = e.y
    if mobile(e):
        for i, q, total in lignes:
            image, ref, nom, cond, dispo, prix, _ = PRODUITS[i]
            e.rect(f"Ligne {nom}", m, y, lt, 196, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
            e.image(f"Photo {nom}", m + 12, y + 12, 80, 80, img("mid", image), rayon=8)
            e.texte(f"Réf. {ref}", m + 108, y + 12, lt - 120, 13, 600, GRIS["doux"])
            e.texte(nom, m + 108, y + 32, lt - 120, 15, 700, GRIS["texte"])
            e.texte(f"{cond} · {prix}", m + 108, y + 74, lt - 120, 14, 400, GRIS["doux"])
            lq = quantite(e, m + 12, y + 108, q)
            e.texte("Supprimer", m + lq + 28, y + 144, 90, 14, 600, GRIS["doux"])
            e.texte(f"{total} HT", m + lt - 172, y + 142, 160, 18, 800, GRIS["texte"], "right")
            y += 208
    else:
        cols = [("Produit", 380), ("Prix unitaire HT", 150), ("Quantité", 160), ("Total HT", 110)]
        e.rect("En-tête lignes", m, y, lt, 48, GRIS["fond"], rayon=10)
        x = m + 20
        for k, (titre, l) in enumerate(cols):
            e.texte(titre, x, y + 14, l - 40, 14, 700, GRIS["doux"], "right" if k == 3 else "left")
            x += l
        y += 48
        for i, q, total in lignes:
            image, ref, nom, cond, dispo, prix, _ = PRODUITS[i]
            e.image(f"Photo {nom}", m + 20, y + 20, 80, 80, img("mid", image), rayon=8)
            e.texte(f"Réf. {ref}", m + 116, y + 22, 260, 13, 600, GRIS["doux"])
            e.texte(nom, m + 116, y + 42, 250, 16, 700, GRIS["texte"])
            e.texte(cond, m + 116, y + 86, 250, 14, 400, GRIS["doux"])
            e.texte(prix, m + 400, y + 46, 130, 16, 400, GRIS["texte"])
            quantite(e, m + 550, y + 26, q)
            e.texte(total, m + 700, y + 59, 80, 17, 800, GRIS["texte"], "right")
            y += 120
            e.rect(f"Séparateur {nom}", m, y, lt, 1, GRIS["trait"])
        y += 24
        e.texte("←  Continuer mes achats", m, y, 300, 16, 700, VERT)
        e.texte("Vider le panier", m + lt - 200, y, 200, 16, 600, GRIS["doux"], "right")
        y += 24
    # Récapitulatif
    xr = m if mobile(e) else m + 840
    lr = contenu(e) if mobile(e) else contenu(e) - 840
    yr = y + 24 if mobile(e) else e.y
    debut = len(e.elements)
    x, l = xr + 24, lr - 48
    ry = yr + 24
    e.texte("Récapitulatif", x, ry, l, 22, 800, GRIS["texte"])
    ry += 52
    ry += champ(e, "Référence de commande client", x, ry, l, "Restanques, lot 2") + 16
    ry += champ(e, "Livraison", x, ry, l, "Chantier Les Restanques, 15/10") + 28
    for lib, val in (("Total HT", "750,96 €"), ("Livraison", "Offerte"), ("TVA 20 %", "150,19 €")):
        e.texte(lib, x, ry, l // 2, 16, 400, GRIS["texte"])
        e.texte(val, x + l // 2, ry, l // 2, 16, 700, GRIS["texte"], "right")
        ry += 32
    e.rect("Séparateur total", x, ry + 4, l, 1, GRIS["trait"])
    ry += 20
    e.texte("Total TTC", x, ry, l // 2, 22, 800, GRIS["texte"])
    e.texte("901,15 €", x + l // 2, ry, l // 2, 22, 800, VERT, "right")
    ry += 52
    bouton(e, "Valider la commande", x, ry, VERT, l=l)
    ry += 64
    ry += e.texte("Paiement à 30 jours fin de mois, selon les conditions de votre compte.", x, ry, l, 14, 400, GRIS["doux"]) + 24
    hr = ry - yr
    e.rect("Récapitulatif", xr, yr, lr, hr, "#FFFFFF", rayon=12, bordure=GRIS["trait"])
    e.elements.insert(debut, e.elements.pop())
    e.y = max(y, yr + hr)
    pied(e, T, PIED)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440), Ecran("Tablette", 768), Ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Connexion", ecrans(connexion)), ("Accueil connecté", ecrans(accueil)), ("Catalogue", ecrans(catalogue)),
            ("Fiche produit", ecrans(fiche)), ("Panier", ecrans(panier))]
