// Startseite: Berufsauswahl mit Suche und Filter nach Berufsfeld.
import { verzeichnis, gemeinsam } from './daten.js';
import { gemeinsamHtml } from './ansicht-beruf.js';
import { esc, legende } from './hilfen.js';

const zustand = { q: '', feld: '' };

const STATUS = {
  fertig: '',
  'in-arbeit': 'in Arbeit',
  geplant: 'geplant'
};

const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss');

function karte(b, feldName) {
  const st = STATUS[b.status] || '';
  const inhalt = `<span class="bk-feld">${esc(feldName)}</span>
    <strong>${esc(b.name)}</strong>
    ${st ? `<span class="status status-${esc(b.status)}">${esc(st)}</span>` : ''}
    ${b.hinweis ? `<span class="bk-hinweis">${esc(b.hinweis)}</span>` : ''}`;
  const daten = `data-name="${esc(norm(b.name + ' ' + (b.suchbegriffe || []).join(' ')))}" data-feld="${esc(b.berufsfeld)}"`;
  if (b.status === 'geplant' || !b.datei) return `<li class="bkarte aus" ${daten}><div>${inhalt}</div></li>`;
  return `<li class="bkarte" ${daten}><a href="#/beruf/${esc(b.id)}">${inhalt}<span class="pfeil" aria-hidden="true">→</span></a></li>`;
}

export async function startAnsicht(main) {
  const [vz, g] = await Promise.all([verzeichnis(), gemeinsam()]);
  const felder = new Map(vz.berufsfelder.map((f) => [f.id, f.name]));
  const sichtbar = vz.berufe.slice().sort((a, b) => a.name.localeCompare(b.name, 'de'));
  const erfasst = sichtbar.filter((b) => b.status !== 'geplant' && b.datei).length;

  main.innerHTML = `<div class="wrap">
    <section class="hero">
      <h1>Klimabildung im Lehrplan der Ausbildungsberufe</h1>
      <p class="lead">Der Klimakompass zeigt für Lehrkräfte an bayerischen Berufsschulen, wo Klimaschutz, Umweltschutz und Nachhaltigkeit im Lehrplan eines Ausbildungsberufs verankert sind, in welcher Reihenfolge sie in der Ausbildung behandelt werden und wie sie sich im Unterricht aufgreifen lassen.</p>
    </section>

    <details class="kasten so">
      <summary><span class="sum-t">Aufbau des Klimakompasses</span><span class="sum-s">Lernfelder, Farben der Einstufung und Unterrichtsideen</span></summary>
      <p>Jeder Beruf zeigt seine Lernfelder in der Reihenfolge der Ausbildung, nach Jahrgangsstufe und Unterrichtsfach. Farbe und Bezeichnung geben den stärksten Klimabezug eines Lernfelds an. Die Detailansicht eines Lernfelds enthält die Fundstellen im Lehrplan und Unterrichtsideen, die aufeinander aufbauen.</p>
      ${legende()}
      <p class="klein">Jeder Bezug ist auf eine Stelle im Lehrplan zurückgeführt. Die Unterrichtsideen sind Vorschläge und stehen nicht im Lehrplan.</p>
    </details>

    <section aria-labelledby="h-wahl" class="wahl">
      <h2 id="h-wahl">Beruf wählen</h2>
      <div class="filter">
        <label class="f-suche">Suche nach Beruf
          <input type="search" id="q" autocomplete="off" placeholder="zum Beispiel Elektroniker" value="${esc(zustand.q)}">
        </label>
        <label class="f-feld">Berufsfeld
          <select id="feld">
            <option value="">Alle Berufsfelder</option>
            ${vz.berufsfelder.map((f) => `<option value="${esc(f.id)}"${zustand.feld === f.id ? ' selected' : ''}>${esc(f.name)}</option>`).join('')}
          </select>
        </label>
      </div>
      <p class="treffer" id="treffer" aria-live="polite"></p>
      <ul class="bliste" id="bliste">${sichtbar.map((b) => karte(b, felder.get(b.berufsfeld) || '')).join('')}</ul>
      <p class="leer" id="leer" hidden>Kein Beruf gefunden. Bisher ${erfasst === 1 ? 'ist ein Beruf' : `sind ${erfasst} Berufe`} erfasst, weitere folgen nach und nach.</p>
    </section>

    ${gemeinsamHtml(g)}

  </div>`;

  const q = main.querySelector('#q');
  const feld = main.querySelector('#feld');
  const filtern = () => {
    zustand.q = q.value;
    zustand.feld = feld.value;
    const nq = norm(q.value.trim());
    let n = 0;
    for (const li of main.querySelectorAll('#bliste > li')) {
      const ok = (!nq || li.dataset.name.includes(nq)) && (!feld.value || li.dataset.feld === feld.value);
      li.hidden = !ok;
      if (ok) n++;
    }
    main.querySelector('#leer').hidden = n > 0;
    main.querySelector('#treffer').textContent = nq || feld.value ? `${n} ${n === 1 ? 'Beruf' : 'Berufe'} gefunden` : `${n} ${n === 1 ? 'Beruf' : 'Berufe'}`;
  };
  q.addEventListener('input', filtern);
  feld.addEventListener('change', filtern);
  filtern();
}
