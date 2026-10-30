# Compte administrateur de Docmost, créé une fois par install.sh (variables P, COURRIEL ; fonctions attendre, compose).
# Le premier compte crée aussi l'espace de travail « Agence » ; les comptes suivants n'entrent que sur invitation.
attendre http://127.0.0.1:8090/api/health \
  && curl -fs -o /dev/null -H 'Content-Type: application/json' \
       -d "{\"name\":\"Humain\",\"email\":\"$COURRIEL\",\"password\":\"$P\",\"workspaceName\":\"Agence\"}" http://127.0.0.1:8090/api/auth/setup
