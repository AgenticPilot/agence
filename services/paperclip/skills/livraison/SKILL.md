---
name: livraison
description: Checklist de mise en production d'un site (SEO, pages d'erreur, préprod, redirections, mails, légal, exploitation, sécurité, sauvegardes). À charger avant une mise en ligne ou une recette de livraison.
---

# Checklist avant livraison (mise en ligne)

À re-vérifier **à chaque livraison**, même quand un point était vert la fois précédente, et proportionnée aux ressources du projet. **Ne pas tester que la page d'accueil.** Chaque point qui relève d'un référentiel se cite par son numéro (`referentiel opquast <n°>`, `referentiel rgaa <n°>`, `referentiel asvs <n°>` ; pour le RGPD et les Core Web Vitals, `referentiel rgpd --titre <mot>`, `referentiel cwv --titre <mot>`).

**SEO et sémantique**
- [ ] Lighthouse > 90 en mobile et en desktop (Core Web Vitals : `referentiel cwv --titre LCP`)
- [ ] OpenGraph présents et valides, données structurées JSON-LD valides
- [ ] Balises `title` et meta vérifiées, favicons pour tous les appareils

**Technique**
- [ ] Message clair si JavaScript est désactivé
- [ ] Pages 404 et 500 personnalisées, page de maintenance autonome (images en base64)
- [ ] Préprod protégée (IP ou authentification)
- [ ] `robots.txt` et `sitemap.xml` présents et à jour
- [ ] Redirection www vers sans-www (ou l'inverse), redirections des anciennes URL si refonte

**Recette**
- [ ] Aucun lorem ipsum, `console.log` ni code commenté en production

**Mails**
- [ ] Adresse noreply fonctionnelle, SPF, DKIM et DMARC configurés, aucune donnée sensible par mail

**Légal**
- [ ] Audit RGAA et déclaration d'accessibilité, mentions légales, page données personnelles (RGPD), suppression de compte s'il y a des comptes
- [ ] CGV ou CGU si nécessaire, consentement aux traceurs (aucun bandeau si la mesure d'audience est sans cookie)

**Exploitation**
- [ ] GlitchTip configuré, surveillance de disponibilité active, mesure d'audience (Matomo) vérifiée, site validé dans la Search Console

**Sécurité**
- [ ] HTTPS forcé (HTTP redirigé), CSP configurée (ASVS, chapitre des en-têtes HTTP)
- [ ] Politique de mots de passe, captcha sur les formulaires sensibles

**Sauvegardes**
- [ ] Base de données (avec un test de restauration), fichiers déposés, configuration (`.env`, serveur)

Référence générale : les bonnes pratiques Opquast, une à la fois (`referentiel opquast <n°>`) ; la table « Pour trancher » : `referentiel liste`.
