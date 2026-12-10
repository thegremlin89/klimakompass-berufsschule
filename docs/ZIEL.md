# Ziel

Diesen Text kannst du in Claude Code als Ziel übergeben (zum Beispiel mit `/goal` oder als erste Nachricht).

---

Baue im Repository `klimakompass-berufsschule` eine statische Website für GitHub Pages, die Klimabildung in den Lehrplänen bayerischer Berufsschulen sichtbar macht. Halte dich an `CLAUDE.md` und `docs/DATENMODELL.md`.

**Fertig ist die erste Ausbaustufe, wenn:**

1. Die Startseite eine Berufsauswahl zeigt (Suche nach Name, Filter nach Berufsfeld), gespeist aus `data/berufe.json`. Noch nicht erfasste Berufe sind nicht sichtbar oder klar als "in Arbeit" markiert.
2. Pro Beruf eine **Verlaufsansicht** existiert: Ausbildungsjahre von links nach rechts bzw. oben nach unten, darin die Lernfelder in Lehrplanreihenfolge, jedes eingefärbt nach dem stärksten Bezug (explizit, direkt, indirekt, keiner) mit Textlabel.
3. Ein Klick auf ein Lernfeld die **Detailansicht** öffnet: Kompetenzbeschreibung kurz, alle Bezüge mit Einstufung und Fundstelle, Unterrichtsideen mit Verweis auf vorherige Lernfelder, SDGs.
4. Die gemeinsamen Bezüge aus `data/gemeinsam.json` (Standardberufsbildposition "Umweltschutz und Nachhaltigkeit", allgemeinbildende Fächer) bei jedem Beruf in einem eigenen Bereich erscheinen.
5. Eine **Jahresplanung** pro Beruf erstellt, im Browser gespeichert (localStorage, mit try/catch) und als A4 quer gedruckt werden kann.
6. Der Beruf **Elektroniker/-in für Betriebstechnik** vollständig aus dem gelieferten Rahmenlehrplan erfasst ist.
7. `tools/pruefen.mjs` alle JSON-Dateien gegen das Datenmodell prüft und Fehler verständlich meldet.
8. Die Seite ohne externe Anfragen läuft (Schrift lokal), auf dem Handy bedienbar ist und unter `https://thegremlin89.github.io/klimakompass-berufsschule/` funktioniert.
9. Ein Impressum und eine Datenschutzerklärung als eigene Seiten vorhanden sind (Platzhalter für Simons Angaben, keine erfundenen Daten).
10. `README.md` beschreibt, wie ein weiterer Beruf ergänzt wird.

**Danach (spätere Ausbaustufen):** weitere Berufe in Wellen nach Berufsfeldern, Vergleich zwischen Berufen eines Berufsfelds, Export der Jahresplanung als Datei, Materialsammlung pro Lernfeld.
