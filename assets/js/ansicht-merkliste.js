// Merkliste: gesammelte Unterrichtsideen, gemeinsam druckbar (ein A4-Blatt je Idee).
// Die Blätter stehen fest in der Seite (nur im Druck sichtbar). So druckt auch der Druckbefehl
// aus dem Browsermenü die richtigen Blätter, etwa auf Mobilgeräten.
import { beruf, fach } from './daten.js';
import { esc } from './hilfen.js';
import { ideeBlatt as lfBlatt } from './ansicht-lernfeld.js';
import { ideeBlatt as modulBlatt } from './ansicht-fach.js';
import { merkLesen, merkTeile, merkEntfernen, merkLeeren } from './merkliste.js';

async function eintrag(s) {
  const k = merkTeile(s);
  try {
    if (k.art === 'beruf') {
      const b = (await beruf(k.id))?.beruf;
      const lf = b?.lernfelder.find((x) => String(x.nr) === k.nr && (x.teil || 0) === k.teil);
      const i = lf?.ideen?.find((x) => x.titel === k.titel);
      if (i) return { s, titel: i.titel, quelle: b.name, ort: `LF ${lf.nr}${lf.teil ? ` (Teil ${lf.teil})` : ''} ${lf.titel}`, href: `#/beruf/${k.id}/lf/${lf.nr}`, dauer: i.dauer, blatt: lfBlatt(b, lf, i) };
    } else if (k.art === 'fach') {
      const f = await fach(k.id);
      const m = f?.module.find((x) => x.nr === k.nr);
      const i = m?.ideen?.find((x) => x.titel === k.titel);
      if (i) return { s, titel: i.titel, quelle: f.name, ort: `Modul ${m.nr} ${m.titel}`, href: `#/fach/${k.id}/modul/${m.nr}`, dauer: i.dauer, blatt: modulBlatt(f, m, i) };
    }
  } catch {
    /* Daten nicht ladbar: Eintrag als nicht gefunden anzeigen */
  }
  return { s, titel: k.titel, fehlt: true };
}

export async function merklisteAnsicht(main) {
  const liste = await Promise.all(merkLesen().map(eintrag));
  const da = liste.filter((e) => !e.fehlt);
  main.innerHTML = `<div class="wrap merk-seite">
    <h1>Merkliste</h1>
    ${liste.length ? `
      <div class="aktionen noprint">
        ${da.length ? `<button type="button" class="knopf haupt" id="m-drucken">${da.length === 1 ? 'Blatt drucken' : `Alle ${da.length} Blätter drucken`}</button>` : ''}
        <button type="button" class="knopf" id="m-leeren">Liste leeren</button>
      </div>
      <p class="klein nur-touch noprint">Öffnet sich kein Druckfenster, im Menü des Browsers „Teilen“ und dann „Drucken“ wählen.</p>
      <ol class="merk-liste noprint">${liste.map((e) => `<li class="merk-k">
        <div class="merk-text">${e.fehlt
          ? `<strong>${esc(e.titel)}</strong><span class="klein">Diese Idee ist in den Daten nicht mehr vorhanden.</span>`
          : `<a href="${esc(e.href)}">${esc(e.titel)}</a><span class="klein">${esc(e.quelle)} · ${esc(e.ort)}${e.dauer ? ` · ${esc(e.dauer)}` : ''}</span>`}</div>
        <button type="button" class="knopf klein-k" data-weg="${esc(e.s)}">Entfernen</button>
      </li>`).join('')}</ol>
      <div class="merk-blaetter druck-only">${da.map((e) => e.blatt).join('')}</div>`
    : `<p class="lead">Noch keine Unterrichtsideen gemerkt. Jede Idee hat den Knopf „Merken“. Gemerkte Ideen lassen sich hier gemeinsam drucken.</p>
      <p><a href="#/">Zur Berufsauswahl</a></p>`}
  </div>`;

  main.querySelector('#m-drucken')?.addEventListener('click', () => window.print());
  main.querySelector('#m-leeren')?.addEventListener('click', () => {
    if (confirm('Alle gemerkten Unterrichtsideen entfernen?')) merkLeeren();
  });
  main.querySelectorAll('[data-weg]').forEach((b) => b.addEventListener('click', () => merkEntfernen(b.dataset.weg)));
}
