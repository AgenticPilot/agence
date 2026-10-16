"""Portfolio de Kewin Marchand, développeur front-end senior (site privé)."""
from bibli import taille
from composants import bouton, contenu, facettes, fil, grille, img, marge, mobile, pagination
from maquette import Ecran

NOM = "Portfolio"
# Cite de vrais clients : jamais dans le Penpot de l'agence (Penpot perso, pas encore installé)
PENPOT = False
CHARTE = "portfolio"
TURQUOISE, CORAIL, SABLE, TEXTE = "#0FA3B1", "#FF6B5B", "#FFF8EE", "#13212B"
TURQUOISE_FONCE, DOUX, TRAIT = "#0A7480", "#4A5863", "#E8DFD0"
LIENS = ["Projets", "Compétences", "Parcours", "Contact"]

PROJETS = [("rrg", "Retail Renault Group", "E-commerce automobile", ["Next.js", "MUI", "TypeScript"], "2021 – 2026"),
           ("djust", "Djust, portails B2B", "E-commerce B2B", ["Nuxt", "Vuetify", "Storybook"], "2022 – 2026"),
           ("oreca", "ORECA", "Sport automobile, quatre sites", ["Next.js", "Symfony"], "2020 – 2026"),
           ("yack", "Click & Yack", "Portail B2B, chauffage", ["Nuxt", "Vuetify"], "2022 – 2026"),
           ("dhl", "DHL Express", "Expédition en ligne", ["Blade", "Bootstrap 5"], "2024 – 2026"),
           ("depamoto", "Dépamoto", "Motos et pièces d'occasion", ["Twig", "Vue"], "2019 – 2026"),
           ("spk", "SPK", "Agence 100 % sport", ["Next.js", "MUI"], "2023 – 2026"),
           ("aa-biomasse", "AA-biomasse", "Convoyage de biomasse", ["SvelteKit", "Svelte 5"], "2023 – 2026"),
           ("yekrak", "Yekrak", "Livres personnalisés", ["Twig", "Stimulus"], "2025 – 2026"),
           ("milano", "Milano Design", "Mobilier, boutique en ligne", ["PrestaShop"], "2022 – 2024"),
           ("soirees-st-marc", "Soirées de Saint-Marc", "Festival", ["Twig", "CSS"], "2019 – 2023"),
           ("ad13", "AD13", "Comités feux de forêts", ["React", "MUI"], "2018 – 2019")]


def puces(e, x, y, l, mots, ton="Neutre"):
    """Copies de Badge/<ton> qui passent à la ligne dans la largeur l. Renvoie la hauteur occupée."""
    x0, y0 = x, y
    for mot in mots:
        lp, h = taille(f"Badge/{ton}", libelle=mot)
        if x + lp > x0 + l:
            x, y = x0, y + h + 8
        e.instance(f"Badge/{ton}", x, y, nom=f"Badge {mot}", libelle=mot)
        x += lp + 8
    return y + h - y0


def entete(e):
    m = marge(e)
    h = 64 if mobile(e) else 80
    e.rect("En-tête", 0, e.y, e.largeur, h, "#FFFFFF", bordure=TRAIT)
    e.rect("Pastille logo", m, e.y + h // 2 - 8, 16, 16, TURQUOISE, rayon=8)
    e.texte("Kewin Marchand", m + 26, e.y + (19 if mobile(e) else 25), 260, 22 if mobile(e) else 24, 800, TEXTE)
    if mobile(e):
        e.instance("Bouton icône/Fantôme", e.largeur - m - 44, e.y + 10, nom="Bouton Menu", nom_icone="menu")
    else:
        x = e.largeur - m - 190 - 4 * 130
        for lien in LIENS:
            e.texte(lien, x, e.y + 29, 120, 16, 600, TEXTE, "center")
            x += 130
        bouton(e, "Me contacter", e.largeur - m - 170, e.y + 16, CORAIL, TEXTE, 170)
    e.y += h


def titre(e, txt, sous=None, y_marge=72):
    m = marge(e)
    e.y += y_marge
    e.y += e.texte(txt, m, e.y, contenu(e), 28 if mobile(e) else 36, 800, TEXTE) + 12
    if sous:
        e.y += e.texte(sous, m, e.y, contenu(e) if mobile(e) else 760, 17, 400, DOUX) + 8
    e.y += 28


def carte_projet(e, x, y, l, i, h_image=None):
    slug, nom, secteur, stack, annees = PROJETS[i]
    hi = h_image or round(l * 0.625)
    debut = len(e.elements)
    e.image(f"Capture {nom}", x, y, l, hi, img("portfolio", f"projet-{slug}"), rayon=12)
    yy = y + hi + 16
    e.texte(annees, x + 20, yy, l - 40, 14, 600, TURQUOISE_FONCE)
    yy += 24
    yy += e.texte(nom, x + 20, yy, l - 40, 20, 800, TEXTE) + 4
    yy += e.texte(secteur, x + 20, yy, l - 40, 15, 400, DOUX) + 14
    yy += puces(e, x + 20, yy, l - 40, stack, "Info") + 24
    e.rect(f"Carte {nom}", x, y, l, yy - y, "#FFFFFF", rayon=12, bordure=TRAIT)
    e.elements.insert(debut, e.elements.pop())
    return yy - y


def grille_projets(e, indices, cols_desktop):
    m = marge(e)
    cols = 1 if mobile(e) else cols_desktop
    ecart = 24
    l = (contenu(e) - (cols - 1) * ecart) // cols
    y = e.y
    for r in range(0, len(indices), cols):
        h = max(carte_projet(e, m + k * (l + ecart), y, l, idx) for k, idx in enumerate(indices[r:r + cols]))
        y += h + ecart
    e.y = y - ecart


def pied(e):
    m = marge(e)
    e.y += 96
    h = 260 if mobile(e) else 200
    e.rect("Pied de page", 0, e.y, e.largeur, h, TEXTE)
    e.texte("Kewin Marchand", m, e.y + 40, 300, 22, 800, "#FFFFFF")
    e.texte("Développeur front-end senior", m, e.y + 74, 300, 15, 400, "#B9C4CC")
    if mobile(e):
        e.texte("  ·  ".join(LIENS), m, e.y + 120, contenu(e), 15, 600, "#FFFFFF")
    else:
        e.texte("      ".join(LIENS), e.largeur - m - 520, e.y + 44, 520, 16, 600, "#FFFFFF", "right")
    e.rect("Ligne légale", m, e.y + h - 64, contenu(e), 1, "#2C3D49")
    e.texte("Mentions légales · Accessibilité · Site personnel, sans traceur", m, e.y + h - 44, contenu(e), 14, 400, "#B9C4CC")
    e.y += h


# ---------- Pages ----------

def accueil(e):
    entete(e)
    m = marge(e)
    # Hero
    h = 600 if mobile(e) else 680
    e.image("Photo palmiers", 0, e.y, e.largeur, h, img("portfolio", "martinique-palmiers"))
    e.rect("Voile hero", 0, e.y, e.largeur, h, TEXTE, opacite=0.45)
    debut = len(e.elements)
    l = contenu(e) if mobile(e) else 720
    y = e.y
    y += e.instance("Badge/Info", m, y, nom="Badge disponibilité", libelle="Front-end · Accessibilité · Qualité")[1] + 24
    y += e.texte("Kewin Marchand", m, y, l, 44 if mobile(e) else 68, 800, "#FFFFFF", interligne=1.05) + 12
    y += e.texte("Développeur front-end senior — React, TypeScript, Next.js", m, y, l, 20 if mobile(e) else 26, 700, "#FFFFFF") + 20
    y += e.texte("Huit ans de développement front-end en React et TypeScript, dont trois comme référent front-end. "
                 "La qualité est tenue pendant le développement, pas rattrapée en fin de projet.", m, y, l if mobile(e) else 620,
                 17 if mobile(e) else 19, 400, "#FFFFFF", interligne=1.45) + 32
    if mobile(e):
        bouton(e, "Voir mes projets", m, y, CORAIL, TEXTE, contenu(e))
        bouton(e, "Me contacter", m, y + 60, "#FFFFFF", TEXTE, contenu(e))
        y += 108
    else:
        x = m + bouton(e, "Voir mes projets", m, y, CORAIL, TEXTE, 200) + 12
        bouton(e, "Me contacter", x, y, "#FFFFFF", TEXTE, 180)
        y += 48
    decalage = (h - (y - e.y)) // 2
    for el in e.elements[debut:]:
        el["y"] += decalage
    e.y += h
    # Chiffres clés
    chiffres = [("8 ans", "de front-end en React et TypeScript"), ("50+", "projets clients en huit ans"),
                ("950+", "actes de revue de code"), ("250+", "scénarios end-to-end desktop et mobile"),
                ("44", "décisions d'architecture (ADR) écrites"), ("4", "audits d'accessibilité RGAA 4.1 livrés")]
    titre(e, "En quelques chiffres")

    hch = 176 if mobile(e) else 150

    def chiffre(e, x, y, l, i):
        e.rect(f"Chiffre {chiffres[i][0]}", x, y, l, hch, "#FFFFFF", rayon=12, bordure=TRAIT)
        e.texte(chiffres[i][0], x + 20, y + 22, l - 40, 36, 800, TURQUOISE_FONCE)
        e.texte(chiffres[i][1], x + 20, y + 76, l - 40, 15, 400, DOUX)
    grille(e, 6, 6, chiffre, hch, colonnes_mobile=2, ecart=16)
    # Compétences
    groupes = [("Développement front-end", ["React", "TypeScript", "JavaScript ES6+", "Next.js", "Redux Toolkit", "TanStack Query",
                                            "Vue 3 / Nuxt", "Svelte"]),
               ("Architecture front", ["Découpage en domaines", "Design system", "Storybook", "Rendu serveur (SSR / RSC)", "Typage strict"]),
               ("Qualité web", ["Revue de code", "Tests end-to-end", "Core Web Vitals", "RGAA 4.1 / WCAG 2.1 AA", "Mise en production"]),
               ("Outils et back", ["API REST", "Git", "Node.js", "TailwindCSS", "Symfony / API Platform"]),
               ("Développement assisté par IA", ["Claude Code au quotidien", "Contexte projet versionné", "Agents de relecture et de recette",
                                                 "Hooks avant commit"])]
    pictos = ["code", "layout-grid", "shield-check", "wrench", "zap"]
    titre(e, "Compétences", "Ce que j'utilise au quotidien, regroupé par usage.")
    cols = 1 if mobile(e) else 3
    ecart = 24
    y = e.y
    for r in range(0, len(groupes), cols):
        n = len(groupes[r:r + cols])
        lc = (contenu(e) - (n - 1) * ecart) // n
        hauteurs = []
        for k, (nom, mots) in enumerate(groupes[r:r + cols]):
            x = m + k * (lc + ecart)
            debut = len(e.elements)
            e.icone(pictos[r + k], x + 24, y + 25, 20, CORAIL if (r + k) % 2 else TURQUOISE_FONCE)
            hh = 24 + e.texte(nom, x + 54, y + 24, lc - 78, 19, 800, TEXTE) + 16
            hh += puces(e, x + 24, y + hh, lc - 48, mots) + 24
            hauteurs.append((debut, x, hh))
        hmax = max(hh for _, _, hh in hauteurs)
        for debut, x, _ in reversed(hauteurs):
            e.rect("Groupe de compétences", x, y, lc, hmax, "#FFFFFF", rayon=12, bordure=TRAIT)
            e.elements.insert(debut, e.elements.pop())
        y += hmax + ecart
    e.y = y - ecart
    # Parcours
    etapes = [("1999 – 2013", "Espaces verts", "Quatorze ans de métier, de l'apprentissage (BEP au BTS) à paysagiste."),
              ("2015 – 2017", "Star's Jardin", "Graphiste, dessin de plans et rendus 3D."),
              ("2016 – 2017", "AFPA", "Titre professionnel Designer web."),
              ("2017", "Agence Hors Pistes", "Intégrateur web, sites WordPress."),
              ("2017 – 2018", "AFPA", "Formateur de la formation « Web designer »."),
              ("Depuis 2018", "PURJUS", "Développeur front-end, puis référent front-end.")]
    titre(e, "Parcours", "Une reconversion menée à terme : du paysage au développement web.")
    if mobile(e):
        y, x = e.y, m
        debut_ligne = len(e.elements)
        for k, (annees, lieu, quoi) in enumerate(etapes):
            e.rect(f"Jalon {annees}", x, y + 4, 16, 16, CORAIL if k == len(etapes) - 1 else TURQUOISE, rayon=8)
            yy = y + e.texte(annees, x + 32, y, contenu(e) - 32, 14, 700, TURQUOISE_FONCE) + 2
            yy += e.texte(lieu, x + 32, yy, contenu(e) - 32, 18, 800, TEXTE) + 2
            yy += e.texte(quoi, x + 32, yy, contenu(e) - 32, 15, 400, DOUX)
            y = yy + 28
        e.rect("Ligne du parcours", x + 7, e.y + 12, 2, y - e.y - 60, TRAIT)
        e.elements.insert(debut_ligne, e.elements.pop())
        e.y = y - 28
    else:
        n = len(etapes)
        lc = contenu(e) // n
        e.rect("Ligne du parcours", m, e.y + 9, contenu(e) - lc + 20, 2, TRAIT)
        hmax = 0
        for k, (annees, lieu, quoi) in enumerate(etapes):
            x = m + k * lc
            e.rect(f"Jalon {annees}", x, e.y + 2, 16, 16, CORAIL if k == n - 1 else TURQUOISE, rayon=8)
            yy = e.y + 36 + e.texte(annees, x, e.y + 36, lc - 24, 14, 700, TURQUOISE_FONCE) + 4
            yy += e.texte(lieu, x, yy, lc - 24, 19, 800, TEXTE) + 4
            yy += e.texte(quoi, x, yy, lc - 24, 15, 400, DOUX)
            hmax = max(hmax, yy - e.y)
        e.y += hmax
    # Martinique
    e.y += 96
    hb = 1040 if mobile(e) else 640
    e.rect("Bande Martinique", 0, e.y, e.largeur, hb, "#FFFFFF")
    y = e.y + 64
    lt = contenu(e) if mobile(e) else 420
    yt = y + e.texte("Ailleurs", m, y, lt, 14, 700, CORAIL) + 8
    yt += e.texte("La vie en Martinique, côté objectif : la mer, la forêt tropicale et les oiseaux qui l'habitent.", m, yt, lt,
                  24 if mobile(e) else 30, 800, TEXTE, interligne=1.2) + 16
    yt += e.texte("Mes photos, prises entre deux projets.", m, yt, lt, 16, 400, DOUX)
    photos = ["martinique-panorama", "martinique-diamant", "martinique-ibis", "martinique-tortue", "martinique-colibri",
              "martinique-heliconia", "martinique-loriquet"]
    if mobile(e):
        y0, lm = yt + 32, contenu(e)
        e.image("Photo panorama", m, y0, lm, 220, img("portfolio", photos[0]), rayon=10)
        lp = (lm - 12) // 2
        for k, p in enumerate(photos[1:]):
            e.image(f"Photo {p}", m + (k % 2) * (lp + 12), y0 + 232 + (k // 2) * 142, lp, 130, img("portfolio", p), rayon=10)
        hb_reel = y0 + 232 + 3 * 142 - 12 + 64 - e.y
    else:
        x0, lm, y0 = m + 460, contenu(e) - 460, y
        lp = (lm - 2 * 12) // 3
        e.image("Photo panorama", x0, y0, 2 * lp + 12, 248, img("portfolio", photos[0]), rayon=10)
        e.image("Photo Diamant", x0 + 2 * (lp + 12), y0, lp, 248, img("portfolio", photos[1]), rayon=10)
        for k, p in enumerate(photos[2:5]):
            e.image(f"Photo {p}", x0 + k * (lp + 12), y0 + 260, lp, 180, img("portfolio", p), rayon=10)
        e.image("Photo héliconia", m, y0 + 260, 204, 180, img("portfolio", photos[5]), rayon=10)
        e.image("Photo loriquet", m + 216, y0 + 260, 204, 180, img("portfolio", photos[6]), rayon=10)
        hb_reel = y0 + 440 + 64 - e.y
    e.elements[[el["nom"] for el in e.elements].index("Bande Martinique")]["h"] = hb_reel
    e.y += hb_reel
    # Projets mis en avant
    titre(e, "Projets mis en avant", "Trois projets parmi vingt-deux menés chez PURJUS.", y_marge=96)
    grille_projets(e, [0, 1, 2], 3)
    e.y += 32
    bouton(e, "Voir tous les projets", m, e.y, TURQUOISE, TEXTE, contenu(e) if mobile(e) else 240)
    e.y += 48
    # Contact
    e.y += 96
    hc = 250 if mobile(e) else 200
    e.rect("Bloc contact", m, e.y, contenu(e), hc, TURQUOISE, rayon=16)
    y = e.y + 40
    lt = contenu(e) - 48 if mobile(e) else 640
    y += e.texte("Un projet front-end à mener ?", m + 24 if mobile(e) else m + 48, y, lt, 26 if mobile(e) else 32, 800, TEXTE) + 8
    y += e.texte("Écrivez-moi : kewin.marchand@gmail.com", m + 24 if mobile(e) else m + 48, y, lt, 17, 400, TEXTE) + 24
    if mobile(e):
        bouton(e, "M'écrire", m + 24, y, TEXTE, "#FFFFFF", contenu(e) - 48)
        e.y += max(hc, y + 48 + 32 - e.y)
    else:
        bouton(e, "M'écrire", e.largeur - m - 48 - 200, e.y + hc // 2 - 24, TEXTE, "#FFFFFF", 200)
        e.y += hc
    pied(e)


def listing(e):
    entete(e)
    fil(e, "Accueil", "Projets")
    m = marge(e)
    e.y += e.texte("Projets", m, e.y, contenu(e), 34 if mobile(e) else 44, 800, TEXTE) + 8
    e.y += e.texte("Vingt-deux projets menés chez PURJUS de 2018 à 2026 : plateformes e-commerce, portails B2B, sites de marque.",
                   m, e.y, contenu(e) if mobile(e) else 760, 17, 400, DOUX) + 32
    groupes = [("Stack", ["React et Next.js", "Vue et Nuxt", "Svelte", "Twig et Symfony", "PrestaShop"]),
               ("Secteur", ["E-commerce", "B2B", "Grands comptes", "Sites de marque", "Associations et festivals"]),
               ("Année", ["2024 – 2026", "2021 – 2023", "2018 – 2020"])]
    coches = set()
    if mobile(e):
        lb = (contenu(e) - 12) // 2
        bouton(e, "Filtrer", m, e.y, TURQUOISE, TEXTE, lb)
        bouton(e, "Trier", m + lb + 12, e.y, "#FFFFFF", TEXTE, lb)
        e.y += 64
        e.texte("22 projets · 12 avec captures", m, e.y, contenu(e), 15, 600, DOUX)
        e.y += 36
        grille_projets(e, [0, 1, 2, 3], 1)
    else:
        lf = 260
        y = e.y + facettes(e, m, e.y, lf, groupes, TURQUOISE_FONCE, coches)
        x, l = m + lf + 40, contenu(e) - lf - 40
        _, ht = e.instance("Champ/Liste déroulante", x + l - 260, e.y, nom="Tri", libelle="Trier par", valeur="Plus récents", l=260, liste=True)
        e.texte("22 projets · 12 avec captures", x, e.y + ht - 32, 400, 16, 600, TEXTE)
        cols, ecart = 3, 24
        lc = (l - (cols - 1) * ecart) // cols
        yy = e.y + ht + 24
        for r in range(0, 12, cols):
            h = max(carte_projet(e, x + k * (lc + ecart), yy, lc, r + k) for k in range(cols))
            yy += h + ecart
        e.y = max(yy - ecart, y)
    pagination(e, TURQUOISE, 2)
    pied(e)


def fiche(e):
    entete(e)
    fil(e, "Accueil", "Projets", "Retail Renault Group")
    m = marge(e)
    e.texte("2021 – 2026 · E-commerce automobile", m, e.y, contenu(e), 15, 700, TURQUOISE_FONCE)
    e.y += 30
    e.y += e.texte("Retail Renault Group", m, e.y, contenu(e), 34 if mobile(e) else 48, 800, TEXTE) + 12
    e.y += e.texte("Site national du réseau de concessions Renault, Dacia et Alpine détenues par Renault Group : vente, "
                   "après-vente et réservation en ligne.", m, e.y, contenu(e) if mobile(e) else 820, 17 if mobile(e) else 19, 400,
                   DOUX) + 32
    # Captures desktop et mobile
    if mobile(e):
        hd = round(contenu(e) * 0.625)
        e.image("Capture desktop", m, e.y, contenu(e), hd, img("portfolio", "projet-rrg"), rayon=10)
        e.y += hd + 16
        e.rect("Cadre téléphone", m + 69, e.y, 220, 420, TEXTE, rayon=28)
        e.image("Capture mobile", m + 79, e.y + 10, 200, 400, img("portfolio", "projet-rrg-mobile"), rayon=20)
        e.y += 420
    else:
        ld = 880
        hd = round(ld * 0.625)
        e.rect("Fond captures", m, e.y, contenu(e), hd + 64, "#FFFFFF", rayon=16, bordure=TRAIT)
        e.image("Capture desktop", m + 32, e.y + 32, ld - 32, hd, img("portfolio", "projet-rrg"), rayon=10)
        yt = e.y + 32 + (hd - 528) // 2
        e.rect("Cadre téléphone", m + ld + 24, yt, 264, 528, TEXTE, rayon=32)
        e.image("Capture mobile", m + ld + 30, yt + 12, 252, 504, img("portfolio", "projet-rrg-mobile"), rayon=24)
        e.y += hd + 64
    # Contenu en deux colonnes
    e.y += 56
    lg = contenu(e) if mobile(e) else 740
    xd = m if mobile(e) else m + 800
    ld = contenu(e) if mobile(e) else contenu(e) - 800
    y = e.y
    y += e.texte("Contexte", m, y, lg, 26, 800, TEXTE) + 12
    y += e.texte("Vente et après-vente grand public sur les trois marques du groupe : stock de véhicules neufs, d'occasion et de "
                 "démonstration avec réservation en ligne, boutique de pièces et accessoires, rendez-vous atelier, reprise et "
                 "financement. Le site remplace une ancienne application Angular.", m, y, lg, 17, 400, TEXTE, interligne=1.55) + 40
    y += e.texte("Ma contribution", m, y, lg, 26, 800, TEXTE) + 16
    for p in ["Auteur principal de la refonte vers Next.js : une vingtaine de domaines indépendants, rendu serveur.",
              "Design system : thème MUI par marque (Renault, Dacia, Alpine) et UI-kit de 45 composants.",
              "Tunnels de réservation et de paiement, formulaires et validation.",
              "Tests end-to-end desktop et mobile, SEO technique, GA4, documentation et décisions d'architecture."]:
        e.icone("check", m, y + 4, 18, CORAIL)
        y += e.texte(p, m + 24, y, lg - 24, 17, 400, TEXTE, interligne=1.5) + 14
    y += 26
    y += e.texte("Résultats", m, y, lg, 26, 800, TEXTE) + 16
    resultats = [("315", "scénarios end-to-end en CI"), ("37", "décisions d'architecture"), ("96", "accessibilité Lighthouse, médiane"),
                 ("1 516", "commits de 2021 à 2026")]
    cols = 2
    lr = (lg - 16) // cols
    for k, (v, lib) in enumerate(resultats):
        rx, ry = m + (k % cols) * (lr + 16), y + (k // cols) * 128
        e.rect(f"Résultat {v}", rx, ry, lr, 112, "#FFFFFF", rayon=12, bordure=TRAIT)
        e.texte(v, rx + 20, ry + 18, lr - 40, 32, 800, TURQUOISE_FONCE)
        e.texte(lib, rx + 20, ry + 66, lr - 40, 14, 400, DOUX)
    y += 2 * 128 - 16
    yg = y
    # Colonne de droite
    y = yg + 56 if mobile(e) else e.y
    debut = len(e.elements)
    yy = y + 28
    yy += e.texte("Stack", xd + 24, yy, ld - 48, 22, 800, TEXTE) + 16
    yy += puces(e, xd + 24, yy, ld - 48, ["Next.js 16", "React 19", "TypeScript", "MUI 9", "Redux Toolkit", "TanStack Query",
                                          "react-hook-form", "Builder.io", "CodeceptJS", "Lighthouse CI", "Sentry",
                                          "API Symfony / API Platform"], "Info") + 32
    yy += e.texte("Le site", xd + 24, yy, ld - 48, 22, 800, TEXTE) + 8
    yy += e.texte("En ligne depuis la refonte Next.js.", xd + 24, yy, ld - 48, 15, 400, DOUX) + 16
    bouton(e, "Voir le site", xd + 24, yy, CORAIL, TEXTE, ld - 48)
    yy += 44 + 16
    ll, hl = taille("Lien/Lien", libelle="retail-renault-group.fr")
    e.instance("Lien/Lien", xd + (ld - ll) // 2, yy, nom="Lien retail-renault-group.fr", libelle="retail-renault-group.fr")
    yy += hl + 28
    e.rect("Encart stack", xd, y, ld, yy - y, "#FFFFFF", rayon=12, bordure=TRAIT)
    e.elements.insert(debut, e.elements.pop())
    e.y = max(yg, yy)
    titre(e, "Autres projets", y_marge=96)
    grille_projets(e, [1, 2, 6], 3)
    pied(e)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440, SABLE), Ecran("Mobile", 390, SABLE)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Listing des projets", ecrans(listing)), ("Fiche projet", ecrans(fiche))]
