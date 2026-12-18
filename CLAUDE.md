# Nachhaltig unterrichten (BNE in den Lernfeldern der Berufsschule)

Arbeitsanweisungen für Claude Code in diesem Repository. Das Gesamtziel steht in `docs/ZIEL.md`, das Datenformat in `docs/DATENMODELL.md`.

## Worum es geht

Ein Nachschlagewerk für Lehrkräfte an bayerischen Berufsschulen: Wo steckt Bildung für nachhaltige Entwicklung (BNE, ökologisch, sozial und ökonomisch, zugeordnet zu den 17 SDGs) im Lehrplan eines Ausbildungsberufs, in welcher Reihenfolge kommen sie im Ausbildungsverlauf vor, und wie lässt sich das im Unterricht aufgreifen?

Herausgeber und Ansprechpartner: Simon Dümig, StR an der Berufsschule 1 Aschaffenburg, Juryvorsitz Klimaschule Bayern. Er liefert nach und nach Rahmenlehrpläne und Ausbildungsordnungen, Claude Code arbeitet sie als neuen Beruf ein. Ziel sind langfristig alle rund 275 Ausbildungsberufe (in Wellen, nicht auf einmal).

Vorbild ist der "Klimakompass Gymnasium Bayern" (ein Claude Artefakt von Simon). Sein kompletter Code liegt in `referenz/gymnasium/`, Hinweise zur Übernahme in `referenz/README.md`. Design und Bedienlogik dort abschauen, den Ordner aber nie verlinken oder ausliefern.

## Stand

- Erster Beruf erfasst: `data/berufe/elektroniker-betriebstechnik.json` (Jgst. 11 bis 13 aus der bayerischen LPR 2018). Die Jgst. 10 ist bei allen Elektroberufen gleich und steht als eigener Lehrplan in `data/berufsfelder/elektrotechnik-jgst10.json` (Grundstufe, siehe `docs/DATENMODELL.md`). Elektroniker/-in, Fachrichtung Energie- und Gebäudetechnik (Handwerk) in `data/berufe/elektroniker-energie-gebaeudetechnik.json`, erzeugt mit `tools/neu/elektroniker-energie-gebaeudetechnik.py` aus der LPR Februar 2022 (Jgst. 10 bis 13, eigene Jgst. 10, deshalb `"grundstufe": null`). Dieselbe LPR enthält die Fachrichtung Automatisierungs- und Systemtechnik, erfasst in `data/berufe/elektroniker-automatisierung-systemtechnik.json` (dasselbe Skript erzeugt beide Dateien, LF 1 bis 8 gemeinsam). KMK-Rahmenlehrplan 2020 und Ausbildungsordnung 2021 liegen dazu in `quellen/`. Mechatroniker/-in in `data/berufe/mechatroniker.json`, erzeugt mit `tools/neu/mechatroniker.py` aus der LPR Oktober 2018 (Jgst. 10 bis 13, eigene Jgst. 10, ohne fpL). Berufsgrundschuljahr Holztechnik (Tischler/-in, Berufsfeld Holztechnik) in `data/berufe/bgj-holztechnik.json`, erzeugt mit `tools/neu/bgj-holztechnik.py` aus dem Lehrplan BGJ Bau-Holz vom Juli 2026 (nur Jgst. 10 in Vollzeit, Stundentafel mit `vollzeit` statt Teilzeit und Block). Tischler/-in in `data/berufe/tischler.json`, erzeugt mit `tools/neu/tischler.py` aus der LPR Juni 2015 (Jgst. 11 und 12). Seine Jgst. 10 ist das BGJ Holztechnik als Grundstufe `data/berufsfelder/holztechnik-jgst10.json`, die `tools/neu/bgj-holztechnik.py` mit erzeugt.
- Erstes allgemeinbildendes Fach: Politik und Gesellschaft (Lehrplan Januar 2021, Jgst. 10 bis 12) in `data/faecher/politik-und-gesellschaft.json`, verlinkt über `data/gemeinsam.json` (Startseite, „Für alle Berufe“), eigene Seite `#/fach/politik-und-gesellschaft`. Zweites Fach: Deutsch (Lehrplan Juli 2016, Aktualisierung Juni 2020) in `data/faecher/deutsch.json`, erzeugt mit `tools/neu/deutsch.py` (Regellehrplan je Kompetenzbereich und Jahrgangsstufe als Modul, Wahlpflichtmodule je Niveaustufe, ohne Stunden). Drittes Fach: Ethik (Lehrplan Mai 2021, Jgst. 10 bis 12) in `data/faecher/ethik.json`, erzeugt mit `tools/neu/ethik.py` (je Jahrgangsstufe ein Pflichtmodul und zwei Wahlmodule, ohne Stunden je Modul). Viertes und fünftes Fach: Katholische Religionslehre (Lehrplan Oktober 2013, je Jahrgangsstufe 10, 11 und 12/13 fünf Lernbereiche) in `data/faecher/katholische-religionslehre.json`, erzeugt mit `tools/neu/katholische-religionslehre.py`, und Sport (Lehrplan Juli 2019, jahrgangsunabhängig, die sieben Sportlichen Handlungsfelder als Wahlmodule) in `data/faecher/sport.json`, erzeugt mit `tools/neu/sport.py`. Sechstes Fach: Evangelische Religionslehre (Lehrplan Oktober 2013, fünf Themenstränge mit je einem Lernbereich in Jgst. 10, 11 und 12/13) in `data/faecher/evangelische-religionslehre.json`, erzeugt mit `tools/neu/evangelische-religionslehre.py`. Berufsvorbereitung (Lehrplan April 2021 für BVJ, BIK/V, BIK und DK-BS, fünf Lernbereiche mit Basis- und Wahlmodulen, ohne Reihenfolge und Stunden) in `data/faecher/berufsvorbereitung.json`, erzeugt mit `tools/neu/berufsvorbereitung.py`, im Datenmodell der Fächer mit `stufe_bezeichnung` „Klassenformen“; in `gemeinsam.json` mit `"gruppe": "berufsvorbereitung"`, deshalb auf der Startseite in einem eigenen Abschnitt.
- Quellen sind verlinkt: LPR und Fachlehrpläne direkt als PDF beim ISB, Rahmenlehrpläne im Downloadbereich der KMK, Ausbildungsordnungen auf gesetze-im-internet.de. Weitere Quellen darf Claude selbst suchen, muss Simon aber vor der Verwendung fragen.
- Quellen mit Textauszug liegen in `quellen/`. Für Fundstellen immer die `.txt` nutzen, die PDF nur für Scans (Anhang).
- Offene Punkte für Simon: `docs/OFFEN.md`. Neue Unsicherheiten dort ergänzen.
- Name seit 12.12.2026: **Nachhaltig unterrichten**, Untertitel „BNE in den Lernfeldern der Berufsschule“ (vorher BNE-Kompass Berufsschule, davor Klimakompass). Der Name soll später auch für andere Schularten passen, dann ändert sich nur der Untertitel. Logo ist eine grüne Erdkugel mit Europa in der Mitte, wie von Hand gezeichnet (eigener Entwurf, Küstenlinien aus Natural Earth, erzeugt mit `tools/erde.py`), als SVG (`assets/img/erde.svg`, auch Favicon), nie ein Emoji. Repository und Adresse heißen vorerst weiter `klimakompass-berufsschule`.
- Ausgearbeitete Unterrichtsideen (Stundenablauf nach Vorbild Gymnasium): seit 12.12.2026 alle Ideen ausgearbeitet (Elektroniker/-in für Betriebstechnik mit Jgst. 10 sowie Politik und Gesellschaft), je Idee eine PDF in `unterrichtsideen/`. Neue Berufe erhalten ihre Ideen gleich ausgearbeitet. Darstellung in `assets/js/impuls.js`, Grundlagenseite `#/grundlagen` (`assets/js/ansicht-grundlagen.js`, wie die Ideen aufgebaut sind und worauf sie beruhen). Stand und nächste Schritte in `docs/AUSBAU.md`.
- Seite **„Was ist BNE?“** `#/bne` (`assets/js/ansicht-bne.js`, seit 18.12.2026, Anregung aus dem Kollegium): Begriff, drei Dimensionen als interaktiver Wedding Cake, Gestaltungskompetenz als interaktive Grafik mit Ideen je Teilkompetenz (gesammelt in `assets/js/ideen-alle.js`), Fuß‑ und Handabdruck. Beide Grafiken sind eigene Entwürfe. Alte Links `#/grundlagen/gestaltungskompetenz` und `#/grundlagen/handabdruck` leiten dorthin um.
- Erste Ausbaustufe der Website steht (`index.html`, `assets/`, `impressum.html`, `datenschutz.html`), siehe `README.md`. Ziel und spätere Ausbaustufen: `docs/ZIEL.md`.
- **Version und Änderungen:** Vor jedem Push auf `main` in `data/aenderungen.json` das Feld `version` auf Datum und Uhrzeit (Europe/Berlin, Format `2026-12-12T14:30`) setzen und neue Funktionen oder Inhalte als Eintrag mit dieser Version ergänzen (Eintrag mit `"version": "offen"` sammelt bis dahin, er wird nicht angezeigt). Reine Designänderungen kommen nicht ins Protokoll.
- `_config.yml` hält `referenz/`, `quellen/`, `docs/`, `tools/` und die Markdown-Dateien aus GitHub Pages heraus. Neue Arbeitsordner dort ergänzen.

## Technische Regeln

- Reine statische Seite für **GitHub Pages**: HTML, CSS, JavaScript, JSON. Kein Server, kein PHP, keine Datenbank.
- **Kein Build-Schritt**, kein Framework, keine npm-Abhängigkeiten. Vanilla JavaScript als ES-Module ist erlaubt.
- **Nur relative Pfade** (`data/berufe.json`, nie `/data/...`), weil die Seite unter `https://thegremlin89.github.io/klimakompass-berufsschule/` liegt.
- **Keine externen Quellen zur Laufzeit**: keine Google Fonts, keine CDNs, kein Tracking. Die Schrift Atkinson Hyperlegible Next liegt als `woff2` in `assets/fonts/` (Datenschutz, DSGVO).
- Daten werden per `fetch` aus `data/` geladen. Ein neuer Beruf darf **nur** eine neue JSON-Datei und einen Eintrag in `data/berufe.json` erfordern, nie eine Änderung an HTML oder JavaScript.
- Navigation über den URL-Hash (`#/beruf/elektroniker-betriebstechnik/lf/5`), damit Links teilbar sind und der Zurück-Button funktioniert.
- Lokal testen mit `python3 -m http.server 8000` im Repo-Hauptordner (direktes Öffnen der Datei blockiert `fetch`).
- Barrierearm: echte Überschriften, Tastaturbedienung, Kontrast, Farbe nie als einzige Information (immer auch Text oder Symbol).
- Druckansicht für Jahresplanung und Übersicht pro Beruf (A4).
- Hell und dunkel über `light-dark()` wie im Vorbild.

## Design (aus dem Gymnasium-Vorbild übernommen)

- Klimastreifen nach Ed Hawkins als Leitidee und als schmaler Streifen oben.
- Farben für die Art des Lehrplanbezugs als Grünstufen mit gleichmäßigem Helligkeitsabstand (Simon, eigener Kompass, keine Angleichung an das Gymnasium): hell **explizit** `#14663a`, **direkt** `#66bd7a`, **indirekt** `#bfd46b` (Gelbgrün, damit es sich im Farbton von direkt abhebt); dunkel umgekehrt, der stärkste Bezug am hellsten (`#74dc9a`, `#49b06c`, `#5c7024`). Die Klimastreifen oben bleiben rot und blau.
- Weißer Grund, Schrift Blau-Schwarz `#14202b`, gedämpft `#5b6873`, Linien `#dde3e8`.
- Atkinson Hyperlegible Next (gut lesbar, variable Schrift), 300 für Titel, 400 bis 700 für Text. Simon hat die Schrift freigegeben („gut lesbar“), sie ersetzt Hanken Grotesk aus dem Vorbild.
- Ruhig, eine Sache pro Ansicht, große Klickflächen, mobil benutzbar.
- Der Kopf (Klimastreifen, Marke, Menü) bleibt beim Scrollen stehen (Simon, 18.12.2026), außer bei sehr niedrigen Fenstern. Die Kontextleiste (Beruf, Verlauf, Jahresplanung) steht nur auf breiten Bildschirmen mit, auf dem Handy scrollt sie weg (Platz, Simon). Die Höhen stehen in `--kopf-h` und `--kontext-h` für `scroll-padding-top`.
- Intuitiv: Überschriften müssen sich klar vom Fließtext abheben (Größe, Gewicht, Farbe `--ink` gegen `--text`), auch im Dunkelmodus. Was man ansehen kann, kann man auch drucken (Druckknopf, sauberes A4).

## Inhaltliche Regeln (wichtig)

- **Nur gelieferte Quellen.** Inhalte kommen ausschließlich aus den Plänen, die Simon hochgeladen hat (`quellen/`). Von Simon zusätzlich freigegeben: Bayerische Verfassung und BayEUG (Wortlaut von gesetze-bayern.de in `quellen/rechtsgrundlagen-bayern.txt`) sowie der SDG-Wedding-Cake (Stockholm Resilience Centre, Rockström und Sukhdev 2016) für die Zuordnung der SDGs zu den Dimensionen (in `assets/js/hilfen.js`, `DIMENSIONEN`). Für ausgearbeitete Unterrichtsideen und die Grundlagenseite außerdem freigegeben (12.12.2026): eigenes Fachwissen über den Lehrplan hinaus, Gestaltungskompetenz nach de Haan (BNE-Box LMU), Beutelsbacher Konsens, Forschung zur Unterrichtsqualität und zur Klimaangst (Quellen auf der Grundlagenseite). Zahlen wie Preise oder CO₂-Faktoren dort nur als Beispielwerte, die die Lehrkraft prüft. Die Lehrplanbezüge selbst bleiben streng an den Plan gebunden. Unterrichtsideen der BNE-Box (LMU) dürfen als Anregung dienen (Simon, 18.12.2026): nur als eigene, abgeänderte Fassung für die Berufsschule, ohne übernommenen Wortlaut und ohne fremde Arbeitsblätter, mit Feld `anregung` (keine freie Lizenz, nur © und Zitationsvorschlag). Andere Quellen (andere Lehrpläne, BIBB, KMK, Internet, eigenes Wissen über Plantexte) nur nach Rückfrage bei Simon.
- **Nichts erfinden.** Jeder Bezug muss sich auf eine Stelle im gelieferten Plan zurückführen lassen (Lernfeld, Seite oder Wortlaut). Fehlt etwas im Plan, wird es nicht hineingedeutet.
- Gesucht wird **Bildung für nachhaltige Entwicklung in allen drei Dimensionen**, nicht nur Umwelt und Klima: ökologisch (Klima, Umwelt, Ressourcen), sozial (Gesundheit und Arbeitsschutz, Bildung, Gleichberechtigung, Teilhabe, Frieden, Menschenrechte), ökonomisch (menschenwürdige Arbeit, Innovation, nachhaltiger Konsum und Produktion, Ungleichheit).
- Einstufung jedes Bezugs:
  - **explizit**: Der Plan nennt Nachhaltigkeit, Klima- oder Umweltschutz, Energieeffizienz, Ressourcenschonung oder ökologische, soziale oder ökonomische Verantwortung wörtlich.
  - **direkt**: Der Inhalt ist eindeutig ein Thema nachhaltiger Entwicklung, auch ohne das Wort (zum Beispiel Photovoltaik, Lastmanagement, Entsorgung, Arbeitsschutz, soziale Sicherung, Mitbestimmung, Menschenrechte, Migration).
  - **indirekt**: Ein Anknüpfungspunkt, an dem die Lehrkraft BNE sinnvoll einbauen kann.
- **Jeder Bezug erhält `sdg`** (ein oder mehrere SDGs). Daraus ergibt sich die Dimension für den Filter automatisch.
- Zitate aus dem Plan kurz halten und als Zitat kennzeichnen, sonst sinngemäß wiedergeben.
- **Chronologie**: Lernfelder in der Reihenfolge des Rahmenlehrplans, gruppiert nach Ausbildungsjahr bzw. Jahrgangsstufe (in Bayern meist 10 bis 12 oder 13). Unterrichtsideen bauen aufeinander auf und verweisen auf frühere Lernfelder.
- Die Standardberufsbildposition **"Umweltschutz und Nachhaltigkeit"** (in allen seit August 2021 neu geordneten oder modernisierten Ausbildungsordnungen) und die allgemeinbildenden Fächer (Deutsch, Politik und Gesellschaft, Katholische bzw. Evangelische Religionslehre oder Ethik, Sport) stehen einmal in `data/gemeinsam.json`. Auf der Startseite unter „Für alle Berufe“ erscheinen die allgemeinbildenden Fächer als Karten (wie die Berufe) und die Rechtsgrundlagen. Bildungsauftrag und Standardberufsbildposition bleiben in den Daten, werden aber seit Dezember 2026 auf Wunsch von Simon nicht angezeigt.
- SDGs nur zuordnen, wenn sie wirklich passen. Lieber ein treffendes SDG als viele.
- Bei Unsicherheit im Feld `hinweis` vermerken und Simon fragen, statt zu raten.

## Sprache und Stil

- Alle Texte auf Deutsch, sachlich und fachsprachlich für Lehrkräfte. Die Seite ist ein seriöses Nachschlagewerk.
- Oberfläche ohne direkte Anrede (weder du noch Sie), unpersönlich formulieren („Einzelne Ideen lassen sich bei der Idee drucken“). Ausnahmen in der Sie-Form: Datenschutzerklärung und der Einleitungssatz der Startseite (Wunsch von Simon, 12.12.2026).
- **Titel von Unterrichtsideen und Bezügen** als sachliche Fachbegriffe oder Nominalgruppen („Leerlaufabschaltung in einer Steuerung“, „Blindleistungskompensation bewerten“). Keine Wortspiele, keine Umgangssprache, keine Fragen, keine Werbesprache („Die Anlage schläft mit“, „Lastspitzen kappen“, „Blindleistung kostet“ sind Beispiele, wie es nicht sein soll).
- Keine unbelegten Wertungen oder Superlative („die wichtigste Technik“, „einer der größten Hebel“). Was nicht im Plan steht, vorsichtig und überprüfbar formulieren.
- Keine Umgangssprache, auch nicht in Beschreibungen und Hinweisen: „berechnet“ statt „rechnet aus“, „erhält“ statt „bekommt“, „stellt dar“ statt „macht sichtbar“, „elektrische Energie“ statt „Strom“, wo es fachlich genauer ist.
- Berufsbezeichnungen in der amtlichen Form (Elektronikerinnen und Elektroniker für Betriebstechnik), keine Kurzformen wie „Betriebselektroniker“.
- **Keine Gedankenstriche** (– oder —) und keine Bindestriche als Stilmittel. Stattdessen Komma, Klammer oder neuer Satz. Bindestriche nur, wo grammatisch nötig (E-Mail, Kfz-Mechatroniker, Elektroniker/-in).
- Kurze Sätze, keine Werbesprache.

## Arbeitsablauf: neuer Beruf

1. Simon legt den Plan (PDF) in `quellen/` ab oder hängt ihn im Chat an. Mit `pdftotext -layout` einen Textauszug daneben legen. Benennung siehe `quellen/README.md`.
2. Lernfelder mit Fach, Jahrgangsstufe, Zeitrichtwert und fpL vollständig erfassen, auch solche ohne BNE-Bezug. Aufgeteilte Lernfelder als zwei Einträge mit `teil`. Stundentafel und berufsbezogene Vorbemerkungen (`uebergreifend`) nicht vergessen.
3. Bezüge in allen drei Dimensionen suchen und einstufen, Fundstelle und SDGs notieren.
4. Zu jedem Bezug mindestens eine Unterrichtsidee (Feld `zu` mit dem Thema des Bezugs), aufbauend. Eine Idee darf zu mehreren Bezügen passen. Jede Idee muss sich als eigenes Blatt drucken lassen und im Unterricht direkt nutzbar sein (optionale Felder `ziele`, `ablauf`, `material`, siehe Datenmodell). Leitfragen sprechen die Lernenden als Gestaltende an. Wo es Sinn ergibt, endet die Idee mit einem Schritt, der über den Unterricht hinaus wirkt (Feld `wirkung`, Handabdruck): echter Adressat, offenes Ergebnis, Beispiele aus dem Betrieb nur freiwillig und ohne erhobenen Zeigefinger.
5. Datei `data/berufe/<id>.json` nach `docs/DATENMODELL.md` anlegen, Eintrag in `data/berufe.json` ergänzen.
6. `node tools/pruefen.mjs` ausführen (Fehler beheben, Hinweise ansehen), lokal ansehen. Danach `node tools/bericht.cjs` ausführen: erzeugt die PDF „Nachhaltige Entwicklung im Lehrplan“ in `berichte/` (Eintrag `bericht` in `data/berufe.json`). Auch nach jeder späteren Datenänderung neu erzeugen. Gibt es ausgearbeitete Ideen (mit Leitfrage und Ablauf), außerdem `node tools/ideen-pdf.cjs`: erzeugt je Idee eine PDF zum Herunterladen in `unterrichtsideen/` (Dateiname aus dem Titel).
7. Commit: `Beruf: <Name> ergänzt`. Kurze Zusammenfassung an Simon, welche Stellen unsicher sind.
