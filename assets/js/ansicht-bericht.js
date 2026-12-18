// Bericht "Nachhaltige Entwicklung im Lehrplan" eines Berufs: alle Bezüge mit Fundstellen und die SDG-Abdeckung.
// Die Seite ist für den Druck auf A4 gestaltet. tools/bericht.cjs erzeugt daraus die PDF-Datei in berichte/.
import { beruf } from './daten.js';
import { esc, SDG, DIMENSIONEN, STUFEN, STUFE_INFO, badge, lfStufe, heute, druckKopf } from './hilfen.js';
import { nichtGefunden } from './ansicht-beruf.js';

const quelleKurz = (q) => `${q.titel}${q.stand ? `, Stand ${q.stand}` : ''}`;
const sdgKette = (nrs) => (nrs || []).map((n) => `<span class="br-sdg"><span class="sdgn s${n}" aria-hidden="true">${n}</span>${esc(SDG[n])}</span>`).join('');

function zeile(x) {
  return `<tr>
    <td class="br-st">${badge(x.stufe)}</td>
    <td><b>${esc(x.thema)}</b><br><span class="br-text">${x.zitat ? `„${esc(x.text)}“` : esc(x.text)}</span></td>
    <td class="br-sdgs">${sdgKette(x.sdg)}</td>
    <td class="br-fund">${esc(x.fundstelle || '')}</td>
  </tr>`;
}

const tabelle = (bezuege) => `<table class="br-tab">
  <thead><tr><th scope="col">Art</th><th scope="col">Bezug im Lehrplan</th><th scope="col">SDGs</th><th scope="col">Fundstelle</th></tr></thead>
  <tbody>${bezuege.map(zeile).join('')}</tbody>
</table>`;

export async function berichtAnsicht(main, r) {
  const daten = await beruf(r.id);
  if (!daten) return nichtGefunden(main, r.id);
  const { beruf: b, feld } = daten;
  const lfs = b.lernfelder;
  const alle = [...(b.uebergreifend || []), ...lfs.flatMap((lf) => lf.bezuege || [])];
  const zahl = Object.fromEntries(STUFEN.map((s) => [s, alle.filter((x) => x.stufe === s).length]));
  const mitBezug = lfs.filter((lf) => (lf.bezuege || []).length).length;
  const ideen = lfs.reduce((n, lf) => n + (lf.ideen || []).length, 0);
  // SDG-Abdeckung: Zahl der Bezüge und Lernfeldeinträge je SDG.
  const proSdg = (n) => ({
    bezuege: alle.filter((x) => (x.sdg || []).includes(n)).length,
    lfs: [...new Set(lfs.filter((lf) => (lf.bezuege || []).some((x) => (x.sdg || []).includes(n))).map((lf) => lf.nr))]
  });
  const kachel = (n) => {
    const p = proSdg(n);
    return `<li class="br-k${p.bezuege ? '' : ' leer'}">
      <span class="sdgn s${n}" aria-hidden="true">${n}</span>
      <span class="br-k-text"><b>${esc(SDG[n])}</b><span>${p.bezuege
        ? `${p.bezuege} ${p.bezuege === 1 ? 'Bezug' : 'Bezüge'}${p.lfs.length ? `, LF ${p.lfs.join(', ')}` : ', lernfeldübergreifend'}`
        : 'nicht vertreten'}</span></span>
    </li>`;
  };
  const dimensionen = [...DIMENSIONEN.map((d) => ({ titel: `${d.zeichen} ${d.lang}`, sdg: d.sdg })), { titel: '✦ Alle Dimensionen', sdg: [17] }];
  const vertreten = Object.keys(SDG).filter((n) => proSdg(Number(n)).bezuege).length;

  main.innerHTML = `<div class="wrap bericht">
    <p class="noprint brot"><a href="#/beruf/${esc(b.id)}">Zurück zum Verlauf</a></p>
    <header class="br-kopf">
      ${druckKopf('Nachhaltige Entwicklung im Lehrplan', 'druck-only')}
      <p class="br-marke noprint">Nachhaltig unterrichten · BNE in den Lernfeldern der Berufsschule</p>
      <h1>Nachhaltige Entwicklung im Lehrplan</h1>
      <p class="br-beruf">${esc(b.name)}</p>
      <p class="br-meta">${esc(feld?.name ? `Berufsfeld ${feld.name}` : '')}${b.jahrgangsstufen.length ? ` · ${esc(b.jahrgangsstufen.map((j) => j.name).join(', '))}` : ''}</p>
    </header>

    <section class="br-abschnitt">
      <h2>Überblick</h2>
      <ul class="br-zahlen">
        <li><b>${lfs.length}</b> Lernfeldeinträge, davon <b>${mitBezug}</b> mit Bezug</li>
        <li><b>${alle.length}</b> Bezüge: ${STUFEN.map((s) => `${zahl[s]} ${STUFE_INFO[s].name}`).join(', ')}</li>
        <li><b>${vertreten}</b> von 17 SDGs vertreten</li>
        <li><b>${ideen}</b> Unterrichtsideen</li>
      </ul>
      <ul class="br-legende">${STUFEN.map((s) => `<li>${badge(s)} ${esc(STUFE_INFO[s].erkl)}</li>`).join('')}</ul>
    </section>

    <section class="br-abschnitt">
      <h2>SDG-Abdeckung</h2>
      ${dimensionen.map((d) => `<h3>${esc(d.titel)}</h3><ul class="br-kacheln">${d.sdg.map(kachel).join('')}</ul>`).join('')}
      <p class="br-klein">Zuordnung der SDGs zu den Dimensionen nach dem SDG-Wedding-Cake (Stockholm Resilience Centre, 2016).</p>
    </section>

    ${(b.uebergreifend || []).length ? `<section class="br-abschnitt br-neu">
      <h2>Für den gesamten Unterricht</h2>
      <p class="br-klein">Aus den Vorbemerkungen der Lehrpläne und der Ausbildungsordnung.</p>
      ${tabelle(b.uebergreifend)}
    </section>` : ''}

    <section class="br-abschnitt br-verlauf br-neu">
      <h2>Bezüge im Verlauf der Ausbildung</h2>
      ${b.jahrgangsstufen.map((j) => {
        const liste = lfs.filter((lf) => lf.jgst === j.id);
        return `<h3>${esc(j.name)}${j.ausbildungsjahr ? ` <span class="br-klein">${esc(j.ausbildungsjahr)}</span>` : ''}</h3>
        ${liste.map((lf) => `<div class="br-lf">
          <h4>LF ${lf.nr}${lf.teil ? ` (Teil ${lf.teil})` : ''} ${esc(lf.titel)} <span class="br-klein">${lf.stunden ? `${lf.stunden} Std.` : ''}</span></h4>
          ${(lf.bezuege || []).length ? tabelle(lf.bezuege) : `<p class="br-klein">${lf.ausstehend ? 'Lehrplantext liegt noch nicht vor.' : 'Kein Bezug gefunden.'}</p>`}
        </div>`).join('')}`;
      }).join('')}
    </section>

    <section class="br-abschnitt">
      <h2>Quellen</h2>
      <ul class="br-quellen">${b.quellen.map((q) => `<li>${q.url ? `<a href="${esc(q.url)}">${esc(quelleKurz(q))}</a>` : esc(quelleKurz(q))}</li>`).join('')}</ul>
      <p class="br-klein">Erstellt mit „Nachhaltig unterrichten“ (thegremlin89.github.io/klimakompass-berufsschule), ein Projekt von Simon Dümig. Kein offizielles Angebot des ISB. Maßgeblich sind immer die Lehrpläne selbst. Stand ${heute()}.</p>
    </section>
  </div>`;
}
