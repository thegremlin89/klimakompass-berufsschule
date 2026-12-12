# Nachhaltig unterrichten

BNE in den Lernfeldern der Berufsschule.

Wo greift der Lehrplan meines Ausbildungsberufs nachhaltige Entwicklung auf, und wie lässt sich das im Unterricht für BNE nutzen? Die Seite zeigt es pro Beruf, Lernfeld für Lernfeld, in der Reihenfolge der Ausbildung.

Für Lehrkräfte an bayerischen Berufsschulen. Ein Projekt von Simon Dümig.

**Website:** https://thegremlin89.github.io/klimakompass-berufsschule/

## Was die Seite kann

- **Berufsauswahl** mit Suche und Filter nach Berufsfeld.
- **Verlauf** pro Beruf: Jahrgangsstufen nebeneinander, darin die Lernfelder nach Unterrichtsfach. Farbe und Wort zeigen den stärksten BNE-Bezug (explizit, direkt, indirekt, kein Bezug, ausstehend). Dazu Einleitung, übergreifende Bezüge, Stundentafel (Teilzeit und Block) und die Bezüge, die für alle Berufe gelten.
- **Lernfeld**: Kompetenz, alle Bezüge mit Fundstelle, Unterrichtsideen mit Verweisen auf frühere Lernfelder, SDGs.
- **Stundenabläufe**: einzelne Unterrichtsideen ausgearbeitet mit Leitfrage, Zielen, Erfolgskriterien, Ablauf, Zwischencheck, Fehlvorstellung, Aufgabenidee und Gestaltungskompetenz nach de Haan (`assets/js/impuls.js`), als PDF zum Herunterladen (`unterrichtsideen/`, erzeugt mit `node tools/ideen-pdf.cjs`).
- **Grundlagen** (`#/grundlagen`): Gestaltungskompetenz, guter Unterricht, Beutelsbacher Konsens, Sprechen ohne Angst, Fehlvorstellungen, Quellen.
- **Nachhaltige Entwicklung im Lehrplan als PDF** pro Beruf (`berichte/`, erzeugt mit `node tools/bericht.cjs`).
- **Musterprompt** zum Weiterentwickeln einer Unterrichtsidee mit einem KI-Sprachmodell, bei jeder Idee.
- **Änderungen** (`data/aenderungen.json`) mit Version im Fuß der Seite.
- **Merkliste** für Unterrichtsideen, gesammelt druckbar (je Idee ein A4-Blatt), gespeichert nur im eigenen Browser.
- **Jahresplanung** pro Jahrgangsstufe: Zeiträume, Unterrichtsideen und Notizen, gespeichert nur im eigenen Browser, Druck auf A4 quer.
- **Übersicht drucken** (A4) für jeden Beruf.

## Aufbau

```
index.html            Startseite und alle Ansichten (Navigation über den Hash, zum Beispiel #/beruf/<id>/lf/5)
impressum.html        Impressum (Platzhalter ausfüllen)
datenschutz.html      Datenschutzerklärung (Platzhalter ausfüllen)
assets/css/style.css  Gestaltung, Druckansichten, hell und dunkel
assets/js/            JavaScript-Module, eines pro Ansicht
assets/fonts/         Schrift Atkinson Hyperlegible Next (lokal, SIL Open Font License)
data/berufe.json      Verzeichnis aller Berufe und Berufsfelder
data/berufe/          eine JSON-Datei pro Beruf
data/berufsfelder/    gemeinsame Jahrgangsstufe 10 eines Berufsfelds (sobald vorhanden)
data/gemeinsam.json   Bezüge, die für alle Berufe gelten
tools/pruefen.mjs     prüft alle JSON-Dateien
docs/                 Ziel, Datenmodell, offene Punkte
quellen/              Lehrpläne als PDF und Textauszug (wird nicht veröffentlicht)
referenz/             Klimakompass Gymnasium als Vorlage (wird nicht veröffentlicht)
_config.yml           sagt GitHub Pages, welche Ordner nicht veröffentlicht werden
```

Keine externen Dienste, keine Cookies, kein Build-Schritt. Die Seite besteht nur aus HTML, CSS, JavaScript und JSON.

## Einen Beruf ergänzen

Für einen neuen Beruf ändert sich nie der Code, nur die Daten.

1. **Plan ablegen:** Lehrplanrichtlinie (und wenn vorhanden Ausbildungsordnung) als PDF in `quellen/` legen. Benennung siehe `quellen/README.md`. Mit Claude Code geht der Rest so: „Arbeite den Beruf aus `quellen/<datei>.pdf` ein.“ Die Schritte 2 bis 5 erledigt Claude dann nach `CLAUDE.md`.
2. **Datei anlegen:** `data/berufe/<id>.json`, zum Beispiel `data/berufe/mechatroniker.json`. Am einfachsten eine bestehende Datei kopieren und anpassen. Alle Felder stehen in `docs/DATENMODELL.md`. Alle Lernfelder erfassen, auch die ohne BNE-Bezug.
3. **Eintrag im Verzeichnis:** in `data/berufe.json` unter `berufe` ergänzen:
   ```json
   { "id": "mechatroniker", "name": "Mechatroniker/-in", "berufsfeld": "metalltechnik",
     "datei": "berufe/mechatroniker.json", "status": "in-arbeit", "hinweis": "" }
   ```
   Gibt es das Berufsfeld noch nicht, auch unter `berufsfelder` eintragen. Die `id` wird Teil der Adresse, also nur Kleinbuchstaben, Ziffern und Bindestriche.
4. **Prüfen:** im Hauptordner
   ```bash
   node tools/pruefen.mjs
   ```
   Fehler beheben, Hinweise ansehen.
5. **Ansehen:** im Hauptordner
   ```bash
   python3 -m http.server 8000
   ```
   und http://localhost:8000 öffnen. (Die Datei direkt im Browser zu öffnen geht nicht, weil der Browser dann das Laden der Daten blockiert.)
6. **Veröffentlichen:** committen und auf `main` pushen bzw. den Pull Request übernehmen. GitHub Pages aktualisiert sich nach etwa einer Minute.

Unsicherheiten kommen in `docs/OFFEN.md` und in das Feld `hinweis` des jeweiligen Eintrags. Die Oberfläche zeigt sie als „Noch zu prüfen“.

### Gemeinsame Jahrgangsstufe 10

Gilt die Jgst. 10 für ein ganzes Berufsfeld (zum Beispiel alle Elektroberufe), kommt sie einmal nach `data/berufsfelder/<feld>-jgst10.json` und wird in `data/berufe.json` beim Berufsfeld als `"grundstufe"` eingetragen. Dann erscheint sie automatisch bei jedem Beruf des Felds. Einzelheiten in `docs/DATENMODELL.md`.

## GitHub Pages

Settings, Pages, unter „Build and deployment“ bei Source „Deploy from a branch“ wählen, Branch `main`, Ordner `/ (root)`, Save. Was nicht veröffentlicht werden soll, steht in `_config.yml`.
