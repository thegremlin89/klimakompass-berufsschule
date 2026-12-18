// Ausgearbeitete Unterrichtsidee (Stundenablauf nach Vorbild des Klimakompasses Gymnasium):
// Leitfrage, Lernziele, Erfolgskriterien, Ablauf mit Zwischencheck, Material, Ergebnis,
// Wirkung über den Unterricht hinaus (Handabdruck), typische Fehlvorstellung, Aufgabenidee mit Erwartungshorizont, Gestaltungskompetenz.
// Alle Felder sind optional. Ideen ohne Ausarbeitung zeigen nur die Beschreibung.
import { esc, badge, staerkste, bezugHtml, SDG } from './hilfen.js';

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

// PDF einer ausgearbeiteten Idee zum Herunterladen, erzeugt mit tools/ideen-pdf.cjs.
// Der Dateiname ergibt sich aus dem Titel, damit neue Ideen ohne Änderung am Code eine PDF erhalten.
export function ideeDatei(titel) {
  const s = String(titel).toLowerCase()
    .replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss')
    .normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  return `unterrichtsideen/${s}.pdf`;
}
export const pdfKnopf = (i) =>
  ausgearbeitet(i) ? `<a class="knopf klein-k" href="${esc(ideeDatei(i.titel))}" download>PDF herunterladen</a>` : '';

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
    ? `<div class="im-ablauf-block"><h4>Ablauf</h4><ol class="im-ablauf">${i.ablauf
        .map((a) => {
          const check = i.zwischencheck && i.zwischencheck.phase === a.phase
            ? `<div class="im-check"><b>Zwischencheck</b> ${esc(i.zwischencheck.text)}${i.zwischencheck.dann ? `<span class="im-dann">${esc(i.zwischencheck.dann)}</span>` : ''}</div>`
            : '';
          return `<li><span class="im-ph"><b>${esc(a.phase)}</b><span>${esc([minuten(a), a.sozialform].filter(Boolean).join(' · '))}</span></span><span class="im-tx">${esc(a.text)}${check}</span></li>`;
        })
        .join('')}</ol>${summe ? `<p class="klein im-zeit">Zusammen ${summe} Minuten${ctx.stunden ? `, im Rahmen des Zeitrichtwerts von ${ctx.stunden} Stunden. Die Idee ersetzt Unterricht zu diesem Thema und kommt nicht zusätzlich hinzu.` : '.'}</p>` : ''}</div>`
    : '';
  const ziele = i.ziele?.length ? `<h4>Lernziele</h4>${liste(i.ziele)}` : '';
  const ek = i.erfolgskriterien?.length ? `<h4>Erfolgskriterien für die Lernenden</h4>${liste(i.erfolgskriterien, 'punkte im-ek')}` : '';
  const ergebnis = i.ergebnis ? `<h4>Ergebnis</h4><p>${esc(i.ergebnis)}</p>` : '';
  // Wirkung über den Unterricht hinaus: echter Adressat, offenes Ergebnis (Handabdruck, siehe Grundlagen).
  const wirkung = i.wirkung
    ? `<div class="im-wirkung"><h4>Wirkung (Handabdruck)${ctx.druck ? '' : ' <a class="klein" href="#/bne/handabdruck">Was ist das?</a>'}</h4>${i.wirkung.an ? `<p><b>An:</b> ${esc(i.wirkung.an)}</p>` : ''}<p>${esc(i.wirkung.text)}</p></div>`
    : '';
  const links = ziele + ek;
  const rechts = material(i.material) + ergebnis + wirkung;
  const kopf = links && rechts ? `<div class="im-zwei"><div>${links}</div><div>${rechts}</div></div>` : links + rechts;
  const fehl = i.fehlvorstellungen?.length
    ? `<h4>${i.fehlvorstellungen.length === 1 ? 'Typische Fehlvorstellung' : 'Typische Fehlvorstellungen'}</h4><dl class="im-fehl">${i.fehlvorstellungen
        .map((f) => `<dt>„${esc(f.vorstellung)}“</dt><dd>${esc(f.klaerung)}</dd>`)
        .join('')}</dl>`
    : '';
  const aufgabe = i.aufgabe
    ? `<div class="im-aufgabe"><h4>Aufgabenidee</h4><p>${esc(i.aufgabe.text)}</p>${i.aufgabe.erwartung
        ? ctx.druck
          ? `<p class="im-eh-druck"><b>Erwartungshorizont:</b> ${esc(i.aufgabe.erwartung)}</p>`
          : `<details class="im-eh"><summary>Erwartungshorizont</summary><p>${esc(i.aufgabe.erwartung)}</p></details>`
        : ''}</div>`
    : '';
  const gk = i.gestaltungskompetenz?.length
    ? `<h4>Gestaltungskompetenz nach de Haan${ctx.druck ? '' : ' <a class="klein" href="#/bne/gestaltungskompetenz">Was ist das?</a>'}</h4><ul class="im-gk">${i.gestaltungskompetenz
        .map((g) => `<li><span class="im-gk-nr" aria-hidden="true">${g.nr}</span><span><b>${esc(GK[g.nr] || '')}</b> <span class="im-gk-st">${esc(gkGruppe(g.nr))}, ${esc(GK_STUFE[g.stufe] || g.stufe)}</span>${g.lern ? `<br>${esc(g.lern)}` : ''}</span></li>`)
        .join('')}</ul>`
    : '';
  // Fremde Unterrichtsidee, die als Anregung diente (eigene Fassung, kein übernommener Wortlaut).
  const a = i.anregung;
  const anregung = a
    ? `<p class="klein im-anregung"><b>Angeregt durch:</b> ${a.url && !ctx.druck ? `<a href="${esc(a.url)}" rel="noopener">${esc(a.titel)}</a>` : `„${esc(a.titel)}“`}${a.von ? `, ${esc(a.von)}` : ''}${a.url && ctx.druck ? `, ${esc(a.url)}` : ''}. Eigene Fassung für die Berufsschule.</p>`
    : '';
  return kopf + ablauf + fehl + aufgabe + gk + anregung;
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
  if (i.wirkung) z.push(`Wirkung über den Unterricht hinaus${i.wirkung.an ? ` (an: ${i.wirkung.an})` : ''}: ${i.wirkung.text}`);
  (i.fehlvorstellungen || []).forEach((f) => z.push(`Typische Fehlvorstellung: „${f.vorstellung}“ Klärung: ${f.klaerung}`));
  if (i.aufgabe) z.push(`Aufgabenidee: ${i.aufgabe.text}`);
  if (i.anregung) z.push(`Angeregt durch: ${i.anregung.titel}${i.anregung.von ? `, ${i.anregung.von}` : ''}`);
  return z;
}

// ---- Unterrichtsidee als Einheit, Lehrplanbezug an der Idee (Vorbild: Impulse im Klimakompass Gymnasium) ----

// Bezüge einer Einheit (Lernfeld oder Modul), denen die Idee zugeordnet ist (Feld "zu").
export const ideeBezuege = (einheit, i) => (einheit.bezuege || []).filter((b) => (i.zu || []).includes(b.thema));

// Klasse und Filterdaten der Ideenkarte: Farbe nach dem stärksten Bezug, SDGs aus Idee und Bezügen.
export function ideeAttr(i, bzs) {
  const sdg = [...new Set([...(i.sdg || []), ...bzs.flatMap((b) => b.sdg || [])])].sort((a, b) => a - b);
  return ` st-${bzs.length ? staerkste(bzs) : 'keiner'}"${sdg.length ? ` data-sdg="${sdg.join(',')}"` : ''}`;
}

// Zeile in der zugeklappten Karte: Art des Bezugs und Thema.
export function ideeBezugKurz(bzs) {
  if (!bzs.length) return '';
  return `<span class="idee-lp"><span class="idee-lp-l">Lehrplan:</span> ${badge(staerkste(bzs))} <span>${bzs.map((b) => esc(b.thema)).join('; ')}</span></span>`;
}

// Block in der aufgeklappten Idee: jeder Bezug mit Art, Thema, Fundstelle und Sprung zum Wortlaut.
export function ideeLehrplan(bzs, bzId) {
  if (!bzs.length) return '';
  return `<div class="idee-bezug"><h4>Bezug zum Lehrplan</h4><ul>${bzs
    .map((b) => `<li>${badge(b.stufe)} <b>${esc(b.thema)}</b>${b.fundstelle ? ` <span class="klein">(${esc(b.fundstelle)})</span>` : ''} <a class="klein noprint" href="#${esc(bzId(b))}" data-sprung="${esc(bzId(b))}">Wortlaut</a></li>`)
    .join('')}</ul></div>`;
}

// Liste der Bezüge mit Wortlaut, darunter Links zu den Ideen, die den Bezug aufgreifen.
export function bezuegeListe(einheit, bzId, ideeId) {
  const ideen = (einheit.ideen || []).map((i, n) => ({ i, n }));
  return `<ul class="bezuege">${(einheit.bezuege || [])
    .map((bz) => {
      const passend = ideen.filter(({ i }) => (i.zu || []).includes(bz.thema));
      const links = passend.length
        ? `<p class="bz-ideen-links">${passend.length === 1 ? 'Unterrichtsidee' : 'Unterrichtsideen'}: ${passend
            .map(({ i, n }) => `<a href="#${esc(ideeId(n))}" data-sprung="${esc(ideeId(n))}">${esc(i.titel)}</a>`)
            .join(' · ')}</p>`
        : '';
      return bezugHtml(bz, links, bzId(bz));
    })
    .join('')}</ul>`;
}

// Sprunglinks innerhalb der Seite: Ziel öffnen (bei einer Idee), hinscrollen, Fokus setzen.
export function sprungVerbinden(main) {
  main.querySelectorAll('[data-sprung]').forEach((a) =>
    a.addEventListener('click', (e) => {
      e.preventDefault();
      const ziel = main.querySelector(`#${CSS.escape(a.dataset.sprung)}`);
      if (!ziel) return;
      if (ziel.tagName === 'DETAILS') ziel.open = true;
      ziel.hidden = false;
      ziel.scrollIntoView({ behavior: 'smooth', block: 'start' });
      (ziel.querySelector('summary') || ziel).focus({ preventScroll: true });
      ziel.classList.add('angesprungen');
      setTimeout(() => ziel.classList.remove('angesprungen'), 1600);
    })
  );
}

/* Zeitansatz einer Idee mit Umrechnung in Minuten ("3 UE (135 Minuten)"). */
export function zeitansatz(dauer) {
  if (!dauer) return '';
  const m = String(dauer).match(/^(\d+)\s*(UE|Unterrichtsstunden?)\b/);
  return m ? `${dauer} (${Number(m[1]) * 45} Minuten)` : dauer;
}

/* SDGs einer Idee als schmale Zeile im Kopf (auch eingeklappt sichtbar). */
export function ideeSdg(nrs) {
  if (!nrs?.length) return '';
  return `<span class="idee-sdg"><span class="sr">Nachhaltigkeitsziele: </span>${nrs
    .map((n) => `<span class="idee-sdg-e"><span class="sdgn s${n}" aria-hidden="true">${n}</span><span><span class="sr">SDG ${n}: </span>${esc(SDG[n] || '')}</span></span>`)
    .join('')}</span>`;
}
