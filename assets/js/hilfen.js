// Kleine Hilfsfunktionen für alle Ansichten.

export const STUFEN = ['explizit', 'direkt', 'indirekt'];

export const STUFE_INFO = {
  explizit: { name: 'explizit', lang: 'expliziter Bezug', erkl: 'Der Plan nennt Nachhaltigkeit, Klima- oder Umweltschutz, Energieeffizienz, Ressourcenschonung oder ökologische, soziale oder ökonomische Verantwortung wörtlich.' },
  direkt: { name: 'direkt', lang: 'direkter Bezug', erkl: 'Der Inhalt ist eindeutig ein Thema nachhaltiger Entwicklung, auch ohne das Wort (zum Beispiel Photovoltaik, Entsorgung, Arbeitsschutz, soziale Sicherung, Menschenrechte).' },
  indirekt: { name: 'indirekt', lang: 'indirekter Bezug', erkl: 'Ein Anknüpfungspunkt, an dem sich Bildung für nachhaltige Entwicklung sinnvoll einbauen lässt.' },
  keiner: { name: 'kein Bezug', lang: 'kein Bezug gefunden', erkl: 'Im Lehrplantext wurde kein Anknüpfungspunkt gefunden.' },
  ausstehend: { name: 'ausstehend', lang: 'Lehrplan fehlt noch', erkl: 'Das Lernfeld ist bekannt, der Lehrplantext liegt noch nicht vor.' }
};

export const SDG = {
  1: 'Keine Armut', 2: 'Kein Hunger', 3: 'Gesundheit und Wohlergehen', 4: 'Hochwertige Bildung',
  5: 'Geschlechtergleichheit', 6: 'Sauberes Wasser und Sanitäreinrichtungen', 7: 'Bezahlbare und saubere Energie',
  8: 'Menschenwürdige Arbeit und Wirtschaftswachstum', 9: 'Industrie, Innovation und Infrastruktur',
  10: 'Weniger Ungleichheiten', 11: 'Nachhaltige Städte und Gemeinden', 12: 'Nachhaltige/r Konsum und Produktion',
  13: 'Maßnahmen zum Klimaschutz', 14: 'Leben unter Wasser', 15: 'Leben an Land',
  16: 'Frieden, Gerechtigkeit und starke Institutionen', 17: 'Partnerschaften zur Erreichung der Ziele'
};

// Dimensionen nach dem SDG-Wedding-Cake (Stockholm Resilience Centre, Rockström und Sukhdev 2016).
// SDG 17 (Partnerschaften) liegt quer über allen drei Ebenen.
export const DIMENSIONEN = [
  { id: 'oeko', name: 'ökologisch', lang: 'Biosphäre (ökologisch)', zeichen: '◆', sdg: [6, 13, 14, 15] },
  { id: 'sozial', name: 'sozial', lang: 'Gesellschaft (sozial)', zeichen: '●', sdg: [1, 2, 3, 4, 5, 7, 11, 16] },
  { id: 'oekon', name: 'ökonomisch', lang: 'Wirtschaft (ökonomisch)', zeichen: '▲', sdg: [8, 9, 10, 12] }
];
export const dimensionVon = (sdg) => DIMENSIONEN.find((d) => d.sdg.includes(sdg)) || null;

const ESC = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ESC[c]);

// Stärkste Stufe einer Liste von Bezügen.
export function staerkste(bezuege) {
  for (const s of STUFEN) if ((bezuege || []).some((b) => b.stufe === s)) return s;
  return 'keiner';
}

// Stufe eines Lernfelds für die Farbe.
export const lfStufe = (lf) => (lf.ausstehend ? 'ausstehend' : staerkste(lf.bezuege));

// Eindeutiger Schlüssel eines Lernfeldeintrags (bei aufgeteilten Lernfeldern mit Teil).
export const lfKey = (lf) => (lf.teil ? `${lf.nr}-${lf.teil}` : String(lf.nr));

export function badge(stufe) {
  const i = STUFE_INFO[stufe];
  return `<span class="badge st-${stufe}" title="${esc(i.erkl)}"><i aria-hidden="true"></i>${esc(i.name)}</span>`;
}

export function pruefHinweis(text) {
  if (!text) return '';
  return `<p class="pruef"><span class="pruef-l">Noch zu prüfen:</span> ${esc(text)}</p>`;
}

export function sdgListe(nrs) {
  if (!nrs || !nrs.length) return '';
  return `<ul class="sdgs" aria-label="Nachhaltigkeitsziele (SDGs)">${nrs
    .map((n) => `<li><span class="sdgn s${n}" aria-hidden="true">${n}</span><span><span class="sr">SDG ${n}: </span>${esc(SDG[n] || '')}</span></li>`)
    .join('')}</ul>`;
}

// SDGs eines Bezugs, ausgeschrieben, mit Zeichen der Dimension (nicht nur Farbe).
export function sdgKurz(nrs) {
  if (!nrs?.length) return '';
  return `<ul class="bz-sdg" aria-label="Nachhaltigkeitsziele (SDGs)">${nrs
    .map((n) => {
      const d = dimensionVon(n);
      return `<li class="bz-sdg-n" title="${esc(d ? d.lang : 'alle Dimensionen')}"><span class="bz-sdg-z" aria-hidden="true">${d ? d.zeichen : '✦'}</span> <span>SDG ${n} ${esc(SDG[n])}</span></li>`;
    })
    .join('')}</ul>`;
}

// Bezug als Listeneintrag.
// zusatz: weiteres HTML im Bezug, zum Beispiel die zugehörigen Unterrichtsideen.
// id: optionaler Sprungpunkt, damit Unterrichtsideen auf den Wortlaut verweisen können.
export function bezugHtml(b, zusatz = '', id = '') {
  const text = b.zitat ? `<q>${esc(b.text)}</q>` : esc(b.text);
  return `<li class="bezug st-${b.stufe}"${id ? ` id="${esc(id)}" tabindex="-1"` : ''}${b.sdg?.length ? ` data-sdg="${b.sdg.join(',')}"` : ''}>
    <div class="bz-kopf">${badge(b.stufe)}<strong>${esc(b.thema)}</strong></div>
    <p class="bz-text">${text}${b.zitat ? '' : ' <span class="sinn">(sinngemäß)</span>'}</p>
    ${b.anmerkung ? `<p class="klein bz-anm">${esc(b.anmerkung)}</p>` : ''}
    ${sdgKurz(b.sdg)}
    ${b.fundstelle ? `<p class="fund">Fundstelle: ${b.url ? `<a href="${esc(b.url)}" rel="noopener">${esc(b.fundstelle)}</a>` : esc(b.fundstelle)}</p>` : ''}
    ${pruefHinweis(b.hinweis)}
    ${typeof zusatz === 'string' ? zusatz : ''}
  </li>`;
}

export function legende() {
  return `<ul class="legende" aria-label="Legende">${['explizit', 'direkt', 'indirekt', 'keiner', 'ausstehend']
    .map((s) => `<li>${badge(s)}<span>${esc(STUFE_INFO[s].erkl)}</span></li>`)
    .join('')}</ul>`;
}

// Zahlen deutsch formatieren (1,5 statt 1.5).
export const zahl = (n) => (n == null ? '' : String(n).replace('.', ','));

// Druckt und räumt danach auf. Am Computer wartet window.print(), bis der Druckdialog
// geschlossen ist. Auf Mobilgeräten (iOS, Android) kehrt es sofort zurück, und "afterprint"
// kommt zu früh: Würde dann sofort aufgeräumt, druckt das Gerät die falsche Ansicht.
// Deshalb wird dort erst bei der nächsten Bedienung der Seite aufgeräumt.
function druckenUndAufraeumen(aufraeumen) {
  const start = performance.now();
  window.print();
  if (performance.now() - start > 500) return aufraeumen();
  const einmal = () => {
    ['pointerdown', 'keydown', 'hashchange'].forEach((t) => window.removeEventListener(t, einmal, true));
    aufraeumen();
  };
  ['pointerdown', 'keydown', 'hashchange'].forEach((t) => window.addEventListener(t, einmal, true));
}

// Druckt ein eigenes Blatt (zum Beispiel eine Unterrichtsidee), ohne die übrige Seite.
export function druckeBlatt(html) {
  document.getElementById('druckblatt')?.remove();
  const el = document.createElement('div');
  el.id = 'druckblatt';
  el.innerHTML = html;
  document.body.append(el);
  document.body.classList.add('druck-blatt');
  druckenUndAufraeumen(() => {
    if (!el.isConnected) return; // inzwischen durch ein neues Blatt ersetzt
    document.body.classList.remove('druck-blatt');
    el.remove();
  });
}

// Druckt die aktuelle Ansicht mit allen aufgeklappten Abschnitten.
export function druckeAnsicht(wurzel) {
  const zustand = [...wurzel.querySelectorAll('details')].map((d) => [d, d.open]);
  zustand.forEach(([d]) => (d.open = true));
  druckenUndAufraeumen(() => zustand.forEach(([d, o]) => (d.open = o)));
}

export const heute = () => new Date().toLocaleDateString('de-DE');

// Klimastreifen (Ed Hawkins) für den Kopf der Seite und der Ausdrucke.
export const STREIFEN = ['#08306b', '#08519c', '#2171b5', '#4292c6', '#6baed6', '#9ecae1', '#c6dbef', '#deebf7', '#fee0d2', '#fcbba1', '#fc9272', '#fb6a4a', '#ef3b2c', '#cb181d', '#a50f15', '#67000d'];
// Adresse der Seite für Druckkopf und Berichte. Beim Umzug auf nachhaltig-unterrichten.de nur hier ändern und alle PDFs neu erzeugen.
export const SEITE = 'thegremlin89.github.io/klimakompass-berufsschule';

// Kopf für Druckblätter, PDFs und Bericht wie auf der Website: Klimastreifen, Erdkugel, Name, Untertitel.
// art: Art des Dokuments rechts im Kopf (zum Beispiel "Unterrichtsidee").
export function druckKopf(art, cls = '') {
  return `<div class="druck-kopf${cls ? ` ${cls}` : ''}">
    <div class="dk-streifen" aria-hidden="true">${STREIFEN.map((c) => `<i style="background:${c}"></i>`).join('')}</div>
    <div class="dk-zeile">
      <img class="dk-erde" src="assets/img/erde.svg" alt="" width="34" height="34">
      <span class="dk-text"><span class="dk-name">Nachhaltig unterrichten</span><span class="dk-sub">BNE in den Lernfeldern der Berufsschule</span></span>
      <span class="dk-art">${esc(art)}<span class="dk-url">${SEITE}</span></span>
    </div>
  </div>`;
}
