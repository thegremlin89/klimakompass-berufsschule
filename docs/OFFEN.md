# Offene Punkte

Fragen und Unsicherheiten, die Simon klären muss. Erledigtes mit Datum abhaken.

## Website

- [ ] **Impressum und Datenschutz:** Platzhalter (gelb markiert) in `impressum.html` und `datenschutz.html` ausfüllen. Den Datenschutztext vor der Veröffentlichung prüfen, besonders den Absatz zur Datenübermittlung in die USA durch GitHub.
- [ ] **Schrift:** Statt Hanken Grotesk ist jetzt Atkinson Hyperlegible Next eingebaut (für gute Lesbarkeit entwickelt, SIL Open Font License). Die Null hat in dieser Schrift einen Schrägstrich, damit sie sich vom O unterscheidet („LF 1Ø“). Passt das, oder lieber eine andere Schrift?
- [ ] **Veröffentlichung:** `_config.yml` schließt `referenz/`, `quellen/`, `docs/`, `tools/`, `README.md` und `CLAUDE.md` von GitHub Pages aus. Nach dem ersten Veröffentlichen prüfen, dass zum Beispiel `.../klimakompass-berufsschule/referenz/gymnasium/` nicht erreichbar ist.

## Quellen außerhalb der hochgeladenen Pläne (Entscheidung nötig)

Regel seit 2026-12-10: Es wird nur mit den hochgeladenen Plänen gearbeitet, andere Quellen nur nach Rückfrage. Diese Inhalte stammen bereits jetzt nicht aus `quellen/`:

- [ ] **Titel von LF 1 bis 4** (Jgst. 10): aus dem KMK-Rahmenlehrplan, aus dem Gedächtnis übernommen. Sie stehen nicht in der LPR. Vorschlag: bis zum Lehrplan der Jgst. 10 nur „Lernfeld 1, Titel folgt“ anzeigen, oder die Titel so lassen (sie sind als „noch zu prüfen“ markiert).
- [ ] **Lernziele der Standardberufsbildposition** in `data/gemeinsam.json`: aus dem Gedächtnis, nicht aus einer hochgeladenen Quelle. Die AO im Anhang der LPR (Fassung 2018) enthält die Position noch nicht. Vorschlag: ausblenden, bis die BIBB-Empfehlung oder eine neue AO hochgeladen ist.
- [ ] **SDG-Namen** (Ziele für nachhaltige Entwicklung) sind die offiziellen deutschen Kurztitel, allgemein bekannt, keine Lehrplaninhalte. Bleiben, wenn nichts dagegen spricht.

## Elektroniker/-in für Betriebstechnik

- [ ] **Jahrgangsstufe 10 fehlt.** Die LPR gilt nur für Jgst. 11 bis 13. LF 1 bis 4 stehen mit Titeln nach KMK-Rahmenlehrplan als „ausstehend“ im JSON. Der Lehrplan der Jgst. 10 gilt für alle Elektroberufe gleich und kommt als eigene Datei `data/berufsfelder/elektrotechnik-jgst10.json` (siehe `docs/DATENMODELL.md`, Abschnitt Grundstufe). Sobald sie da ist und in `berufe.json` beim Berufsfeld eingetragen ist, ersetzt sie die ausstehenden Lernfelder bei allen Elektroberufen.
- [x] **Kernqualifikation Umweltschutz** (2026-12-10): Im Scan der AO (Anhang der LPR, PDF S. 31) bestätigt, § 11 Abs. 1 Nr. 4 „Umweltschutz“ gilt auch für den Betriebstechniker. Fundstelle im JSON auf „AO § 3 Abs. 2 Nr. 1 b in Verbindung mit § 11 Abs. 1 Nr. 4“ präzisiert, Prüfhinweis entfernt. Ebenso bestätigt: das Zitat „Bei der Vermittlung ist der Nachhaltigkeitsaspekt zu berücksichtigen.“ steht wörtlich in § 3 Abs. 2 (PDF S. 29).
- [ ] **Links zu den Quellen:** genaue URLs der LPR beim ISB, des KMK-Rahmenlehrplans und der Ausbildungsordnung beim BIBB fehlen noch (Felder `url` leer bzw. nur ISB-Startseite).
- [ ] **Einstufungen prüfen:** LF 11 (Umrichter, Datenanalyse) als „direkt“ eingestuft, obwohl die Zielformulierung keinen Umweltbezug nennt. LF 6 Reparatur und LF 13 Instandhaltung als „indirekt“.
- [ ] **Unterrichtsideen** sind Vorschläge von Claude, nicht aus dem Lehrplan. Aus der Praxis an der BS1 ergänzen oder ersetzen.
- [x] **Sprachstil** (2026-12-10): Titel der Unterrichtsideen und Bezüge sachlich umformuliert (zum Beispiel „Die Anlage schläft mit“ zu „Leerlaufabschaltung in einer Steuerung“), unbelegte Superlative entfernt, Einleitung mit amtlicher Berufsbezeichnung. Regeln dazu in `CLAUDE.md`, Abschnitt Sprache und Stil.

### Stichprobe gegen die LPR (2026-12-10)

Geprüft gegen `quellen/elektroniker-betriebstechnik_lpr-bayern-2018.txt` und den Scan der AO. **Ohne Abweichung:** Zeitrichtwerte und fpL aller elf Lernfeldeinträge, Zuordnung zu Fächern und Jahrgangsstufen (Übersicht S. 6), Seitenangaben aller Lernfelder, Stundentafel Teilzeit und Block (S. 4 und 5), die wörtlichen Zitate „Umweltverträglichkeit“ (LF 5), „Lastmanagement“, „Recycling und Entsorgung“ und „Dezentrale und intelligente Energieversorgungssysteme“, die sinngemäßen Bezüge zu LF 5, 6, 8, 9, 11 und 12 sowie die Vorbemerkungen (S. 7 und 8).

**Abweichungen, im JSON noch nicht geändert:**

- [ ] **LF 10 Teil 1 (Jgst. 11, S. 11) ist unvollständig erfasst.** Die Inhalte von Teil 1 nennen ebenfalls „Dezentrale und intelligente Energieversorgungssysteme“, „Kompensation“, „Messwert- und Datenerfassung, Verarbeitung und Auswertung“ und „Recycling und Entsorgung“. Im JSON stehen diese Bezüge nur bei Teil 2. Zielformulierung und Inhalte der beiden Teile sind laut LPR gleich (wie bei LF 9). Vorschlag: die Bezüge bei Teil 1 ebenfalls eintragen. Die Farbe ändert sich nicht (Teil 1 ist schon „explizit“).
- [ ] **LF 9 Teil 1 (Jgst. 11, S. 13):** Die Inhalte nennen auch „Lastmanagement“, im JSON steht es nur bei Teil 2. Umgekehrt steht „Licht- und Beleuchtungstechnik“ auch in Teil 2 (S. 17), im JSON nur bei Teil 1. Klären, ob bei aufgeteilten Lernfeldern alle Bezüge bei beiden Teilen stehen sollen oder bewusst aufgeteilt werden (dann im `hinweis` sagen, dass die Aufteilung eine Empfehlung ist).
- [ ] **Stundentafel Teilzeit:** Die Fußnote zu Jgst. 13 „12 Unterrichtstage in Jgst. 13“ (S. 4) fehlt in der `beschreibung`. Die Summenzeilen (13, 9, 9 bzw. 39) sind nicht erfasst, das ist so gewollt.
- [ ] **Stand der Ausbildungsordnung:** Im JSON steht „zuletzt geändert 2018 und 2021“. Der Scan im Anhang ist die Neufassung vom 28. Juni 2018 (gültig ab 1. August 2018). Eine Änderung 2021 lässt sich aus der Quelle nicht belegen.
- [ ] **Vorbemerkungen S. 8:** Der Plan nennt „ökonomische, ökologische und gesellschaftliche Aspekte“. Im JSON (`uebergreifend`, sinngemäß) steht nur „ökologische Aspekte“. Inhaltlich nicht falsch, aber verkürzt.
- [ ] **Reihenfolge der Unterrichtsideen:** Die Idee „Lastspitzen kappen“ (LF 9 Teil 2) verweist auf die PV-Anlage aus LF 10. Die steht aber erst in LF 10 Teil 2, der im Verlauf nach LF 9 Teil 2 kommt. Entweder die Reihenfolge der Lernfelder in Jgst. 12/13 tauschen (LF 10 vor LF 9, laut LPR ist die Reihenfolge nicht verbindlich) oder die Idee anpassen.

## Gemeinsam

- [ ] **Standardberufsbildposition „Umweltschutz und Nachhaltigkeit“:** Wortlaut der sechs Lernziele gegen die BIBB-Empfehlung prüfen (`geprueft: false`).
- [ ] **Allgemeinbildende Fächer:** Lehrpläne für Politik und Gesellschaft, Deutsch, Religionslehre, Ethik und Sport an der Berufsschule liefern.
