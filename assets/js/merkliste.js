// Merkliste: gemerkte Unterrichtsideen, gespeichert nur im Browser (localStorage).
// Ein Eintrag ist ein Schlüssel "art|id|nr|teil|titel", zum Beispiel "beruf|elektroniker-betriebstechnik|5|0|Titel der Idee".
import { esc } from './hilfen.js';

const KEY = 'bne-kompass-merkliste';

export function merkLesen() {
  try {
    const l = JSON.parse(localStorage.getItem(KEY));
    return Array.isArray(l) ? l.filter((x) => typeof x === 'string') : [];
  } catch {
    return [];
  }
}

function speichern(l) {
  try {
    localStorage.setItem(KEY, JSON.stringify(l));
  } catch {
    /* Speicher nicht verfügbar, etwa im privaten Modus mancher Browser */
  }
  window.dispatchEvent(new Event('merkliste'));
}

export const merkSchluessel = (art, id, nr, teil, titel) => [art, id, nr, teil || 0, titel].join('|');

export function merkTeile(s) {
  const [art, id, nr, teil, ...t] = s.split('|');
  return { art, id, nr, teil: Number(teil) || 0, titel: t.join('|') };
}

export function merkUmschalten(s) {
  const l = merkLesen();
  speichern(l.includes(s) ? l.filter((x) => x !== s) : [...l, s]);
}

export const merkEntfernen = (s) => speichern(merkLesen().filter((x) => x !== s));
export const merkLeeren = () => speichern([]);

export const merkKnopf = (s) => `<button type="button" class="knopf klein-k merk" data-merk="${esc(s)}" aria-pressed="false">Merken</button>`;

// Zustand aller Merken-Knöpfe in einem Bereich anzeigen.
export function merkAktualisieren(wurzel) {
  const l = new Set(merkLesen());
  wurzel.querySelectorAll('[data-merk]').forEach((b) => {
    const an = l.has(b.dataset.merk);
    b.setAttribute('aria-pressed', String(an));
    b.innerHTML = an ? '<span aria-hidden="true">★</span> Gemerkt' : '<span aria-hidden="true">☆</span> Merken';
  });
}
