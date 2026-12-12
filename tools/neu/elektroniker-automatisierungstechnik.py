#!/usr/bin/env python3
"""Erzeugt data/berufe/elektroniker-automatisierungstechnik.json.

Quelle: quellen/elektroniker-automatisierungstechnik_lpr-bayern-2018.txt (LPR Oktober 2018).
LF 5 ist wortgleich mit dem Elektroniker für Betriebstechnik und wird von dort übernommen,
ebenso einzelne Ideen, deren Inhalt zum Plan passt (gleicher Titel, gleiche PDF).
Aufruf im Hauptordner: python3 tools/neu/elektroniker-automatisierungstechnik.py
"""
import copy, json

BT = json.load(open('data/berufe/elektroniker-betriebstechnik.json', encoding='utf8'))


def bt_lf(nr):
    return copy.deepcopy(next(lf for lf in BT['lernfelder'] if lf['nr'] == nr and not lf.get('teil')))


def bt_idee(titel, **neu):
    for lf in BT['lernfelder']:
        for i in lf['ideen']:
            if i['titel'] == titel:
                i = copy.deepcopy(i)
                i.update(neu)
                return i
    raise KeyError(titel)


def bz(stufe, thema, text, fundstelle, sdg, zitat=False):
    return {'stufe': stufe, 'thema': thema, 'text': text, 'zitat': zitat, 'fundstelle': fundstelle, 'sdg': sdg}


def ph(phase, minuten, sozialform, text):
    return {'phase': phase, 'min': minuten, 'sozialform': sozialform, 'text': text}


GK = lambda nr, stufe, lern: {'nr': nr, 'stufe': stufe, 'lern': lern}

# ---------------------------------------------------------------- neue Ideen

DRUCKLUFT = {
    'titel': 'Druckluftleckagen an einer pneumatischen Anlage ermitteln',
    'beschreibung': 'Die Klasse stellt den Energie- und Stofffluss einer elektropneumatischen Anlage vom Kompressor bis zum Zylinder dar, ortet Leckagen an der Übungsanlage und schätzt die Verluste mit einem Druckabfalltest ab. Leckagen, die sich sicher beheben lassen, behebt sie selbst, die übrigen meldet sie.',
    'dauer': '3 UE', 'baut_auf': [], 'sdg': [7, 12], 'zu': ['Energie- und Stoffflüsse'],
    'leitfrage': 'Wie viel Energie geht an einer pneumatischen Anlage durch Leckagen verloren, und welche Maßnahmen setzt die Klasse selbst um?',
    'ziele': [
        'Die Lernenden stellen den Energie- und Stofffluss einer pneumatischen Funktionseinheit vom Kompressor bis zum Zylinder dar und benennen die Stellen, an denen Verluste entstehen.',
        'Die Lernenden orten Leckagen und schätzen die Leckagemenge mit einem Druckabfalltest ab.',
        'Die Lernenden berechnen Energiebedarf und Kosten der Leckagen für ein Jahr und leiten Maßnahmen ab.',
    ],
    'erfolgskriterien': [
        'Ich kann den Weg der Energie von der Steckdose bis zur Kolbenstange beschreiben und Verluste zuordnen.',
        'Ich kann aus einem Druckabfalltest die Leckagemenge abschätzen.',
        'Ich kann die jährlichen Kosten einer Leckage begründet berechnen.',
    ],
    'ablauf': [
        ph('Einstieg', 15, 'Plenum', 'Die Übungsanlage steht still, der Kompressor läuft trotzdem in regelmäßigen Abständen an. Frage: Wofür wird hier elektrische Energie aufgewendet, obwohl die Anlage nicht arbeitet? Die Lernenden notieren Vermutungen.'),
        ph('Analyse', 30, 'Partnerarbeit', 'Mit Pneumatikplan und Technologieschema stellen die Paare den Energie- und Stofffluss dar: elektrische Energie, Verdichtung, Wärme, Aufbereitung, Ventile, Zylinder, mechanische Arbeit. Sie markieren Stellen, an denen Verluste entstehen (Abwärme am Kompressor, Leckagen, Druckabfall, zu hoher Systemdruck).'),
        ph('Messung', 50, 'Gruppenarbeit', 'Die Gruppen führen an der Anlage im Stillstand einen Druckabfalltest durch: Kompressor absperren, Druck am Behälter über eine festgelegte Zeit ablesen, Volumen von Behälter und Leitungen abschätzen. Danach orten sie Leckagen mit Lecksuchspray an Verschraubungen, Schläuchen und Wartungseinheit und kennzeichnen sie mit Anhängern. Unter Druck werden keine Verbindungen gelöst, Arbeiten an der Pneumatik nur drucklos und nach Freigabe.'),
        ph('Berechnung', 25, 'Partnerarbeit', 'Die Paare berechnen die Leckagemenge, mit einem spezifischen Energiebedarf der Drucklufterzeugung und einem Arbeitspreis (beides Beispielwerte, von der Lehrkraft vorgegeben) den Energiebedarf und die Kosten der Leckagen pro Jahr.'),
        ph('Wirkung', 15, 'Plenum', 'Die Klasse behebt Leckagen, die sich im drucklosen Zustand mit dem Werkzeug der Werkstatt sicher beheben lassen. Die übrigen kommen auf eine Mängelliste für die verantwortliche Lehrkraft. Beim nächsten Termin wird der Druckabfalltest wiederholt. Wer möchte, nimmt die Messmethode als Anregung in den Ausbildungsbetrieb mit.'),
    ],
    'zwischencheck': {'phase': 'Messung', 'text': 'Jede Gruppe nennt Druckabfall, Messdauer und angenommenes Volumen.', 'dann': 'Weichen die Werte stark voneinander ab, gemeinsam die Messbedingungen klären: Ventile in Grundstellung, Kompressor sicher abgesperrt, Volumen der Leitungen berücksichtigt.'},
    'ergebnis': 'Energieflussbild, Leckageprotokoll mit gekennzeichneten Stellen und eine Kostenabschätzung für ein Jahr.',
    'wirkung': {'an': 'Klasse selbst, Schulwerkstatt, freiwillig Ausbildungsbetrieb', 'text': 'Die Klasse behebt einfache Leckagen selbst, meldet die übrigen und zeigt mit der Wiederholungsmessung, was ihre Arbeit bewirkt hat.'},
    'material': {
        'vorhanden': ['Elektropneumatische Übungsanlage mit Druckbehälter und Manometer', 'Lecksuchspray', 'Stoppuhr', 'Pneumatikplan der Anlage'],
        'vorbereiten': ['Kennzeichnungsanhänger', 'Vorlage Leckageprotokoll', 'Spezifischer Energiebedarf der Drucklufterzeugung und Arbeitspreis als Beispielwerte (aktuell prüfen)'],
    },
    'fehlvorstellungen': [
        {'vorstellung': 'Druckluft kostet nichts, weil sie aus der Umgebungsluft kommt.', 'klaerung': 'Das Verdichten benötigt elektrische Energie. Ein großer Teil davon wird im Kompressor als Wärme abgegeben. Bezogen auf die nutzbare mechanische Arbeit ist Druckluft deshalb eine aufwendige Energieform.'},
        {'vorstellung': 'Eine kleine Leckage ist unbedeutend.', 'klaerung': 'Leckagen verlieren rund um die Uhr Luft, solange das Netz unter Druck steht, also auch in Pausen und im Stillstand. Viele kleine Leckagen summieren sich über das Jahr zu einem erheblichen Energiebedarf.'},
    ],
    'aufgabe': {
        'text': 'Druckbehälter und Leitungen einer Anlage haben zusammen 60 l Volumen. Bei abgesperrtem Kompressor fällt der Druck in 2 Minuten von 6 bar auf 5 bar. Die Anlage steht 6000 Stunden im Jahr unter Druck. Der spezifische Energiebedarf der Drucklufterzeugung beträgt 0,12 kWh je m³, der Arbeitspreis 0,25 € je kWh (Beispielwerte). Berechnen Sie die Leckagemenge in l/min, den Energiebedarf und die Kosten der Leckagen pro Jahr. Nennen Sie zwei Maßnahmen.',
        'erwartung': 'Leckagemenge ≈ 60 l · 1 bar / 2 min = 30 l/min (bezogen auf Atmosphärendruck) = 1,8 m³/h. Pro Jahr 1,8 m³/h · 6000 h = 10.800 m³; 10.800 m³ · 0,12 kWh/m³ ≈ 1300 kWh; ≈ 325 €. Maßnahmen: Leckagen regelmäßig suchen und beheben, Anlage außerhalb der Betriebszeit absperren, Systemdruck auf den tatsächlich nötigen Wert absenken. Gute Antworten nennen die Vereinfachungen (gleichbleibende Leckage, Temperatur).',
    },
    'gestaltungskompetenz': [
        GK(3, 'ueberpruefbar', 'Die Lernenden verbinden physikalische Größen, Messung und Kostenrechnung zu einer Bewertung. Überprüfbar über die Aufgabe.'),
        GK(10, 'gefoerdert', 'Die Lernenden beheben Leckagen selbst und prüfen die Wirkung mit einer Wiederholungsmessung.'),
    ],
}

SCHUTZ = {
    'titel': 'Schutzeinrichtungen einer automatisierten Anlage prüfen',
    'beschreibung': 'Die Klasse analysiert an einer Übungsanlage Not-Halt, Zweihandschaltung, Schutztür und berührungslos wirkende Schutzeinrichtung, prüft deren Funktion nach einer Prüfanweisung und dokumentiert das Ergebnis. Dazu gehört der Schutz vor unerwartetem Anlauf.',
    'dauer': '3 UE', 'baut_auf': [5], 'sdg': [3, 8], 'zu': ['Personenschutz an automatisierten Anlagen'],
    'leitfrage': 'Woran lässt sich erkennen, dass die Schutzeinrichtungen einer automatisierten Anlage Personen zuverlässig schützen?',
    'ziele': [
        'Die Lernenden beschreiben Funktion und Wirkungsweise von Not-Halt, Zweihandschaltung, Schutztür mit Zuhaltung und Lichtvorhang.',
        'Die Lernenden prüfen Schutzeinrichtungen nach einer Prüfanweisung und dokumentieren das Ergebnis.',
        'Die Lernenden begründen, warum Redundanz, Diversität und der Schutz vor unerwartetem Anlauf Personen schützen.',
    ],
    'erfolgskriterien': [
        'Ich kann für jede Schutzeinrichtung die erwartete Reaktion der Anlage angeben.',
        'Ich kann eine Schutzeinrichtung nach Prüfanweisung prüfen und protokollieren.',
        'Ich kann den Sicherheitsabstand eines Lichtvorhangs berechnen.',
    ],
    'ablauf': [
        ph('Einstieg', 15, 'Plenum', 'Fallbeschreibung der Lehrkraft: An einer Presse war ein Taster der Zweihandschaltung mit Klebeband dauerhaft betätigt, eine Beschäftigte verletzt sich an der Hand. Frage: Warum werden Schutzeinrichtungen umgangen, und wie lässt sich eine Anlage so gestalten, dass das unattraktiv wird?'),
        ph('Information', 30, 'Einzelarbeit', 'Mit einem Informationsblatt erarbeiten die Lernenden Not-Halt (Stoppkategorien, Rücksetzen), Zweihandschaltung (Gleichzeitigkeit), Schutztür mit Zuhaltung, Lichtvorhang (Sicherheitsabstand), Redundanz und Diversität sowie den Schutz vor unerwartetem Anlauf.'),
        ph('Prüfung', 60, 'Gruppenarbeit', 'Die Gruppen prüfen die Schutzeinrichtungen der Übungsanlage nach einer Prüfanweisung: auslösen, Reaktion der Anlage beobachten, rücksetzen, prüfen, dass die Anlage erst nach einem bewussten Startbefehl wieder anläuft. An einem zweikanaligen Not-Halt-Kreis hat die Lehrkraft vorab im spannungsfreien Zustand einen Kanal unterbrochen. Die Gruppen prüfen, ob die Sicherheitsschaltung den Fehler erkennt. Alle Prüfungen nur nach Freigabe.'),
        ph('Sicherung', 30, 'Plenum', 'Die Gruppen stellen ihre Prüfprotokolle vor. Rückkehr zum Einstiegsfall: Welche technischen und organisatorischen Maßnahmen hätten den Unfall verhindert (Zweihandschaltung mit Gleichzeitigkeitsüberwachung, Einrichtbetrieb, Unterweisung)? Abschluss: Schutzeinrichtungen schützen die Gesundheit über das ganze Berufsleben.'),
    ],
    'zwischencheck': {'phase': 'Prüfung', 'text': 'Welche Reaktion der Anlage erwartet die Gruppe nach dem Rücksetzen des Not-Halts?', 'dann': 'Erwarten Gruppen einen selbstständigen Wiederanlauf, gemeinsam klären, dass nach dem Rücksetzen ein bewusster Startbefehl nötig ist.'},
    'ergebnis': 'Prüfprotokoll der Schutzeinrichtungen mit Bewertung und Maßnahmen.',
    'material': {
        'vorhanden': ['Automatisierte Übungsanlage mit Sicherheitsschaltgerät, Not-Halt, Schutztür und Lichtvorhang', 'Pläne der Anlage'],
        'vorbereiten': ['Informationsblatt Schutzeinrichtungen', 'Prüfanweisung und Prüfprotokoll', 'Vorab eingebauter Fehler in einem Kanal des Not-Halt-Kreises'],
    },
    'fehlvorstellungen': [
        {'vorstellung': 'Der Not-Halt ist der normale Ausschalter der Anlage.', 'klaerung': 'Der Not-Halt ist für Gefahrensituationen bestimmt. Im Betrieb wird die Anlage über die Stopp-Funktion stillgesetzt. Nach dem Rücksetzen des Not-Halts darf die Anlage nicht selbstständig wieder anlaufen.'},
        {'vorstellung': 'Eine Schutzeinrichtung, die oft stört, darf überbrückt werden, wenn man aufpasst.', 'klaerung': 'Überbrückte Schutzeinrichtungen sind eine bekannte Unfallursache. Häufige Störungen sind ein Anlass, die Gestaltung der Anlage oder den Einrichtbetrieb zu verbessern, nicht die Schutzeinrichtung zu umgehen.'},
    ],
    'aufgabe': {
        'text': 'Ein Lichtvorhang mit einer Auflösung von 30 mm sichert den Zugang zu einer Anlage. Die Gesamtnachlaufzeit (Lichtvorhang, Steuerung, Stillsetzen der Bewegung) beträgt 0,1 s. Berechnen Sie den Mindestabstand nach S = K · T + C mit K = 2000 mm/s und C = 8 · (d − 14 mm). Erläutern Sie, warum die Anlage nach Freigabe des Lichtvorhangs nicht selbstständig wieder anlaufen darf.',
        'erwartung': 'C = 8 · (30 mm − 14 mm) = 128 mm; S = 2000 mm/s · 0,1 s + 128 mm = 328 mm. Nach Freigabe muss ein bewusster Startbefehl erfolgen, weil sich sonst eine Person im Gefahrbereich befinden könnte, die der Lichtvorhang nicht mehr erfasst (Hintertreten). Gute Antworten nennen die Quelle der Formel (Norm, aktuellen Stand prüfen).',
    },
    'gestaltungskompetenz': [
        GK(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefährdungen an einer Anlage und beurteilen, ob die Schutzeinrichtungen sie wirksam verringern. Überprüfbar über Prüfprotokoll und Aufgabe.'),
        GK(5, 'gefoerdert', 'Die Gruppen prüfen arbeitsteilig, stimmen sich über Freigaben ab und tragen ihre Ergebnisse zusammen.'),
    ],
}

DREHZAHL = {
    'titel': 'Drehzahlregelung eines Pumpenantriebs parametrieren und bewerten',
    'beschreibung': 'Die Klasse parametriert einen Frequenzumrichter für einen Pumpen- oder Lüfterantrieb, vergleicht die Leistungsaufnahme bei Drosselung und bei Drehzahlregelung und berechnet die Einsparung für ein Betriebsprofil mit dem Emissionsfaktor aus LF 5.',
    'dauer': '4 UE', 'baut_auf': [5], 'sdg': [7, 9, 13], 'zu': ['Drehzahlregelung und Stromrichter'],
    'leitfrage': 'Wie parametriert die Klasse einen Umrichter so, dass ein Pumpenantrieb nur die Leistung aufnimmt, die der Prozess braucht?',
    'ziele': [
        'Die Lernenden parametrieren einen Frequenzumrichter für einen Antrieb mit quadratischem Lastmoment nach Handbuch, auch in englischer Sprache.',
        'Die Lernenden messen die Leistungsaufnahme bei Drosselung und bei Drehzahlregelung und vergleichen sie mit den Proportionalitätsgesetzen.',
        'Die Lernenden berechnen Energie- und Kosteneinsparung sowie vermiedene CO₂-Emissionen für ein Betriebsprofil.',
    ],
    'erfolgskriterien': [
        'Ich kann die wichtigsten Parameter eines Umrichters für eine Pumpe einstellen und begründen.',
        'Ich kann erklären, warum die Leistung bei Strömungsmaschinen mit der Drehzahl stark sinkt.',
        'Ich kann die Einsparung einer Drehzahlregelung für ein Betriebsprofil berechnen.',
    ],
    'ablauf': [
        ph('Einstieg', 15, 'Plenum', 'Eine Pumpe fördert in einen Behälter, der Durchfluss wird mit einem Drosselventil eingestellt. Frage: Wo bleibt die Energie, wenn das Ventil halb geschlossen ist? Die Lernenden stellen eine Vermutung zur Leistungsaufnahme auf.'),
        ph('Information', 30, 'Einzelarbeit', 'Mit Handbuch (auch englischsprachig) und Informationsblatt erarbeiten die Lernenden Aufbau und Funktion des Umrichters, die Kennlinie für quadratisches Lastmoment, die Proportionalitätsgesetze für Strömungsmaschinen und die Energiesparfunktionen des Umrichters (zum Beispiel Flussoptimierung, Schlafmodus).'),
        ph('Parametrierung', 75, 'Partnerarbeit', 'Die Paare parametrieren den Umrichter am Versuchsstand (Motordaten, Rampen, Kennlinie, Sollwertvorgabe über Analogeingang oder Bus), nehmen ihn unter Aufsicht in Betrieb und messen die Wirkleistung am Netzeingang bei 100 %, 80 % und 60 % Förderstrom, einmal mit Drosselung, einmal mit Drehzahlregelung. Ohne Versuchsstand werten sie bereitgestellte Messreihen aus.'),
        ph('Auswertung', 40, 'Gruppenarbeit', 'Die Gruppen stellen beide Messreihen in einem Diagramm dar, vergleichen sie mit der Rechnung nach den Proportionalitätsgesetzen und berechnen für ein Betriebsprofil die Einsparung an Energie, Kosten und CO₂ mit dem Emissionsfaktor aus LF 5.'),
        ph('Sicherung', 20, 'Plenum', 'Die Klasse hält fest, wann eine Drehzahlregelung sinnvoll ist (Teillastbetrieb, Strömungsmaschinen) und was zu beachten ist: Verluste des Umrichters, EMV-gerechte Installation, Oberschwingungen, Kosten.'),
    ],
    'zwischencheck': {'phase': 'Auswertung', 'text': 'Auf welchen Anteil sinkt rechnerisch die Leistung bei 80 % Drehzahl?', 'dann': 'Rechnerisch 0,8³ ≈ 0,51. Liegt die Messung deutlich darüber, gemeinsam Umrichterverluste, statischen Druckanteil und Messgenauigkeit besprechen.'},
    'ergebnis': 'Parametrierter Antrieb, Diagramm beider Messreihen und Abschätzung der Einsparung für ein Betriebsprofil.',
    'material': {
        'vorhanden': ['Versuchsstand mit Frequenzumrichter und Pumpe oder Lüfter', 'Leistungsmessgerät', 'Handbuch des Umrichters', 'Tabellenbuch'],
        'vorbereiten': ['Informationsblatt Proportionalitätsgesetze', 'Messreihen als Ersatz ohne Versuchsstand', 'Betriebsprofil', 'Arbeitspreis und Emissionsfaktor aus LF 5 (Beispielwerte, aktuell prüfen)'],
    },
    'fehlvorstellungen': [
        {'vorstellung': 'Halbe Drehzahl bedeutet halbe Leistung.', 'klaerung': 'Bei Strömungsmaschinen ohne statischen Druckanteil sinkt die Leistung ungefähr mit der dritten Potenz der Drehzahl. Bei halber Drehzahl ist sie also deutlich kleiner als die Hälfte. Ein hoher statischer Druckanteil verringert die Einsparung.'},
        {'vorstellung': 'Ein Umrichter spart immer Energie.', 'klaerung': 'Der Umrichter hat eigene Verluste. Bei einem Antrieb, der fast nur mit voller Drehzahl läuft, kann die Gesamtbilanz ohne Umrichter günstiger sein. Entscheidend ist das Betriebsprofil.'},
    ],
    'aufgabe': {
        'text': 'Ein Pumpenantrieb nimmt bei voller Drehzahl 7,5 kW auf und läuft 3000 Stunden im Jahr bei 70 % Förderstrom. Mit Drosselung nimmt er dabei 6,8 kW auf. Berechnen Sie die Leistungsaufnahme mit Drehzahlregelung nach den Proportionalitätsgesetzen (zuzüglich 5 % Umrichterverluste), die Einsparung an Energie und Kosten pro Jahr (0,25 € je kWh) und die vermiedenen CO₂-Emissionen (0,4 kg je kWh, Beispielwerte).',
        'erwartung': '7,5 kW · 0,7³ ≈ 2,57 kW; mit 5 % Verlusten ≈ 2,7 kW. Einsparung ≈ 4,1 kW · 3000 h ≈ 12.300 kWh; ≈ 3075 € pro Jahr; ≈ 4,9 t CO₂. Gute Antworten nennen die Annahmen (kein statischer Druckanteil, konstanter Wirkungsgrad) und schätzen ab, wie sich ein statischer Anteil auswirkt.',
    },
    'gestaltungskompetenz': [
        GK(2, 'ueberpruefbar', 'Die Lernenden beurteilen mit Messung und Rechnung, wie sich eine technische Entscheidung über Jahre auf Energiebedarf und Kosten auswirkt. Überprüfbar über die Aufgabe.'),
        GK(3, 'gefoerdert', 'Die Lernenden verbinden Strömungsmechanik, Antriebstechnik und Wirtschaftlichkeit.'),
    ],
}

MONITORING = {
    'titel': 'Energiemonitoring über ein Kommunikationssystem',
    'beschreibung': 'Die Klasse bindet ein Energiemessgerät oder den Umrichter aus LF 8 über ein Bussystem an die Steuerung und ein übergeordnetes System an, bildet Kennwerte und gestaltet eine Bedienoberfläche mit Energieanzeige. Dabei wendet sie die informationstechnischen Schutzziele auf die Energiedaten an.',
    'dauer': '6 UE', 'baut_auf': [8], 'sdg': [7, 9, 12], 'zu': ['Messdatenpräsentation und Mensch-Maschine-Interface'],
    'leitfrage': 'Wie gelangen Energiedaten einer Anlage in ein übergeordnetes System, und wie stellt die Klasse sie so dar, dass Bedienende damit Energie sparen können?',
    'ziele': [
        'Die Lernenden planen den Datenaustausch zwischen Messgerät oder Umrichter, Steuerung und übergeordnetem System (Datenpunkte, Protokoll, Adressierung, Datenformat).',
        'Die Lernenden lesen Energiedaten ein, skalieren sie, bilden eine Kennzahl und stellen sie in einer Bedienoberfläche tabellarisch und grafisch dar.',
        'Die Lernenden wenden die Schutzziele Verfügbarkeit, Integrität, Vertraulichkeit und Authentizität auf Energiedaten an.',
    ],
    'erfolgskriterien': [
        'Ich kann Rohwerte aus einem Bussystem richtig skalieren und auf Plausibilität prüfen.',
        'Ich kann eine Energiekennzahl berechnen und verständlich darstellen.',
        'Ich kann begründen, wer Energiedaten lesen und ändern darf.',
    ],
    'ablauf': [
        ph('Einstieg', 20, 'Plenum', 'Zwei gleichartige Anlagen fertigen gleich viele Teile, der Energiebedarf ist unbekannt. Frage: Welche Daten wären nötig, um zu entscheiden, welche Anlage sparsamer arbeitet, und wo sollen sie angezeigt werden?'),
        ph('Planung', 50, 'Partnerarbeit', 'Die Paare legen die Datenpunkte fest (Wirkleistung, Energiezähler, Betriebszustand, Stückzahl), wählen den Kommunikationsweg nach Handbuch (zum Beispiel Modbus TCP, PROFINET oder OPC UA), planen Adressierung, Abtastrate und Datenformat und skizzieren die Bedienoberfläche.'),
        ph('Umsetzung', 120, 'Partnerarbeit', 'Die Paare konfigurieren die Kommunikation, lesen die Werte zyklisch ein, skalieren sie, bilden Tageszähler und eine Kennzahl (zum Beispiel kWh je Teil) und erstellen eine Bedienseite mit aktueller Leistung, Trend und Kennzahl. Sie testen mit realen oder simulierten Werten.'),
        ph('Schutzziele', 40, 'Gruppenarbeit', 'Die Gruppen wenden die vier Schutzziele auf ihre Lösung an: Was passiert, wenn Daten fehlen oder verfälscht sind? Wer darf Werte lesen oder Zähler zurücksetzen? Lassen sich aus den Daten Rückschlüsse auf Arbeitszeiten oder Leistung einzelner Beschäftigter ziehen? Sie legen Maßnahmen fest (Benutzerrollen, Schreibschutz, Netzsegmentierung).'),
        ph('Sicherung', 40, 'Plenum', 'Die Paare stellen ihre Bedienseiten vor. Die Klasse bewertet Verständlichkeit und Aussagekraft und hält Gestaltungsregeln für Energieanzeigen fest.'),
    ],
    'zwischencheck': {'phase': 'Umsetzung', 'text': 'Welcher Rohwert kommt an, und welcher Faktor führt zur Leistung in kW?', 'dann': 'Bei unplausiblen Werten gemeinsam Datentyp, Byte-Reihenfolge und Einheit im Handbuch prüfen.'},
    'ergebnis': 'Konfigurierte Datenverbindung, Bedienseite mit Energieanzeige und Kennzahl, Maßnahmenliste zu den Schutzzielen.',
    'material': {
        'vorhanden': ['Steuerung mit Kommunikationsschnittstelle', 'Energiemessgerät mit Busschnittstelle oder Umrichter aus LF 8', 'Software für Programmierung und Visualisierung'],
        'vorbereiten': ['Handbuch mit Registerbelegung', 'Simulierte Messwerte für den Test', 'Vorlage für die Planung der Datenpunkte'],
    },
    'fehlvorstellungen': [
        {'vorstellung': 'Mehr Daten führen von selbst zu Einsparungen.', 'klaerung': 'Daten wirken erst, wenn jemand sie versteht und handelt. Dazu braucht es eine verständliche Darstellung, eine Bezugsgröße und eine zuständige Person.'},
        {'vorstellung': 'Energiedaten sind unkritisch, weil sie nur Technik betreffen.', 'klaerung': 'Energiedaten können Rückschlüsse auf Arbeitszeiten und Leistung von Beschäftigten zulassen. Für Abrechnungen müssen sie unverfälscht sein. Deshalb gelten auch hier die Schutzziele.'},
    ],
    'aufgabe': {
        'text': 'Ein Energiezähler liefert seinen Stand als 32-Bit-Ganzzahl in Wh. Zu Schichtbeginn steht er auf 1.254.300, zu Schichtende auf 1.392.700. In der Schicht wurden 1150 Teile gefertigt. Berechnen Sie die Kennzahl in kWh je Teil. In der nächsten Schicht beträgt sie 0,145 kWh je Teil. Nennen Sie drei mögliche Ursachen und beschreiben Sie, wie die Bedienoberfläche helfen kann, sie zu finden.',
        'erwartung': '1.392.700 Wh − 1.254.300 Wh = 138.400 Wh = 138,4 kWh; 138,4 kWh / 1150 ≈ 0,120 kWh je Teil. Ursachen: längerer Leerlauf, Störungen und Wiederanläufe, andere Produktvariante, Druckluftleckagen. Hilfe: Trend der Leistung über die Schicht, Anzeige von Leerlaufzeiten, Vergleich mit Sollwert.',
    },
    'gestaltungskompetenz': [
        GK(3, 'ueberpruefbar', 'Die Lernenden verbinden Kommunikationstechnik, Datenverarbeitung und Energietechnik zu einer Lösung. Überprüfbar über Bedienseite und Aufgabe.'),
        GK(7, 'gefoerdert', 'Die Lernenden gestalten eine Anzeige, die andere zu einem sparsamen Umgang mit Energie anregen soll.'),
    ],
}

INBETRIEB = {
    'titel': 'Inbetriebnahme mit Prüfung der Sicherheits- und Energiefunktionen',
    'beschreibung': 'Bei der Inbetriebnahme einer Übungsanlage oder in einer virtuellen Inbetriebnahme ergänzt die Klasse das Inbetriebnahmeprotokoll um zwei Teile: die Prüfung der Sicherheitseinrichtungen und die Kontrolle der Energiefunktionen (Umrichterparameter, Bereitschaftsbetrieb, Leerlaufabschaltung). Die Nutzereinweisung enthält Hinweise zum sicheren und energiesparenden Betrieb.',
    'dauer': '4 UE', 'baut_auf': [6, 7], 'sdg': [3, 7, 8], 'zu': ['Sicherheitseinrichtungen und Arbeitsschutz bei der Inbetriebnahme', 'Umrichter- und Reglerparametrierung'],
    'leitfrage': 'Wie übergibt die Klasse eine Anlage so, dass sie sicher läuft und im Betrieb keine Energie verschwendet?',
    'ziele': [
        'Die Lernenden legen die Vorgehensweise einer Inbetriebnahme fest und begründen die Reihenfolge der Prüfschritte.',
        'Die Lernenden prüfen und dokumentieren Sicherheitseinrichtungen und Energiefunktionen in einem Inbetriebnahmeprotokoll.',
        'Die Lernenden weisen Betreiber in den sicheren und energiesparenden Betrieb ein.',
    ],
    'erfolgskriterien': [
        'Ich kann begründen, welche Prüfungen vor dem Automatikbetrieb abgeschlossen sein müssen.',
        'Ich kann Prüfpunkte mit Kriterium in ein Inbetriebnahmeprotokoll aufnehmen.',
        'Ich kann Betreibern in wenigen Sätzen erklären, wie die Anlage sicher und sparsam betrieben wird.',
    ],
    'ablauf': [
        ph('Einstieg', 15, 'Plenum', 'Zwei Übergabeprotokolle werden gezeigt, eines enthält weder Prüfung der Sicherheitseinrichtungen noch Angaben zu Energiefunktionen. Frage: Welche Folgen kann das für Beschäftigte und Betreiber haben?'),
        ph('Planung', 40, 'Gruppenarbeit', 'Die Gruppen legen Reihenfolge, Verantwortlichkeiten und Zeitbedarf der Inbetriebnahme fest. Sie erstellen einen Sicherheitsteil (Not-Halt, Schutztür, Wiederanlauf, Sicherheitsabstände, vgl. LF 6) und einen Energieteil (Rampen, Energiesparfunktionen des Umrichters, Leerlaufabschaltung aus LF 7, Bereitschaftsbetrieb) mit Prüfkriterien.'),
        ph('Inbetriebnahme', 75, 'Gruppenarbeit', 'Die Gruppen nehmen die Übungsanlage in Betrieb oder führen eine virtuelle Inbetriebnahme mit einer Simulation durch. Sie arbeiten das Protokoll ab, ändern Parameter, wo nötig, und dokumentieren Messwerte und Einstellungen. Sicherheitsprüfungen nur nach Freigabe durch die Lehrkraft.'),
        ph('Übergabe', 50, 'Rollenspiel', 'Je eine Gruppe übergibt die Anlage an eine andere Gruppe als Betreiber: Nutzereinweisung mit sicherem Bedienen und Hinweisen zum energiesparenden Betrieb, Fragen der Betreiber, Unterschrift unter das Protokoll. Eine Beobachtungsperson achtet auf Vollständigkeit und Verständlichkeit. Abschluss: Bedeutung von Protokoll und Einweisung für Gewährleistung und Kundenbeziehung.'),
    ],
    'zwischencheck': {'phase': 'Planung', 'text': 'Welche Prüfung muss vor dem ersten Automatikbetrieb abgeschlossen sein, und warum?', 'dann': 'Gemeinsam begründen, dass die Sicherheitsfunktionen vor dem Automatikbetrieb geprüft sein müssen, und die Reihenfolge an der Tafel festhalten.'},
    'ergebnis': 'Inbetriebnahmeprotokoll mit Sicherheits- und Energieteil und eine Nutzereinweisung.',
    'material': {
        'vorhanden': ['Automatisierte Übungsanlage oder Simulationsmodell', 'Handbücher von Steuerung und Umrichter'],
        'vorbereiten': ['Zwei Beispielprotokolle für den Einstieg', 'Vorlage Inbetriebnahmeprotokoll', 'Beobachtungsbogen für die Übergabe'],
    },
    'fehlvorstellungen': [
        {'vorstellung': 'Energiefunktionen kann der Betreiber später selbst einstellen.', 'klaerung': 'Was bei der Übergabe weder eingestellt noch erklärt wird, bleibt im Betrieb leicht unverändert. Die Inbetriebnahme ist der Zeitpunkt, an dem Fachkräfte die Einstellungen am wirksamsten festlegen.'},
        {'vorstellung': 'Wenn die Anlage läuft, ist die Inbetriebnahme abgeschlossen.', 'klaerung': 'Zur Inbetriebnahme gehören die Prüfung der Sicherheitseinrichtungen, das Protokoll und die Einweisung. Erst damit ist die Anlage sicher übergeben.'},
    ],
    'aufgabe': {
        'text': 'Formulieren Sie für eine Förderanlage mit Umrichterantrieb fünf Prüfpunkte des Inbetriebnahmeprotokolls, davon drei zur Sicherheit und zwei zur Energie, jeweils mit Prüfkriterium. Formulieren Sie außerdem zwei Sätze der Nutzereinweisung zum energiesparenden Betrieb.',
        'erwartung': 'Sicherheit: Not-Halt löst aus und setzt alle Antriebe still, Wiederanlauf nur nach Startbefehl; Schutztür verhindert Bewegung bei geöffneter Tür; Lichtvorhang mit berechnetem Mindestabstand montiert. Energie: Leerlaufabschaltung nach festgelegter Zeit ohne Werkstück aktiv; Energiesparfunktion des Umrichters aktiviert oder begründet deaktiviert; Leistungsaufnahme im Stillstand gemessen. Einweisung zum Beispiel: Bei längeren Pausen die Anlage über die Taste Bereitschaft in den Sparbetrieb schalten. Die Leerlaufabschaltung nicht deaktivieren, sie startet die Anlage beim nächsten Werkstück automatisch.',
    },
    'gestaltungskompetenz': [
        GK(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken bei der Inbetriebnahme und legen Prüfschritte fest, die sie beherrschbar machen. Überprüfbar über Protokoll und Aufgabe.'),
        GK(7, 'gefoerdert', 'Die Lernenden erklären Betreibern, wie sie die Anlage sicher und sparsam nutzen.'),
    ],
}

INSTANDHALTUNG = {
    'titel': 'Vorausschauende Instandhaltung mit Zustandsdaten',
    'beschreibung': 'Die Klasse wertet Zustandsdaten einer Komponente aus (zum Beispiel Schwingung eines Lagers oder Stromaufnahme eines Antriebs), legt Warn- und Eingriffsgrenzen fest und vergleicht den Austausch nach festem Intervall mit einem zustandsorientierten Austausch nach Ersatzteilbedarf, Ausfallrisiko und Kosten.',
    'dauer': '3 UE', 'baut_auf': [9], 'sdg': [9, 12], 'zu': ['Abnutzungsvorrat und vorausschauende Instandhaltung'],
    'leitfrage': 'Wie lässt sich der Abnutzungsvorrat einer Komponente mit Zustandsdaten nutzen, ohne die Anlagenverfügbarkeit zu gefährden?',
    'ziele': [
        'Die Lernenden werten Zustandsdaten statistisch aus und legen Warn- und Eingriffsgrenzen fest.',
        'Die Lernenden vergleichen Intervallaustausch und zustandsorientierten Austausch nach Ersatzteilbedarf, Ausfallrisiko und Kosten.',
        'Die Lernenden formulieren eine begründete Empfehlung mit den Bedingungen, unter denen sie gilt.',
    ],
    'erfolgskriterien': [
        'Ich kann einen Trend in Zustandsdaten erkennen und eine Eingriffsgrenze begründen.',
        'Ich kann die Kosten zweier Instandhaltungsstrategien vorab abschätzen.',
        'Ich kann erklären, wann ein fester Intervalltausch trotzdem richtig ist.',
    ],
    'ablauf': [
        ph('Einstieg', 15, 'Plenum', 'Fotos von drei Lagern aus einem Intervalltausch, zwei davon kaum abgenutzt. Frage: Was wurde hier ungenutzt entsorgt, und was wäre das Risiko gewesen, sie weiterlaufen zu lassen?'),
        ph('Erarbeitung', 45, 'Partnerarbeit', 'Die Paare werten einen Datensatz in einer Tabellenkalkulation aus (zum Beispiel Schwingungswerte eines Lagers über mehrere Wochen): Mittelwert, Streuung, gleitender Mittelwert, Trend. Sie legen Warn- und Eingriffsgrenze fest und schätzen ab, wann ein Austausch geplant werden sollte.'),
        ph('Vergleich', 45, 'Gruppenarbeit', 'Für eine Anlage mit 20 gleichartigen Lagern vergleichen die Gruppen den jährlichen Intervalltausch mit einem zustandsorientierten Austausch: Ersatzteilverbrauch, Arbeitszeit, Kosten der Messtechnik, geplante und ungeplante Stillstände, Sicherheit. Sie erstellen eine Vorabschätzung der Kosten.'),
        ph('Sicherung', 30, 'Plenum', 'Die Gruppen stellen ihre Empfehlung vor. Die Klasse hält fest, unter welchen Bedingungen die zustandsorientierte Instandhaltung Ersatzteile und Abfall spart und wann ein fester Intervalltausch richtig bleibt (sicherheitsrelevante Teile, fehlende Messmöglichkeit).'),
    ],
    'zwischencheck': {'phase': 'Erarbeitung', 'text': 'Ab welcher Woche überschreitet der Trend die Warngrenze?', 'dann': 'Streuen die Antworten stark, gemeinsam einen gleitenden Mittelwert bilden und erneut ablesen.'},
    'ergebnis': 'Auswertung der Zustandsdaten mit Grenzwerten, Kostenvergleich zweier Strategien und eine begründete Empfehlung.',
    'material': {
        'vorhanden': ['Tabellenkalkulation'],
        'vorbereiten': ['Datensatz mit Zustandsdaten über mehrere Wochen', 'Fotos abgenutzter und neuwertiger Lager', 'Beispielkosten für Ersatzteile, Arbeitszeit und Messtechnik'],
    },
    'fehlvorstellungen': [
        {'vorstellung': 'Ein Tausch nach festem Intervall ist immer die sicherste und damit beste Lösung.', 'klaerung': 'Auch neue Teile können früh ausfallen, etwa durch Montagefehler. Ein fester Intervalltausch verbraucht Abnutzungsvorrat und Ersatzteile. Für sicherheitsrelevante Teile oder ohne verlässliche Messung kann er trotzdem die richtige Wahl sein.'},
        {'vorstellung': 'Zustandsüberwachung lohnt sich bei jeder Komponente.', 'klaerung': 'Messtechnik, Datenpflege und Auswertung kosten Geld und Zeit. Sie lohnen sich vor allem bei teuren oder ausfallkritischen Komponenten.'},
    ],
    'aufgabe': {
        'text': 'An einer Anlage werden 20 Lager bisher einmal im Jahr getauscht (Teil 80 €, Arbeitszeit 1 Stunde zu 60 €). Bei zustandsorientierter Instandhaltung müssten im Mittel 6 Lager im Jahr getauscht werden, die Messtechnik kostet 1200 € im Jahr (Beispielwerte). Berechnen Sie die Kosten beider Strategien und die Zahl der eingesparten Lager. Nennen Sie zwei Bedingungen für Ihre Empfehlung.',
        'erwartung': 'Intervall: 20 · (80 € + 60 €) = 2800 €. Zustandsorientiert: 6 · 140 € + 1200 € = 2040 €. Ersparnis 760 € und 14 Lager pro Jahr. Bedingungen: verlässliche Messung und Auswertung, planbarer Stillstand für den Tausch, kein sicherheitsrelevantes Bauteil.',
    },
    'gestaltungskompetenz': [
        GK(2, 'ueberpruefbar', 'Die Lernenden schätzen aus Daten die weitere Entwicklung ab und beurteilen die Folgen für Kosten und Ressourcen. Überprüfbar über die Aufgabe.'),
        GK(4, 'gefoerdert', 'Die Lernenden wägen Ausfallrisiko und Ressourcenverbrauch gegeneinander ab.'),
    ],
}

PFLICHTENHEFT = {
    'titel': 'Pflichtenheft mit Anforderungen an Energie und Recycling',
    'beschreibung': 'Die Klasse ergänzt das Pflichtenheft eines Automatisierungsprojekts um überprüfbare Anforderungen an Energiebedarf, Bereitschaftsbetrieb, Demontage und Recycling und bewertet zwei Lösungsvarianten nach Wirtschaftlichkeit und Umweltwirkung.',
    'dauer': '3 UE', 'baut_auf': [8, 11], 'sdg': [9, 12], 'zu': ['Recycling', 'Anlagen- und Produktgestaltung, Wirtschaftlichkeit'],
    'leitfrage': 'Welche Anforderungen an Energiebedarf und Recycling nimmt die Klasse in das Pflichtenheft einer Anlage auf, und wie lassen sie sich bei der Abnahme prüfen?',
    'ziele': [
        'Die Lernenden formulieren Anforderungen an Energiebedarf und Recycling so, dass sie bei der Abnahme überprüfbar sind.',
        'Die Lernenden bewerten zwei Lösungsvarianten nach Anschaffung, Energiekosten über die Nutzungsdauer, Wartung und Entsorgung.',
        'Die Lernenden begründen, wie Entscheidungen in der Planung Demontage und Recycling einer Anlage beeinflussen.',
    ],
    'erfolgskriterien': [
        'Ich kann eine Anforderung mit Messgröße, Grenzwert und Messbedingung formulieren.',
        'Ich kann zwei Varianten über die Nutzungsdauer vergleichen.',
        'Ich kann drei Gestaltungsmerkmale nennen, die das Recycling erleichtern.',
    ],
    'ablauf': [
        ph('Einstieg', 15, 'Plenum', 'Zwei Anforderungen werden gegenübergestellt: „Die Anlage soll energiesparend sein.“ und „Im Stillstand von mehr als 5 Minuten nimmt die Anlage höchstens 200 W auf.“ Frage: Welche Anforderung lässt sich bei der Abnahme prüfen?'),
        ph('Erarbeitung', 45, 'Gruppenarbeit', 'Für ihr eigenes Projekt oder ein Musterprojekt (zum Beispiel eine Sortieranlage) formulieren die Gruppen Anforderungen: Energie (Leistungsaufnahme in den Betriebszuständen, Energiezähler, Leerlauf), Material (Komponenten mit Rücknahme durch den Hersteller, lösbare Verbindungen, Kennzeichnung von Kunststoffen, Dokumentation von Batterien und Inhaltsstoffen). Zu jeder Anforderung legen sie ein Prüfkriterium fest.'),
        ph('Bewertung', 45, 'Partnerarbeit', 'Die Paare vergleichen zwei Varianten einer Linearachse (pneumatisch und elektrisch) nach Anschaffung, Energiekosten über zehn Jahre, Wartung und Entsorgung in einer Bewertungsmatrix.'),
        ph('Sicherung', 30, 'Plenum', 'Die Gruppen stellen Anforderungen und Bewertung vor. Die Klasse diskutiert, wer die Mehrkosten trägt und wer den Nutzen hat. Abschluss: Welche Anforderungen übernehmen die Gruppen in ihr Projekt in LF 13?'),
    ],
    'zwischencheck': {'phase': 'Erarbeitung', 'text': 'Jede Gruppe liest eine Anforderung vor. Wie würde sie bei der Abnahme geprüft?', 'dann': 'Fehlt das Prüfkriterium, gemeinsam Messgröße, Grenzwert und Messbedingung ergänzen.'},
    'ergebnis': 'Ergänzter Abschnitt Energie und Recycling im Pflichtenheft und eine Bewertungsmatrix zweier Varianten.',
    'wirkung': {'an': 'Auftraggeber des Projekts (bei realen Projekten aus Schule oder Betrieb)', 'text': 'Stammt das Projekt aus Schule oder Betrieb, legt die Gruppe dem Auftraggeber die zusätzlichen Anforderungen als Vorschlag vor. Die Entscheidung bleibt beim Auftraggeber.'},
    'material': {
        'vorhanden': ['Pflichtenheft eines Projekts oder Musterpflichtenheft', 'Tabellenkalkulation'],
        'vorbereiten': ['Datenblätter je einer pneumatischen und einer elektrischen Linearachse mit Preisen (Beispielwerte)', 'Informationsblatt recyclinggerechte Gestaltung'],
    },
    'fehlvorstellungen': [
        {'vorstellung': 'Recycling ist Sache des Entsorgers am Ende der Nutzung.', 'klaerung': 'Ob sich eine Anlage gut zerlegen und verwerten lässt, entscheidet sich bei Planung und Materialwahl. Später lässt sich daran wenig ändern.'},
        {'vorstellung': 'Elektrische Achsen sind immer sparsamer als pneumatische.', 'klaerung': 'Elektrische Antriebe benötigen in vielen Anwendungen weniger Energie. Das Ergebnis hängt aber von Taktzahl, Haltekräften, Anschaffungskosten und vorhandener Druckluftversorgung ab und wird im Einzelfall verglichen.'},
    ],
    'aufgabe': {
        'text': 'Variante A (pneumatische Achse) kostet 3000 € und verursacht 900 € Energiekosten im Jahr, Variante B (elektrische Achse) kostet 5500 € und verursacht 250 € Energiekosten im Jahr (Beispielwerte). Berechnen Sie die Gesamtkosten über zehn Jahre und die Amortisationszeit des Mehrpreises. Formulieren Sie eine überprüfbare Anforderung zum Energiebedarf im Stillstand.',
        'erwartung': 'A: 3000 € + 10 · 900 € = 12.000 €. B: 5500 € + 10 · 250 € = 8000 €. Mehrpreis 2500 €, Einsparung 650 € pro Jahr, Amortisation ≈ 3,8 Jahre. Anforderung zum Beispiel: Nach 5 Minuten ohne Werkstück nimmt die Achse einschließlich Steuerung höchstens 30 W auf, gemessen am Einspeisepunkt.',
    },
    'gestaltungskompetenz': [
        GK(2, 'ueberpruefbar', 'Die Lernenden beurteilen Varianten über die gesamte Nutzungsdauer. Überprüfbar über die Aufgabe.'),
        GK(8, 'gefoerdert', 'Die Lernenden wägen Anschaffungskosten, Betriebskosten und Umweltwirkung gegeneinander ab.'),
    ],
}

BILANZ = {
    'titel': 'Energie- und Ressourcenbilanz eines Automatisierungsprojekts',
    'beschreibung': 'Jedes Projekt enthält einen Abschnitt zu Energiebedarf, CO₂-Emissionen und Recycling der geplanten Anlage. Die Klasse nutzt dafür die Methoden aus den früheren Lernfeldern: Emissionsfaktor (LF 5), Lebenszykluskosten (LF 8), Energiekennzahl (LF 11) und Anforderungen aus dem Pflichtenheft (LF 12). Die Beurteilung erfolgt nach den Aspekten des Lehrplans.',
    'dauer': 'im Projekt', 'baut_auf': [5, 8, 11, 12], 'sdg': [7, 12, 13], 'zu': ['Ökonomische und ökologische Beurteilung der Arbeitsergebnisse'],
    'leitfrage': 'Wie wirkt sich das eigene Projekt über seinen Lebensweg auf Energiebedarf, Klima und Ressourcen aus, und welche sparsamere Variante lässt sich anbieten?',
    'ziele': [
        'Die Lernenden erstellen für ihr Projekt eine Bilanz aus Energiebedarf, CO₂-Emissionen, Lebenszykluskosten und Recyclingwegen.',
        'Die Lernenden entwickeln mindestens eine Variante mit geringerem Energie- oder Materialeinsatz und vergleichen sie mit der Ausgangslösung.',
        'Die Lernenden beurteilen ihr Projekt unter arbeitsorganisatorischen, technischen, ökonomischen und ökologischen Aspekten.',
    ],
    'erfolgskriterien': [
        'Ich kann die Methoden aus früheren Lernfeldern auf mein eigenes Projekt anwenden.',
        'Ich kann eine sparsamere Variante begründet vorschlagen.',
        'Ich kann mein Projekt nach den vier Aspekten des Lehrplans beurteilen.',
    ],
    'ablauf': [
        ph('Einführung', 45, 'Plenum', 'Zu Beginn der Projektphase stellt die Lehrkraft den Abschnitt „Energie und Ressourcen“ des Projektberichts vor. Die Klasse wiederholt die Methoden aus den früheren Lernfeldern: Emissionsfaktor (LF 5), Lebenszykluskosten (LF 8), Energiekennzahl (LF 11), Anforderungen im Pflichtenheft (LF 12). Bewertungskriterien werden gemeinsam festgelegt.'),
        ph('Projektarbeit', 90, 'Gruppenarbeit', 'Im Rahmen der Projektarbeit erstellen die Gruppen ihre Bilanz: Verbraucherliste und Jahresenergiebedarf, CO₂-Emissionen, Lebenszykluskosten der Hauptkomponenten, Materialliste mit Recyclingweg und mindestens eine Variante mit geringerem Energie- oder Materialeinsatz. Die Lehrkraft berät in einer Zwischenbesprechung.'),
        ph('Präsentation', 45, 'Plenum', 'In der Projektpräsentation stellt jede Gruppe ihre Bilanz in höchstens drei Minuten vor und beurteilt ihr Projekt unter arbeitsorganisatorischen, technischen, ökonomischen und ökologischen Aspekten. Die Klasse gibt Rückmeldung nach den vereinbarten Kriterien.'),
    ],
    'zwischencheck': {'phase': 'Projektarbeit', 'text': 'In der Zwischenbesprechung nennt jede Gruppe ihren Jahresenergiebedarf und die Annahmen dazu.', 'dann': 'Fehlen Betriebsstunden oder Betriebszustände, gemeinsam ein realistisches Nutzungsprofil festlegen, bevor weitergerechnet wird.'},
    'ergebnis': 'Abschnitt „Energie und Ressourcen“ im Projektbericht und Kurzpräsentation.',
    'wirkung': {'an': 'Auftraggeber des Projekts', 'text': 'Ist das Projekt ein realer Auftrag aus Schule oder Betrieb, wird die Variante mit geringerem Energie- oder Materialeinsatz dem Auftraggeber als Option vorgelegt. Die Entscheidung bleibt beim Auftraggeber.'},
    'material': {
        'vorhanden': ['Projektunterlagen der Gruppen', 'Tabellenkalkulation'],
        'vorbereiten': ['Vorlage für den Abschnitt „Energie und Ressourcen“', 'Emissionsfaktor und Arbeitspreis als Beispielwerte (aktuell prüfen)', 'Bewertungskriterien'],
    },
    'fehlvorstellungen': [
        {'vorstellung': 'Bei einer kleinen Anlage lohnt sich eine Energiebilanz nicht.', 'klaerung': 'Auch kleine Anlagen laufen oft viele Jahre. Über die Nutzungsdauer kann der Energiebedarf die Anschaffungskosten übersteigen. Erst die Bilanz zeigt, ob das so ist.'},
    ],
    'aufgabe': {
        'text': 'Eine geplante Anlage nimmt im Betrieb 3,2 kW und im Stillstand 0,6 kW auf. Sie läuft 3000 Stunden im Jahr und steht 5000 Stunden im Stillstand unter Spannung. Berechnen Sie den Jahresenergiebedarf und die CO₂-Emissionen (0,4 kg je kWh, Beispielwert). Schlagen Sie eine Variante vor und berechnen Sie deren Wirkung.',
        'erwartung': 'Betrieb 3,2 kW · 3000 h = 9600 kWh, Stillstand 0,6 kW · 5000 h = 3000 kWh, zusammen 12.600 kWh und ≈ 5 t CO₂. Variante zum Beispiel: Abschaltung im Stillstand auf 0,1 kW senkt den Stillstandsbedarf auf 500 kWh, Einsparung 2500 kWh und 1 t CO₂ pro Jahr.',
    },
    'gestaltungskompetenz': [
        GK(3, 'ueberpruefbar', 'Die Lernenden verbinden Methoden aus mehreren Lernfeldern zu einer Gesamtbewertung ihres Projekts. Überprüfbar über den Projektbericht.'),
        GK(10, 'gefoerdert', 'Die Gruppen planen ihr Projekt selbstständig und entwickeln eigene Varianten.'),
    ],
}

# ---------------------------------------------------------------- Lernfelder

lf5 = bt_lf(5)
lf5['fundstelle'] = 'LPR S. 10'

LF = [
    lf5,
    {
        'nr': 6, 'titel': 'Anlagen analysieren und deren Sicherheit prüfen', 'jgst': '11', 'fach': 'sgt', 'stunden': 60, 'fpl': 24, 'fundstelle': 'LPR S. 11',
        'kompetenz': 'Automatisierte Anlagen mit mechanischen, elektrischen, pneumatischen und hydraulischen Komponenten analysieren, Signal-, Energie- und Stoffflüsse untersuchen und Prüfungen unter den Aspekten Betriebssicherheit und Personenschutz durchführen und dokumentieren.',
        'bezuege': [
            bz('direkt', 'Personenschutz an automatisierten Anlagen', 'Die Schülerinnen und Schüler führen Funktionsprüfungen, Sichtprüfungen und Messungen durch, speziell unter den Aspekten Betriebssicherheit und Personenschutz. Inhalte sind unter anderem Vermeidung von unerwartetem Anlauf, Zweihandschaltung, Handlungen im Notfall und berührungslos wirkende Schutzeinrichtungen.', 'LPR S. 11, Zielformulierung Absatz 3, Inhalte', [3, 8]),
            bz('indirekt', 'Energie- und Stoffflüsse', 'Die Untersuchung von Signal-, Energie- und Stoffflüssen der Funktionseinheiten ist ein Anknüpfungspunkt, um Energieverluste in einer Anlage zu erkennen, etwa durch Leckagen in der Pneumatik.', 'LPR S. 11, Zielformulierung Absatz 2', [7, 12]),
        ],
        'ideen': [SCHUTZ, DRUCKLUFT], 'hinweis': '',
    },
    {
        'nr': 7, 'titel': 'Steuerungen für Anlagen programmieren und realisieren', 'jgst': '11', 'fach': 'st', 'stunden': 84, 'fpl': 12, 'fundstelle': 'LPR S. 12',
        'kompetenz': 'Anlagensteuerungen nach Pflichtenheft planen, normenkonforme Programme mit Verknüpfungs- und Ablaufsteuerungen entwickeln, testen und dokumentieren und die Steuerungen den Betreibern übergeben.',
        'bezuege': [
            bz('indirekt', 'Energiesparfunktionen in Steuerungen', 'Die Planung nach Pflichtenheft, Betriebsarten sowie Prozess-Datenerfassung und -speicherung erlauben es, Energiesparfunktionen wie das Abschalten im Leerlauf als Anforderung aufzunehmen.', 'LPR S. 12, Zielformulierung Absatz 1 und 3, Inhalte', [7, 12]),
            bz('direkt', 'Anlagensicherheit durch Hardware und Programmierung', 'Anlagensicherheit durch Hardware und Programmierung', 'LPR S. 12, Inhalte', [3, 8], zitat=True),
        ],
        'ideen': [bt_idee('Leerlaufabschaltung in einer Steuerung', zu=['Energiesparfunktionen in Steuerungen', 'Anlagensicherheit durch Hardware und Programmierung'])],
        'hinweis': 'Die Idee zur Leerlaufabschaltung ist gleich wie beim Elektroniker für Betriebstechnik. Die Testfälle mit Not-Halt und Wiederanlauf greifen den Bezug zur Anlagensicherheit auf.',
    },
    {
        'nr': 8, 'titel': 'Antriebssysteme auswählen und integrieren', 'jgst': '11', 'fach': 'kat', 'stunden': 60, 'fpl': 24, 'fundstelle': 'LPR S. 13',
        'kompetenz': 'Elektrische und pneumatische Antriebe nach Prozessanforderungen auswählen und auch unter ökonomischen Aspekten bewerten, EMV-gerecht installieren, parametrieren und in Steuerungen und Regelungen integrieren.',
        'bezuege': [
            bz('indirekt', 'Antriebe unter ökonomischen Aspekten bewerten', 'Die Schülerinnen und Schüler bewerten die Antriebe hinsichtlich ihrer Eignung, auch unter ökonomischen Aspekten. Daran lassen sich Energiekosten über die Nutzungsdauer und Effizienzklassen anschließen.', 'LPR S. 13, Zielformulierung Absatz 1', [7, 9]),
            bz('direkt', 'Drehzahlregelung und Stromrichter', 'Stromrichter und Drehzahlregelung ermöglichen es, die Leistung eines Antriebs an den tatsächlichen Bedarf des Prozesses anzupassen.', 'LPR S. 13, Inhalte', [7, 9]),
        ],
        'ideen': [bt_idee('Lebenszykluskosten eines Motors', zu=['Antriebe unter ökonomischen Aspekten bewerten']), DREHZAHL],
        'hinweis': 'Der Plan nennt nur ökonomische Aspekte, deshalb ist die Bewertung der Antriebe als indirekt eingestuft.',
    },
    {
        'nr': 9, 'teil': 1, 'titel': 'Steuerungssysteme und Kommunikationssysteme integrieren', 'jgst': '11', 'fach': 'its', 'stunden': 24, 'fpl': None, 'fundstelle': 'LPR S. 14',
        'kompetenz': 'Steuerungssysteme über Kommunikationssysteme mit informationstechnischen Systemen vernetzen, den Datenaustausch analysieren, Anwendersoftware unter Berücksichtigung der Betriebs- und Anlagensicherheit konfigurieren und dokumentieren.',
        'bezuege': [
            bz('indirekt', 'Messdatenpräsentation und Mensch-Maschine-Interface', 'Tabellarische und grafische Messdatenpräsentation sowie das Mensch-Maschine-Interface sind Anknüpfungspunkte, um Energiedaten einer Anlage zu erfassen und für Bedienende sichtbar zu machen.', 'LPR S. 14, Inhalte', [9, 12]),
        ],
        'ideen': [], 'hinweis': 'Zielformulierung und Inhalte sind in beiden Teilen gleich. Die Unterrichtsidee steht bei Teil 2.',
    },
    {
        'nr': 10, 'titel': 'Automatisierungssysteme in Betrieb nehmen und übergeben', 'jgst': '12/13', 'fach': 'kat', 'stunden': 98, 'fpl': 28, 'fundstelle': 'LPR S. 15',
        'kompetenz': 'Inbetriebnahmeverfahren analysieren und festlegen, Komponenten zu Automatisierungssystemen verknüpfen und in Betrieb nehmen, Sicherheitseinrichtungen prüfen und einstellen, Anlagen nach Qualitätsmerkmalen prüfen, dokumentieren und übergeben.',
        'bezuege': [
            bz('direkt', 'Sicherheitseinrichtungen und Arbeitsschutz bei der Inbetriebnahme', 'Die Schülerinnen und Schüler prüfen, justieren und stellen Sicherheitseinrichtungen ein. Sie beachten dabei die Betriebssicherheit sowie die Vorschriften des Gesundheits- und Arbeitsschutzes.', 'LPR S. 15, Zielformulierung Absatz 4', [3, 8]),
            bz('indirekt', 'Umrichter- und Reglerparametrierung', 'Die Parametrierung von Umrichtern und Reglern bei der Inbetriebnahme ist ein Anknüpfungspunkt, um Energiesparfunktionen einzustellen und Betreiber in einen sparsamen Betrieb einzuweisen.', 'LPR S. 15, Inhalte', [7]),
        ],
        'ideen': [INBETRIEB], 'hinweis': '',
    },
    {
        'nr': 11, 'titel': 'Automatisierungssysteme in Stand halten und optimieren', 'jgst': '12/13', 'fach': 'kat', 'stunden': 70, 'fpl': 28, 'fundstelle': 'LPR S. 16',
        'kompetenz': 'Vorbeugende und vorausschauende Instandhaltung planen und durchführen, Fehler mit Diagnosesystemen eingrenzen, Systemparameter zur Optimierung ändern, Fehler- und Schwachstellenanalysen statistisch auswerten und Kosten vorab abschätzen.',
        'bezuege': [
            bz('indirekt', 'Abnutzungsvorrat und vorausschauende Instandhaltung', 'Vorausschauende Instandhaltung und die Nutzung des Abnutzungsvorrats sind Anknüpfungspunkte, um Komponenten so lange wie sicher möglich zu nutzen und Ersatzteile und Abfall zu sparen.', 'LPR S. 16, Zielformulierung Absatz 2, Inhalte', [9, 12]),
            bz('indirekt', 'Prozessoptimierung mit Prozessdaten', 'Prozessoptimierung sowie Datenerfassung, -analyse und -verarbeitung lassen sich mit dem Ziel verbinden, den Energieeinsatz einer Anlage zu senken.', 'LPR S. 16, Zielformulierung Absatz 4, Inhalte', [9, 12]),
        ],
        'ideen': [INSTANDHALTUNG, bt_idee('Kontinuierliche Verbesserung mit Energiekennzahl', zu=['Prozessoptimierung mit Prozessdaten'])],
        'hinweis': '',
    },
    {
        'nr': 9, 'teil': 2, 'titel': 'Steuerungssysteme und Kommunikationssysteme integrieren', 'jgst': '12/13', 'fach': 'its', 'stunden': 70, 'fpl': None, 'fundstelle': 'LPR S. 17',
        'kompetenz': 'Steuerungssysteme über Kommunikationssysteme mit informationstechnischen Systemen vernetzen, den Datenaustausch analysieren, Anwendersoftware unter Berücksichtigung der Betriebs- und Anlagensicherheit konfigurieren und dokumentieren.',
        'bezuege': [
            bz('indirekt', 'Messdatenpräsentation und Mensch-Maschine-Interface', 'Tabellarische und grafische Messdatenpräsentation sowie das Mensch-Maschine-Interface sind Anknüpfungspunkte, um Energiedaten einer Anlage zu erfassen und für Bedienende sichtbar zu machen.', 'LPR S. 17, Inhalte', [9, 12]),
        ],
        'ideen': [MONITORING], 'hinweis': 'Die informationstechnischen Schutzziele (Inhalte) sind nicht als eigener Bezug erfasst, werden in der Idee aber auf Energiedaten angewendet.',
    },
    {
        'nr': 12, 'titel': 'Automatisierungssysteme planen', 'jgst': '12/13', 'fach': 'aut', 'stunden': 56, 'fpl': None, 'fundstelle': 'LPR S. 18',
        'kompetenz': 'Projekte aus den Einsatzgebieten für die Errichtung und Änderung von Automatisierungssystemen planen, praxisgerechte Lösungen entwickeln, technische Unterlagen erstellen, Kosten kalkulieren und Instrumente des Qualitätsmanagements anwenden.',
        'bezuege': [
            bz('explizit', 'Recycling', 'Recycling', 'LPR S. 18, Inhalte', [12], zitat=True),
            bz('indirekt', 'Anlagen- und Produktgestaltung, Wirtschaftlichkeit', 'Anlagen- und Produktgestaltung sowie Wirtschaftlichkeit sind Anknüpfungspunkte, um Energiebedarf und Lebensweg einer Anlage schon bei der Planung zu berücksichtigen.', 'LPR S. 18, Inhalte', [9, 12]),
        ],
        'ideen': [PFLICHTENHEFT], 'hinweis': '',
    },
    {
        'nr': 13, 'titel': 'Automatisierungssysteme realisieren', 'jgst': '12/13', 'fach': 'aut', 'stunden': 70, 'fpl': 28, 'fundstelle': 'LPR S. 19',
        'kompetenz': 'Automatisierungssysteme und Anlagenkomponenten realisieren, in Betrieb nehmen, Störungen systematisch beseitigen, Projektdokumentationen erstellen, die Funktion demonstrieren und Arbeitsergebnisse beurteilen.',
        'bezuege': [
            bz('explizit', 'Ökonomische und ökologische Beurteilung der Arbeitsergebnisse', 'Die Schülerinnen und Schüler beurteilen ihre Arbeitsergebnisse und den Handlungsprozess unter arbeitsorganisatorischen, technischen, ökonomischen und ökologischen Aspekten.', 'LPR S. 19, Zielformulierung Absatz 4', [9, 12], zitat=True),
        ],
        'ideen': [BILANZ], 'hinweis': '',
    },
]

# ---------------------------------------------------------------- Beruf

ueber = [copy.deepcopy(b) for b in BT['uebergreifend']]
ueber[0].update({'thema': 'Arbeitssicherheit, Gesundheits- und Umweltschutz in allen Lernfeldern', 'text': 'Kompetenzen in Arbeitssicherheit, Gesundheits- und Umweltschutz sowie Digitalisierung der Arbeit, Datenschutz und Informationssicherheit sind durchgängige Ziele aller Lernfelder.'})

BERUF = {
    'id': 'elektroniker-automatisierungstechnik',
    'name': 'Elektroniker/-in für Automatisierungstechnik',
    'berufsfeld': 'elektrotechnik',
    'dauer_monate': 42,
    'stand': '2026-12-12',
    'quellen': [
        {'art': 'Lehrplanrichtlinien Bayern', 'titel': 'Lehrplanrichtlinien für die Berufsschule, Fachklassen Elektroniker/Elektronikerin für Automatisierungstechnik, Jahrgangsstufen 11 bis 13', 'herausgeber': 'ISB München im Auftrag des StMUK', 'stand': '2018-10', 'gueltig_ab': 'Schuljahr 2018/19, beginnend mit Jgst. 11', 'url': 'https://www.isb.bayern.de', 'kuerzel': 'LPR'},
        {'art': 'Rahmenlehrplan KMK', 'titel': 'Rahmenlehrplan für den Ausbildungsberuf Elektroniker für Automatisierungstechnik/Elektronikerin für Automatisierungstechnik', 'stand': 'Beschluss vom 16.05.2003 in der Fassung vom 23.02.2018', 'url': '', 'kuerzel': 'RLP'},
        {'art': 'Ausbildungsordnung', 'titel': 'Verordnung über die Berufsausbildung in den industriellen Elektroberufen', 'stand': 'Neufassung vom 28.06.2018, gültig ab 01.08.2018 (Scan im Anhang der LPR)', 'url': '', 'kuerzel': 'AO'},
    ],
    'standardberufsbildposition_nachhaltigkeit': False,
    'jahrgangsstufen': copy.deepcopy(BT['jahrgangsstufen']),
    'faecher': [
        {'id': 'iet', 'name': 'Installations- und Energietechnik'},
        {'id': 'sgt', 'name': 'System- und Gerätetechnik'},
        {'id': 'st', 'name': 'Steuerungstechnik'},
        {'id': 'kat', 'name': 'Komponenten der Automatisierungstechnik'},
        {'id': 'its', 'name': 'IT-Systeme'},
        {'id': 'aut', 'name': 'Automation'},
    ],
    'stundentafel': {
        'fundstelle': 'LPR S. 4 und 5',
        'teilzeit': {
            'beschreibung': 'Einzeltagesunterricht, Wochenstunden (Jgst. 11: 1,5 Tage, Jgst. 12 und 13: 1 Tag); Jgst. 13: 12 Unterrichtstage',
            'spalten': ['11', '12', '13'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [1, 1, 1]},
                {'fach': 'Deutsch', 'werte': [1, 1, 1]},
                {'fach': 'Politik und Gesellschaft', 'werte': [1, 1, 1]},
                {'fach': 'Installations- und Energietechnik', 'werte': [2, 0, 0]},
                {'fach': 'System- und Gerätetechnik', 'werte': [1.5, 0, 0]},
                {'fach': 'Steuerungstechnik', 'werte': [2, 0, 0]},
                {'fach': 'Komponenten der Automatisierungstechnik', 'werte': [1.5, 4.5, 0]},
                {'fach': 'IT-Systeme', 'werte': [2, 0.5, 0]},
                {'fach': 'Automation', 'werte': [0, 1, 6]},
                {'fach': 'Englisch', 'werte': [1, 0, 0]},
            ],
        },
        'block': {
            'beschreibung': 'Blockunterricht, Wochenstunden (Jgst. 11 und 12: je 12 Blockwochen, Jgst. 13: 2 Blockwochen)',
            'spalten': ['11', '12', '13'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [3, 3, 3]},
                {'fach': 'Deutsch', 'werte': [3, 3, 3]},
                {'fach': 'Politik und Gesellschaft', 'werte': [3, 3, 3]},
                {'fach': 'Sport', 'werte': [2, 2, 2]},
                {'fach': 'Installations- und Energietechnik', 'werte': [7, 0, 0]},
                {'fach': 'System- und Gerätetechnik', 'werte': [5, 0, 0]},
                {'fach': 'Steuerungstechnik', 'werte': [7, 0, 0]},
                {'fach': 'Komponenten der Automatisierungstechnik', 'werte': [5, 12, 12]},
                {'fach': 'IT-Systeme', 'werte': [2, 5, 5]},
                {'fach': 'Automation', 'werte': [0, 9, 9]},
                {'fach': 'Englisch', 'werte': [2, 2, 2]},
            ],
        },
    },
    'einleitung': 'Elektronikerinnen und Elektroniker für Automatisierungstechnik planen, programmieren, nehmen in Betrieb und halten automatisierte Anlagen in Stand. Dabei beeinflussen sie, wie viel Energie und Material eine Anlage über ihre Nutzungsdauer benötigt und wie sicher Menschen an ihr arbeiten. Der Lehrplan nennt Arbeitssicherheit, Gesundheits- und Umweltschutz als durchgängige Ziele aller Lernfelder, verlangt eine Bewertung der Energieversorgung nach ökologischen Aspekten (LF 5) und eine Beurteilung der eigenen Arbeitsergebnisse unter ökonomischen und ökologischen Aspekten (LF 13). Weitere Ansatzpunkte sind Antriebe mit Drehzahlregelung (LF 8), Datenerfassung und Prozessoptimierung (LF 9 und 11) sowie Recycling bei der Planung (LF 12).',
    'uebergreifend': ueber,
    'lernfelder': LF,
}

with open('data/berufe/elektroniker-automatisierungstechnik.json', 'w', encoding='utf8') as h:
    json.dump(BERUF, h, ensure_ascii=False, indent=2)
    h.write('\n')
print('geschrieben')
