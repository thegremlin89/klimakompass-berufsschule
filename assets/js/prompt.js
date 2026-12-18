// Musterprompt: Unterrichtsidee mit einem KI-Sprachmodell weiterentwickeln (Ablauf, Arbeitsblatt, Differenzierung).
// Der Prompt wird aus den Daten der Idee zusammengesetzt. Angaben in eckigen Klammern ergänzt die Lehrkraft.
import { esc, SDG, STUFE_INFO } from './hilfen.js';
import { ausarbeitungText } from './impuls.js';


// k: { beruf, jgst, fach, einheit (Lernfeld oder Modul mit Titel), stunden, kompetenz, bezuege, idee, vorher }
export function musterprompt(k) {
  const i = k.idee;
  const z = [];
  z.push('Du bist eine erfahrene Lehrkraft an einer bayerischen Berufsschule und unterstützt mich bei der Planung einer Unterrichtssequenz zu Bildung für nachhaltige Entwicklung (BNE).');
  z.push('');
  z.push('KONTEXT AUS DEM LEHRPLAN (aus „Nachhaltig unterrichten“)');
  z.push(k.stufe && k.stufe !== 'Jahrgangsstufe' ? 'Klasse: [Klassenform und Berufsfeld der Klasse]' : `Ausbildungsberuf: ${k.beruf || '[Ausbildungsberuf der Klasse]'}`);
  z.push(`${k.stufe || 'Jahrgangsstufe'}: ${k.jgst}${k.fach ? `, Unterrichtsfach: ${k.fach}` : ''}`);
  z.push(`${k.einheit}${k.stunden ? ` (Zeitrichtwert ${k.stunden} Stunden)` : ''}`);
  if (k.kompetenz) z.push(`Kompetenzbeschreibung (sinngemäß): ${k.kompetenz}`);
  if (k.bezuege.length) {
    z.push('Bezug zum Lehrplan:');
    k.bezuege.forEach((b) => z.push(`- ${b.thema} (${STUFE_INFO[b.stufe].lang}): ${b.zitat ? `„${b.text}“` : b.text}${b.fundstelle ? ` (Fundstelle: ${b.fundstelle})` : ''}`));
  }
  if (i.sdg?.length) z.push(`Nachhaltigkeitsziele: ${i.sdg.map((n) => `SDG ${n} ${SDG[n]}`).join('; ')}`);
  if (k.vorher.length) z.push(`Baut auf: ${k.vorher.join('; ')}`);
  z.push('');
  z.push('UNTERRICHTSIDEE (Impuls, nicht Teil des Lehrplans)');
  z.push(`${i.titel}${i.dauer ? ` (Umfang etwa ${i.dauer})` : ''}`);
  z.push(i.beschreibung);
  const aus = ausarbeitungText(i);
  if (aus.length) {
    z.push('');
    z.push('AUSGEARBEITETER VORSCHLAG (aus „Nachhaltig unterrichten“)');
    aus.forEach((x) => z.push(x));
  }
  z.push('');
  z.push('MEINE KLASSE (bitte ergänzen)');
  z.push('- Verfügbare Zeit: [zum Beispiel 4 Unterrichtseinheiten zu je 45 Minuten]');
  z.push('- Klassengröße und Zusammensetzung: [zum Beispiel 22 Auszubildende, davon 4 mit Deutsch als Zweitsprache]');
  z.push('- Vorwissen: [zum Beispiel was aus früheren Lernfeldern bekannt ist]');
  z.push('- Ausstattung: [zum Beispiel Laptops, Messgeräte, Beamer]');
  z.push('- Schwerpunkt oder Besonderheiten: [optional]');
  z.push('');
  z.push('AUFGABE');
  z.push('Fehlen wichtige Angaben, stelle zuerst höchstens drei kurze Rückfragen. Erstelle danach:');
  if (i.ablauf?.length) z.push('1. Eine Anpassung des ausgearbeiteten Ablaufs an meine Klasse und die verfügbare Zeit: Phasen, Zeiten, Methoden und Sozialformen. Begründe kurz, was du änderst.');
  else z.push(k.lernfeld
    ? '1. Einen Ablaufvorschlag mit Phasen, Zeiten, Methoden und Sozialformen, handlungsorientiert nach dem Lernfeldkonzept (Informieren, Planen, Entscheiden, Durchführen, Kontrollieren, Bewerten), ausgehend von einer realistischen Situation aus dem Ausbildungsbetrieb.'
    : '1. Einen Ablaufvorschlag mit Phasen, Zeiten, Methoden und Sozialformen, handlungsorientiert und mit Bezug zur Lebens- und Arbeitswelt der Auszubildenden.');
  z.push('2. Ein Arbeitsblatt für die Auszubildenden als druckfertigen Text: Situationsbeschreibung, Aufgaben, Platz für Antworten. Dazu einen Lösungsvorschlag für die Lehrkraft.');
  z.push('3. Eine Differenzierung: eine Variante mit Unterstützung (zum Beispiel sprachliche Hilfen, Teilschritte, Wortspeicher) und eine Variante zur Vertiefung.');
  z.push('4. Einen kurzen Hinweis, wie die ökologische, soziale und ökonomische Perspektive verbunden werden und an welcher Stelle die Auszubildenden eine eigene, begründete Bewertung vornehmen.');
  z.push('');
  z.push('WICHTIG');
  z.push('- Bleibe beim genannten Lehrplanbezug und erfinde keine Lehrplaninhalte.');
  z.push('- Gib keine Zahlen (zum Beispiel Emissionsfaktoren, Preise, Grenzwerte) als gesicherte Fakten aus. Kennzeichne benötigte Werte als von der Lehrkraft zu prüfen und nenne, welche Art von aktueller, belastbarer Quelle dafür geeignet ist.');
  z.push('- Schreibe sachlich und für Auszubildende verständlich.');
  return z.join('\n');
}

export function promptBox(text) {
  const mitMarken = esc(text).replace(/\[[^\]\n]+\]/g, (m) => `<mark>${m}</mark>`);
  return `<details class="prompt-box noprint">
    <summary>Mit KI weiterentwickeln <span class="klein">(Musterprompt)</span></summary>
    <div class="prompt-inhalt">
      <p>Den Prompt kopieren, die markierten Angaben in eckigen Klammern ergänzen und in ein KI-Sprachmodell einfügen. Es schlägt dann Ablauf, Arbeitsblatt und Differenzierung vor.</p>
      <p>Für diese umfangreiche Aufgabe ist ein leistungsfähiges, aktuelles Sprachmodell nötig, zum Beispiel Claude Sonnet (für Lehrkräfte über ais.chat), ein aktuelles Gemini- oder ChatGPT-Modell. Kostenlose Varianten liefern hier oft knappere oder ungenauere Ergebnisse.</p>
      <p class="prompt-warn">Keine personenbezogenen Daten von Schülerinnen und Schülern eingeben. Ergebnisse fachlich prüfen, vor allem Zahlen und Fakten.</p>
      <p><button type="button" class="knopf klein-k" data-kopieren>Prompt kopieren</button> <span class="prompt-status" aria-live="polite"></span></p>
      <pre class="prompt-text" tabindex="0">${mitMarken}</pre>
    </div>
  </details>`;
}

// Kopieren mit Rückmeldung (Zwischenablage, sonst Markierung zum manuellen Kopieren).
export async function promptKopieren(knopf) {
  const box = knopf.closest('.prompt-inhalt');
  const pre = box.querySelector('.prompt-text');
  const status = box.querySelector('.prompt-status');
  try {
    await navigator.clipboard.writeText(pre.textContent);
    status.textContent = 'Kopiert.';
  } catch {
    const r = document.createRange();
    r.selectNodeContents(pre);
    const s = getSelection();
    s.removeAllRanges();
    s.addRange(r);
    status.textContent = 'Text ist markiert und lässt sich jetzt kopieren.';
  }
}
