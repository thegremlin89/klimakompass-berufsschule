// Startseite: Berufsauswahl mit Suche und Filter nach Berufsfeld. Die Suche findet
// außerdem Lernfelder, Bezüge und Unterrichtsideen aller Berufe und Fächer (suche.js).
import { verzeichnis, gemeinsam } from './daten.js';
import { gemeinsamHtml } from './ansicht-beruf.js';
import { esc, STUFE_INFO } from './hilfen.js';
import { suchen, norm, vorschlaege, vorladen } from './suche.js';

const zustand = { q: '', feld: '', alleBerufe: false };

// Ohne Suche zeigt die Startseite nur die ersten Berufe, damit „Für alle Berufe“ darunter sichtbar bleibt.
const BERUFE_ZU = 6;

const STATUS = {
  fertig: '',
  'in-arbeit': 'in Arbeit',
  geplant: 'geplant'
};

const ZEIGEN = 20;

function trefferHtml(liste, alle) {
  const zeige = alle ? liste : liste.slice(0, ZEIGEN);
  return zeige.map((e) => `<li><a href="${esc(e.href)}">
      <span class="sx-art">${esc(e.art)}${e.stufe && STUFE_INFO[e.stufe] ? ` · ${esc(STUFE_INFO[e.stufe].name)}` : ''}</span>
      <strong>${esc(e.titel)}</strong>
      <span class="sx-ort">${esc(e.wo)}</span></a></li>`).join('');
}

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
  // Auswahl nach Berufsfeld erst, wenn es Berufe aus mehreren Berufsfeldern gibt.
  const mitFeld = new Set(sichtbar.map((b) => b.berufsfeld)).size > 1;

  main.innerHTML = `<div class="wrap">
    <section class="hero">
      <h1>Nachhaltige Entwicklung im Lehrplan der Ausbildungsberufe</h1>
      <p class="lead">Für Lehrkräfte an bayerischen Berufsschulen: Hier sehen Sie, an welchen Stellen der Lehrplan Ihres Berufs ökologische, soziale und ökonomische Nachhaltigkeit anspricht, geordnet nach dem Verlauf der Ausbildung. Zu jeder Stelle finden Sie Ideen für den Unterricht. Was Bildung für nachhaltige Entwicklung bedeutet, erklärt die Seite <a href="#/bne">Was ist BNE?</a>, Antworten auf häufige Fragen stehen in den <a href="#/faq">FAQ</a>.</p>
    </section>


    <section aria-labelledby="h-wahl" class="wahl">
      <h2 id="h-wahl">Beruf wählen</h2>
      <div class="filter">
        <div class="f-suche">
          <label for="q">Suche nach Beruf oder Thema</label>
          <span class="q-feld">
            <input type="search" id="q" autocomplete="off" placeholder="zum Beispiel Elektroniker oder Wärmepumpe" value="${esc(zustand.q)}" aria-describedby="q-hinw" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="q-vorschlaege">
            <button type="button" class="q-weg" id="q-weg" title="Suche löschen" aria-label="Suche löschen"${zustand.q ? '' : ' hidden'}>×</button>
            <ul class="q-vorschlaege" id="q-vorschlaege" role="listbox" aria-label="Vorschläge" hidden></ul>
          </span>
        </div>
        <label class="f-feld"${mitFeld ? '' : ' hidden'}>Berufsfeld
          <select id="feld">
            <option value="">Alle Berufsfelder</option>
            ${vz.berufsfelder.map((f) => `<option value="${esc(f.id)}"${zustand.feld === f.id ? ' selected' : ''}>${esc(f.name)}</option>`).join('')}
          </select>
        </label>
      </div>
      <p class="klein" id="q-hinw">Die Suche findet Berufe sowie Lernfelder, Bezüge im Lehrplan und Unterrichtsideen aller Berufe und Fächer, auch mit verwandten Begriffen.</p>
      <p class="treffer" id="treffer" aria-live="polite"></p>
      <ul class="bliste" id="bliste">${sichtbar.map((b) => karte(b, felder.get(b.berufsfeld) || '')).join('')}</ul>
      <button type="button" class="knopf mehr-berufe" id="mehr-berufe" aria-controls="bliste" hidden></button>
      <p class="leer" id="leer" hidden>Kein Beruf mit diesem Namen. Bisher ${erfasst === 1 ? 'ist ein Beruf' : `sind ${erfasst} Berufe`} erfasst, weitere folgen nach und nach.</p>
      <section class="suchtreffer" id="themen" aria-labelledby="h-themen" hidden>
        <h3 id="h-themen">Treffer in Lehrplänen und Unterrichtsideen</h3>
        <p class="treffer" id="themen-zahl" aria-live="polite"></p>
        <p class="klein" id="themen-verwandt" hidden></p>
        <ul class="sx-liste" id="themen-liste"></ul>
        <button type="button" class="knopf" id="themen-alle" hidden>Alle Treffer anzeigen</button>
      </section>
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
    // Ohne Suche und Filter nur die ersten Berufe, der Rest über den Knopf „Alle … Berufe anzeigen“.
    const gefiltert = Boolean(nq || feld.value);
    const zu = !gefiltert && !zustand.alleBerufe;
    for (const li of main.querySelectorAll('#bliste > li')) {
      const ok = (!nq || li.dataset.name.includes(nq)) && (!feld.value || li.dataset.feld === feld.value);
      li.hidden = !ok || (zu && n >= BERUFE_ZU);
      if (ok) n++;
    }
    const mehr = main.querySelector('#mehr-berufe');
    mehr.hidden = gefiltert || n <= BERUFE_ZU;
    mehr.textContent = zustand.alleBerufe ? 'Weniger Berufe anzeigen' : `Alle ${n} Berufe anzeigen`;
    mehr.setAttribute('aria-expanded', String(zustand.alleBerufe));
    main.querySelector('#leer').hidden = n > 0;
    main.querySelector('#treffer').textContent = nq || feld.value ? `${n} ${n === 1 ? 'Beruf' : 'Berufe'} gefunden` : '';
  };
  // Themensuche: verzögert, damit nicht bei jedem Tastendruck gesucht wird.
  const themen = main.querySelector('#themen');
  const tListe = main.querySelector('#themen-liste');
  const tZahl = main.querySelector('#themen-zahl');
  const tAlle = main.querySelector('#themen-alle');
  const tVerwandt = main.querySelector('#themen-verwandt');
  let letzte = [];
  let lauf = 0;
  let zeit = 0;
  const themenSuchen = async () => {
    const text = q.value.trim();
    const nr = ++lauf;
    if (norm(text).replace(/\s/g, '').length < 3) {
      themen.hidden = true;
      return;
    }
    let erg = { treffer: [], verwandt: [], teilweise: false };
    try {
      erg = await suchen(text);
    } catch {
      /* Suche nicht verfügbar */
    }
    if (nr !== lauf) return;
    letzte = erg.treffer;
    themen.hidden = false;
    const anzahl = `${letzte.length} Treffer${letzte.length > ZEIGEN ? `, die ersten ${ZEIGEN} angezeigt` : ''}`;
    tZahl.textContent = !letzte.length
      ? 'Keine Treffer in Lehrplänen und Unterrichtsideen. Oft hilft ein allgemeinerer Begriff, zum Beispiel Abfall statt Mülltrennung.'
      : erg.teilweise ? `Keine Treffer, die alle Wörter enthalten. ${anzahl} mit einzelnen Wörtern.` : anzahl;
    const zusatz = [...new Set(erg.verwandt)].slice(0, 8);
    tVerwandt.hidden = !zusatz.length || !letzte.length;
    tVerwandt.textContent = zusatz.length ? `Auch gesucht nach verwandten Begriffen: ${zusatz.join(', ')}.` : '';
    tListe.innerHTML = trefferHtml(letzte, false);
    tAlle.hidden = letzte.length <= ZEIGEN;
    // Nur Themen gefunden, kein Beruf: Hinweis auf fehlende Berufe ausblenden.
    const keinBeruf = [...main.querySelectorAll('#bliste > li')].every((li) => li.hidden);
    if (keinBeruf && letzte.length) {
      main.querySelector('#leer').hidden = true;
      main.querySelector('#treffer').textContent = '';
    }
  };
  tAlle.addEventListener('click', () => {
    tListe.innerHTML = trefferHtml(letzte, true);
    tZahl.textContent = `${letzte.length} Treffer`;
    tAlle.hidden = true;
  });
  q.addEventListener('input', () => {
    clearTimeout(zeit);
    zeit = setTimeout(themenSuchen, 250);
  });
  q.addEventListener('input', filtern);
  // Suche löschen: Knopf im Feld oder Escape-Taste.
  const weg = main.querySelector('#q-weg');
  const knopfZeigen = () => { weg.hidden = !q.value; };
  const loeschen = () => {
    q.value = '';
    q.dispatchEvent(new Event('input'));
    q.focus();
  };
  q.addEventListener('input', knopfZeigen);
  weg.addEventListener('click', loeschen);
  feld.addEventListener('change', filtern);
  main.querySelector('#mehr-berufe').addEventListener('click', () => {
    zustand.alleBerufe = !zustand.alleBerufe;
    filtern();
  });

  // Vorschläge beim Tippen (Combobox): Pfeiltasten wählen, Eingabe übernimmt, Escape schließt.
  const vListe = main.querySelector('#q-vorschlaege');
  let vor = [];
  let aktiv = -1;
  let vLauf = 0;
  const vZu = () => {
    vListe.hidden = true;
    vListe.innerHTML = '';
    q.setAttribute('aria-expanded', 'false');
    q.removeAttribute('aria-activedescendant');
    vor = [];
    aktiv = -1;
  };
  const wortHtml = (v) => (v.von < 0 ? esc(v.zeige)
    : `${esc(v.zeige.slice(0, v.von))}<mark>${esc(v.zeige.slice(v.von, v.bis))}</mark>${esc(v.zeige.slice(v.bis))}`);
  const vZeigen = () => {
    vListe.innerHTML = vor.map((v, i) => `<li role="option" id="qv-${i}" aria-selected="${i === aktiv}">${wortHtml(v)}</li>`).join('');
    vListe.hidden = !vor.length;
    q.setAttribute('aria-expanded', String(vor.length > 0));
    if (aktiv >= 0) q.setAttribute('aria-activedescendant', `qv-${aktiv}`);
    else q.removeAttribute('aria-activedescendant');
  };
  const vHolen = async () => {
    const nr = ++vLauf;
    let liste = [];
    try {
      liste = await vorschlaege(q.value);
    } catch {
      /* keine Vorschläge */
    }
    if (nr !== vLauf || document.activeElement !== q) return;
    vor = liste;
    aktiv = -1;
    vZeigen();
  };
  // Übernimmt den Vorschlag für das zuletzt getippte Wort und sucht sofort.
  const vWaehlen = (i) => {
    const v = vor[i];
    if (!v) return;
    q.value = q.value.replace(/[^\s,;]*$/, v.zeige);
    vZu();
    vLauf++;
    clearTimeout(zeit);
    filtern();
    knopfZeigen();
    themenSuchen();
  };
  q.addEventListener('input', vHolen);
  q.addEventListener('focus', () => { vorladen(); });
  q.addEventListener('blur', () => { vLauf++; vZu(); });
  vListe.addEventListener('mousedown', (ev) => ev.preventDefault());
  vListe.addEventListener('click', (ev) => {
    const li = ev.target.closest('li[role=option]');
    if (li) vWaehlen(Number(li.id.slice(3)));
  });
  q.addEventListener('keydown', (ev) => {
    const offen = !vListe.hidden && vor.length > 0;
    if (ev.key === 'ArrowDown' || ev.key === 'ArrowUp') {
      if (!offen) return;
      ev.preventDefault();
      const d = ev.key === 'ArrowDown' ? 1 : -1;
      aktiv = (aktiv + d + vor.length + 1) % (vor.length + 1);
      if (aktiv === vor.length) aktiv = -1;
      vZeigen();
    } else if (ev.key === 'Enter' && offen && aktiv >= 0) {
      ev.preventDefault();
      vWaehlen(aktiv);
    } else if (ev.key === 'Escape') {
      if (offen) { ev.preventDefault(); vLauf++; vZu(); }
      else if (q.value) { ev.preventDefault(); loeschen(); }
    }
  });
  filtern();
  themenSuchen();
}
