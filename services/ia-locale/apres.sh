# Après chaque démarrage d'Open WebUI, lu par install.sh : Colibri (modèle des agents, sur 8400) parmi ses connexions OpenAI,
# pour discuter avec lui en gardant l'historique. Open WebUI garde ses connexions dans sa base après le premier démarrage :
# on l'ajoute par l'API d'administration s'il manque, en fin de liste (les réglages des autres connexions sont indexés).
u="http://127.0.0.1:$(conf ia-locale PORT)"
attendre "$u/health" && python3 - "$u" "$COURRIEL" "$DONNEES/ia-locale/secrets.env" <<'EOF' && vert "ia-locale : Colibri parmi les connexions" || rouge "ia-locale : Colibri non ajouté aux connexions (Réglages > Connexions, à la main)"
import json, re, sys, urllib.request
url, courriel, secrets = sys.argv[1:]
mdp = re.search(r"^ADMIN_PASSWORD=(.*)$", open(secrets).read(), re.M).group(1)
def appel(chemin, corps=None, jeton=None):
    r = urllib.request.Request(url + chemin, json.dumps(corps).encode() if corps is not None else None,
                               {"Content-Type": "application/json", **({"Authorization": f"Bearer {jeton}"} if jeton else {})})
    return json.load(urllib.request.urlopen(r, timeout=60))
jeton = appel("/api/v1/auths/signin", {"email": courriel, "password": mdp})["token"]
c = appel("/openai/config", jeton=jeton)
colibri = "http://127.0.0.1:8400/v1"
if colibri not in c["OPENAI_API_BASE_URLS"]:
    c["OPENAI_API_BASE_URLS"].append(colibri); c["OPENAI_API_KEYS"].append("colibri")
    appel("/openai/config/update", c, jeton)
EOF
