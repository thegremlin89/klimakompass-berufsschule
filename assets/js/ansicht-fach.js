// Allgemeinbildendes Fach (zum Beispiel Politik und Gesellschaft): Module nach Jahrgangsstufe,
// Detailansicht eines Moduls mit Bezügen und druckbaren Unterrichtsideen.
import { fach } from './daten.js';
import { filterPanel, filterLeiste, filterVerbinden } from './filter.js';
import { merkKnopf, merkSchluessel } from './merkliste.js';
import { musterprompt, promptBox } from './prompt.js';
import { ausarbeitung, ausgearbeitet, leitfrage, ideeBezuege, ideeAttr, ideeBezugKurz, ideeLehrplan, bezuegeListe, sprungVerbinden, pdfKnopf, zeitansatz, ideeSdg } from './impuls.js';
import { esc, badge, bezugHtml, legende, staerkste, sdgListe, STUFE_INFO, SDG, druckeBlatt, druckeAnsicht, heute, druckKopf } from './hilfen.js';

const ART = { P: 'Pflichtmodul', W: 'Wahlmodul' };
// Ein Fach kann eigene Bezeichnungen mitbringen (zum Beispiel Deutsch: Regellehrplan und Wahlpflichtmodul).
const artName = (f, a) => f.modularten?.[a] || ART[a] || '';
const bereichName = (f) => f.bereich_bezeichnung || 'Lebensbereich';
// Statt Jahrgangsstufen kann ein Plan Klassenformen nennen (Berufsvorbereitung).
const stufeName = (f, mehrzahl) => f.stufe_bezeichnung || (mehrzahl ? 'Jahrgangsstufen' : 'Jahrgangsstufe');
// Zeitrichtwert eines Moduls, fehlt er im Lehrplan, ist stunden null.
const hatStunden = (m) => typeof m.stunden === 'number';
// Alle SDGs der Bezüge eines Eintrags (für den Filter).
const sdgAttr = (bezuege) => [...new Set((bezuege || []).flatMap((x) => x.sdg || []))].join(',');

const modulLink = (f, nr) => `#/fach/${esc(f.id)}/modul/${esc(nr)}`;
const modulTitel = (f, nr) => f.module.find((m) => m.nr === nr)?.titel || '';
const ideeId = (m, n) => `idee-${m.nr.replace(/\./g, '-')}-${n}`;

function nichtGefunden(main, text) {
  main.innerHTML = `<div class="wrap"><h1>Nicht gefunden</h1><p>${esc(text)}</p><p><a href="#/?abschnitt=alle-berufe">Zu den Grundlagen für alle Berufe</a></p></div>`;
}

function modulKarte(f, m) {
  const st = staerkste(m.bezuege);
  const ideen = (m.ideen || []).length;
  const fuss = hatStunden(m) ? [`${m.stunden} Std.`] : [];
  if (ideen) fuss.push(`${ideen} ${ideen === 1 ? 'Idee' : 'Ideen'}`);
  return `<li class="lfk st-${st}" data-sdg="${sdgAttr(m.bezuege)}">
    <a href="${modulLink(f, m.nr)}">
      <span class="lfk-nr">Modul ${esc(m.nr)} · ${esc(artName(f, m.art))}</span>
      <span class="lfk-titel">${esc(m.titel)}</span>
      <span class="lfk-fuss">${badge(st)}${fuss.length ? `<span>${fuss.join(' · ')}</span>` : ''}</span>
    </a>
  </li>`;
}

function spalte(f, j) {
  const ms = f.module.filter((m) => m.jgst === j.id);
  const gruppen = [];
  for (const m of ms) {
    let g = gruppen.find((x) => x.name === m.bereich);
    if (!g) gruppen.push((g = { name: m.bereich, ms: [] }));
    g.ms.push(m);
  }
  const mitBezug = ms.filter((m) => m.bezuege?.length).length;
  return `<details class="spalte">
    <summary class="sp-kopf"><h3>${esc(j.name)}</h3>
      <span class="sp-zeile">${j.stunden ? `${j.stunden} Std. verbindlich · ` : ''}${ms.length} Module, davon ${mitBezug} mit Bezug<span class="sp-treffer"></span></span>
    </summary>
    ${gruppen.map((g) => `<div class="fachgruppe">
      <h4>${esc(g.name)}</h4>
      <ol class="lfliste">${g.ms.map((m) => modulKarte(f, m)).join('')}</ol>
    </div>`).join('')}
  </details>`;
}

function quellenHtml(f) {
  return `<details class="kasten quellen">
    <summary><span class="sum-t">Quellen</span><span class="sum-s">Lehrplan, aus dem die Angaben stammen</span></summary>
    <ul>${f.quellen.map((q) => `<li><span class="kuerzel">${esc(q.kuerzel || '')}</span> <span>${q.url ? `<a href="${esc(q.url)}" rel="noopener">${esc(q.titel)}</a>` : esc(q.titel)}${q.stand ? `, Stand ${esc(q.stand)}` : ''}${q.herausgeber ? `, ${esc(q.herausgeber)}` : ''}</span></li>`).join('')}</ul>
  </details>`;
}

export async function fachAnsicht(main, r) {
  const f = await fach(r.fach);
  if (!f) return nichtGefunden(main, `Zum Fach „${r.fach}“ gibt es noch keine Daten.`);
  const ueb = f.uebergreifend || [];
  main.innerHTML = `<div class="wrap beruf-seite fach-seite">
    <p class="kicker">${esc(f.art || 'Unterrichtsfach')} · ${esc(stufeName(f, true))} ${esc(f.jahrgangsstufen.map((j) => j.id).join(', '))}</p>
    <h1>${esc(f.name)}</h1>
    ${f.einleitung ? `<p class="lead">${esc(f.einleitung)}</p>` : ''}
    <div class="aktionen noprint">
      <button type="button" class="knopf" id="drucken">Übersicht drucken</button>
    </div>

    <div class="vorab">
      ${f.planhinweise?.length ? `<details class="kasten">
        <summary><span class="sum-t">Hinweise des Lehrplans</span><span class="sum-s">Stundenumfang, Pflicht- und Wahlmodule, Reihenfolge</span></summary>
        <ul class="punkte">${f.planhinweise.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>
      </details>` : ''}
      ${ueb.length ? `<details class="kasten" id="uebergreifend">
        <summary><span class="sum-t">Modulübergreifende Bezüge</span><span class="sum-s">${ueb.length} ${ueb.length === 1 ? 'Bezug' : 'Bezüge'} aus den einleitenden Kapiteln des Lehrplans, gültig für den gesamten Unterricht ${badge(staerkste(ueb))}</span></summary>
        <ul class="bezuege">${ueb.map((x) => bezugHtml(x)).join('')}</ul>
      </details>` : ''}
    </div>

    <section class="verlauf" aria-labelledby="h-verlauf">
      <h2 id="h-verlauf">Module nach ${esc(f.stufe_bezeichnung ? bereichName(f) : 'Jahrgangsstufe')}</h2>
      ${filterPanel('Modulen')}
      <div class="spalten" style="--n:${f.jahrgangsstufen.length}">
        ${f.jahrgangsstufen.map((j) => spalte(f, j)).join('')}
      </div>
    </section>

    ${quellenHtml(f)}
  </div>`;
  main.querySelector('#drucken').addEventListener('click', () => druckeAnsicht(main));
  filterVerbinden(main);
}


// Musterprompt einer Idee aus den Daten des Moduls. Den Ausbildungsberuf ergänzt die Lehrkraft.
function ideePrompt(f, m, i) {
  const zugeordnet = (m.bezuege || []).filter((x) => (i.zu || []).includes(x.thema));
  return musterprompt({
    beruf: '',
    lernfeld: false,
    stufe: stufeName(f),
    jgst: m.jgst,
    fach: f.name,
    einheit: `Modul ${m.nr} ${m.titel} (${artName(f, m.art)}${m.bereich ? `, ${bereichName(f)} ${m.bereich}` : ''})`,
    stunden: hatStunden(m) ? m.stunden : '',
    kompetenz: '',
    bezuege: zugeordnet.length ? zugeordnet : m.bezuege || [],
    idee: i,
    vorher: (i.baut_auf || []).map((nr) => `Modul ${nr} ${modulTitel(f, nr)}`)
  });
}

const bezugId = (m, bz) => `bezug-${String(m.nr).replace(/\W/g, '-')}-${m.bezuege.indexOf(bz)}`;

function ideeHtml(f, m, i, n) {
  const bauen = i.baut_auf || [];
  const bzs = ideeBezuege(m, i);
  const akt = `<p class="idee-akt noprint">${merkKnopf(merkSchluessel('fach', f.id, m.nr, 0, i.titel))}<button type="button" class="knopf klein-k" data-druck="${n}">Diese Idee drucken</button>${pdfKnopf(i)}</p>`;
  return `<details class="idee${ideeAttr(i, bzs)} id="${esc(ideeId(m, n))}">
    <summary><span class="idee-kopf"><span class="idee-tag">Unterrichtsidee</span>${ausgearbeitet(i) ? '<span class="idee-tag2">mit Stundenablauf</span>' : ''}<span class="idee-hinw">Vorschlag, nicht Teil des Lehrplans</span></span><span class="idee-t">${esc(i.titel)}</span>${ideeSdg(i.sdg)}${ideeBezugKurz(bzs)}<span class="idee-fuss">${i.dauer ? `<span class="idee-d">Zeitansatz: ${esc(zeitansatz(i.dauer))}</span>` : ''}<span class="idee-auf" aria-hidden="true"></span></span></summary>
    <div class="idee-body">
      ${ausgearbeitet(i) ? akt.replace('class="idee-akt', 'class="idee-akt idee-akt-oben') : ''}
      ${leitfrage(i)}
      <p>${esc(i.beschreibung)}</p>
      ${ideeLehrplan(bzs, (x) => bezugId(m, x))}
      ${ausarbeitung(i, { stunden: hatStunden(m) ? m.stunden : 0 })}
      ${bauen.length ? `<p class="baut"><span class="baut-l">Baut auf:</span> ${bauen.map((x) => `<a href="${modulLink(f, x)}">Modul ${esc(x)}</a> <span class="klein">${esc(modulTitel(f, x))}</span>`).join('<br>')}</p>` : ''}
      ${promptBox(ideePrompt(f, m, i))}
      ${akt}
    </div>
  </details>`;
}

export function ideeBlatt(f, m, i) {
  const q = f.quellen[0];
  const zugeordnet = m.bezuege.filter((x) => (i.zu || []).includes(x.thema));
  const bz = zugeordnet.length ? zugeordnet : m.bezuege;
  const vorher = (i.baut_auf || []).map((nr) => `<li><b>Modul ${esc(nr)}</b> ${esc(modulTitel(f, nr))}</li>`);
  const meta = [`${stufeName(f)} ${m.jgst}`, artName(f, m.art), hatStunden(m) ? `Zeitrichtwert ${m.stunden} Std.` : '', i.dauer ? `Zeitansatz: ${zeitansatz(i.dauer)}` : ''].filter(Boolean);
  return `<article class="blatt${ausgearbeitet(i) ? ' lang' : ''}">
    ${druckKopf('Unterrichtsidee')}
    <header class="bl-kopf">
      <p class="bl-beruf">${esc(f.name)}</p>
      <p class="bl-lf">Modul ${esc(m.nr)}: ${esc(m.titel)}</p>
      <p class="bl-meta">${meta.map(esc).join(' · ')}</p>
    </header>
    <h1>${esc(i.titel)}</h1>
    ${i.sdg?.length ? `<p class="bl-sdg">${i.sdg.map((n) => `SDG ${n} ${esc(SDG[n])}`).join(' · ')}</p>` : ''}
    ${leitfrage(i)}
    ${bz.length ? `<section><h2>Bezug zum Lehrplan</h2><ul class="bl-bezuege">${bz
      .map((x) => `<li><span class="bl-st">${esc(STUFE_INFO[x.stufe].name)}</span><span><b>${esc(x.thema)}:</b> ${x.zitat ? `„${esc(x.text)}“` : esc(x.text)} <span class="klein">(${esc(x.fundstelle || '')})</span></span></li>`)
      .join('')}</ul></section>` : ''}
    <section><h2>Idee</h2><p>${esc(i.beschreibung)}</p>${ausarbeitung(i, { stunden: hatStunden(m) ? m.stunden : 0, druck: true })}</section>
    ${vorher.length ? `<section><h2>Baut auf</h2><ul class="bl-liste">${vorher.join('')}</ul></section>` : ''}
    <section class="bl-notiz"><h2>Notizen</h2><div class="linien"></div></section>
    <footer class="bl-fuss">Vorschlag aus „Nachhaltig unterrichten“, nicht Teil des Lehrplans. Bezüge nach: ${esc(q ? `${q.titel} (${q.stand})` : 'Lehrplan')}. Gedruckt am ${heute()}.</footer>
  </article>`;
}

function blattLink(f, nr, rel) {
  const vor = rel === 'prev';
  const art = vor ? 'Vorheriges Modul' : 'Nächstes Modul';
  return `<a href="${modulLink(f, nr)}" rel="${rel}" class="${vor ? 'zurueck' : 'weiter'}" aria-label="${esc(`${art}: Modul ${nr} ${modulTitel(f, nr)}`)}">
    <span class="bl-pfeil" aria-hidden="true">${vor ? '←' : '→'}</span>
    <span class="bl-text"><span class="bl-art">${art}</span><span class="bl-lf">Modul ${esc(nr)}</span><span class="bl-titel">${esc(modulTitel(f, nr))}</span></span>
  </a>`;
}

export async function modulAnsicht(main, r) {
  const f = await fach(r.fach);
  if (!f) return nichtGefunden(main, `Zum Fach „${r.fach}“ gibt es noch keine Daten.`);
  const pos = f.module.findIndex((m) => m.nr === r.modul);
  const m = f.module[pos];
  if (!m) return nichtGefunden(main, `Modul „${r.modul}“ gibt es im Lehrplan ${f.name} nicht.`);
  const vor = f.module[pos - 1];
  const nach = f.module[pos + 1];
  const st = staerkste(m.bezuege);
  const meta = [
    [stufeName(f), m.jgst],
    [bereichName(f), m.bereich],
    ['Art', artName(f, m.art) || m.art],
    hatStunden(m) ? ['Zeitrichtwert', `${m.stunden} ${m.stunden === 1 ? 'Stunde' : 'Stunden'}`] : null,
    ['Fundstelle', m.fundstelle]
  ].filter(Boolean);
  const hatIdeen = (m.ideen || []).length > 0;
  main.innerHTML = `<div class="wrap lf-seite">
    <nav class="brot noprint" aria-label="Pfad"><a href="#/">Alle Berufe</a> <span aria-hidden="true">›</span> <a href="#/fach/${esc(f.id)}">${esc(f.name)}</a> <span aria-hidden="true">›</span> <span>Modul ${esc(m.nr)}</span></nav>
    <p class="druck-only druck-beruf">${esc(f.name)}</p>
    <div class="lf-kopf st-${st}">
      <p class="kicker">Modul ${esc(m.nr)} · ${esc(artName(f, m.art))}</p>
      <h1>${esc(m.titel)}</h1>
      <p class="lf-stufe">${badge(st)}</p>
    </div>
    <div class="aktionen noprint">
      <button type="button" class="knopf" id="lf-drucken">Modul drucken</button>
    </div>
    ${filterLeiste()}
    <section class="teil st-${st}">
      <dl class="meta">${meta.map(([k, v]) => `<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>
      ${hatIdeen ? `<section class="abschnitt ab-ideen"><h2>Unterrichtsideen</h2><div class="ideen">${m.ideen.map((i, n) => ideeHtml(f, m, i, n)).join('')}</div></section>` : ''}
      <section class="abschnitt">
        <h2>Bezüge im Lehrplan</h2>
        ${m.bezuege.length
          ? bezuegeListe(m, (x) => bezugId(m, x), (n) => ideeId(m, n))
          : '<p class="klein">Im Lehrplantext dieses Moduls wurde kein Anknüpfungspunkt gefunden. Die modulübergreifenden Bezüge gelten trotzdem.</p>'}
      </section>
      ${m.hinweis ? `<p class="anm"><span class="anm-l">Anmerkung:</span> ${esc(m.hinweis)}</p>` : ''}
    </section>
    <p class="druck-only bl-fuss">Nachhaltig unterrichten. Unterrichtsideen sind Vorschläge und nicht Teil des Lehrplans. Gedruckt am ${heute()}.</p>
    <nav class="blaettern noprint" aria-label="Module blättern">
      ${vor ? blattLink(f, vor.nr, 'prev') : '<span></span>'}
      ${nach ? blattLink(f, nach.nr, 'next') : '<span></span>'}
    </nav>
    <p class="noprint"><a href="#/fach/${esc(f.id)}">Zurück zur Übersicht: ${esc(f.name)}</a></p>
  </div>`;

  sprungVerbinden(main);
  main.querySelector('#lf-drucken').addEventListener('click', () => druckeAnsicht(main));
  main.querySelectorAll('[data-druck]').forEach((btn) =>
    btn.addEventListener('click', () => druckeBlatt(ideeBlatt(f, m, m.ideen[Number(btn.dataset.druck)])))
  );
  filterVerbinden(main);
}
