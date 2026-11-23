// node mesure.cjs TEXTES.json SORTIE.json : nombre de lignes de chaque texte tel que Penpot le rend
// (son balisage de texte reproduit dans Chrome, polices copiées de son conteneur). Appelé par maquette.mesurer().
const { chromium } = require(process.env.PLAYWRIGHT || "playwright");
const fs = require("fs");
const path = require("path");
const [entree, sortie] = process.argv.slice(2);
const polices = path.join(__dirname, "polices");
const page = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:sourcesanspro;src:url(file://${polices}/sourcesanspro-regular.ttf);font-weight:400}
@font-face{font-family:sourcesanspro;src:url(file://${polices}/sourcesanspro-bold.ttf);font-weight:700}
.root{display:flex;white-space:break-spaces;align-items:flex-start}
.ps{display:inline-flex;flex-direction:column;min-width:100%;margin-right:1px;vertical-align:top}
p{font-size:0;margin:0}
span{line-break:auto;overflow-wrap:initial;white-space:break-spaces;text-rendering:geometricprecision;letter-spacing:0;font-family:sourcesanspro;font-style:normal}
</style><body></body>`;
(async () => {
  const textes = JSON.parse(fs.readFileSync(entree));
  const fichier = path.join(path.dirname(sortie), "mesure.html");
  fs.writeFileSync(fichier, page);
  const navigateur = await chromium.launch({ executablePath: (process.env.CHROME ?? "/usr/bin/google-chrome") || undefined });
  const onglet = await navigateur.newPage();
  await onglet.goto(`file://${fichier}`);
  const lignes = await onglet.evaluate(async (textes) => {
    await document.fonts.load("400 16px sourcesanspro");
    await document.fonts.load("700 16px sourcesanspro");
    return textes.map((t) => {
      const racine = document.createElement("div");
      racine.className = "root";
      racine.style.width = `${t.l}px`;
      const ensemble = document.createElement("div");
      ensemble.className = "ps";
      racine.appendChild(ensemble);
      for (const paragraphe of t.txt.split("\n")) {
        const p = document.createElement("p");
        p.style.lineHeight = t.il;
        const s = document.createElement("span");
        s.style.fontSize = `${t.taille}px`;
        s.style.fontWeight = t.graisse;
        s.textContent = paragraphe || " ";
        p.appendChild(s);
        ensemble.appendChild(p);
      }
      document.body.appendChild(racine);
      const n = Math.round(ensemble.getBoundingClientRect().height / (t.taille * t.il));
      racine.remove();
      return n;
    });
  }, textes);
  fs.writeFileSync(sortie, JSON.stringify(lignes));
  await navigateur.close();
})();
