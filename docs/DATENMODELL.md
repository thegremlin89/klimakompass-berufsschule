# Datenmodell

Alle Inhalte liegen als JSON in `data/`. Die Seite liest nur diese Dateien, deshalb braucht ein neuer Beruf keine Änderung am Code. Vollständiges Beispiel: `data/berufe/elektroniker-betriebstechnik.json`.

## Bayerische Besonderheiten

- Grundlage sind die **Lehrplanrichtlinien (LPR)** des ISB. Sie übernehmen die Lernfelder des KMK-Rahmenlehrplans, ordnen sie aber **Unterrichtsfächern** zu (zum Beispiel Steuerungstechnik) und **Jahrgangsstufen** (10, 11, 12/13).
- Ein Lernfeld kann auf **zwei Jahrgangsstufen verteilt** sein (beim Elektroniker für Betriebstechnik LF 9 und LF 10). Dann gibt es zwei Einträge mit gleicher `nr` und `teil: 1` bzw. `teil: 2`.
- Die **Jahrgangsstufe 10** steht oft in einem eigenen Lehrplan für das ganze Berufsfeld. Fehlt er, werden die Lernfelder mit `"ausstehend": true` geführt.
- Die Reihenfolge der Lernfelder innerhalb einer Jahrgangsstufe ist laut LPR nicht verbindlich. Die Reihenfolge im Array ist die empfohlene Reihenfolge für die Klimabildung.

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

`status`: `fertig`, `in-arbeit` oder `geplant`.

## `data/berufe/<id>.json`: ein Beruf

| Feld | Bedeutung |
|---|---|
| `id`, `name`, `berufsfeld`, `dauer_monate`, `stand` | Stammdaten |
| `quellen[]` | `art`, `titel`, `stand`, `url`, `kuerzel` (LPR, RLP, AO). Auf das Kürzel verweisen die Fundstellen. |
| `standardberufsbildposition_nachhaltigkeit` | `true`, wenn die Ausbildungsordnung die Position "Umweltschutz und Nachhaltigkeit" (ab 2021) enthält |
| `jahrgangsstufen[]` | `id` ("10", "11", "12/13"), `name`, `ausbildungsjahr`, optional `hinweis` |
| `faecher[]` | `id`, `name` der Unterrichtsfächer laut LPR |
| `stundentafel` | `teilzeit` und `block`, jeweils `spalten` und `zeilen` mit `fach` und `werte` (Wochenstunden) |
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
      "sdg": [7, 13]
    }
  ],
  "hinweis": ""
}
```

Regeln:

- `stufe`: `explizit`, `direkt` oder `indirekt` (Definition in `CLAUDE.md`).
- `zitat: true` heißt wörtlich aus dem Plan, sonst sinngemäß.
- `fpl`: Stundenanteil fachpraktische Lerninhalte, `null` wenn nicht ausgewiesen.
- `teil`: nur bei aufgeteilten Lernfeldern.
- `ausstehend: true`: Lernfeld bekannt, Lehrplantext fehlt noch. Dann keine Bezüge.
- `baut_auf`: Lernfeldnummern desselben Berufs. Die Oberfläche verlinkt sie.
- Lernfelder ohne Bezug trotzdem aufführen, mit leerem `bezuege`.
- Die stärkste Stufe eines Lernfelds (für die Farbe) berechnet der Code.

## `data/gemeinsam.json`: für alle Berufe

- `bildungsauftrag`: Bezug aus der allgemeinen Einführung aller bayerischen LPR.
- `standardberufsbildposition`: Titel, Lernziele, `gilt_fuer`, `geprueft`.
- `allgemeinbildung[]`: je Fach `fach`, `bezuege`, `ideen`, `hinweis`.

Felder mit `"geprueft": false` oder einem `hinweis` sind in der Oberfläche dezent als "noch zu prüfen" zu kennzeichnen.
