# Klimakompass Berufsschule

Wo steckt Klimabildung im Lehrplan meines Ausbildungsberufs, und wie greife ich sie im Unterricht auf? Der Klimakompass zeigt es pro Beruf, Lernfeld für Lernfeld, in der Reihenfolge der Ausbildung.

Für Lehrkräfte an bayerischen Berufsschulen. Ein Projekt von Simon Dümig (Berufsschule 1 Aschaffenburg).

**Website:** https://thegremlin89.github.io/klimakompass-berufsschule/ (sobald GitHub Pages aktiviert ist)

## Stand

Im Aufbau. Erster Beruf: Elektroniker/-in für Betriebstechnik (Daten für Jgst. 11 bis 13 erfasst, Website folgt).

## Aufbau

```
index.html          Startseite und Ansichten
assets/             CSS, JavaScript, Schrift (lokal, keine externen Dienste)
data/berufe.json    Verzeichnis aller erfassten Berufe
data/berufe/        eine JSON-Datei pro Beruf
data/gemeinsam.json Bezüge, die für alle Berufe gelten
docs/               Ziel und Datenmodell
docs/OFFEN.md       offene Fragen und ungeprüfte Stellen
tools/              Prüfskript für die Daten (folgt)
quellen/            Lehrpläne als PDF und Textauszug
referenz/           Klimakompass Gymnasium als Vorlage (nicht Teil der Website)
```

## Einen Beruf ergänzen

1. Rahmenlehrplan als PDF in `quellen/` legen.
2. Claude Code bitten: "Arbeite den Beruf aus `quellen/<datei>.pdf` ein."
3. Ergebnis mit `python3 -m http.server 8000` lokal unter http://localhost:8000 ansehen.
4. Committen und pushen, GitHub Pages aktualisiert sich nach etwa einer Minute.

Die Einzelheiten stehen in `CLAUDE.md` und `docs/DATENMODELL.md`.

## GitHub Pages einschalten

Settings, Pages, unter "Build and deployment" bei Source "Deploy from a branch" wählen, Branch `main`, Ordner `/ (root)`, Save.
