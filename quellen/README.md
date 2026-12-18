# Quellen

Hier liegen die Lehrpläne, aus denen die Daten in `data/berufe/` entstanden sind, jeweils als PDF und als Textauszug (`.txt`, mit `pdftotext -layout` erzeugt, nur die Lehrplanseiten ohne den gescannten Anhang).

Dateiname: `<beruf-id>_<art>-<land>-<jahr>.pdf`, für gemeinsame Pläne eines Berufsfelds `<berufsfeld>-jgst<nr>_<art>-<land>-<jahr>.pdf`, zum Beispiel `elektroniker-betriebstechnik_lpr-bayern-2018.pdf`.

| Datei | Inhalt | Herausgeber |
|---|---|---|
| `elektrotechnik-jgst10_lpr-bayern-2003` | Lehrplanrichtlinien Berufsgrundbildungsjahr in kooperativer Form, Berufsfeld Elektrotechnik, Jgst. 10, Juli 2003 (in Kraft mit KMBek vom 29.07.2003). Gilt als gemeinsame Jgst. 10 für die Elektroberufe. Die im Inhaltsverzeichnis genannten Umsetzungshilfen (S. 13) sind in der Datei nicht enthalten. | ISB / StMUK |
| `rechtsgrundlagen-bayern.txt` | Wortlaut von Art. 131 und Art. 141 Abs. 1 der Bayerischen Verfassung sowie Art. 1 und Art. 2 Abs. 1 BayEUG, abgerufen am 11.12.2026 von gesetze-bayern.de (auf Wunsch von Simon ergänzt). | Freistaat Bayern |
| `politik-und-gesellschaft_lp-bayern-2021` | Lehrplan für die Berufsschule und Berufsfachschule, Unterrichtsfach Politik und Gesellschaft, Jgst. 10 bis 12, Januar 2021 (verbindlich ab Schuljahr 2021/2022). Gilt für alle Ausbildungsberufe. | ISB / StMUK |
| `elektroniker-betriebstechnik_lpr-bayern-2018` | Lehrplanrichtlinien Jgst. 11 bis 13, Oktober 2018. Im Anhang (ab PDF-Seite 28, nur als Scan) die Ausbildungsordnung der industriellen Elektroberufe in der konsolidierten Fassung des BIBB. | ISB / StMUK |
| `elektroniker-automatisierungstechnik_lpr-bayern-2018` | Lehrplanrichtlinien Jgst. 11 bis 13, Oktober 2018. Im Anhang (ab PDF-Seite 25, nur als Scan) die Ausbildungsordnung der industriellen Elektroberufe in der Neufassung vom 28.06.2018. Der Textauszug enthält nur die Seiten 1 bis 24. | ISB / StMUK |
| `elektroniker_lpr-bayern-2022` | Lehrplanrichtlinien Elektroniker/Elektronikerin (Handwerk), Jgst. 10 bis 13, Februar 2022 (verbindlich ab Schuljahr 2022/23), Fachrichtungen Energie- und Gebäudetechnik sowie Automatisierungs- und Systemtechnik. Vom ISB geladen am 18.12.2026 auf Wunsch von Simon. Eingearbeitet sind beide Fachrichtungen in `data/berufe/elektroniker-energie-gebaeudetechnik.json` und `data/berufe/elektroniker-automatisierung-systemtechnik.json`. Seitenangaben sind die gedruckten Seitenzahlen. | ISB / StMUK |
| `elektroniker_rlp-kmk-2020` | KMK-Rahmenlehrplan Elektroniker und Elektronikerin, Beschluss vom 18.12.2020, aus dem Downloadbereich der KMK geladen am 18.12.2026 (Freigabe Simon). Genutzt für Teil IV (Dimensionen der Nachhaltigkeit, S. 9). | KMK |
| `elektroniker_ao-2021` | Elektronikerausbildungsverordnung (ElekAusbV) vom 30.03.2021, in Kraft seit 01.08.2021, Wortlaut von gesetze-im-internet.de geladen am 18.12.2026 (Freigabe Simon). Enthält die Standardberufsbildposition „Umweltschutz und Nachhaltigkeit“ (§ 4 Abs. 5 Nr. 3, Anlage lfd. Nr. 3). | BMJ (gesetze-im-internet.de) |
| `anlagenmechaniker-shk_lpr-bayern-2016` | Lehrplanrichtlinien Anlagenmechaniker/-in für Sanitär-, Heizungs- und Klimatechnik, Jgst. 10 bis 13, Oktober 2016. | ISB / StMUK |
| `einzelhandel_lpr-bayern-2017` | Gemeinsame Lehrplanrichtlinien Kaufmann/Kauffrau im Einzelhandel und Verkäufer/-in, Jgst. 10 bis 12, Juli 2017. Ab PDF-Seite 31 der Text der Ausbildungsordnung (im Textauszug enthalten). | ISB / StMUK |
| `kaufmann-gross-aussenhandelsmanagement_lpr-bayern-2020` | Lehrplanrichtlinien Kaufmann/Kauffrau für Groß- und Außenhandelsmanagement, Jgst. 10 bis 12, Mai 2020. | ISB / StMUK |
| `kaufmann-gesundheitswesen_lpr-bayern-2001` | Lehrplanrichtlinien Kaufmann/Kauffrau im Gesundheitswesen, Jgst. 10 bis 12, August 2001. | ISB / StMUK |
| `kueche_lpr-bayern-2022` | Gemeinsame Lehrplanrichtlinien Fachkraft Küche, Koch und Köchin, Jgst. 10 bis 12, August 2022 (verbindlich ab Schuljahr 2022/23). Die Ausbildungsordnung vom 14.03.2022 ist nur genannt, nicht beigefügt. Seitenangaben in den Daten sind die gedruckten Seitenzahlen (PDF-Seite minus 3). | ISB / StMUK |
| `deutsch_lp-bayern-2016` | Lehrplan Deutsch für Berufsschule und Berufsfachschule, Jgst. 10 bis 12/13, Juli 2016 (Aktualisierung Juni 2020). Basis-, Regel- und Wahlpflichtlehrplan. Seitenangaben sind die gedruckten Seitenzahlen. | ISB |
| `evangelische-religionslehre_lp-bayern-2013` | Lehrplan Evangelische Religionslehre für Berufsschule und Berufsfachschule, Jgst. 10 bis 12/13, Oktober 2013 (vom ISB geladen, von Simon freigegeben am 18.12.2026). Eingearbeitet in `data/faecher/evangelische-religionslehre.json`. Seitenangaben sind die gedruckten Seitenzahlen. | ISB |
| `katholische-religionslehre_lp-bayern-2013` | Lehrplan Katholische Religionslehre für Berufsschule und Berufsfachschule, Jgst. 10 bis 12/13, Oktober 2013. Eingearbeitet in `data/faecher/katholische-religionslehre.json`. Seitenangaben sind die gedruckten Seitenzahlen. | ISB |
| `ethik_lp-bayern-2021` | Lehrplan Ethik für Berufsschule und Berufsfachschule, Jgst. 10 bis 12, Mai 2021. Eingearbeitet in `data/faecher/ethik.json`. Seitenangaben sind die gedruckten Seitenzahlen. | ISB |
| `sport_lp-bayern-2019` | Lehrplan Sport für Berufsschule und Berufsfachschule, Juli 2019, gilt unabhängig von der Jahrgangsstufe. Eingearbeitet in `data/faecher/sport.json`. Seitenangaben sind die gedruckten Seitenzahlen. | ISB |

Es handelt sich um amtliche, frei veröffentlichte Lehrpläne. Neue Pläne einfach hier ablegen und Claude Code bitten, sie einzuarbeiten.
