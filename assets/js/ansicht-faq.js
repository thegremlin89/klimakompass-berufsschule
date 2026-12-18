// FAQ: Aufbau und Bedienung der Seite als eigene Seite.
import { legende } from './hilfen.js';

const FRAGEN = [
  ['Was zeigt „Nachhaltig unterrichten“?',
    `<p>Die Seite zeigt für Lehrkräfte an bayerischen Berufsschulen, wo der Lehrplan eines Ausbildungsberufs Themen nachhaltiger Entwicklung enthält, ökologisch, sozial und ökonomisch, zugeordnet zu den 17 Zielen für nachhaltige Entwicklung (SDGs). Sie zeigt, in welcher Reihenfolge die Themen in der Ausbildung behandelt werden und wie sie sich im Unterricht aufgreifen lassen.</p>`],
  ['Wie ist die Seite eines Berufs aufgebaut?',
    `<p>Unter der Beschreibung des Berufs stehen die Stundentafel und der Verlauf der Ausbildung: Die Jahrgangsstufen stehen untereinander und lassen sich einzeln aufklappen. Darin sind die Lernfelder in der Reihenfolge des Lehrplans nach Unterrichtsfach geordnet. Darunter folgen die Bezüge für den gesamten Unterricht aus den Vorbemerkungen der Lehrpläne und aus der Ausbildungsordnung sowie die Quellen. Beim Zeigen mit der Maus auf eine Farbmarke (explizit, direkt, indirekt) erscheint ihre Bedeutung.</p>
     <p>Die Detailansicht eines Lernfelds beginnt mit der Kompetenzbeschreibung. Darunter folgen die Unterrichtsideen. Jede Idee nennt schon zugeklappt die Art und das Thema ihres Lehrplanbezugs, aufgeklappt auch die Fundstelle. Merken, Drucken und PDF stehen bei ausgearbeiteten Ideen oben und unten. Am Ende stehen die Bezüge im Lehrplan mit Wortlaut, jeweils mit Link zu den passenden Ideen. Mit den Knöpfen am Ende der Detailansicht lässt sich zum vorigen und zum nächsten Lernfeld blättern.</p>`],
  ['Was bedeuten die Farben?',
    `<p>Farbe und Bezeichnung geben die Art des Lehrplanbezugs an. Bei einem Lernfeld steht der stärkste Bezug, den es enthält. Die Bezeichnung steht immer zusätzlich zur Farbe.</p>
     ${legende()}`],
  ['Was bedeutet Bildung für nachhaltige Entwicklung hier?',
    `<p>Erfasst werden Lehrplanbezüge zu allen drei Dimensionen nachhaltiger Entwicklung: ökologisch (zum Beispiel Klima- und Umweltschutz, Ressourcen), sozial (zum Beispiel Gesundheit, Arbeitsschutz, Bildung, Gleichberechtigung, Frieden) und ökonomisch (zum Beispiel menschenwürdige Arbeit, Innovation, nachhaltiger Konsum). Jeder Bezug ist einem oder mehreren der 17 Ziele für nachhaltige Entwicklung (SDGs) zugeordnet.</p>
     <p>Die Zuordnung der SDGs zu den Dimensionen folgt dem SDG-Wedding-Cake des Stockholm Resilience Centre (Rockström und Sukhdev, 2016): ökologisch (Biosphäre) SDG 6, 13, 14, 15; sozial (Gesellschaft) SDG 1, 2, 3, 4, 5, 7, 11, 16; ökonomisch (Wirtschaft) SDG 8, 9, 10, 12. SDG 17 gilt für alle Dimensionen. Nach diesem Modell gehören zum Beispiel Energie (SDG 7) zur sozialen und Konsum und Produktion (SDG 12) zur ökonomischen Dimension. Eine Grafik dazu steht unter <a href="#/bne/dimensionen">Was ist BNE?</a></p>`],
  ['Wie funktioniert der Filter?',
    `<p>Auf der Seite eines Berufs oder Fachs lässt sich nach Dimension (ökologisch, sozial, ökonomisch) oder nach einzelnen SDGs filtern. Lernfelder und Module ohne Treffer werden blass dargestellt, die Reihenfolge der Ausbildung bleibt sichtbar. Die Jahrgangsstufen nennen die Zahl der Treffer. In der Detailansicht werden nur die passenden Bezüge angezeigt.</p>
     <p>Der Filter steht in der Adresse der Seite. Ein gefilterter Link lässt sich weitergeben, und beim Drucken steht der aktive Filter auf dem Blatt.</p>`],
  ['Woher stammen die Inhalte?',
    `<p>Grundlage sind ausschließlich die bayerischen Lehrpläne und Rahmenlehrpläne sowie die Ausbildungsordnungen der erfassten Berufe, für die Grundlagen aller Berufe außerdem die Bayerische Verfassung und das BayEUG. Die Zuordnung der SDGs zu den Dimensionen folgt dem SDG-Wedding-Cake. Jeder Bezug ist auf eine Stelle im jeweiligen Plan zurückgeführt (Lernfeld, Seite oder Wortlaut). Die verwendeten Pläne stehen bei jedem Beruf unter „Quellen“. Maßgeblich sind immer die Lehrpläne selbst.</p>`],
  ['Stehen die Unterrichtsideen im Lehrplan?',
    `<p>Nein. Die Unterrichtsideen sind Vorschläge. Sie knüpfen an einen Bezug im Lehrplan an und bauen im Verlauf der Ausbildung aufeinander auf. Jede Idee lässt sich als eigenes Blatt drucken.</p>`],
  ['Was bedeutet „mit Stundenablauf“?',
    `<p>Die Unterrichtsideen sind als Stundenablauf ausgearbeitet: Leitfrage, Lernziele, Erfolgskriterien, Ablauf mit Zeiten und Sozialformen, Zwischencheck, Material, typische Fehlvorstellung, Aufgabenidee mit Erwartungshorizont und die geförderte Gestaltungskompetenz nach de Haan. Sie gehen über den Lehrplan hinaus und lassen sich an die eigene Klasse anpassen, auch mit dem Musterprompt. Das Druckblatt umfasst dann zwei bis drei Seiten und steht auch als PDF zum Herunterladen bereit (Knopf „PDF herunterladen“ bei der Idee und Liste auf der Seite Grundlagen).</p>
     <p>Worauf die Ausarbeitungen beruhen, steht auf der Seite <a href="#/grundlagen">Grundlagen</a>: Merkmale guten Unterrichts, Beutelsbacher Konsens, Sprechen über Nachhaltigkeit ohne Angst und häufige Fehlvorstellungen. Was Bildung für nachhaltige Entwicklung ist, mit den drei Dimensionen, der Gestaltungskompetenz nach de Haan und dem Handabdruck, erklärt die Seite <a href="#/bne">Was ist BNE?</a></p>`],
  ['Was lässt sich drucken?',
    `<p>Die Übersicht eines Berufs, jede Unterrichtsidee als eigenes Blatt und die Jahresplanung einer Jahrgangsstufe (A4 quer). Der jeweilige Druckknopf steht in der Ansicht.</p>
     <p>Mehrere Ideen lassen sich mit „Merken“ sammeln und auf der Seite <a href="#/merkliste">Merkliste</a> gemeinsam drucken, je Idee ein Blatt.</p>
     <p>Öffnet sich auf einem Mobilgerät kein Druckfenster, ist die Seite meist in einer App geöffnet (zum Beispiel aus einem Messenger). Dann hilft es, die Seite im Browser (Safari oder Chrome) zu öffnen. Auf der Merkliste druckt auch der Befehl „Drucken“ aus dem Menü des Browsers die richtigen Blätter.</p>`],
  ['Was ist der Musterprompt bei einer Unterrichtsidee?',
    `<p>Die Unterrichtsideen sind Impulse. Unter jeder Idee steht in einer aufklappbaren Box „Mit KI weiterentwickeln“ ein Musterprompt. Er enthält bereits Beruf, Lernfeld, Lehrplanbezug mit Fundstelle, SDGs und die Idee. Nach dem Kopieren werden die Angaben in eckigen Klammern ergänzt (zum Beispiel Unterrichtszeit, Zusammensetzung der Klasse, Ausstattung). Ein KI-Sprachmodell schlägt dann Ablauf, Arbeitsblatt und Differenzierung vor. Ist die Idee bereits ausgearbeitet, enthält der Prompt den Stundenablauf, und das Sprachmodell passt ihn an.</p>
     <p>Dafür ist ein leistungsfähiges, aktuelles Sprachmodell nötig. Personenbezogene Daten von Schülerinnen und Schülern gehören nicht in den Prompt. Die Ergebnisse sind fachlich zu prüfen.</p>`],
  ['Gibt es eine Übersicht zu nachhaltiger Entwicklung im Lehrplan eines Berufs?',
    `<p>Ja. Auf der Seite eines Berufs öffnet „Nachhaltige Entwicklung im Lehrplan (PDF)“ eine Übersicht mit allen Bezügen, Fundstellen und SDGs sowie einer Darstellung, welche SDGs im Ausbildungsverlauf vertreten sind. Sie eignet sich zum Beispiel für Schulprogramm, Fachbetreuung oder die Bewerbung als Klimaschule.</p>`],
  ['Was hat sich zuletzt geändert?',
    `<p>Neue Funktionen und Inhalte stehen auf der Seite <a href="#/aenderungen">Änderungen</a>. Die Version (Datum und Uhrzeit der Veröffentlichung) steht im Fuß jeder Seite.</p>`],
  ['Wo werden Jahresplanung und Merkliste gespeichert?',
    `<p>Nur im Browser auf dem verwendeten Gerät (localStorage). Es wird nichts übertragen. „Planung leeren“ und „Liste leeren“ entfernen die Einträge wieder. Einzelheiten stehen in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>`],
  ['Was gilt für alle Berufe?',
    `<p>Die allgemeinbildenden Fächer (Politik und Gesellschaft, Deutsch, Katholische Religionslehre, Ethik, Sport) und die Rechtsgrundlagen in Bayern stehen einmal auf der Startseite unter <a href="#/?abschnitt=alle-berufe">Für alle Berufe</a>.</p>`],
  ['Welche Berufe sind erfasst?',
    `<p>Die Berufe werden nach und nach ergänzt. Der aktuelle Stand steht in der <a href="#/">Liste aller Berufe</a>.</p>`]
];

export function faqAnsicht(main) {
  main.innerHTML = `<div class="wrap faq">
    <h1>Häufige Fragen</h1>
    <p class="lead">Aufbau der Seite, Einstufung der Lehrplanbezüge und Hinweise zur Nutzung.</p>
    <div class="faq-liste">
      ${FRAGEN.map(([f, a]) => `<details class="kasten">
        <summary><span class="sum-t">${f}</span></summary>
        <div class="faq-a">${a}</div>
      </details>`).join('')}
    </div>
  </div>`;
}
