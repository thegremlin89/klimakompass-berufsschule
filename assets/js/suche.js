// Volltextsuche über alle Berufe und allgemeinbildenden Fächer: Lernfelder, Module,
// Bezüge im Lehrplan und Unterrichtsideen. Die Daten werden erst bei der ersten Suche geladen.
import { verzeichnis, gemeinsam, beruf, fach } from './daten.js';

export const norm = (s) => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss');

let index = null;

const lfOrt = (lf) => `LF ${lf.nr}${lf.teil ? ` (Teil ${lf.teil})` : ''} ${lf.titel}`;
const ideeText = (i) => [i.titel, i.beschreibung, i.leitfrage, ...(i.zu || []), ...(i.ziele || [])].join(' ');
const bezugText = (bz) => [bz.thema, bz.text].join(' ');

async function aufbauen() {
  const [vz, g] = await Promise.all([verzeichnis(), gemeinsam()]);
  const eintraege = [];
  const add = (e) => eintraege.push({ ...e, titelN: norm(e.titel), textN: norm(`${e.titel} ${e.text} ${e.quelle} ${e.ort}`) });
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

// Treffer: alle Suchwörter kommen vor. Treffer im Titel stehen vorn.
export async function suchen(q) {
  const woerter = norm(q).split(/\s+/).filter((w) => w.length > 1);
  if (!woerter.length) return [];
  if (!index) index = aufbauen().catch((e) => ((index = null), Promise.reject(e)));
  const alle = await index;
  return alle
    .filter((e) => woerter.every((w) => e.textN.includes(w)))
    .map((e) => ({ e, p: woerter.filter((w) => e.titelN.includes(w)).length }))
    .sort((a, b) => b.p - a.p || RANG[a.e.art] - RANG[b.e.art] || a.e.titel.localeCompare(b.e.titel, 'de'))
    .map((x) => x.e);
}
