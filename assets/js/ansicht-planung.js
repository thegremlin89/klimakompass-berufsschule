// Jahresplanung pro Beruf und Jahrgangsstufe. Gespeichert nur im Browser (localStorage).
import { beruf } from './daten.js';
import { esc, badge, lfKey, lfStufe } from './hilfen.js';
import { nichtGefunden, berufKopf } from './ansicht-beruf.js';

const MONATE = ['Sep', 'Okt', 'Nov', 'Dez', 'Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul'];
const MONATE_LANG = ['September', 'Oktober', 'November', 'Dezember', 'Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli'];
const SCHLUESSEL = (id) => `klimakompass-berufsschule:planung:v1:${id}`;

function lesen(id) {
  try {
    const s = localStorage.getItem(SCHLUESSEL(id));
    return { daten: s ? JSON.parse(s) : {}, ok: true };
  } catch {
    return { daten: {}, ok: false };
  }
}

function schreiben(id, daten) {
  try {
    localStorage.setItem(SCHLUESSEL(id), JSON.stringify(daten));
    return true;
  } catch {
    return false;
  }
}

function aktuellesSchuljahr() {
  const d = new Date();
  const j = d.getMonth() >= 7 ? d.getFullYear() : d.getFullYear() - 1;
  return `${j}/${String(j + 1).slice(2)}`;
}

function zeitraum(e) {
  if (!e || e.von == null || e.von === '') return '';
  const v = Number(e.von);
  const b = e.bis == null || e.bis === '' ? v : Number(e.bis);
  return v === b ? MONATE_LANG[v] : `${MONATE_LANG[v]} bis ${MONATE_LANG[b]}`;
}

// Verteilt die Lernfelder in Plan-Reihenfolge anteilig nach Stunden auf September bis Juli.
function vorschlag(lfs) {
  const summe = lfs.reduce((s, lf) => s + (lf.stunden || 0), 0);
  const res = {};
  if (!summe) return res;
  let start = 0;
  for (const lf of lfs) {
    const anteil = ((lf.stunden || 0) / summe) * 11;
    const von = Math.min(10, Math.floor(start + 1e-9));
    const bis = Math.min(10, Math.max(von, Math.ceil(start + anteil - 1e-9) - 1));
    res[lfKey(lf)] = { von, bis };
    start += anteil;
  }
  return res;
}

export async function planungAnsicht(main, r) {
  const daten = await beruf(r.id);
  if (!daten) return nichtGefunden(main, r.id);
  const { beruf: b, feld, eintrag } = daten;

  const mitInhalt = b.jahrgangsstufen.filter((j) => b.lernfelder.some((lf) => lf.jgst === j.id && !lf.ausstehend));
  const jgst = b.jahrgangsstufen.find((j) => j.id === r.jgst) || mitInhalt[0] || b.jahrgangsstufen[0];
  const lfs = b.lernfelder.filter((lf) => lf.jgst === jgst.id);

  const geladen = lesen(b.id);
  let speicherOk = geladen.ok;
  const alle = geladen.daten;
  const plan = (alle[jgst.id] ||= { kopf: {}, eintraege: {} });
  plan.kopf.schuljahr ||= aktuellesSchuljahr();
  plan.kopf.form ||= 'teilzeit';

  const speichern = () => {
    speicherOk = schreiben(b.id, alle);
    const s = main.querySelector('#speicherstatus');
    s.textContent = speicherOk
      ? 'Gespeichert in diesem Browser.'
      : 'Speichern ist in diesem Browser nicht möglich (zum Beispiel im privaten Modus). Die Eingaben bleiben nur bis zum Schließen der Seite erhalten, Drucken ist weiterhin möglich.';
    s.classList.toggle('warn', !speicherOk);
  };

  const monatSelect = (name, wert, label) => `<label>${label}
    <select data-feld="${name}">
      <option value="">offen</option>
      ${MONATE_LANG.map((m, i) => `<option value="${i}"${String(wert) === String(i) ? ' selected' : ''}>${m}</option>`).join('')}
    </select></label>`;

  const lfZeile = (lf) => {
    const k = lfKey(lf);
    const e = plan.eintraege[k] || {};
    const st = lfStufe(lf);
    return `<li class="pl-lf st-${st}" data-key="${esc(k)}">
      <div class="pl-titel">
        <a href="#/beruf/${esc(b.id)}/lf/${lf.nr}"><b>LF ${lf.nr}${lf.teil ? ` (Teil ${lf.teil})` : ''}</b> ${esc(lf.titel)}</a>
        <span class="pl-meta">${badge(st)}${lf.stunden ? `<span>${lf.stunden} Std.</span>` : ''}</span>
      </div>
      <div class="pl-zeit">${monatSelect('von', e.von, 'von')}${monatSelect('bis', e.bis, 'bis')}</div>
      ${lf.ideen?.length ? `<fieldset class="pl-ideen"><legend>Unterrichtsideen</legend>
        ${lf.ideen.map((i) => `<label class="chk"><input type="checkbox" value="${esc(i.titel)}"${(e.ideen || []).includes(i.titel) ? ' checked' : ''}> <span>${esc(i.titel)}${i.dauer ? ` <span class="klein">(${esc(i.dauer)})</span>` : ''}</span></label>`).join('')}
      </fieldset>` : ''}
      <label class="pl-notiz">Notiz
        <textarea rows="2" data-feld="notiz">${esc(e.notiz || '')}</textarea>
      </label>
    </li>`;
  };

  const gantt = () => `<table class="gantt">
    <caption class="sr">Zeitplan der Lernfelder nach Monaten</caption>
    <thead><tr><th scope="col">Lernfeld</th>${MONATE.map((m, i) => `<th scope="col"><abbr title="${MONATE_LANG[i]}">${m}</abbr></th>`).join('')}</tr></thead>
    <tbody>${lfs.map((lf) => {
      const e = plan.eintraege[lfKey(lf)] || {};
      const v = e.von === '' || e.von == null ? null : Number(e.von);
      const bis = e.bis === '' || e.bis == null ? v : Number(e.bis);
      const st = lfStufe(lf);
      return `<tr><th scope="row"><span class="g-lf">LF ${lf.nr}${lf.teil ? `.${lf.teil}` : ''}</span> <span class="g-t">${esc(lf.titel)}</span> ${badge(st)}</th>
        ${MONATE.map((_, i) => {
          const an = v != null && i >= Math.min(v, bis) && i <= Math.max(v, bis);
          return `<td class="${an ? `an st-${st}` : ''}">${an ? '<span class="sr">geplant</span>' : ''}</td>`;
        }).join('')}</tr>`;
    }).join('')}</tbody>
  </table>`;

  const druckliste = () => `<table class="druckliste">
    <thead><tr><th>Lernfeld</th><th>Zeitraum</th><th>Unterrichtsideen</th><th>Notiz</th></tr></thead>
    <tbody>${lfs.map((lf) => {
      const e = plan.eintraege[lfKey(lf)] || {};
      return `<tr><td><b>LF ${lf.nr}${lf.teil ? ` (Teil ${lf.teil})` : ''}</b> ${esc(lf.titel)}<br><span class="klein">${esc(lfStufe(lf) === 'keiner' ? 'kein Bezug' : lfStufe(lf))}${lf.stunden ? `, ${lf.stunden} Std.` : ''}</span></td>
        <td>${esc(zeitraum(e))}</td><td>${(e.ideen || []).map(esc).join('<br>')}</td><td>${esc(e.notiz || '')}</td></tr>`;
    }).join('')}</tbody>
  </table>`;

  const kopfzeileDruck = () => {
    const k = plan.kopf;
    return [`Schuljahr ${k.schuljahr || ''}`, k.klasse ? `Klasse ${k.klasse}` : '', k.lehrkraft ? `Lehrkraft: ${k.lehrkraft}` : '', k.form === 'block' ? 'Blockunterricht' : 'Teilzeitunterricht']
      .filter(Boolean).map(esc).join(' · ');
  };

  main.innerHTML = `<div class="wrap planung">
    <div class="kopfzeile">
      <div>${berufKopf(b, feld, eintrag)}</div>
      <div class="aktionen noprint">
        <a class="knopf haupt" href="#/beruf/${esc(b.id)}">Verlauf</a>
        <button type="button" class="knopf" id="drucken">Planung drucken</button>
      </div>
    </div>
    <p class="lead noprint">Lernfelder einer Jahrgangsstufe auf die Monate des Schuljahrs verteilen und Unterrichtsideen auswählen. Die Planung bleibt nur in diesem Browser auf diesem Gerät, es wird nichts übertragen.</p>

    <section class="pl-bereich" aria-labelledby="h-plan">
      <div class="verlauf-kopf">
        <h2 id="h-plan">Jahresplanung ${esc(jgst.name)}</h2>
      </div>
      <p class="druck-only druck-kopf" id="druckkopf">${kopfzeileDruck()}</p>
      <div class="noprint">
        <nav class="reiter" aria-label="Jahrgangsstufe">
          ${b.jahrgangsstufen.map((j) => `<a href="#/beruf/${esc(b.id)}/planung/${esc(j.id)}"${j === jgst ? ' aria-current="page"' : ''}>${esc(j.name.replace('Jahrgangsstufe', 'Jgst.'))}</a>`).join('')}
        </nav>
        <div class="kasten pl-rahmen">
          <div class="pl-kopf">
            <label>Schuljahr <input data-kopf="schuljahr" value="${esc(plan.kopf.schuljahr)}" inputmode="numeric"></label>
            <label>Klasse <input data-kopf="klasse" value="${esc(plan.kopf.klasse || '')}"></label>
            <label>Lehrkraft <input data-kopf="lehrkraft" value="${esc(plan.kopf.lehrkraft || '')}"></label>
            <label>Unterrichtsform
              <select data-kopf="form">
                <option value="teilzeit"${plan.kopf.form === 'teilzeit' ? ' selected' : ''}>Teilzeit</option>
                <option value="block"${plan.kopf.form === 'block' ? ' selected' : ''}>Block</option>
              </select>
            </label>
          </div>
          <p class="klein">Bei Blockunterricht die Monate der Blockwochen wählen und die Wochen in der Notiz festhalten.</p>
          <div class="aktionen">
            <button type="button" class="knopf" id="vorschlag">Zeiträume vorschlagen</button>
            <button type="button" class="knopf leise" id="leeren">Planung leeren</button>
          </div>
          <p class="speicher" id="speicherstatus" role="status"></p>
        </div>
      </div>

      <div class="pl-zeitplan">
        <h3 class="noprint">Zeitplan</h3>
        <div class="tabwrap" id="gantt">${gantt()}</div>
      </div>

      <div class="noprint">
      <h3>Lernfelder planen</h3>
      ${lfs.some((lf) => lf.ausstehend) ? '<p class="klein">Grau markierte Lernfelder sind noch ohne Lehrplantext, lassen sich aber schon einplanen.</p>' : ''}
      <ol class="pl-liste">${lfs.map(lfZeile).join('')}</ol>
      </div>

      <div class="druck-only" id="druckliste">${druckliste()}</div>
    </section>
  </div>`;

  const aktualisieren = () => {
    main.querySelector('#gantt').innerHTML = gantt();
    main.querySelector('#druckliste').innerHTML = druckliste();
    main.querySelector('#druckkopf').innerHTML = kopfzeileDruck();
    speichern();
  };

  main.querySelectorAll('[data-kopf]').forEach((el) =>
    el.addEventListener('input', () => {
      plan.kopf[el.dataset.kopf] = el.value;
      aktualisieren();
    })
  );

  main.querySelectorAll('.pl-lf').forEach((li) => {
    const k = li.dataset.key;
    const eintrag = () => (plan.eintraege[k] ||= {});
    li.querySelectorAll('[data-feld]').forEach((el) =>
      el.addEventListener('input', () => {
        const e = eintrag();
        e[el.dataset.feld] = el.value;
        if (el.dataset.feld === 'von' && el.value !== '' && (e.bis == null || e.bis === '' || Number(e.bis) < Number(el.value))) {
          e.bis = el.value;
          li.querySelector('[data-feld="bis"]').value = el.value;
        }
        aktualisieren();
      })
    );
    li.querySelectorAll('.pl-ideen input').forEach((cb) =>
      cb.addEventListener('change', () => {
        eintrag().ideen = [...li.querySelectorAll('.pl-ideen input:checked')].map((x) => x.value);
        aktualisieren();
      })
    );
  });

  main.querySelector('#vorschlag').addEventListener('click', () => {
    const belegt = lfs.some((lf) => plan.eintraege[lfKey(lf)]?.von != null && plan.eintraege[lfKey(lf)]?.von !== '');
    if (belegt && !confirm('Vorhandene Zeiträume werden überschrieben. Fortfahren?')) return;
    const v = vorschlag(lfs);
    for (const [k, z] of Object.entries(v)) Object.assign((plan.eintraege[k] ||= {}), z);
    for (const li of main.querySelectorAll('.pl-lf')) {
      const z = v[li.dataset.key];
      if (!z) continue;
      li.querySelector('[data-feld="von"]').value = z.von;
      li.querySelector('[data-feld="bis"]').value = z.bis;
    }
    aktualisieren();
  });

  main.querySelector('#leeren').addEventListener('click', () => {
    if (!confirm(`Die Planung für ${jgst.name} wird gelöscht. Fortfahren?`)) return;
    alle[jgst.id] = { kopf: { schuljahr: plan.kopf.schuljahr, form: plan.kopf.form }, eintraege: {} };
    speichern();
    planungAnsicht(main, r);
  });

  main.querySelector('#drucken').addEventListener('click', () => window.print());

  const s = main.querySelector('#speicherstatus');
  s.textContent = speicherOk ? 'Änderungen werden automatisch in diesem Browser gespeichert.' : 'Speichern ist in diesem Browser nicht möglich (zum Beispiel im privaten Modus). Drucken ist weiterhin möglich.';
  s.classList.toggle('warn', !speicherOk);
}
