# Offene Punkte

Fragen und Unsicherheiten, die Simon klären muss. Erledigtes mit Datum abhaken.

## Als Nächstes (Todo)

- [ ] **BGJ Holztechnik** einarbeiten (Wunsch von Simon, 18.12.2026). Lehrplan beim ISB suchen.
- [ ] **Zimmerer/Zimmerin** einarbeiten (Wunsch von Simon, 18.12.2026). Lehrplan beim ISB suchen, Rahmenlehrplan und Ausbildungsordnung vor der Verwendung mit Simon abstimmen.
- [ ] **Berufsvorbereitung** (Lehrplan für die Berufsvorbereitung) einarbeiten (Wunsch von Simon, 18.12.2026).
- [ ] **Maler und Lackierer/Malerin und Lackiererin, Fachrichtungen Gestaltung und Instandhaltung** einarbeiten (Wunsch von Simon, 18.12.2026).
- [ ] **Bauten- und Objektbeschichter/Bauten- und Objektbeschichterin** einarbeiten (Wunsch von Simon, 18.12.2026).
- [ ] **Fahrzeuglackierer/Fahrzeuglackiererin** einarbeiten (Wunsch von Simon, 18.12.2026).

## Website

- [x] **Name (2026-12-12):** „Nachhaltig unterrichten“ mit Untertitel „BNE in den Lernfeldern der Berufsschule“, Erdkugel als SVG statt Emoji (seit 12.12. grün mit Europa und Afrika, wie von Hand gezeichnet, eigener Entwurf aus Natural-Earth-Küstenlinien mit `tools/erde.py`, angelehnt an, aber nicht kopiert von Teachers for Future). Geprüft per Websuche: „BNE-Kompass“, „Klimakompass“ und „Zukunftsatlas“ sind belegt, „for Future“ ist politisch besetzt. Vor dem eigenen Hosting noch DPMAregister und Domain prüfen. Repository-Name bleibt vorerst `klimakompass-berufsschule`.
- [ ] **Ausgearbeitete Unterrichtsimpulse:** Seit 12.12.2026 sind alle Ideen als Stundenablauf mit PDF ausgearbeitet (`docs/AUSBAU.md`). Offen: Rückmeldung von Simon, vor allem zu Zeitansätzen, Rechenbeispielen (Beispielwerte) und den rechtlichen Angaben in Politik und Gesellschaft (Jugendarbeitsschutz, Kündigung, Schutzformen im Asylrecht, Stand prüfen).
- [x] **Knöpfe bei aufgeklappter Idee (Wunsch von Simon, 2026-12-12, umgesetzt):** „Merken“, „Diese Idee drucken“ und „PDF herunterladen“ stehen bisher nur am Ende der aufgeklappten Idee. Bei ausgearbeiteten Ideen ist das weit unten. Die Knöpfe zusätzlich oben anzeigen (nach Titel und Lehrplanzeile, vor der Leitfrage), damit sie ohne Scrollen erreichbar sind.
- [x] **Reihenfolge im Lernfeld (Wunsch von Simon, 2026-12-12, umgesetzt):** Die Kompetenzbeschreibung des Lernfelds (bzw. Moduls in Politik und Gesellschaft) wieder vor den Unterrichtsideen anzeigen. Neue Reihenfolge: Angaben zum Lernfeld, Kompetenzbeschreibung, Unterrichtsideen, Bezüge im Lehrplan. FAQ-Antwort zum Aufbau eines Lernfelds anpassen.

- [ ] **Seite „Was ist BNE?“ und Energiescouts (2026-12-18, Anregung aus dem Kollegium, umgesetzt):** Bitte ansehen. Prüfen: (1) die kurzen Erläuterungen je Teilkompetenz in `assets/js/ansicht-bne.js` (`GK_KURZ`, eigene Formulierungen, nicht von der BNE-Box übernommen); (2) in der erweiterten LF‑1‑Idee den Beispielwert für den Fahrradgenerator (Dauerleistung 100 bis 150 W, also sieben bis zehn Stunden für 1 kWh); (3) ob es beim Sachaufwandsträger in Aschaffenburg ein Programm zur Beteiligung an Energieeinsparungen gibt (Fifty-Fifty), die Idee lässt das die Lehrkraft vorab klären. Die Energiescouts-Materialien der BNE-Box stehen nicht unter freier Lizenz, deshalb nur „angeregt durch“.

- [ ] **E-Mail-Adresse für Rückmeldungen:** bleibt vorerst Platzhalter. Sobald die Seite auf einer eigenen Homepage liegt, trägt Simon eine Adresse ein (Rückmeldelink und Impressum).
- [x] **Musterprompt (2026-12-12):** Simon hat ihn an LF 5 mit ChatGPT getestet („funktioniert wirklich super“). Jetzt bei allen Ideen, auch in Politik und Gesellschaft (dort ergänzt die Lehrkraft den Ausbildungsberuf).
- [x] **Changelog und Versionierung (2026-12-12 umgesetzt: `data/aenderungen.json`, Seite `#/aenderungen`, Version im Fuß):** Eine Versionsangabe mit Datum und Uhrzeit des Pushs auf `main` (zum Beispiel im Fuß der Seite) und ein Changelog. Im Changelog die wesentlichen Änderungen festhalten, vor allem neue Funktionen und neue Inhalte (Berufe, Fächer), weniger Designänderungen. Die Einträge sollen auch rückwirkend den bisherigen Stand abdecken (Start der Website, Politik und Gesellschaft, BNE-Erweiterung mit SDGs und Filter, Merkliste).
- [ ] **Ideen für mehr Nutzen (Vorschlagsliste vom 2026-12-11, Simon sieht sie noch durch):** ausgearbeitete Ideen mit Schülerarbeitsblatt und Differenzierung; Nachweis der Lehrplanverankerung als Bericht (Schulprogramm, Klimaschule Bayern); SDG-Abdeckung pro Beruf; Hinweis auf passende Module in Politik und Gesellschaft derselben Jahrgangsstufe; Planung und Merkliste teilen; Merkliste in die Jahresplanung übernehmen; Bezug zum Ausbildungsrahmenplan und zur Prüfung (braucht Quellen); Suche nach Thema über alle Berufe; Stand der Einarbeitung pro Beruf; Rückmeldung per E-Mail-Link.
- [ ] **Impressum und Datenschutz:** Platzhalter (gelb markiert) in `impressum.html` und `datenschutz.html` ausfüllen. Den Datenschutztext vor der Veröffentlichung prüfen, besonders den Absatz zur Datenübermittlung in die USA durch GitHub.
- [ ] **Schrift:** Statt Hanken Grotesk ist jetzt Atkinson Hyperlegible Next eingebaut (für gute Lesbarkeit entwickelt, SIL Open Font License). Die Null hat in dieser Schrift einen Schrägstrich, damit sie sich vom O unterscheidet („LF 1Ø“). Passt das, oder lieber eine andere Schrift?
- [ ] **Veröffentlichung:** `_config.yml` schließt `referenz/`, `quellen/`, `docs/`, `tools/`, `README.md` und `CLAUDE.md` von GitHub Pages aus. Nach dem ersten Veröffentlichen prüfen, dass zum Beispiel `.../klimakompass-berufsschule/referenz/gymnasium/` nicht erreichbar ist.

## Quellen außerhalb der hochgeladenen Pläne (Entscheidung nötig)

Regel seit 2026-12-10: Es wird nur mit den hochgeladenen Plänen gearbeitet, andere Quellen nur nach Rückfrage. Diese Inhalte stammen bereits jetzt nicht aus `quellen/`:

- [x] **Titel von LF 1 bis 4** (2026-12-11): erledigt, sie stammen jetzt aus dem hochgeladenen Lehrplan der Jgst. 10 (Titel identisch).
- [ ] **Lernziele der Standardberufsbildposition** in `data/gemeinsam.json`: aus dem Gedächtnis, nicht aus einer hochgeladenen Quelle. Die AO im Anhang der LPR (Fassung 2018) enthält die Position noch nicht. Vorschlag: ausblenden, bis die BIBB-Empfehlung oder eine neue AO hochgeladen ist.
- [ ] **SDG-Namen** (Ziele für nachhaltige Entwicklung) sind die offiziellen deutschen Kurztitel, allgemein bekannt, keine Lehrplaninhalte. Bleiben, wenn nichts dagegen spricht.

## Elektroniker/-in für Betriebstechnik

- [x] **Jahrgangsstufe 10** (2026-12-11): Lehrplan der Jgst. 10 (Berufsfeld Elektrotechnik, Juli 2003) als `data/berufsfelder/elektrotechnik-jgst10.json` erfasst und beim Berufsfeld eingetragen. Die ausstehenden LF 1 bis 4 sind aus der Berufsdatei entfernt.

## Jahrgangsstufe 10, Berufsfeld Elektrotechnik

- [ ] **Nummerierung LF 1 bis 4:** Der Plan nummeriert die Lernfelder der Jgst. 10 nicht. Die Nummern folgen der Reihenfolge der Übersicht (S. 5): System- und Gerätetechnik, Installations- und Energietechnik, Steuerungstechnik, IT-Systeme. Passt das zur Zählung an der Schule?
- [ ] **Alter des Plans:** Der Plan ist von 2003 (BGJ in kooperativer Form). Gilt er so noch, oder gibt es eine neuere Fassung? Das Fach heißt dort noch „Sozialkunde“, in der Stundentafel steht auf Wunsch von Simon der heutige Name „Politik und Gesellschaft“. Die Stundentafel wird deshalb getrennt angezeigt, nur für Blockunterricht (wie im Plan).
- [ ] **Einstufungen Jgst. 10:** LF 2 und LF 4 „explizit“ (ökologische Aspekte bzw. Umweltverträglichkeit bei der Auswahl, wörtlich). LF 1 und LF 3 nur „indirekt“: die Zielformulierungen nennen keinen Umweltbezug, LF 3 bewertet Steuerungstechniken nur „unter ökonomischen und sicherheitstechnischen Aspekten“.
- [ ] **Umsetzungshilfen (S. 13):** Im Inhaltsverzeichnis genannt, im hochgeladenen PDF nicht enthalten bzw. nicht ausgewertet. Falls vorhanden, bitte nachliefern.
- [ ] **Unterrichtsideen Jgst. 10** (sechs Stück) sind Vorschläge, nicht aus dem Lehrplan. Spätere Ideen in Jgst. 11 können darauf aufbauen (zum Beispiel Messung der Leistungsaufnahme aus LF 1).
- [x] **Kernqualifikation Umweltschutz** (2026-12-10): Im Scan der AO (Anhang der LPR, PDF S. 31) bestätigt, § 11 Abs. 1 Nr. 4 „Umweltschutz“ gilt auch für den Betriebstechniker. Fundstelle im JSON auf „AO § 3 Abs. 2 Nr. 1 b in Verbindung mit § 11 Abs. 1 Nr. 4“ präzisiert, Prüfhinweis entfernt. Ebenso bestätigt: das Zitat „Bei der Vermittlung ist der Nachhaltigkeitsaspekt zu berücksichtigen.“ steht wörtlich in § 3 Abs. 2 (PDF S. 29).
- [x] **Links zu den Quellen (18.12.2026):** LPR und Fachlehrpläne verweisen direkt auf die PDF beim ISB, Rahmenlehrpläne auf den Downloadbereich der KMK, Ausbildungsordnungen auf gesetze-im-internet.de (von Simon freigegeben). Abweichungen zur LPR stehen im Feld `stand`.
- [ ] **Abweichungen zwischen LPR und Originalquelle:** Einzelhandel/Verkäufer: KMK-Beschluss laut RLP 17.06.2004, laut LPR 18.06.2004. Küche: zwei getrennte Verordnungen vom 09.03.2022 (Fachkraft Küche BGBl. I S. 389, befristet bis 31.07.2029; Koch BGBl. I S. 398), die LPR nennt eine gemeinsame Verordnung vom 14.03.2022. Kaufmann im Gesundheitswesen: Die Verordnung von 2001 wurde durch Art. 2 der Verordnung vom 02.11.2026 geändert und erhält eine neue Überschrift; möglicherweise steht eine Neuordnung des Berufs an.
- [ ] **Einstufungen prüfen:** LF 11 (Umrichter, Datenanalyse) als „direkt“ eingestuft, obwohl die Zielformulierung keinen Umweltbezug nennt. LF 6 Reparatur und LF 13 Instandhaltung als „indirekt“.
- [ ] **Unterrichtsideen** sind Vorschläge von Claude, nicht aus dem Lehrplan. Aus der Praxis an der BS1 ergänzen oder ersetzen.
- [x] **Sprachstil** (2026-12-10): Titel der Unterrichtsideen und Bezüge sachlich umformuliert (zum Beispiel „Die Anlage schläft mit“ zu „Leerlaufabschaltung in einer Steuerung“), unbelegte Superlative entfernt, Einleitung mit amtlicher Berufsbezeichnung. Regeln dazu in `CLAUDE.md`, Abschnitt Sprache und Stil.

### Stichprobe gegen die LPR (2026-12-10)

Geprüft gegen `quellen/elektroniker-betriebstechnik_lpr-bayern-2018.txt` und den Scan der AO. **Ohne Abweichung:** Zeitrichtwerte und fpL aller elf Lernfeldeinträge, Zuordnung zu Fächern und Jahrgangsstufen (Übersicht S. 6), Seitenangaben aller Lernfelder, Stundentafel Teilzeit und Block (S. 4 und 5), die wörtlichen Zitate „Umweltverträglichkeit“ (LF 5), „Lastmanagement“, „Recycling und Entsorgung“ und „Dezentrale und intelligente Energieversorgungssysteme“, die sinngemäßen Bezüge zu LF 5, 6, 8, 9, 11 und 12 sowie die Vorbemerkungen (S. 7 und 8).

**Abweichungen, im JSON noch nicht geändert:**

- [x] **LF 10 Teil 1 (Jgst. 11, S. 11) ist unvollständig erfasst.** (2026-12-12 erledigt: Bezüge bei Teil 1 ergänzt.) Die Inhalte von Teil 1 nennen ebenfalls „Dezentrale und intelligente Energieversorgungssysteme“, „Kompensation“, „Messwert- und Datenerfassung, Verarbeitung und Auswertung“ und „Recycling und Entsorgung“. Im JSON stehen diese Bezüge nur bei Teil 2. Zielformulierung und Inhalte der beiden Teile sind laut LPR gleich (wie bei LF 9). Vorschlag: die Bezüge bei Teil 1 ebenfalls eintragen. Die Farbe ändert sich nicht (Teil 1 ist schon „explizit“).
- [x] **LF 9 Teil 1 (Jgst. 11, S. 13):** (2026-12-12 erledigt: Lastmanagement bei Teil 1 und Beleuchtung bei Teil 2 ergänzt, weil der Plan beide in beiden Teilen nennt. Die Ideen bleiben verteilt, `tools/pruefen.mjs` akzeptiert eine Idee zum selben Thema im anderen Teil.) Die Inhalte nennen auch „Lastmanagement“, im JSON steht es nur bei Teil 2. Umgekehrt steht „Licht- und Beleuchtungstechnik“ auch in Teil 2 (S. 17), im JSON nur bei Teil 1. Klären, ob bei aufgeteilten Lernfeldern alle Bezüge bei beiden Teilen stehen sollen oder bewusst aufgeteilt werden (dann im `hinweis` sagen, dass die Aufteilung eine Empfehlung ist).
- [x] **Stundentafel Teilzeit:** (2026-12-12 erledigt: „Jgst. 13: 12 Unterrichtstage“ ergänzt.) Die Fußnote zu Jgst. 13 „12 Unterrichtstage in Jgst. 13“ (S. 4) fehlt in der `beschreibung`. Die Summenzeilen (13, 9, 9 bzw. 39) sind nicht erfasst, das ist so gewollt.
- [x] **Stand der Ausbildungsordnung:** (2026-12-12 erledigt: „Neufassung vom 28.06.2018, gültig ab 01.08.2018“.) Im JSON steht „zuletzt geändert 2018 und 2021“. Der Scan im Anhang ist die Neufassung vom 28. Juni 2018 (gültig ab 1. August 2018). Eine Änderung 2021 lässt sich aus der Quelle nicht belegen.
- [x] **Vorbemerkungen S. 8:** (erledigt, `uebergreifend` nennt alle vier Aspekte.) Der Plan nennt „ökonomische, ökologische und gesellschaftliche Aspekte“. Im JSON (`uebergreifend`, sinngemäß) steht nur „ökologische Aspekte“. Inhaltlich nicht falsch, aber verkürzt.
- [x] **Reihenfolge der Unterrichtsideen:** (2026-12-12 erledigt: Die Idee zum Lastmanagement setzt keine PV-Anlage aus LF 10 mehr voraus.) Die Idee „Lastspitzen kappen“ (LF 9 Teil 2) verweist auf die PV-Anlage aus LF 10. Die steht aber erst in LF 10 Teil 2, der im Verlauf nach LF 9 Teil 2 kommt. Entweder die Reihenfolge der Lernfelder in Jgst. 12/13 tauschen (LF 10 vor LF 9, laut LPR ist die Reihenfolge nicht verbindlich) oder die Idee anpassen.

## Politik und Gesellschaft (Lehrplan Januar 2021)

- Modultitel stehen mit Komma statt Gedankenstrich (Stilregel), zum Beispiel „Ausbildung, Gesellschaft, Politik“ für „Ausbildung – Gesellschaft – Politik“. Die Titel folgen der Strukturübersicht S. 15 bis 17; auf den Modulseiten weichen einzelne leicht ab (10.1.3 „Tarifvertragliche Regelungen …“).
- BNE-Erweiterung (Dezember 2026): soziale und ökonomische Bezüge in 10.1.1 bis 10.1.4, 10.2.2, 10.3.1, 10.5.2, 11.1.2, 11.1.6, 11.3.1, 11.4.3, 12.1.6, 12.3.1 bis 12.3.4 ergänzt. 12.3.4 jetzt direkt (SDG 10, 16). Bitte die SDG-Zuordnungen stichprobenartig prüfen.
- Nicht aufgenommen, aber denkbar: 10.4.x Recht (SDG 16), 11.2.x Gemeinde, Föderalismus, Gesetzgebung, 11.5.x EU, 12.1.2 Verbraucherschutz und Verschuldung. Soll das dazu?
- Nicht aufgenommen: 10.3.1 („Verantwortungsbewusstsein in der Nutzung der Ressourcen“ meint dort die Sozialversicherung).

## Elektroniker/-in für Betriebstechnik und Jgst. 10: BNE-Erweiterung

- Neu: Arbeitsschutz und Gefahren des elektrischen Stromes (LF 1), ergonomische Arbeitsplatzgestaltung (LF 4), Schutz gegen elektrischen Schlag und Unfallverhütung (LF 5), Arbeits- und Gesundheitsschutz bei der Prüfung (LF 6), Arbeitsschutz an automatisierten Anlagen (LF 11), Zusammenarbeit mit Menschen aus anderen Kulturkreisen (übergreifend, indirekt).
- Übergreifende Bezüge erweitert: „ergonomische, ökonomische, ökologische und gesellschaftliche Aspekte“ jetzt vollständig, Arbeitssicherheit und Gesundheitsschutz als durchgängiges Ziel.
- Nicht aufgenommen: Datenschutz und Informationssicherheit (durchgängiges Ziel laut LPR S. 7), Brandschutz (LF 9). Gehört das für BNE dazu?

## Gemeinsam

- [ ] **Rechtsgrundlagen prüfen** (2026-12-11 ergänzt): Art. 131 Abs. 2 und Art. 141 Abs. 1 der Bayerischen Verfassung sowie Art. 1 Abs. 1 und Art. 2 Abs. 1 BayEUG stehen wörtlich (gekürzt mit […]) auf der Startseite. Abgerufen von gesetze-bayern.de, Wortlaut in `quellen/rechtsgrundlagen-bayern.txt`. Art. 141 richtet sich nicht ausdrücklich an die Schule, das ist auf der Seite vermerkt. Passt die Auswahl, fehlt etwas (zum Beispiel aus der BSO)?
- [ ] **Bildungsauftrag der Berufsschule:** Wortlaut gegen die LPR Elektroniker/-in für Betriebstechnik (S. 1) geprüft. Die Behauptung „gleichlautend in allen LPR“ ist entfernt, weil der Plan der Jgst. 10 (2003) anders formuliert ist.

- [ ] **Standardberufsbildposition „Umweltschutz und Nachhaltigkeit“:** Wortlaut der sechs Lernziele gegen die BIBB-Empfehlung prüfen (`geprueft: false`).
- [ ] **Allgemeinbildende Fächer:** Lehrpläne für Politik und Gesellschaft, Deutsch, Religionslehre, Ethik und Sport an der Berufsschule liefern.

## Handabdruck und Selbstwirksamkeit (12.12.2026)

- [x] **Quellen auf der Grundlagenseite prüfen:** (2026-12-12 erledigt: Germanwatch-Seite „Was ist der Handabdruck?“ gelesen und verlinkt, sie stützt die Beschreibung. Der Satz zum Ursprung in Indien ist entfernt, weil die Seite ihn nicht nennt.) Vare und Scott (2007) und der Brundtland-Bericht (Hauff 1987) sind aus eigenem Fachwissen zitiert.
- [ ] **Überarbeitete Ideen ansehen:** 14 Ideen haben jetzt das Feld „Wirkung (Handabdruck)“, viele weitere eine neue Leitfrage. Ohne Wirkung bleiben bewusst Ideen zu Sicherheit (Schutzmaßnahmen, Sicherheitsfunktionen) und zu Grundlagenwissen. Passt die Auswahl?
- [ ] **Betriebe:** Beispiele aus dem Betrieb sind überall freiwillig, Vorschläge an Ausbildende ein Angebot. Ist das zurückhaltend genug, oder soll der Betrieb an manchen Stellen ganz herausbleiben?

## Neue Berufe (12.12.2026)

- [x] **Anlagenmechaniker/-in SHK, Lernfeldnummern (Simon, 12.12.2026: durchnummerieren bis 15, so bleibt es):** Die bayerische LPR 2016 nummeriert die Lernfelder nicht. Die Nummern 1 bis 15 folgen der Reihenfolge der LPR (Jahrgangsstufe, dann Fach: Instandhaltung, Fertigungstechnik, Bauelemente, Sanitärtechnik, Heizungstechnik). Der KMK-Rahmenlehrplan zählt vermutlich anders (zum Beispiel „Bauelemente mit handgeführten Werkzeugen fertigen“ als LF 1). Sollen die Nummern des Rahmenlehrplans verwendet werden? Dann bitte den Rahmenlehrplan liefern.
- [x] **Anlagenmechaniker/-in SHK, Stundentafel:** Die LPR nennt noch „Sozialkunde“. Auf Wunsch von Simon steht in der Stundentafel der heutige Name Politik und Gesellschaft.
- [ ] **Anlagenmechaniker/-in SHK, Ausbildungsordnung:** Die AO vom 28.04.2016 ist in der LPR nur genannt, nicht beigefügt. Sie liegt vor August 2021, daher keine Standardberufsbildposition „Umweltschutz und Nachhaltigkeit“. Gibt es eine neuere Fassung?
- [ ] **Elektroniker/-in für Automatisierungstechnik:** LF 5 und drei Ideen (Leerlaufabschaltung, Lebenszykluskosten eines Motors, Kontinuierliche Verbesserung mit Energiekennzahl) sind vom Elektroniker für Betriebstechnik übernommen, weil der Plantext gleich ist. LF 8 „Antriebe bewerten“ nennt nur ökonomische Aspekte, deshalb als indirekt eingestuft.
- [ ] **Kaufleute im Einzelhandel und Verkäufer/-in, eine LPR für zwei Berufe:** Beide Berufe stehen als eigene Seiten, die Lernfelder der Jgst. 10 und 11 und ihre Ideen sind gleich. Die Lernfeldnummern sind die des KMK-Rahmenlehrplans, die die LPR angibt. LF 12 ist auf Jgst. 11 und 12 verteilt, bei Verkäufer/-in steht nur Teil 1. Passt diese Darstellung?
- [ ] **Kaufleute im Einzelhandel, LF 3 (Kasse):** Die Seite 20 der LPR ist im Textauszug unvollständig, der Wortlaut wurde aus dem Seitenbild gelesen. Kein Bezug gefunden, ebenso in LF 8.
- [ ] **Kaufleute im Einzelhandel, LF 5:** Die LPR nennt die Verpackungsverordnung. Sie ist seit 2019 durch das Verpackungsgesetz ersetzt. Die Idee weist darauf hin, der Bezug zitiert den Plan.
- [ ] **Kaufleute im Einzelhandel, Ausbildungsordnung:** Die AO vom 13.03.2017 liegt vor August 2021, daher keine Standardberufsbildposition. Sie nennt aber Nachhaltigkeit an drei Stellen (Kundeninformation, betriebliche Nachhaltigkeitsziele, Wahlqualifikation Beratung), diese stehen unter „Übergreifend“. Gibt es eine neuere Fassung?
- [ ] **Kaufleute für Groß- und Außenhandelsmanagement, zwei Fachrichtungen:** Die LF 11 bis 13 unterscheiden sich je Fachrichtung bei gleicher Nummer, deshalb zwei Seiten (Großhandel, Außenhandel) mit gemeinsamen Lernfeldern der Jgst. 10 und gemeinsamen Ideen. Passt das? Die Zeitrichtwerte sind die des Einzeltagesunterrichts. Im Blockunterricht liegen LF 5, 7 und 9 in Jgst. 11, das steht beim Lernfeld als Hinweis.
- [ ] **Kaufleute für Groß- und Außenhandelsmanagement, Ausbildungsordnung:** Die AO vom 19.03.2020 ist nur genannt, nicht beigefügt (Verweis auf bgbl.de). Sie liegt vor August 2021, deshalb keine Standardberufsbildposition. Bitte die AO liefern, falls ihr Ausbildungsrahmenplan Nachhaltigkeit nennt.
- [ ] **Kaufleute für Groß- und Außenhandelsmanagement, LF 12 (GH):** Die Zielformulierung enthält im Plan einen Satz aus LF 11 („analysieren die Bedeutung der Lagerhaltung“), vermutlich ein Kopierfehler der LPR. Er wurde nicht übernommen.
- [ ] **Kaufleute im Gesundheitswesen, Alter des Plans:** Die LPR ist von August 2001, die AO vom 25.06.2001 (nur genannt, nicht beigefügt). Gibt es eine neuere LPR oder eine modernisierte AO? Bis dahin keine Standardberufsbildposition. Die Fallpauschalen (DRG) waren 2001 erst in Einführung, die Idee zu LF 7 verweist deshalb auf aktuelle Werte.
- [ ] **Kaufleute im Gesundheitswesen, Lernfeldnummern:** Die LPR nummeriert nicht. Die Nummern 1 bis 11 folgen ihrer Reihenfolge und passen zum Hinweis, dass LF 7 und 8 (Dokumentieren, Abrechnen) zusammen unterrichtet werden. Bitte mit dem Rahmenlehrplan abgleichen, falls vorhanden.
- [ ] **Kaufleute im Gesundheitswesen, LF 11:** „Qualitatives Wachstum“ steht nur als Inhalt. Der Bezug ist als direkt eingestuft, die Idee (Investition in Energieeffizienz) knüpft daran an. Passt die Einstufung?

## Koch/Köchin und Fachkraft Küche (16.12.2026)

- [ ] **Eine LPR für zwei Berufe:** Wie bei Einzelhandel und Verkäufer/-in zwei Seiten. LF 1 bis 10 (Jgst. 10 und 11) und ihre Ideen sind gleich, LF 11 bis 14 (Jgst. 12) gibt es nur bei Köchinnen und Köchen. Lernfeldnummern des Rahmenlehrplans (LPR S. 8, Fußnote 6). In Jgst. 12 stehen die Lernfelder nach Nummer (11, 12, 13, 14), die LPR ordnet sie nach Fächern (13, 11, 12, 14). Passt das?
- [ ] **Neues Berufsfeld „Gastgewerbe“:** Name aus den Vorbemerkungen der LPR („Berufsbilder im Gastgewerbe“). Alternativ „Ernährung und Hauswirtschaft“ oder „Gastronomie“. Welcher Name ist an der Schule üblich?
- [ ] **LF 1 bis 5 gemeinsam mit weiteren Gastroberufen:** Laut LPR S. 11 werden sie mit Hotelfachleuten, Kaufleuten für Hotelmanagement, Fachleuten für Restaurants und Veranstaltungsgastronomie, Fachleuten für Systemgastronomie und der Fachkraft für Gastronomie gemeinsam beschult. Liefert Simon diese Pläne, können LF 1 bis 5 als gemeinsame Grundstufe des Berufsfelds (wie bei der Elektrotechnik) ausgelagert werden.
- [ ] **Standardberufsbildposition:** Die AO vom 14.03.2022 ist nach August 2021 erlassen, deshalb `standardberufsbildposition_nachhaltigkeit: true`. Die AO selbst ist nicht beigefügt (nur Verweis auf bgbl.de), der Wortlaut ist also nicht geprüft. Bitte die AO liefern, falls ihr Ausbildungsrahmenplan weitere Stellen zur Nachhaltigkeit enthält.
- [ ] **Einstufungen prüfen:** „Herkunft und Haltungsform“ (LF 7), „pflanzliche Rohstoffe als Alternativen zu tierischen Produkten“ (LF 9) und „Betriebskosten (Energie, Wasser, Entsorgung)“ (LF 13) als direkt, weil Nachhaltigkeit dort nicht wörtlich steht. Indirekt: Reparatur und Ersatz sowie Wohlbefinden der Gäste (LF 4, Anschluss Barrierefreiheit), Getränke (LF 5, Anschluss fairer Handel), Convenience (LF 6), Büffetaufbau (LF 13, Anschluss Lebensmittelabfälle), Esskulturen und Gerätewartung (LF 14).
- [ ] **Unterrichtsideen (32, alle mit Stundenablauf):** Rechtliche Angaben (Jugendarbeitsschutz im Gastgewerbe, Allergenkennzeichnung, Kennzeichnung von Fisch, Haltungsformen, Hygieneregeln für Speiseeis und Büffetreste) und Beispielwerte (CO₂e je kg Lebensmittel, Preise) bitte vor dem Einsatz prüfen. Mehrere Ideen setzen eine Lehrküche oder ein Übungsrestaurant voraus und bieten eine Ausweichlösung mit Beispieldaten.
- [ ] **Englisch:** Laut LPR gilt der Lehrplan „Englisch für Berufe des Gastgewerbes“. Er ist nicht erfasst. Falls er Bezüge zur Nachhaltigkeit enthält, bitte liefern.

## Deutsch (16.12.2026)

- [ ] **Gliederung als Module:** Der Lehrplan kennt keine Module mit Stunden wie Politik und Gesellschaft. Erfasst ist je Jahrgangsstufe ein Eintrag je Kompetenzbereich des Regellehrplans (10.1 bis 12.3) und je Wahlpflichtmodul (10.W1 bis 12.W6, Niveaustufe der Jahrgangsstufe). Stunden je Eintrag gibt es nicht. Passt diese Darstellung?
- [ ] **Basis- und Alphabetisierungslehrplan:** Nur in den Planhinweisen genannt, weil sie für die Berufsvorbereitung (BIK, BVJ) und Klassen mit erhöhtem Sprachförderbedarf gelten. Sollen sie eigene Einträge erhalten?
- [ ] **„Sprache und Sprachgebrauch untersuchen“** gilt ohne Jahrgangsstufe und steht beim Eintrag der Jgst. 10 (Bezug „Verborgene Textaussagen in Werbung“, S. 50).
- [ ] **Einstufungen prüfen:** Direkt eingestuft wurden Umgang mit kulturell differenter Kommunikation, fairer Austausch und Beteiligung aller (S. 43), Betriebsversammlung (S. 45), Unfallanzeige (S. 62), Betriebsanweisung (S. 64), Teilhabe am kulturellen Leben, Hassrede und Zivilcourage, Digitalisierung, Migration und Integration. Indirekt: Werbung, Diagramme, gesellschaftspolitische Standpunkte, appellierende Texte, literarische Texte (Anschluss Klimawandel), meinungsbildende Medien, Texte für die Öffentlichkeit. Explizit ist nur der Bildungsauftrag (S. 5).
- [ ] **Unterrichtsideen (20, alle mit Stundenablauf):** Rechtliche Angaben (Unfallanzeige, Betriebsversammlung, Gefahrstoffverordnung, Umweltaussagen in der Werbung, Fotos auf der Schulhomepage) und Beispielwerte bitte prüfen. Literarische Texte, Kommentare und Leserbriefe wählt die Lehrkraft aus, es sind keine Titel vorgegeben.
- [ ] **Neue Felder für Fächer:** `modularten` (eigene Bezeichnung für P und W, hier Regellehrplan und Wahlpflichtmodul), `bereich_bezeichnung` (hier Lehrplanbereich statt Lebensbereich) und `stunden: null`. Die Fachansicht wurde dafür angepasst.
- [ ] **Evangelische Religionslehre (18.12.2026):** Lehrplan vom Oktober 2013 vom ISB geladen (von Simon freigegeben) und eingearbeitet, 13 Bezüge und 12 ausgearbeitete Ideen. Ohne Bezug: 10.2, 10.3, 11.3, 11.5, 12.5. Bitte prüfen: Einstufung „indirekt“ bei 10.5 (Konsum), 12.2 (Aufteilung von Erwerbs- und Sorgearbeit, SDG 5) und 12.3 (religiöse Vielfalt, SDG 16); rechtliche Angaben (Sonntagsruhe, Organspende, Art. 4 GG, AGG) und Hilfsangebote vor dem Einsatz aktuell prüfen. Die Idee zur Organspende fragt keine Entscheidung ab.

## Ethik (18.12.2026)

- [ ] **Gliederung:** Je Jahrgangsstufe ein Pflichtmodul (10.1, 11.1, 12.1) und zwei Wahlmodule, von denen die Lehrkraft eines wählt (S. 5 und 12). Als Bereich steht bei Pflichtmodulen „Grundlagen“, bei Wahlmodulen „Angewandte Ethik“ (nach S. 12). Der Plan nennt keine Stunden je Modul, nur 38 Stunden je Jahrgangsstufe. Passt diese Darstellung?
- [ ] **Bezeichnung der Wahlmodule:** Der Plan schreibt bei 10.2.1 „Wahlmodul“, ab 10.2.2 „Lernbereich“ (auch bei den Pflichtmodulen 11.1 und 12.1). Erfasst ist einheitlich Pflicht- bzw. Wahlmodul nach der Strukturübersicht auf S. 12.
- [ ] **Einstufungen prüfen:** Explizit: Nachhaltigkeit in Produktion und Konsum und ökologischer Imperativ (Umweltethik), Verantwortung in einer globalen Welt (11.1, „Nachhaltigkeit“ wörtlich), Modelle verantwortlichen wirtschaftlichen Handelns (Wirtschaftsethik), Bildungsauftrag. Direkt: Religionsfreiheit, Technikfolgenabschätzung, Energiegewinnung und Entsorgung, Mensch und Natur, Gerechtigkeit und Barrierefreiheit, Minderheitenschutz und Zivilcourage, Lohngerechtigkeit, Medizinethik, Sinnfindung und psychische Gesundheit, Friedensethik, Datenmissbrauch. Indirekt: Wertekonflikte (10.1), Glücksforschung (12.1, Anschluss genügsamer Konsum), Dynamic Pricing und Profiling (12.2.2).
- [ ] **Sensible Idee „Sinnquellen und Unterstützung in belastenden Lebenslagen“ (12.1):** Der Plan nennt ausdrücklich die Prävention von Depression, Sucht und Suizid. Die Idee bleibt bei Sinnquellen und Hilfsangeboten, ohne Selbstoffenbarung, und sieht eine Absprache mit Beratungslehrkraft oder Schulpsychologie vor. Bitte prüfen, ob das so passt. Rufnummern und Angebote vor dem Einsatz aktuell prüfen.
- [ ] **Unterrichtsideen (18, alle mit Stundenablauf):** Rechtliche Angaben (Religionsfreiheit im Arbeitsverhältnis, Sorgfaltspflichten in Lieferketten, Entscheidungs- und Widerspruchslösung bei der Organspende, Datenschutz und Mitbestimmung, Regeln zu personalisierten Preisen) und Beispielwerte bitte vor dem Einsatz prüfen. Zitate von H. Jonas, I. Kant und Epikur sind aus allgemeinem Fachwissen und sollten an einer Textausgabe geprüft werden.

## Katholische Religionslehre (18.12.2026)

- [ ] **Gliederung:** Je Jahrgangsstufe (10, 11, 12/13) fünf Lernbereiche als Module, alle verbindlich. Der Plan nennt keine Zeitrichtwerte, die Reihenfolge ist frei (S. 8). Bei kürzerer Ausbildung wählt die Lehrkraft (S. 14). Als Bereich steht einheitlich „Fachlehrplan“ (Kapitel 4), weil der Plan die Lernbereiche nicht weiter gruppiert. Passt das?
- [ ] **Einstufungen prüfen:** Explizit: Handlungsräume mit „Eintreten für die Erhaltung der Lebensgrundlagen; Nachhaltigkeit“ (12.2), Bewahrung der Schöpfung und „vernetztes Denken und nachhaltiges Handeln“ (12.3), grundlegende Kompetenz der Jgst. 12/13, Kernfragen der Zeit (S. 5). Direkt: Geschlechterrollen (10.1), Gewissen bei Gewalt und Mobbing (10.5), Umgang mit Fremden (11.2), Menschenwürde und Menschenrechte, gerechtes Wirtschaften (11.4), Menschen mit Behinderung (11.5), gerechter Lohn und fairer Handel, Asyl (12.3), Frieden zwischen den Religionen (12.4), soziales Engagement der Kirche (12.5). Indirekt: Lebensstile und Werbung (10.2), Gen 1,28 (10.3), Vertrauen in die Zukunft angesichts von Weltuntergangsszenarien (12.2, Idee zu Hoffnung und Klimaangst). Ohne Bezug: 10.4, 11.1, 11.3, 12.1.
- [ ] **Bekenntnischarakter:** Die Ideen achten darauf, keine persönliche Glaubensentscheidung zu lenken (Plan S. 11). Religiöse Überzeugungen und Fluchterfahrungen werden nur freiwillig eingebracht. Bitte prüfen, ob Ton und Bibelstellen passen; die Ideen sollten mit der Fachschaft Religion abgestimmt werden.
- [ ] **Quellen über den Plan hinaus:** Die Idee zur Schöpfungsverantwortung nutzt Laudato si’ (2015), die der Plan nicht nennt (er ist älter). Das Wort vom Apfelbäumchen wird Bonhoeffer nur zugeschrieben. Auszüge aus Enzykliken und Konzilstexten bitte an der Textausgabe prüfen.
- [ ] **Unterrichtsideen (15, alle mit Stundenablauf):** Rechtliche Angaben (Art. 16a GG, Überstunden von Auszubildenden) und Angaben zu Initiativen (Schule ohne Rassismus, SOLWODI, Räte der Religionen) vor dem Einsatz prüfen.

## Sport (18.12.2026)

- [ ] **Gliederung:** Der Plan gilt unabhängig von der Jahrgangsstufe. Erfasst sind die sieben Sportlichen Handlungsfelder als Wahlmodule 1 bis 7 in einer Spalte „Alle Jahrgangsstufen“. Die Kompetenzbereiche (S. 9 bis 11) stehen als modulübergreifende Bezüge. Passt diese Darstellung?
- [ ] **Einstufungen prüfen:** Explizit: Verantwortung „für die Umwelt“ mit Umweltaspekten und Umweltregeln im Handlungsfeld Gleiten, Fahren, Rollen sowie der Bildungsauftrag. Direkt: berufsspezifischer Ausgleich, Trends aus Gesundheit und Ernährung, Entspannung, Rettungsschwimmen, Fair Play und Integration aller, Folkloretanz aus Bayern und den Herkunftsländern. Indirekt: Fahrradcheck und Wartung (Anschluss Arbeitsweg). Ohne eigenen Bezug: Laufen, Springen, Werfen und Sich an und mit Geräten bewegen.
- [ ] **Unterrichtsideen (8, alle mit Stundenablauf, je 2 UE):** Sicherheitsbekanntmachungen, Qualifikation der Lehrkraft (Rettungsschwimmen, Wintersport, Radfahren) und Angaben zu Badeunfällen und Ernährung vor dem Einsatz prüfen. Die Idee zu Tänzen setzt auf freiwillige Beiträge aus der Klasse.

## Elektroniker/-in, Fachrichtung Energie- und Gebäudetechnik (18.12.2026)

- [ ] **Quelle:** Eingearbeitet ist die LPR „Elektroniker/Elektronikerin“ vom Februar 2022 (ISB), die beide handwerklichen Fachrichtungen enthält. Die Jgst. 10 steht in dieser LPR selbst, deshalb wird hier nicht die gemeinsame Jgst. 10 von 2003 verwendet (`"grundstufe": null`). Passt das?
- [x] **Rahmenlehrplan und Ausbildungsordnung:** Mit Freigabe von Simon verlinkt (KMK-Rahmenlehrplan vom 18.12.2020, ElekAusbV vom 30.03.2021, Textauszüge in `quellen/`). Die AO enthält die Standardberufsbildposition „Umweltschutz und Nachhaltigkeit“ (§ 4 Abs. 5 Nr. 3), `standardberufsbildposition_nachhaltigkeit` steht jetzt auf `true`. Neu bei beiden Fachrichtungen unter „Für den gesamten Unterricht“: Dimensionen der Nachhaltigkeit (RLP S. 9) und die Standardberufsbildposition (AO), beide explizit.
- [x] **Fachrichtung Automatisierungs- und Systemtechnik:** Als eigener Beruf ergänzt (siehe unten).
- [ ] **Übernommene Ideen:** 16 Ideen sind mit gleichem Titel aus der Jgst. 10 von 2003, dem Elektroniker für Betriebstechnik und dem Elektroniker für Automatisierungstechnik übernommen, weil der Plantext gleich oder sehr ähnlich ist. In „Spannungsebenen und Einspeisung erneuerbarer Energien“ ist dafür ein Satz allgemein formuliert worden (vorher nur Betriebstechnik).
- [ ] **Einstufungen:** LF 6 (Kundenberatung nur nach ökonomischen Aspekten) ist indirekt eingestuft. LF 9 nennt Personenruf- und Gefahrenmeldeanlagen nur als Inhalte, eingestuft als direkt (Schutz und Teilhabe der Bewohner). LF 13 hat in der LPR keinen fpL-Anteil.
- [ ] **Rechtliche Angaben in den neuen Ideen:** Rauchwarnmelderpflicht (Bayerische Bauordnung), Gefahrstoffverordnung (Asbest), Elektro- und Elektronikgerätegesetz und Normen zu Ladepunkten sind als „Stand prüfen“ gekennzeichnet. Preise, Erträge und Emissionsfaktoren sind Beispielwerte.

## Elektroniker/-in, Fachrichtung Automatisierungs- und Systemtechnik (18.12.2026)

- [ ] **Übernahme LF 1 bis 8:** Die Lernfelder 1 bis 8 sind wortgleich mit der Fachrichtung Energie- und Gebäudetechnik und von dort übernommen. In LF 6 kommt die Idee „Schutzeinrichtungen einer automatisierten Anlage prüfen“ hinzu, in LF 7 „Leerlaufabschaltung in einer Steuerung“ (beides aus dem Elektroniker für Automatisierungstechnik).
- [x] **Ideen:** Alle Ideen sind mit gleichem Titel aus den anderen Elektroberufen übernommen, es gibt keine neue Idee. Simon (18.12.2026): bei sehr ähnlichem Plantext in Ordnung.
- [x] **fpL:** LF 9 und LF 12 haben in der LPR keinen fpL-Anteil. Simon (18.12.2026): so übernehmen.
- [x] **Einstufungen:** In LF 11 sind die vorbeugende Instandhaltung sowie Optimierung und Kundenberatung als indirekt eingestuft, die Entsorgung ist explizit (Umweltschutz wörtlich genannt). Simon (18.12.2026): in Ordnung.
