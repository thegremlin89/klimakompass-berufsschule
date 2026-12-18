// Filter nach Dimensionen (SDG-Wedding-Cake) und einzelnen SDGs.
// Der Filter steht in der Adresse (#/beruf/x?sdg=8,10), damit gefilterte Ansichten teilbar sind.
import { esc, SDG, DIMENSIONEN, dimensionVon } from './hilfen.js';

const ALLE = Object.keys(SDG).map(Number);

export function filterAusHash() {
  const q = new URLSearchParams(location.hash.split('?')[1] || '');
  return new Set((q.get('sdg') || '').split(',').map(Number).filter((n) => ALLE.includes(n)));
}

const query = (sel) => (sel.size ? `?sdg=${[...sel].sort((a, b) => a - b).join(',')}` : '');
const ohneQuery = (href) => href.split('?')[0];
const passt = (el, sel) => !sel.size || (el.dataset.sdg || '').split(',').some((n) => sel.has(Number(n)));
export const filterText = (sel) => {
  const nrs = [...sel].sort((a, b) => a - b);
  const d = DIMENSIONEN.filter((x) => x.sdg.every((n) => sel.has(n)));
  const rest = nrs.filter((n) => !d.some((x) => x.sdg.includes(n)));
  return [...d.map((x) => x.name), ...rest.map((n) => `SDG ${n} ${SDG[n]}`)].join(', ');
};

// Bedienfeld für Übersichtsseiten (Beruf, Fach).
export function filterPanel(einheit) {
  const kaesten = ALLE.map((n) => {
    const d = dimensionVon(n);
    return `<label class="fi-sdg"><input type="checkbox" value="${n}">
      <span class="sdgn s${n}" aria-hidden="true">${n}</span>
      <span>${esc(SDG[n])} <span class="fi-dim">${d ? `${d.zeichen} ${esc(d.name)}` : '✦ alle Dimensionen'}</span></span></label>`;
  }).join('');
  return `<div class="filter-bne noprint" data-einheit="${esc(einheit)}">
    <div class="fi-kopf">
      <span class="fi-l" id="fi-l">Filtern:</span>
      <div class="fi-dims" role="group" aria-labelledby="fi-l">
        ${DIMENSIONEN.map((d) => `<button type="button" class="fi-dim-k dim-${d.id}" data-dim="${d.id}" aria-pressed="false" title="${esc(`${d.lang}: SDG ${d.sdg.join(', ')}`)}"><span aria-hidden="true">${d.zeichen}</span> ${esc(d.name)}</button>`).join('')}
      </div>
      <button type="button" class="fi-weg" hidden>Filter aufheben</button>
      <a class="klein fi-was" href="#/bne/dimensionen">Was bedeuten die Dimensionen?</a>
      <details class="fi-mehr"><summary>einzelne SDGs</summary>
        <div class="fi-liste">${kaesten}</div>
      </details>
    </div>
    <p class="fi-status klein" aria-live="polite"></p>
  </div>`;
}

// Hinweis für Detailansichten: nur sichtbar, wenn ein Filter aktiv ist.
export function filterLeiste() {
  return `<div class="filter-leiste noprint" hidden><span class="fl-text"></span> <button type="button" class="fi-weg knopf klein-k">Filter aufheben</button></div>`;
}

function anwenden(main, sel) {
  // Lernfeld- und Modulkarten: ohne Treffer gedimmt, Reihenfolge bleibt sichtbar.
  const karten = [...main.querySelectorAll('.lfk[data-sdg]')];
  karten.forEach((k) => {
    const ok = passt(k, sel);
    k.classList.toggle('gedimmt', !ok);
    k.querySelector('.fi-kein')?.remove();
    if (!ok) k.querySelector('a')?.insertAdjacentHTML('beforeend', '<span class="sr fi-kein"> (kein Treffer im Filter)</span>');
  });
  main.querySelectorAll('.spalte').forEach((sp) => {
    const t = sp.querySelector('.sp-treffer');
    if (!t) return;
    const n = [...sp.querySelectorAll('.lfk[data-sdg]')].filter((k) => passt(k, sel)).length;
    t.textContent = sel.size ? ` · ${n} ${n === 1 ? 'Treffer' : 'Treffer'}` : '';
  });
  // Bezüge: ohne Treffer ausgeblendet.
  const bezuege = [...main.querySelectorAll('.bezug[data-sdg]')];
  let aus = 0;
  bezuege.forEach((b) => {
    const ok = passt(b, sel);
    b.hidden = !ok;
    if (!ok) aus++;
  });
  // Unterrichtsideen: SDGs aus der Idee und ihren Lehrplanbezügen, ohne Treffer ausgeblendet.
  main.querySelectorAll('.idee[data-sdg]').forEach((k) => (k.hidden = !passt(k, sel)));
  // Bedienfeld
  const panel = main.querySelector('.filter-bne');
  if (panel) {
    panel.querySelectorAll('.fi-sdg input').forEach((c) => (c.checked = sel.has(Number(c.value))));
    panel.querySelectorAll('[data-dim]').forEach((b) => {
      const d = DIMENSIONEN.find((x) => x.id === b.dataset.dim);
      b.setAttribute('aria-pressed', String(d.sdg.every((n) => sel.has(n))));
    });
    const treffer = karten.filter((k) => passt(k, sel)).length;
    panel.querySelector('.fi-status').textContent = sel.size
      ? `${treffer} von ${karten.length} ${panel.dataset.einheit} passen zu: ${filterText(sel)}.`
      : '';
  }
  const leiste = main.querySelector('.filter-leiste');
  if (leiste) {
    leiste.hidden = !sel.size;
    leiste.querySelector('.fl-text').textContent = sel.size
      ? `Gefiltert: ${filterText(sel)}.${aus ? ` ${aus} ${aus === 1 ? 'Bezug ist' : 'Bezüge sind'} ausgeblendet.` : ''}`
      : '';
  }
  main.querySelectorAll('.fi-weg').forEach((b) => (b.hidden = !sel.size));
  // Druckzeile und Verweise auf andere Seiten des Berufs oder Fachs mit dem Filter versehen.
  let druck = main.querySelector('.druck-filter');
  if (!druck) {
    druck = document.createElement('p');
    druck.className = 'druck-only druck-filter';
    main.querySelector('h1')?.after(druck);
  }
  druck.textContent = sel.size ? `Gefiltert nach ${filterText(sel)}` : '';
  druck.hidden = !sel.size;
  main.querySelectorAll('a[href^="#/beruf/"], a[href^="#/fach/"]').forEach((a) => {
    a.setAttribute('href', ohneQuery(a.getAttribute('href')) + query(sel));
  });
}

// Filter einer Ansicht aktivieren: Zustand aus der Adresse lesen, Bedienelemente verbinden.
export function filterVerbinden(main) {
  let sel = filterAusHash();
  const setzen = (neu) => {
    sel = neu;
    history.replaceState(null, '', ohneQuery(location.hash) + query(sel));
    anwenden(main, sel);
  };
  main.querySelectorAll('.fi-sdg input').forEach((c) =>
    c.addEventListener('change', () => {
      const neu = new Set(sel);
      if (c.checked) neu.add(Number(c.value));
      else neu.delete(Number(c.value));
      setzen(neu);
    })
  );
  main.querySelectorAll('[data-dim]').forEach((b) =>
    b.addEventListener('click', () => {
      const d = DIMENSIONEN.find((x) => x.id === b.dataset.dim);
      const neu = new Set(sel);
      const an = b.getAttribute('aria-pressed') !== 'true';
      d.sdg.forEach((n) => (an ? neu.add(n) : neu.delete(n)));
      setzen(neu);
    })
  );
  main.querySelectorAll('.fi-weg').forEach((b) => b.addEventListener('click', () => setzen(new Set())));
  anwenden(main, sel);
}
