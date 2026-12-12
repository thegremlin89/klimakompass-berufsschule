// Ausgearbeitete Unterrichtsidee (Stundenablauf nach Vorbild des Klimakompasses Gymnasium):
// Leitfrage, Lernziele, Erfolgskriterien, Ablauf mit Zwischencheck, Material, Ergebnis,
// typische Fehlvorstellung, Aufgabenidee mit Erwartungshorizont, Gestaltungskompetenz.
// Alle Felder sind optional. Ideen ohne Ausarbeitung zeigen nur die Beschreibung.
import { esc } from './hilfen.js';

// Zwölf Teilkompetenzen der Gestaltungskompetenz nach de Haan (Bezeichnungen der BNE-Box der LMU München).
export const GK = {
  1: 'Wissen aufbauen, das weltoffen ist und neue Perspektiven integriert',
  2: 'Vorausschauend Entwicklungen analysieren und beurteilen',
  3: 'Interdisziplinär Erkenntnisse gewinnen und handeln',
  4: 'Risiken, Gefahren und Unsicherheiten erkennen und abwägen',
  5: 'Gemeinsam mit anderen planen und handeln',
  6: 'An kollektiven Entscheidungsprozessen teilhaben',
  7: 'Sich und andere dazu motivieren, aktiv zu werden',
  8: 'Zielkonflikte bei der Reflexion über Handlungsstrategien berücksichtigen',
  9: 'Die eigenen Leitbilder und die anderer reflektieren',
  10: 'Selbstständig planen und handeln',
  11: 'Empathie und Solidarität für Benachteiligte zeigen',
  12: 'Vorstellungen von Gerechtigkeit als Entscheidungs- und Handlungsgrundlage nutzen'
};
export const GK_GRUPPEN = [
  ['Sach- und Methodenkompetenz', [1, 2, 3, 4]],
  ['Sozialkompetenz', [5, 6, 7, 8]],
  ['Selbstkompetenz', [9, 10, 11, 12]]
];
export const GK_STUFE = {
  thematisiert: 'thematisiert',
  gefoerdert: 'gefördert',
  ueberpruefbar: 'gefördert und überprüfbar'
};
export const gkGruppe = (nr) => GK_GRUPPEN.find(([, n]) => n.includes(Number(nr)))?.[0] || '';

const minuten = (a) => (Number.isFinite(a.min) ? `${a.min} min` : a.dauer || '');
export const ausgearbeitet = (i) => Boolean(i.leitfrage && i.ablauf?.length);

const liste = (xs, cls = 'punkte') => `<ul class="${cls}">${xs.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>`;

// Material: entweder Liste (ältere Form) oder { vorhanden, vorbereiten }.
function material(m) {
  if (!m) return '';
  if (Array.isArray(m)) return m.length ? `<h4>Material</h4>${liste(m)}` : '';
  return `${m.vorhanden?.length ? `<h4>Material</h4>${liste(m.vorhanden)}` : ''}${m.vorbereiten?.length ? `<h4>Vorzubereiten</h4>${liste(m.vorbereiten)}` : ''}`;
}

// ctx.stunden: Zeitrichtwert der Einheit (Lernfeld oder Modul), ctx.druck: Druckblatt (Erwartungshorizont offen).
export function ausarbeitung(i, ctx = {}) {
  const summe = (i.ablauf || []).reduce((s, a) => s + (Number.isFinite(a.min) ? a.min : 0), 0);
  const ablauf = i.ablauf?.length
    ? `<h4>Ablauf</h4><ol class="im-ablauf">${i.ablauf
        .map((a) => {
          const check = i.zwischencheck && i.zwischencheck.phase === a.phase
            ? `<div class="im-check"><b>Zwischencheck</b> ${esc(i.zwischencheck.text)}${i.zwischencheck.dann ? `<span class="im-dann">${esc(i.zwischencheck.dann)}</span>` : ''}</div>`
            : '';
          return `<li><span class="im-ph"><b>${esc(a.phase)}</b><span>${esc([minuten(a), a.sozialform].filter(Boolean).join(' · '))}</span></span><span class="im-tx">${esc(a.text)}${check}</span></li>`;
        })
        .join('')}</ol>${summe ? `<p class="klein im-zeit">Zusammen ${summe} Minuten${ctx.stunden ? `, im Rahmen des Zeitrichtwerts von ${ctx.stunden} Stunden. Die Idee ersetzt Unterricht zu diesem Thema und kommt nicht zusätzlich hinzu.` : '.'}</p>` : ''}`
    : '';
  const ziele = i.ziele?.length ? `<h4>Lernziele</h4>${liste(i.ziele)}` : '';
  const ek = i.erfolgskriterien?.length ? `<h4>Erfolgskriterien für die Lernenden</h4>${liste(i.erfolgskriterien, 'punkte im-ek')}` : '';
  const ergebnis = i.ergebnis ? `<h4>Ergebnis</h4><p>${esc(i.ergebnis)}</p>` : '';
  const links = ziele + ek;
  const rechts = material(i.material) + ergebnis;
  const kopf = links && rechts ? `<div class="im-zwei"><div>${links}</div><div>${rechts}</div></div>` : links + rechts;
  const fehl = i.fehlvorstellungen?.length
    ? `<h4>${i.fehlvorstellungen.length === 1 ? 'Typische Fehlvorstellung' : 'Typische Fehlvorstellungen'}</h4><dl class="im-fehl">${i.fehlvorstellungen
        .map((f) => `<dt>„${esc(f.vorstellung)}“</dt><dd>${esc(f.klaerung)}</dd>`)
        .join('')}</dl>`
    : '';
  const aufgabe = i.aufgabe
    ? `<h4>Aufgabenidee</h4><p>${esc(i.aufgabe.text)}</p>${i.aufgabe.erwartung
        ? ctx.druck
          ? `<p class="im-eh-druck"><b>Erwartungshorizont:</b> ${esc(i.aufgabe.erwartung)}</p>`
          : `<details class="im-eh"><summary>Erwartungshorizont</summary><p>${esc(i.aufgabe.erwartung)}</p></details>`
        : ''}`
    : '';
  const gk = i.gestaltungskompetenz?.length
    ? `<h4>Gestaltungskompetenz nach de Haan${ctx.druck ? '' : ' <a class="klein" href="#/grundlagen/gestaltungskompetenz">Was ist das?</a>'}</h4><ul class="im-gk">${i.gestaltungskompetenz
        .map((g) => `<li><span class="im-gk-nr" aria-hidden="true">${g.nr}</span><span><b>${esc(GK[g.nr] || '')}</b> <span class="im-gk-st">${esc(gkGruppe(g.nr))}, ${esc(GK_STUFE[g.stufe] || g.stufe)}</span>${g.lern ? `<br>${esc(g.lern)}` : ''}</span></li>`)
        .join('')}</ul>`
    : '';
  return kopf + ablauf + fehl + aufgabe + gk;
}

export const leitfrage = (i) => (i.leitfrage ? `<p class="im-leit">${esc(i.leitfrage)}</p>` : '');

// Textfassung für den Musterprompt.
export function ausarbeitungText(i) {
  const z = [];
  if (i.leitfrage) z.push(`Leitfrage: ${i.leitfrage}`);
  if (i.ziele?.length) { z.push('Lernziele:'); i.ziele.forEach((x) => z.push(`- ${x}`)); }
  if (i.erfolgskriterien?.length) { z.push('Erfolgskriterien:'); i.erfolgskriterien.forEach((x) => z.push(`- ${x}`)); }
  if (i.ablauf?.length) {
    z.push('Ablauf:');
    i.ablauf.forEach((a) => z.push(`- ${a.phase} (${[minuten(a), a.sozialform].filter(Boolean).join(', ')}): ${a.text}`));
  }
  if (i.zwischencheck) z.push(`Zwischencheck (${i.zwischencheck.phase}): ${i.zwischencheck.text}${i.zwischencheck.dann ? ` ${i.zwischencheck.dann}` : ''}`);
  const m = i.material;
  if (Array.isArray(m) && m.length) z.push(`Material: ${m.join('; ')}`);
  else if (m) {
    if (m.vorhanden?.length) z.push(`Material: ${m.vorhanden.join('; ')}`);
    if (m.vorbereiten?.length) z.push(`Vorzubereiten: ${m.vorbereiten.join('; ')}`);
  }
  if (i.ergebnis) z.push(`Ergebnis: ${i.ergebnis}`);
  (i.fehlvorstellungen || []).forEach((f) => z.push(`Typische Fehlvorstellung: „${f.vorstellung}“ Klärung: ${f.klaerung}`));
  if (i.aufgabe) z.push(`Aufgabenidee: ${i.aufgabe.text}`);
  return z;
}
