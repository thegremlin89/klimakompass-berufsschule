// Detailansicht eines Lernfelds. Aufgeteilte Lernfelder (Teil 1 und 2) stehen gemeinsam auf einer Seite.
import { beruf, lfNummern, lfTeile } from './daten.js';
import { esc, badge, bezugHtml, lfStufe, pruefHinweis, sdgListe, staerkste, STUFE_INFO } from './hilfen.js';
import { nichtGefunden } from './ansicht-beruf.js';

function lfTitel(b, nr) {
  const lf = b.lernfelder.find((x) => x.nr === nr);
  return lf ? lf.titel : '';
}

function lfLink(b, nr, zusatz = '') {
  return `<a href="#/beruf/${esc(b.id)}/lf/${nr}">LF ${nr}${zusatz}</a>`;
}

// Wo wird dieses Lernfeld später in Unterrichtsideen aufgegriffen?
function spaeter(b, nr) {
  const treffer = [];
  for (const lf of b.lernfelder) {
    if (lf.nr === nr) continue;
    for (const i of lf.ideen || []) if ((i.baut_auf || []).includes(nr)) treffer.push({ lf, idee: i });
  }
  return treffer;
}

function ideeHtml(b, i, n) {
  const bauen = i.baut_auf || [];
  return `<details class="idee"${n === 0 ? ' open' : ''}>
    <summary><span class="idee-t">${esc(i.titel)}</span>${i.dauer ? `<span class="idee-d">${esc(i.dauer)}</span>` : ''}</summary>
    <div class="idee-body">
      <p>${esc(i.beschreibung)}</p>
      ${bauen.length ? `<p class="baut"><span class="baut-l">Baut auf:</span> ${bauen.map((x) => `${lfLink(b, x)} <span class="klein">${esc(lfTitel(b, x))}</span>`).join('<br>')}</p>` : ''}
      ${sdgListe(i.sdg)}
    </div>
  </details>`;
}

function teilHtml(b, lf, mehrteilig) {
  const fach = b.faecher.find((f) => f.id === lf.fach)?.name;
  const jg = b.jahrgangsstufen.find((j) => j.id === lf.jgst);
  const meta = [
    ['Jahrgangsstufe', jg ? `${jg.name}${jg.ausbildungsjahr ? ` (${jg.ausbildungsjahr})` : ''}` : lf.jgst],
    ['Unterrichtsfach', fach || 'noch offen'],
    ['Zeitrichtwert', lf.stunden ? `${lf.stunden} Stunden` : 'noch offen'],
    ['davon fachpraktisch (fpL)', lf.fpl != null ? `${lf.fpl} Stunden` : lf.ausstehend ? 'noch offen' : 'nicht ausgewiesen'],
    ['Fundstelle', lf.fundstelle || 'noch offen']
  ];
  const st = lfStufe(lf);
  const kopf = mehrteilig ? `<h2 class="teil-h">Teil ${lf.teil}: ${esc(jg?.name || lf.jgst)} ${badge(st)}</h2>` : '';
  return `<section class="teil st-${st}">
    ${kopf}
    <dl class="meta">${meta.map(([k, v]) => `<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>
    ${lf.ausstehend ? `<p class="hinweis-aus"><b>Lehrplantext folgt.</b> ${esc(STUFE_INFO.ausstehend.erkl)}</p>` : ''}
    ${lf.kompetenz ? `<${mehrteilig ? 'h3' : 'h2'}>Worum es geht</${mehrteilig ? 'h3' : 'h2'}><p class="kompetenz">${esc(lf.kompetenz)} <span class="sinn">(sinngemäß)</span></p>` : ''}
    ${lf.bezuege?.length ? `<${mehrteilig ? 'h3' : 'h2'}>Bezüge im Lehrplan</${mehrteilig ? 'h3' : 'h2'}><ul class="bezuege">${lf.bezuege.map(bezugHtml).join('')}</ul>`
      : lf.ausstehend ? '' : `<p class="klein">Im Lehrplantext dieses Lernfelds wurde kein Anknüpfungspunkt gefunden. Die übergreifenden Bezüge gelten trotzdem.</p>`}
    ${lf.ideen?.length ? `<${mehrteilig ? 'h3' : 'h2'}>Unterrichtsideen</${mehrteilig ? 'h3' : 'h2'}><p class="klein">Vorschläge, nicht aus dem Lehrplan. Sie bauen auf früheren Lernfeldern auf.</p><div class="ideen">${lf.ideen.map((i, n) => ideeHtml(b, i, n)).join('')}</div>` : ''}
    ${lf.hinweis ? (lf.ausstehend ? pruefHinweis(lf.hinweis) : `<p class="anm"><span class="anm-l">Anmerkung:</span> ${esc(lf.hinweis)}</p>`) : ''}
  </section>`;
}

export async function lernfeldAnsicht(main, r) {
  const daten = await beruf(r.id);
  if (!daten) return nichtGefunden(main, r.id);
  const { beruf: b } = daten;
  const teile = lfTeile(b, r.nr);
  if (!teile.length) {
    main.innerHTML = `<div class="wrap"><h1>Lernfeld nicht gefunden</h1><p><a href="#/beruf/${esc(b.id)}">Zurück zum Verlauf</a></p></div>`;
    return;
  }
  const nrs = lfNummern(b);
  const pos = nrs.indexOf(r.nr);
  const vor = nrs[pos - 1];
  const nach = nrs[pos + 1];
  const mehrteilig = teile.length > 1;
  const gesamt = staerkste(teile.flatMap((t) => t.bezuege || []));
  const stGesamt = teile.every((t) => t.ausstehend) ? 'ausstehend' : gesamt;
  const spaet = spaeter(b, r.nr);

  main.innerHTML = `<div class="wrap lf-seite">
    <nav class="brot noprint" aria-label="Pfad"><a href="#/">Alle Berufe</a> <span aria-hidden="true">›</span> <a href="#/beruf/${esc(b.id)}">${esc(b.name)}</a> <span aria-hidden="true">›</span> <span>LF ${r.nr}</span></nav>
    <div class="lf-kopf st-${stGesamt}">
      <p class="kicker">Lernfeld ${r.nr}${mehrteilig ? `, aufgeteilt in ${teile.length} Teile` : ''}</p>
      <h1>${esc(teile[0].titel)}</h1>
      <p class="lf-stufe">${badge(stGesamt)} <span>${esc(STUFE_INFO[stGesamt].lang)}</span></p>
    </div>
    ${mehrteilig ? `<p class="teil-info"><span aria-hidden="true">⇄</span> Dieses Lernfeld ist auf ${teile.map((t) => `Jgst. ${esc(t.jgst)} (${t.stunden || '?'} Std.)`).join(' und ')} verteilt. Beide Teile stehen hier untereinander.</p>` : ''}
    ${teile.map((t) => teilHtml(b, t, mehrteilig)).join('')}
    ${spaet.length ? `<section class="spaeter"><h2>Wird später aufgegriffen</h2><ul>${spaet.map((s) => `<li>${lfLink(b, s.lf.nr, s.lf.teil ? ` (Teil ${s.lf.teil})` : '')}: ${esc(s.idee.titel)}</li>`).join('')}</ul></section>` : ''}
    <nav class="blaettern noprint" aria-label="Lernfelder blättern">
      ${vor != null ? `<a href="#/beruf/${esc(b.id)}/lf/${vor}" rel="prev"><span>Vorheriges</span>LF ${vor}: ${esc(lfTitel(b, vor))}</a>` : '<span></span>'}
      ${nach != null ? `<a href="#/beruf/${esc(b.id)}/lf/${nach}" rel="next" class="nach"><span>Nächstes</span>LF ${nach}: ${esc(lfTitel(b, nach))}</a>` : '<span></span>'}
    </nav>
    <p class="noprint"><a href="#/beruf/${esc(b.id)}">Zurück zum Verlauf: ${esc(b.name)}</a></p>
  </div>`;
}
