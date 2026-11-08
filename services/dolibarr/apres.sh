# shellcheck shell=bash
# Après chaque démarrage : modules de DOLI_ENABLE_MODULES activés aussi sur une installation existante (l'image ne les active
# qu'à la première installation). Sans effet sur un module déjà actif. Chargé par install.sh (source) : utilise compose, conf.
for i in $(seq 1 30); do compose dolibarr exec -T app test -f /var/www/documents/install.lock 2>/dev/null && break; sleep 2; done
compose dolibarr exec -T -w /var/www/scripts app php -r '
require_once "../htdocs/master.inc.php"; require_once DOL_DOCUMENT_ROOT."/core/lib/admin.lib.php";
foreach (explode(",", getenv("DOLI_ENABLE_MODULES")) as $m) { if (empty($conf->global->{"MAIN_MODULE_".strtoupper($m)})) { activateModule("mod".$m); echo "Dolibarr : module $m activé\n"; } }' \
  || jaune "Dolibarr : modules non vérifiés (conteneur pas prêt)"
# Descriptions des lignes (devis, factures) affichées en clair dans les formulaires, pas dans une infobulle
compose dolibarr exec -T -w /var/www/scripts app php -r '
require_once "../htdocs/master.inc.php"; require_once DOL_DOCUMENT_ROOT."/core/lib/admin.lib.php";
foreach (["PRODUIT_DESC_IN_FORM", "PRODUIT_DESC_IN_FORM_ACCORDING_TO_DEVICE"] as $c) { if (!getDolGlobalInt($c)) { dolibarr_set_const($db, $c, "1", "chaine", 0, "", $conf->entity); echo "Dolibarr : $c activé\n"; } }' \
  || jaune "Dolibarr : affichage des descriptions non réglé (conteneur pas prêt)"
# Lignes des devis et factures : chaque cellule alignée en haut, le prix en face du titre du bloc et non au milieu de sa description
compose dolibarr exec -T -w /var/www/scripts app php -r '
require_once "../htdocs/master.inc.php"; require_once DOL_DOCUMENT_ROOT."/core/lib/admin.lib.php";
$css = "#tablelines tr[id^=\"row-\"] > td { vertical-align: top; }";
if (getDolGlobalString("THEME_CUSTOM_CSS") !== $css) { dolibarr_set_const($db, "THEME_CUSTOM_CSS", $css, "chaine", 0, "", $conf->entity); echo "Dolibarr : prix des lignes alignés en haut\n"; }' \
  || jaune "Dolibarr : alignement des lignes non réglé (conteneur pas prêt)"
# Mails (devis, factures, réinitialisation du mot de passe) envoyés au Mailpit de l'agence, sur son réseau Docker, par SMTP
compose dolibarr exec -T -w /var/www/scripts app php -r '
require_once "../htdocs/master.inc.php"; require_once DOL_DOCUMENT_ROOT."/core/lib/admin.lib.php";
foreach (["MAIN_MAIL_SENDMODE" => "smtps", "MAIN_MAIL_SMTP_SERVER" => "mailpit-app-1", "MAIN_MAIL_SMTP_PORT" => "1025", "MAIN_MAIL_EMAIL_TLS" => "0",
  "MAIN_MAIL_EMAIL_STARTTLS" => "0", "MAIN_MAIL_EMAIL_FROM" => "comptabilite@outils.local"] as $c => $v) {
  if (getDolGlobalString($c) !== $v) { dolibarr_set_const($db, $c, $v, "chaine", 0, "", $conf->entity); echo "Dolibarr : $c réglé\n"; } }' \
  || jaune "Dolibarr : envoi des mails non réglé (conteneur pas prêt)"
