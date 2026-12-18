// Alle ausgearbeiteten Unterrichtsideen aus Berufen und allgemeinbildenden Fächern, mit Link zur Fundstelle.
// Genutzt von der Grundlagenseite (Liste) und der Seite „Was ist BNE?“ (Ideen je Teilkompetenz).
import { verzeichnis, gemeinsam, beruf, fach } from './daten.js';
import { ausgearbeitet } from './impuls.js';

let zwischenspeicher = null;

// Ergebnis: [{ gruppe, ideen: [{ idee, href, ort }] }] in der Reihenfolge von Berufen und Fächern.
export function alleIdeen() {
  if (!zwischenspeicher) zwischenspeicher = sammeln().catch((e) => { zwischenspeicher = null; throw e; });
  return zwischenspeicher;
}

async function sammeln() {
  const gruppen = [];
  const gesehen = new Set();
  const vz = await verzeichnis();
  for (const e of vz.berufe.filter((x) => x.datei)) {
    const d = await beruf(e.id);
    const ideen = [];
    for (const lf of d?.beruf.lernfelder || [])
      for (const i of lf.ideen || [])
        // Ideen der gemeinsamen Jgst. 10 nur einmal (beim ersten Beruf des Berufsfelds).
        if (ausgearbeitet(i) && !gesehen.has(i.titel) && gesehen.add(i.titel))
          ideen.push({ idee: i, href: `#/beruf/${e.id}/lf/${lf.nr}`, ort: `Jgst. ${lf.jgst}, LF ${lf.nr}` });
    if (ideen.length) gruppen.push({ gruppe: d.beruf.name, ideen });
  }
  const g = await gemeinsam();
  for (const a of (g.allgemeinbildung || []).filter((x) => x.id && x.datei)) {
    const f = await fach(a.id);
    const ideen = [];
    for (const m of f?.module || [])
      for (const i of m.ideen || [])
        if (ausgearbeitet(i)) ideen.push({ idee: i, href: `#/fach/${a.id}/modul/${m.nr}`, ort: `Modul ${m.nr}` });
    if (ideen.length) gruppen.push({ gruppe: f.name, ideen });
  }
  return gruppen;
}
