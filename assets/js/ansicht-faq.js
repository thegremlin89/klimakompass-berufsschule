// FAQ: Aufbau und Bedienung des Klimakompasses als eigene Seite.
import { legende } from './hilfen.js';

const FRAGEN = [
  ['Was zeigt der Klimakompass?',
    `<p>Der Klimakompass zeigt für Lehrkräfte an bayerischen Berufsschulen, wo Klimaschutz, Umweltschutz und Nachhaltigkeit im Lehrplan eines Ausbildungsberufs verankert sind, in welcher Reihenfolge sie in der Ausbildung behandelt werden und wie sie sich im Unterricht aufgreifen lassen.</p>`],
  ['Wie ist die Seite eines Berufs aufgebaut?',
    `<p>Unter der Beschreibung des Berufs stehen die Stundentafel und die lernfeldübergreifenden Bezüge aus den Vorbemerkungen der Lehrpläne und aus der Ausbildungsordnung. Darunter folgt der Verlauf der Ausbildung: Die Jahrgangsstufen stehen untereinander und lassen sich einzeln aufklappen. Darin sind die Lernfelder in der Reihenfolge des Lehrplans nach Unterrichtsfach geordnet.</p>
     <p>Die Detailansicht eines Lernfelds enthält die Fundstellen im Lehrplan und zu jedem Bezug passende Unterrichtsideen. Mit den Knöpfen am Ende der Detailansicht lässt sich zum vorigen und zum nächsten Lernfeld blättern.</p>`],
  ['Was bedeuten die Farben?',
    `<p>Farbe und Bezeichnung geben die Art des Lehrplanbezugs an. Bei einem Lernfeld steht der stärkste Bezug, den es enthält. Die Bezeichnung steht immer zusätzlich zur Farbe.</p>
     ${legende()}`],
  ['Woher stammen die Inhalte?',
    `<p>Grundlage sind ausschließlich die bayerischen Lehrpläne und Rahmenlehrpläne sowie die Ausbildungsordnungen der erfassten Berufe, für die Grundlagen aller Berufe außerdem die Bayerische Verfassung und das BayEUG. Jeder Bezug ist auf eine Stelle im jeweiligen Plan zurückgeführt (Lernfeld, Seite oder Wortlaut). Die verwendeten Pläne stehen bei jedem Beruf unter „Quellen“. Maßgeblich sind immer die Lehrpläne selbst.</p>`],
  ['Stehen die Unterrichtsideen im Lehrplan?',
    `<p>Nein. Die Unterrichtsideen sind Vorschläge. Sie knüpfen an einen Bezug im Lehrplan an und bauen im Verlauf der Ausbildung aufeinander auf. Jede Idee lässt sich als eigenes Blatt drucken.</p>`],
  ['Was lässt sich drucken?',
    `<p>Die Übersicht eines Berufs, jede Unterrichtsidee als eigenes Blatt und die Jahresplanung einer Jahrgangsstufe (A4 quer). Der jeweilige Druckknopf steht in der Ansicht.</p>`],
  ['Wo wird die Jahresplanung gespeichert?',
    `<p>Nur im Browser auf dem verwendeten Gerät (localStorage). Es wird nichts übertragen. „Planung leeren“ entfernt die Eingaben wieder. Einzelheiten stehen in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>`],
  ['Was gilt für alle Berufe?',
    `<p>Rechtsgrundlagen in Bayern, der Bildungsauftrag der Berufsschule, die Standardberufsbildposition „Umweltschutz und Nachhaltigkeit“ und die allgemeinbildenden Fächer stehen einmal auf der Startseite unter <a href="#/?abschnitt=alle-berufe">Für alle Berufe</a>.</p>`],
  ['Welche Berufe sind erfasst?',
    `<p>Die Berufe werden nach und nach ergänzt. Der aktuelle Stand steht in der <a href="#/">Liste aller Berufe</a>.</p>`]
];

export function faqAnsicht(main) {
  main.innerHTML = `<div class="wrap faq">
    <h1>Häufige Fragen</h1>
    <p class="lead">Aufbau des Klimakompasses, Einstufung der Lehrplanbezüge und Hinweise zur Nutzung.</p>
    <div class="faq-liste">
      ${FRAGEN.map(([f, a]) => `<details class="kasten">
        <summary><span class="sum-t">${f}</span></summary>
        <div class="faq-a">${a}</div>
      </details>`).join('')}
    </div>
  </div>`;
}
