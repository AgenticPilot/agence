// node capture_ui.cjs URL SORTIE [TEXTE_À_CLIQUER...] : ouvre l'espace de travail Penpot (adresse publique, celle de PENPOT_PUBLIC_URI),
// clique dans l'ordre sur les textes donnés (insensible à la casse, dernière occurrence), attend l'enregistrement, capture.
const { chromium } = require(process.env.PLAYWRIGHT || "playwright");
const fs = require("fs");
const [url, sortie, ...clics] = process.argv.slice(2);
(async () => {
  const navigateur = await chromium.launch({ executablePath: (process.env.CHROME ?? "/usr/bin/google-chrome") || undefined });
  const contexte = await navigateur.newContext({ viewport: { width: 1600, height: 900 } });
  const jeton = fs.readFileSync(`${process.env.HOME}/.config/penpot/jeton`, "utf8").trim();
  await contexte.route(/^http:\/\/[^/]+:9001\/(api|assets)\//, (route) =>
    route.continue({ headers: { ...route.request().headers(), authorization: `Token ${jeton}` } }),
  );
  const page = await contexte.newPage();
  page.on("console", (m) => m.type() === "error" && !m.text().includes("WebSocket") && console.error("console:", m.text().slice(0, 200)));
  await page.goto(url, { waitUntil: "load" });
  await page.waitForTimeout(9000);
  for (const texte of clics) {
    try {
      await page.getByText(new RegExp(`^${texte}$`, "i")).last().click({ timeout: 3000 });
      await page.waitForTimeout(1500);
    } catch {
      console.error("clic raté :", texte);
    }
  }
  await page.waitForTimeout(8000);
  await page.screenshot({ path: sortie });
  await navigateur.close();
})();
