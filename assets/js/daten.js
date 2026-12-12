// Lädt die JSON-Dateien aus data/. Alle Pfade relativ, damit die Seite unter
// https://thegremlin89.github.io/klimakompass-berufsschule/ funktioniert.

const cache = new Map();

export class Ladefehler extends Error {}

async function laden(pfad) {
  if (!cache.has(pfad)) {
    const p = fetch(`data/${pfad}`, { cache: 'no-cache' }).then((r) => {
      if (!r.ok) throw new Ladefehler(`Die Datei data/${pfad} wurde nicht gefunden (${r.status}).`);
      return r.json();
    });
    p.catch(() => cache.delete(pfad));
    cache.set(pfad, p);
  }
  return cache.get(pfad);
}

export const verzeichnis = () => laden('berufe.json');
export const gemeinsam = () => laden('gemeinsam.json');
export const aenderungen = () => laden('aenderungen.json');
export const suchbegriffe = () => laden('suchbegriffe.json');

// Beruf laden. Gibt es für das Berufsfeld (oder den Beruf) eine gemeinsame
// Grundstufe (Jgst. 10), ersetzt sie die als ausstehend geführten Lernfelder der Jgst. 10.
// Ihre übergreifenden Bezüge stehen vor denen des Berufs, ihre Stundentafel bleibt getrennt.
export async function beruf(id) {
  const vz = await verzeichnis();
  const eintrag = vz.berufe.find((b) => b.id === id);
  if (!eintrag || !eintrag.datei) return null;
  const roh = await laden(eintrag.datei);
  const b = structuredClone(roh);
  const feld = vz.berufsfelder.find((f) => f.id === b.berufsfeld) || null;
  const gsPfad = 'grundstufe' in eintrag ? eintrag.grundstufe : feld?.grundstufe;
  if (gsPfad) {
    const eigene10 = b.lernfelder.some((lf) => lf.jgst === '10' && !lf.ausstehend);
    if (!eigene10) {
      const gs = await laden(gsPfad);
      b.lernfelder = [...structuredClone(gs.lernfelder), ...b.lernfelder.filter((lf) => lf.jgst !== '10')];
      for (const f of gs.faecher || []) if (!b.faecher.some((x) => x.id === f.id)) b.faecher.push(f);
      b.quellen = [...b.quellen, ...(gs.quellen || [])];
      b.uebergreifend = [...structuredClone(gs.uebergreifend || []), ...(b.uebergreifend || [])];
      const j10 = b.jahrgangsstufen.find((j) => j.id === '10');
      if (j10) {
        delete j10.hinweis;
        if (gs.hinweis) j10.hinweis = gs.hinweis;
      }
      b.grundstufe = { titel: gs.titel, pfad: gsPfad, stundentafel: gs.stundentafel || null };
    }
  }
  return { eintrag, feld, beruf: b };
}

// Reihenfolge der Lernfeldnummern wie im Plan (erstes Auftreten).
export function lfNummern(b) {
  const seen = [];
  for (const lf of b.lernfelder) if (!seen.includes(lf.nr)) seen.push(lf.nr);
  return seen;
}

export const lfTeile = (b, nr) => b.lernfelder.filter((lf) => lf.nr === nr);

// Allgemeinbildendes Fach mit eigenem Lehrplan (Eintrag in gemeinsam.json mit "id" und "datei").
export async function fach(id) {
  const g = await gemeinsam();
  const eintrag = (g.allgemeinbildung || []).find((f) => f.id === id && f.datei);
  if (!eintrag) return null;
  return laden(eintrag.datei);
}
