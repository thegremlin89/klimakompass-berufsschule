#!/usr/bin/env node
// Prüft alle JSON-Dateien in data/ gegen das Datenmodell (docs/DATENMODELL.md).
// Aufruf im Hauptordner: node tools/pruefen.mjs
// Fehler brechen ab (Exit-Code 1), Warnungen sind Hinweise zum Nachsehen.

import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const WURZEL = join(dirname(fileURLToPath(import.meta.url)), '..');
const { ausgearbeitet, ideeDatei } = await import('../assets/js/impuls.js');
const DATA = join(WURZEL, 'data');
const STUFEN = ['explizit', 'direkt', 'indirekt'];
const STATUS = ['fertig', 'in-arbeit', 'geplant'];
const ID = /^[a-z0-9]+(-[a-z0-9]+)*$/;

const fehler = [];
const warnungen = [];
let datei = '';
const F = (ort, text) => fehler.push(`${datei}: ${ort ? ort + ': ' : ''}${text}`);
const W = (ort, text) => warnungen.push(`${datei}: ${ort ? ort + ': ' : ''}${text}`);

function lesen(pfad) {
  datei = pfad.replace(WURZEL + '/', '');
  if (!existsSync(pfad)) {
    F('', 'Datei fehlt.');
    return null;
  }
  try {
    return JSON.parse(readFileSync(pfad, 'utf8'));
  } catch (e) {
    F('', `kein gültiges JSON (${e.message}). Häufige Ursachen: fehlendes Komma, Komma nach dem letzten Eintrag, gerade Anführungszeichen im Text.`);
    return null;
  }
}

const istText = (v) => typeof v === 'string' && v.trim() !== '';
function text(o, feld, ort, pflicht = true) {
  if (o[feld] === undefined || o[feld] === null || o[feld] === '') {
    if (pflicht) F(ort, `Feld "${feld}" fehlt oder ist leer.`);
    return false;
  }
  if (typeof o[feld] !== 'string') {
    F(ort, `Feld "${feld}" muss Text sein.`);
    return false;
  }
  return true;
}
function liste(o, feld, ort, pflicht = true) {
  if (o[feld] === undefined) {
    if (pflicht) F(ort, `Feld "${feld}" fehlt (leere Liste [] ist erlaubt).`);
    return [];
  }
  if (!Array.isArray(o[feld])) {
    F(ort, `Feld "${feld}" muss eine Liste [...] sein.`);
    return [];
  }
  return o[feld];
}
function zahl(o, feld, ort, { pflicht = false, nullOk = false } = {}) {
  const v = o[feld];
  if (v === undefined) {
    if (pflicht) F(ort, `Feld "${feld}" fehlt.`);
    return;
  }
  if (v === null) {
    if (!nullOk) F(ort, `Feld "${feld}" darf nicht null sein.`);
    return;
  }
  if (typeof v !== 'number' || v < 0) F(ort, `Feld "${feld}" muss eine Zahl ab 0 sein (ist ${JSON.stringify(v)}).`);
}

// Stilregel aus CLAUDE.md: keine Gedankenstriche.
function stil(wert, ort) {
  if (typeof wert === 'string') {
    const m = /[–—]|\s-\s/.exec(wert);
    if (m) W(ort, `enthält einen Gedankenstrich. Bitte Komma, Klammer oder neuen Satz verwenden: "…${wert.slice(Math.max(0, m.index - 30), m.index + 30)}…"`);
  } else if (Array.isArray(wert)) wert.forEach((v, i) => stil(v, `${ort}[${i}]`));
  else if (wert && typeof wert === 'object') for (const [k, v] of Object.entries(wert)) if (k !== 'url') stil(v, ort ? `${ort}.${k}` : k);
}

function bezug(b, ort) {
  if (!b || typeof b !== 'object') return F(ort, 'muss ein Objekt {...} sein.');
  if (!STUFEN.includes(b.stufe)) F(ort, `"stufe" muss explizit, direkt oder indirekt sein (ist ${JSON.stringify(b.stufe)}).`);
  text(b, 'thema', ort);
  text(b, 'text', ort);
  if (b.zitat !== undefined && typeof b.zitat !== 'boolean') F(ort, '"zitat" muss true oder false sein.');
  if (!istText(b.fundstelle)) F(ort, 'Feld "fundstelle" fehlt. Jeder Bezug braucht eine Stelle im Plan.');
  if (b.zitat && b.text && b.text.length > 300) W(ort, 'Zitat ist sehr lang. Zitate kurz halten.');
  if (b.sdg === undefined) W(ort, 'hat kein "sdg" (Ziele für nachhaltige Entwicklung, für den Filter).');
  else if (!Array.isArray(b.sdg) || !b.sdg.length || b.sdg.some((s) => !Number.isInteger(s) || s < 1 || s > 17)) F(ort, '"sdg" muss eine Liste von Zahlen 1 bis 17 sein.');
}

// Ausarbeitung einer Idee (Stundenablauf), alle Felder optional. Siehe docs/DATENMODELL.md.
const GK_STUFEN = ['thematisiert', 'gefoerdert', 'ueberpruefbar'];
// Teilkompetenzen, die sich nach der BNE-Box höchstens fördern, aber nicht überprüfen lassen.
const GK_NICHT_PRUEFBAR = [5, 6, 7, 10, 11];
function textListe(i, f, ort) {
  liste(i, f, ort, false).forEach((z, k) => { if (!istText(z)) F(`${ort}.${f}[${k}]`, 'muss Text sein.'); });
}
function ausarbeitung(i, ort) {
  if (ausgearbeitet(i) && !existsSync(join(WURZEL, ideeDatei(i.titel))))
    W(ort, `PDF ${ideeDatei(i.titel)} fehlt. node tools/ideen-pdf.cjs ausführen.`);
  text(i, 'leitfrage', ort, false);
  text(i, 'ergebnis', ort, false);
  textListe(i, 'ziele', ort);
  textListe(i, 'erfolgskriterien', ort);
  const phasen = liste(i, 'ablauf', ort, false);
  phasen.forEach((a, k) => {
    const o = `${ort}.ablauf[${k}]`;
    text(a, 'phase', o);
    text(a, 'text', o);
    text(a, 'sozialform', o, false);
    if (a.min !== undefined && (!Number.isInteger(a.min) || a.min < 1)) F(o, '"min" muss eine ganze Zahl in Minuten sein.');
  });
  const summe = phasen.reduce((s, a) => s + (Number.isInteger(a.min) ? a.min : 0), 0);
  if (summe && i.dauer) {
    const ue = Number((i.dauer.match(/(\d+)\s*UE/) || [])[1]);
    if (ue && summe !== ue * 45) W(ort, `Ablauf ergibt ${summe} Minuten, "dauer" nennt ${ue} UE (${ue * 45} Minuten).`);
  }
  if (i.zwischencheck !== undefined) {
    const o = `${ort}.zwischencheck`;
    text(i.zwischencheck, 'phase', o);
    text(i.zwischencheck, 'text', o);
    text(i.zwischencheck, 'dann', o, false);
    if (!phasen.some((a) => a.phase === i.zwischencheck.phase)) F(o, `"phase" ${JSON.stringify(i.zwischencheck.phase)} kommt im Ablauf nicht vor.`);
  }
  if (Array.isArray(i.material) || i.material === undefined) textListe(i, 'material', ort);
  else if (typeof i.material === 'object') {
    textListe(i.material, 'vorhanden', `${ort}.material`);
    textListe(i.material, 'vorbereiten', `${ort}.material`);
  } else F(ort, '"material" muss eine Liste oder {vorhanden, vorbereiten} sein.');
  liste(i, 'fehlvorstellungen', ort, false).forEach((f, k) => {
    text(f, 'vorstellung', `${ort}.fehlvorstellungen[${k}]`);
    text(f, 'klaerung', `${ort}.fehlvorstellungen[${k}]`);
  });
  if (i.wirkung !== undefined) {
    if (!i.wirkung || typeof i.wirkung !== 'object' || Array.isArray(i.wirkung)) F(ort, '"wirkung" muss {an, text} sein.');
    else {
      text(i.wirkung, 'text', `${ort}.wirkung`);
      text(i.wirkung, 'an', `${ort}.wirkung`, false);
    }
  }
  if (i.anregung !== undefined) {
    if (!i.anregung || typeof i.anregung !== 'object' || Array.isArray(i.anregung)) F(ort, '"anregung" muss {titel, von, url} sein.');
    else {
      text(i.anregung, 'titel', `${ort}.anregung`);
      text(i.anregung, 'von', `${ort}.anregung`, false);
      text(i.anregung, 'url', `${ort}.anregung`, false);
      if (i.anregung.url && !/^https:\/\//.test(i.anregung.url)) F(`${ort}.anregung`, '"url" muss mit https:// beginnen.');
    }
  }
  if (i.aufgabe !== undefined) {
    text(i.aufgabe, 'text', `${ort}.aufgabe`);
    text(i.aufgabe, 'erwartung', `${ort}.aufgabe`, false);
  }
  const gk = liste(i, 'gestaltungskompetenz', ort, false);
  if (gk.length > 2) W(ort, 'mehr als zwei Teilkompetenzen der Gestaltungskompetenz. Lieber wenige, die wirklich gefördert werden.');
  gk.forEach((g, k) => {
    const o = `${ort}.gestaltungskompetenz[${k}]`;
    if (!Number.isInteger(g.nr) || g.nr < 1 || g.nr > 12) F(o, '"nr" muss 1 bis 12 sein.');
    if (!GK_STUFEN.includes(g.stufe)) F(o, `"stufe" muss ${GK_STUFEN.join(', ')} sein.`);
    if (g.stufe === 'ueberpruefbar' && GK_NICHT_PRUEFBAR.includes(g.nr)) W(o, `Teilkompetenz ${g.nr} lässt sich kaum überprüfen, höchstens "gefoerdert".`);
    text(g, 'lern', o, false);
  });
}

function idee(i, ort, nrs, reihenfolge, eigenePos) {
  if (!i || typeof i !== 'object') return F(ort, 'muss ein Objekt {...} sein.');
  text(i, 'titel', ort);
  text(i, 'beschreibung', ort);
  text(i, 'dauer', ort, false);
  for (const [k, n] of liste(i, 'baut_auf', ort, false).entries()) {
    if (!nrs.has(n)) F(`${ort}.baut_auf[${k}]`, `Lernfeld ${n} gibt es in diesem Beruf nicht.`);
    else if (reihenfolge && reihenfolge.get(n) > eigenePos)
      W(`${ort}.baut_auf[${k}]`, `verweist auf LF ${n}, das im Verlauf erst später beginnt. Unterrichtsideen sollen auf frühere Lernfelder aufbauen.`);
  }
  ausarbeitung(i, ort);
  for (const [k, s] of liste(i, 'sdg', ort, false).entries()) if (!Number.isInteger(s) || s < 1 || s > 17) F(`${ort}.sdg[${k}]`, `SDG muss eine Zahl von 1 bis 17 sein (ist ${JSON.stringify(s)}).`);
}

function lernfelder(lfs, ort0, { jgstIds, fachIds, nrsAlle }) {
  // Position im Verlauf: Index des ersten Eintrags je Lernfeld, bei Teilen der jeweilige Eintrag.
  const erstePos = new Map();
  lfs.forEach((lf, i) => { if (lf && !erstePos.has(lf.nr)) erstePos.set(lf.nr, i); });
  const gesehen = new Set();
  lfs.forEach((lf, i) => {
    const ort = `${ort0}[${i}] (LF ${lf?.nr ?? '?'}${lf?.teil ? ` Teil ${lf.teil}` : ''})`;
    if (!lf || typeof lf !== 'object') return F(ort, 'muss ein Objekt {...} sein.');
    if (!Number.isInteger(lf.nr) || lf.nr < 1) F(ort, '"nr" muss eine ganze Zahl ab 1 sein.');
    text(lf, 'titel', ort);
    if (!jgstIds.has(lf.jgst)) F(ort, `"jgst" ${JSON.stringify(lf.jgst)} steht nicht in "jahrgangsstufen".`);
    if (lf.ausstehend) {
      if (lf.ausstehend !== true) F(ort, '"ausstehend" muss true sein oder fehlen.');
      if ((lf.bezuege || []).length) F(ort, 'ein ausstehendes Lernfeld darf keine Bezüge haben.');
      if (lf.fach != null && !fachIds.has(lf.fach)) F(ort, `"fach" ${JSON.stringify(lf.fach)} steht nicht in "faecher".`);
    } else {
      if (!fachIds.has(lf.fach)) F(ort, `"fach" ${JSON.stringify(lf.fach)} steht nicht in "faecher".`);
      zahl(lf, 'stunden', ort, { pflicht: true });
      zahl(lf, 'fpl', ort, { nullOk: true });
      if (lf.fpl === undefined) W(ort, '"fpl" fehlt. Wenn der Plan keinen Wert ausweist, null eintragen.');
      if (typeof lf.fpl === 'number' && typeof lf.stunden === 'number' && lf.fpl > lf.stunden) F(ort, '"fpl" ist größer als "stunden".');
      text(lf, 'fundstelle', ort);
      text(lf, 'kompetenz', ort);
    }
    const schluessel = `${lf.nr}-${lf.teil || 0}`;
    if (gesehen.has(schluessel)) F(ort, `LF ${lf.nr}${lf.teil ? ` Teil ${lf.teil}` : ''} kommt doppelt vor.`);
    gesehen.add(schluessel);
    if (lf.teil !== undefined && (!Number.isInteger(lf.teil) || lf.teil < 1)) F(ort, '"teil" muss 1, 2, ... sein.');
    liste(lf, 'bezuege', ort).forEach((b, k) => bezug(b, `${ort}.bezuege[${k}]`));
    liste(lf, 'ideen', ort).forEach((d, k) => idee(d, `${ort}.ideen[${k}]`, nrsAlle, erstePos, i));
    // Zuordnung der Ideen zu den Bezügen desselben Eintrags (Feld "zu" mit dem Thema des Bezugs).
    const themen = (lf.bezuege || []).map((b) => b?.thema);
    if (new Set(themen).size !== themen.length) F(ort, 'zwei Bezüge haben dasselbe "thema". Für "zu" müssen die Themen eindeutig sein.');
    const zugeordnet = new Set();
    (lf.ideen || []).forEach((d, k) => {
      const o = `${ort}.ideen[${k}]`;
      const zu = liste(d, 'zu', o, false);
      zu.forEach((t, n) => { if (!themen.includes(t)) F(`${o}.zu[${n}]`, `kein Bezug mit dem Thema ${JSON.stringify(t)} in diesem Lernfeld.`); else zugeordnet.add(t); });
      if (themen.length && !zu.length) W(o, `Idee "${d?.titel}" ist keinem Bezug zugeordnet (Feld "zu").`);
    });
    // Bei aufgeteilten Lernfeldern genügt eine Idee zum selben Thema im anderen Teil.
    const andererTeil = (t) => lf.teil && lfs.some((x) => x !== lf && x?.nr === lf.nr && (x.ideen || []).some((d) => (d?.zu || []).includes(t)));
    if ((lf.ideen || []).length) for (const t of themen) if (!zugeordnet.has(t) && !andererTeil(t)) W(ort, `Bezug "${t}" hat keine Unterrichtsidee.`);
    if (lf.hinweis !== undefined && typeof lf.hinweis !== 'string') F(ort, '"hinweis" muss Text sein.');
  });
  // Aufgeteilte Lernfelder: Teile vollständig und mit gleichem Titel.
  const nachNr = new Map();
  for (const lf of lfs) if (lf) nachNr.set(lf.nr, [...(nachNr.get(lf.nr) || []), lf]);
  for (const [nr, teile] of nachNr) {
    if (teile.length > 1) {
      const t = teile.map((x) => x.teil).sort();
      if (t.some((x, k) => x !== k + 1)) F(ort0, `LF ${nr} steht ${teile.length}-mal drin, braucht dann "teil": 1, 2, ... (ist ${JSON.stringify(t)}).`);
      if (new Set(teile.map((x) => x.titel)).size > 1) W(ort0, `LF ${nr}: die Teile haben unterschiedliche Titel.`);
    } else if (teile[0].teil) W(ort0, `LF ${nr} hat "teil", aber nur einen Eintrag.`);
  }
}

function stundentafel(t, ort) {
  if (!t) return W(ort, 'keine Stundentafel erfasst.');
  // Berufsgrundschuljahre haben nur Vollzeitunterricht, sonst Teilzeit und Block.
  for (const form of t.vollzeit ? ['vollzeit'] : ['teilzeit', 'block']) {
    const d = t[form];
    if (!d) { W(ort, `Stundentafel "${form}" fehlt.`); continue; }
    const sp = liste(d, 'spalten', `${ort}.${form}`);
    liste(d, 'zeilen', `${ort}.${form}`).forEach((z, k) => {
      const o = `${ort}.${form}.zeilen[${k}]`;
      text(z, 'fach', o);
      const w = liste(z, 'werte', o);
      if (w.length !== sp.length) F(o, `${w.length} Werte, aber ${sp.length} Spalten.`);
      w.forEach((x, n) => { if (typeof x !== 'number') F(`${o}.werte[${n}]`, 'muss eine Zahl sein.'); });
    });
  }
}

function quellen(q, ort) {
  q.forEach((x, k) => {
    const o = `${ort}[${k}]`;
    text(x, 'titel', o);
    text(x, 'kuerzel', o, false);
    if (x.url && !/^https?:\/\//.test(x.url)) F(o, '"url" muss mit http:// oder https:// beginnen.');
    if (!x.url) W(o, `keine URL für "${x.kuerzel || x.titel}".`);
  });
}

function berufPruefen(pfad, eintrag, vz) {
  const b = lesen(pfad);
  if (!b) return;
  stil(b, '');
  if (b.id !== eintrag.id) F('id', `"${b.id}" passt nicht zum Eintrag "${eintrag.id}" in berufe.json.`);
  if (b.name !== eintrag.name) W('name', `weicht von berufe.json ab ("${eintrag.name}").`);
  if (b.berufsfeld !== eintrag.berufsfeld) F('berufsfeld', `"${b.berufsfeld}" passt nicht zu berufe.json ("${eintrag.berufsfeld}").`);
  zahl(b, 'dauer_monate', '', { pflicht: true });
  text(b, 'stand', '');
  text(b, 'einleitung', '', false) || W('einleitung', 'fehlt.');
  if (typeof b.standardberufsbildposition_nachhaltigkeit !== 'boolean') F('standardberufsbildposition_nachhaltigkeit', 'muss true oder false sein.');
  quellen(liste(b, 'quellen', ''), 'quellen');
  const jg = liste(b, 'jahrgangsstufen', '');
  const jgstIds = new Set(jg.map((j) => j.id));
  jg.forEach((j, k) => { text(j, 'id', `jahrgangsstufen[${k}]`); text(j, 'name', `jahrgangsstufen[${k}]`); });
  let faecher = liste(b, 'faecher', '');
  faecher.forEach((f, k) => { text(f, 'id', `faecher[${k}]`); text(f, 'name', `faecher[${k}]`); });
  stundentafel(b.stundentafel, 'stundentafel');
  liste(b, 'uebergreifend', '', false).forEach((x, k) => bezug(x, `uebergreifend[${k}]`));

  // Gemeinsame Grundstufe (Jgst. 10) des Berufsfelds: Fächer und Lernfeldnummern mitzählen.
  const feld = vz.berufsfelder.find((f) => f.id === b.berufsfeld);
  const gs = 'grundstufe' in eintrag ? eintrag.grundstufe : feld?.grundstufe;
  let gsLfs = [];
  if (gs) {
    const g = grundstufen.get(gs);
    if (g) {
      faecher = [...faecher, ...(g.faecher || [])];
      if (!b.lernfelder?.some((lf) => lf.jgst === '10' && !lf.ausstehend)) gsLfs = g.lernfelder || [];
    }
  }
  const lfs = liste(b, 'lernfelder', '');
  datei = pfad.replace(WURZEL + '/', '');
  const nrsAlle = new Set([...lfs, ...gsLfs].map((lf) => lf?.nr));
  lernfelder(lfs, 'lernfelder', { jgstIds, fachIds: new Set(faecher.map((f) => f.id)), nrsAlle });
  if (!lfs.some((lf) => (lf.bezuege || []).length)) W('lernfelder', 'kein Lernfeld hat einen Bezug.');
}

const grundstufen = new Map();
function grundstufePruefen(pfad, rel) {
  const g = lesen(pfad);
  if (!g) return;
  stil(g, '');
  text(g, 'titel', '');
  text(g, 'berufsfeld', '');
  quellen(liste(g, 'quellen', ''), 'quellen');
  const faecher = liste(g, 'faecher', '');
  if (g.stundentafel) {
    const t = g.stundentafel;
    const sp = liste(t, 'spalten', 'stundentafel');
    liste(t, 'zeilen', 'stundentafel').forEach((z, k) => {
      const o = `stundentafel.zeilen[${k}]`;
      text(z, 'fach', o);
      const w = liste(z, 'werte', o);
      if (w.length !== sp.length) F(o, `${w.length} Werte, aber ${sp.length} Spalten.`);
      w.forEach((x, n) => { if (typeof x !== 'number') F(`${o}.werte[${n}]`, 'muss eine Zahl sein.'); });
    });
  } else W('stundentafel', 'keine Stundentafel der Grundstufe erfasst.');
  liste(g, 'uebergreifend', '', false).forEach((x, k) => bezug(x, `uebergreifend[${k}]`));
  const lfs = liste(g, 'lernfelder', '');
  for (const [k, lf] of lfs.entries()) if (lf.jgst !== '10') F(`lernfelder[${k}]`, 'in der Grundstufe muss "jgst" "10" sein.');
  lernfelder(lfs, 'lernfelder', { jgstIds: new Set(['10']), fachIds: new Set(faecher.map((f) => f.id)), nrsAlle: new Set(lfs.map((lf) => lf.nr)) });
  grundstufen.set(rel, g);
}

function gemeinsamPruefen() {
  const g = lesen(join(DATA, 'gemeinsam.json'));
  if (!g) return;
  stil(g, '');
  if (g.bildungsauftrag) {
    if (!STUFEN.includes(g.bildungsauftrag.stufe)) F('bildungsauftrag', '"stufe" fehlt oder ist ungültig.');
    text(g.bildungsauftrag, 'text', 'bildungsauftrag');
    text(g.bildungsauftrag, 'fundstelle', 'bildungsauftrag');
  }
  liste(g, 'rechtsgrundlagen', '', false).forEach((x, k) => {
    bezug(x, `rechtsgrundlagen[${k}]`);
    if (x.url && !/^https:\/\//.test(x.url)) F(`rechtsgrundlagen[${k}]`, '"url" muss mit https:// beginnen.');
  });
  const s = g.standardberufsbildposition;
  if (!s) F('', '"standardberufsbildposition" fehlt.');
  else {
    text(s, 'titel', 'standardberufsbildposition');
    liste(s, 'lernziele', 'standardberufsbildposition').forEach((z, k) => { if (!istText(z)) F(`standardberufsbildposition.lernziele[${k}]`, 'muss Text sein.'); });
    if (s.geprueft === false) W('standardberufsbildposition', 'noch nicht geprüft ("geprueft": false).');
  }
  const faecher = [];
  liste(g, 'allgemeinbildung', '').forEach((f, k) => {
    const o = `allgemeinbildung[${k}]`;
    text(f, 'fach', o);
    if (f.datei !== undefined) {
      if (!istText(f.id) || !ID.test(f.id)) F(o, 'Mit "datei" braucht das Fach eine "id" aus Kleinbuchstaben, Ziffern und Bindestrichen.');
      else faecher.push(f);
    }
    liste(f, 'bezuege', o).forEach((x, n) => bezug(x, `${o}.bezuege[${n}]`));
    liste(f, 'ideen', o, false).forEach((x, n) => idee(x, `${o}.ideen[${n}]`, new Set(), null, 0));
  });
  return faecher;
}

// Allgemeinbildendes Fach mit eigenem Lehrplan (data/faecher/<id>.json), Module statt Lernfelder.
function fachPruefen(eintrag) {
  const f = lesen(join(DATA, eintrag.datei));
  if (!f) return;
  stil(f, '');
  if (f.id !== eintrag.id) F('id', `muss "${eintrag.id}" sein wie in gemeinsam.json.`);
  text(f, 'name', '');
  liste(f, 'quellen', '').forEach((q, k) => text(q, 'titel', `quellen[${k}]`));
  liste(f, 'uebergreifend', '', false).forEach((x, k) => bezug(x, `uebergreifend[${k}]`));
  const jg = new Set(liste(f, 'jahrgangsstufen', '').map((j, k) => (text(j, 'id', `jahrgangsstufen[${k}]`), text(j, 'name', `jahrgangsstufen[${k}]`), j.id)));
  const module = liste(f, 'module', '');
  const nrs = new Set();
  const pos = new Map();
  module.forEach((m, k) => {
    const o = `module[${k}] (${m.nr || '?'})`;
    if (text(m, 'nr', o)) {
      if (nrs.has(m.nr)) F(o, `Modul ${m.nr} doppelt.`);
      nrs.add(m.nr);
      pos.set(m.nr, k);
    }
    text(m, 'titel', o);
    text(m, 'bereich', o);
    text(m, 'fundstelle', o);
    if (!jg.has(m.jgst)) F(o, `"jgst" ${JSON.stringify(m.jgst)} steht nicht in "jahrgangsstufen".`);
    if (!['P', 'W'].includes(m.art)) F(o, '"art" muss P (Pflichtmodul) oder W (Wahlmodul) sein.');
    zahl(m, 'stunden', o, { pflicht: true, nullOk: true });
  });
  module.forEach((m, k) => {
    const o = `module[${k}] (${m.nr || '?'})`;
    const bz = liste(m, 'bezuege', o);
    bz.forEach((x, n) => bezug(x, `${o}.bezuege[${n}]`));
    const themen = new Set(bz.map((x) => x.thema));
    const ideen = liste(m, 'ideen', o, false);
    ideen.forEach((i, n) => {
      const oi = `${o}.ideen[${n}]`;
      idee(i, oi, nrs, pos, k);
      const zu = liste(i, 'zu', oi, false);
      if (!zu.length) W(oi, 'hat kein "zu" (Thema des Bezugs).');
      zu.forEach((t) => { if (!themen.has(t)) F(oi, `"zu" nennt "${t}", diesen Bezug gibt es im Modul nicht.`); });
    });
    bz.forEach((x) => { if (!ideen.some((i) => (i.zu || []).includes(x.thema))) W(o, `Bezug "${x.thema}" hat keine Unterrichtsidee.`); });
  });
}

// Ablauf
const vz = lesen(join(DATA, 'berufe.json'));
if (vz) {
  stil(vz, '');
  text(vz, 'stand', '');
  const felder = liste(vz, 'berufsfelder', '');
  const feldIds = new Set();
  felder.forEach((f, k) => {
    const o = `berufsfelder[${k}]`;
    if (text(f, 'id', o) && !ID.test(f.id)) F(o, `id "${f.id}" bitte nur aus Kleinbuchstaben, Ziffern und Bindestrichen.`);
    text(f, 'name', o);
    if (feldIds.has(f.id)) F(o, `id "${f.id}" doppelt.`);
    feldIds.add(f.id);
    if (f.grundstufe !== undefined && f.grundstufe !== null && !istText(f.grundstufe)) F(o, '"grundstufe" muss ein Pfad sein.');
  });
  const berufe = liste(vz, 'berufe', '');
  const ids = new Set();
  const dateien = new Set();
  berufe.forEach((b, k) => {
    const o = `berufe[${k}] (${b.id || '?'})`;
    if (text(b, 'id', o) && !ID.test(b.id)) F(o, `id "${b.id}" bitte nur aus Kleinbuchstaben, Ziffern und Bindestrichen (wird Teil der Adresse).`);
    if (ids.has(b.id)) F(o, `id "${b.id}" doppelt.`);
    ids.add(b.id);
    text(b, 'name', o);
    if (!feldIds.has(b.berufsfeld)) F(o, `Berufsfeld "${b.berufsfeld}" steht nicht in "berufsfelder".`);
    if (!STATUS.includes(b.status)) F(o, `"status" muss fertig, in-arbeit oder geplant sein (ist ${JSON.stringify(b.status)}).`);
    if (b.status !== 'geplant') {
      if (!text(b, 'datei', o)) return;
      if (b.datei.startsWith('/') || b.datei.startsWith('data/')) F(o, `"datei" relativ zu data/ angeben, zum Beispiel "berufe/${b.id}.json".`);
      dateien.add(b.datei);
    }
  });
  const pfadeGs = new Set([...felder.map((f) => f.grundstufe), ...berufe.map((b) => b.grundstufe)].filter(Boolean));
  for (const p of pfadeGs) grundstufePruefen(join(DATA, p), p);
  for (const b of berufe) if (b.status !== 'geplant' && istText(b.datei)) berufPruefen(join(DATA, b.datei), b, vz);
  datei = 'data/berufe';
  for (const f of readdirSync(join(DATA, 'berufe'))) if (f.endsWith('.json') && !dateien.has(`berufe/${f}`)) W(f, 'liegt in data/berufe/, steht aber nicht in berufe.json.');
}
(gemeinsamPruefen() || []).forEach(fachPruefen);

for (const w of warnungen) console.log(`  Hinweis  ${w}`);
for (const f of fehler) console.log(`  FEHLER   ${f}`);
console.log(fehler.length ? `\n${fehler.length} Fehler, ${warnungen.length} Hinweise. Bitte die Fehler beheben.` : `\nAlles in Ordnung (${warnungen.length} Hinweise).`);
process.exit(fehler.length ? 1 : 0);
