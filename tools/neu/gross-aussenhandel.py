#!/usr/bin/env python3
"""Erzeugt data/berufe/kaufmann-grosshandel.json und data/berufe/kaufmann-aussenhandel.json.

Quelle: quellen/kaufmann-gross-aussenhandelsmanagement_lpr-bayern-2020.txt (LPR Mai 2020).
Ein Beruf mit zwei Fachrichtungen (GH Großhandel, AH Außenhandel). Die LF 11 bis 13 unterscheiden
sich je Fachrichtung bei gleicher Nummer, deshalb zwei Seiten. Nummern nach KMK-Rahmenlehrplan (LPR S. 5, Fußnote 4).
Zeitrichtwerte für Einzeltagesunterricht. Aufruf im Hauptordner: python3 tools/neu/gross-aussenhandel.py
"""
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from hilfen import bz, ph, gk, fv, idee  # noqa: E402


def lf(nr, titel, jgst, fach, stunden, seiten, kompetenz, bezuege, ideen, hinweis='', teil=None):
    e = {'nr': nr}
    if teil:
        e['teil'] = teil
    e.update({'titel': titel, 'jgst': jgst, 'fach': fach, 'stunden': stunden, 'fpl': None,
              'fundstelle': 'LPR S. ' + seiten, 'kompetenz': kompetenz, 'bezuege': bezuege, 'ideen': ideen, 'hinweis': hinweis})
    return e


BLOCK11 = 'Im Blockunterricht in Jgst. 11 (39 Std., LPR S. 6).'

# ------------------------------------------------------------ Ideen

I_ZIELE = idee(
    'Ökonomische, ökologische und soziale Ziele eines Großhandelsunternehmens',
    'Die Lernenden stellen die Ziele ihres Ausbildungsunternehmens in den drei Dimensionen der Nachhaltigkeit dar und ordnen sie der Stellung des Unternehmens in der Wertschöpfungskette zu. Die Klasse vergleicht Unternehmen verschiedener Branchen und arbeitet heraus, wo ein Großhandelsunternehmen über Lieferanten und Kunden hinaus Einfluss hat.',
    '3 UE', [], [8, 12], ['Ökonomische, ökologische und soziale Zielsetzungen'],
    'Welche ökonomischen, ökologischen und sozialen Ziele verfolgen die Ausbildungsunternehmen der Klasse, und wo wirken sie entlang der Wertschöpfungskette?',
    ['Die Lernenden beschreiben Ziele ihres Ausbildungsunternehmens in den drei Dimensionen der Nachhaltigkeit.',
     'Die Lernenden ordnen das Unternehmen in die Wertschöpfungskette ein und benennen vor- und nachgelagerte Stufen.',
     'Die Lernenden unterscheiden überprüfbare Ziele von allgemeinen Aussagen.'],
    ['Ich kann je ein ökonomisches, ökologisches und soziales Ziel meines Ausbildungsunternehmens nennen.',
     'Ich kann zeigen, an welcher Stelle der Wertschöpfungskette mein Unternehmen steht.',
     'Ich kann ein allgemeines Ziel in ein überprüfbares umformulieren.'],
    [ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft zeigt eine einfache Wertschöpfungskette (Rohstoff, Hersteller, Großhandel, Einzelhandel oder Handwerk, Endkunde). Frage: Wo kann ein Großhandelsunternehmen Umwelt und Arbeitsbedingungen beeinflussen, obwohl es nichts herstellt?'),
     ph('Erarbeitung', 50, 'Einzelarbeit', 'Die Lernenden erstellen einen Steckbrief ihres Ausbildungsunternehmens: Branche, Funktionen des Großhandels, Stellung in der Wertschöpfungskette, Leitbild, je ein Ziel in den drei Dimensionen. Grundlage sind Internetauftritt, Nachhaltigkeitsbericht (falls vorhanden) und vorbereitete Fragen an die Ausbildungsverantwortlichen. Was nicht bekannt ist, bleibt offen.'),
     ph('Vergleich', 40, 'Gruppenarbeit', 'In gemischten Gruppen stellen die Lernenden ihre Steckbriefe vor, ordnen die Ziele nach Dimensionen und markieren überprüfbare Ziele (Messgröße, Zeitpunkt, Zuständigkeit). Sie notieren, welche Ziele über Lieferanten oder Kunden wirken.'),
     ph('Sicherung', 30, 'Plenum', 'Die Klasse hält Gemeinsamkeiten fest und bespricht Zielkonflikte zwischen den Dimensionen. Hinweis der Lehrkraft: Der Vergleich dient dem Verstehen, nicht der Bewertung einzelner Betriebe.')],
    ('Vergleich', 'Jede Gruppe nennt ein Ziel, das über Lieferanten oder Kunden wirkt.', 'Findet eine Gruppe keines, gemeinsam die Funktionen des Großhandels (Sortiment, Lager, Transport, Beratung) durchgehen.'),
    'Steckbriefe der Ausbildungsunternehmen und eine Tabelle der Ziele nach Dimensionen.',
    None,
    (['Internetzugang', 'Präsentationssoftware'],
     ['Vorlage Steckbrief', 'Vorbereitete Fragen für das Gespräch im Betrieb', 'Darstellung einer Wertschöpfungskette']),
    [fv('Ein Großhändler stellt nichts her und hat deshalb keinen Einfluss auf Umwelt und Arbeitsbedingungen.', 'Über Sortiment, Lieferantenauswahl, Verpackung, Lager und Transport und die Beratung der Kunden beeinflusst der Großhandel viele Stufen der Wertschöpfungskette.'),
     fv('Nachhaltigkeit betrifft nur die Umwelt.', 'Nachhaltigkeit hat eine ökologische, eine soziale und eine ökonomische Dimension, etwa auch faire Arbeitsbedingungen und ein dauerhaft wirtschaftlicher Betrieb.')],
    ('Formulieren Sie die Aussage „Wir handeln verantwortungsvoll“ in zwei überprüfbare Ziele für ein Großhandelsunternehmen um, eines ökologisch und eines sozial. Erläutern Sie für eines der Ziele, wie es über Lieferanten oder Kunden wirkt.',
     'Zum Beispiel: Bis Ende des nächsten Jahres werden 80 Prozent der Transportverpackungen als Mehrwegverpackungen geführt (wirkt über Lieferanten und Kunden, die Verpackungen zurückgeben). Sozial: Bis zum Jahresende haben alle Hauptlieferanten eine Erklärung zu Arbeitsbedingungen abgegeben, zuständig ist der Einkauf.'),
    [gk(1, 'ueberpruefbar', 'Die Lernenden beschaffen sich Informationen über ihr Unternehmen und ordnen sie den Dimensionen der Nachhaltigkeit zu. Überprüfbar über Steckbrief und Aufgabe.'),
     gk(9, 'gefoerdert', 'Die Lernenden reflektieren Leitbilder und Anforderungen an ihre Berufsrolle.')])

I_RECHTE = idee(
    'Rechte und Pflichten in Ausbildung und Arbeitsverhältnis',
    'Die Klasse klärt an Fällen aus dem Ausbildungsalltag Rechte und Pflichten nach Berufsbildungsgesetz, Jugendarbeitsschutzgesetz, Tarifrecht und Betriebsverfassung und liest die eigene Entgeltabrechnung. Sie erstellt eine Übersicht, an wen sich Auszubildende bei Fragen wenden können.',
    '3 UE', [], [8], ['Rechte und Pflichten in Ausbildung und Arbeitsverhältnis'],
    'Welche Rechte und Pflichten haben die Lernenden in Ausbildung und Arbeitsverhältnis, und wie können sie im Betrieb mitwirken?',
    ['Die Lernenden wenden Regelungen aus Berufsbildungsgesetz, Jugendarbeitsschutzgesetz und Tarifvertrag auf Fälle an.',
     'Die Lernenden beschreiben Aufgaben von Betriebsrat und Jugend- und Auszubildendenvertretung.',
     'Die Lernenden lesen eine Entgeltabrechnung und ordnen die Sozialversicherungsbeiträge zu.'],
    ['Ich kann drei Pflichten von Ausbildenden und Auszubildenden nennen.',
     'Ich kann einen Fall nach dem Jugendarbeitsschutzgesetz beurteilen.',
     'Ich kann die Zweige der Sozialversicherung auf meiner Entgeltabrechnung finden.'],
    [ph('Einstieg', 15, 'Plenum', 'Die Lernenden sammeln anonym Fragen aus ihrem Ausbildungsalltag (Überstunden, Berichtsheft, Urlaub, Arbeiten nach der Berufsschule) auf Karten.'),
     ph('Fallarbeit', 50, 'Gruppenarbeit', 'Die Gruppen bearbeiten Fälle zu Berufsbildungsgesetz, Jugendarbeitsschutzgesetz, Tarifvertrag und Mitbestimmung, auch zur Unfallverhütung nach der Vorschrift 1 der Deutschen Gesetzlichen Unfallversicherung. Sie begründen ihre Lösung mit Gesetzesauszügen.'),
     ph('Entgeltabrechnung', 40, 'Partnerarbeit', 'Die Paare werten eine Beispielentgeltabrechnung aus (Brutto, Lohnsteuer, Sozialversicherungsbeiträge, Netto) und beschreiben, welche Risiken die Beiträge absichern.'),
     ph('Sicherung', 30, 'Plenum', 'Die Klasse beantwortet die Fragen vom Einstieg und erstellt eine Übersicht mit Ansprechpartnern (Ausbildungsverantwortliche, Jugend- und Auszubildendenvertretung, Betriebsrat, Kammer, Gewerkschaft).')],
    ('Fallarbeit', 'Jede Gruppe nennt die Rechtsgrundlage ihres Falls.', 'Fehlt sie, gemeinsam im Gesetzesauszug suchen.'),
    'Gelöste Fälle, ausgewertete Entgeltabrechnung und eine Übersicht der Ansprechpartner.',
    None,
    (['Gesetzesauszüge (Berufsbildungsgesetz, Jugendarbeitsschutzgesetz, Betriebsverfassungsgesetz)'],
     ['Fallkarten', 'Beispielentgeltabrechnung mit Beispielwerten (aktuell prüfen)', 'Auszug aus einem Tarifvertrag des Groß- und Außenhandels']),
    [fv('Als Auszubildende oder Auszubildender hat man kaum Rechte.', 'Berufsbildungsgesetz, Jugendarbeitsschutzgesetz, Tarifverträge und Ausbildungsvertrag regeln viele Rechte, etwa Freistellung für die Berufsschule, Vergütung, Urlaub und Ausbildung nur in ausbildungsbezogenen Tätigkeiten.'),
     fv('Der Betriebsrat ist nur für Festangestellte zuständig.', 'Der Betriebsrat vertritt alle Beschäftigten, auch Auszubildende. Die Jugend- und Auszubildendenvertretung bringt ihre Anliegen gezielt ein.')],
    ('Ein 17-jähriger Auszubildender soll regelmäßig Lagerarbeiten erledigen, die mit seiner Ausbildung nichts zu tun haben, und nach dem Berufsschultag noch drei Stunden arbeiten. Beurteilen Sie beide Punkte und nennen Sie zwei Ansprechpartner.',
     'Nach dem Berufsbildungsgesetz dürfen nur Aufgaben übertragen werden, die dem Ausbildungszweck dienen. Nach dem Jugendarbeitsschutzgesetz darf er an einem Berufsschultag mit mehr als fünf Unterrichtsstunden einmal in der Woche nicht mehr beschäftigt werden (Regelung prüfen). Ansprechpartner: Ausbildungsverantwortliche, Jugend- und Auszubildendenvertretung, Betriebsrat, Ausbildungsberatung der Kammer.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Rechtsverstöße und leiten Handlungsmöglichkeiten ab. Überprüfbar über die Aufgabe.'),
     gk(6, 'gefoerdert', 'Die Lernenden lernen Wege kennen, an Entscheidungen im Betrieb mitzuwirken.')])

I_DATEN = idee(
    'Datensparsamkeit und Datenschutz im Kundenmanagement',
    'Die Klasse prüft einen Datensatz aus einem Kundenmanagementsystem auf Datenqualität, Datensparsamkeit und Informationspflichten, bereinigt ihn und diskutiert Chancen und Risiken digitaler Werkzeuge für Unternehmen, Kunden und Beschäftigte.',
    '2 UE', [1], [16, 9], ['Datenschutz und Chancen und Risiken digitaler Technologien'],
    'Welche Kundendaten braucht das Unternehmen wirklich, und wie schützt die Klasse die Rechte der Betroffenen?',
    ['Die Lernenden prüfen Kundendaten nach den Grundsätzen Datensparsamkeit und Zweckbindung.',
     'Die Lernenden bereinigen einen Datensatz und verbessern die Datenqualität.',
     'Die Lernenden beurteilen Chancen und Risiken digitaler Werkzeuge.'],
    ['Ich kann erklären, was Datensparsamkeit bedeutet.',
     'Ich kann überflüssige oder fehlerhafte Daten in einem Datensatz erkennen.',
     'Ich kann zwei Rechte von Betroffenen nennen.'],
    [ph('Einstieg', 10, 'Plenum', 'Ein Datensatz eines Geschäftskunden enthält neben Firmenanschrift auch Geburtsdatum, private Handynummer und Hobbys der Ansprechperson. Frage: Welche Daten braucht das Unternehmen?'),
     ph('Erarbeitung', 35, 'Partnerarbeit', 'Die Paare prüfen einen Beispieldatensatz in einer Tabellenkalkulation: Dubletten, fehlende Pflichtangaben, nicht benötigte personenbezogene Daten. Sie bereinigen ihn und dokumentieren, welche Daten sie aus welchem Grund löschen würden.'),
     ph('Diskussion', 30, 'Gruppenarbeit', 'Die Gruppen sammeln Chancen und Risiken digitaler Werkzeuge im Kundenmanagement für Unternehmen, Kunden und Beschäftigte (Effizienz, Personalisierung, Überwachung, Sicherheitsrisiken, Energiebedarf von Rechenzentren) und formulieren drei Regeln für den Umgang mit Kundendaten.'),
     ph('Sicherung', 15, 'Plenum', 'Die Klasse vergleicht die Regeln und hält die Rechte der Betroffenen (Auskunft, Berichtigung, Löschung) fest.')],
    ('Erarbeitung', 'Wie viele Datenfelder hat jedes Paar gelöscht, und warum?', 'Gibt es große Unterschiede, gemeinsam den Zweck der Datenverarbeitung klären.'),
    'Bereinigter Datensatz mit Begründung und drei Regeln für den Umgang mit Kundendaten.',
    None,
    (['Tabellenkalkulation'],
     ['Beispieldatensatz mit Fehlern und überflüssigen Angaben', 'Informationsblatt Grundsätze des Datenschutzes (aktuellen Stand prüfen)']),
    [fv('Mehr Daten sind immer besser für das Unternehmen.', 'Nicht benötigte Daten verursachen Aufwand und Risiken und verstoßen gegen den Grundsatz der Datensparsamkeit. Entscheidend ist die Qualität der benötigten Daten.'),
     fv('Daten von Geschäftskunden sind nicht geschützt.', 'Daten von Ansprechpersonen bei Geschäftskunden sind personenbezogene Daten und unterliegen dem Datenschutz.')],
    ('Ein Datensatz enthält: Firmenname, Anschrift, Ansprechperson, dienstliche E-Mail, Geburtsdatum der Ansprechperson, Familienstand, Zahlungsbedingungen. Entscheiden Sie begründet, welche Angaben für die Auftragsbearbeitung nötig sind, und nennen Sie zwei Rechte der Ansprechperson.',
     'Nötig: Firmenname, Anschrift, Ansprechperson, dienstliche E-Mail, Zahlungsbedingungen. Nicht nötig: Geburtsdatum, Familienstand (Datensparsamkeit, Zweckbindung). Rechte: Auskunft, Berichtigung, Löschung, Widerspruch.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken bei der Verarbeitung von Daten. Überprüfbar über die Aufgabe.'),
     gk(8, 'gefoerdert', 'Die Lernenden wägen Nutzen und Risiken digitaler Werkzeuge ab.')])

I_ANGEBOT = idee(
    'Angebot an Geschäftskunden mit nachhaltiger Alternative',
    'Die Lernenden bearbeiten eine Anfrage eines Geschäftskunden und erstellen ein Angebot, das neben dem angefragten Artikel eine nachhaltige Alternative oder Serviceleistung enthält (langlebiger Artikel, Mehrwegverpackung, Rücknahme). Im Verkaufsgespräch begründen sie die Alternative mit Kosten über die Nutzungsdauer und lassen die Entscheidung beim Kunden.',
    '3 UE', [1], [12], ['Mitverantwortung für Gesellschaft und Umwelt im Verkaufsprozess'],
    'Wie gestaltet die Klasse ein Angebot, das den Kunden überzeugt und zugleich eine umweltschonende Alternative anbietet?',
    ['Die Lernenden erstellen ein vollständiges Angebot mit Preisnachlässen, Liefer- und Zahlungsbedingungen.',
     'Die Lernenden vergleichen Artikel über die Nutzungsdauer (Anschaffung, Betrieb, Entsorgung).',
     'Die Lernenden führen ein Verkaufsgespräch und reagieren auf Einwände.'],
    ['Ich kann ein Angebot mit allen wesentlichen Bestandteilen erstellen.',
     'Ich kann die Kosten zweier Artikel über die Nutzungsdauer vergleichen.',
     'Ich kann eine Alternative anbieten, ohne den Kunden zu bedrängen.'],
    [ph('Einstieg', 15, 'Plenum', 'Anfrage eines Hotels: 500 Einweg-Wasserkocher für Gästezimmer zum günstigsten Preis. Frage: Was würde ein guter Großhändler antworten?'),
     ph('Vergleich', 35, 'Partnerarbeit', 'Die Paare vergleichen den angefragten Artikel mit einer langlebigeren Alternative nach Anschaffungspreis, Lebensdauer, Ersatzteilen, Garantie und Rücknahme und berechnen die Kosten je Nutzungsjahr (Beispielwerte).'),
     ph('Angebot', 45, 'Partnerarbeit', 'Die Paare erstellen ein Angebot mit beiden Varianten, Preisnachlässen, Liefer- und Zahlungsbedingungen, auf Wunsch auch auf Englisch.'),
     ph('Verkaufsgespräch', 30, 'Rollenspiel', 'In Dreiergruppen führen die Lernenden das Telefongespräch mit dem Einkäufer des Hotels, einschließlich Einwand „zu teuer“. Die beobachtende Person achtet auf Argumente und Respekt vor der Entscheidung des Kunden.'),
     ph('Sicherung', 10, 'Plenum', 'Die Klasse hält fest, wann eine Alternative für Kunde, Unternehmen und Umwelt ein Gewinn ist, und wann der Kunde begründet anders entscheidet.')],
    ('Vergleich', 'Welcher Artikel ist je Nutzungsjahr günstiger?', 'Bei Abweichungen gemeinsam die angenommene Lebensdauer prüfen.'),
    'Kostenvergleich, Angebot mit zwei Varianten und ein beobachtetes Verkaufsgespräch.',
    None,
    (['Textverarbeitung oder Unternehmenssoftware', 'Tabellenkalkulation'],
     ['Kundenanfrage', 'Artikeldaten mit Beispielwerten', 'Beobachtungsbogen']),
    [fv('Kunden wollen immer nur den niedrigsten Preis.', 'Geschäftskunden achten auch auf Haltbarkeit, Ausfallzeiten, Service und eigene Nachhaltigkeitsziele. Eine Alternative mit Begründung erleichtert ihnen die Entscheidung.'),
     fv('Eine teurere Alternative anzubieten ist unhöflich.', 'Eine sachliche Alternative mit Begründung ist Teil guter Beratung, solange der angefragte Artikel ebenfalls angeboten wird und der Kunde frei entscheidet.')],
    ('Artikel A kostet 18 € und hält im Durchschnitt zwei Jahre, Artikel B kostet 30 € und hält fünf Jahre, für B gibt es Ersatzteile (Beispielwerte). Berechnen Sie die Kosten je Nutzungsjahr und formulieren Sie zwei Sätze, mit denen Sie Artikel B im Gespräch anbieten.',
     'A: 18 € / 2 = 9 € je Jahr; B: 30 € / 5 = 6 € je Jahr. Zum Beispiel: Neben dem angefragten Modell biete ich Ihnen ein Gerät an, das im Durchschnitt fünf Jahre hält und repariert werden kann. Auf die Nutzungsdauer gerechnet sparen Sie damit etwa ein Drittel, und es fällt weniger Abfall an.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Preis, Nutzungsdauer und Umweltwirkung ab. Überprüfbar über die Aufgabe.'),
     gk(7, 'gefoerdert', 'Die Lernenden zeigen Kunden umweltschonende Möglichkeiten auf.')])

I_LIEFERANT = idee(
    'Lieferantenbewertung mit Nachhaltigkeitskriterien',
    'Die Klasse vergleicht Angebote aus dem Inland, der EU und einem Drittland mit Bezugskalkulation (Zoll, Incoterms, Fremdwährung) und Nutzwertanalyse. Die Nutzwertanalyse enthält Kriterien zu Transportweg, Verpackung, Umweltmanagement und Arbeitsbedingungen in der Lieferkette. Abschließend entwickelt die Klasse Kriterien für eine Lieferantenbewertung.',
    '4 UE', [1], [8, 12], ['Nachhaltiges Wirtschaften in der Beschaffung'],
    'Bei welchem Lieferanten bestellt die Klasse, wenn Preis, Zuverlässigkeit, Umwelt und Arbeitsbedingungen zählen?',
    ['Die Lernenden kalkulieren Bezugspreise auch mit Zoll, Incoterms und Fremdwährung.',
     'Die Lernenden führen eine Nutzwertanalyse mit ökonomischen, ökologischen und sozialen Kriterien durch.',
     'Die Lernenden entwickeln Kriterien für eine Lieferantenbewertung und reflektieren Optimierungsmöglichkeiten im Sinne der Nachhaltigkeit.'],
    ['Ich kann einen Bezugspreis mit Zoll und Währungsumrechnung berechnen.',
     'Ich kann Kriterien gewichten und eine Nutzwertanalyse durchführen.',
     'Ich kann begründen, wie sich die Entscheidung bei anderer Gewichtung ändert.'],
    [ph('Einstieg', 15, 'Plenum', 'Ein Großhändler für Arbeitskleidung benötigt 2000 Arbeitshosen. Drei Angebote liegen vor: Deutschland, Portugal, Bangladesch. Frage: Welche Informationen braucht der Einkauf außer dem Preis?'),
     ph('Bezugskalkulation', 55, 'Partnerarbeit', 'Die Paare berechnen die Bezugspreise (Rabatt, Skonto, Fracht nach Incoterms, Zoll beim Drittland, Umrechnung aus Fremdwährung) mit einer Tabellenkalkulation.'),
     ph('Nutzwertanalyse', 50, 'Gruppenarbeit', 'Die Gruppen gewichten Kriterien (Bezugspreis, Lieferzeit, Zuverlässigkeit, Transportweg, Verpackung, Umweltmanagement, Arbeitsbedingungen und Nachweise) und bewerten die Angebote. Jede Gruppe beginnt mit einer anderen Gewichtung. Die Lehrkraft gibt Hinweise zu gesetzlichen Sorgfaltspflichten in Lieferketten (aktuellen Stand prüfen).'),
     ph('Lieferantenbewertung', 40, 'Gruppenarbeit', 'Die Gruppen entwickeln einen Bewertungsbogen für bestehende Lieferanten mit höchstens acht Kriterien und Nachweisen (zum Beispiel Zertifikate, Audits, Lieferantenerklärung).'),
     ph('Sicherung', 20, 'Plenum', 'Die Klasse vergleicht die Ergebnisse und reflektiert, wie der Einkauf zur Nachhaltigkeit beitragen kann (Bündelung von Lieferungen, Mehrwegverpackung, langfristige Partnerschaften, Nachweise).')],
    ('Nutzwertanalyse', 'Welches Angebot liegt bei jeder Gruppe vorn?', 'Unterscheiden sich die Ergebnisse, gemeinsam die Gewichtungen vergleichen.'),
    'Bezugskalkulationen, Nutzwertanalysen und ein Bewertungsbogen für Lieferanten.',
    None,
    (['Tabellenkalkulation'],
     ['Drei Angebote mit Beispielwerten (Preise, Zollsatz, Wechselkurs)', 'Informationsblatt Siegel, Zertifikate und Sorgfaltspflichten in Lieferketten (aktuellen Stand prüfen)']),
    [fv('Ein Lieferant aus einem Drittland ist immer schlechter für Umwelt und Arbeitsbedingungen.', 'Das hängt vom einzelnen Lieferanten, vom Transportmittel und von Nachweisen ab. Pauschale Urteile nach Herkunftsland ersetzen keine Prüfung.'),
     fv('Für die Arbeitsbedingungen beim Hersteller ist der Händler nicht verantwortlich.', 'Unternehmen haben je nach Größe gesetzliche Sorgfaltspflichten in ihren Lieferketten. Unabhängig davon erwarten viele Kunden Nachweise über Arbeitsbedingungen.')],
    ('Angebot aus einem Drittland: 9,00 US-Dollar je Hose, FOB, Seefracht und Versicherung 0,60 € je Hose, Zoll 12 % auf den Zollwert (Warenwert plus Fracht und Versicherung), Wechselkurs 1 € = 1,08 US-Dollar (Beispielwerte). Berechnen Sie den Bezugspreis je Hose. Nennen Sie zwei Nachhaltigkeitskriterien für die Lieferantenbewertung und je einen Nachweis.',
     'Warenwert 9,00 / 1,08 ≈ 8,33 €; Zollwert 8,33 € + 0,60 € = 8,93 €; Zoll 12 % ≈ 1,07 €; Bezugspreis ≈ 10,00 €. Kriterien: Arbeitsbedingungen (Sozialaudit, Zertifikat), Umweltmanagement (Zertifikat), Verpackung (Angaben zu Mehrweg oder Recyclinganteil), Transportweg und Transportmittel.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Preis, Umwelt und Arbeitsbedingungen in einer Entscheidung ab. Überprüfbar über die Aufgabe.'),
     gk(12, 'gefoerdert', 'Die Lernenden setzen sich mit Arbeitsbedingungen in globalen Lieferketten auseinander.')])

I_RETOUREN = idee(
    'Retourenmanagement mit Aufbereitung und Wiederverkauf',
    'Die Klasse analysiert Retouren und Reklamationen eines Großhandelsunternehmens nach Ursachen und Kosten und entwickelt einen Ablauf, der zurückgesandte Waren möglichst aufbereitet, wiederverkauft oder dem Lieferanten zur Reparatur übergibt, statt sie zu entsorgen.',
    '3 UE', [2], [12], ['Ökologische und gesellschaftliche Verantwortung bei Kaufvertragsstörungen'],
    'Wie gestaltet die Klasse den Umgang mit Retouren so, dass Kosten sinken und möglichst wenig Ware entsorgt wird?',
    ['Die Lernenden ordnen Kaufvertragsstörungen und Rechtsfolgen zu.',
     'Die Lernenden werten Retourendaten nach Ursachen und Kosten aus.',
     'Die Lernenden entwickeln einen Ablauf für Retouren mit Prüfung, Aufbereitung, Wiederverkauf und Entsorgung.'],
    ['Ich kann Rechte bei Schlechtleistung unter Kaufleuten nennen, einschließlich Prüf- und Rügepflicht.',
     'Ich kann Retourenursachen aus Daten ermitteln.',
     'Ich kann einen Retourenablauf darstellen und begründen.'],
    [ph('Einstieg', 15, 'Plenum', 'Foto eines Retourenlagers mit Paletten voller zurückgesandter Ware. Frage: Was passiert mit dieser Ware, und was kostet das?'),
     ph('Recht', 30, 'Partnerarbeit', 'Die Paare ordnen Fälle der Schlechtleistung und Falschlieferung den Rechtsfolgen zu und beachten die Prüf- und Rügepflicht nach Handelsrecht.'),
     ph('Analyse', 35, 'Gruppenarbeit', 'Die Gruppen werten Retourendaten eines Quartals aus (Ursachen wie Transportschaden, Falschlieferung, Fehlbestellung, Mangel) und berechnen Kosten mit Beispielwerten.'),
     ph('Ablauf', 40, 'Gruppenarbeit', 'Die Gruppen entwickeln einen Ablauf für Retouren als Flussdiagramm: Prüfung, Entscheidung (wieder einlagern, aufbereiten, als B-Ware verkaufen, an Lieferant zur Reparatur, spenden, verwerten) und Maßnahmen zur Vermeidung (Verpackung, Kommissionierkontrolle, Beratung).'),
     ph('Sicherung', 15, 'Plenum', 'Die Gruppen stellen ihre Abläufe vor. Die Klasse hält fest, welche Maßnahmen zugleich Kosten senken und Ressourcen schonen.')],
    ('Analyse', 'Welche Ursache verursacht die meisten Retouren?', 'Wird nur die Häufigkeit genannt, gemeinsam auch die Kosten je Ursache betrachten.'),
    'Zuordnung der Rechtsfolgen, Auswertung der Retourendaten und ein Retourenablauf als Flussdiagramm.',
    None,
    (['Tabellenkalkulation', 'Handelsgesetzbuch und Bürgerliches Gesetzbuch (Auszüge)'],
     ['Retourendaten mit Beispielwerten', 'Fallkarten zu Kaufvertragsstörungen']),
    [fv('Zurückgesandte Ware ist Abfall.', 'Viele Retouren sind neuwertig oder lassen sich aufbereiten, reparieren oder als B-Ware verkaufen. Entsorgung ist meist die teuerste und ressourcenintensivste Lösung.'),
     fv('Unter Kaufleuten gelten dieselben Reklamationsfristen wie bei Verbrauchern.', 'Beim zweiseitigen Handelskauf muss der Käufer die Ware unverzüglich prüfen und Mängel unverzüglich rügen, sonst verliert er seine Rechte.')],
    ('Ein Kunde meldet drei Wochen nach Lieferung, dass 20 von 200 Kartons beschädigt waren, die Beschädigung war beim Auspacken erkennbar. Beurteilen Sie die Rechtslage nach Handelsrecht. Schlagen Sie für die beschädigten Waren zwei Möglichkeiten vor, die eine Entsorgung vermeiden.',
     'Offene Mängel müssen beim zweiseitigen Handelskauf unverzüglich gerügt werden. Nach drei Wochen ist die Rüge verspätet, Ansprüche bestehen grundsätzlich nicht mehr (Kulanz möglich). Möglichkeiten: Ware prüfen und neu verpacken, als B-Ware verkaufen, Reparatur über den Hersteller, Spende oder Verwertung von Teilen.'),
    [gk(10, 'gefoerdert', 'Die Gruppen entwickeln selbstständig einen Ablauf für Retouren.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Kosten, Rechtslage und Ressourcenschonung ab. Überprüfbar über die Aufgabe.')])

I_HANDEL = idee(
    'Handelsabkommen und Standards im Warenhandel mit Drittländern',
    'Die Klasse untersucht am Beispiel eines Handelsabkommens der EU, wie Zölle, Ursprungsregeln und Vereinbarungen zu Arbeits- und Umweltstandards den Warenhandel beeinflussen, und berechnet die Wirkung einer Zollpräferenz auf den Bezugspreis.',
    '2 UE', [3], [17, 8], ['Auswirkungen internationaler Handelsabkommen'],
    'Wie beeinflussen Handelsabkommen Preise, Absatzchancen und Standards im Warenhandel mit Drittländern?',
    ['Die Lernenden berechnen Einfuhrabgaben mit und ohne Zollpräferenz.',
     'Die Lernenden beschreiben Inhalte eines Handelsabkommens zu Zöllen, Ursprung und Standards.',
     'Die Lernenden beurteilen Auswirkungen auf Unternehmen, Beschäftigte und Umwelt aus verschiedenen Perspektiven.'],
    ['Ich kann den Einfluss einer Zollpräferenz auf den Bezugspreis berechnen.',
     'Ich kann erklären, wozu ein Ursprungsnachweis dient.',
     'Ich kann Auswirkungen eines Handelsabkommens aus zwei Perspektiven beschreiben.'],
    [ph('Einstieg', 10, 'Plenum', 'Ein Kunde fragt, warum dieselbe Ware aus zwei Ländern mit unterschiedlichen Einfuhrabgaben belegt wird.'),
     ph('Berechnung', 25, 'Partnerarbeit', 'Die Paare berechnen die Einfuhrabgaben für eine Sendung mit regulärem Zollsatz und mit Präferenzzollsatz und klären, welcher Ursprungsnachweis nötig ist.'),
     ph('Perspektiven', 40, 'Gruppenarbeit', 'Die Gruppen untersuchen anhand eines Informationsblatts ein Handelsabkommen der EU und beschreiben Auswirkungen aus der Sicht eines Importeurs, eines Herstellers im Partnerland, von Beschäftigten dort und der Umwelt. Sie prüfen, welche Vereinbarungen zu Arbeits- und Umweltstandards das Abkommen enthält.'),
     ph('Sicherung', 15, 'Plenum', 'Die Klasse stellt die Perspektiven gegenüber. Unterschiedliche Bewertungen bleiben nebeneinander stehen (Beutelsbacher Konsens).')],
    ('Berechnung', 'Wie hoch ist die Ersparnis durch die Zollpräferenz?', 'Bei Abweichungen gemeinsam den Zollwert prüfen.'),
    'Berechnung der Einfuhrabgaben und eine Gegenüberstellung der Perspektiven.',
    None,
    ([],
     ['Informationsblatt zu einem Handelsabkommen der EU (aktuellen Stand prüfen)', 'Beispielwerte für Zollsätze und Warenwert']),
    [fv('Freihandel nützt immer allen Beteiligten.', 'Handelsabkommen haben Gewinner und Verlierer, je nach Branche, Land und Gruppe. Die Auswirkungen werden unterschiedlich bewertet.'),
     fv('Handelsabkommen regeln nur Zölle.', 'Viele neuere Abkommen enthalten auch Regeln zu Ursprung, Normen, öffentlichen Aufträgen sowie Kapitel zu Arbeits- und Umweltstandards.')],
    ('Der Zollwert einer Sendung beträgt 40.000 €. Der reguläre Zollsatz liegt bei 8 %, mit Ursprungsnachweis nach einem Handelsabkommen bei 0 % (Beispielwerte). Berechnen Sie die Ersparnis und nennen Sie je eine mögliche Auswirkung des Abkommens für den Importeur und für Beschäftigte im Partnerland.',
     'Ersparnis 40.000 € · 8 % = 3200 €. Importeur: günstigerer Bezug, bessere Wettbewerbsfähigkeit. Beschäftigte im Partnerland: mehr Arbeitsplätze in der Exportindustrie, Arbeitsbedingungen hängen von Umsetzung und Kontrolle der Standards ab.'),
    [gk(1, 'ueberpruefbar', 'Die Lernenden beziehen internationale Rahmenbedingungen in ihre Entscheidungen ein. Überprüfbar über die Aufgabe.'),
     gk(11, 'gefoerdert', 'Die Lernenden nehmen die Perspektive von Beschäftigten im Partnerland ein.')])

I_MARKETING = idee(
    'Nachhaltigkeit im Marketingkonzept eines Großhandelsunternehmens',
    'Die Klasse entwickelt Bausteine eines Marketingkonzepts für Geschäftskunden, die auf nachhaltige Sortimentsbereiche und Serviceleistungen setzen (Rücknahmesystem, Mehrwegverpackung, Beratung zu Energieeffizienz). Sie prüft geplante Werbeaussagen auf die Grenzen des Wettbewerbsrechts.',
    '3 UE', [2, 3], [12], ['Produkt-, Sortiments- und Kommunikationspolitik'],
    'Wie gewinnt die Klasse Geschäftskunden mit nachhaltigen Sortimenten und Serviceleistungen, ohne mehr zu versprechen, als sie belegen kann?',
    ['Die Lernenden leiten Marketingziele aus einer Marktanalyse ab.',
     'Die Lernenden entwickeln Maßnahmen der Produkt-, Sortiments- und Kommunikationspolitik mit Nachhaltigkeitsbezug.',
     'Die Lernenden prüfen Werbeaussagen auf Belegbarkeit und wettbewerbsrechtliche Grenzen.'],
    ['Ich kann ein Marketingziel aus Marktdaten ableiten.',
     'Ich kann eine Serviceleistung mit Kundennutzen begründen.',
     'Ich kann eine Umweltaussage auf Irreführung prüfen.'],
    [ph('Einstieg', 15, 'Plenum', 'Ausschnitt einer Ausschreibung eines Geschäftskunden, die Nachweise zu Verpackung und Umweltmanagement verlangt. Frage: Was bedeutet das für das Marketing eines Großhändlers?'),
     ph('Analyse', 30, 'Gruppenarbeit', 'Die Gruppen werten Marktdaten und Kundenanfragen aus (Beispieldaten) und formulieren zwei Marketingziele.'),
     ph('Maßnahmen', 50, 'Gruppenarbeit', 'Die Gruppen entwickeln Maßnahmen: Sortimentserweiterung, Serviceleistungen (Rücknahme, Mehrweg, Beratung), Kommunikation (Fachmesse, Kundenmailing, Webseite) mit Budget. Sie formulieren drei Werbeaussagen und prüfen sie mit einem Informationsblatt zum Gesetz gegen den unlauteren Wettbewerb und zu Regeln für Umweltaussagen.'),
     ph('Präsentation', 30, 'Plenum', 'Die Gruppen präsentieren ihre Konzeptbausteine und nehmen Stellung zu Rückfragen. Die Klasse prüft die Werbeaussagen gemeinsam auf Belege.'),
     ph('Sicherung', 10, 'Plenum', 'Die Klasse hält Kriterien für glaubwürdige Nachhaltigkeitskommunikation fest.')],
    ('Maßnahmen', 'Welche Werbeaussage hat jede Gruppe geändert, und warum?', 'Hat keine Gruppe etwas geändert, gemeinsam eine Aussage auf Belege prüfen.'),
    'Marketingziele, Maßnahmen mit Budget und geprüfte Werbeaussagen.',
    None,
    (['Präsentationssoftware'],
     ['Marktdaten und Kundenanfragen mit Beispielwerten', 'Informationsblatt UWG und Regeln für Umweltaussagen (aktuellen Stand prüfen)']),
    [fv('Nachhaltigkeit spielt im Geschäft zwischen Unternehmen keine Rolle.', 'Viele Unternehmen haben eigene Nachhaltigkeitsziele und Berichtspflichten und fragen deshalb bei Lieferanten Nachweise ab.'),
     fv('Allgemeine Umweltaussagen sind ungefährlich.', 'Unbelegte allgemeine Umweltaussagen können irreführend und wettbewerbswidrig sein. Belegbare, konkrete Angaben sind glaubwürdiger.')],
    ('Ein Großhändler möchte mit „Wir sind der grüne Partner für Ihr Unternehmen“ werben. Beurteilen Sie die Aussage und formulieren Sie eine belegbare Alternative mit einer Serviceleistung.',
     'Die Aussage ist allgemein und ohne Beleg, sie kann irreführend sein. Alternative zum Beispiel: Wir liefern Ihre Bestellung in Mehrwegboxen und nehmen sie bei der nächsten Lieferung kostenlos zurück. Im letzten Jahr haben wir so 12 Tonnen Kartonage eingespart (Zahl belegen).'),
    [gk(9, 'ueberpruefbar', 'Die Lernenden reflektieren Leitbilder in der Unternehmenskommunikation. Überprüfbar über die Aufgabe.'),
     gk(5, 'gefoerdert', 'Die Gruppen entwickeln gemeinsam ein Konzept und stimmen Maßnahmen und Budget ab.')])

I_LAGER = idee(
    'Unfallprävention im Lager eines Großhandelsunternehmens',
    'Die Klasse untersucht typische Unfallgefahren im Großhandelslager (Flurförderzeuge, Regale, Lasten, Verkehrswege), ordnet Sicherheits- und Gesundheitsschutzkennzeichnung zu und prüft einen Lagerbereich mit einer Checkliste. Wer möchte, vergleicht mit der Unfallprävention im eigenen Betrieb.',
    '2 UE', [], [3, 8], ['Arbeitsschutz und Unfallprävention im Lager'],
    'Wie gestaltet die Klasse Abläufe im Lager so, dass niemand verletzt wird?',
    ['Die Lernenden erkennen Unfallgefahren im Lager und ordnen Schutzmaßnahmen zu.',
     'Die Lernenden deuten Sicherheits- und Gesundheitsschutzkennzeichen.',
     'Die Lernenden beschreiben Aufgaben der Berufsgenossenschaft.'],
    ['Ich kann vier Unfallgefahren im Lager nennen.',
     'Ich kann Verbots-, Warn-, Gebots- und Rettungszeichen unterscheiden.',
     'Ich kann einen Lagerbereich mit einer Checkliste prüfen.'],
    [ph('Einstieg', 10, 'Plenum', 'Kurzbericht über einen Unfall mit einem Gabelstapler im Lager (Beispiel). Frage: Was hätte den Unfall verhindert?'),
     ph('Erarbeitung', 30, 'Partnerarbeit', 'Die Paare ordnen Sicherheitskennzeichen zu und erarbeiten Regeln für Flurförderzeuge, Regale, Verkehrswege, Heben und Tragen sowie die Aufgaben der Berufsgenossenschaft.'),
     ph('Prüfung', 35, 'Gruppenarbeit', 'Die Gruppen prüfen einen Lagerbereich (Schule oder Fotos, freiwillig aus den Betrieben) mit einer Checkliste und schlagen Maßnahmen vor.'),
     ph('Sicherung', 15, 'Plenum', 'Die Klasse hält die wichtigsten Regeln fest und klärt, wem Mängel und Beinaheunfälle gemeldet werden.')],
    ('Prüfung', 'Jede Gruppe nennt den schwerwiegendsten Mangel.', 'Werden nur Ordnungsmängel genannt, gemeinsam nach Gefahren durch Fahrzeuge und herabfallende Lasten suchen.'),
    'Zuordnung der Sicherheitskennzeichen, ausgefüllte Checkliste und Regeln für das Lager.',
    None,
    ([],
     ['Übersicht Sicherheits- und Gesundheitsschutzkennzeichen', 'Checkliste Lager', 'Fotos von Lagerbereichen']),
    [fv('Unfälle im Lager passieren nur Ungeübten.', 'Auch erfahrene Beschäftigte verunglücken, oft durch Routine, Zeitdruck oder schlechte Organisation. Prävention setzt deshalb bei Abläufen und Gestaltung an.'),
     fv('Für Arbeitsschutz ist nur der Arbeitgeber zuständig.', 'Der Arbeitgeber trägt die Verantwortung, Beschäftigte müssen die Regeln beachten, Schutzausrüstung nutzen und Mängel melden.')],
    ('Nennen Sie vier Gefahren im Lager eines Großhandelsunternehmens und je eine Maßnahme. Erklären Sie die Bedeutung eines blauen runden Schilds und eines grünen rechteckigen Schilds.',
     'Zum Beispiel: Zusammenstoß mit Gabelstapler (getrennte Verkehrswege, Spiegel), herabfallende Lasten (Regalprüfung, Lastgrenzen), Stolpern (freie Wege), Rückenbelastung (Hilfsmittel, richtige Hebetechnik). Blau rund: Gebotszeichen. Grün rechteckig: Rettungszeichen.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefährdungen und leiten Maßnahmen ab. Überprüfbar über die Aufgabe.'),
     gk(5, 'gefoerdert', 'Die Gruppen prüfen gemeinsam und einigen sich auf Maßnahmen.')])

I_INT_TRANSPORT = idee(
    'Verkehrsträger im internationalen Warentransport nach Kosten und Emissionen vergleichen',
    'Die Klasse vergleicht für eine Sendung aus Asien Seefracht, Bahn und Luftfracht nach Kosten, Laufzeit, Risiken und Treibhausgasemissionen mit Beispielwerten und entscheidet unter Berücksichtigung von Liefertermin und Kapitalbindung.',
    '4 UE', [3, 7], [9, 13], ['Ökonomische und ökologische Aspekte bei internationalen Transporten'],
    'Welche Transportlösung wählt die Klasse für eine internationale Sendung, wenn Kosten, Termin und Klima zählen?',
    ['Die Lernenden vergleichen Verkehrsträger nach Kosten, Laufzeit, Risiken und Emissionen.',
     'Die Lernenden berechnen Emissionen einer Sendung mit Emissionsfaktoren.',
     'Die Lernenden begründen eine Transportentscheidung und benennen Zielkonflikte.'],
    ['Ich kann Emissionen aus Gewicht, Entfernung und Emissionsfaktor berechnen.',
     'Ich kann Kapitalbindung durch längere Laufzeit abschätzen.',
     'Ich kann eine Transportentscheidung ökonomisch und ökologisch begründen.'],
    [ph('Einstieg', 15, 'Plenum', 'Ein Kunde benötigt 12 Tonnen Elektronikbauteile aus China, Liefertermin in acht Wochen. Frage: Schiff, Bahn oder Flugzeug?'),
     ph('Vergleich', 55, 'Gruppenarbeit', 'Die Gruppen vergleichen die drei Verkehrsträger mit Beispielwerten (Frachtkosten, Laufzeit, Versicherung, Risiken) und berechnen die Emissionen (Tonnen mal Kilometer mal Emissionsfaktor) sowie die Kapitalbindungskosten durch die Laufzeit.'),
     ph('Entscheidung', 45, 'Gruppenarbeit', 'Die Gruppen entscheiden mit einer Nutzwertanalyse und berücksichtigen Incoterms, Dokumente und Transportversicherung. Sie prüfen, ob eine frühere Bestellung den Wechsel auf einen emissionsärmeren Verkehrsträger ermöglicht.'),
     ph('Präsentation', 45, 'Plenum', 'Die Gruppen präsentieren ihre Entscheidung. Die Klasse diskutiert Zielkonflikte (Termintreue, Kosten, Klima) und wann Luftfracht gerechtfertigt sein kann.'),
     ph('Sicherung', 20, 'Einzelarbeit', 'Die Lernenden notieren drei Regeln für die Planung internationaler Transporte unter ökonomischen und ökologischen Aspekten.')],
    ('Vergleich', 'Um welchen Faktor unterscheiden sich die Emissionen von Luft- und Seefracht?', 'Bei Abweichungen gemeinsam die Einheiten (Tonnenkilometer, Gramm je Tonnenkilometer) prüfen.'),
    'Vergleichstabelle der Verkehrsträger mit Emissionsberechnung, begründete Entscheidung und Planungsregeln.',
    None,
    (['Tabellenkalkulation'],
     ['Beispielwerte für Frachtkosten, Laufzeiten, Entfernungen und Emissionsfaktoren (aktuell prüfen)', 'Vorlage Nutzwertanalyse']),
    [fv('Der Transport per Schiff ist wegen der langen Strecke besonders klimaschädlich.', 'Bezogen auf Tonnenkilometer verursacht Seefracht meist deutlich weniger Emissionen als Luftfracht und oft auch weniger als der Lkw.'),
     fv('Die günstigste Fracht ist die wirtschaftlichste Lösung.', 'Laufzeit, Kapitalbindung, Risiken und Termintreue gehören zur wirtschaftlichen Bewertung.')],
    ('Eine Sendung von 12 t wird über 19.000 km per Seefracht oder über 9.000 km per Luftfracht transportiert. Die Emissionsfaktoren betragen 10 g CO₂e je Tonnenkilometer (See) und 600 g CO₂e je Tonnenkilometer (Luft) (Beispielwerte). Berechnen Sie die Emissionen beider Varianten und nennen Sie eine Maßnahme, mit der der Einkauf Luftfracht vermeiden kann.',
     'See: 12 · 19.000 · 10 g = 2.280.000 g ≈ 2,3 t CO₂e. Luft: 12 · 9.000 · 600 g = 64.800.000 g ≈ 64,8 t CO₂e. Maßnahme: frühzeitige Bestellung, Sicherheitsbestand, bessere Bedarfsplanung mit dem Kunden.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden planen vorausschauend und vergleichen Folgen von Transportentscheidungen. Überprüfbar über die Aufgabe.'),
     gk(8, 'gefoerdert', 'Die Lernenden wägen Termin, Kosten und Klimawirkung ab.')])

I_SORTIMENT = idee(
    'Deckungsbeitrag und Nachhaltigkeit bei der Sortimentsbereinigung',
    'Die Klasse berechnet Deckungsbeiträge für Warengruppen und prüft, welche Artikel aus dem Sortiment genommen werden könnten. Sie ergänzt die Entscheidung um Kriterien wie Kundenbindung, Ergänzungsfunktion und Nachhaltigkeitsmerkmale und erläutert das Ergebnis der Geschäftsleitung.',
    '2 UE', [3, 8], [12], ['Sortimentsoptimierung mit der Deckungsbeitragsrechnung'],
    'Welche Artikel behält die Klasse im Sortiment, wenn sie nach Deckungsbeitrag und nach Nachhaltigkeit urteilt?',
    ['Die Lernenden berechnen Deckungsbeiträge I und II für Warengruppen.',
     'Die Lernenden beurteilen eine Sortimentsbereinigung mit quantitativen und qualitativen Kriterien.',
     'Die Lernenden formulieren eine begründete Empfehlung.'],
    ['Ich kann Deckungsbeiträge berechnen und deuten.',
     'Ich kann zwei qualitative Gründe nennen, einen Artikel mit niedrigem Deckungsbeitrag zu behalten.',
     'Ich kann eine Empfehlung für die Geschäftsleitung formulieren.'],
    [ph('Einstieg', 10, 'Plenum', 'Die Geschäftsleitung möchte die Warengruppe mit dem geringsten Deckungsbeitrag auslisten. Es handelt sich um Mehrwegverpackungen für Gastronomiekunden. Frage: Was sollte vor der Entscheidung geprüft werden?'),
     ph('Berechnung', 35, 'Partnerarbeit', 'Die Paare berechnen für vier Warengruppen Deckungsbeiträge I und II aus Beispielwerten und bilden eine Rangfolge.'),
     ph('Bewertung', 30, 'Gruppenarbeit', 'Die Gruppen ergänzen die Rangfolge um qualitative Kriterien (Kundenbindung, Verbundkäufe, Zukunftsmarkt, Nachhaltigkeitsziele des Unternehmens und der Kunden) und formulieren eine Empfehlung.'),
     ph('Sicherung', 15, 'Plenum', 'Die Gruppen tragen ihre Empfehlungen vor. Die Klasse hält fest, wann die Deckungsbeitragsrechnung allein nicht ausreicht.')],
    ('Berechnung', 'Welche Warengruppe hat den niedrigsten Deckungsbeitrag II?', 'Bei Abweichungen gemeinsam die Zuordnung der fixen Kosten prüfen.'),
    'Deckungsbeitragsrechnung und eine begründete Empfehlung zur Sortimentsbereinigung.',
    None,
    (['Tabellenkalkulation'],
     ['Daten zu vier Warengruppen mit Beispielwerten']),
    [fv('Ein Artikel mit niedrigem Deckungsbeitrag schadet dem Unternehmen.', 'Solange der Deckungsbeitrag positiv ist, trägt der Artikel zur Deckung der Fixkosten bei. Er kann zudem Kunden binden und Verbundkäufe auslösen.'),
     fv('Nachhaltige Artikel lohnen sich wirtschaftlich nicht.', 'Das hängt von Nachfrage, Kalkulation und Kundenbindung ab. Eine Entscheidung braucht Zahlen und qualitative Kriterien.')],
    ('Warengruppe M: Umsatz 120.000 €, variable Kosten 96.000 €, warengruppenfixe Kosten 18.000 €. Berechnen Sie Deckungsbeitrag I und II. Nennen Sie zwei Gründe, die Warengruppe trotz des geringen Deckungsbeitrags zu behalten.',
     'DB I = 120.000 € − 96.000 € = 24.000 €; DB II = 24.000 € − 18.000 € = 6.000 €. Gründe: positiver Beitrag zu den Fixkosten, Kundenbindung, Verbundkäufe, steigende Nachfrage, passt zu Nachhaltigkeitszielen von Unternehmen und Kunden.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Wirtschaftlichkeit und Nachhaltigkeit ab. Überprüfbar über die Aufgabe.'),
     gk(2, 'gefoerdert', 'Die Lernenden schätzen künftige Entwicklungen der Nachfrage ab.')])

I_PROJEKT = idee(
    'Projektidee mit Nachhaltigkeitsbezug entwickeln und planen',
    'Die Klasse entwickelt im Team Projektideen, die im Ausbildungsunternehmen oder in der Schule wirken, zum Beispiel weniger Verpackungsabfall im Versand, Mehrwegsystem mit Kunden oder ein Energiesparprojekt im Lager. Sie formuliert messbare Projektziele, einen Projektstrukturplan und einen Ablaufplan und stellt die Planung Außenstehenden vor.',
    '4 UE', [1, 3], [12, 4], ['Projektidee und Projektziele'],
    'Welches Projekt plant die Klasse, das im Unternehmen oder in der Schule wirkt, und woran messen sie den Erfolg?',
    ['Die Lernenden entwickeln mit Kreativitätstechniken Projektideen.',
     'Die Lernenden formulieren messbare Projektziele nach SMART und einen Projektauftrag.',
     'Die Lernenden erstellen Projektstrukturplan, Ablaufplan mit Meilensteinen und Kostenplan.'],
    ['Ich kann ein Projektziel nach SMART formulieren.',
     'Ich kann einen Projektstrukturplan mit Arbeitspaketen erstellen.',
     'Ich kann die Projektplanung adressatengerecht präsentieren.'],
    [ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft stellt die Aufgabe: Ein Projekt soll in drei Monaten im Ausbildungsunternehmen oder in der Schule etwas verbessern. Beispiele aus früheren Lernfeldern (Beschaffung, Retouren, Transporte) werden in Erinnerung gerufen.'),
     ph('Ideen', 30, 'Gruppenarbeit', 'Die Gruppen sammeln mit Brainstorming und Mindmap Ideen und wählen eine aus. Kriterien: umsetzbar, messbar, mit erkennbarem Nutzen für Umwelt, Menschen oder Wirtschaftlichkeit.'),
     ph('Ziele und Auftrag', 40, 'Gruppenarbeit', 'Die Gruppen formulieren Projektziele nach SMART, eine einfache Projekt Scorecard und einen Projektauftrag mit Rahmenbedingungen.'),
     ph('Planung', 60, 'Gruppenarbeit', 'Die Gruppen erstellen Projektstrukturplan, Gantt-Diagramm mit Meilensteinen und Kostenplan, auch digital.'),
     ph('Präsentation', 30, 'Plenum', 'Die Gruppen stellen ihre Planung vor, auf Wunsch vor Gästen aus der Schulleitung oder den Betrieben, und erhalten Rückmeldung zu Zielen und Umsetzbarkeit.'),
     ph('Sicherung', 5, 'Einzelarbeit', 'Die Lernenden notieren den nächsten Schritt für die Durchführung.')],
    ('Ziele und Auftrag', 'Jede Gruppe liest ein Projektziel vor. Ist es messbar und terminiert?', 'Fehlt eine Messgröße, gemeinsam überlegen, woran der Erfolg erkennbar wäre.'),
    'Projektauftrag, Projektstrukturplan, Ablaufplan mit Meilensteinen und Kostenplan.',
    ['Schulleitung oder Ausbildungsunternehmen', 'Die Gruppen stellen ihre Projektplanung, wenn sie möchten, der Schulleitung oder den Ausbildungsverantwortlichen vor und setzen sie im weiteren Verlauf des Lernfelds um. Die Entscheidung über die Umsetzung im Betrieb bleibt beim Betrieb.'],
    (['Präsentationssoftware', 'Software für Projektplanung oder Tabellenkalkulation'],
     ['Vorlagen Projektauftrag, Projektstrukturplan und Projekt Scorecard', 'Absprache mit möglichen Gästen']),
    [fv('Ein Projekt mit Nachhaltigkeitsbezug muss groß sein, um etwas zu bewirken.', 'Kleine, gut geplante Projekte mit messbaren Zielen können spürbare Wirkung haben und lassen sich übertragen.'),
     fv('Projektziele sind dasselbe wie Aufgaben.', 'Ziele beschreiben den angestrebten Zustand mit Messgröße und Termin. Aufgaben und Arbeitspakete beschreiben den Weg dorthin.')],
    ('Formulieren Sie für das Projekt „Weniger Verpackungsabfall im Versand“ ein Projektziel nach SMART und drei Arbeitspakete mit Verantwortlichkeit.',
     'Zum Beispiel: Bis zum 30. Juni sinkt der Verbrauch an Füllmaterial im Versand um 30 Prozent gegenüber dem Vorquartal, gemessen an der Einkaufsmenge. Arbeitspakete: Ist-Analyse der Verpackungen (Team A), Test passender Kartongrößen mit Lieferant (Team B), Schulung der Kommissionierung und Auswertung (Team C).'),
    [gk(5, 'gefoerdert', 'Die Lernenden planen ein Vorhaben im Team.'),
     gk(10, 'gefoerdert', 'Die Lernenden planen ein eigenes Projekt mit Zielen, Meilensteinen und Ressourcen.')])

I_TOUR = idee(
    'Tourenplanung und Verkehrsmittelwahl unter nachhaltigen Gesichtspunkten',
    'Die Klasse plant für den Werkverkehr eine Auslieferungstour, vergleicht sie mit dem Versand über Spediteur oder Bahn nach Kosten und Emissionen und prüft Verpackungen auf transport- und umweltgerechte Gestaltung. Abschließend reflektiert sie die Entscheidungen und diskutiert Alternativen.',
    '4 UE', [11], [9, 12, 13], ['Umweltgerechtes Verpacken und nachhaltige Transportentscheidungen'],
    'Wie plant die Klasse Auslieferungen so, dass Kosten, Termine und Emissionen in einem guten Verhältnis stehen?',
    ['Die Lernenden planen eine Tour im Werkverkehr und berechnen Kosten und Emissionen.',
     'Die Lernenden vergleichen Werkverkehr, Spediteur und Bahn.',
     'Die Lernenden verpacken Waren art-, transport- und umweltgerecht.'],
    ['Ich kann eine Tour mit kurzer Strecke planen.',
     'Ich kann Kosten und Emissionen zweier Versandarten vergleichen.',
     'Ich kann zwei Merkmale umweltgerechter Transportverpackung nennen.'],
    [ph('Einstieg', 15, 'Plenum', 'Ein Lkw des Unternehmens fährt täglich sechs Kunden an, oft halb leer. Frage: Was lässt sich verbessern?'),
     ph('Tourenplanung', 50, 'Partnerarbeit', 'Die Paare planen mit einer Karte und Entfernungstabelle eine Tour für sechs Kunden, berechnen Strecke, Kosten und Emissionen (Beispielwerte) und vergleichen mit der bisherigen Reihenfolge.'),
     ph('Vergleich', 45, 'Gruppenarbeit', 'Die Gruppen vergleichen für eine Fernsendung Werkverkehr, Spediteur mit Sammelgut und kombinierten Verkehr mit der Bahn nach Kosten, Laufzeit, Auslastung und Emissionen und nutzen dabei Angaben einer Frachtenbörse.'),
     ph('Verpackung', 30, 'Gruppenarbeit', 'Die Gruppen prüfen Transportverpackungen auf Schutz, Ladungssicherung, Material, Mehrweg und Rückführung und schlagen Verbesserungen vor.'),
     ph('Sicherung', 40, 'Plenum', 'Die Gruppen stellen Ergebnisse vor. Die Klasse reflektiert die Entscheidungen unter nachhaltigen Gesichtspunkten und diskutiert Alternativen (Bündelung von Lieferungen, feste Liefertage mit Kunden, Mehrwegsysteme).')],
    ('Tourenplanung', 'Wie viele Kilometer spart die neue Tour gegenüber der bisherigen?', 'Bei Abweichungen gemeinsam die Reihenfolge der Kunden auf der Karte prüfen.'),
    'Tourenplan mit Kosten und Emissionen, Vergleich der Versandarten und Vorschläge zur Transportverpackung.',
    None,
    (['Karte oder Routenplaner', 'Tabellenkalkulation'],
     ['Kundenadressen und Entfernungstabelle', 'Beispielwerte für Kosten und Emissionsfaktoren (aktuell prüfen)', 'Beispiele für Transportverpackungen']),
    [fv('Der eigene Lkw ist immer günstiger als ein Spediteur.', 'Bei geringer Auslastung oder langen Leerfahrten kann Sammelgut über einen Spediteur günstiger sein und weniger Emissionen verursachen.'),
     fv('Mehr Verpackung ist immer sicherer.', 'Passende Verpackung und gute Ladungssicherung schützen besser als viel Füllmaterial und sparen Material und Kosten.')],
    ('Die bisherige Tour ist 140 km lang, die neu geplante 110 km. Der Lkw verbraucht 25 l Diesel je 100 km, 1 l Diesel verursacht etwa 2,6 kg CO₂ und kostet 1,60 € (Beispielwerte). Berechnen Sie die tägliche Einsparung an Kraftstoffkosten und CO₂ und nennen Sie eine weitere Maßnahme, um die Auslastung zu erhöhen.',
     'Einsparung 30 km · 0,25 l = 7,5 l; Kosten 7,5 l · 1,60 € = 12 € je Tag; CO₂ 7,5 l · 2,6 kg = 19,5 kg je Tag. Maßnahme: feste Liefertage mit Kunden, Bündelung von Bestellungen, Rückladungen über Frachtenbörse.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden planen vorausschauend und vergleichen Folgen von Transportentscheidungen. Überprüfbar über die Aufgabe.'),
     gk(3, 'gefoerdert', 'Die Lernenden verbinden Logistik, Kostenrechnung und Umweltwirkungen.')])

# ------------------------------------------------------------ Lernfelder

K_LF4 = 'Werteströme aus Geschäftsprozessen erfassen und ordnungsgemäß dokumentieren, Belege buchen, Umsatzsteuer berücksichtigen und Auswirkungen auf Vermögens- und Erfolgslage bewerten.'
JG10 = [
    lf(4, 'Werteströme erfassen und dokumentieren', '10', 'ksk', 80, '8', K_LF4, [], [], 'Kein Bezug zu nachhaltiger Entwicklung im Plantext gefunden.'),
    lf(1, 'Das Unternehmen präsentieren und die eigene Rolle mitgestalten', '10', 'bup', 80, '9',
       'Das Unternehmen adressatengerecht präsentieren, die eigene Rolle im Betrieb selbstverantwortlich wahrnehmen und mitgestalten, Rechte und Pflichten in Ausbildung und Arbeitsverhältnis klären.',
       [bz('explizit', 'Ökonomische, ökologische und soziale Zielsetzungen', 'Sie verschaffen sich einen Überblick über ökonomische, ökologische und soziale Zielsetzungen des Unternehmens […] und respektieren gesellschaftliche, ökonomische und ökologische Anforderungen an ihre Berufsrolle.', 'LPR S. 9, Zielformulierung Absatz 2 und 6', [8, 12], zitat=True),
        bz('direkt', 'Rechte und Pflichten in Ausbildung und Arbeitsverhältnis', 'Die Schülerinnen und Schüler setzen sich mit Aufgaben, Rechten und Pflichten im dualen System und im Arbeitsverhältnis auseinander (Berufsbildungsgesetz, Jugendarbeitsschutzgesetz, Tarifrecht, betriebliche Mitbestimmung, Unfallverhütungsvorschrift) und machen sich mit ihrer Entgeltabrechnung vertraut. Im Umgang miteinander zeigen sie, auch im Sinne des inklusiven Gedankens, Kooperationsbereitschaft und Wertschätzung.', 'LPR S. 9, Zielformulierung Absatz 1 und 5', [8, 10])],
       [I_ZIELE, I_RECHTE]),
    lf(9, 'Geschäftsprozesse mit digitalen Werkzeugen unterstützen', '10', 'bup', 40, '10',
       'Werkzeuge der Informations- und Kommunikationstechnologie zur Unterstützung der Geschäftsprozesse anwenden, Daten unter Beachtung von Datenschutz und Datensicherheit verarbeiten und auswerten, Sicherheitsrisiken bewerten.',
       [bz('indirekt', 'Datenschutz und Chancen und Risiken digitaler Technologien', 'Die Schülerinnen und Schüler beachten grundlegende Aspekte des Datenschutzes (Datensparsamkeit, Informationspflichten, Betroffenenrechte) und betrachten Chancen und Risiken digitaler Technologien für ihr zukünftiges Handeln. Daran lassen sich Persönlichkeitsrechte und Folgen der Digitalisierung für Gesellschaft und Umwelt anschließen.', 'LPR S. 10, Zielformulierung Absatz 3 und 8', [16, 9])],
       [I_DATEN], BLOCK11),
    lf(2, 'Aufträge kundenorientiert bearbeiten', '10', 'gah', 80, '11',
       'Den Verkauf von Waren und Dienstleistungen gesetzeskonform, kundenorientiert und unter Berücksichtigung der Unternehmensziele abwickeln, Angebote erstellen, Verkaufsgespräche führen und Kaufverträge abschließen.',
       [bz('explizit', 'Mitverantwortung für Gesellschaft und Umwelt im Verkaufsprozess', 'Die Schülerinnen und Schüler bewerten und optimieren den Verkaufsprozess, auch unter dem Aspekt der Kundenzufriedenheit und -bindung. Dabei sind sie sich ihrer Mitverantwortung für die Gesellschaft und Umwelt bewusst.', 'LPR S. 11, Zielformulierung Absatz 8', [12], zitat=True)],
       [I_ANGEBOT]),
    lf(3, 'Beschaffungsprozesse durchführen', '10', 'gah', 80, '12',
       'Beschaffungsprozesse planen, steuern und durchführen, Bedarf ermitteln, Bezugsquellen und Angebote vergleichen, auch aus der EU und aus Drittländern, Lieferanten bewerten.',
       [bz('explizit', 'Nachhaltiges Wirtschaften in der Beschaffung', 'Unter dem Aspekt des nachhaltigen Wirtschaftens ermitteln sie den betrieblichen Beschaffungsbedarf und gestalten das Sortiment. […] Sie reflektieren ihr eigenes Handeln im Beschaffungsprozess in Bezug auf Optimierungsmöglichkeiten im Sinne der Nachhaltigkeit.', 'LPR S. 12, Zielformulierung Absatz 2 und 9', [8, 12], zitat=True)],
       [I_LIEFERANT]),
    lf(5, 'Kaufverträge erfüllen', '10', 'gah', 40, '13',
       'Kaufverträge mit Kunden und Lieferanten rechtskräftig erfüllen, Kaufvertragsstörungen unternehmens- und kundenorientiert bearbeiten, Zahlungen überwachen.',
       [bz('explizit', 'Ökologische und gesellschaftliche Verantwortung bei Kaufvertragsstörungen', 'Sie bewerten und optimieren die Einkaufs- und Verkaufsprozesse hinsichtlich ihrer Wirtschaftlichkeit und reflektieren ihre ökologische und gesellschaftliche Verantwortung im Rahmen dieser Prozesse.', 'LPR S. 13, Zielformulierung Absatz 6; Absatz 4: Retourenmanagement', [12], zitat=True)],
       [I_RETOUREN], BLOCK11),
    lf(7, 'Außenhandelsgeschäfte anbahnen', '10', 'gah', 40, '14',
       'Geschäfte mit Partnern aus EU- und Drittländern anbahnen, Risiken und Absicherungen analysieren, Dokumente und Zollanmeldung vorbereiten, internationale Rechtsnormen und Lieferbedingungen berücksichtigen.',
       [bz('indirekt', 'Auswirkungen internationaler Handelsabkommen', 'Sie reflektieren die Auswirkungen internationaler Handelsabkommen auf den Warenhandel mit EU- und Drittländern und beachten interkulturelle Rahmenbedingungen. Daran lassen sich Arbeits- und Umweltstandards im internationalen Handel anschließen.', 'LPR S. 14, Zielformulierung Absatz 1 und 6', [17, 8])],
       [I_HANDEL], BLOCK11),
]

K_LF8 = 'Erfasste Werteströme aufbereiten, Jahresabschluss erstellen und analysieren, Vermögen und Schulden bewerten und die wirtschaftliche Lage mit Kennziffern beurteilen.'
K_LF6 = 'Durch Marketingmaßnahmen Kunden gewinnen und binden, die Marktsituation analysieren, ein budgetgerechtes Marketingkonzept entwickeln und wettbewerbsrechtliche Grenzen beachten.'
B_LF6 = [bz('indirekt', 'Produkt-, Sortiments- und Kommunikationspolitik', 'Die Schülerinnen und Schüler stärken im Bereich der Produkt- und Sortimentspolitik die Marktposition ihres Unternehmens durch waren- und kundenbezogene Dienst- und Serviceleistungen und beachten bei der Kommunikationspolitik die wettbewerbsrechtlichen Grenzen. Daran lassen sich nachhaltige Sortimente, Serviceleistungen wie Rücknahme und Mehrweg und glaubwürdige Umweltaussagen anschließen.', 'LPR S. 16 und 20, Zielformulierung Absatz 3 und 5', [12])]
LF8 = lf(8, 'Werteströme auswerten', '11', 'ksk', 80, '15', K_LF8, [], [], 'Kein Bezug zu nachhaltiger Entwicklung im Plantext gefunden.')
K_LF10 = 'Die Kosten- und Leistungsrechnung durchführen, Kosten verursachungsgerecht zuordnen, kalkulieren, Deckungsbeiträge ermitteln und das Sortiment optimieren, das Controlling als Steuerungsinstrument nutzen.'
LF10 = lf(10, 'Kosten- und Leistungsrechnung durchführen', '12', 'ksk', 80, '19', K_LF10,
          [bz('indirekt', 'Sortimentsoptimierung mit der Deckungsbeitragsrechnung', 'Die Schülerinnen und Schüler bewerten und optimieren anhand der Deckungsbeitragsrechnung die Zusammensetzung des Sortiments. Daran lässt sich anschließen, wie nachhaltige Sortimentsbereiche neben dem Deckungsbeitrag bewertet werden.', 'LPR S. 19, Zielformulierung Absatz 5', [12])],
          [I_SORTIMENT])
K_LF13 = 'Ein Projekt planen, durchführen und bewerten: Projektidee und Projektziele entwickeln, Arbeitspakete, Ablauf und Kapazitäten planen, Projektstatus überwachen und die Teamarbeit reflektieren.'
B_LF13 = lambda seite: [bz('indirekt', 'Projektidee und Projektziele', 'Die Schülerinnen und Schüler entwickeln eine Projektidee, definieren Projektziele und deren Messbarkeit und präsentieren Außenstehenden den Nutzen des Projekts. Die Projektidee kann ein Vorhaben mit Nutzen für Umwelt, Menschen oder Wirtschaftlichkeit im Unternehmen sein.', f'LPR S. {seite}, Zielformulierung Absatz 1 und 3', [12, 4])]

gh_lfs = copy.deepcopy(JG10) + [
    copy.deepcopy(LF8),
    lf(6, 'Ein Marketingkonzept entwickeln', '11', 'bup', 40, '16', K_LF6, copy.deepcopy(B_LF6), [I_MARKETING], 'In der Fachrichtung Großhandel Teil I, fortgeführt in Jgst. 12.', teil=1),
    lf(11, 'Waren lagern', '11', 'gah', 80, '17',
       'Waren annehmen und in eigenen oder fremden Lägern lagern, Lagersystem auswählen, Inventur durchführen, Lagerkennziffern analysieren, über Eigen- oder Fremdlagerung entscheiden und Arbeitsschutzvorschriften beachten.',
       [bz('direkt', 'Arbeitsschutz und Unfallprävention im Lager', 'Bei der Arbeit im Lager berücksichtigen die Schülerinnen und Schüler die Arbeitsschutzvorschriften (Sicherheits- und Gesundheitsschutzkennzeichnung, Berufsgenossenschaft). Sie reflektieren die Abläufe im Lager sowie die Umsetzung der Unfallprävention im eigenen Betrieb.', 'LPR S. 17, Zielformulierung Absatz 10 und 11', [3, 8], zitat=True)],
       [I_LAGER], 'Nur Fachrichtung Großhandel.'),
    copy.deepcopy(LF10),
    lf(6, 'Ein Marketingkonzept entwickeln', '12', 'bup', 20, '20', K_LF6, copy.deepcopy(B_LF6), [], 'Teil II der Fachrichtung Großhandel, Zielformulierung wie Teil I.', teil=2),
    lf(13, 'Ein Projekt im Großhandel planen und durchführen', '12', 'bup', 60, '21', K_LF13, B_LF13(21), [I_PROJEKT], 'Nur Fachrichtung Großhandel.'),
    lf(12, 'Warentransporte abwickeln', '12', 'gah', 40, '23',
       'Waren auftragsbezogen versenden, Verkehrsträger und Versandkosten vergleichen, über Werkverkehr, Frachtführer oder Spediteur entscheiden, Touren planen und Waren transport- und umweltgerecht verpacken.',
       [bz('explizit', 'Umweltgerechtes Verpacken und nachhaltige Transportentscheidungen', 'Sie verpacken die kommissionierten Waren art-, transport- und umweltgerecht. […] Nach Abschluss des Transportes reflektieren die Schülerinnen und Schüler die getroffenen Entscheidungen unter nachhaltigen Gesichtspunkten und diskutieren Alternativen.', 'LPR S. 23, Zielformulierung Absatz 5 und 6', [9, 12, 13], zitat=True)],
       [I_TOUR], 'Nur Fachrichtung Großhandel.'),
]

ah_lfs = copy.deepcopy(JG10) + [
    copy.deepcopy(LF8),
    lf(6, 'Ein Marketingkonzept entwickeln', '11', 'bup', 40, '16', K_LF6, copy.deepcopy(B_LF6), [I_MARKETING]),
    lf(11, 'Internationale Warentransporte abwickeln', '11', 'gah', 80, '18',
       'Internationale Warentransporte organisieren und durchführen, Verkehrsmittel und Frachtangebote vergleichen, Dokumente erstellen, Schadensfälle bearbeiten und Entscheidungen reflektieren.',
       [bz('explizit', 'Ökonomische und ökologische Aspekte bei internationalen Transporten', 'Sie finden unter Berücksichtigung ökonomischer und ökologischer Aspekte Transportlösungen für den Handel mit unterschiedlichen Waren.', 'LPR S. 18, Zielformulierung Absatz 2', [9, 13], zitat=True)],
       [I_INT_TRANSPORT], 'Nur Fachrichtung Außenhandel.'),
    copy.deepcopy(LF10),
    lf(13, 'Ein Projekt im Außenhandel planen und durchführen', '12', 'bup', 40, '22', K_LF13, B_LF13(22), [I_PROJEKT], 'Nur Fachrichtung Außenhandel.'),
    lf(12, 'Außenhandelsgeschäfte abwickeln und finanzieren', '12', 'gah', 80, '24',
       'Außenhandelsgeschäfte abwickeln, Finanzierungsbedarf ermitteln und steuern, Risiken absichern, Export- und Importkalkulation durchführen und die Liquidität planen.',
       [], [], 'Nur Fachrichtung Außenhandel. Kein Bezug zu nachhaltiger Entwicklung im Plantext gefunden.'),
]

# ------------------------------------------------------------ Berufe

QUELLEN = [
    {'art': 'Lehrplanrichtlinien Bayern', 'titel': 'Lehrplanrichtlinien für die Berufsschule, Fachklassen Kaufmann für Groß- und Außenhandelsmanagement/Kauffrau für Groß- und Außenhandelsmanagement, Jahrgangsstufen 10 bis 12', 'herausgeber': 'ISB München im Auftrag des StMUK', 'stand': '2020-05', 'gueltig_ab': 'Schuljahr 2020/21 (Verfügung vom 26.05.2020)', 'url': 'https://www.isb.bayern.de', 'kuerzel': 'LPR'},
    {'art': 'Rahmenlehrplan KMK', 'titel': 'Rahmenlehrplan für den Ausbildungsberuf Kaufmann für Groß- und Außenhandelsmanagement und Kauffrau für Groß- und Außenhandelsmanagement', 'stand': 'Beschluss vom 13.12.2019 (in der LPR genannt, nicht beigefügt)', 'url': '', 'kuerzel': 'RLP'},
    {'art': 'Ausbildungsordnung', 'titel': 'Verordnung über die Berufsausbildung zum Kaufmann für Groß- und Außenhandelsmanagement und zur Kauffrau für Groß- und Außenhandelsmanagement', 'stand': 'vom 19.03.2020, BGBl. I S. 715 (in der LPR genannt, nicht beigefügt)', 'url': '', 'kuerzel': 'AO'},
]
FAECHER = [
    {'id': 'ksk', 'name': 'Kaufmännische Steuerung und Kontrolle'},
    {'id': 'bup', 'name': 'Betriebliche Unterstützungsprozesse'},
    {'id': 'gah', 'name': 'Groß- und Außenhandelsprozesse'},
]
JG = [
    {'id': '10', 'name': 'Jahrgangsstufe 10', 'ausbildungsjahr': '1. Ausbildungsjahr'},
    {'id': '11', 'name': 'Jahrgangsstufe 11', 'ausbildungsjahr': '2. Ausbildungsjahr'},
    {'id': '12', 'name': 'Jahrgangsstufe 12', 'ausbildungsjahr': '3. Ausbildungsjahr'},
]


def stundentafel(gh):
    allg_tz = [('Religionslehre', [1, 1, 1]), ('Deutsch', [1, 1, 1]), ('Politik und Gesellschaft', [1, 1, 1]), ('Englisch', [1, 1, 1]), ('Kaufmännische Steuerung und Kontrolle', [2, 2, 2])]
    allg_bl = [('Religionslehre', [3, 3, 3]), ('Deutsch', [3, 3, 3]), ('Politik und Gesellschaft', [3, 3, 3]), ('Sport', [2, 2, 2]), ('Englisch', [3, 3, 3]), ('Kaufmännische Steuerung und Kontrolle', [7, 7, 7])]
    tz = allg_tz + [('Betriebliche Unterstützungsprozesse', [3, 1, 2 if gh else 1]), ('Groß- und Außenhandelsprozesse', [6, 2, 1 if gh else 2])]
    bl = allg_bl + [('Betriebliche Unterstützungsprozesse', [6, 6, 12 if gh else 6]), ('Groß- und Außenhandelsprozesse', [12, 12, 6 if gh else 12])]
    z = lambda rows: [{'fach': f, 'werte': w} for f, w in rows]
    return {'fundstelle': 'LPR S. 4 und 5 (Seitenzahl im Dokument teils doppelt vergeben)',
            'teilzeit': {'beschreibung': 'Einzeltagesunterricht, Wochenstunden (Jgst. 10: 1,5 Tage, Jgst. 11 und 12: je 1 Tag)', 'spalten': ['10', '11', '12'], 'zeilen': z(tz)},
            'block': {'beschreibung': 'Blockunterricht, Wochenstunden (Jgst. 10 und 11: je 13 Wochen, Jgst. 12: 9 Wochen)', 'spalten': ['10', '11', '12'], 'zeilen': z(bl)}}


UEB = [
    bz('explizit', 'Arbeitssicherheit, Gesundheits- und Umweltschutz in allen Lernfeldern', 'Die Förderung und Anwendung von Kompetenzen in den Bereichen Arbeitssicherheit, Gesundheits- und Umweltschutz sind durchgängige Ziele aller Lernfelder.', 'LPR S. 7, Berufsbezogene Vorbemerkungen', [3, 12], zitat=True),
    bz('indirekt', 'Regionale Aspekte und aktuelle Entwicklungen', 'Regionale Aspekte sowie aktuelle Entwicklungen und Einsatzschwerpunkte des Berufs sollen bei der Wahl der Lern- und Handlungssituationen angemessen berücksichtigt werden. Daran lassen sich etwa Anforderungen von Kunden an Nachweise zu Umwelt und Arbeitsbedingungen in Lieferketten anschließen.', 'LPR S. 7, Berufsbezogene Vorbemerkungen', [8, 12]),
]

EINL = ('Kaufleute für Groß- und Außenhandelsmanagement planen, organisieren und steuern Beschaffung und Absatz von Waren, vor allem an andere Unternehmen, national und international. Über Sortiment, Lieferantenauswahl, Lager, Verpackung und Transport beeinflussen sie viele Stufen der Wertschöpfungskette. '
        'Die Lehrplanrichtlinien nennen ökologische und soziale Zielsetzungen des Unternehmens (LF 1), Verantwortung für Gesellschaft und Umwelt im Verkauf (LF 2) und bei Kaufvertragsstörungen (LF 5) sowie nachhaltiges Wirtschaften in der Beschaffung (LF 3) wörtlich. ')
EINL_GH = EINL + 'In der Fachrichtung Großhandel kommen Unfallprävention im Lager (LF 11) sowie umweltgerechtes Verpacken und nachhaltige Transportentscheidungen (LF 12) hinzu.'
EINL_AH = EINL + 'In der Fachrichtung Außenhandel kommen ökonomische und ökologische Aspekte internationaler Transporte (LF 11) hinzu.'


def beruf(id_, name, lfs, einl, gh):
    return {'id': id_, 'name': name, 'berufsfeld': 'wirtschaft', 'dauer_monate': 36, 'stand': '2026-12-12', 'quellen': QUELLEN,
            'standardberufsbildposition_nachhaltigkeit': False, 'jahrgangsstufen': JG, 'faecher': FAECHER, 'stundentafel': stundentafel(gh),
            'einleitung': einl, 'uebergreifend': UEB, 'lernfelder': lfs}


for b in (beruf('kaufmann-grosshandel', 'Kaufmann/-frau für Groß- und Außenhandelsmanagement, Fachrichtung Großhandel', gh_lfs, EINL_GH, True),
          beruf('kaufmann-aussenhandel', 'Kaufmann/-frau für Groß- und Außenhandelsmanagement, Fachrichtung Außenhandel', ah_lfs, EINL_AH, False)):
    with open(f"data/berufe/{b['id']}.json", 'w', encoding='utf8') as h:
        json.dump(b, h, ensure_ascii=False, indent=2)
        h.write('\n')
print('geschrieben')
