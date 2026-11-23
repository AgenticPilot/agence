#!/usr/bin/env node
// Mémoire longue des agents Paperclip (organisations Agence et Perso, dépôt paperclip-commun).
//
// Un espace multi-agent se reconnaît à un dossier « commun » : chaque agent a sa
// racine à côté, écrit la sienne, lit commun/ + la sienne, et partage le journal.
//
//   pro/commun/MEMORY.md     socle transverse, lu par tous
//   pro/<agent>/MEMORY.md    faits propres à un métier
//   pro/journal/             notes datées, sans limite, jamais chargé au réveil
//   pro/reference/<sujet>.md savoir durable et ponctuel, jamais chargé, trouvé par chercher
//
// MEMOIRE_RACINE désigne la racine à écrire, obligatoire. Une racine sans commun/
// à côté se comporte comme un dossier unique.
//
// Lire la mémoire d'un confrère : pointer MEMOIRE_RACINE sur son dossier.
// Toute écriture passe par ce script, jamais à la main.

import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync, copyFileSync } from 'node:fs'
import { join, dirname, basename } from 'node:path'
import { spawnSync } from 'node:child_process'

const RACINE = process.env.MEMOIRE_RACINE
if (!RACINE) {
  console.error('MEMOIRE_RACINE manquant : MEMOIRE_RACINE=<espace>/<agent> memoire.mjs lire')
  process.exit(1)
}
const FICHIER = join(RACINE, 'MEMORY.md')

// L'espace est le dossier qui porte commun/ et journal/ ; null hors multi-agent.
const PARENT = dirname(RACINE)
const ESPACE = existsSync(join(PARENT, 'commun')) ? PARENT : null
const COMMUN = ESPACE && basename(RACINE) !== 'commun' ? join(ESPACE, 'commun', 'MEMORY.md') : null
const JOURNAL = join(ESPACE ?? RACINE, 'journal')
const REFERENCE = ESPACE ? join(ESPACE, 'reference') : null
const SEP = '\n§\n'

// 6 ko par dossier dans un espace multi-agent, où chaque réveil charge commun/ +
// sa propre mémoire ; 10 ko pour un dossier unique.
const PLAFOND_OCTETS = ESPACE ? 6000 : 10000
const PLAFOND_FAIT = 400

const lireFichier = (chemin) => {
  if (!existsSync(chemin)) return []
  return readFileSync(chemin, 'utf8')
    .split(/\n§\n/)
    .map((f) => f.trim())
    .filter(Boolean)
}

const lireFaits = () => lireFichier(FICHIER)

const ecrireFaits = (faits) => {
  mkdirSync(RACINE, { recursive: true })
  if (existsSync(FICHIER)) copyFileSync(FICHIER, `${FICHIER}.bak-${aujourdhui()}`)
  writeFileSync(FICHIER, faits.join(SEP) + '\n', 'utf8')
}

const aujourdhui = () => new Date().toLocaleDateString('fr-CA', { timeZone: 'Europe/Paris' })

const taille = (faits) => Buffer.byteLength(faits.join(SEP), 'utf8')

// Un § seul sur sa ligne est le séparateur : il couperait le fait en deux au relire.
const separateurDansLeTexte = (texte) => /(^|\n)§(\n|$)/.test(texte)

const alerteTaille = (faits) => {
  const o = taille(faits)
  if (o > PLAFOND_OCTETS) {
    console.error(`\n⚠ ${o} octets pour ${faits.length} faits — au-dessus du plafond de ${PLAFOND_OCTETS}.`)
    console.error('  Ce fichier entre dans le contexte de chaque réveil. Condensez ou déplacez vers le journal.')
  }
}

const commandes = {
  lire() {
    if (COMMUN) {
      const socle = lireFichier(COMMUN)
      console.log(`## commun — ${socle.length} faits, ${taille(socle)} octets (lecture seule ici)\n`)
      socle.forEach((f, i) => console.log(`[C${i + 1}] ${f}\n`))
    }
    const faits = lireFaits()
    console.log(`## ${basename(RACINE)} — ${faits.length} faits, ${taille(faits)} octets (plafond ${PLAFOND_OCTETS})\n`)
    faits.forEach((f, i) => console.log(`[${i + 1}] ${f}\n`))
    alerteTaille(faits)
  },

  ajouter(...mots) {
    const texte = mots.join(' ').trim()
    if (!texte) return erreur('ajouter "<fait en une phrase>"')
    if (texte.length > PLAFOND_FAIT) {
      return erreur(
        `Fait de ${texte.length} caractères, plafond ${PLAFOND_FAIT}. Un fait = une phrase. Le détail va dans le journal.`,
      )
    }
    if (separateurDansLeTexte(texte)) return erreur('Un § seul sur sa ligne est le séparateur de faits. Reformulez.')
    const faits = lireFaits()
    const doublon = faits.find((f) => f.toLowerCase() === texte.toLowerCase())
    if (doublon) return erreur('Ce fait est déjà enregistré.')
    if (taille([...faits, texte]) > PLAFOND_OCTETS) {
      return erreur(
        `Plafond de ${PLAFOND_OCTETS} octets atteint : fait refusé. Condensez un fait existant (remplacer), retirez-en un devenu faux (oublier), ou notez le détail dans le journal.`,
      )
    }
    faits.push(texte)
    ecrireFaits(faits)
    console.log(`Fait [${faits.length}] enregistré dans ${basename(RACINE)}.`)
    alerteTaille(faits)
  },

  remplacer(n, ...mots) {
    const i = Number(n) - 1
    const texte = mots.join(' ').trim()
    const faits = lireFaits()
    if (!(i >= 0 && i < faits.length)) return erreur(`Index hors bornes (1 à ${faits.length}).`)
    if (!texte) return erreur('remplacer <n> "<nouveau fait>"')
    if (texte.length > PLAFOND_FAIT) {
      return erreur(
        `Fait de ${texte.length} caractères, plafond ${PLAFOND_FAIT}. Un fait = une phrase. Le détail va dans le journal.`,
      )
    }
    if (separateurDansLeTexte(texte)) return erreur('Un § seul sur sa ligne est le séparateur de faits. Reformulez.')
    console.log(`Ancien : ${faits[i]}`)
    faits[i] = texte
    ecrireFaits(faits)
    console.log(`Nouveau : ${texte}`)
    alerteTaille(faits)
  },

  oublier(n) {
    const i = Number(n) - 1
    const faits = lireFaits()
    if (!(i >= 0 && i < faits.length)) return erreur(`Index hors bornes (1 à ${faits.length}).`)
    const [retire] = faits.splice(i, 1)
    ecrireFaits(faits)
    console.log(`Oublié : ${retire}`)
  },

  chercher(...mots) {
    const motif = mots.join(' ').trim()
    if (!motif) return erreur('chercher <mot ou expression>')
    const re = new RegExp(motif, 'iu')

    if (COMMUN) {
      const socle = lireFichier(COMMUN).filter((f) => re.test(f))
      console.log(`## commun — ${socle.length} fait(s)\n`)
      socle.forEach((f) => console.log(`- ${f}\n`))
    }

    const faits = lireFaits().filter((f) => re.test(f))
    console.log(`## ${basename(RACINE)} — ${faits.length} fait(s)\n`)
    faits.forEach((f) => console.log(`- ${f}\n`))

    if (REFERENCE && existsSync(REFERENCE)) {
      let refs = 0
      for (const f of readdirSync(REFERENCE).filter((f) => f.endsWith('.md')).sort()) {
        readFileSync(join(REFERENCE, f), 'utf8').split('\n').forEach((l, i) => {
          if (!re.test(l)) return
          if (refs++ === 0) console.log('## reference\n')
          console.log(`reference/${f}:${i + 1}  ${l.trim()}`)
        })
      }
      if (refs) console.log('')
    }

    const fichiers = existsSync(JOURNAL) ? readdirSync(JOURNAL).filter((f) => f.endsWith('.md')).sort() : []
    let trouves = 0
    for (const f of fichiers) {
      const lignes = readFileSync(join(JOURNAL, f), 'utf8').split('\n')
      lignes.forEach((l, i) => {
        if (re.test(l)) {
          if (trouves === 0) console.log('## journal\n')
          console.log(`${f}:${i + 1}  ${l.trim()}`)
          trouves++
        }
      })
    }
    if (trouves === 0) console.log('## journal — aucune ligne\n')
  },

  journal(...mots) {
    const texte = mots.join(' ').trim()
    if (!texte) return erreur('journal "<note>"')
    mkdirSync(JOURNAL, { recursive: true })
    const chemin = join(JOURNAL, `${aujourdhui()}.md`)
    const heure = new Date().toLocaleTimeString('fr-FR', { timeZone: 'Europe/Paris', hour: '2-digit', minute: '2-digit' })
    const entete = existsSync(chemin) ? '' : `# ${aujourdhui()}\n\n`
    writeFileSync(chemin, `${entete}## ${heure}\n\n${texte}\n\n`, { flag: 'a' })
    console.log(`Noté dans ${chemin}`)
  },

  etat() {
    const faits = lireFaits()
    console.log(`${basename(RACINE).padEnd(10)}: ${faits.length} faits, ${taille(faits)} / ${PLAFOND_OCTETS} octets`)
    if (COMMUN) {
      const socle = lireFichier(COMMUN)
      console.log(`commun    : ${socle.length} faits, ${taille(socle)} / ${PLAFOND_OCTETS} octets (lu, pas écrit ici)`)
    }
    if (ESPACE) {
      const voisins = readdirSync(ESPACE, { withFileTypes: true })
        .filter((d) => d.isDirectory() && d.name !== 'journal')
        .map((d) => d.name)
        .sort()
      console.log(`espace    : ${ESPACE} — ${voisins.join(', ')}`)
    }
    const jours = existsSync(JOURNAL)
      ? readdirSync(JOURNAL).filter((f) => /^\d{4}-\d{2}-\d{2}\.md$/.test(f)).sort()
      : []
    console.log(`journal   : ${jours.length} jour(s)` + (jours.length ? ` — du ${jours[0].slice(0, -3)} au ${jours.at(-1).slice(0, -3)}` : ''))
    alerteTaille(faits)
  },
}

const erreur = (message) => {
  console.error(message)
  process.exitCode = 1
}

const [commande, ...args] = process.argv.slice(2)

if (!commande || !commandes[commande]) {
  console.log(`Mémoire longue — ${FICHIER}${COMMUN ? `\n            socle — ${COMMUN}` : ''}

  lire                        socle commun + vos faits, numérotés
  chercher <motif>            socle commun + vos faits + reference/ + journal
  journal "<note>"            note datée, commune à tous, sans limite de taille
  etat                        volume, plafond et dossiers voisins

  ajouter "<fait>"            un fait, ≤ ${PLAFOND_FAIT} caractères
  remplacer <n> "<fait>"      corrige un de VOS faits (numéro sans préfixe)
  oublier <n>                 retire un de VOS faits devenu faux

Chaque agent écrit sa propre racine, désignée par MEMOIRE_RACINE, et ne peut
écrire ni commun/ ni la mémoire d'un confrère. Les faits du socle sont affichés
préfixés [C] : ils se lisent ici, ils se modifient en pointant MEMOIRE_RACINE
sur commun/. Lire un confrère : MEMOIRE_RACINE=<espace>/<agent> … lire.

Règles. Un fait = une phrase vérifiable, datée si elle peut périmer. On corrige
un fait existant au lieu d'en empiler un second qui le contredit. Le détail, le
raisonnement et les relevés vont dans le journal, jamais dans MEMORY.md.`)
  process.exit(commande ? 1 : 0)
}

// Les commandes qui écrivent MEMORY.md se relancent sous un flock exclusif sur MEMORY.md.lock :
// deux agents qui écrivent en même temps ne perdent rien.
const ECRITURES = new Set(['ajouter', 'remplacer', 'oublier'])
if (ECRITURES.has(commande) && !process.env.MEMOIRE_VERROU) {
  mkdirSync(RACINE, { recursive: true })
  const { status } = spawnSync('/usr/bin/flock', ['-x', `${FICHIER}.lock`, process.execPath, process.argv[1], commande, ...args], {
    stdio: 'inherit',
    env: { ...process.env, MEMOIRE_VERROU: '1' },
  })
  process.exit(status ?? 1)
}

commandes[commande](...args)
