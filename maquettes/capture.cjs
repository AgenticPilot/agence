// node capture.cjs URL SORTIE [LARGEUR] [HAUTEUR] [ATTENTE_MS] : capture pleine page, jeton Penpot ajouté aux appels de son API
const { chromium } = require(process.env.PLAYWRIGHT || "playwright");
const fs = require("fs");
const [url, sortie, largeur = "1440", hauteur = "900", attente = "0"] = process.argv.slice(2);
(async () => {
  const navigateur = await chromium.launch({ executablePath: (process.env.CHROME ?? "/usr/bin/google-chrome") || undefined });
  const contexte = await navigateur.newContext({ viewport: { width: +largeur, height: +hauteur } });
  const jeton = fs.readFileSync(`${process.env.HOME}/.config/penpot/jeton`, "utf8").trim();
  await contexte.route(/^http:\/\/127\.0\.0\.1:9001\/(api|assets)\//, (route) =>
    route.continue({ headers: { ...route.request().headers(), authorization: `Token ${jeton}` } }),
  );
  const page = await contexte.newPage();
  page.on("console", (m) => m.type() === "error" && console.error("console:", m.text().slice(0, 200)));
  await page.goto(url, { waitUntil: "networkidle" });
  await page.waitForTimeout(+attente);
  await page.screenshot({ path: sortie, fullPage: true });
  await navigateur.close();
})();
