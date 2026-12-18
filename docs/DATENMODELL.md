# Datenmodell

Alle Inhalte liegen als JSON in `data/`. Die Seite liest nur diese Dateien, deshalb braucht ein neuer Beruf keine Änderung am Code. Vollständiges Beispiel: `data/berufe/elektroniker-betriebstechnik.json`.

## Bayerische Besonderheiten

- Grundlage sind die **Lehrplanrichtlinien (LPR)** des ISB. Sie übernehmen die Lernfelder des KMK-Rahmenlehrplans, ordnen sie aber **Unterrichtsfächern** zu (zum Beispiel Steuerungstechnik) und **Jahrgangsstufen** (10, 11, 12/13).
- Ein Lernfeld kann auf **zwei Jahrgangsstufen verteilt** sein (beim Elektroniker für Betriebstechnik LF 9 und LF 10). Dann gibt es zwei Einträge mit gleicher `nr` und `teil: 1` bzw. `teil: 2`.
- Die **Jahrgangsstufe 10** steht oft in einem eigenen Lehrplan für das ganze Berufsfeld. Fehlt er, werden die Lernfelder mit `"ausstehend": true` geführt.
- Die Reihenfolge der Lernfelder innerhalb einer Jahrgangsstufe ist laut LPR nicht verbindlich. Die Reihenfolge im Array ist die empfohlene Reihenfolge.

## `data/berufe.json`: Verzeichnis

```json
{
  "stand": "2026-12-11",
  "berufsfelder": [{ "id": "elektrotechnik", "name": "Elektrotechnik" }],
  "berufe": [
    {
      "id": "elektroniker-betriebstechnik",
      "name": "Elektroniker/-in für Betriebstechnik",
      "berufsfeld": "elektrotechnik",
      "datei": "berufe/elektroniker-betriebstechnik.json",
      "status": "in-arbeit",
      "hinweis": "Jgst. 10 fehlt noch."
    }
  ]
}
```

`status`: `fertig`, `in-arbeit` oder `geplant`. Berufe mit `geplant` erscheinen auf der Startseite grau und ohne Link, `datei` darf dann fehlen. `in-arbeit` wird mit Hinweis angezeigt. Optional `bericht`: Pfad zur PDF „Nachhaltige Entwicklung im Lehrplan“ (`berichte/<id>.pdf`, erzeugt mit `node tools/bericht.cjs`). Ist das Feld gesetzt, zeigt die Seite des Berufs den Knopf „Nachhaltige Entwicklung im Lehrplan (PDF)“.

Optional:

- `berufsfelder[].grundstufe`: Pfad (relativ zu `data/`) zur gemeinsamen Jahrgangsstufe 10 des Berufsfelds, zum Beispiel `"berufsfelder/elektrotechnik-jgst10.json"`. Siehe unten.
- `berufe[].grundstufe`: überschreibt die Grundstufe des Berufsfelds für diesen einen Beruf. `null` heißt: keine gemeinsame Grundstufe verwenden.
- `berufe[].suchbegriffe`: Liste weiterer Wörter für die Suche (zum Beispiel alte Berufsbezeichnungen).

## `data/berufe/<id>.json`: ein Beruf

| Feld | Bedeutung |
|---|---|
| `id`, `name`, `berufsfeld`, `dauer_monate`, `stand` | Stammdaten |
| `quellen[]` | `art`, `titel`, `stand`, `url`, `kuerzel` (LPR, RLP, AO). Auf das Kürzel verweisen die Fundstellen. |
| `standardberufsbildposition_nachhaltigkeit` | `true`, wenn die Ausbildungsordnung die Position "Umweltschutz und Nachhaltigkeit" (ab 2021) enthält |
| `jahrgangsstufen[]` | `id` ("10", "11", "12/13"), `name`, `ausbildungsjahr`, optional `hinweis` |
| `faecher[]` | `id`, `name` der Unterrichtsfächer laut LPR |
| `stundentafel` | `teilzeit` und `block`, jeweils `spalten` und `zeilen` mit `fach` und `werte` (Wochenstunden). Für ein Berufsgrundschuljahr (BGJ/s) stattdessen nur `vollzeit` mit demselben Aufbau. |
| `einleitung` | zwei bis vier Sätze, wo Klima im Beruf steckt |
| `uebergreifend[]` | Bezüge, die für alle Lernfelder gelten (Vorbemerkungen, Ausbildungsordnung), Aufbau wie `bezuege` |
| `lernfelder[]` | siehe unten |

### Lernfeld

```json
{
  "nr": 10,
  "teil": 2,
  "titel": "Energietechnische Anlagen errichten und in Stand halten",
  "jgst": "12/13",
  "fach": "iet",
  "stunden": 84,
  "fpl": 28,
  "fundstelle": "LPR S. 16",
  "kompetenz": "Kurze sinngemäße Zusammenfassung der Zielformulierung.",
  "bezuege": [
    {
      "stufe": "explizit",
      "thema": "Recycling und Entsorgung",
      "text": "Recycling und Entsorgung",
      "zitat": true,
      "fundstelle": "LPR S. 16, Inhalte"
    }
  ],
  "ideen": [
    {
      "titel": "PV-Anlage mit Speicher für den Betrieb",
      "beschreibung": "Was die Klasse tut und was sie dabei lernt.",
      "dauer": "8 UE",
      "baut_auf": [5],
      "zu": ["Energiesparfunktionen in Steuerungen"],
      "sdg": [7, 13]
    }
  ],
  "hinweis": ""
}
```

Optional kann eine Idee als Stundenablauf ausgearbeitet werden (Vorbild: Unterrichtsimpulse im Klimakompass Gymnasium). Alle Felder sind optional. Sie erscheinen in der Ansicht, auf dem Druckblatt der Idee (dann zwei bis drei Seiten) und im Musterprompt. Darstellung und Bezeichnungen der Gestaltungskompetenz stehen in `assets/js/impuls.js`.

```json
{
  "leitfrage": "Wie viel elektrische Energie nimmt ein Gerät auf, wenn es scheinbar ausgeschaltet ist?",
  "ziele": ["Die Lernenden messen ...", "..."],
  "erfolgskriterien": ["Ich kann ...", "..."],
  "ablauf": [
    { "phase": "Einstieg", "min": 15, "sozialform": "Plenum", "text": "..." },
    { "phase": "Messung", "min": 50, "sozialform": "Gruppenarbeit", "text": "..." }
  ],
  "zwischencheck": { "phase": "Messung", "text": "Frage an die Klasse ...", "dann": "Wenn unklar: ..." },
  "ergebnis": "Messprotokoll und Hochrechnung je Gerät",
  "wirkung": { "an": "Schulleitung, Hausmeister", "text": "Was über den Unterricht hinaus geschieht ..." },
  "material": { "vorhanden": ["..."], "vorbereiten": ["..."] },
  "fehlvorstellungen": [{ "vorstellung": "Ausgeschaltet heißt ...", "klaerung": "..." }],
  "aufgabe": { "text": "Aufgabe für Übung oder Leistungsnachweis", "erwartung": "Erwartungshorizont" },
  "gestaltungskompetenz": [{ "nr": 2, "stufe": "ueberpruefbar", "lern": "Woran es sich in der Stunde zeigt" }]
}
```

- `ablauf[].min` in Minuten. Die ältere Form `"dauer": "15 min"` funktioniert weiter. Die Summe der Minuten soll zu `dauer` der Idee passen (1 UE = 45 Minuten, `pruefen.mjs` gibt sonst einen Hinweis). Die Idee ersetzt Unterricht im Rahmen des Zeitrichtwerts und kommt nicht hinzu.
- `zwischencheck.phase` muss eine Phase aus `ablauf` sein. Der Check erscheint dort.
- `material` darf auch eine einfache Liste sein.
- `wirkung` (Handabdruck, Simon 12.12.2026): nur, wenn das Ergebnis tatsächlich jemanden außerhalb der Klasse erreicht oder die Klasse selbst etwas umsetzt. `an` nennt den Adressaten, `text` beschreibt, was geschieht. Das Ergebnis bleibt offen, auch „lohnt sich nicht“ ist eine gute Empfehlung. Betriebe werden nicht bewertet: Beispiele aus dem Betrieb sind freiwillig, Vorschläge an Ausbildende ein Angebot, kein Auftrag. Wo es keinen Sinn ergibt (zum Beispiel beim Prüfen von Schutzmaßnahmen), entfällt das Feld. Im Ablauf heißt die zugehörige Phase meist „Wirkung“. Angezeigt als „Wirkung (Handabdruck)“ neben Material und Ergebnis.
- `anregung` (optional, Simon 18.12.2026): `{ "titel", "von", "url" }`, wenn eine fremde Unterrichtsidee als Anregung diente, zum Beispiel aus der BNE-Box der LMU. Die Idee ist dann eine eigene Fassung für die Berufsschule, ohne übernommenen Wortlaut und ohne fremde Arbeitsblätter. Angezeigt als „Angeregt durch“ am Ende der Ausarbeitung.
- `gestaltungskompetenz`: höchstens zwei Teilkompetenzen nach de Haan (`nr` 1 bis 12). `stufe` ist `thematisiert`, `gefoerdert` oder `ueberpruefbar` (angezeigt als „gefördert und überprüfbar“). Teilkompetenzen 5, 6, 7, 10 und 11 lassen sich kaum überprüfen, dafür höchstens `gefoerdert`.
- Fachwissen über den Lehrplan hinaus ist in Ausarbeitungen erlaubt (Simon, 12.12.2026). Zahlen wie Preise oder Emissionsfaktoren nur als Beispielwerte, die die Lehrkraft aktuell prüft.

Regeln:

- `stufe`: `explizit`, `direkt` oder `indirekt` (Definition in `CLAUDE.md`).
- `zitat: true` heißt wörtlich aus dem Plan, sonst sinngemäß.
- `fpl`: Stundenanteil fachpraktische Lerninhalte, `null` wenn nicht ausgewiesen.
- `teil`: nur bei aufgeteilten Lernfeldern.
- `ausstehend: true`: Lernfeld bekannt, Lehrplantext fehlt noch. Dann keine Bezüge.
- `baut_auf`: Lernfeldnummern desselben Berufs. Die Oberfläche verlinkt sie.
- `zu`: Themen (`thema`) der Bezüge desselben Lernfeldeintrags, zu denen die Idee ein Beispiel ist. Die Idee steht dann in der Detailansicht direkt unter dem Bezug (bei mehreren Bezügen unter dem ersten, bei den übrigen als Verweis), und ihr Druckblatt nennt nur diese Bezüge. Jeder Bezug soll mindestens eine Idee haben. Die Themen eines Eintrags müssen dafür eindeutig sein. Ideen ohne `zu` stehen unter „Weitere Unterrichtsideen“.
- Lernfelder ohne Bezug trotzdem aufführen, mit leerem `bezuege`.
- Die stärkste Stufe eines Lernfelds (für die Farbe) berechnet der Code.

## `data/berufsfelder/<datei>.json`: gemeinsame Jahrgangsstufe 10

In Bayern steht die Jgst. 10 oft in einem Lehrplan für das ganze Berufsfeld (zum Beispiel für alle Elektroberufe). Damit sie nur einmal gepflegt wird, liegt sie in einer eigenen Datei:

```json
{
  "berufsfeld": "elektrotechnik",
  "titel": "Lehrplan für die Jahrgangsstufe 10, Berufsfeld Elektrotechnik",
  "stand": "2027-01-15",
  "hinweis": "",
  "quellen": [{ "art": "Lehrplan Bayern", "titel": "...", "stand": "...", "url": "", "kuerzel": "LP10" }],
  "faecher": [{ "id": "et10", "name": "..." }],
  "stundentafel": { "fundstelle": "...", "beschreibung": "...", "spalten": ["10"], "zeilen": [{ "fach": "...", "werte": [3] }] },
  "uebergreifend": [ { "stufe": "explizit", "thema": "Jgst. 10: ...", "text": "...", "fundstelle": "..." } ],
  "lernfelder": [ { "nr": 1, "jgst": "10", "fach": "et10", "...": "Aufbau wie bei einem Beruf" } ]
}
```

Wirkung: Ist beim Berufsfeld in `berufe.json` eine `grundstufe` eingetragen, ersetzen deren Lernfelder bei jedem Beruf dieses Felds alle Einträge mit `"jgst": "10"`, solange der Beruf keine eigenen, nicht ausstehenden Lernfelder der Jgst. 10 hat. Fächer und Quellen der Grundstufe werden ergänzt, ihre übergreifenden Bezüge stehen vor denen des Berufs. Die Stundentafel der Grundstufe (optional, nur eine Tabelle ohne Teilzeit/Block) erscheint getrennt über der des Berufs. Der Beruf selbst braucht nur die Jahrgangsstufe `"10"` in `jahrgangsstufen`. Die ausstehenden Platzhalter LF 1 bis 4 können danach aus den Berufsdateien entfernt werden, müssen aber nicht.

## `data/gemeinsam.json`: für alle Berufe

- `bildungsauftrag`: Bezug aus der allgemeinen Einführung aller bayerischen LPR.
- `rechtsgrundlagen[]`: Bezüge wie bei einem Lernfeld (`stufe`, `thema`, `text`, `zitat`, `fundstelle`), zusätzlich `url` (Link auf den Gesetzestext) und `anmerkung` (Einordnung). Derzeit Art. 131 und 141 der Bayerischen Verfassung sowie Art. 1 und 2 BayEUG, Wortlaut in `quellen/rechtsgrundlagen-bayern.txt`.
- Aus `gemeinsam.json` zeigt die Startseite (Abschnitt „Für alle Berufe“) die allgemeinbildenden Fächer als Karten und die Rechtsgrundlagen. `bildungsauftrag` und `standardberufsbildposition` werden derzeit nicht angezeigt.
- `standardberufsbildposition`: Titel, Lernziele, `gilt_fuer`, `geprueft`.
- `allgemeinbildung[]`: je Fach `fach`, `bezuege`, `ideen`, `hinweis`. Liegt der Lehrplan des Fachs vor, zusätzlich `id` und `datei` (Pfad unter `data/`); das Fach erhält dann eine eigene Seite `#/fach/<id>`.

## `data/faecher/<id>.json`: allgemeinbildendes Fach

Für Fächer mit eigenem Lehrplan über alle Berufe (zuerst Politik und Gesellschaft). Statt Lernfeldern gibt es Module.

| Feld | Inhalt |
|---|---|
| `id`, `name`, `art` | wie in `gemeinsam.json`, `art` zum Beispiel „Allgemeinbildendes Fach“ |
| `einleitung` | kurzer Überblick für die Kopfzeile |
| `planhinweise[]` | Hinweise des Lehrplans zu Stundenumfang, Pflicht- und Wahlmodulen, Reihenfolge |
| `quellen[]` | wie beim Beruf |
| `uebergreifend[]` | Bezüge aus Einführung und Fachprofil |
| `jahrgangsstufen[]` | `id`, `name`, `stunden` (verbindliche Stunden je Jahrgangsstufe) |
| `module[]` | `nr` (Text, zum Beispiel „12.2.1“), `titel`, `jgst`, `bereich` (Lebensbereich), `art` (`P` oder `W`), `stunden` (`null`, wenn der Plan keine nennt), `fundstelle`, `bezuege[]`, `ideen[]`, optional `hinweis` |
| `modularten` | optional, eigene Bezeichnungen für `P` und `W` (Deutsch: Regellehrplan, Wahlpflichtmodul), Standard Pflichtmodul und Wahlmodul |
| `bereich_bezeichnung` | optional, Bezeichnung für `bereich` in der Anzeige, Standard Lebensbereich |
| `stufe_bezeichnung` | optional, Bezeichnung für `jgst` in der Anzeige, Standard Jahrgangsstufe (Berufsvorbereitung: Klassenformen). Ist sie gesetzt, heißt die Übersicht „Module nach“ und der `bereich_bezeichnung` |

Im Eintrag in `gemeinsam.json` (`allgemeinbildung[]`) sind außerdem optional: `art` (Zeile über dem Namen auf der Karte, Standard Allgemeinbildendes Fach) und `gruppe` (`"berufsvorbereitung"`: Die Karte steht auf der Startseite im eigenen Abschnitt Berufsvorbereitung statt unter „Für alle Berufe“).

Ideen wie beim Lernfeld; `baut_auf` nennt Modulnummern als Text. Adressen: `#/fach/<id>` und `#/fach/<id>/modul/<nr>`.

Felder mit `"geprueft": false` oder einem `hinweis` sind in der Oberfläche dezent als "noch zu prüfen" zu kennzeichnen.

## Bezug: SDGs

Jeder Bezug (in Lernfeldern, Modulen, `uebergreifend`, `rechtsgrundlagen`, `bildungsauftrag`) hat `"sdg": [8, 12]`, eine Liste der passenden Ziele für nachhaltige Entwicklung (1 bis 17). Der Filter auf den Seiten der Berufe und Fächer liest sie. Die Dimension (ökologisch, sozial, ökonomisch) wird nicht gespeichert, sondern über den SDG-Wedding-Cake aus `DIMENSIONEN` in `assets/js/hilfen.js` abgeleitet. Filteradresse: `#/beruf/<id>?sdg=8,10`.

## Prüfen

`node tools/pruefen.mjs` im Hauptordner prüft alle Dateien gegen dieses Modell: Pflichtfelder, gültige Stufen, Fächer und Jahrgangsstufen, Verweise in `baut_auf` und `zu`, Bezüge ohne Unterrichtsidee, SDG-Nummern, aufgeteilte Lernfelder, Gedankenstriche. **Fehler** müssen behoben werden, **Hinweise** sind zum Nachsehen (zum Beispiel fehlende URLs oder eine Idee, die auf ein späteres Lernfeld verweist).

## Verwandte Begriffe für die Suche (`data/suchbegriffe.json`)

Die Suche auf der Startseite sucht nicht nur nach dem eingegebenen Wort (mit einfachen Wortformen wie Plural), sondern auch nach verwandten Begriffen. Jede Gruppe hat `wenn` (Wörter, die jemand eintippt) und `auch` (Begriffe, nach denen zusätzlich gesucht wird). Ein `*` am Ende eines Begriffs in `auch` kennzeichnet einen Wortanfang und wird bei der Anzeige als … dargestellt. Fehlt zu einem häufig gesuchten Wort ein Treffer, genügt ein neuer Eintrag hier, ohne Änderung am JavaScript.
