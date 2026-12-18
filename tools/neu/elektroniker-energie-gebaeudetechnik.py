#!/usr/bin/env python3
"""Erzeugt data/berufe/elektroniker-energie-gebaeudetechnik.json und
data/berufe/elektroniker-automatisierung-systemtechnik.json.

Quelle: quellen/elektroniker_lpr-bayern-2022.txt (LPR Elektroniker/Elektronikerin, Februar 2022,
Jgst. 10 bis 13, Fachrichtungen Energie- und Gebäudetechnik sowie Automatisierungs- und Systemtechnik).
Beide Fachrichtungen sind erfasst: LF 1 bis 8 (für beide gleich), LF 9 bis 13 EG und LF 9 bis 13 AT. Die Jgst. 10 steht in dieser LPR selbst, deshalb keine gemeinsame Grundstufe.
Seitenangaben sind die gedruckten Seitenzahlen der LPR.
Ideen, deren Inhalt zum Plan passt, werden mit gleichem Titel aus der Grundstufe Elektrotechnik,
dem Elektroniker für Betriebstechnik und dem Elektroniker für Automatisierungstechnik übernommen.
Aufruf im Hauptordner: python3 tools/neu/elektroniker-energie-gebaeudetechnik.py
"""
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from hilfen import bz, ph, gk, fv, idee  # noqa: E402

QUELLEN = [json.load(open(p, encoding='utf8')) for p in (
    'data/berufsfelder/elektrotechnik-jgst10.json',
    'data/berufe/elektroniker-betriebstechnik.json',
    'data/berufe/elektroniker-automatisierungstechnik.json',
)]


def alt(titel, zu):
    """Ausgearbeitete Idee aus einem anderen Elektroberuf übernehmen (gleicher Titel, gleiche PDF)."""
    for d in QUELLEN:
        for lf in d['lernfelder']:
            for i in lf['ideen']:
                if i['titel'] == titel:
                    i = copy.deepcopy(i)
                    i['zu'] = zu
                    return i
    raise KeyError(titel)


# ---------------------------------------------------------------- neue Ideen

ASBEST = idee(
    'Asbesthaltige Baustoffe bei Arbeiten im Bestand erkennen',
    'Vor einem Installationsauftrag in einem älteren Gebäude ermittelt die Klasse, wo asbesthaltige Baustoffe vorkommen können, und legt fest, wann die Arbeit unterbrochen und eine Fachfirma beauftragt wird. Ergänzend wird der vorbeugende Brandschutz bei Leitungsdurchführungen betrachtet.',
    '2 UE', [], [3, 8], ['Gesundheitsgefährdende Baustoffe und Brandschutz'],
    'Woran erkennt die Klasse vor einem Auftrag im Altbau, dass Baustoffe ihre Gesundheit gefährden können, und wie handelt sie dann?',
    [
        'Die Lernenden nennen typische Bauteile in Gebäuden vor 1993, die Asbest enthalten können (zum Beispiel Fliesenkleber, Spachtelmassen, Nachtspeicheröfen, Brandschutzplatten in Verteilungen).',
        'Die Lernenden begründen, warum Bohren, Schleifen und Stemmen an solchen Bauteilen ohne Prüfung untersagt ist.',
        'Die Lernenden beschreiben eine Abfolge vom Verdacht bis zur Freigabe der Arbeit und den Brandschutz bei Leitungsdurchführungen.',
    ],
    [
        'Ich kann drei Bauteile nennen, in denen Asbest vorkommen kann.',
        'Ich kann erklären, warum Fasern auch Jahre später gefährlich sind.',
        'Ich kann sagen, wann ich eine Arbeit stoppe und wen ich informiere.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Fotos aus einer Altbauwohnung (Baujahr 1975): Verteilerschrank mit Platte hinter den Sicherungen, Fliesen in der Küche, Nachtspeicherofen. Auftrag: In der Küche soll eine neue Steckdosenleitung verlegt werden. Frage: Was klärt die Klasse, bevor gebohrt wird?'),
        ph('Erarbeitung', 35, 'Partnerarbeit', 'Mit einem Informationsblatt (Eigenschaften von Asbestfasern, Gesundheitsfolgen mit langer Latenzzeit, typische Fundorte, Grundzüge der Gefahrstoffverordnung) markieren die Paare auf den Fotos Verdachtsstellen und begründen ihre Einschätzung. Dazu notieren sie, welche Brandschutzmaßnahme bei einer Leitungsdurchführung durch eine Brandwand nötig ist.'),
        ph('Handlungsablauf', 25, 'Gruppenarbeit', 'Die Gruppen erstellen eine Abfolge für die Baustelle: Baujahr und Unterlagen erfragen, Verdachtsstellen nicht bearbeiten, Arbeit stoppen, Vorgesetzte informieren, Probe durch eine Fachfirma, Freigabe. Sie formulieren einen kurzen, sachlichen Satz für das Gespräch mit dem Kunden.'),
        ph('Sicherung', 15, 'Plenum', 'Die Abfolgen werden verglichen und zu einer Karte im Taschenformat zusammengeführt. Hinweis auf LF 10: Beim Austausch alter Nachtspeicheröfen gilt dasselbe Vorgehen.'),
    ],
    ('Erarbeitung', 'Welche Stellen auf den Fotos hat das Paar markiert, und warum?', 'Werden nur Faserplatten genannt, auf unauffällige Fundorte hinweisen (Fliesenkleber, Spachtelmasse, Dichtungen), die man nicht sehen kann.'),
    'Ablaufkarte „Verdacht auf Asbest“ für die Baustelle und eine Notiz zum Brandschutz bei Leitungsdurchführungen.',
    None,
    (['Fotos oder Bauteilmuster ohne Asbest', 'Tabellenbuch'],
     ['Informationsblatt Asbest und Brandschutz (aktuelle Fassung der Gefahrstoffverordnung und der DGUV-Informationen prüfen)', 'Vorlage Ablaufkarte']),
    [
        fv('Ein kurzes Bohrloch ist ungefährlich.', 'Schon beim Bohren werden Fasern freigesetzt. Die Erkrankungen treten oft erst Jahrzehnte später auf, deshalb lässt sich die Gefahr im Moment nicht spüren.'),
        fv('Asbest ist seit Jahrzehnten verboten, das Thema ist erledigt.', 'Das Verbot betrifft neue Produkte. In bestehenden Gebäuden ist Asbest weiter verbaut und wird bei Sanierungen und Installationen freigelegt.'),
    ],
    ('Eine Kundin möchte im Flur eines Hauses von 1970 einen Bewegungsmelder nachrüsten. Die Wand ist mit einer alten Spachtelmasse beschichtet. Beschreiben Sie Ihr Vorgehen und begründen Sie es.',
     'Baujahr vor 1993, Verdacht auf asbesthaltige Spachtelmasse; nicht bohren, Arbeit unterbrechen, Vorgesetzte informieren, Probe durch eine Fachfirma veranlassen, erst nach Freigabe oder Sanierung weiterarbeiten. Begründung: Fasern gefährden die Gesundheit der Beschäftigten und der Bewohner, die Folgen zeigen sich spät. Gute Antworten erklären das Vorgehen der Kundin sachlich und ohne Panik.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen eine Gefährdung, die man nicht sieht, und wägen ab, wann eine Arbeit zu stoppen ist. Überprüfbar über die Aufgabe.'),
     gk(10, 'gefoerdert', 'Die Lernenden legen selbst fest, wie sie auf der Baustelle handeln.')],
)

EINZELRAUM = idee(
    'Einzelraumregelung mit Fensterkontakt programmieren',
    'Die Klasse erweitert eine Raumtemperaturregelung über ein Bussystem um einen Fensterkontakt und eine Absenkung bei Abwesenheit. Sie vergleicht zwei Lösungen nach Kosten, Komfort und Energiebedarf und wählt eine begründet aus.',
    '4 UE', [3], [7, 13], ['Ökonomisch und ökologisch optimierte Lösung', 'Bussysteme und Gebäudesystemtechnik'],
    'Wie programmiert die Klasse eine Raumregelung so, dass nur geheizt wird, wenn es nötig ist, und welche Lösung empfiehlt sie dem Kunden?',
    [
        'Die Lernenden beschreiben den Regelkreis einer Einzelraumregelung (Sollwert, Istwert, Stellantrieb) und die Betriebsarten Komfort, Bereitschaft, Nacht und Frostschutz.',
        'Die Lernenden programmieren und parametrieren Fensterkontakt und Betriebsartenumschaltung an einer Übungsanlage.',
        'Die Lernenden vergleichen zwei Lösungen nach ökonomischen und ökologischen Aspekten und wählen eine aus.',
    ],
    [
        'Ich kann den Regelkreis einer Einzelraumregelung skizzieren und erklären.',
        'Ich kann einen Fensterkontakt so einbinden, dass das Ventil bei geöffnetem Fenster schließt.',
        'Ich kann eine Lösung mit Kosten und Einsparung begründen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Kundenauftrag: Ein Büro mit vier Räumen wird nur an drei Tagen genutzt. Im Winter stehen Fenster lange gekippt, während die Heizkörper voll aufgedreht sind. Der Kunde wünscht eine Lösung, die ohne viel Bedienung funktioniert.'),
        ph('Analyse', 30, 'Partnerarbeit', 'Die Paare skizzieren den Regelkreis und ordnen Raumtemperaturregler, Stellantrieb, Fensterkontakt und Präsenzmelder als Sensoren und Aktoren zu. Sie legen fest, welche Betriebsart in welcher Situation gilt (Anwesenheit, Abwesenheit, Nacht, Fenster offen).'),
        ph('Umsetzung', 75, 'Partnerarbeit', 'An der Übungsanlage (zum Beispiel KNX) verknüpfen die Paare Fensterkontakt und Präsenzmelder mit dem Raumtemperaturregler, parametrieren die Betriebsarten und prüfen die Funktion. Sie protokollieren Sollwerte und Reaktion des Stellantriebs.'),
        ph('Bewertung', 45, 'Gruppenarbeit', 'Zwei Lösungen werden verglichen: einfache Thermostatköpfe mit Zeitprogramm und vernetzte Einzelraumregelung. Die Gruppen stellen Materialkosten, Arbeitszeit, Komfort und eine abgeschätzte Einsparung (Beispielwerte der Lehrkraft) gegenüber und wählen die für den Kunden geeignete Lösung.'),
        ph('Sicherung', 15, 'Plenum', 'Die Empfehlungen werden verglichen. Die Klasse hält fest, dass die beste Lösung von Nutzung und Budget abhängt und nicht immer die technisch aufwendigste ist.'),
    ],
    ('Umsetzung', 'Was zeigt der Stellantrieb, wenn das Fenster geöffnet wird?', 'Bleibt das Ventil offen, gemeinsam die Verknüpfung prüfen: Hat der Fensterkontakt Vorrang vor der Betriebsart Komfort?'),
    'Programmierte Einzelraumregelung mit Prüfprotokoll und begründete Empfehlung an den Kunden.',
    None,
    (['Übungsanlage Gebäudesystemtechnik mit Raumtemperaturregler, Stellantrieb, Binäreingang', 'Programmiersoftware'],
     ['Kundenauftrag', 'Beispielwerte für Heizenergiebedarf und Einsparung (als Annahme gekennzeichnet)', 'Vergleichstabelle']),
    [
        fv('Ein Raum wird schneller warm, wenn das Ventil ganz aufgedreht wird.', 'Der Thermostat bestimmt nur die Zieltemperatur. Die Aufheizgeschwindigkeit hängt von Heizkörper und Vorlauftemperatur ab. Ganz aufgedreht wird der Raum nur überheizt.'),
        fv('Absenken lohnt sich nicht, weil das Wiederaufheizen mehr Energie braucht.', 'Ein abgesenkter Raum gibt weniger Wärme an die Umgebung ab. Das Wiederaufheizen gleicht diese Einsparung in der Regel nicht aus. Bei sehr trägen Systemen ist die Absenkung kleiner zu wählen.'),
    ],
    ('Ein Raum wird mit 21 °C geheizt und an vier Tagen pro Woche nicht genutzt. Als Faustwert gilt eine Einsparung von etwa 6 % Heizenergie je Grad Absenkung (Beispielwert). Berechnen Sie die ungefähre Einsparung, wenn an den freien Tagen auf 17 °C abgesenkt wird, und nennen Sie eine Grenze dieser Rechnung.',
     '4 K · 6 % ≈ 24 % Einsparung an den freien Tagen; an vier von sieben Tagen ergibt das grob 24 % · 4/7 ≈ 14 % des wöchentlichen Heizenergiebedarfs. Grenzen: Faustwert, Gebäudeträgheit, Nachbarräume, Feuchteschutz. Gute Antworten weisen darauf hin, dass ein Mindestwert gegen Tauwasser eingehalten wird.'),
    [gk(3, 'ueberpruefbar', 'Regelungstechnik, Kosten und Energiebedarf werden zu einer Empfehlung verbunden. Überprüfbar über Empfehlung und Aufgabe.'),
     gk(8, 'gefoerdert', 'Komfort, Kosten und Einsparung stehen in einem Zielkonflikt, den die Gruppen abwägen.')],
)

ENERGIEMANAGEMENT = idee(
    'Energiemanagement und Visualisierung für ein Wohngebäude abstimmen',
    'Die Klasse entwirft für ein Einfamilienhaus ein Energiemanagement über die Gebäudesystemtechnik und stimmt es in einem Rollenspiel mit dem Kunden ab. Dazu gehört eine Visualisierung, die Verbrauch und Anlagezustände verständlich darstellt.',
    '4 UE', [7], [7, 11, 12], ['Ressourcenschonendes Energiemanagement'],
    'Welches Energiemanagement passt zu den Bewohnern eines Hauses, und wie stellt die Visualisierung die Daten so dar, dass sie im Alltag genutzt werden?',
    [
        'Die Lernenden nennen Funktionen eines Energiemanagements im Wohngebäude (Erfassung, Anzeige, zeitliche Verschiebung von Lasten, Abschaltung im Bereitschaftsbetrieb).',
        'Die Lernenden stimmen Anforderungen in einem Kundengespräch ab und halten sie in einem Lastenheft fest.',
        'Die Lernenden entwerfen eine Visualisierung, die Verbrauch und Zustände verständlich darstellt.',
    ],
    [
        'Ich kann drei Funktionen eines Energiemanagements erklären.',
        'Ich kann im Kundengespräch Wünsche erfragen und festhalten.',
        'Ich kann eine Bedienseite entwerfen, die ohne Fachwissen verständlich ist.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Zwei Bedienoberflächen werden gezeigt: eine mit vielen Zahlen und eine mit wenigen, gut lesbaren Anzeigen. Frage: Welche würden die Bewohner in drei Monaten noch ansehen?'),
        ph('Kundengespräch', 40, 'Rollenspiel', 'Zu zweit: Eine Person spielt die Familie (Rollenkarte mit Lebensgewohnheiten, Geräten, Budget), die andere führt das Beratungsgespräch. Die Beratenden erfragen Wünsche und halten sie in einem kurzen Lastenheft fest. Danach Rollenwechsel mit einer zweiten Rollenkarte.'),
        ph('Entwurf', 60, 'Partnerarbeit', 'Die Paare legen fest, welche Daten erfasst werden (Zähler, Unterverteilung, große Verbraucher), welche Funktionen das Energiemanagement erhält und wie die Visualisierung aufgebaut ist (Startseite, Tagesverlauf, Hinweis bei hohem Bereitschaftsbetrieb). Sie skizzieren die Bedienseite und setzen eine Seite in der Visualisierungssoftware der Übungsanlage um.'),
        ph('Vorstellung', 45, 'Plenum', 'Die Paare zeigen ihre Bedienseite. Die Klasse prüft mit drei Fragen: Ist sie ohne Erklärung verständlich? Unterstützt sie einen sparsamen Umgang mit Energie? Wird nur erfasst, was die Familie wirklich braucht (Datenschutz)?'),
        ph('Sicherung', 20, 'Einzelarbeit', 'Jede Person notiert, welche Funktion des Energiemanagements sie der Familie zuerst empfehlen würde, und begründet die Wahl in zwei Sätzen.'),
    ],
    ('Entwurf', 'Welche drei Werte erscheinen auf der Startseite, und warum?', 'Erscheinen sehr viele Werte, gemeinsam an die Rollenkarte erinnern: Was möchte die Familie im Alltag wissen?'),
    'Lastenheft aus dem Kundengespräch und eine umgesetzte Bedienseite der Visualisierung.',
    None,
    (['Übungsanlage Gebäudesystemtechnik mit Visualisierung', 'Energiezähler oder Aktoren mit Strommessung'],
     ['Rollenkarten für zwei Haushalte', 'Vorlage Lastenheft', 'Beispiele für Bedienoberflächen']),
    [
        fv('Je mehr Daten angezeigt werden, desto mehr Energie wird gespart.', 'Wirksam sind wenige, verständliche Anzeigen mit Vergleichswert. Zu viele Zahlen werden nicht beachtet. Außerdem erfordert jede erfasste Größe einen sorgfältigen Umgang mit Daten der Bewohner.'),
        fv('Das Energiemanagement spart von selbst, sobald es eingebaut ist.', 'Es spart, wenn Funktionen zu den Gewohnheiten passen und die Bewohner die Anzeige nutzen. Deshalb gehören Kundengespräch und Einweisung zur Lösung.'),
    ],
    ('Ein Kunde wünscht „alle Daten von allen Geräten in Echtzeit“. Beschreiben Sie, wie Sie im Gespräch zu einer angemessenen Lösung kommen, und nennen Sie zwei Kriterien.',
     'Nachfragen, wozu die Daten genutzt werden sollen; Vorschlag mit wenigen aussagekräftigen Größen (Gesamtverbrauch, große Verbraucher, Erzeugung falls PV); Kriterien: Nutzen im Alltag, Kosten, Datenschutz, Erweiterbarkeit. Gute Antworten formulieren respektvoll und lassen die Entscheidung beim Kunden.'),
    [gk(5, 'gefoerdert', 'Die Lernenden planen die Lösung gemeinsam mit dem Kunden.'),
     gk(7, 'gefoerdert', 'Die Visualisierung soll die Bewohner zu einem sparsamen Umgang mit Energie anregen.')],
)

GEFAHR = idee(
    'Rauchwarnmelder und Gefahrenmeldung in einer Wohnanlage planen',
    'Für eine Wohnanlage mit einer Wohnung für eine Person mit Hörbeeinträchtigung plant die Klasse Rauchwarnmelder, eine Vernetzung und eine Signalisierung, die alle Bewohner erreicht.',
    '3 UE', [], [3, 11], ['Gefahrenmelde- und Personenrufanlagen'],
    'Wie plant die Klasse eine Gefahrenmeldung so, dass alle Bewohner rechtzeitig gewarnt werden, auch Menschen, die einen Signalton nicht hören?',
    [
        'Die Lernenden nennen die Räume, in denen Rauchwarnmelder vorgeschrieben sind, und die Grundsätze ihrer Anordnung.',
        'Die Lernenden unterscheiden Rauchwarnmelder, vernetzte Rauchwarnmelder und Gefahrenmeldeanlagen.',
        'Die Lernenden planen eine Signalisierung für Menschen mit Hörbeeinträchtigung (Blitzleuchte, Vibrationskissen).',
    ],
    [
        'Ich kann sagen, in welchen Räumen Rauchwarnmelder vorgeschrieben sind.',
        'Ich kann Melder in einem Grundriss richtig anordnen.',
        'Ich kann eine Warnung planen, die auch ohne Hören funktioniert.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft lässt einen Rauchwarnmelder mit dem Prüfknopf auslösen. Frage: Wer in einem Haus bekommt diese Warnung nicht mit? Die Klasse sammelt (schlafende Kinder, Menschen mit Hörbeeinträchtigung, Bewohner anderer Etagen).'),
        ph('Information', 30, 'Einzelarbeit', 'Mit einem Informationsblatt (Bayerische Bauordnung zur Rauchwarnmelderpflicht, Anordnung und Wartung nach Norm, Funkvernetzung, Unterschied zur Gefahrenmeldeanlage, Signalgeber für Menschen mit Hörbeeinträchtigung) bearbeiten die Lernenden Leitfragen.'),
        ph('Planung', 60, 'Gruppenarbeit', 'Die Gruppen planen im Grundriss einer Wohnanlage die Melder, eine Vernetzung innerhalb jeder Wohnung und für eine Wohnung zusätzlich Blitzleuchte und Vibrationskissen. Sie erstellen eine Materialliste und eine kurze Erläuterung für die Bewohner (Prüfung, Batterietausch, Verhalten bei Alarm).'),
        ph('Sicherung', 30, 'Plenum', 'Die Gruppen vergleichen ihre Pläne. Die Klasse diskutiert, warum barrierefreie Warnung eine Frage der Teilhabe ist, und hält fest, wer für Einbau und Wartung verantwortlich ist (Stand der Bauordnung prüfen).'),
    ],
    ('Planung', 'Wo hat die Gruppe im Flur und im Schlafzimmer die Melder gesetzt?', 'Liegen Melder in Ecken oder an der Wand, gemeinsam die Anordnung mittig an der Decke mit Abstand zu Wänden und Lampen wiederholen.'),
    'Grundriss mit Meldern und Signalgebern, Materialliste und Bewohnerinformation.',
    None,
    (['Rauchwarnmelder mit Prüfknopf', 'Grundrisse'],
     ['Informationsblatt (Bauordnung und Norm im aktuellen Stand prüfen)', 'Datenblätter von Signalgebern für Menschen mit Hörbeeinträchtigung']),
    [
        fv('Ein Rauchwarnmelder in der Küche ist am wichtigsten.', 'In Küche und Bad führen Dampf und Rauch beim Kochen zu Fehlalarmen. Vorgeschrieben sind Melder in Schlafräumen, Kinderzimmern und Fluren, die zu Aufenthaltsräumen führen, weil Menschen im Schlaf Rauch nicht riechen.'),
        fv('Ein lauter Melder reicht für alle Bewohner.', 'Menschen mit Hörbeeinträchtigung, Schlafende in entfernten Räumen und Kinder werden nicht sicher erreicht. Vernetzung und zusätzliche Signalgeber schließen diese Lücke.'),
    ],
    ('In einer Dreizimmerwohnung liegen Wohnzimmer, Schlafzimmer, Kinderzimmer, Küche, Bad und ein Flur. Geben Sie an, wo Rauchwarnmelder vorgeschrieben sind, und schlagen Sie eine Ergänzung für einen gehörlosen Bewohner vor.',
     'Vorgeschrieben in Schlafzimmer, Kinderzimmer und Flur (Wohnzimmer empfohlen, wenn dort geschlafen wird; Küche und Bad nicht oder mit Wärmemelder). Ergänzung: vernetzte Melder mit Blitzleuchte im Wohnbereich und Vibrationskissen im Bett. Gute Antworten nennen die Rechtsgrundlage und die regelmäßige Prüfung.'),
    [gk(11, 'gefoerdert', 'Die Lernenden planen für Menschen, die von einer Standardlösung nicht erreicht werden.'),
     gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefahren und Lücken einer Warnung und schließen sie. Überprüfbar über die Aufgabe.')],
)

LABEL = idee(
    'Haustechnische Geräte nach der EU-Energieverbrauchskennzeichnung auswählen',
    'Für einen Kunden, der Kühlgerät, Warmwasserbereitung und Beleuchtung erneuern möchte, liest die Klasse Energielabel und Datenblätter, berechnet Betriebskosten und Emissionen über die Nutzungsdauer und erstellt eine Beratung mit zwei Varianten. Bei der Warmwasserbereitung wird eine Wärmepumpe einbezogen.',
    '4 UE', [2, 5], [7, 12, 13], ['Nachhaltigkeit und EU-Energieverbrauchskennzeichnung', 'Wärmepumpen und Beleuchtungsanlagen'],
    'Welche Geräte empfiehlt die Klasse einem Kunden, wenn Anschaffung, Betrieb und Klimawirkung über die ganze Nutzungsdauer betrachtet werden?',
    [
        'Die Lernenden lesen die Angaben der EU-Energieverbrauchskennzeichnung (Klasse, Jahresverbrauch, weitere Kennwerte) und des Produktdatenblatts.',
        'Die Lernenden berechnen Betriebskosten und CO₂-Emissionen über die Nutzungsdauer und vergleichen mit dem Anschaffungspreis.',
        'Die Lernenden erläutern die Leistungszahl einer Wärmepumpe für Warmwasser und vergleichen mit einem elektrischen Durchlauferhitzer.',
    ],
    [
        'Ich kann aus einem Energielabel den Jahresverbrauch ablesen.',
        'Ich kann die Gesamtkosten über zehn Jahre berechnen.',
        'Ich kann einem Kunden zwei Varianten verständlich gegenüberstellen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Zwei Kühl-Gefrier-Kombinationen mit unterschiedlichem Preis und Label werden gezeigt. Frage: Welche ist nach zehn Jahren günstiger? Die Lernenden schätzen.'),
        ph('Label lesen', 30, 'Partnerarbeit', 'Die Paare entnehmen Labels und Datenblättern Klasse, Jahresverbrauch, Nutzinhalt oder Lichtstrom und Leistungsaufnahme. Sie klären, warum seit 2021 bei vielen Produktgruppen eine neue Skala von A bis G gilt.'),
        ph('Berechnung', 60, 'Gruppenarbeit', 'Arbeitsteilig für Kühlgerät, Warmwasser (elektrischer Durchlauferhitzer und Warmwasser-Wärmepumpe) und Beleuchtung berechnen die Gruppen Energiebedarf, Betriebskosten und CO₂-Emissionen über die Nutzungsdauer. Arbeitspreis und Emissionsfaktor (aus LF 5) gibt die Lehrkraft als Beispielwerte vor.'),
        ph('Beratung', 60, 'Rollenspiel', 'Jede Gruppe stellt einem Kunden (gespielt von einer anderen Gruppe) zwei Varianten vor: günstig in der Anschaffung und günstig im Betrieb. Die Beratung nennt Gesamtkosten, Emissionen und Voraussetzungen (zum Beispiel Aufstellraum der Wärmepumpe). Die Entscheidung trifft der Kunde.'),
        ph('Sicherung', 15, 'Plenum', 'Die Klasse hält fest, welche Größen eine Kundenberatung mindestens enthält, und vergleicht mit den Schätzungen vom Einstieg.'),
    ],
    ('Berechnung', 'Welche Nutzungsdauer und welchen Arbeitspreis hat die Gruppe angesetzt?', 'Rechnen Gruppen mit unterschiedlichen Annahmen, die Annahmen an der Tafel vereinheitlichen und darauf hinweisen, dass sie in der Beratung genannt werden.'),
    'Vergleichstabelle mit Gesamtkosten und Emissionen je Gerät und eine Beratung mit zwei Varianten.',
    ('Familie, Freundeskreis, freiwillig Kunden des Ausbildungsbetriebs', 'Wer möchte, wendet die Rechnung auf ein Gerät zu Hause an und bespricht das Ergebnis mit der Familie. Das Ergebnis bleibt offen, auch das Weiternutzen eines funktionierenden Geräts kann die beste Empfehlung sein.'),
    (['Taschenrechner', 'Tabellenbuch'],
     ['Energielabels und Produktdatenblätter aktueller Geräte', 'Arbeitspreis und Emissionsfaktor als Beispielwerte (aktuell prüfen)', 'Kundenrollen']),
    [
        fv('Klasse A war früher die beste Klasse, also ist ein altes A+++-Gerät besser als ein neues C-Gerät.', 'Seit 2021 gilt für viele Produktgruppen eine neue, strengere Skala. Ein früheres A+++-Gerät liegt auf der neuen Skala oft bei D oder E. Vergleichen lassen sich Geräte sicher über den Jahresverbrauch in kWh.'),
        fv('Eine Wärmepumpe lohnt sich nur für die Heizung.', 'Warmwasser-Wärmepumpen nutzen die Wärme der Umgebungsluft und benötigen bei gleicher Wärmemenge nur einen Teil der elektrischen Energie eines Durchlauferhitzers. Ob es sich lohnt, hängt vom Warmwasserbedarf und vom Aufstellraum ab.'),
    ],
    ('Ein Haushalt benötigt im Jahr 2000 kWh Wärme für Warmwasser. Vergleichen Sie einen elektrischen Durchlauferhitzer (Wirkungsgrad etwa 1) mit einer Warmwasser-Wärmepumpe mit Jahresarbeitszahl 3 bei 0,35 € je kWh (Beispielwert). Berechnen Sie die jährlichen Energiekosten und den Unterschied über 12 Jahre.',
     'Durchlauferhitzer: 2000 kWh · 0,35 € = 700 €; Wärmepumpe: 2000 kWh / 3 ≈ 667 kWh · 0,35 € ≈ 233 €; Unterschied ≈ 467 € pro Jahr, über 12 Jahre ≈ 5600 €. Gute Antworten stellen den Mehrpreis der Wärmepumpe gegenüber und nennen die Annahmen.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden beurteilen Geräte über die gesamte Nutzungsdauer statt nur nach dem Kaufpreis. Überprüfbar über die Aufgabe.'),
     gk(8, 'gefoerdert', 'Anschaffungspreis und Betriebskosten stehen im Zielkonflikt, den die Beratung offenlegt.')],
)

ENTSORGUNG = idee(
    'Austausch eines Altgeräts mit fachgerechter Entsorgung',
    'An drei Fällen (Kühlgerät, Leuchtstofflampen, Nachtspeicherofen) legt die Klasse fest, welche Schadstoffe enthalten sein können, wie die Altgeräte sicher ausgebaut werden und auf welchem Weg sie entsorgt werden. Sie erstellt eine Checkliste für die Baustelle.',
    '2 UE', [2], [3, 12], ['Fachgerechte und umweltgerechte Entsorgung'],
    'Wie sorgt die Klasse beim Austausch eines Altgeräts dafür, dass Schadstoffe weder Menschen noch Umwelt gefährden und Rohstoffe zurückgewonnen werden?',
    [
        'Die Lernenden nennen Schadstoffe in typischen Altgeräten der Haustechnik (Kältemittel und Treibmittel, Quecksilber, Asbest in älteren Nachtspeicheröfen).',
        'Die Lernenden beschreiben die Rücknahmewege für Elektro-Altgeräte und Leuchtmittel.',
        'Die Lernenden erstellen eine Checkliste für Ausbau, Transport und Entsorgung.',
    ],
    [
        'Ich kann für drei Altgeräte die möglichen Schadstoffe nennen.',
        'Ich kann erklären, warum ein Kühlgerät nicht zerlegt wird.',
        'Ich kann eine Entsorgung so dokumentieren, dass sie nachvollziehbar ist.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Bild eines Containers auf einer Baustelle, in dem ein Kühlgerät, Leuchtstoffröhren und Bauschutt liegen. Frage: Was ist hier problematisch?'),
        ph('Fallarbeit', 45, 'Gruppenarbeit', 'Drei Gruppen bearbeiten je einen Fall mit Informationsblatt (Elektro- und Elektronikgerätegesetz, Hinweise zu Kältemitteln, Quecksilber und asbesthaltigen Speicheröfen): enthaltene Stoffe, Gefahren beim Ausbau, Verpackung und Transport, Rücknahmestelle, Nachweis. Beim Nachtspeicherofen gilt das Vorgehen aus LF 2: erst Typenschild und Herstellerangaben prüfen, bei Verdacht nicht öffnen.'),
        ph('Checkliste', 25, 'Plenum', 'Die Gruppen stellen ihre Fälle vor. Die Klasse führt die Ergebnisse zu einer Checkliste für die Baustelle zusammen und ergänzt, welche Rohstoffe bei sachgerechter Behandlung zurückgewonnen werden.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Jede Person ordnet drei weitere Gegenstände (Batteriespeicher, Netzteil, Kabelreste) einem Entsorgungsweg zu.'),
    ],
    ('Fallarbeit', 'Welche Gefahr nennt die Gruppe für das Kühlgerät?', 'Wird nur das Gewicht genannt, auf den Kältekreislauf hinweisen: Beschädigte Leitungen setzen Kältemittel frei, die zum Teil stark klimawirksam sind.'),
    'Checkliste „Altgerät ausbauen und entsorgen“ für die Baustelle.',
    None,
    (['Leuchtstofflampe und LED-Lampe als Anschauung', 'Typenschilder oder Fotos von Nachtspeicheröfen'],
     ['Informationsblatt zu Elektro- und Elektronikgerätegesetz und Rücknahmestellen (aktuellen Stand prüfen)', 'Fallkarten']),
    [
        fv('Ein Altgerät gehört dem Kunden, also ist seine Entsorgung nicht Aufgabe des Betriebs.', 'Wer das Gerät ausbaut, ist für den sicheren Ausbau verantwortlich und berät über den Entsorgungsweg. Häufig übernimmt der Betrieb die Entsorgung als Leistung und dokumentiert sie.'),
        fv('Bei einer zerbrochenen Energiesparlampe ist sofort aufzusaugen.', 'Der Staubsauger verteilt Quecksilber in der Raumluft. Richtig ist lüften, Scherben mit Karton und Klebeband aufnehmen und dicht verschlossen entsorgen.'),
    ],
    ('Sie tauschen bei einer Kundin einen Nachtspeicherofen von 1972 gegen eine Infrarotheizung. Beschreiben Sie das Vorgehen vom Termin bis zur Entsorgung.',
     'Vorab Typenschild und Herstellerangaben prüfen, bei möglichem Asbest nicht öffnen und Fachbetrieb mit Zulassung beauftragen; spannungsfrei schalten, Gerät geschlossen ausbauen und verpacken; Entsorgung über zugelassene Stelle mit Nachweis; Kundin über das Vorgehen informieren. Gute Antworten nennen auch den Arbeitsschutz.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefahren für Menschen und Umwelt beim Ausbau. Überprüfbar über die Aufgabe.'),
     gk(10, 'gefoerdert', 'Die Klasse erstellt selbst ein Werkzeug für die Baustelle.')],
)

PV = idee(
    'PV-Anlage mit Speicher für ein Einfamilienhaus planen',
    'Die Klasse plant für ein Einfamilienhaus eine Photovoltaikanlage mit Batteriespeicher als Kundenauftrag: Dachfläche, Leistung, Wechselrichter, Schutzeinrichtungen, Eigenverbrauch und Autarkiegrad. Die Beratung stellt ökonomische und ökologische Aspekte gegenüber.',
    '6 UE', [5], [7, 13], ['Dezentrale und regenerative Energieversorgung', 'Fotovoltaik, Speicher und Ladepunkte'],
    'Welche PV-Anlage mit Speicher passt zu einer Familie, und wie stellt die Klasse Nutzen und Grenzen ehrlich dar?',
    [
        'Die Lernenden bestimmen aus Dachfläche und Ausrichtung die mögliche Leistung und schätzen den Jahresertrag ab.',
        'Die Lernenden beschreiben Aufbau und Schutzeinrichtungen einer PV-Anlage mit Speicher (Gleichstromseite, Wechselrichter, Netz- und Anlagenschutz, Zähler).',
        'Die Lernenden berechnen Eigenverbrauch, Autarkiegrad und vermiedene Emissionen und beraten den Kunden mit Varianten.',
    ],
    [
        'Ich kann aus Dachfläche und Modulleistung die Anlagenleistung berechnen.',
        'Ich kann Eigenverbrauch und Autarkiegrad unterscheiden.',
        'Ich kann einem Kunden erklären, wann ein Speicher sinnvoll ist.',
    ],
    [
        ph('Einstieg', 20, 'Plenum', 'Kundenauftrag: Familie mit zwei Kindern, Jahresverbrauch 4500 kWh, Süddach mit 40 m², Wunsch nach „möglichst unabhängig“. Die Lernenden notieren Fragen, die sie der Familie stellen würden.'),
        ph('Erarbeitung', 70, 'Gruppenpuzzle', 'Expertengruppen erarbeiten Module und Ertrag, Wechselrichter und Speicher, Netzanschluss und Zähler, Schutzeinrichtungen (Überspannungsschutz, Trennstellen, Brandschutz, Arbeiten an Gleichstromkreisen). Danach erklären sie sich in gemischten Gruppen gegenseitig ihre Teile.'),
        ph('Planung', 90, 'Gruppenarbeit', 'Die Gruppen legen die Anlagenleistung fest, schätzen den Jahresertrag (spezifischer Ertrag als Beispielwert) und bestimmen Eigenverbrauch und Autarkiegrad ohne und mit Speicher (Anteile als Beispielwerte der Lehrkraft). Sie skizzieren ein Übersichtsschaltbild und berechnen die vermiedenen Emissionen mit dem Emissionsfaktor aus LF 5.'),
        ph('Beratung', 60, 'Rollenspiel', 'Jede Gruppe berät die Familie (gespielt von einer anderen Gruppe) mit zwei Varianten: ohne Speicher und mit Speicher. Sie nennt Kosten als Beispielwerte, Ertrag, Eigenverbrauch und Emissionen und weist auf Annahmen hin.'),
        ph('Sicherung', 30, 'Plenum', 'Die Klasse vergleicht die Empfehlungen und hält fest, wovon die Wirtschaftlichkeit eines Speichers abhängt (Verbrauchsprofil, Preise, Einspeisevergütung). Ausblick: Ladepunkt für ein Elektroauto als weiterer Verbraucher.'),
    ],
    ('Planung', 'Wie hoch ist der Autarkiegrad der Gruppe ohne Speicher?', 'Nennen Gruppen Werte nahe 100 %, Erzeugung und Verbrauch über den Tag und das Jahr skizzieren: Abends und im Winter wird Energie aus dem Netz bezogen.'),
    'Übersichtsschaltbild, Ertrags- und Eigenverbrauchsrechnung und eine Kundenberatung mit zwei Varianten.',
    None,
    (['Tabellenbuch', 'Übungsanlage oder Komponenten einer PV-Anlage, falls vorhanden'],
     ['Kundenauftrag mit Dachdaten', 'Spezifischer Ertrag, Eigenverbrauchsanteile, Preise und Emissionsfaktor als Beispielwerte (aktuell prüfen)', 'Datenblätter von Modulen, Wechselrichter und Speicher']),
    [
        fv('Mit einer PV-Anlage ist ein Haus vom Netz unabhängig.', 'Erzeugung und Verbrauch fallen zeitlich auseinander. Ohne Speicher wird nur ein Teil selbst genutzt, auch mit Speicher bleibt im Winter ein Netzbezug. Unabhängig ist das Haus nur bilanziell, nicht zu jedem Zeitpunkt.'),
        fv('Ein größerer Speicher ist immer wirtschaftlicher.', 'Ab einer gewissen Größe wird der Speicher in vielen Nächten nicht mehr voll geladen oder entladen. Die zusätzliche Kapazität kostet dann mehr, als sie einspart.'),
    ],
    ('Auf einem Dach finden 20 Module mit je 420 W Platz. Der spezifische Ertrag beträgt 950 kWh je kWp und Jahr (Beispielwert). Der Haushalt verbraucht 4500 kWh, ohne Speicher nutzt er 30 % des Ertrags selbst. Berechnen Sie Anlagenleistung, Jahresertrag, Eigenverbrauch und Autarkiegrad.',
     'Leistung 20 · 0,42 kW = 8,4 kWp; Ertrag 8,4 · 950 ≈ 7980 kWh; Eigenverbrauch 0,3 · 7980 ≈ 2390 kWh; Autarkiegrad 2390 / 4500 ≈ 53 %. Gute Antworten unterscheiden Eigenverbrauchsanteil (bezogen auf den Ertrag) und Autarkiegrad (bezogen auf den Verbrauch).'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden beurteilen eine Investition über ihre Nutzungsdauer und unter Annahmen. Überprüfbar über die Aufgabe.'),
     gk(3, 'gefoerdert', 'Technik, Wirtschaftlichkeit und Klimawirkung werden gemeinsam betrachtet.')],
)

LADEPUNKT = idee(
    'Ladepunkt für Elektromobilität in einem Mehrfamilienhaus planen',
    'Für die Tiefgarage eines Mehrfamilienhauses mit begrenzter Anschlussleistung plant die Klasse Ladepunkte mit Lastmanagement. Sie dimensioniert Leitung und Schutzeinrichtungen und stellt dar, wie alle Parteien gerecht laden können.',
    '4 UE', [5], [7, 11], ['Fotovoltaik, Speicher und Ladepunkte'],
    'Wie plant die Klasse Ladepunkte so, dass alle Bewohner laden können, ohne dass der Hausanschluss vergrößert werden muss?',
    [
        'Die Lernenden unterscheiden Ladebetriebsarten und Ladeleistungen im privaten Bereich und nennen die erforderlichen Schutzeinrichtungen.',
        'Die Lernenden berechnen den Leistungsbedarf mehrerer Ladepunkte mit und ohne Lastmanagement.',
        'Die Lernenden stellen eine Lösung dar, die die Leistung gerecht auf die Parteien verteilt.',
    ],
    [
        'Ich kann die Schutzeinrichtungen eines Ladepunkts nennen und begründen.',
        'Ich kann berechnen, wie viel Leistung für mehrere Ladepunkte zur Verfügung steht.',
        'Ich kann erklären, wie ein Lastmanagement die Leistung aufteilt.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Auftrag der Hausverwaltung: Zwölf Stellplätze, zunächst sechs Elektroautos, später mehr. Der Hausanschluss hat eine freie Leistung von 44 kW. Frage: Was passiert, wenn alle am Abend gleichzeitig mit 11 kW laden?'),
        ph('Information', 35, 'Partnerarbeit', 'Mit Datenblättern und Informationsblatt erarbeiten die Paare Wallbox, Ladeleistung, Fehlerstromschutz einschließlich Gleichfehlerstromerkennung, Leitungsschutz, Anmeldung beim Netzbetreiber und das Prinzip des dynamischen Lastmanagements.'),
        ph('Planung', 75, 'Gruppenarbeit', 'Die Gruppen berechnen den Leistungsbedarf ohne Lastmanagement, legen eine Aufteilung mit Lastmanagement fest, dimensionieren Zuleitung und Schutzeinrichtungen für einen Unterverteiler und skizzieren den Aufbau. Sie prüfen, ob eine vorhandene PV-Anlage auf dem Dach eingebunden werden kann.'),
        ph('Vorstellung', 45, 'Plenum', 'Die Gruppen stellen ihre Lösung der Hausverwaltung vor (Rollenspiel). Die Klasse diskutiert, nach welchen Regeln die Leistung verteilt wird (gleiche Anteile, nach Ankunftszeit, nach gewünschter Abfahrtszeit) und was jeweils gerecht ist.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Jede Person hält die Schutzeinrichtungen eines Ladepunkts und die Rechnung für den Leistungsbedarf fest.'),
    ],
    ('Planung', 'Wie viele Autos können gleichzeitig mit voller Leistung laden?', 'Rechnen Gruppen mit der Summe aller Ladepunkte, an die freie Leistung des Hausanschlusses erinnern und die Teilung mit Lastmanagement wiederholen.'),
    'Ladekonzept mit Leistungsrechnung, Schutzeinrichtungen und Verteilregel für die Hausverwaltung.',
    None,
    (['Tabellenbuch', 'Wallbox oder Datenblätter'],
     ['Auftrag der Hausverwaltung', 'Informationsblatt zu Normen, Anmeldung und Lastmanagement (aktuellen Stand prüfen)']),
    [
        fv('Ein Elektroauto muss jeden Abend mit voller Leistung geladen werden.', 'Die tägliche Fahrstrecke benötigt meist nur einen Teil der Batteriekapazität. Über die Nacht genügt oft eine geringere Ladeleistung, die das Lastmanagement zuteilt.'),
        fv('Mehr Ladepunkte erfordern immer einen größeren Hausanschluss.', 'Ein Lastmanagement teilt die verfügbare Leistung auf. Erst wenn der Energiebedarf aller Fahrzeuge über die Standzeit nicht mehr gedeckt wird, ist ein größerer Anschluss nötig.'),
    ],
    ('Für sechs Ladepunkte mit je 11 kW stehen 33 kW zur Verfügung. Die Autos stehen von 19 bis 7 Uhr und benötigen je 15 kWh. Berechnen Sie die Leistung je Ladepunkt bei gleicher Aufteilung und prüfen Sie, ob alle Autos bis zum Morgen geladen sind.',
     'Ohne Lastmanagement 6 · 11 kW = 66 kW, zu viel. Gleiche Aufteilung 33 kW / 6 = 5,5 kW je Ladepunkt; Ladezeit 15 kWh / 5,5 kW ≈ 2,7 h, also deutlich vor 7 Uhr geladen. Gute Antworten folgern, dass die verfügbare Leistung für weitere Ladepunkte reicht, solange der Energiebedarf über die Standzeit gedeckt ist.'),
    [gk(12, 'gefoerdert', 'Die Klasse diskutiert, nach welcher Regel die gemeinsame Leistung gerecht verteilt wird.'),
     gk(3, 'ueberpruefbar', 'Elektrotechnische Dimensionierung und Organisation der Nutzung werden verbunden. Überprüfbar über die Aufgabe.')],
)

BILANZ = idee(
    'Energie- und Ressourcenbilanz eines gebäudetechnischen Projekts',
    'Im Projekt des Lernfelds ergänzt jede Gruppe ihre Planung um eine Bilanz aus Energiebedarf, Emissionen und Entsorgung und bereitet für die Übergabe einen Abschnitt zu Umweltverträglichkeit und Recycling vor. Sie nutzt die Methoden aus den früheren Lernfeldern.',
    '6 UE', [5, 10, 11], [9, 12], ['Umweltverträglichkeit und Recyclingmöglichkeiten bei der Übergabe', 'Ökonomische und ökologische Bewertung des Projekts'],
    'Wie wirkt sich das eigene Projekt über seinen Lebensweg auf Energiebedarf, Klima und Ressourcen aus, und was erfährt der Kunde darüber bei der Übergabe?',
    [
        'Die Lernenden erstellen für ihr Projekt eine Verbraucherliste mit Jahresenergiebedarf und Emissionen.',
        'Die Lernenden ordnen den Hauptkomponenten Recyclingmöglichkeiten und Entsorgungswege zu und dokumentieren sie mit einem Entsorgungsprotokoll.',
        'Die Lernenden bewerten das Projektergebnis unter technischen, ökonomischen und ökologischen Aspekten und schlagen eine sparsamere Variante vor.',
    ],
    [
        'Ich kann den Jahresenergiebedarf meines Projekts berechnen.',
        'Ich kann für die Hauptkomponenten sagen, wie sie später verwertet werden.',
        'Ich kann mein Projekt nach den vier Aspekten des Lehrplans bewerten.',
    ],
    [
        ph('Einstieg', 20, 'Plenum', 'Die Lehrkraft stellt den Abschnitt „Energie und Ressourcen“ des Projektberichts vor. Die Klasse wiederholt die Methoden aus den früheren Lernfeldern: Emissionsfaktor (LF 5), Energielabel und Entsorgung (LF 10), Ertrag und Eigenverbrauch (LF 11).'),
        ph('Bilanz', 90, 'Gruppenarbeit', 'Die Gruppen erstellen im Rahmen ihrer Projektarbeit Verbraucherliste, Jahresenergiebedarf und Emissionen sowie eine Liste der Hauptkomponenten mit Material, Lebensdauer, Recyclingmöglichkeit und Entsorgungsweg.'),
        ph('Variante', 60, 'Gruppenarbeit', 'Jede Gruppe entwickelt eine Variante mit geringerem Energie- oder Materialbedarf (zum Beispiel Präsenzsteuerung, effizientere Komponenten, modulare Erweiterbarkeit) und vergleicht Kosten und Einsparung.'),
        ph('Übergabe', 70, 'Plenum', 'Die Gruppen üben die Übergabe an den Kunden mit einem kurzen Abschnitt zu Umweltverträglichkeit und Recycling und legen ein Entsorgungsprotokoll für ausgebaute Teile vor. Die Klasse gibt Rückmeldung nach den vier Aspekten des Lehrplans (arbeitsorganisatorisch, technisch, ökonomisch, ökologisch).'),
        ph('Sicherung', 30, 'Einzelarbeit', 'Jede Person überarbeitet den Abschnitt ihrer Gruppe nach den Rückmeldungen und hält fest, welche Methode aus den früheren Lernfeldern ihr am meisten geholfen hat.'),
    ],
    ('Bilanz', 'Welche Komponente hat in der Bilanz der Gruppe den größten Energiebedarf?', 'Fehlen Verbraucher mit Dauerbetrieb (Netzteile, Bussystem, Router), gemeinsam den Bereitschaftsbetrieb aus Jgst. 10 wiederholen.'),
    'Abschnitt „Energie und Ressourcen“ im Projektbericht mit Bilanz, sparsamerer Variante und Entsorgungsprotokoll.',
    ('Kunde des Projekts, freiwillig Ausbildungsbetrieb', 'Die Übergabe enthält Hinweise, die dem Kunden über die Nutzungsdauer helfen. Wer möchte, stellt die Vorlage für das Entsorgungsprotokoll im Ausbildungsbetrieb vor, als Angebot.'),
    (['Projektunterlagen der Gruppen', 'Tabellenbuch'],
     ['Gliederung des Abschnitts „Energie und Ressourcen“', 'Vorlage Entsorgungsprotokoll', 'Emissionsfaktor und Arbeitspreis als Beispielwerte (aktuell prüfen)']),
    [
        fv('Bei einem kleinen Projekt spielt Energiebedarf keine Rolle.', 'Viele Komponenten der Gebäudetechnik laufen ununterbrochen über Jahrzehnte. Auch kleine Dauerleistungen ergeben über die Nutzungsdauer einen deutlichen Energiebedarf.'),
        fv('Recycling ist Sache des Entsorgers.', 'Wie gut ein Gerät verwertet werden kann, wird bei Auswahl und Montage mitbestimmt (Trennbarkeit, Dokumentation, Kennzeichnung). Der Hinweis bei der Übergabe hilft dem Kunden, die Geräte später richtig zurückzugeben.'),
    ],
    ('Ein Bussystem mit zwölf Geräten nimmt im Dauerbetrieb insgesamt 9 W auf. Berechnen Sie den Energiebedarf über 20 Jahre, die Kosten bei 0,35 € je kWh und die Emissionen bei 0,4 kg je kWh (Beispielwerte). Beurteilen Sie das Ergebnis.',
     '9 W · 8760 h ≈ 79 kWh pro Jahr; über 20 Jahre ≈ 1580 kWh; ≈ 550 €; ≈ 630 kg CO₂. Beurteilung: gering im Vergleich zu Heizung oder Beleuchtung, aber bei der Auswahl der Komponenten zu berücksichtigen, vor allem wenn die Einsparung durch das System kleiner ausfällt als geplant.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden beurteilen ihr Projekt über die gesamte Nutzungsdauer. Überprüfbar über Projektbericht und Aufgabe.'),
     gk(5, 'gefoerdert', 'Die Gruppen erarbeiten Bilanz und Variante gemeinsam.')],
)

NACHRUESTUNG = idee(
    'Nachrüstung eines Bestandsgebäudes mit Gebäudesystemtechnik bewerten',
    'Für ein Bürogebäude mit konventioneller Installation erarbeitet die Klasse zwei Vorschläge zur Anpassung (zum Beispiel Präsenz- und tageslichtabhängige Beleuchtung, Einzelraumregelung über Funk) und wählt nach technischen, ökonomischen und ökologischen Aspekten einen aus.',
    '4 UE', [7, 9, 12], [7, 9, 12], ['Lösung unter technischen, ökonomischen und ökologischen Aspekten auswählen'],
    'Welche Anpassung eines bestehenden Gebäudes empfiehlt die Klasse, wenn Eingriff, Kosten und Einsparung gegeneinander abgewogen werden?',
    [
        'Die Lernenden erfassen eine Bestandsinstallation mit Plänen und Typenschildern und benennen Schnittstellen für eine Nachrüstung.',
        'Die Lernenden vergleichen eine drahtgebundene und eine funkbasierte Nachrüstung nach technischen, ökonomischen und ökologischen Aspekten.',
        'Die Lernenden begründen ihre Auswahl in einer Kundenberatung mit Einsparung und Amortisationszeit.',
    ],
    [
        'Ich kann eine Bestandsanlage aus Unterlagen beschreiben.',
        'Ich kann zwei Lösungen mit einer Bewertungsmatrix vergleichen.',
        'Ich kann eine Amortisationszeit berechnen und ihre Grenzen nennen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft stellt den Bestand vor: Bürogebäude von 1995, Leuchtstofflampen, Heizkörper mit Thermostatköpfen, wenig Platz in den Verteilungen. Der Kunde möchte Energie sparen, ohne die Büros lange zu sperren.'),
        ph('Bestandsaufnahme', 35, 'Partnerarbeit', 'Mit Installationsplänen, Fotos und Typenschildern beschreiben die Paare den Bestand und markieren Schnittstellen und Einschränkungen (Platz, Leitungswege, Brandschutz, mögliche Schadstoffe nach LF 2).'),
        ph('Varianten', 70, 'Gruppenarbeit', 'Die Gruppen entwickeln zwei Varianten (drahtgebunden mit neuer Busleitung, funkbasiert mit vorhandenen Leitungen) und bewerten sie in einer Matrix: Eingriff, Kosten, Einsparung, Lebensdauer, Batterien und Elektronikabfall, Erweiterbarkeit. Kosten und Einsparungen sind Beispielwerte der Lehrkraft.'),
        ph('Beratung', 45, 'Rollenspiel', 'Die Gruppen beraten den Kunden mit ihrer Empfehlung, Amortisationszeit und einem Hinweis auf die Grenzen der Rechnung. Die Klasse wertet aus, welche Argumente überzeugt haben und warum.'),
        ph('Sicherung', 15, 'Einzelarbeit', 'Jede Person hält fest, welche Aspekte bei einer Nachrüstung im Bestand zusätzlich zu einer Neuinstallation zu prüfen sind.'),
    ],
    ('Varianten', 'Wie hat die Gruppe Batterien und Elektronikabfall in der Matrix bewertet?', 'Fehlt der Punkt, nachfragen, wie lange Batterien in Funksensoren halten und was beim Wechsel anfällt.'),
    'Bewertungsmatrix mit zwei Varianten und eine Kundenempfehlung mit Amortisationszeit.',
    None,
    (['Installationspläne und Fotos eines Bestandsgebäudes', 'Datenblätter drahtgebundener und funkbasierter Komponenten'],
     ['Beispielwerte für Kosten und Einsparungen', 'Vorlage Bewertungsmatrix']),
    [
        fv('Funklösungen sind immer die bessere Wahl im Bestand.', 'Funk vermeidet neue Leitungen, bringt aber Batterien, Reichweitenfragen und eine kürzere Lebensdauer einzelner Komponenten mit sich. Welche Lösung besser ist, hängt vom Gebäude und der Nutzung ab.'),
        fv('Die Amortisationszeit entscheidet allein.', 'Sie hängt stark von angenommenen Preisen ab und berücksichtigt weder Komfort noch Emissionen. Sie ist ein Kriterium neben anderen.'),
    ],
    ('Eine Nachrüstung kostet 6000 € und spart jährlich 4200 kWh bei 0,30 € je kWh (Beispielwerte). Berechnen Sie die einfache Amortisationszeit und die jährlich vermiedenen Emissionen bei 0,4 kg je kWh. Nennen Sie zwei Grenzen der Rechnung.',
     'Einsparung 4200 kWh · 0,30 € = 1260 € pro Jahr; Amortisation 6000 / 1260 ≈ 4,8 Jahre; Emissionen 4200 · 0,4 ≈ 1680 kg CO₂ pro Jahr. Grenzen: Preisänderungen, tatsächliches Nutzerverhalten, Wartung und Batterietausch, Restwert und Lebensdauer.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Zielkonflikte zwischen Eingriff, Kosten und Umweltwirkung ab. Überprüfbar über Matrix und Aufgabe.'),
     gk(2, 'gefoerdert', 'Die Bewertung berücksichtigt die künftige Nutzung und Erweiterbarkeit.')],
)

# ---------------------------------------------------------------- Lernfelder


def lf(nr, titel, jgst, fach, stunden, fpl, seite, kompetenz, bezuege, ideen, hinweis=''):
    return {'nr': nr, 'titel': titel, 'jgst': jgst, 'fach': fach, 'stunden': stunden, 'fpl': fpl,
            'fundstelle': f'LPR S. {seite}', 'kompetenz': kompetenz, 'bezuege': bezuege, 'ideen': ideen, 'hinweis': hinweis}


S = lambda seite, wo: f'LPR S. {seite}, {wo}'

LF = [
    lf(1, 'Elektrotechnische Systeme analysieren, Funktionen prüfen und Fehler beheben', '10', 'sgt', 84, 24, 12,
       'Betriebliche Arbeitsaufträge analysieren, elektrotechnische Systeme auf Anlagen-, Geräte-, Baugruppen- und Bauelementeebene untersuchen, elektrische Größen messtechnisch und rechnerisch bestimmen, Funktionen prüfen und Fehler unter Beachtung des Sicherheits- und Gesundheitsschutzes beheben.',
       [
           bz('direkt', 'Sicherheits- und Gesundheitsschutz', 'Die Schülerinnen und Schüler planen die Umsetzung der Arbeitsaufträge unter Beachtung des Sicherheits- und Gesundheitsschutzes (DGUV) und handeln bei Prüfung und Fehlersuche verantwortungsbewusst (Gefahren des elektrischen Stromes, Sicherheitsregeln, Arbeitsschutz).', S(12, 'Zielformulierung Absatz 2 und 5'), [3, 8]),
           bz('indirekt', 'Elektrische Grundgrößen und Messverfahren', 'Bei den elektrischen Grundgrößen und Messverfahren lassen sich Leistungsaufnahme und Energiebedarf von Geräten einführen. Darauf bauen die späteren Lernfelder auf.', S(12, 'Zielformulierung Absatz 4 und 5, Inhalte'), [7, 12]),
       ],
       [alt('Leistungsaufnahme von Geräten messen', ['Elektrische Grundgrößen und Messverfahren']),
        alt('Gefährdungen an einem Arbeitsplatz der Schulwerkstatt', ['Sicherheits- und Gesundheitsschutz'])]),
    lf(2, 'Elektrische Systeme planen und installieren', '10', 'iet', 84, 24, 13,
       'Kundenaufträge zur Energieversorgung von Anlagen und Geräten analysieren, Installationen unter Berücksichtigung von Netzsystemen und Schutzmaßnahmen planen, Kosten berechnen und Angebote erstellen, Komponenten bemessen und auswählen, Anlagen errichten, prüfen und an Kunden übergeben.',
       [
           bz('explizit', 'Komponenten unter funktionalen, ökonomischen und ökologischen Aspekten auswählen', 'Sie bemessen die Komponenten und wählen diese unter funktionalen, ökonomischen und ökologischen Aspekten aus', S(13, 'Zielformulierung Absatz 3'), [12], zitat=True),
           bz('direkt', 'Energiebedarf', 'Bei der Analyse von Kundenaufträgen werten die Schülerinnen und Schüler Informationen zu Sicherheitsbestimmungen, Energiebedarf und Betriebsmittelkenndaten aus.', S(13, 'Zielformulierung Absatz 1'), [7]),
           bz('direkt', 'Gesundheitsgefährdende Baustoffe und Brandschutz', 'Sie informieren sich über die Gefahren des elektrischen Stromes, gesundheitsgefährdender Baustoffe (Asbest) sowie des baulichen und vorbeugenden Brandschutzes.', S(13, 'Zielformulierung Absatz 1'), [3, 8], zitat=True),
           bz('indirekt', 'Kostenberechnung und Angebot', 'Bei Kostenberechnung, Angebotserstellung und Aufmaß lassen sich neben den Errichtungskosten auch die Energiekosten im Betrieb darstellen.', S(13, 'Zielformulierung Absatz 2 und 5'), [8, 12]),
       ],
       [alt('Energiebedarf einer Anlage ermitteln', ['Energiebedarf', 'Kostenberechnung und Angebot']),
        alt('Betriebsmittel nach ökologischen Aspekten auswählen', ['Komponenten unter funktionalen, ökonomischen und ökologischen Aspekten auswählen']),
        ASBEST]),
    lf(3, 'Steuerungen und Regelungen analysieren und realisieren', '10', 'st', 72, 24, 14,
       'Anlagen und Geräte nach Kundenaufträgen analysieren und ihren Aufbau visualisieren, Steuerungen und Regelungen planen, Realisierungstechniken vergleichen und bewerten, Steuerungen und Regelungen realisieren, ändern, in Betrieb nehmen und dokumentieren.',
       [
           bz('explizit', 'Steuerungstechniken ökonomisch, ökologisch und sicherheitstechnisch bewerten', 'Sie vergleichen Techniken zur Realisierung von Steuerungen und Regelungen, bewerten deren Vor- und Nachteile auch unter ökonomischen, ökologischen und sicherheitstechnischen Aspekten', S(14, 'Zielformulierung Absatz 3'), [7, 12], zitat=True),
           bz('indirekt', 'Sensoren, Aktoren und Betriebswerte', 'Mit Sensoren, Aktoren und der messtechnischen Erfassung von Betriebswerten lässt sich zeigen, wie eine Steuerung Verbraucher nur bei Bedarf einschaltet.', S(14, 'Zielformulierung Absatz 1 und 4, Inhalte'), [7, 9]),
       ],
       [alt('Bedarfsgerechtes Schalten bei einer Steuerungsänderung', ['Steuerungstechniken ökonomisch, ökologisch und sicherheitstechnisch bewerten', 'Sensoren, Aktoren und Betriebswerte'])]),
    lf(4, 'Informationstechnische Systeme bereitstellen', '10', 'its', 72, 12, 15,
       'Informationstechnische Systeme nach Pflichtenheft analysieren und planen, Hard- und Softwarekomponenten auswählen und beschaffen, Systeme installieren, konfigurieren und in Netzwerke einbinden, Datensicherheit und Datenschutz umsetzen, Fehler beheben und Ergebnisse präsentieren.',
       [
           bz('explizit', 'Umweltverträglichkeit bei der Auswahl', 'Die Schülerinnen und Schüler wählen Hard- und Softwarekomponenten unter Berücksichtigung von Funktion, Leistung, Einsatzgebiet, Kompatibilität, Ökonomie und Umweltverträglichkeit aus und beschaffen diese.', S(15, 'Zielformulierung Absatz 3'), [12]),
           bz('indirekt', 'Beschaffung und Konfiguration', 'Beschaffung, Installation und Konfiguration bieten einen Anknüpfungspunkt für Energieeinstellungen und die Lebensdauer von Geräten.', S(15, 'Zielformulierung Absatz 3 und 4'), [7, 12]),
           bz('direkt', 'Ergonomische Arbeitsplatzgestaltung', 'Der Plan nennt als Inhalt die ergonomische Arbeitsplatzgestaltung.', S(15, 'Zielformulierung Absatz 2, Inhalte'), [3, 8]),
       ],
       [alt('Hardwareauswahl mit Bewertungsmatrix', ['Umweltverträglichkeit bei der Auswahl', 'Beschaffung und Konfiguration']),
        alt('Energieeinstellungen eines Arbeitsplatzrechners', ['Beschaffung und Konfiguration']),
        alt('Ergonomie eines Bildschirmarbeitsplatzes prüfen', ['Ergonomische Arbeitsplatzgestaltung'])]),
    lf(5, 'Elektroenergieversorgung und Sicherheit von Anlagen und Geräten konzipieren', '11', 'iet', 84, 24, 17,
       'Kundenaufträge zur Elektroenergieversorgung mit Wechsel- und Drehstromsystemen analysieren und nach funktionalen, ökonomischen und ökologischen Aspekten klassifizieren, Anlagen unter Berücksichtigung von Netzsystemen und Schutzmaßnahmen dimensionieren, Betriebsmittel prüfen, in Betrieb nehmen und Kunden einweisen.',
       [
           bz('explizit', 'Elektroenergieversorgung nach ökologischen Aspekten klassifizieren', 'Die Schülerinnen und Schüler analysieren Kundenaufträge zur Elektroenergieversorgung und klassifizieren diese nach funktionalen, ökonomischen und ökologischen Aspekten.', S(17, 'Zielformulierung Absatz 1'), [7, 13]),
           bz('explizit', 'Umweltverträglichkeit', 'Umweltverträglichkeit', S(17, 'Zielformulierung Absatz 1, Inhalte'), [12, 13], zitat=True),
           bz('indirekt', 'Netzsysteme und Spannungsebenen', 'Netzsysteme, Spannungsebenen sowie Schalt- und Verteilungsanlagen bieten einen Anknüpfungspunkt für die Herkunft der elektrischen Energie und die Veränderung der Netze durch erneuerbare Energien.', S(17, 'Zielformulierung Absatz 2, Inhalte'), [7, 9]),
           bz('direkt', 'Schutz gegen elektrischen Schlag, Arbeitsschutz und Unfallverhütung', 'Die Schülerinnen und Schüler kontrollieren bei Errichtung, Inbetriebnahme und Instandhaltung die Einhaltung von Normen, Vorschriften und Regeln zum Schutz gegen elektrischen Schlag, zum Arbeitsschutz und zur Unfallverhütung.', S(17, 'Zielformulierung Absatz 5'), [3, 8]),
       ],
       [alt('Erzeugungsmix und CO₂-Emissionen je Kilowattstunde', ['Elektroenergieversorgung nach ökologischen Aspekten klassifizieren', 'Umweltverträglichkeit']),
        alt('Spannungsebenen und Einspeisung erneuerbarer Energien', ['Netzsysteme und Spannungsebenen']),
        alt('Schutzmaßnahmen in einer Werkstattinstallation prüfen', ['Schutz gegen elektrischen Schlag, Arbeitsschutz und Unfallverhütung'])],
       'Das Lernfeld ist laut LPR (S. 11) bei Elektronikern und Informationselektronikern auf den gleichen Kompetenzen aufgebaut.'),
    lf(6, 'Elektrotechnische Systeme analysieren und prüfen', '11', 'sgt', 60, 12, 16,
       'Fehlersymptome im Kundengespräch erfassen, Fehler mit Fehlersuchstrategien eingrenzen, Prüf- und Messmittel auswählen, Anlagen und Geräte prüfen, instand setzen und übergeben, Kunden nach ökonomischen Aspekten über die Art der Fehlerbehebung beraten.',
       [
           bz('indirekt', 'Kundenberatung zur Art der Fehlerbehebung', 'Die Schülerinnen und Schüler beraten die Kunden nach ökonomischen Aspekten über die Art der Fehlerbehebung. Daran lässt sich die Entscheidung zwischen Instandsetzung und Austausch auch unter dem Gesichtspunkt der Ressourcenschonung anschließen.', S(16, 'Zielformulierung Absatz 5'), [12]),
           bz('direkt', 'Arbeits- und Gesundheitsschutz bei Prüfungen', 'Sichtprüfungen, Erprobungen und Messungen an Komponenten von Anlagen erfolgen nach den Vorschriften des Arbeits- und Gesundheitsschutzes, Geräte und Anlagen werden auf betriebssichere Funktion geprüft.', S(16, 'Zielformulierung Absatz 4 und 5'), [3, 8]),
       ],
       [alt('Instandsetzung und Austausch im Vergleich', ['Kundenberatung zur Art der Fehlerbehebung']),
        alt('Prüfung ortsveränderlicher Geräte im Betrieb', ['Arbeits- und Gesundheitsschutz bei Prüfungen'])],
       'Der Plan nennt nur ökonomische Aspekte der Kundenberatung, deshalb ist der Bezug als indirekt eingestuft.'),
    lf(7, 'Steuerungen und Regelungen für Systeme programmieren und realisieren', '11', 'st', 84, 24, 18,
       'Kundenaufträge zur Steuerung und Regelung analysieren, Lasten- und Pflichtenheft erstellen, Lösungen abwägen und eine unter ökonomischen und ökologischen Aspekten optimierte Lösung auswählen, Komponenten programmieren und parametrieren, auch in Bussystemen der Gebäudesystemtechnik, prüfen und übergeben.',
       [
           bz('explizit', 'Ökonomisch und ökologisch optimierte Lösung', 'Die Schülerinnen und Schüler wählen eine unter ökonomischen und ökologischen Aspekten optimierte Lösung aus.', S(18, 'Zielformulierung Absatz 3'), [7, 12], zitat=True),
           bz('indirekt', 'Bussysteme und Gebäudesystemtechnik', 'Bussysteme und Gebäudesystemtechnik bieten einen Anknüpfungspunkt, um Heizung, Beleuchtung und Verbraucher bedarfsgerecht zu steuern.', S(18, 'Zielformulierung Absatz 4, Inhalte'), [7, 11]),
       ],
       [EINZELRAUM]),
    lf(8, 'Energiewandlungssysteme auswählen und integrieren', '11', 'st', 72, 24, 19,
       'Kundenanforderungen an Energiewandlungssysteme analysieren, Systeme mit Drehfrequenzsteuerung und Stromrichtern planen, Geräte und Schutzeinrichtungen nach funktionalen, wirtschaftlichen und nachhaltigen Aspekten auswählen und dimensionieren, installieren, parametrieren, prüfen und übergeben.',
       [
           bz('explizit', 'Auswahl nach nachhaltigen Aspekten und Energieeffizienzklassen', 'Die Schülerinnen und Schüler wählen die Geräte, Baugruppen und Schutzeinrichtungen nach funktionalen, wirtschaftlichen und nachhaltigen Aspekten (Energieeffizienzklassen) aus.', S(19, 'Zielformulierung Absatz 3'), [7, 13]),
           bz('direkt', 'Drehfrequenzsteuerung und Stromrichter', 'Drehfrequenzsteuerung und Stromrichter ermöglichen es, die Leistung eines Antriebs an den tatsächlichen Bedarf anzupassen.', S(19, 'Zielformulierung Absatz 1, Inhalte'), [7, 9]),
       ],
       [alt('Lebenszykluskosten eines Motors', ['Auswahl nach nachhaltigen Aspekten und Energieeffizienzklassen']),
        alt('Drehzahlregelung eines Pumpenantriebs parametrieren und bewerten', ['Drehfrequenzsteuerung und Stromrichter'])]),
    lf(9, 'Kommunikation von Systemen in Wohn- und Zweckbauten planen und realisieren', '12/13', 'ks', 98, 28, 22,
       'Kundenaufträge zu Kommunikationssystemen mit betrieblichen, wirtschaftlichen und rechtlichen Anforderungen abstimmen, Kommunikations- und Bussysteme vergleichen, ein ressourcenschonendes Energiemanagement und eine Visualisierung mit den Kunden abstimmen, Systeme installieren, parametrieren, prüfen und übergeben.',
       [
           bz('explizit', 'Ressourcenschonendes Energiemanagement', 'Dazu stimmen sie mit den Kunden ein ressourcenschonendes Energiemanagement (Nachhaltigkeit) und eine Visualisierung zur Darstellung der Daten und Anlagezustände ab.', S(22, 'Zielformulierung Absatz 2'), [7, 11, 12], zitat=True),
           bz('direkt', 'Gefahrenmelde- und Personenrufanlagen', 'Die Schülerinnen und Schüler installieren, parametrieren und programmieren unter anderem Personenrufanlagen und Gefahrenmeldeanlagen. Sie dienen dem Schutz und der Teilhabe der Bewohner.', S(22, 'Zielformulierung Absatz 4, Inhalte'), [3, 11]),
       ],
       [ENERGIEMANAGEMENT, GEFAHR]),
    lf(10, 'Elektrische Geräte und Anlagen der Haustechnik planen, in Betrieb nehmen und übergeben', '12/13', 'sgt', 84, 14, 20,
       'Anforderungen an die Haustechnik im Kundengespräch ermitteln, Wärmepumpen, Klimaanlagen, Beleuchtungsanlagen, Elektrohausgeräte und Warmwassergeräte unter energietechnischen, ökologischen und ökonomischen Aspekten auswählen, Anlagen und Blitzschutz planen, installieren, prüfen, übergeben sowie Altgeräte fachgerecht entsorgen.',
       [
           bz('explizit', 'Nachhaltigkeit und EU-Energieverbrauchskennzeichnung', 'Sie berücksichtigen dabei energietechnische, ökologische und ökonomische Aspekte (Nachhaltigkeit, EU-Energieverbrauchskennzeichnung).', S(20, 'Zielformulierung Absatz 1'), [7, 12, 13], zitat=True),
           bz('direkt', 'Wärmepumpen und Beleuchtungsanlagen', 'Wärmepumpen, Klimaanlagen und Beleuchtungsanlagen bestimmen einen großen Teil des Energiebedarfs eines Gebäudes.', S(20, 'Zielformulierung Absatz 1, Inhalte'), [7, 13]),
           bz('explizit', 'Fachgerechte und umweltgerechte Entsorgung', 'Sie wechseln defekte Komponenten und Geräte aus und entsorgen diese sowie Restmaterialien fachgerecht. Schadstoffhaltige Komponenten und Geräte entsorgen sie umweltgerecht.', S(20, 'Zielformulierung Absatz 4'), [3, 12], zitat=True),
       ],
       [LABEL, ENTSORGUNG]),
    lf(11, 'Energietechnische Systeme errichten, in Betrieb nehmen und instand halten', '12/13', 'iet', 70, 14, 21,
       'Möglichkeiten zur Bereitstellung elektrischer Energie unter den Aspekten Versorgungssicherheit und Zukunftsorientierung analysieren, Kunden zu dezentralen und regenerativen Versorgungssystemen beraten, Ladestationen, Fotovoltaik und Speicher auswählen und dimensionieren, Systeme errichten, Schalthandlungen durchführen und übergeben.',
       [
           bz('explizit', 'Dezentrale und regenerative Energieversorgung', 'Sie analysieren Netze und dezentrale sowie regenerative Energieversorgungssysteme und beraten Kunden über die Möglichkeiten der Nutzung unter ökonomischen und ökologischen Aspekten', S(21, 'Zielformulierung Absatz 1'), [7, 13], zitat=True),
           bz('direkt', 'Fotovoltaik, Speicher und Ladepunkte', 'Der Plan nennt öffentliche und private Ladestationen sowie Ladepunkte für Elektromobilität, Fotovoltaik und Speichertechniken für regenerative Energien.', S(21, 'Zielformulierung Absatz 3, Inhalte'), [7, 11, 13]),
           bz('direkt', 'Kompensation', 'Kompensation', S(21, 'Zielformulierung Absatz 1, Inhalte'), [7, 9], zitat=True),
       ],
       [PV, LADEPUNKT, alt('Blindleistungskompensation bewerten', ['Kompensation'])]),
    lf(12, 'Energie- und gebäudetechnische Anlagen planen und realisieren', '12/13', 'gst', 70, 28, 23,
       'Kundenaufträge auswerten und Projektziele ableiten, die Auftragsdurchführung mit Projektmanagement und Bauwerksdatenmodellierung planen, Komponenten auswählen, Anlagen errichten und prüfen, an Kunden mit Hinweisen zu Umweltverträglichkeit und Recycling übergeben und das Projekt bewerten.',
       [
           bz('explizit', 'Umweltverträglichkeit und Recyclingmöglichkeiten bei der Übergabe', 'Dabei weisen sie auf Umweltverträglichkeit und spätere Recyclingmöglichkeiten hin (Entsorgungsprotokolle und -nachweise).', S(23, 'Zielformulierung Absatz 5'), [12], zitat=True),
           bz('explizit', 'Ökonomische und ökologische Bewertung des Projekts', 'Die Schülerinnen und Schüler bewerten die Projektergebnisse und Handlungsprozesse unter arbeitsorganisatorischen, technischen, ökonomischen und ökologischen Aspekten.', S(23, 'Zielformulierung Absatz 6'), [9, 12], zitat=True),
       ],
       [BILANZ]),
    lf(13, 'Energie- und gebäudetechnische Systeme anpassen und dokumentieren', '12/13', 'gst', 56, None, 24,
       'Kundenaufträge zur Anpassung energie- und gebäudetechnischer Systeme analysieren, Änderungen mit Bauwerksdatenmodellierung planen, eine Lösung unter technischen, ökonomischen und ökologischen Aspekten auswählen, Anpassungen durchführen, Störungen systematisch beseitigen, übergeben und den Prozess bewerten.',
       [
           bz('explizit', 'Lösung unter technischen, ökonomischen und ökologischen Aspekten auswählen', 'Die Schülerinnen und Schüler wählen unter technischen, ökonomischen und ökologischen Aspekten eine Lösung zur Anpassung energie- und gebäudetechnischer Systeme aus.', S(24, 'Zielformulierung Absatz 3 und 6'), [7, 9, 12], zitat=True),
       ],
       [NACHRUESTUNG],
       'Die LPR weist für dieses Lernfeld keinen Stundenanteil für fachpraktische Lerninhalte aus.'),
]

# ---------------------------------------------------------------- Beruf

QUELLEN_GEMEINSAM = [
    {'art': 'Lehrplanrichtlinien Bayern', 'titel': 'Lehrplanrichtlinien für die Berufsschule, Fachklassen Elektroniker/Elektronikerin, Jahrgangsstufen 10 bis 13', 'herausgeber': 'ISB München im Auftrag des StMUK', 'stand': '2022-02', 'gueltig_ab': 'Schuljahr 2022/23', 'url': 'https://www.isb.bayern.de/fileadmin/user_upload/Berufliche_Schulen/Berufsschule/Lehrplan/bs_lpr_elektroniker_2022.pdf', 'kuerzel': 'LPR'},
    {'art': 'Rahmenlehrplan KMK', 'titel': 'Rahmenlehrplan für den Ausbildungsberuf Elektroniker und Elektronikerin', 'stand': 'Beschluss vom 18.12.2020', 'url': 'https://www.kmk.org/service/servicebereich-berufliche-schulen/downloadbereich-rahmenlehrplaene?tx_fedownloads_single%5Baction%5D=forceDownload&tx_fedownloads_single%5Bcontroller%5D=Downloads&tx_fedownloads_single%5Bdownload%5D=46658&type=150', 'kuerzel': 'RLP'},
    {'art': 'Ausbildungsordnung', 'titel': 'Verordnung über die Berufsausbildung zum Elektroniker und zur Elektronikerin (Elektronikerausbildungsverordnung, ElekAusbV)', 'stand': 'vom 30.03.2021, BGBl. I S. 662, 699, in Kraft seit 01.08.2021', 'url': 'https://www.gesetze-im-internet.de/elekausbv_2021/', 'kuerzel': 'AO'},
]

UEBER_GEMEINSAM = [
    bz('explizit', 'Dimensionen der Nachhaltigkeit im Rahmenlehrplan', 'Die Lernfelder berücksichtigen die Dimensionen der Nachhaltigkeit (Ökonomie, Ökologie und Soziales), interkulturelle Unterschiede und Inklusion.', 'RLP S. 9, Teil IV Berufsbezogene Vorbemerkungen', [4, 10, 12]),
    bz('explizit', 'Umweltschutz und Nachhaltigkeit in der Ausbildungsordnung', 'Umweltschutz und Nachhaltigkeit ist eine der fachrichtungsübergreifenden Berufsbildpositionen, die während der gesamten Ausbildung integrativ vermittelt werden. Dazu gehört, Materialien und Energie unter wirtschaftlichen, umweltverträglichen und sozialen Gesichtspunkten der Nachhaltigkeit zu nutzen und Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich zu entwickeln.', 'AO § 4 Abs. 5 Nr. 3 und Anlage, lfd. Nr. 3', [4, 12]),
]

BERUF = {
    'id': 'elektroniker-energie-gebaeudetechnik',
    'name': 'Elektroniker/-in, Fachrichtung Energie- und Gebäudetechnik',
    'berufsfeld': 'elektrotechnik',
    'dauer_monate': 42,
    'stand': '2026-12-18',
    'quellen': QUELLEN_GEMEINSAM,
    'standardberufsbildposition_nachhaltigkeit': True,
    'jahrgangsstufen': [
        {'id': '10', 'name': 'Jahrgangsstufe 10', 'ausbildungsjahr': '1. Ausbildungsjahr', 'hinweis': 'Lernfelder 1 bis 4 entsprechen inhaltlich denen aller handwerklichen und industriellen Elektroberufe (LPR S. 11).'},
        {'id': '11', 'name': 'Jahrgangsstufe 11', 'ausbildungsjahr': '2. Ausbildungsjahr', 'hinweis': 'Lernfelder 5 bis 8 sind für beide Fachrichtungen gleich.'},
        {'id': '12/13', 'name': 'Jahrgangsstufe 12/13', 'ausbildungsjahr': '3. und 4. Ausbildungsjahr (bis zum 7. Halbjahr)', 'hinweis': 'Lernfelder 9 bis 13 der Fachrichtung Energie- und Gebäudetechnik (EG).'},
    ],
    'faecher': [
        {'id': 'sgt', 'name': 'System- und Gerätetechnik'},
        {'id': 'iet', 'name': 'Installations- und Energietechnik'},
        {'id': 'st', 'name': 'Steuerungstechnik'},
        {'id': 'its', 'name': 'IT-Systeme'},
        {'id': 'ks', 'name': 'Kommunikationssysteme'},
        {'id': 'gst', 'name': 'Gebäudesystemtechnik'},
    ],
    'stundentafel': {
        'fundstelle': 'LPR S. 4 und 5',
        'teilzeit': {
            'beschreibung': 'Einzeltagesunterricht, Wochenstunden (Jgst. 10 und 11: 1,5 Tage, Jgst. 12 und 13: 1 Tag)',
            'spalten': ['10', '11', '12', '13'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [1, 1, 1, 1]},
                {'fach': 'Deutsch', 'werte': [1, 1, 1, 1]},
                {'fach': 'Politik und Gesellschaft', 'werte': [1, 1, 1, 1]},
                {'fach': 'Englisch', 'werte': [1, 1, 0, 0]},
                {'fach': 'System- und Gerätetechnik', 'werte': [2.5, 2, 1.5, 1.5]},
                {'fach': 'Installations- und Energietechnik', 'werte': [2.5, 2.5, 1, 1]},
                {'fach': 'Steuerungstechnik', 'werte': [2, 4.5, 0, 0]},
                {'fach': 'IT-Systeme', 'werte': [2, 0, 0, 0]},
                {'fach': 'Kommunikationssysteme', 'werte': [0, 0, 1.5, 1.5]},
                {'fach': 'Gebäudesystemtechnik', 'werte': [0, 0, 2, 2]},
            ],
        },
        'block': {
            'beschreibung': 'Blockunterricht, Wochenstunden (Jgst. 10 bis 12: je 12 Blockwochen, Jgst. 13: 2 Blockwochen)',
            'spalten': ['10', '11', '12', '13'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [3, 3, 3, 3]},
                {'fach': 'Deutsch', 'werte': [3, 3, 3, 3]},
                {'fach': 'Politik und Gesellschaft', 'werte': [3, 3, 3, 3]},
                {'fach': 'Sport', 'werte': [2, 2, 2, 2]},
                {'fach': 'Englisch', 'werte': [2, 3, 1, 1]},
                {'fach': 'System- und Gerätetechnik', 'werte': [7, 5, 6, 6]},
                {'fach': 'Installations- und Energietechnik', 'werte': [7, 7, 5, 5]},
                {'fach': 'Steuerungstechnik', 'werte': [6, 13, 0, 0]},
                {'fach': 'IT-Systeme', 'werte': [6, 0, 0, 0]},
                {'fach': 'Kommunikationssysteme', 'werte': [0, 0, 7, 7]},
                {'fach': 'Gebäudesystemtechnik', 'werte': [0, 0, 9, 9]},
            ],
        },
    },
    'einleitung': 'Elektronikerinnen und Elektroniker der Fachrichtung Energie- und Gebäudetechnik arbeiten insbesondere mit Kommunikationstechnik, Hausgeräten, Hausenergietechnik und Beleuchtungstechnik. Sie beraten Kunden laut Lehrplan hinsichtlich ökonomischer, ökologischer und funktionaler Aspekte und beeinflussen damit, wie viel Energie ein Gebäude über Jahrzehnte benötigt. Der Plan nennt Nachhaltigkeit ausdrücklich bei Haustechnik und EU-Energieverbrauchskennzeichnung (LF 10) und beim Energiemanagement (LF 9), verlangt eine Beratung zu dezentraler und regenerativer Energieversorgung mit Fotovoltaik, Speichern und Ladepunkten (LF 11) sowie Hinweise zu Umweltverträglichkeit und Recycling bei der Übergabe (LF 12).',
    'uebergreifend': [
        bz('explizit', 'Kundenberatung nach ökonomischen, ökologischen und funktionalen Aspekten', 'Elektroniker und Elektronikerinnen planen elektrische Installationen, Komponenten und Geräte und bauen diese auf. Dazu beraten sie Kunden hinsichtlich ökonomischer, ökologischer und funktionaler Aspekte.', 'LPR S. 10, Berufsbezogene Vorbemerkungen', [7, 12], zitat=True),
        bz('explizit', 'Arbeitssicherheit, Gesundheits- und Umweltschutz in allen Lernfeldern', 'Die Förderung und Anwendung von Kompetenzen in den Bereichen Arbeitssicherheit, Gesundheits- und Umweltschutz sind durchgängige Ziele aller Lernfelder.', 'LPR S. 10, Berufsbezogene Vorbemerkungen', [3, 8, 12], zitat=True),
    ] + copy.deepcopy(UEBER_GEMEINSAM) + [
        bz('indirekt', 'Zusammenarbeit mit Gewerken und Auftraggebern', 'Die Zusammenarbeit mit verschiedenen Gewerken und Auftraggebern erfordert ein hohes Maß an kommunikativen Kompetenzen und Teamfähigkeit. Daran lässt sich die Abstimmung energetischer Lösungen zwischen den Gewerken eines Gebäudes anschließen.', 'LPR S. 10, Berufsbezogene Vorbemerkungen', [11, 17]),
    ],
    'lernfelder': LF,
}


# ---------------------------------------------------------------- Fachrichtung Automatisierungs- und Systemtechnik
# LF 1 bis 8 wie oben. LF 9 bis 13 AT mit Ideen aus dem Elektroniker für Automatisierungstechnik
# und dem Elektroniker für Betriebstechnik (Plantext sehr ähnlich, gleiche Titel und PDFs).

LF_AS = [copy.deepcopy(x) for x in LF if x['nr'] <= 8]
lf6, lf7 = LF_AS[5], LF_AS[6]
assert lf6['nr'] == 6 and lf7['nr'] == 7
lf6['ideen'].append(alt('Schutzeinrichtungen einer automatisierten Anlage prüfen', ['Arbeits- und Gesundheitsschutz bei Prüfungen']))
lf7['ideen'].insert(0, alt('Leerlaufabschaltung in einer Steuerung', ['Ökonomisch und ökologisch optimierte Lösung']))
lf7['ideen'][1]['zu'] = ['Bussysteme und Gebäudesystemtechnik']
lf7['bezuege'][1]['text'] = 'Bussysteme und Gebäudesystemtechnik bieten einen Anknüpfungspunkt, um Verbraucher in Anlagen und Gebäuden bedarfsgerecht zu steuern.'

LF_AS += [
    lf(9, 'Steuerungs- und Kommunikationssysteme planen und einbinden', '12/13', 'ks', 84, None, 25,
       'Techniken zum Datenaustausch analysieren, Kommunikations- und Steuerungssysteme mit den Beteiligten planen, Kommunikationssysteme und Schnittstellen nach Prozessanforderungen auswählen, dezentrale Steuerungen mit übergeordneten Systemen vernetzen, Anwendersoftware unter Berücksichtigung der Datensicherheit konfigurieren, prüfen und dokumentieren.',
       [
           bz('indirekt', 'Messdatenpräsentation und Mensch-Maschine-Schnittstelle', 'Tabellarische und grafische Messdatenpräsentation sowie die Mensch-Maschine-Schnittstelle sind Anknüpfungspunkte, um Energiedaten einer Anlage zu erfassen und für Bedienende darzustellen.', S(25, 'Zielformulierung Absatz 2 und 6, Inhalte'), [9, 12]),
       ],
       [alt('Energiemonitoring über ein Kommunikationssystem', ['Messdatenpräsentation und Mensch-Maschine-Schnittstelle'])],
       'Die LPR weist für dieses Lernfeld keinen Stundenanteil für fachpraktische Lerninhalte aus. Die informationstechnischen Schutzziele (Verfügbarkeit, Integrität, Vertraulichkeit, Authentizität) sind nicht als eigener Bezug erfasst.'),
    lf(10, 'Systeme der Automatisierungstechnik installieren, in Betrieb nehmen und übergeben', '12/13', 'kat', 98, 28, 26,
       'Installation und Inbetriebnahme im Team planen, Komponenten zu Automatisierungssystemen verknüpfen, Umrichter und Regler parametrieren, Diagnosesysteme nutzen, Funktionen und Sicherheitseinrichtungen prüfen, Anlagen dokumentieren und an Kunden übergeben.',
       [
           bz('direkt', 'Sicherheitseinrichtungen und Arbeitsschutz bei der Inbetriebnahme', 'Sie überprüfen die Funktion der Sicherheitseinrichtungen. Dabei beachten sie die Betriebssicherheit sowie die Vorschriften des Gesundheits- und Arbeitsschutzes.', S(26, 'Zielformulierung Absatz 5'), [3, 8], zitat=True),
           bz('indirekt', 'Umrichter- und Reglerparametrierung', 'Die Parametrierung von Umrichtern und Reglern bei der Inbetriebnahme ist ein Anknüpfungspunkt, um Energiesparfunktionen einzustellen und Betreiber in einen sparsamen Betrieb einzuweisen.', S(26, 'Zielformulierung Absatz 4, Inhalte'), [7]),
       ],
       [alt('Inbetriebnahme mit Prüfung der Sicherheits- und Energiefunktionen', ['Sicherheitseinrichtungen und Arbeitsschutz bei der Inbetriebnahme', 'Umrichter- und Reglerparametrierung'])]),
    lf(11, 'Systeme der Automatisierungstechnik instand halten, dokumentieren und optimieren', '12/13', 'kat', 70, 28, 27,
       'Aufträge zu Wartung, Optimierung und Reparatur annehmen, Optimierungspotentiale im Kundengespräch ermitteln, Wartung und Fehlersuche unter Berücksichtigung des Umweltschutzes planen und durchführen, Ergebnisse statistisch aufbereiten und Kunden zu ökonomisch zweckdienlichen Veränderungen beraten.',
       [
           bz('explizit', 'Umweltschutz und umweltgerechte Entsorgung defekter Komponenten', 'Die Schülerinnen und Schüler entscheiden sich unter Berücksichtigung der Bestimmungen des Umweltschutzes sowie der sicherheitstechnischen Vorschriften (Nachhaltigkeit, umweltgerechte Entsorgung defekter Komponenten) für ein Vorgehen.', S(27, 'Zielformulierung Absatz 3'), [12], zitat=True),
           bz('indirekt', 'Vorbeugende Instandhaltung', 'Vorbeugende Instandhaltung, Wartung und Diagnosesysteme sind Anknüpfungspunkte, um Komponenten so lange wie sicher möglich zu nutzen und Ersatzteile und Abfall zu sparen.', S(27, 'Zielformulierung Absatz 1, Inhalte'), [9, 12]),
           bz('indirekt', 'Optimierung und Kundenberatung', 'Die Schülerinnen und Schüler ermitteln Optimierungspotentiale und beraten Kunden bezüglich ökonomisch zweckdienlicher Veränderungen. Daran lässt sich die Senkung des Energieeinsatzes einer Anlage anschließen.', S(27, 'Zielformulierung Absatz 1 und 6'), [9, 12]),
       ],
       [alt('Entsorgungskonzept für eine Schaltanlage', ['Umweltschutz und umweltgerechte Entsorgung defekter Komponenten']),
        alt('Vorausschauende Instandhaltung mit Zustandsdaten', ['Vorbeugende Instandhaltung']),
        alt('Kontinuierliche Verbesserung mit Energiekennzahl', ['Optimierung und Kundenberatung'])]),
    lf(12, 'Systeme der Automatisierungstechnik planen und realisieren', '12/13', 'aut', 56, None, 28,
       'Betriebliche Aufträge auswerten, Projekte zur Errichtung und Änderung von Automatisierungssystemen mit Pflichtenheft und Qualitätsmanagement planen, Lösungen abwägen, Anlagen errichten, in Betrieb nehmen, Kosten kalkulieren und mit Hinweisen zu Umweltverträglichkeit und Recycling übergeben.',
       [
           bz('explizit', 'Umweltverträglichkeit und Recyclingmöglichkeiten bei der Übergabe', 'Dabei weisen sie auf Umweltverträglichkeit und spätere Recyclingmöglichkeiten hin (Entsorgungsprotokolle und -nachweise).', S(28, 'Zielformulierung Absatz 5'), [12], zitat=True),
           bz('indirekt', 'Anlagen- und Produktgestaltung, Wirtschaftlichkeit', 'Anlagen- und Produktgestaltung sowie Wirtschaftlichkeit sind Anknüpfungspunkte, um Energiebedarf und Lebensweg einer Anlage schon bei der Planung zu berücksichtigen.', S(28, 'Zielformulierung Absatz 2 und 4, Inhalte'), [9, 12]),
       ],
       [alt('Pflichtenheft mit Anforderungen an Energie und Recycling', ['Umweltverträglichkeit und Recyclingmöglichkeiten bei der Übergabe', 'Anlagen- und Produktgestaltung, Wirtschaftlichkeit'])],
       'Die LPR weist für dieses Lernfeld keinen Stundenanteil für fachpraktische Lerninhalte aus.'),
    lf(13, 'Systeme der Automatisierungstechnik anpassen und dokumentieren', '12/13', 'aut', 70, 28, 29,
       'Arbeitsaufträge zur Anpassung von Automatisierungsanlagen analysieren, Änderungen planen, eine Lösung unter technischen, ökonomischen und ökologischen Aspekten auswählen, Anpassungen durchführen, Störungen systematisch beseitigen, übergeben und den Prozess bewerten.',
       [
           bz('explizit', 'Lösung unter technischen, ökonomischen und ökologischen Aspekten auswählen', 'Die Schülerinnen und Schüler wählen unter technischen, ökonomischen und ökologischen Aspekten eine Lösung zur Anpassung der Automatisierungssysteme aus.', S(29, 'Zielformulierung Absatz 3 und 6'), [9, 12], zitat=True),
       ],
       [alt('Energie- und Ressourcenbilanz eines Automatisierungsprojekts', ['Lösung unter technischen, ökonomischen und ökologischen Aspekten auswählen'])]),
]

BERUF_AS = copy.deepcopy(BERUF)
BERUF_AS.update({
    'id': 'elektroniker-automatisierung-systemtechnik',
    'name': 'Elektroniker/-in, Fachrichtung Automatisierungs- und Systemtechnik',
    'faecher': [
        {'id': 'sgt', 'name': 'System- und Gerätetechnik'},
        {'id': 'iet', 'name': 'Installations- und Energietechnik'},
        {'id': 'st', 'name': 'Steuerungstechnik'},
        {'id': 'its', 'name': 'IT-Systeme'},
        {'id': 'ks', 'name': 'Kommunikationssysteme'},
        {'id': 'kat', 'name': 'Komponenten der Automatisierungstechnik'},
        {'id': 'aut', 'name': 'Automation'},
    ],
    'stundentafel': {
        'fundstelle': 'LPR S. 6 und 7',
        'teilzeit': {
            'beschreibung': 'Einzeltagesunterricht, Wochenstunden (Jgst. 10 und 11: 1,5 Tage, Jgst. 12 und 13: 1 Tag)',
            'spalten': ['10', '11', '12', '13'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [1, 1, 1, 1]},
                {'fach': 'Deutsch', 'werte': [1, 1, 1, 1]},
                {'fach': 'Politik und Gesellschaft', 'werte': [1, 1, 1, 1]},
                {'fach': 'Englisch', 'werte': [1, 1, 0, 0]},
                {'fach': 'System- und Gerätetechnik', 'werte': [2.5, 2, 0, 0]},
                {'fach': 'Installations- und Energietechnik', 'werte': [2.5, 2.5, 0, 0]},
                {'fach': 'Steuerungstechnik', 'werte': [2, 4.5, 0, 0]},
                {'fach': 'IT-Systeme', 'werte': [2, 0, 0, 0]},
                {'fach': 'Kommunikationssysteme', 'werte': [0, 0, 1.5, 1.5]},
                {'fach': 'Komponenten der Automatisierungstechnik', 'werte': [0, 0, 2.5, 2.5]},
                {'fach': 'Automation', 'werte': [0, 0, 2, 2]},
            ],
        },
        'block': {
            'beschreibung': 'Blockunterricht, Wochenstunden (Jgst. 10 bis 12: je 12 Blockwochen, Jgst. 13: 2 Blockwochen)',
            'spalten': ['10', '11', '12', '13'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [3, 3, 3, 3]},
                {'fach': 'Deutsch', 'werte': [3, 3, 3, 3]},
                {'fach': 'Politik und Gesellschaft', 'werte': [3, 3, 3, 3]},
                {'fach': 'Sport', 'werte': [2, 2, 2, 2]},
                {'fach': 'Englisch', 'werte': [2, 3, 1, 1]},
                {'fach': 'System- und Gerätetechnik', 'werte': [7, 5, 0, 0]},
                {'fach': 'Installations- und Energietechnik', 'werte': [7, 7, 0, 0]},
                {'fach': 'Steuerungstechnik', 'werte': [6, 13, 0, 0]},
                {'fach': 'IT-Systeme', 'werte': [6, 0, 0, 0]},
                {'fach': 'Kommunikationssysteme', 'werte': [0, 0, 6, 6]},
                {'fach': 'Komponenten der Automatisierungstechnik', 'werte': [0, 0, 12, 12]},
                {'fach': 'Automation', 'werte': [0, 0, 9, 9]},
            ],
        },
    },
    'einleitung': 'Elektronikerinnen und Elektroniker der Fachrichtung Automatisierungs- und Systemtechnik haben ihren Schwerpunkt in der Arbeit mit Steuerungstechnik, Sensorik und Programmierung. Sie beraten Kunden laut Lehrplan hinsichtlich ökonomischer, ökologischer und funktionaler Aspekte und beeinflussen damit, wie viel Energie und Material eine Anlage über ihre Nutzungsdauer benötigt und wie sicher Menschen an ihr arbeiten. Der Plan nennt Nachhaltigkeit ausdrücklich bei der Instandhaltung mit umweltgerechter Entsorgung (LF 11), verlangt Hinweise zu Umweltverträglichkeit und Recycling bei der Übergabe (LF 12) und eine Auswahl und Bewertung unter ökologischen Aspekten (LF 13). Weitere Ansatzpunkte sind Energiewandlungssysteme mit Energieeffizienzklassen (LF 8) und die Darstellung von Messdaten (LF 9).',
    'uebergreifend': [
        copy.deepcopy(BERUF['uebergreifend'][0]),
        copy.deepcopy(BERUF['uebergreifend'][1]),
    ] + copy.deepcopy(UEBER_GEMEINSAM) + [
        bz('indirekt', 'Zusammenarbeit mit Gewerken und Auftraggebern', 'Die Zusammenarbeit mit verschiedenen Gewerken und Auftraggebern erfordert ein hohes Maß an kommunikativen Kompetenzen und Teamfähigkeit. Daran lässt sich die gemeinsame Planung energiesparender Anlagen mit Betreibern und anderen Gewerken anschließen.', 'LPR S. 10, Berufsbezogene Vorbemerkungen', [9, 17]),
    ],
    'lernfelder': LF_AS,
})
BERUF_AS['jahrgangsstufen'] = copy.deepcopy(BERUF['jahrgangsstufen'])
BERUF_AS['jahrgangsstufen'][2]['hinweis'] = 'Lernfelder 9 bis 13 der Fachrichtung Automatisierungs- und Systemtechnik (AT).'

for b in (BERUF, BERUF_AS):
    with open(f"data/berufe/{b['id']}.json", 'w', encoding='utf8') as h:
        json.dump(b, h, ensure_ascii=False, indent=2)
        h.write('\n')
    print('geschrieben:', b['id'])
