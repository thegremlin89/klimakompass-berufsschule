// Verlaufsansicht eines Berufs: Jahrgangsstufen als Spalten, Lernfelder nach Fach gruppiert.
import { beruf, lfTeile } from './daten.js';
import { filterPanel, filterVerbinden } from './filter.js';
import { esc, badge, bezugHtml, legende, lfStufe, pruefHinweis, staerkste, zahl, STUFE_INFO, druckeAnsicht } from './hilfen.js';

const stundentafelForm = { wert: 'teilzeit' };
// Alle SDGs der Bezüge eines Eintrags (für den Filter).
const sdgAttr = (bezuege) => [...new Set((bezuege || []).flatMap((x) => x.sdg || []))].join(',');


export function nichtGefunden(main, id) {
  main.innerHTML = `<div class="wrap"><h1>Beruf nicht gefunden</h1><p>Zu „${esc(id)}“ gibt es noch keine Daten.</p><p><a href="#/">Zur Berufsauswahl</a></p></div>`;
}

export function berufKopf(b, feld, eintrag, unterzeile = '') {
  const jahre = b.dauer_monate ? `${zahl(b.dauer_monate / 12)} Jahre Ausbildung` : '';
  return `<p class="kicker">${esc(feld?.name || '')}${jahre ? ` · ${esc(jahre)}` : ''}</p>
    <h1>${esc(b.name)}${unterzeile}</h1>
    ${eintrag.status === 'in-arbeit' ? `<p class="status-zeile"><span class="status status-in-arbeit">in Arbeit</span> ${esc(eintrag.hinweis || '')}</p>` : ''}`;
}

// Kurze Zeile zum Lernfeld, die auch die zusammengehörigen Teile nennt.
function teilText(b, lf) {
  if (!lf.teil) return '';
  const teile = lfTeile(b, lf.nr);
  const andere = teile.filter((t) => t !== lf).map((t) => `Jgst. ${t.jgst}`);
  const richtung = lf.teil === 1 ? 'weiter in' : 'Beginn in';
  return `<span class="lfk-teil"><span aria-hidden="true">⇄</span> Teil ${lf.teil} von ${teile.length}, ${richtung} ${esc(andere.join(', '))}</span>`;
}

function lfKarte(b, lf) {
  const st = lfStufe(lf);
  const ideen = (lf.ideen || []).length;
  const fuss = [];
  if (lf.stunden) fuss.push(`${lf.stunden} Std.`);
  if (ideen) fuss.push(`${ideen} ${ideen === 1 ? 'Idee' : 'Ideen'}`);
  return `<li class="lfk st-${st}${lf.teil ? ' geteilt' : ''}" data-nr="${lf.nr}" data-sdg="${sdgAttr(lf.bezuege)}">
    <a href="#/beruf/${esc(b.id)}/lf/${lf.nr}">
      <span class="lfk-nr">LF ${lf.nr}</span>
      <span class="lfk-titel">${esc(lf.titel)}</span>
      ${teilText(b, lf)}
      <span class="lfk-fuss">${badge(st)}${fuss.length ? `<span>${fuss.join(' · ')}</span>` : ''}</span>
      ${lf.ausstehend ? '<span class="lfk-aus">Lehrplantext folgt</span>' : ''}
    </a>
  </li>`;
}

function spalte(b, j) {
  const lfs = b.lernfelder.filter((lf) => lf.jgst === j.id);
  const gruppen = [];
  for (const lf of lfs) {
    const key = lf.fach || '';
    let g = gruppen.find((x) => x.key === key);
    if (!g) gruppen.push((g = { key, lfs: [] }));
    g.lfs.push(lf);
  }
  const fachName = (id) => b.faecher.find((f) => f.id === id)?.name || 'Unterrichtsfach noch offen';
  const stunden = lfs.reduce((s, lf) => s + (lf.stunden || 0), 0);
  // Jahrgangsstufen stehen untereinander und sind anfangs zugeklappt.
  const anzahl = lfs.length;
  return `<details class="spalte">
    <summary class="sp-kopf">
      <h3>${esc(j.name)}</h3>
      <span class="sp-zeile">${esc(j.ausbildungsjahr || '')}${stunden ? ` · ${stunden} Std.` : ''}${anzahl ? ` · ${anzahl} ${anzahl === 1 ? 'Lernfeldeintrag' : 'Lernfeldeinträge'}` : ''}<span class="sp-treffer"></span></span>
    </summary>
    ${j.hinweis ? `<p class="sp-hinweis">${esc(j.hinweis)}</p>` : ''}
    ${gruppen.length ? gruppen.map((g) => `<div class="fachgruppe">
      <h4>${esc(fachName(g.key))}</h4>
      <ol class="lfliste">${g.lfs.map((lf) => lfKarte(b, lf)).join('')}</ol>
    </div>`).join('') : '<p class="klein">Keine Lernfelder erfasst.</p>'}
  </details>`;
}

// Kleiner Klimastreifen des Berufs: ein Feld pro Lernfeldeintrag in Plan-Reihenfolge.
function berufsstreifen(b) {
  const zaehl = { explizit: 0, direkt: 0, indirekt: 0, keiner: 0, ausstehend: 0 };
  const felder = b.lernfelder.map((lf) => {
    const st = lfStufe(lf);
    zaehl[st]++;
    return `<i class="st-${st}" title="LF ${lf.nr}${lf.teil ? ` Teil ${lf.teil}` : ''}: ${esc(STUFE_INFO[st].name)}"></i>`;
  });
  const text = ['explizit', 'direkt', 'indirekt', 'keiner', 'ausstehend']
    .filter((s) => zaehl[s])
    .map((s) => `<li>${badge(s)} <b>${zaehl[s]}</b></li>`)
    .join('');
  return `<div class="bstreifen">
    <div class="bs-felder" aria-hidden="true">${felder.join('')}</div>
    <ul class="bs-zahlen" aria-label="Lernfeldeinträge nach stärkstem Bezug">${text}</ul>
  </div>`;
}

// Stundentafel der Grundstufe (Jgst. 10): eigener Plan, unabhängig von der Unterrichtsform des Berufs.
function stundentafelGrundstufe(gs) {
  const t = gs?.stundentafel;
  if (!t) return '';
  return `<div class="st-gs">
    <h3 class="st-titel">Jahrgangsstufe 10</h3>
    <p class="klein">${esc(t.beschreibung || '')}</p>
    <div class="tabwrap"><table class="stafel">
      <caption class="sr">Stundentafel Jahrgangsstufe 10</caption>
      <thead><tr><th scope="col">Fach</th>${t.spalten.map((s) => `<th scope="col">Jgst. ${esc(s)}</th>`).join('')}</tr></thead>
      <tbody>${t.zeilen.map((z) => `<tr><th scope="row">${esc(z.fach)}</th>${z.werte.map((w) => `<td>${zahl(w)}</td>`).join('')}</tr>`).join('')}</tbody>
    </table></div>
    ${t.fundstelle ? `<p class="fund">Fundstelle: ${esc(t.fundstelle)}</p>` : ''}
  </div>`;
}

function stundentafel(t, gs) {
  if (!t) return '';
  const g = stundentafelGrundstufe(gs);
  const tab = (form) => {
    const d = t[form];
    if (!d) return '';
    return `<div class="st-form" data-form="${form}"${stundentafelForm.wert === form ? '' : ' hidden'}>
      <p class="klein">${esc(d.beschreibung || '')}</p>
      <div class="tabwrap"><table class="stafel">
        <caption class="sr">Stundentafel ${form === 'teilzeit' ? 'Teilzeitunterricht' : 'Blockunterricht'}</caption>
        <thead><tr><th scope="col">Fach</th>${d.spalten.map((s) => `<th scope="col">Jgst. ${esc(s)}</th>`).join('')}</tr></thead>
        <tbody>${d.zeilen.map((z) => `<tr><th scope="row">${esc(z.fach)}</th>${z.werte.map((w) => `<td>${zahl(w)}</td>`).join('')}</tr>`).join('')}</tbody>
      </table></div>
    </div>`;
  };
  return `<details class="kasten" id="stundentafel">
    <summary><span class="sum-t">Stundentafel</span><span class="sum-s">Wochenstunden je Fach, Teilzeit oder Block</span></summary>
    ${g}
    ${g ? `<h3 class="st-titel">Jahrgangsstufen ${esc(t.teilzeit?.spalten?.[0] || t.block?.spalten?.[0] || '')} bis ${esc((t.teilzeit || t.block).spalten.at(-1))}</h3>` : ''}
    <div class="umschalter" role="group" aria-label="Unterrichtsform">
      <button type="button" data-form="teilzeit" aria-pressed="${stundentafelForm.wert === 'teilzeit'}">Teilzeit</button>
      <button type="button" data-form="block" aria-pressed="${stundentafelForm.wert === 'block'}">Block</button>
    </div>
    ${tab('teilzeit')}${tab('block')}
    ${t.fundstelle ? `<p class="fund">Fundstelle: ${esc(t.fundstelle)}</p>` : ''}
  </details>`;
}

// Grundlagen für alle Berufe (Startseite).
export function gemeinsamHtml(g) {
  const sbp = g.standardberufsbildposition;
  const recht = g.rechtsgrundlagen || [];
  const kasten = (titel, unter, inhalt) => `<details class="kasten">
    <summary><span class="sum-t">${titel}</span><span class="sum-s">${unter}</span></summary>
    ${inhalt}
  </details>`;
  return `<section class="gemeinsam" id="alle-berufe" aria-labelledby="h-gem">
    <h2 id="h-gem">Für alle Berufe</h2>
    <p class="lead-k">Diese Grundlagen gelten für jeden Ausbildungsberuf in Bayern.</p>
    <div class="gem-liste">
      ${recht.length ? kasten('Rechtsgrundlagen in Bayern', `Bayerische Verfassung und Bayerisches Gesetz über das Erziehungs- und Unterrichtswesen ${badge(staerkste(recht))}`,
        `<ul class="bezuege">${recht.map((x) => bezugHtml(x)).join('')}</ul>`) : ''}
      ${g.bildungsauftrag ? kasten('Bildungsauftrag der Berufsschule', `Einführung der Lehrplanrichtlinien ${badge(g.bildungsauftrag.stufe)}`,
        `<ul class="bezuege">${bezugHtml({ thema: 'Ökologische Verantwortung', ...g.bildungsauftrag })}</ul>`) : ''}
      ${sbp ? kasten(`Standardberufsbildposition „${esc(sbp.titel)}“`, 'Lernziele in neu geordneten Ausbildungsordnungen',
        `<p class="klein">${esc(sbp.gilt_fuer || '')}</p>
        <ol class="lernziele">${sbp.lernziele.map((z) => `<li>${esc(z)}</li>`).join('')}</ol>
        ${sbp.quelle?.titel ? `<p class="fund">Quelle: ${esc(sbp.quelle.titel)}</p>` : ''}
        ${sbp.geprueft === false || sbp.hinweis ? pruefHinweis(sbp.hinweis || 'Wortlaut noch nicht geprüft.') : ''}`) : ''}
      ${kasten('Allgemeinbildende Fächer', 'Politik und Gesellschaft, Deutsch, Religionslehre, Ethik, Sport',
        `<ul class="allg">${(g.allgemeinbildung || []).map((f) => `<li>
          <div class="allg-kopf"><strong>${f.datei ? `<a href="#/fach/${esc(f.id)}">${esc(f.fach)}</a>` : esc(f.fach)}</strong>${f.bezuege?.length ? badge(staerkste(f.bezuege)) : ''}</div>
          ${f.bezuege?.length ? `<ul class="bezuege">${f.bezuege.map((x) => bezugHtml(x)).join('')}</ul>` : ''}
          ${f.hinweis ? `<p class="klein">${esc(f.hinweis)}${f.datei ? ` <a href="#/fach/${esc(f.id)}">Module, Bezüge und Unterrichtsideen</a>` : ''}</p>` : ''}
        </li>`).join('')}</ul>`)}
    </div>
  </section>`;
}

function quellenHtml(b) {
  return `<details class="kasten quellen">
    <summary><span class="sum-t">Quellen</span><span class="sum-s">${b.quellen.length} ${b.quellen.length === 1 ? 'Lehrplan oder Ordnung' : 'Lehrpläne und Ordnungen'}, aus denen die Angaben stammen</span></summary>
    <ul>${b.quellen.map((q) => `<li><span class="kuerzel">${esc(q.kuerzel || '')}</span> <span>${q.url ? `<a href="${esc(q.url)}" rel="noopener">${esc(q.titel)}</a>` : esc(q.titel)}${q.stand ? `, Stand ${esc(q.stand)}` : ''}${q.herausgeber ? `, ${esc(q.herausgeber)}` : ''}</span></li>`).join('')}</ul>
  </details>`;
}

export async function berufAnsicht(main, r) {
  const daten = await beruf(r.id);
  if (!daten) return nichtGefunden(main, r.id);
  const { beruf: b, feld, eintrag } = daten;
  const ueb = b.uebergreifend || [];

  main.innerHTML = `<div class="wrap beruf-seite">
    <div class="kopfzeile">
      <div>${berufKopf(b, feld, eintrag)}</div>
      <div class="aktionen noprint">
        <a class="knopf haupt" href="#/beruf/${esc(b.id)}/planung">Jahresplanung</a>
        <button type="button" class="knopf" id="drucken">Übersicht drucken</button>
      </div>
    </div>
    ${b.einleitung ? `<p class="lead">${esc(b.einleitung)}</p>` : ''}

    <div class="vorab">
      ${stundentafel(b.stundentafel, b.grundstufe)}
      ${ueb.length ? `<details class="kasten" id="uebergreifend">
        <summary><span class="sum-t">Lernfeldübergreifende Bezüge</span><span class="sum-s">${ueb.length} ${ueb.length === 1 ? 'Bezug' : 'Bezüge'} aus Vorbemerkungen der Lehrpläne und aus der Ausbildungsordnung, gültig für den gesamten Unterricht ${badge(staerkste(ueb))}</span></summary>
        <ul class="bezuege">${ueb.map(bezugHtml).join('')}</ul>
      </details>` : ''}
    </div>

    <section class="verlauf" aria-labelledby="h-verlauf">
      <div class="verlauf-kopf">
        <h2 id="h-verlauf">Verlauf der Ausbildung</h2>
        <details class="leg-mini noprint"><summary>Erläuterung der Farben</summary>${legende()}</details>
      </div>
      ${berufsstreifen(b)}
      ${filterPanel('Lernfeldeinträgen')}
      <p class="klein noprint">Jede Jahrgangsstufe lässt sich aufklappen. Die Detailansicht eines Lernfelds enthält die Fundstellen im Lehrplan und druckbare Unterrichtsideen.</p>
      <div class="spalten" style="--n:${b.jahrgangsstufen.length}">
        ${b.jahrgangsstufen.map((j) => spalte(b, j)).join('')}
      </div>
    </section>

    ${quellenHtml(b)}
  </div>`;

  // Stundentafel umschalten.
  main.querySelectorAll('.umschalter button').forEach((btn) =>
    btn.addEventListener('click', () => {
      stundentafelForm.wert = btn.dataset.form;
      main.querySelectorAll('.umschalter button').forEach((x) => x.setAttribute('aria-pressed', String(x === btn)));
      main.querySelectorAll('.st-form').forEach((x) => (x.hidden = x.dataset.form !== btn.dataset.form));
    })
  );

  // Zusammengehörige Teile eines Lernfelds gemeinsam hervorheben.
  main.querySelectorAll('.lfk.geteilt').forEach((li) => {
    const an = (on) => main.querySelectorAll(`.lfk[data-nr="${li.dataset.nr}"]`).forEach((x) => x.classList.toggle('partner', on));
    li.addEventListener('mouseenter', () => an(true));
    li.addEventListener('mouseleave', () => an(false));
    li.addEventListener('focusin', () => an(true));
    li.addEventListener('focusout', () => an(false));
  });

  main.querySelector('#drucken').addEventListener('click', () => druckeAnsicht(main));
  filterVerbinden(main);
}
