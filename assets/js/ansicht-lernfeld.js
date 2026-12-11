// Detailansicht eines Lernfelds. Aufgeteilte Lernfelder (Teil 1 und 2) stehen gemeinsam auf einer Seite.
// Jede Unterrichtsidee lässt sich als eigenes A4-Blatt drucken, das ganze Lernfeld ebenfalls.
import { beruf, lfNummern, lfTeile } from './daten.js';
import { esc, badge, bezugHtml, lfStufe, pruefHinweis, sdgListe, staerkste, STUFE_INFO, SDG, druckeBlatt, druckeAnsicht, heute } from './hilfen.js';
import { nichtGefunden } from './ansicht-beruf.js';
import { filterLeiste, filterVerbinden } from './filter.js';

const lfTitel = (b, nr) => b.lernfelder.find((x) => x.nr === nr)?.titel || '';
const lfLink = (b, nr, zusatz = '') => `<a href="#/beruf/${esc(b.id)}/lf/${nr}">LF ${nr}${zusatz}</a>`;
// Blätterknopf zum vorherigen oder nächsten Lernfeld (Pfeil, Nummer, Titel; Titel auf schmalen Bildschirmen ausgeblendet).
function blattLink(b, nr, rel) {
  const vor = rel === 'prev';
  const art = vor ? 'Vorheriges Lernfeld' : 'Nächstes Lernfeld';
  return `<a href="#/beruf/${esc(b.id)}/lf/${nr}" rel="${rel}" class="${vor ? 'zurueck' : 'weiter'}" aria-label="${esc(`${art}: LF ${nr} ${lfTitel(b, nr)}`)}">
    <span class="bl-pfeil" aria-hidden="true">${vor ? '←' : '→'}</span>
    <span class="bl-text"><span class="bl-art">${art}</span><span class="bl-lf">LF ${nr}</span><span class="bl-titel">${esc(lfTitel(b, nr))}</span></span>
  </a>`;
}

const fachName = (b, id) => b.faecher.find((f) => f.id === id)?.name || '';
const jgName = (b, id) => b.jahrgangsstufen.find((j) => j.id === id)?.name || `Jgst. ${id}`;

// Wo wird dieses Lernfeld später in Unterrichtsideen aufgegriffen?
function spaeter(b, nr) {
  const treffer = [];
  for (const lf of b.lernfelder) {
    if (lf.nr === nr) continue;
    for (const i of lf.ideen || []) if ((i.baut_auf || []).includes(nr)) treffer.push({ lf, idee: i });
  }
  return treffer;
}

// Optionale Ausarbeitung einer Idee (ziele, ablauf, material), siehe docs/DATENMODELL.md.
function ausarbeitung(i) {
  let h = '';
  if (i.ziele?.length) h += `<h4>Ziele</h4><ul class="punkte">${i.ziele.map((z) => `<li>${esc(z)}</li>`).join('')}</ul>`;
  if (i.ablauf?.length)
    h += `<h4>Ablauf</h4><ol class="ablauf">${i.ablauf
      .map((a) => `<li><span class="ab-k"><b>${esc(a.phase || '')}</b>${a.dauer ? ` <span>${esc(a.dauer)}</span>` : ''}</span><span>${esc(a.text || '')}</span></li>`)
      .join('')}</ol>`;
  if (i.material?.length) h += `<h4>Material</h4><ul class="punkte">${i.material.map((z) => `<li>${esc(z)}</li>`).join('')}</ul>`;
  return h;
}

function ideeHtml(b, lf, i, n) {
  const bauen = i.baut_auf || [];
  return `<details class="idee" id="${esc(ideeId(lf, n))}">
    <summary><span class="idee-t">${esc(i.titel)}</span>${i.dauer ? `<span class="idee-d">${esc(i.dauer)}</span>` : ''}</summary>
    <div class="idee-body">
      <p>${esc(i.beschreibung)}</p>
      ${ausarbeitung(i)}
      ${bauen.length ? `<p class="baut"><span class="baut-l">Baut auf:</span> ${bauen.map((x) => `${lfLink(b, x)} <span class="klein">${esc(lfTitel(b, x))}</span>`).join('<br>')}</p>` : ''}
      ${sdgListe(i.sdg)}
      <p class="idee-akt noprint"><button type="button" class="knopf klein-k" data-druck="${esc(`${lf.nr}|${lf.teil || 0}|${n}`)}">Diese Idee drucken</button></p>
    </div>
  </details>`;
}

const ideeId = (lf, n) => `idee-${lf.nr}-${lf.teil || 0}-${n}`;

// Bezüge mit den zugehörigen Unterrichtsideen (Feld "zu" der Idee nennt das Thema des Bezugs).
// Passt eine Idee zu mehreren Bezügen, steht sie beim ersten vollständig, bei den weiteren als Verweis.
function bezuegeMitIdeen(b, lf) {
  const ideen = (lf.ideen || []).map((i, n) => ({ i, n }));
  const gezeigt = new Set();
  const liste = lf.bezuege.map((bz) => {
    const passend = ideen.filter(({ i }) => (i.zu || []).includes(bz.thema));
    const teile = passend.map(({ i, n }) => {
      if (gezeigt.has(n)) return `<p class="idee-verweis">Siehe Unterrichtsidee oben: <a href="#${esc(ideeId(lf, n))}" data-idee="${esc(ideeId(lf, n))}">${esc(i.titel)}</a></p>`;
      gezeigt.add(n);
      return ideeHtml(b, lf, i, n);
    });
    const zusatz = teile.length
      ? `<div class="bz-ideen"><p class="bz-ideen-l">${passend.length === 1 ? 'Unterrichtsidee' : 'Unterrichtsideen'}</p>${teile.join('')}</div>`
      : '';
    return bezugHtml(bz, zusatz);
  });
  const rest = ideen.filter(({ n }) => !gezeigt.has(n));
  return { bezuege: `<ul class="bezuege">${liste.join('')}</ul>`, rest };
}

// Druckblatt einer Unterrichtsidee: alles, was die Lehrkraft im Unterricht braucht, auf einer Seite.
function ideeBlatt(b, lf, i) {
  // Quelle des Lernfelds: das längste Kürzel, mit dem die Fundstelle beginnt (zum Beispiel "LPR 10" vor "LPR").
  const lpr = b.quellen
    .filter((q) => q.kuerzel && (lf.fundstelle || '').startsWith(q.kuerzel))
    .sort((x, y) => y.kuerzel.length - x.kuerzel.length)[0];
  // Auf dem Blatt stehen die Bezüge, denen die Idee zugeordnet ist (sonst alle des Lernfelds).
  const zugeordnet = (lf.bezuege || []).filter((x) => (i.zu || []).includes(x.thema));
  const bezuegeIdee = zugeordnet.length ? zugeordnet : lf.bezuege || [];
  const vorher = (i.baut_auf || []).map((nr) => {
    const ideen = lfTeile(b, nr).flatMap((t) => t.ideen || []).map((x) => x.titel);
    return `<li><b>LF ${nr}</b> ${esc(lfTitel(b, nr))}${ideen.length ? `<br><span class="klein">Ideen dort: ${ideen.map(esc).join(', ')}</span>` : ''}</li>`;
  });
  const meta = [
    jgName(b, lf.jgst),
    fachName(b, lf.fach),
    lf.stunden ? `Zeitrichtwert ${lf.stunden} Std.` : '',
    i.dauer ? `Umfang der Idee: ${i.dauer}` : ''
  ].filter(Boolean);
  return `<article class="blatt">
    <header class="bl-kopf">
      <p class="bl-marke">BNE-Kompass Berufsschule · Unterrichtsidee</p>
      <p class="bl-beruf">${esc(b.name)}</p>
      <p class="bl-lf">Lernfeld ${lf.nr}${lf.teil ? ` (Teil ${lf.teil})` : ''}: ${esc(lf.titel)}</p>
      <p class="bl-meta">${meta.map(esc).join(' · ')}</p>
    </header>
    <h1>${esc(i.titel)}</h1>
    <section><h2>Idee</h2><p>${esc(i.beschreibung)}</p>${ausarbeitung(i)}</section>
    ${bezuegeIdee.length ? `<section><h2>Bezug zum Lehrplan</h2><ul class="bl-bezuege">${bezuegeIdee
      .map((x) => `<li><span class="bl-st">${esc(STUFE_INFO[x.stufe].name)}</span><span><b>${esc(x.thema)}:</b> ${x.zitat ? `„${esc(x.text)}“` : esc(x.text)} <span class="klein">(${esc(x.fundstelle || '')})</span></span></li>`)
      .join('')}</ul></section>` : ''}
    ${vorher.length ? `<section><h2>Baut auf</h2><ul class="bl-liste">${vorher.join('')}</ul></section>` : ''}
    ${i.sdg?.length ? `<section><h2>Nachhaltigkeitsziele (SDGs)</h2><p>${i.sdg.map((n) => `${n} ${esc(SDG[n])}`).join(' · ')}</p></section>` : ''}
    <section class="bl-notiz"><h2>Notizen</h2><div class="linien"></div></section>
    <footer class="bl-fuss">Vorschlag aus dem BNE-Kompass Berufsschule, nicht Teil des Lehrplans. Bezüge nach: ${esc(lpr ? `${lpr.titel} (${lpr.stand})` : 'Lehrplan')}. Gedruckt am ${heute()}.</footer>
  </article>`;
}

function teilHtml(b, lf, mehrteilig) {
  const jg = b.jahrgangsstufen.find((j) => j.id === lf.jgst);
  const meta = [
    ['Jahrgangsstufe', jg ? `${jg.name}${jg.ausbildungsjahr ? `, ${jg.ausbildungsjahr}` : ''}` : lf.jgst],
    ['Unterrichtsfach', fachName(b, lf.fach) || 'noch offen'],
    ['Zeitrichtwert', lf.stunden ? `${lf.stunden} Stunden` : 'noch offen'],
    ['davon fachpraktisch (fpL)', lf.fpl != null ? `${lf.fpl} Stunden` : lf.ausstehend ? 'noch offen' : 'nicht ausgewiesen'],
    ['Fundstelle', lf.fundstelle || 'noch offen']
  ];
  const st = lfStufe(lf);
  const H = mehrteilig ? 'h3' : 'h2';
  const bz = lf.bezuege?.length ? bezuegeMitIdeen(b, lf) : null;
  const restIdeen = bz ? bz.rest : (lf.ideen || []).map((i, n) => ({ i, n }));
  const abschnitt = (titel, inhalt) => `<section class="abschnitt"><${H}>${titel}</${H}>${inhalt}</section>`;
  return `<section class="teil st-${st}">
    ${mehrteilig ? `<h2 class="teil-h">Teil ${lf.teil}: ${esc(jg?.name || lf.jgst)} ${badge(st)}</h2>` : ''}
    <dl class="meta">${meta.map(([k, v]) => `<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>
    ${lf.ausstehend ? `<p class="hinweis-aus"><b>Lehrplantext folgt.</b> ${esc(STUFE_INFO.ausstehend.erkl)}</p>` : ''}
    ${lf.kompetenz ? abschnitt('Kompetenzbeschreibung', `<p class="kompetenz">${esc(lf.kompetenz)} <span class="sinn">(sinngemäß)</span></p>`) : ''}
    ${bz ? abschnitt(bz.rest.length < (lf.ideen || []).length ? 'Bezüge im Lehrplan und Unterrichtsideen' : 'Bezüge im Lehrplan',
        `${bz.rest.length < (lf.ideen || []).length ? `<p class="klein">Unter jedem Bezug stehen passende Unterrichtsideen. Sie sind Vorschläge, nicht aus dem Lehrplan, und bauen auf früheren Lernfeldern auf.<span class="noprint"> Jede Idee lässt sich einzeln als Blatt drucken.</span></p>` : ''}${bz.bezuege}`)
      : lf.ausstehend ? '' : abschnitt('Bezüge im Lehrplan', '<p class="klein">Im Lehrplantext dieses Lernfelds wurde kein Anknüpfungspunkt gefunden. Die übergreifenden Bezüge gelten trotzdem.</p>')}
    ${restIdeen.length ? abschnitt(bz && restIdeen.length < lf.ideen.length ? 'Weitere Unterrichtsideen' : 'Unterrichtsideen', `<p class="klein">Vorschläge, nicht aus dem Lehrplan. Sie bauen auf früheren Lernfeldern auf.<span class="noprint"> Jede Idee lässt sich einzeln als Blatt drucken.</span></p><div class="ideen">${restIdeen.map(({ i, n }) => ideeHtml(b, lf, i, n)).join('')}</div>`) : ''}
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
  const stGesamt = teile.every((t) => t.ausstehend) ? 'ausstehend' : staerkste(teile.flatMap((t) => t.bezuege || []));
  const spaet = spaeter(b, r.nr);
  const hatIdeen = teile.some((t) => t.ideen?.length);

  main.innerHTML = `<div class="wrap lf-seite">
    <nav class="brot noprint" aria-label="Pfad"><a href="#/">Alle Berufe</a> <span aria-hidden="true">›</span> <a href="#/beruf/${esc(b.id)}">${esc(b.name)}</a> <span aria-hidden="true">›</span> <span>LF ${r.nr}</span></nav>
    <p class="druck-only druck-beruf">${esc(b.name)}</p>
    <div class="lf-kopf st-${stGesamt}">
      <p class="kicker">Lernfeld ${r.nr}${mehrteilig ? `, aufgeteilt in ${teile.length} Teile` : ''}</p>
      <h1>${esc(teile[0].titel)}</h1>
      <p class="lf-stufe">${badge(stGesamt)} <span>${esc(STUFE_INFO[stGesamt].lang)}</span></p>
    </div>
    <div class="aktionen noprint">
      <button type="button" class="knopf" id="lf-drucken">Lernfeld drucken</button>
      ${hatIdeen ? '<span class="klein">Einzelne Unterrichtsideen lassen sich direkt bei der Idee drucken.</span>' : ''}
    </div>
    ${filterLeiste()}
    ${mehrteilig ? `<p class="teil-info"><span aria-hidden="true">⇄</span> Dieses Lernfeld ist auf ${teile.map((t) => `Jgst. ${esc(t.jgst)} (${t.stunden || '?'} Std.)`).join(' und ')} verteilt. Beide Teile stehen hier untereinander.</p>` : ''}
    ${teile.map((t) => teilHtml(b, t, mehrteilig)).join('')}
    ${spaet.length ? `<section class="spaeter"><h2>Wird später aufgegriffen</h2><ul>${spaet.map((s) => `<li>${lfLink(b, s.lf.nr, s.lf.teil ? ` (Teil ${s.lf.teil})` : '')}: ${esc(s.idee.titel)}</li>`).join('')}</ul></section>` : ''}
    <p class="druck-only bl-fuss">BNE-Kompass Berufsschule. Unterrichtsideen sind Vorschläge und nicht Teil des Lehrplans. Gedruckt am ${heute()}.</p>
    <nav class="blaettern noprint" aria-label="Lernfelder blättern">
      ${vor != null ? blattLink(b, vor, 'prev') : '<span></span>'}
      ${nach != null ? blattLink(b, nach, 'next') : '<span></span>'}
    </nav>
    <p class="noprint"><a href="#/beruf/${esc(b.id)}">Zurück zum Verlauf: ${esc(b.name)}</a></p>
  </div>`;

  main.querySelectorAll('[data-idee]').forEach((a) =>
    a.addEventListener('click', (e) => {
      e.preventDefault();
      const ziel = main.querySelector(`#${a.dataset.idee}`);
      if (!ziel) return;
      ziel.open = true;
      ziel.scrollIntoView({ behavior: 'smooth', block: 'start' });
      ziel.querySelector('summary').focus({ preventScroll: true });
    })
  );
  main.querySelector('#lf-drucken').addEventListener('click', () => druckeAnsicht(main));
  main.querySelectorAll('[data-druck]').forEach((btn) =>
    btn.addEventListener('click', () => {
      const [nr, teil, n] = btn.dataset.druck.split('|').map(Number);
      const lf = b.lernfelder.find((x) => x.nr === nr && (x.teil || 0) === teil);
      druckeBlatt(ideeBlatt(b, lf, lf.ideen[n]));
    })
  );
  filterVerbinden(main);
}
