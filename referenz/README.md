# Referenz: Klimakompass Gymnasium Bayern

Kopie des Claude Artefakts "Klimakompass Gymnasium Bayern, Betaversion" (Stand 11.12.2026), als Vorlage für Design und Bedienlogik. **Nicht Teil der Website**, nicht verlinken.

- `gymnasium/index.html`: komplette Seite mit CSS und JavaScript in einer Datei.
- `gymnasium/data/*.json`: Fachdaten des Gymnasiums.

Hinweise für die Übernahme:

- Die Seite nutzt `window.claude` (nur in Claude Artefakten verfügbar). Diese Teile auf GitHub Pages weglassen oder durch eine statische Lösung ersetzen.
- Die Schrift wird dort über Google Fonts geladen. Im Berufsschul-Kompass stattdessen lokal aus `assets/fonts/`.
- Übernehmen: Farbsystem explizit, direkt, indirekt, Klimastreifen, Kachel-Übersicht, Matrix (dort Fächer mal Jahrgangsstufen, hier Fächer bzw. Lernfelder mal Jahrgangsstufen), Jahresplanung mit Druck, SDG-Darstellung, Detailkarten mit aufklappbaren Unterrichtsideen.
