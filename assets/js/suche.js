// Volltextsuche über alle Berufe und allgemeinbildenden Fächer: Lernfelder, Module,
// Bezüge im Lehrplan und Unterrichtsideen. Die Daten werden erst bei der ersten Suche geladen.
import { verzeichnis, gemeinsam, beruf, fach, suchbegriffe } from './daten.js';

export const norm = (s) => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss');

let index = null;

const lfOrt = (lf) => `LF ${lf.nr}${lf.teil ? ` (Teil ${lf.teil})` : ''} ${lf.titel}`;
// Alle Texte einer Idee, auch Ablauf, Material und Aufgabe.
const ideeText = (i) => [
  i.titel, i.beschreibung, i.leitfrage, i.ergebnis, ...(i.zu || []), ...(i.ziele || []), ...(i.erfolgskriterien || []),
  ...(i.ablauf || []).map((p) => `${p.phase} ${p.text}`), i.zwischencheck?.text, i.wirkung?.an, i.wirkung?.text,
  ...(i.material?.vorhanden || []), ...(i.material?.vorbereiten || []),
  ...(i.fehlvorstellungen || []).map((f) => `${f.vorstellung} ${f.klaerung}`), i.aufgabe?.text, i.aufgabe?.erwartung,
].filter(Boolean).join(' ');
const bezugText = (bz) => [bz.thema, bz.text].join(' ');

async function aufbauen() {
  const [vz, g] = await Promise.all([verzeichnis(), gemeinsam()]);
  const eintraege = [];
  // Gleiche Lernfelder, Bezüge und Ideen in mehreren Berufen (etwa Einzelhandel und Verkäufer/-in) nur einmal, mit allen Fundorten.
  const schon = new Map();
  const wo = (stellen) => {
    const orte = [...new Set(stellen.map((x) => x.ort))];
    return orte.length === 1
      ? `${stellen.map((x) => x.quelle).join(', ')} · ${orte[0]}`
      : stellen.map((x) => `${x.quelle} · ${x.ort}`).join('; ');
  };
  const add = (e) => {
    const k = `${e.art}|${e.titel}|${e.text}`;
    const da = schon.get(k);
    if (da) {
      da.stellen.push({ quelle: e.quelle, ort: e.ort });
      da.wo = wo(da.stellen);
      da.textN += ` ${norm(`${e.quelle} ${e.ort}`)}`;
      return;
    }
    const neu = { ...e, stellen: [{ quelle: e.quelle, ort: e.ort }], titelN: norm(e.titel), textN: norm(`${e.titel} ${e.text} ${e.quelle} ${e.ort}`) };
    neu.wo = wo(neu.stellen);
    schon.set(k, neu);
    eintraege.push(neu);
  };
  const berufe = vz.berufe.filter((b) => b.datei && b.status !== 'geplant');
  const geladen = await Promise.all(berufe.map((e) => beruf(e.id).catch(() => null)));
  // Gemeinsame Lernfelder der Grundstufe nur einmal aufnehmen (beim ersten Beruf des Berufsfelds).
  const gesehen = new Set();
  for (const r of geladen) {
    if (!r) continue;
    const b = r.beruf;
    for (const lf of b.lernfelder) {
      if (lf.ausstehend) continue;
      const gs = b.grundstufe && lf.jgst === '10';
      const schluessel = gs ? `${b.grundstufe.pfad}|${lf.nr}|${lf.teil || 0}` : null;
      if (schluessel && gesehen.has(schluessel)) continue;
      if (schluessel) gesehen.add(schluessel);
      const quelle = gs ? `${b.grundstufe.titel || 'Grundstufe'} (alle Berufe des Berufsfelds)` : b.name;
      const basis = `#/beruf/${b.id}/lf/${lf.nr}`;
      add({ art: 'Lernfeld', titel: lf.titel, text: lf.kompetenz || '', quelle, ort: `LF ${lf.nr}${lf.teil ? ` (Teil ${lf.teil})` : ''}`, href: basis });
      (lf.bezuege || []).forEach((bz, n) => add({ art: 'Bezug im Lehrplan', titel: bz.thema, text: bezugText(bz), quelle, ort: lfOrt(lf), href: `${basis}?ziel=bezug-${lf.nr}-${lf.teil || 0}-${n}`, stufe: bz.stufe }));
      (lf.ideen || []).forEach((i, n) => add({ art: 'Unterrichtsidee', titel: i.titel, text: ideeText(i), quelle, ort: lfOrt(lf), href: `${basis}?ziel=idee-${lf.nr}-${lf.teil || 0}-${n}` }));
    }
  }
  for (const e of (g.allgemeinbildung || []).filter((x) => x.id && x.datei)) {
    const f = await fach(e.id).catch(() => null);
    if (!f) continue;
    for (const m of f.module || []) {
      const basis = `#/fach/${f.id}/modul/${m.nr}`;
      const ort = `Modul ${m.nr} ${m.titel}`;
      const mid = String(m.nr).replace(/\W/g, '-');
      add({ art: 'Modul', titel: m.titel, text: m.bereich || '', quelle: f.name, ort: `Modul ${m.nr}`, href: basis });
      (m.bezuege || []).forEach((bz, n) => add({ art: 'Bezug im Lehrplan', titel: bz.thema, text: bezugText(bz), quelle: f.name, ort, href: `${basis}?ziel=bezug-${mid}-${n}`, stufe: bz.stufe }));
      (m.ideen || []).forEach((i, n) => add({ art: 'Unterrichtsidee', titel: i.titel, text: ideeText(i), quelle: f.name, ort, href: `${basis}?ziel=idee-${String(m.nr).replace(/\./g, '-')}-${n}` }));
    }
  }
  return eintraege;
}

const RANG = { Unterrichtsidee: 0, 'Bezug im Lehrplan': 1, Lernfeld: 2, Modul: 2 };

// Einfache Wortform: häufige Endungen abschneiden, damit Plural und Beugung mitgefunden werden.
const stamm = (w) => {
  if (w.length < 6) return w;
  for (const e of ['innen', 'ungen', 'en', 'er', 'es', 'e', 'n', 's']) if (w.endsWith(e) && w.length - e.length >= 5) return w.slice(0, -e.length);
  return w;
};

let begriffe = null;
const begriffeLaden = () => (begriffe ||= suchbegriffe()
  .then((d) => (d.gruppen || []).map((g) => ({ wenn: g.wenn.map(norm), auch: g.auch.map((a) => ({ n: norm(a.replace(/\*$/, '')), zeige: a.replace(/\*$/, '…') })) })))
  .catch(() => []));

// Zu einem Suchwort die Varianten: Wortform und verwandte Begriffe aus data/suchbegriffe.json.
function varianten(w, gruppen) {
  const s = stamm(w);
  const verwandt = new Map();
  for (const g of gruppen) {
    if (g.wenn.some((k) => k === w || k === s || (k.length >= 5 && w.startsWith(k)))) g.auch.forEach((a) => verwandt.set(a.n, a.zeige));
  }
  verwandt.delete(w);
  verwandt.delete(s);
  return { eigen: [...new Set([w, s])], verwandt: [...verwandt.keys()], zeige: [...verwandt.values()] };
}

// Treffer: jedes Suchwort (oder ein verwandter Begriff) kommt vor. Gibt es so nichts, genügt ein Wort.
// Treffer mit dem eingegebenen Wort und Treffer im Titel stehen vorn.
// Ergebnis: { treffer, verwandt (zusätzlich gesuchte Begriffe), teilweise (nicht alle Wörter gefunden) }
export async function suchen(q) {
  const woerter = [...new Set(norm(q).split(/[\s,;]+/).filter((w) => w.length > 1))];
  if (!woerter.length) return { treffer: [], verwandt: [], teilweise: false };
  if (!index) index = aufbauen().catch((e) => ((index = null), Promise.reject(e)));
  const [alle, gruppen] = await Promise.all([index, begriffeLaden()]);
  const v = woerter.map((w) => varianten(w, gruppen));
  const bewerte = (e) => {
    let punkte = 0;
    let gefunden = 0;
    for (const x of v) {
      if (x.eigen.some((t) => e.titelN.includes(t))) punkte += 4;
      if (x.eigen.some((t) => e.textN.includes(t))) { punkte += 2; gefunden++; }
      else if (x.verwandt.some((t) => e.textN.includes(t))) { punkte += x.verwandt.some((t) => e.titelN.includes(t)) ? 2 : 1; gefunden++; }
    }
    return { e, punkte, gefunden };
  };
  const ordnen = (liste) => liste
    .sort((a, b) => b.gefunden - a.gefunden || b.punkte - a.punkte || RANG[a.e.art] - RANG[b.e.art] || a.e.titel.localeCompare(b.e.titel, 'de'))
    .map((x) => x.e);
  const bewertet = alle.map(bewerte);
  const voll = bewertet.filter((x) => x.gefunden === v.length);
  const verwandt = v.flatMap((x) => x.zeige);
  if (voll.length || v.length === 1) return { treffer: ordnen(voll), verwandt, teilweise: false };
  return { treffer: ordnen(bewertet.filter((x) => x.gefunden > 0)), verwandt, teilweise: true };
}

// Vorschläge beim Tippen: Wörter aus allen erfassten Texten (Lernfelder, Module, Bezüge,
// Unterrichtsideen, Berufe), die mit dem Getippten beginnen oder es enthalten.
let woerter = null;
const NICHT = new Set(['zwischen', 'beispielsweise', 'insbesondere', 'gegebenenfalls', 'mindestens', 'beziehungsweise', 'verschiedene', 'verschiedenen', 'unterschiedliche', 'unterschiedlichen', 'außerdem', 'gemeinsam', 'gemeinsame', 'gemeinsamen', 'anschließend', 'jeweiligen', 'entsprechend', 'entsprechende', 'entsprechenden']);

async function woerterAufbauen() {
  const [alle, vz] = await Promise.all([index, verzeichnis()]);
  const zaehl = new Map();
  const texte = [...alle.flatMap((e) => [e.titel, e.text]), ...vz.berufe.map((b) => b.name)];
  for (const t of texte) {
    for (const w of String(t || '').match(/[\p{L}][\p{L}\p{N}]*(?:-[\p{L}\p{N}]+)*/gu) || []) {
      if (w.length < 4) continue;
      const k = norm(w);
      let x = zaehl.get(k);
      if (!x) zaehl.set(k, (x = { k, n: 0, formen: new Map() }));
      x.n++;
      x.formen.set(w, (x.formen.get(w) || 0) + 1);
    }
  }
  // Gebeugte Formen (Pumpen, Abfälle, Antriebs) zur Grundform zählen, wenn es diese gibt.
  // Nur bei gleicher Wortart (Groß- oder Kleinschreibung), damit Wärme nicht unter warm verschwindet.
  const ENDUNGEN = ['ern', 'ens', 'en', 'er', 'es', 'ns', 'e', 'n', 's'];
  const gross = (x) => {
    x.form ||= [...x.formen].sort((a, b) => b[1] - a[1])[0][0];
    return x.form[0] !== x.form[0].toLowerCase();
  };
  for (const x of [...zaehl.values()].sort((a, b) => a.k.length - b.k.length)) {
    const basis = ENDUNGEN.map((e) => (x.k.endsWith(e) && x.k.length - e.length >= 4 ? zaehl.get(x.k.slice(0, -e.length)) : null))
      .find((b) => b && gross(b) === gross(x));
    if (basis) {
      basis.n += x.n;
      zaehl.delete(x.k);
    }
  }
  const liste = [];
  for (const x of zaehl.values()) {
    // Häufigste Schreibweise anzeigen. Großgeschrieben heißt in der Regel Substantiv (Fachbegriff).
    const istGross = gross(x);
    const form = x.form;
    // Kleingeschriebene Wörter nur, wenn sie lang sind (Funktionswörter wie „werden“ fallen so heraus).
    if (!istGross && (x.k.length < 8 || NICHT.has(form))) continue;
    if (NICHT.has(x.k)) continue;
    liste.push({ k: x.k, zeige: form, n: x.n, gross: istGross });
  }
  return liste;
}

// Gibt bis zu `max` Vorschläge für das letzte Wort der Eingabe zurück: [{ zeige, von, bis }]
// (von und bis markieren den getippten Teil im angezeigten Wort).
export async function vorschlaege(eingabe, max = 8) {
  const roh = String(eingabe).split(/[\s,;]+/).pop().toLowerCase();
  const teil = norm(roh);
  if (teil.length < 2) return [];
  if (!index) index = aufbauen().catch((e) => ((index = null), Promise.reject(e)));
  if (!woerter) woerter = woerterAufbauen().catch((e) => ((woerter = null), Promise.reject(e)));
  const liste = await woerter;
  const anfang = [];
  const innen = [];
  for (const w of liste) {
    if (w.k === teil) continue;
    const p = w.k.indexOf(teil);
    if (p === 0) anfang.push(w);
    else if (p > 0 && teil.length >= 3) innen.push({ ...w, p });
  }
  // Wörter, die genau so beginnen wie getippt (mit Umlaut: „Wär“ zuerst Wärme, dann Ware), stehen vorn.
  const genau = (w) => (w.zeige.toLowerCase().startsWith(roh) ? 1 : 0);
  const ord = (a, b) => (genau(b) - genau(a)) || (b.gross - a.gross) || (b.n - a.n) || a.zeige.localeCompare(b.zeige, 'de');
  anfang.sort(ord);
  innen.sort(ord);
  // Die Position im normierten Wort entspricht der im angezeigten Wort, solange keine ß vorkommen.
  const markiere = (w, p) => {
    const vor = norm(w.zeige.slice(0, p)).length === p && !/ß/.test(w.zeige);
    return { zeige: w.zeige, von: vor ? p : -1, bis: vor ? p + teil.length : -1 };
  };
  return [...anfang.map((w) => markiere(w, 0)), ...innen.map((w) => markiere(w, w.p))].slice(0, max);
}

// Daten im Voraus laden (zum Beispiel, sobald das Suchfeld den Fokus erhält).
export function vorladen() {
  if (!index) index = aufbauen().catch((e) => ((index = null), Promise.reject(e)));
  return index.catch(() => null);
}
