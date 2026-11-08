# Après chaque démarrage de Kimai, lu par install.sh (variable INSCRIPTIONS_OUVERTES ; fonctions attendre, compose) :
# inscription publique (réglage user.registration) fermée, sauf INSCRIPTIONS=oui.
v=0; [ "$INSCRIPTIONS_OUVERTES" = true ] && v=1
attendre http://127.0.0.1:8010 && compose kimai exec -T db sh -c 'mysql -ukimai -p"$MYSQL_PASSWORD" kimai 2>/dev/null' <<SQL \
  && vert "kimai : inscriptions $([ $v = 1 ] && echo ouvertes || echo fermées)" || rouge "kimai : inscriptions non réglées (Système > Réglages, à la main)"
insert into kimai2_configuration (name, value) values ('user.registration', '$v') on duplicate key update value = values(value);
SQL
