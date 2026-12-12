// Änderungsprotokoll: neue Funktionen und Inhalte, nach Version (Datum und Uhrzeit der Veröffentlichung).
import { aenderungen } from './daten.js';
import { esc } from './hilfen.js';

// "2026-12-11T18:36" wird zu "11.12.2026, 18:36 Uhr".
export function versionText(v) {
  const m = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})$/.exec(v || '');
  return m ? `${m[3]}.${m[2]}.${m[1]}, ${m[4]}:${m[5]} Uhr` : '';
}

export async function aenderungenAnsicht(main) {
  const a = await aenderungen();
  const liste = a.eintraege.filter((e) => versionText(e.version));
  main.innerHTML = `<div class="wrap aenderungen">
    <h1>Änderungen</h1>
    <p class="lead">Neue Funktionen und Inhalte des BNE-Kompasses. Aktuelle Version: ${esc(versionText(a.version))}.</p>
    ${liste.map((e) => `<section class="ae-eintrag">
      <h2><span class="ae-titel">${esc(e.titel)}</span> <span class="ae-version">${esc(versionText(e.version))}</span></h2>
      <ul class="punkte">${e.punkte.map((p) => `<li>${esc(p)}</li>`).join('')}</ul>
    </section>`).join('')}
  </div>`;
}
