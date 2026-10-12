# Compte administrateur de GlitchTip, créé une fois par install.sh (variables P, COURRIEL ; fonctions attendre, compose).
attendre http://127.0.0.1:8000 \
  && compose glitchtip exec -T -e DJANGO_SUPERUSER_PASSWORD="$P" web ./manage.py createsuperuser --email "$COURRIEL" --noinput >/dev/null 2>&1
