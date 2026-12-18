// Einstieg: Klimastreifen zeichnen, Hash-Routen auswerten, Ansicht rendern.
import { verzeichnis, gemeinsam, aenderungen, Ladefehler } from './daten.js';
import { esc, STREIFEN } from './hilfen.js';
import { startAnsicht } from './ansicht-start.js';
import { berufAnsicht } from './ansicht-beruf.js';
import { lernfeldAnsicht } from './ansicht-lernfeld.js';
import { planungAnsicht } from './ansicht-planung.js';
import { faqAnsicht } from './ansicht-faq.js';
import { grundlagenAnsicht } from './ansicht-grundlagen.js';
import { bneAnsicht } from './ansicht-bne.js';
import { fachAnsicht, modulAnsicht } from './ansicht-fach.js';
import { merklisteAnsicht } from './ansicht-merkliste.js';
import { aenderungenAnsicht, versionText } from './ansicht-aenderungen.js';
import { promptKopieren } from './prompt.js';
import { berichtAnsicht } from './ansicht-bericht.js';
import { merkLesen, merkUmschalten, merkAktualisieren } from './merkliste.js';

// Klimastreifen nach Ed Hawkins (Farbskala von kalt nach warm).
document.querySelector('.stripes').innerHTML = STREIFEN.map((c) => `<i style="background:${c}"></i>`).join('');

const main = document.getElementById('inhalt');
let letzteRoute = '';

function route() {
  const h = decodeURIComponent(location.hash.replace(/^#\/?/, ''));
  const t = h.split('?')[0].split('/').filter(Boolean);
  if (t[0] === 'beruf' && t[1]) {
    if (t[2] === 'lf' && t[3]) return { ansicht: 'lf', id: t[1], nr: Number(t[3]) };
    if (t[2] === 'bericht') return { ansicht: 'bericht', id: t[1] };
    if (t[2] === 'planung') return { ansicht: 'planung', id: t[1], jgst: t[3] || null };
    return { ansicht: 'beruf', id: t[1] };
  }
  if (t[0] === 'faq') return { ansicht: 'faq' };
  if (t[0] === 'bne') return { ansicht: 'bne', abschnitt: t[1] || null };
  if (t[0] === 'grundlagen') return { ansicht: 'grundlagen', abschnitt: t[1] || null };
  if (t[0] === 'merkliste') return { ansicht: 'merkliste' };
  if (t[0] === 'aenderungen') return { ansicht: 'aenderungen' };
  if (t[0] === 'fach' && t[1]) return t[2] === 'modul' && t[3] ? { ansicht: 'modul', fach: t[1], modul: t[3] } : { ansicht: 'fach', fach: t[1] };
  return { ansicht: 'start', q: new URLSearchParams(h.split('?')[1] || '') };
}

// Hauptnavigation. Auf dem Handy steht sie hinter dem Knopf „Menü“ (CSS blendet den Knopf am Desktop aus).
function nav(r) {
  const el = document.getElementById('hauptnav');
  const liste = (links, id = '') => `<ul${id ? ` id="${id}"` : ''}>${links.map(([href, t, on]) => `<li><a href="${href}"${on ? ' aria-current="page"' : ''}>${t}</a></li>`).join('')}</ul>`;
  const n = merkLesen().length;
  el.classList.remove('offen');
  el.innerHTML = `<button type="button" class="menue-knopf" aria-expanded="false" aria-controls="hauptliste"><svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><path d="M3 5h14M3 10h14M3 15h14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span class="menue-text">Menü</span>${n ? ` <span class="merk-zahl" aria-label="${n} gemerkt">${n}</span>` : ''}</button>` + liste([
    ['#/', 'Alle Berufe', r.ansicht === 'start'],
    ['#/bne', 'Was ist BNE?', r.ansicht === 'bne'],
    ['#/grundlagen', 'Grundlagen', r.ansicht === 'grundlagen'],
    ['#/faq', 'FAQ', r.ansicht === 'faq'],
    ['#/merkliste', `<span aria-hidden="true">★</span> Merkliste${n ? ` <span class="merk-zahl">${n}</span>` : ''}`, r.ansicht === 'merkliste']
  ], 'hauptliste');
  kontextLeiste(r, liste);
}

// Zweite Zeile im Kopf: gewählter Beruf oder gewähltes Fach mit den zugehörigen Seiten.
// So ist klar, dass Verlauf und Jahresplanung zu diesem Beruf gehören.
async function kontextLeiste(r, liste) {
  const el = document.getElementById('kontext');
  const zeigen = (name, href, links) => {
    el.setAttribute('aria-label', name);
    el.innerHTML = `<div class="wrap kx-zeile"><a class="kx-name" href="${href}">${esc(name)}</a>${links.length ? liste(links) : ''}</div>`;
    el.hidden = false;
  };
  if (!r.id && !r.fach) return (el.hidden = true);
  try {
    if (r.fach) {
      const f = (await gemeinsam()).allgemeinbildung.find((x) => x.id === r.fach);
      if (route().fach !== r.fach) return;
      if (!f) return (el.hidden = true);
      return zeigen(f.fach, `#/fach/${r.fach}`, [[`#/fach/${r.fach}`, 'Module', true]]);
    }
    const b = (await verzeichnis()).berufe.find((x) => x.id === r.id);
    if (route().id !== r.id) return;
    if (!b) return (el.hidden = true);
    zeigen(b.name, `#/beruf/${r.id}`, [
      [`#/beruf/${r.id}`, 'Verlauf', r.ansicht === 'beruf' || r.ansicht === 'lf'],
      [`#/beruf/${r.id}/planung`, 'Jahresplanung', r.ansicht === 'planung']
    ]);
  } catch {
    el.hidden = true;
  }
}

// Abschnitte, die von den Grundlagen auf die Seite „Was ist BNE?“ umgezogen sind (alte Links bleiben gültig).
const UMGEZOGEN = { gestaltungskompetenz: 'gestaltungskompetenz', handabdruck: 'handabdruck' };

async function render() {
  const r = route();
  if (r.ansicht === 'grundlagen' && UMGEZOGEN[r.abschnitt]) return location.replace(`#/bne/${UMGEZOGEN[r.abschnitt]}`);
  document.body.dataset.ansicht = r.ansicht;
  nav(r);
  try {
    if (r.ansicht === 'start') await startAnsicht(main, r);
    else if (r.ansicht === 'beruf') await berufAnsicht(main, r);
    else if (r.ansicht === 'lf') await lernfeldAnsicht(main, r);
    else if (r.ansicht === 'planung') await planungAnsicht(main, r);
    else if (r.ansicht === 'faq') faqAnsicht(main);
    else if (r.ansicht === 'grundlagen') grundlagenAnsicht(main);
    else if (r.ansicht === 'bne') bneAnsicht(main);
    else if (r.ansicht === 'fach') await fachAnsicht(main, r);
    else if (r.ansicht === 'modul') await modulAnsicht(main, r);
    else if (r.ansicht === 'merkliste') await merklisteAnsicht(main);
    else if (r.ansicht === 'aenderungen') await aenderungenAnsicht(main);
    else if (r.ansicht === 'bericht') await berichtAnsicht(main, r);
    merkAktualisieren(main);
  } catch (e) {
    console.error(e);
    const lokal = location.protocol === 'file:';
    main.innerHTML = `<div class="wrap"><h1 tabindex="-1">Die Daten konnten nicht geladen werden</h1>
      <p>${esc(e instanceof Ladefehler ? e.message : 'Bitte die Seite neu laden. Bleibt der Fehler bestehen, ist eine Datendatei fehlerhaft.')}</p>
      ${lokal ? '<p>Die Seite wurde direkt als Datei geöffnet. Bitte über einen kleinen Webserver starten, zum Beispiel mit <code>python3 -m http.server 8000</code> im Projektordner.</p>' : ''}
      <p><a href="#/">Zur Startseite</a></p></div>`;
  }
  // Fokus und Scroll nur beim Wechsel der Ansicht, nicht bei Änderungen innerhalb.
  const schluessel = location.hash.split('?')[0];
  if (schluessel !== letzteRoute) {
    const ziel = main.querySelector('h1');
    if (letzteRoute && ziel) {
      ziel.setAttribute('tabindex', '-1');
      ziel.focus({ preventScroll: true });
    }
    window.scrollTo(0, 0);
    letzteRoute = schluessel;
  }
  // Sprung zu einer Idee oder einem Bezug, zum Beispiel #/beruf/x/lf/5?ziel=idee-5-0-1 (aus der Suche).
  const ziel = new URLSearchParams(location.hash.split('?')[1] || '').get('ziel');
  if (ziel && r.ansicht !== 'start') {
    const el = main.querySelector(`#${CSS.escape(ziel)}`);
    if (el) {
      if (el.tagName === 'DETAILS') el.open = true;
      el.scrollIntoView({ block: 'start' });
      el.classList.add('gesucht');
    }
  }
  // Sprung zu einem Abschnitt der Startseite, zum Beispiel #/?abschnitt=alle-berufe.
  const abschnitt = r.ansicht === 'start' && r.q.get('abschnitt');
  if (abschnitt) main.querySelector(`#${CSS.escape(abschnitt)}`)?.scrollIntoView({ block: 'start' });
  // Abschnitt der Grundlagen, zum Beispiel #/grundlagen/gestaltungskompetenz.
  if (r.ansicht === 'grundlagen' && r.abschnitt) {
    const k = main.querySelector(`#gl-${CSS.escape(r.abschnitt)}`);
    if (k) {
      k.open = true;
      k.scrollIntoView({ block: 'start' });
    }
  }
  // Abschnitt der Seite „Was ist BNE?“, zum Beispiel #/bne/gestaltungskompetenz.
  if (r.ansicht === 'bne' && r.abschnitt) main.querySelector(`#bne-${CSS.escape(r.abschnitt)}`)?.scrollIntoView({ block: 'start' });
  const h1 = main.querySelector('h1');
  const teil = { beruf: 'Verlauf', planung: 'Jahresplanung', faq: 'FAQ', grundlagen: 'Grundlagen', bne: 'Was ist BNE?' }[r.ansicht];
  const fachName = r.fach && main.querySelector('.druck-beruf')?.textContent;
  document.title = h1 && r.ansicht !== 'start' ? [teil, ['faq', 'grundlagen', 'bne'].includes(r.ansicht) ? '' : h1.textContent.trim(), fachName, 'Nachhaltig unterrichten'].filter(Boolean).join(' | ') : 'Nachhaltig unterrichten | BNE in den Lernfeldern der Berufsschule';
}

window.addEventListener('hashchange', render);
// Menü auf dem Handy: öffnen und schließen, Escape und Klick daneben schließen es.
const hauptnav = document.getElementById('hauptnav');
// Höhe des stehenden Kopfs für scroll-padding-top (Sprungziele, Suche, Ideen)
// Die Kontextleiste (Beruf, Verlauf, Jahresplanung) steht nur auf größeren Bildschirmen mit.
const kopf = document.querySelector('.top');
const kontext = document.getElementById('kontext');
const kopfHoehe = () => {
  const st = document.documentElement.style;
  st.setProperty('--kopf-h', `${kopf.offsetHeight}px`);
  const steht = !kontext.hidden && getComputedStyle(kontext).position === 'sticky';
  st.setProperty('--kontext-h', `${steht ? kontext.offsetHeight : 0}px`);
};
if ('ResizeObserver' in window) { const ro = new ResizeObserver(kopfHoehe); ro.observe(kopf); ro.observe(kontext); }
window.addEventListener('resize', kopfHoehe);
kopfHoehe();
const menue = (auf) => {
  hauptnav.classList.toggle('offen', auf);
  hauptnav.querySelector('.menue-knopf')?.setAttribute('aria-expanded', String(auf));
};
hauptnav.addEventListener('click', (e) => {
  if (e.target.closest('.menue-knopf')) menue(!hauptnav.classList.contains('offen'));
  else if (e.target.closest('a')) menue(false);
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && hauptnav.classList.contains('offen')) {
    menue(false);
    hauptnav.querySelector('.menue-knopf')?.focus();
  }
});
document.addEventListener('click', (e) => {
  if (hauptnav.classList.contains('offen') && !hauptnav.contains(e.target)) menue(false);
});
// Merken-Knöpfe in allen Ansichten.
main.addEventListener('click', (e) => {
  const b = e.target.closest('[data-merk]');
  if (b) merkUmschalten(b.dataset.merk);
  const k = e.target.closest('[data-kopieren]');
  if (k) promptKopieren(k);
});
// Änderung der Merkliste: Knöpfe und Zähler aktualisieren, die Merkliste selbst neu zeichnen.
window.addEventListener('merkliste', () => {
  merkAktualisieren(main);
  const r = route();
  if (r.ansicht === 'merkliste') render();
  else nav(r);
});
// Merkliste in einem anderen Tab geändert.
window.addEventListener('storage', (e) => {
  if (e.key === 'bne-kompass-merkliste') window.dispatchEvent(new Event('merkliste'));
});
render();

aenderungen()
  .then((a) => {
    const v = versionText(a.version);
    if (v) document.getElementById('stand').textContent = `· Version vom ${v}`;
  })
  .catch(() => {});
