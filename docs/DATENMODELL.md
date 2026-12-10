# Datenmodell

Alle Inhalte liegen als JSON in `data/`. Die Seite liest nur diese Dateien, deshalb braucht ein neuer Beruf keine Änderung am Code.

## `data/berufe.json`: Verzeichnis

```json
{
  "stand": "2026-12-11",
  "berufsfelder": [
    { "id": "elektrotechnik", "name": "Elektrotechnik" }
  ],
  "berufe": [
    {
      "id": "elektroniker-betriebstechnik",
      "name": "Elektroniker/-in für Betriebstechnik",
      "berufsfeld": "elektrotechnik",
      "datei": "berufe/elektroniker-betriebstechnik.json",
      "status": "fertig"
    }
  ]
}
```

`status`: `fertig`, `in-arbeit` oder `geplant`.

## `data/berufe/<id>.json`: ein Beruf

```json
{
  "id": "elektroniker-betriebstechnik",
  "name": "Elektroniker/-in für Betriebstechnik",
  "berufsfeld": "elektrotechnik",
  "dauer_monate": 42,
  "jahrgangsstufen": [10, 11, 12, 13],
  "standardberufsbildposition_nachhaltigkeit": true,
  "quellen": [
    {
      "art": "Rahmenlehrplan",
      "titel": "Rahmenlehrplan für den Ausbildungsberuf ...",
      "beschluss": "JJJJ-MM-TT",
      "url": "https://..."
    }
  ],
  "einleitung": "Zwei bis drei Sätze, wo im Beruf Klima eine Rolle spielt.",
  "lernfelder": [
    {
      "nr": 1,
      "titel": "Elektrotechnische Systeme analysieren und Funktionen prüfen",
      "jahr": 1,
      "stunden": 80,
      "kompetenz": "Kurze sinngemäße Zusammenfassung der Zielformulierung.",
      "bezuege": [
        {
          "stufe": "explizit",
          "thema": "Energieeffizienz",
          "text": "Sinngemäße Wiedergabe oder kurzes Zitat.",
          "zitat": true,
          "fundstelle": "RLP S. 12, LF 1, Absatz 3"
        }
      ],
      "ideen": [
        {
          "titel": "Stromzähler der Schule auslesen",
          "beschreibung": "Was die Klasse tut und was sie dabei lernt.",
          "dauer": "2 UE",
          "baut_auf": [],
          "sdg": [7, 13]
        }
      ],
      "hinweis": ""
    }
  ]
}
```

Regeln:

- `stufe` ist `explizit`, `direkt` oder `indirekt` (Definition in `CLAUDE.md`).
- Lernfelder ohne Bezug werden trotzdem aufgeführt, mit leerem `bezuege`.
- `jahr` ist das Ausbildungsjahr laut Rahmenlehrplan (1 bis 4). Die Zuordnung zu bayerischen Jahrgangsstufen ergibt sich aus `jahrgangsstufen`.
- `baut_auf` enthält Lernfeldnummern desselben Berufs.
- Die stärkste Stufe eines Lernfelds (für die Farbe) wird im Code berechnet, nicht gespeichert.

## `data/gemeinsam.json`: für alle Berufe

```json
{
  "standardberufsbildposition": {
    "titel": "Umweltschutz und Nachhaltigkeit",
    "gilt_ab": "2021-08-01",
    "lernziele": ["..."],
    "quelle": { "titel": "...", "url": "https://..." }
  },
  "allgemeinbildung": [
    { "fach": "Politik und Gesellschaft", "bezuege": [], "ideen": [] }
  ]
}
```
