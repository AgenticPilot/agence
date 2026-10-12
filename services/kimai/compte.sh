# Réglages de premier démarrage de Kimai, faits une fois par install.sh (fonctions attendre, compose).
# Le compte admin existe déjà (ADMINMAIL). Réglages : langue des nouveaux clients (celle de leurs factures), fuseau et langue
# des comptes (UTC et anglais sinon : les temps saisis par l'API seraient décalés), y compris le compte admin déjà créé,
# et assistant de première connexion marqué comme vu (__wizards__) pour ce compte.
attendre http://127.0.0.1:8010 && compose kimai exec -T db sh -c 'mysql -ukimai -p"$MYSQL_PASSWORD" kimai 2>/dev/null' <<'SQL'
insert into kimai2_configuration (name, value) values ('defaults.customer.language', 'fr'), ('defaults.user.timezone', 'Europe/Paris'),
  ('defaults.user.language', 'fr') on duplicate key update value = values(value);
insert into kimai2_user_preferences (user_id, name, value) select id, 'timezone', 'Europe/Paris' from kimai2_users where username = 'admin'
  on duplicate key update value = values(value);
insert into kimai2_user_preferences (user_id, name, value) select id, 'language', 'fr' from kimai2_users where username = 'admin'
  on duplicate key update value = values(value);
insert into kimai2_user_preferences (user_id, name, value) select id, '__wizards__', 'intro,profile' from kimai2_users where username = 'admin'
  on duplicate key update value = values(value);
SQL
