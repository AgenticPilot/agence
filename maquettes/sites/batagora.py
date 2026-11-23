"""Batagora : média éditorial sur les données publiques et la vie locale (fictif)."""
from composants import GRIS, bouton, contenu, entete, fil, grille, img, marge, mobile, pagination, pied, tablette, titre_section
from maquette import Ecran

NOM = "Batagora"
CHARTE = "batagora"
VIOLET, MENTHE, ENCRE, FOND, LILAS, BLANC = "#4B2BD6", "#2EE6A6", "#14112B", "#F7F6FB", "#ECE8FD", "#FFFFFF"
T = {"nom": "batagora", "logo": VIOLET, "primaire": VIOLET, "accent": MENTHE, "sur_accent": ENCRE, "voile": ENCRE, "pied": ENCRE,
     "bandeau": "Média indépendant · Données publiques et vie locale · Sans publicité, financé par ses lecteurs"}
LIENS = ["Territoires", "Budgets publics", "Environnement", "Mobilités", "Logement"]
ACTIONS = ("Rechercher", "S'abonner")
PIED = [("Thèmes", ["Territoires", "Budgets publics", "Environnement", "Logement"]),
        ("Créations", ["Datavisualisations", "Enquêtes", "Cartes interactives", "Jeux de données"]),
        ("Batagora", ["La rédaction", "Notre méthode", "Soutenir le média", "Nous écrire"])]
ARTICLES = [
    ("Cantines scolaires : ce que coûte vraiment un repas dans 120 communes",
     "De 3,10 € à 9,40 € par repas : les budgets votés en conseil municipal révèlent de forts écarts.",
     "Budgets publics", "Léa Fontanier", "11 oct. 2026", "7 min", "budget"),
    ("Pistes cyclables : la carte des tronçons promis et jamais livrés",
     "Sur 640 km annoncés depuis 2020, moins de la moitié est aujourd'hui ouverte aux vélos.",
     "Mobilités", "Samir Belkacem", "10 oct. 2026", "9 min", "quadrillage"),
    ("Îlots de chaleur : les quartiers qui ont gagné 2 °C en dix ans",
     "Relevés satellites à l'appui, les zones les plus minérales se réchauffent deux fois plus vite.",
     "Environnement", "Maëlle Rouxel", "9 oct. 2026", "6 min", "quartier"),
    ("Logements vacants : une ville moyenne sur trois au-dessus de 10 %",
     "Le centre se vide pendant que la périphérie construit : notre analyse de 180 communes.",
     "Logement", "Thibault Garnier", "8 oct. 2026", "8 min", "brume"),
    ("Comment nous avons vérifié 4 800 délibérations municipales",
     "Méthode, outils et limites : les coulisses de notre enquête sur les dépenses communales.",
     "Coulisses", "La rédaction", "7 oct. 2026", "5 min", "redaction"),
    ("Budgets participatifs : qui vote vraiment ?",
     "Âge, quartier, participation : le profil des votants ne ressemble pas à celui des habitants.",
     "Territoires", "Inès Marchetti", "6 oct. 2026", "6 min", "concertation"),
    ("Subventions aux associations : les montants enfin publiés",
     "Trois départements ouvrent leurs données ; nous les avons comparées ligne à ligne.",
     "Budgets publics", "Léa Fontanier", "3 oct. 2026", "7 min", "salle"),
    ("Taxe foncière : la hausse commune par commune",
     "Entre 2022 et 2026, le taux voté a progressé de 11 % en moyenne dans le département.",
     "Budgets publics", "Thibault Garnier", "1 oct. 2026", "4 min", "graphiques"),
    ("Dette des communes : le palmarès qui n'en est pas un",
     "Un chiffre seul ne dit rien : nous rapportons chaque dette aux recettes et aux habitants.",
     "Budgets publics", "Clara Vidal", "29 sept. 2026", "10 min", "courbe")]
UNE = ("Éclairage public : les communes qui éteignent la nuit ont réduit leur facture de 38 %",
       "Nous avons croisé les factures d'énergie de 214 communes avec leurs horaires d'extinction. Le gain est réel, "
       "mais inégal selon la taille des villes.", "Environnement", "Clara Vidal", "13 oct. 2026", "12 min", "une")


def h_carte(e, l=None):
    return 490 if l is not None and l < 300 else 440


def fond(e, nom, x, y, l, couleur, **kw):
    """Rectangle posé avant son contenu, hauteur fixée après coup."""
    e.rect(nom, x, y, l, 0, couleur, **kw)
    return e.elements[-1]


def ecran(nom, largeur):
    return Ecran(nom, largeur, FOND)


def etiquette(e, txt, x, y, ton):
    """Copie du composant Badge ; renvoie sa largeur."""
    return e.instance(f"Badge/{ton}", x, y, nom=f"Étiquette {txt}", libelle=txt)[0]


def carte_article(e, x, y, l, i, liste=ARTICLES, h_img=210):
    titre, chapo, cat, auteur, date, duree, image = liste[i % len(liste)]
    h = h_carte(e, l) + h_img - 210
    e.rect(f"Carte {titre[:30]}", x, y, l, h, BLANC, rayon=12, bordure="#E4E1F0")
    e.image(f"Visuel {titre[:30]}", x, y, l, h_img, img("batagora", image), rayon=12)
    e.texte(cat.upper(), x + 20, y + h_img + 20, l - 40, 12, 700, VIOLET)
    yt = y + h_img + 44
    yt += e.texte(titre, x + 20, yt, l - 40, 20, 700, ENCRE, interligne=1.25) + 8
    e.texte(chapo, x + 20, yt, l - 40, 15, 400, GRIS["doux"], interligne=1.4)
    e.rect("Séparateur", x + 20, y + h - 56, l - 40, 1, "#E4E1F0")
    e.texte(f"Par {auteur} · {date} · {duree}", x + 20, y + h - 40, l - 40, 13, 400, GRIS["doux"])


def lettre(e, titre, texte):
    """Bandeau d'inscription à la lettre."""
    e.y += 72
    m = marge(e)
    bloc = fond(e, "Newsletter", 0, e.y, e.largeur, VIOLET)
    y0 = e.y
    l = contenu(e) if mobile(e) else 600
    y = e.y + 48
    y += e.texte(titre, m, y, l, 24 if mobile(e) else 30, 800, BLANC, interligne=1.15) + 10
    y += e.texte(texte, m, y, l, 16 if mobile(e) else 17, 400, LILAS) + 24
    if mobile(e):
        e.instance("Champ/Texte sans libellé", m, y, nom="Champ e-mail", libelle="Votre adresse e-mail", l=contenu(e))
        bouton(e, "Recevoir la lettre", m, y + 56, MENTHE, ENCRE, l=contenu(e))
        y += 108 + 48
    else:
        e.instance("Champ/Texte sans libellé", e.largeur - m - 540, y0 + 80, nom="Champ e-mail", libelle="Votre adresse e-mail", l=340)
        bouton(e, "Recevoir la lettre", e.largeur - m - 184, y0 + 80, MENTHE, ENCRE, l=184)
        y = max(y + 24, y0 + 208)
    bloc["h"] = y - y0
    e.y = y
    e.fin_newsletter = e.y


def pied_bata(e):
    debut = len(e.elements)
    pied(e, T, PIED)
    if mobile(e):
        cadre, ajout = e.elements[debut], 128
        for el in e.elements[debut + 1:]:
            if el["y"] >= cadre["y"] + cadre["h"] - 72:
                el["y"] += ajout
        cadre["h"] += ajout
        e.y += ajout
        m, y = marge(e), cadre["y"] + 300
        e.texte("Batagora est édité par une association loi 1901, sans actionnaire ni publicité.", m, y, contenu(e), 14, 400,
                "#B8BCC6")
        for k, (reseau, icone) in enumerate((("Mastodon", "message-circle"), ("LinkedIn", "linkedin"), ("Lettre", "mail"), ("Flux", "newspaper"))):
            e.instance("Bouton icône/Contour", m + k * 52, y + 64, nom=f"Réseau {reseau}", nom_icone=icone)


def accueil(e):
    entete(e, T, LIENS, ACTIONS)
    m = marge(e)
    titre, chapo, cat, auteur, date, duree, image = UNE
    e.y += 32 if mobile(e) else 48
    if mobile(e):
        e.image("Visuel à la une", m, e.y, contenu(e), 240, img("batagora", image), rayon=12)
        x, l, y = m, contenu(e), e.y + 264
    else:
        e.image("Visuel à la une", m, e.y, 760, 480, img("batagora", image), rayon=12)
        x, l, y = m + 800, contenu(e) - 800, e.y + 8
    lx = etiquette(e, "À LA UNE", x, y, "Succès")
    e.texte(cat.upper() + " · ENQUÊTE", x + lx + 12, y + 4, l - lx - 12, 12, 700, VIOLET)
    y += 44
    y += e.texte(titre, x, y, l, 26 if mobile(e) else 34, 800, ENCRE, interligne=1.15) + 16
    y += e.texte(chapo, x, y, l, 16 if mobile(e) else 18, 400, GRIS["doux"], interligne=1.45) + 16
    y += e.texte(f"Par {auteur} · {date} · {duree} de lecture", x, y, l, 14, 600, ENCRE) + 24
    bouton(e, "Lire l'enquête", x, y, VIOLET, l=contenu(e) if mobile(e) else 180)
    y += 48
    e.y = y if mobile(e) else max(y, e.y + 480)
    # Derniers articles
    titre_section(e, "Les derniers articles", "Tous les articles")
    grille(e, 3 if mobile(e) else 6, 3, carte_article, h_carte(e), ecart=16 if mobile(e) else 24, une=210)
    # Créations originales
    e.y += 80
    bloc = fond(e, "Bloc créations originales", 0, e.y, e.largeur, ENCRE)
    y0 = e.y
    y = e.y + (48 if mobile(e) else 72)
    y += e.texte("CRÉATIONS ORIGINALES", m, y, contenu(e), 14, 700, MENTHE) + 12
    y += e.texte("Nos datavisualisations et enquêtes au long cours", m, y, contenu(e) if mobile(e) else 760,
                 26 if mobile(e) else 36, 800, BLANC, interligne=1.15) + 32
    chiffres = [("4 800", "délibérations municipales analysées"), ("312", "communes couvertes par nos données"),
                ("57", "jeux de données publiés en accès libre"), ("1,2 M", "lecteurs uniques en 2025")]
    cols = 2 if mobile(e) else 4
    lc = contenu(e) // cols
    for k, (n, lib) in enumerate(chiffres):
        cx, cy = m + (k % cols) * lc, y + (k // cols) * 116
        e.rect(f"Trait chiffre {n}", cx, cy, 32, 4, MENTHE)
        e.texte(n, cx, cy + 16, lc - 16, 32 if mobile(e) else 44, 800, BLANC)
        e.texte(lib, cx, cy + (60 if mobile(e) else 72), lc - 24, 14 if mobile(e) else 16, 400, "#B9B4D9")
    y += ((len(chiffres) + cols - 1) // cols) * 116 + 32
    creations = [("Datavisualisation", "La dette des communes, année par année depuis 2010", "1 140 €", "de dette par habitant en moyenne",
                  "courbe"),
                 ("Enquête", "Marchés publics : à qui profitent les contrats de voirie ?", "62 %", "des montants captés par 3 entreprises",
                  "ecran"),
                 ("Carte interactive", "Votre commune est-elle un désert médical ?", "1 sur 5", "communes sans généraliste à 15 min",
                  "reseau")]
    hc = 470 if mobile(e) else 430

    def carte_creation(e, x, y, l, i):
        type_, titre, n, lib, image = creations[i]
        e.rect(f"Création {titre[:30]}", x, y, l, hc, "#221D45", rayon=12)
        e.image(f"Visuel {titre[:30]}", x, y, l, 200, img("batagora", image), rayon=12)
        etiquette(e, type_.upper(), x + 16, y + 16, "Neutre")
        e.texte(titre, x + 24, y + 224, l - 48, 21, 700, BLANC, interligne=1.25)
        e.rect("Chiffre clé", x + 24, y + hc - 140, l - 48, 116, "#2E2860", rayon=10)
        e.texte(n, x + 44, y + hc - 124, l - 88, 36, 800, MENTHE)
        e.texte(lib, x + 44, y + hc - 74, l - 88, 15, 400, "#D9D5F2")
    e.y = y
    grille(e, 3, 3, carte_creation, hc, defilement=True)
    y = e.y + 40
    bouton(e, "Toutes nos créations", m, y, MENTHE, ENCRE, l=contenu(e) if mobile(e) else None)
    y += 48 + (48 if mobile(e) else 72)
    bloc["h"] = y - y0
    e.y = y
    # Thèmes
    titre_section(e, "Explorer par thème")
    themes = [("Budgets publics", "128 articles"), ("Environnement", "94 articles"), ("Mobilités", "71 articles"),
              ("Logement", "66 articles"), ("Territoires", "152 articles"), ("Santé et social", "48 articles")]

    def tuile(e, x, y, l, i):
        e.rect(f"Thème {themes[i][0]}", x, y, l, 120, LILAS, rayon=12)
        e.rect("Pastille", x + 20, y + 20, 32, 6, VIOLET if i % 2 == 0 else MENTHE, rayon=3)
        e.texte(themes[i][0], x + 20, y + 42, l - 40, 18 if mobile(e) else 22, 800, ENCRE)
        e.texte(themes[i][1] + "  →", x + 20, y + 80, l - 40, 14, 600, VIOLET)
    grille(e, 6, 3, tuile, 120, colonnes_mobile=2, ecart=16)
    lettre(e, "La lettre du vendredi", "Les chiffres de la semaine sur votre territoire, expliqués en cinq minutes.")
    pied_bata(e)


def categorie(e):
    entete(e, T, LIENS, ACTIONS)
    m = marge(e)
    bloc = fond(e, "Bandeau thème", 0, e.y, e.largeur, LILAS)
    y0 = e.y
    fil(e, "Accueil", "Thèmes", "Budgets publics")
    e.texte("THÈME", m, e.y, 200, 13, 700, VIOLET)
    e.y += 28
    e.y += e.texte("Budgets publics", m, e.y, contenu(e), 34 if mobile(e) else 48, 800, ENCRE, interligne=1.1) + 16
    e.y += e.texte("Où va l'argent de votre commune, de votre département, de votre région ? Nos enquêtes partent des documents "
                   "budgétaires officiels et les rendent lisibles.", m, e.y, contenu(e) if mobile(e) else 760, 16 if mobile(e) else 19,
                   400, GRIS["doux"], interligne=1.45) + 16
    e.y += e.texte("128 articles · 14 jeux de données" + ("" if mobile(e) else " · mis à jour le 12 oct. 2026"), m, e.y, contenu(e), 14, 600, ENCRE) + 40
    bloc["h"] = e.y - y0
    # Filtres par sujet
    e.y += 32
    e.texte("Affiner par sujet", m, e.y, 300, 15, 700, ENCRE)
    e.y += 32
    sujets = ["Tous", "Communes", "Intercommunalités", "Départements", "Fiscalité locale", "Subventions", "Dette"]
    e.rect("Filet onglets", 0 if mobile(e) else m, e.y + 43, e.largeur if mobile(e) else contenu(e) - 368, 1, "#CFC8F5")
    x = m
    for k, s in enumerate(sujets):
        x += e.instance("Onglet/Actif" if k == 0 else "Onglet/Inactif", x, e.y, nom=f"Sujet {s}", libelle=s)[0]
    if not mobile(e):
        for k, (lib, val) in enumerate((("Format", "Tous"), ("Trier par", "Plus récents"))):
            e.instance("Champ/Liste déroulante", e.largeur - m - 344 + k * 184, e.y + 44 - 67, nom=f"Sélecteur {lib}", libelle=lib, valeur=val,
                       l=160, liste=True)
    e.y += 44 + 24
    e.texte("128 articles · page 1 sur 15", m, e.y, contenu(e), 14, 400, GRIS["doux"])
    e.y += 40
    selection = [a for a in ARTICLES if a[2] == "Budgets publics"] + [a for a in ARTICLES if a[2] != "Budgets publics"]
    grille(e, 6 if tablette(e) else 5 if mobile(e) else 9, 3, lambda e, x, y, l, i: carte_article(e, x, y, l, i, selection), h_carte(e),
           ecart=16 if mobile(e) else 24)
    pagination(e, VIOLET, 5)
    pied_bata(e)


def article(e):
    entete(e, T, LIENS, ACTIONS)
    m = marge(e)
    titre, chapo, cat, auteur, date, duree, image = UNE
    fil(e, "Accueil", cat, "Éclairage public")
    x = m if mobile(e) else 360
    l = contenu(e) if mobile(e) else 720
    e.y += 16
    lx = etiquette(e, cat.upper(), x, e.y, "Info")
    etiquette(e, "ENQUÊTE", x + lx + 8, e.y, "Succès")
    e.y += 48
    e.y += e.texte(titre, x, e.y, l, 30 if mobile(e) else 46, 800, ENCRE, interligne=1.12) + 20
    e.y += e.texte(chapo, x, e.y, l, 18 if mobile(e) else 22, 400, GRIS["doux"], interligne=1.45) + 28
    e.instance("Avatar/Moyen", x, e.y + 2, nom="Avatar auteur", initiales="CV")
    e.texte(f"Par {auteur}", x + 64, e.y + 2, 400, 16, 700, ENCRE)
    e.texte(f"Publié le 13 octobre 2026 · {duree} de lecture", x + 64, e.y + 26, l - 64, 14, 400, GRIS["doux"])
    if not mobile(e):
        for k, (reseau, icone) in enumerate((("Partager", "share-2"), ("LinkedIn", "linkedin"), ("E-mail", "mail"))):
            e.instance("Bouton icône/Contour", x + l - 44 - k * 52, e.y + 2, nom=f"Partage {reseau}", nom_icone=icone)
    e.y += 48 + 32
    if mobile(e):
        e.image("Visuel article", 0, e.y, e.largeur, 240, img("batagora", image))
        e.y += 252
    else:
        e.image("Visuel article", m, e.y, contenu(e), 560, img("batagora", image), rayon=12)
        e.y += 572
    e.y += e.texte("Vue aérienne nocturne d'une agglomération. Photo : Batagora, licence libre.", x if mobile(e) else m, e.y, l, 13,
                   400, GRIS["doux"]) + 40
    # Corps
    x = m if mobile(e) else 360
    l = contenu(e) if mobile(e) else 720
    corps = 17 if mobile(e) else 19

    def para(txt):
        e.y += e.texte(txt, x, e.y, l, corps, 400, ENCRE, interligne=1.65) + 24

    def inter(txt):
        e.y += 16
        e.y += e.texte(txt, x, e.y, l, 22 if mobile(e) else 28, 800, ENCRE, interligne=1.2) + 16

    para("À 23 heures, la plupart des lampadaires de la commune s'éteignent. Le maire, élu en 2020, avait fait de l'extinction "
         "nocturne une promesse de campagne. Cinq ans plus tard, la facture d'électricité de l'éclairage public a fondu de 41 %.")
    para("Ce cas n'est pas isolé. Nous avons rassemblé les factures d'énergie publiées par 214 communes de la région et les avons "
         "croisées avec les arrêtés municipaux fixant les horaires d'extinction.")
    inter("Un gain net, mais très variable")
    para("En moyenne, les communes qui coupent l'éclairage une partie de la nuit dépensent nettement moins que celles qui le "
         "laissent allumé. L'écart dépend surtout de la durée de coupure et de l'état du parc de lampadaires.")
    # Encadré chiffre clé
    e.y += 8
    bloc = fond(e, "Encadré chiffre clé", x, e.y, l, LILAS, rayon=12)
    y0 = e.y
    e.rect("Liseré menthe", x, e.y, 8, 0, MENTHE, rayon=4)
    lisere = e.elements[-1]
    y = e.y + 32
    e.texte("LE CHIFFRE CLÉ", x + 40, y, l - 80, 13, 700, VIOLET)
    y += 28
    y += e.texte("−38 %", x + 40, y, l - 80, 56 if mobile(e) else 72, 800, VIOLET, interligne=1.05) + 8
    y += e.texte("sur la facture d'éclairage des communes qui pratiquent l'extinction nocturne, entre 2019 et 2025.", x + 40, y,
                 l - 80, 17 if mobile(e) else 19, 400, ENCRE, interligne=1.45) + 32
    bloc["h"] = lisere["h"] = y - y0
    e.y = y + 40
    # Graphique en barres
    e.y += e.texte("Évolution de la facture d'éclairage public, 2019-2025", x, e.y, l, 18, 800, ENCRE) + 8
    e.y += e.texte("Selon la mesure adoptée par la commune, en %", x, e.y, l, 14, 400, GRIS["doux"]) + 20
    barres = [("Extinction de 23 h à 5 h", 38, VIOLET), ("Extinction de 1 h à 5 h", 21, VIOLET),
              ("Abaissement de puissance", 14, VIOLET), ("Aucune mesure", 6, "#A9A3C9")]
    lmax = l - (0 if mobile(e) else 260) - 70
    for lib, v, c in barres:
        if mobile(e):
            e.texte(lib, x, e.y, l, 14, 600, ENCRE)
            e.y += 24
            xb = x
        else:
            e.texte(lib, x, e.y + 8, 240, 15, 600, ENCRE)
            xb = x + 260
        lb = round(lmax * v / 40)
        e.rect(f"Barre {lib}", xb, e.y, lb, 36, c, rayon=4)
        e.texte(("+" if lib == "Aucune mesure" else "−") + f"{v} %", xb + lb + 10, e.y + 8, 70, 16, 800, c)
        e.y += 52
    e.y += e.texte("Source : factures d'énergie et arrêtés municipaux de 214 communes, compilation Batagora.", x, e.y, l, 13, 400,
                   GRIS["doux"]) + 40
    inter("Les petites communes en première ligne")
    para("Les villages de moins de 2 000 habitants ont été les premiers à franchir le pas, souvent poussés par la hausse des prix "
         "de l'énergie. Dans les villes plus grandes, la question de la sécurité ralentit les décisions, même si aucune donnée "
         "locale ne montre de hausse des faits signalés la nuit.")
    para("Reste un angle mort : les économies réalisées ne sont pas toujours réinvesties. Seules 37 communes de notre échantillon "
         "ont voté un plan de remplacement des lampadaires les plus énergivores.")
    # Méthodologie
    e.y += 16
    bloc = fond(e, "Encadré méthodologie", x, e.y, l, BLANC, rayon=12, bordure="#CFC8F5")
    y0 = e.y
    y = e.y + 28
    y += e.texte("Notre méthode", x + 28, y, l - 56, 20, 800, ENCRE) + 10
    y += e.texte("Factures 2019 à 2025 obtenues auprès des communes ou dans leurs comptes administratifs, rapportées au nombre "
                 "d'habitants. Les communes ayant changé de fournisseur en cours de période ont été écartées.", x + 28, y, l - 56, 16,
                 400, GRIS["doux"], interligne=1.55) + 20
    bouton(e, "Télécharger les données (CSV)", x + 28, y, VIOLET, l=l - 56 if mobile(e) else 300, contour=True)
    y += 48 + 28
    bloc["h"] = y - y0
    e.y = y + 32
    # Mots-clés
    xt, yt = x, e.y
    for mot in ("Énergie", "Éclairage public", "Communes", "Données ouvertes"):
        lt = len(mot) * 8 + 32
        if xt + lt > x + l:
            xt, yt = x, yt + 44
        e.rect(f"Mot-clé {mot}", xt, yt, lt, 34, BLANC, rayon=17, bordure="#CFC8F5")
        e.texte(mot, xt, yt + 8, lt, 14, 600, VIOLET, "center")
        xt += lt + 8
    e.y = yt + 34
    titre_section(e, "À lire aussi", "Environnement")
    lies = [ARTICLES[2], ARTICLES[1], ARTICLES[0]]
    grille(e, 3, 3, lambda e, x, y, l, i: carte_article(e, x, y, l, i, lies), h_carte(e, 286 if mobile(e) else None),
           defilement=True)
    lettre(e, "La lettre du vendredi", "Les chiffres de la semaine sur votre territoire, expliqués en cinq minutes.")
    pied_bata(e)


def pages():
    def ecrans(f):
        liste = [ecran("Desktop", 1440), ecran("Tablette", 768), ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Catégorie", ecrans(categorie)), ("Article", ecrans(article))]
