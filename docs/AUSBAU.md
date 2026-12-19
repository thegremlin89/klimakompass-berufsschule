# Nächste Ausbaustufe: ausgearbeitete Unterrichtsimpulse

Festgehalten am 2026-12-12 nach dem Vergleich mit dem Klimakompass Gymnasium Bayern (Artefakt, Stand 12/2026, gleicher Stand wie `referenz/gymnasium/`). Simon hat die Fragen am 2026-12-12 beantwortet, der Pilot ist umgesetzt, und seit dem 12.12.2026 sind alle Ideen ausgearbeitet (siehe unten).

## Ziel

Lehrkräfte holen sich zu einem Lernfeld eine fast fertige Unterrichtsplanung (Ziele, Ablauf mit Zeiten, Zwischencheck, Aufgabe) und entwickeln sie mit einem KI-Sprachmodell für die eigene Klasse weiter. Der Musterprompt erhält dazu den ausgearbeiteten Ablauf, die KI muss also nicht bei null beginnen, sondern ergänzt Arbeitsblatt, Lösung und Differenzierung.

## Stand bei uns

Die 22 Ideen der Elektronikerinnen und Elektroniker für Betriebstechnik haben Titel, Beschreibung, Dauer, „Baut auf“, SDGs und den Bezug (`zu`). Nur eine Idee hat Lernziele. `ablauf` und `material` sind im Datenmodell vorgesehen, aber noch nicht genutzt.

## Vergleich: Impuls im Gymnasium und Idee bei uns

| Baustein im Gymnasium | Bei uns |
|---|---|
| Leitfrage | fehlt |
| Idee in zwei bis drei Sätzen | vorhanden (`beschreibung`) |
| Lernziele und Erfolgskriterien („Ich kann …“) | vorgesehen, einmal genutzt |
| Ablauf in Phasen mit Minuten und Sozialform | vorgesehen (`ablauf`), nicht genutzt |
| Zwischencheck im Ablauf mit „Wenn viele falsch liegen, dann …“ | fehlt |
| Ergebnis bzw. Produkt der Stunde | fehlt |
| Material, getrennt nach vorhanden und vorzubereiten | vorgesehen (`material`), nicht genutzt |
| Typische Fehlvorstellung mit fachlicher Klärung | fehlt |
| Aufgabenidee mit Erwartungshorizont | fehlt |
| Zeitbezug: Der Impuls ersetzt Stunden des Lernbereichs und kommt nicht dazu | fehlt (bei uns über den Zeitrichtwert des Lernfelds möglich) |
| Stundenblatt auf einer Seite | vorhanden (Druckblatt je Idee) |
| Beispiel-Materialpakete als Word-Datei | fehlt |

## Weitere Funktionen des Gymnasiums

Gut übertragbar:

1. Kern- und Ausbauideen (was jede Klasse erleben sollte, was bei Zeit dazukommt).
2. Jahresplanung mit Verantwortlichen, Stand (geplant, erprobt, verankert), eigenen Einheiten der Fachschaft, Sichern und Laden als Datei, Teilen per Link.
3. „Mein Beruf, meine Klassen“: einmal auswählen, dann zuerst die eigenen Ideen.
4. Suche mit Vorschlägen beim Tippen über alle Berufe und Fächer. **Umgesetzt 12.12.2026** (`assets/js/suche.js`): Das Suchfeld der Startseite findet Berufe sowie Lernfelder, Module, Bezüge und Unterrichtsideen; ein Treffer öffnet die Idee über `?ziel=` direkt.
5. Fächerverbindungen mit Partnerstelle (bei uns: Lernfeld und Politik und Gesellschaft).
6. Fachpfade bzw. Konzeptspirale (bei uns teilweise über „Baut auf“).
7. Vom Lehrplan aus suchen (bei uns im Grunde über die Lernfeldseite vorhanden).

Nur nach Freigabe durch Simon, weil Quellen außerhalb der Lehrpläne nötig sind:

8. Gestaltungskompetenz nach de Haan (zwölf Teilkompetenzen).
9. Grundlagen: fair unterrichten (Beutelsbacher Konsens), über Klima sprechen ohne Angst zu machen, Kernzahlen, Forschung zur Unterrichtsqualität.
10. Fehlvorstellungen mit Forschungsbelegen.

Eher später: fächerverbindende Jahrgangsmodule, schulweite Projekttage, Inventar aller Fundstellen (der PDF-Bericht deckt das teilweise ab), Einbettung in andere Websites.

## Antworten von Simon (12.12.2026)

1. **Fachwissen:** erlaubt. Die Ausarbeitungen dürfen über den Lehrplan hinausgehen, „es soll ja ein Benefit sein“. Zahlen wie Preise oder Emissionsfaktoren bleiben Beispielwerte, die die Lehrkraft prüft (oder sie gibt sie aus einer aktuellen Quelle vor).
2. **Umfang:** etwa wie beim Gymnasium, ein Stundenablauf, nicht vollumfänglich (keine fertigen Arbeitsblätter).
3. **Pilot:** genau drei Ideen.
4. Zusätzlich freigegeben: Gestaltungskompetenz nach de Haan, Grundlagenseite (Beutelsbacher Konsens, Unterrichtsqualität, Sprechen ohne Angst), Fehlvorstellungen.

## Umgesetzt (Pilot)

- Datenmodell: optionale Felder `leitfrage`, `erfolgskriterien`, `ablauf` mit `min` und `sozialform`, `zwischencheck`, `ergebnis`, `material` als `{vorhanden, vorbereiten}`, `fehlvorstellungen`, `aufgabe`, `gestaltungskompetenz` (siehe `docs/DATENMODELL.md`), geprüft in `tools/pruefen.mjs`.
- Darstellung gemeinsam für Lernfelder und Module in `assets/js/impuls.js`, Etikett „mit Stundenablauf“, Druckblatt zwei bis drei Seiten, Musterprompt mit Ablauf.
- Drei Ideen: Jgst. 10 LF 1 „Leistungsaufnahme von Geräten messen“ (ökologisch), LF 5 „Schutzmaßnahmen in einer Werkstattinstallation prüfen“ (sozial), LF 8 „Lebenszykluskosten eines Motors“ (ökonomisch und ökologisch).
- Seite `#/grundlagen` (`assets/js/ansicht-grundlagen.js`).

## Nächste Schritte

Alle 57 Ideen (22 Elektroniker/-in für Betriebstechnik einschließlich Jgst. 10, 27 Politik und Gesellschaft, dazu die drei Pilotideen) sind ausgearbeitet, je mit PDF. Offen: Rückmeldung von Simon und Erprobung im Unterricht. Ausblick aus dem Vergleich oben: Übersicht der Gestaltungskompetenz je Beruf, Begriffe kurz erklärt.

## Handabdruck (12.12.2026)

Simon wünscht, dass die Lernenden Selbstwirksamkeit erfahren (Handabdruck statt nur Fußabdruck), ohne dass die Schule mit erhobenem Zeigefinger gegenüber den Betrieben auftritt. Umgesetzt: Abschnitt „Nachhaltigkeit, BNE und Handabdruck“ auf der Grundlagenseite, optionales Feld `wirkung` (Darstellung in `assets/js/impuls.js`, Prüfung in `tools/pruefen.mjs`), positiv formulierte Leitfragen und ein Schritt „Wirkung“ bei den Ideen, wo er Sinn ergibt.

## Was ist BNE? (18.12.2026)

Anregung aus dem Kollegium: eine eigene Rubrik, die BNE erklärt, mit interaktiver Veranschaulichung wie in der BNE-Box, dazu de Haan, und die Unterrichtsidee „Energiescouts“ der BNE-Box. Umgesetzt: Menüpunkt „Was ist BNE?“ (`#/bne`) mit Begriff, SDG-Wedding-Cake und Gestaltungskompetenz als anklickbare Grafiken (Tastatur, Druck mit allen Tafeln) und Fuß‑ und Handabdruck. Die Abschnitte dazu sind von den Grundlagen dorthin umgezogen. Je Teilkompetenz zeigt die Seite die ausgearbeiteten Ideen, die sie fördern. Die Energiescouts sind als eigene Fassung in „Leistungsaufnahme von Geräten messen“ (Jgst. 10, LF 1) eingeflossen (neues optionales Feld `anregung`).

## Weitere To-dos (19.12.2026)

Vorgemerkt, noch nicht begonnen:

- [ ] **Generationengerechtigkeit und Klimagerechtigkeit** als Querschnittsperspektive ergänzen. Form klären (eigenes Feld, Filter oder Hinweis in den Ideen), vorher mit Simon abstimmen.
- [ ] **Klimabildung im engeren Sinn** auffindbar machen, zum Beispiel über einen Filter für SDG 13, ohne den Ansatz BNE in drei Dimensionen aufzugeben.
- [ ] **Fächerübergreifende Verweise** zwischen den allgemeinbildenden Fächern und den Lernfeldern der Berufe ausbauen.
- [ ] **Prüfstatus** je Bezug und Idee (geprüft von, Datum) im Datenmodell ergänzen und anzeigen, damit nachvollziehbar ist, welche Inhalte Lehrkräfte bereits geprüft haben.
- [ ] **Arbeitsablauf „neuer Beruf“** aus `CLAUDE.md` als Anleitung aufbereiten, damit andere Lehrkräfte und andere Schularten nach demselben Verfahren arbeiten können.
