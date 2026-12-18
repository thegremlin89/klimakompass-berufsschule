#!/usr/bin/env python3
"""Erzeugt data/berufe/bgj-holztechnik.json.

Quelle: quellen/bgj-bau-holz_lp-bayern-2026.txt (Lehrpläne für die Berufsschule, Berufsgrundschuljahr Zimmerer und
Berufsgrundschuljahr Holztechnik, gemeinsame Beschulung in der Berufsgruppe BGJ Bau-Holz, Jgst. 10, Juli 2026,
gültig ab Schuljahr 2026/27). Erfasst ist das BGJ Holztechnik: LF 1 bis 4 (gemeinsam mit dem BGJ Zimmerer) und
LF 5 und 6 (berufsspezifisch Holztechnik). Seitenangaben sind die gedruckten Seitenzahlen.
Die LF 5 bis 9 des BGJ Zimmerer stehen im selben Plan und sind hier nicht erfasst.
Ausbildungsordnung und KMK-Rahmenlehrplan Tischler/Tischlerin (2006) in quellen/tischler_*, verlinkt mit Freigabe von Simon.
Aufruf im Hauptordner: python3 tools/neu/bgj-holztechnik.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from hilfen import bz, ph, gk, fv, idee  # noqa: E402

# ---------------------------------------------------------------- LF 1

GEFAEHRDUNG = idee(
    'Gefährdungen und Ergonomie am Hobelbankarbeitsplatz beurteilen',
    'Zu Beginn des Berufsgrundschuljahres beurteilt die Klasse ihre eigenen Arbeitsplätze in der Schulwerkstatt: Welche Gefährdungen gehen von Handwerkzeugen und handgeführten Maschinen aus, und wie wirkt sich die Arbeitshaltung an der Hobelbank auf den Körper aus? Die Lernenden passen ihren Arbeitsplatz an und halten Regeln fest, die für die ganze Klasse gelten.',
    '3 UE', [], [3, 8], ['Sicherheit am Arbeitsplatz für sich und andere', 'Ergonomische Einrichtung des Arbeitsplatzes'],
    'Wie richtet die Klasse ihre Arbeitsplätze so ein, dass alle über das ganze Schuljahr sicher und ohne Beschwerden arbeiten können?',
    [
        'Die Lernenden ermitteln Gefährdungen an einem Arbeitsplatz mit Handwerkzeugen und handgeführten Maschinen.',
        'Die Lernenden ordnen Schutzmaßnahmen nach der Rangfolge technisch, organisatorisch, persönlich.',
        'Die Lernenden stellen die Arbeitshöhe an der Hobelbank auf ihre Körpergröße ein und begründen die Arbeitshaltung.',
    ],
    [
        'Ich kann drei Gefährdungen an meinem Arbeitsplatz nennen und je eine Schutzmaßnahme zuordnen.',
        'Ich kann erklären, warum eine technische Schutzmaßnahme Vorrang vor der persönlichen Schutzausrüstung hat.',
        'Ich kann meine Arbeitshöhe prüfen und bei Bedarf anpassen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft zeigt Fotos typischer Situationen aus einer Werkstatt (Stechbeitel zum Körper geführt, Kabel der Handkreissäge im Arbeitsbereich, gebeugte Haltung an einer zu niedrigen Hobelbank). Frage: Was fällt auf, und was kann daraus folgen?'),
        ph('Erkundung', 40, 'Partnerarbeit', 'Die Paare untersuchen ihren eigenen Arbeitsplatz mit einem Beobachtungsbogen: Werkzeuge, Maschinen, Spannmittel, Ordnung, Beleuchtung, Arbeitshöhe. Zu jeder Gefährdung notieren sie mögliche Folgen und eine Schutzmaßnahme.'),
        ph('Ergonomie', 30, 'Partnerarbeit', 'Die Paare messen ihre Körpergröße und die Höhe der Hobelbank, vergleichen mit einer Richtwerttabelle (Beispielwerte, die die Lehrkraft prüft) und probieren Hobeln und Sägen in verschiedenen Haltungen. Sie halten fest, welche Haltung den Rücken entlastet und wie sich die Arbeitshöhe anpassen lässt (Unterlage, anderer Platz).'),
        ph('Zusammenführung', 30, 'Plenum', 'Die Ergebnisse werden gesammelt und nach der Rangfolge der Schutzmaßnahmen geordnet. Die Klasse einigt sich auf höchstens acht Werkstattregeln, die sie selbst formuliert.'),
        ph('Sicherung', 20, 'Einzelarbeit', 'Alle tragen die vereinbarten Regeln und ihre eigene Arbeitshöhe in das Werkstattheft ein.'),
    ],
    ('Erkundung', 'Hat jedes Paar zu jeder Gefährdung eine Maßnahme gefunden, die an der Ursache ansetzt?', 'Stehen nur Handschuhe und Schutzbrille auf der Liste, gemeinsam an einem Beispiel prüfen, ob sich die Gefahr durch ein Spannmittel oder eine andere Arbeitsweise ganz vermeiden lässt.'),
    'Ausgefüllte Beobachtungsbögen, angepasste Arbeitsplätze und von der Klasse formulierte Werkstattregeln.',
    ('Schule (Werkstattleitung)', 'Die Klasse übergibt ihre Werkstattregeln der Werkstattleitung. Sie können als Aushang dienen oder mit der Betriebsanweisung der Werkstatt abgeglichen werden.'),
    (['Arbeitsplätze in der Schulwerkstatt', 'Maßband'],
     ['Fotos typischer Situationen', 'Beobachtungsbogen', 'Richtwerttabelle Arbeitshöhe (Beispielwerte, aktuelle Empfehlungen der Berufsgenossenschaft prüfen)']),
    [
        fv('Wer aufpasst, braucht keine Schutzmaßnahmen.', 'Unfälle entstehen häufig bei Routinearbeiten und Ablenkung. Schutzmaßnahmen wirken auch dann, wenn die Aufmerksamkeit nachlässt.'),
        fv('Rückenbeschwerden sind eine Frage des Alters.', 'Beschwerden entstehen über Jahre durch ungünstige Haltung und einseitige Belastung. Eine passende Arbeitshöhe zu Beginn der Ausbildung beugt vor.'),
    ],
    ('Ein Mitschüler stemmt ein Zapfenloch, das Werkstück liegt lose auf der Hobelbank, er beugt sich weit darüber. Nennen Sie zwei Gefährdungen und ordnen Sie ihnen Schutzmaßnahmen nach der Rangfolge zu.',
     'Abrutschen des Stechbeitels durch loses Werkstück: Werkstück einspannen (technisch). Rückenbelastung durch gebeugte Haltung: Arbeitshöhe anpassen oder Werkstück höher spannen (technisch), Pausen und Haltungswechsel (organisatorisch). Gute Antworten setzen an der Ursache an, bevor sie Schutzausrüstung nennen.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefährdungen und wägen Schutzmaßnahmen ab. Überprüfbar über Beobachtungsbogen und Aufgabe.'),
     gk(6, 'gefoerdert', 'Die Klasse legt ihre Werkstattregeln gemeinsam fest.')],
)

HOLZLISTE = idee(
    'Holzliste aus vorhandenen Hölzern mit geringem Verschnitt erstellen',
    'Für ein einfaches Produkt (zum Beispiel ein Wandregal) erstellt die Klasse eine Holzliste und legt die Teile so auf die in der Werkstatt vorhandenen Bretter und Reste, dass möglichst wenig Verschnitt entsteht. Sie berechnet den Verschnitt in Prozent, vergleicht zwei Varianten und beurteilt, welche Reste sich für andere Arbeiten eignen.',
    '3 UE', [], [12, 15], ['Materialberechnung und Auswahl der vorhandenen Hölzer'],
    'Wie plant die Klasse ihr Werkstück so, dass aus dem vorhandenen Holz möglichst viel genutzt wird?',
    [
        'Die Lernenden erstellen eine Holzliste mit Fertig- und Rohmaßen.',
        'Die Lernenden planen den Zuschnitt auf vorhandenen Brettern und berechnen den Verschnitt.',
        'Die Lernenden beurteilen vorhandene Hölzer und Reste nach Verwendbarkeit (Holzfehler, Holzfeuchte).',
    ],
    [
        'Ich kann aus einer Zeichnung eine Holzliste mit Zugaben erstellen.',
        'Ich kann den Verschnitt in Prozent berechnen.',
        'Ich kann begründen, warum ich ein Brett oder einen Rest verwende oder nicht.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt die Restekiste der Werkstatt. Frage: Wie viel von dem Holz, das eine Werkstatt einkauft, wird zum Produkt, und was geschieht mit dem Rest?'),
        ph('Holzliste', 35, 'Einzelarbeit', 'Aus der Zeichnung des Wandregals erstellen alle eine Holzliste mit Fertigmaßen, Zugaben für die Bearbeitung und Rohmaßen. Die Lehrkraft gibt die Zugaben vor.'),
        ph('Zuschnittplan', 45, 'Partnerarbeit', 'Die Paare erhalten die Maße der vorhandenen Bretter und Reste, prüfen sie an den Hölzern selbst (Äste, Risse, Holzfeuchte mit Messgerät) und legen die Teile in zwei Varianten auf: einmal nur aus neuen Brettern, einmal unter Verwendung von Resten. Sie berechnen für beide Varianten den Verschnitt in Prozent.'),
        ph('Vergleich', 25, 'Plenum', 'Die Paare stellen ihre Varianten vor. Die Klasse vergleicht Verschnitt, Arbeitsaufwand und Qualität und hält fest, wann sich die Verwendung von Resten lohnt und wann nicht.'),
        ph('Sicherung', 20, 'Einzelarbeit', 'Alle übertragen den gewählten Zuschnittplan in ihre Fertigungsunterlagen und kennzeichnen verwendbare Reste für die Restekiste.'),
    ],
    ('Zuschnittplan', 'Haben die Paare Holzfehler und Holzfeuchte vor dem Auflegen geprüft?', 'Werden nur Maße verglichen, ein Brett mit Riss oder zu hoher Holzfeuchte zeigen und klären, warum ein rechnerisch passender Rest trotzdem ungeeignet sein kann.'),
    'Holzliste, Zuschnittplan in zwei Varianten mit Verschnittberechnung und gekennzeichnete Reste.',
    ('Schule (Werkstatt)', 'Die Klasse sortiert die Restekiste nach Holzart und Maßen und beschriftet sie, damit nachfolgende Klassen verwendbare Reste schneller finden.'),
    (['Zeichnung eines einfachen Werkstücks', 'Bretter und Reste der Werkstatt', 'Holzfeuchtemessgerät'],
     ['Vorlage Holzliste', 'Liste der vorhandenen Bretter mit Maßen', 'Rasterpapier oder Tabellenkalkulation für den Zuschnittplan']),
    [
        fv('Verschnitt lässt sich nicht vermeiden, deshalb lohnt die Planung nicht.', 'Ein Teil des Verschnitts ist unvermeidbar (Schnittfugen, Holzfehler). Wie viel darüber hinaus anfällt, hängt stark von der Planung des Zuschnitts ab.'),
        fv('Reste sind immer die günstigere Wahl.', 'Reste sparen Material, können aber Arbeitszeit kosten oder Holzfehler enthalten. Die Entscheidung wägt Material, Zeit und Qualität ab.'),
    ],
    ('Für ein Regal werden 3,2 m² Fertigfläche benötigt. Zugeschnitten werden 4,0 m² Brettware. Berechnen Sie den Verschnitt in Prozent und nennen Sie zwei Möglichkeiten, ihn zu verringern.',
     '(4,0 m² minus 3,2 m²) geteilt durch 4,0 m² = 20 Prozent. Möglichkeiten: Teile anders anordnen, Bretter mit passender Breite wählen, Reste für kleine Teile nutzen. Gute Antworten beziehen den Verschnitt auf die eingesetzte Menge.'),
    [gk(10, 'gefoerdert', 'Die Lernenden planen ihren Zuschnitt selbstständig.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Materialersparnis, Arbeitszeit und Qualität gegeneinander ab. Überprüfbar über den Variantenvergleich.')],
)

# ---------------------------------------------------------------- LF 2

HOLZART = idee(
    'Holzarten für eine Gartenbank nach Dauerhaftigkeit, Herkunft und Kosten bewerten',
    'Ein Kunde wünscht eine Gartenbank. Die Klasse vergleicht die im Plan genannten Holzarten (Lärche, Douglasie, Eiche, Teakholz, Bangkirai) mit Thermoholz nach natürlicher Dauerhaftigkeit, Herkunft, Transportweg, Beschaffung und Preis. Sie erstellt eine Bewertungsmatrix und formuliert eine begründete Empfehlung für das Kundengespräch.',
    '4 UE', [1], [12, 15], ['Holzartenwahl unter ökologischen und ökonomischen Gesichtspunkten'],
    'Welche Holzart würde die Klasse dem Kunden für seine Gartenbank empfehlen, und wie begründet sie das?',
    [
        'Die Lernenden ordnen Holzarten den Dauerhaftigkeitsklassen und Gebrauchsklassen zu.',
        'Die Lernenden vergleichen heimische, importierte und modifizierte Hölzer nach ökologischen und ökonomischen Kriterien.',
        'Die Lernenden formulieren eine Empfehlung für den Kunden und benennen offene Fragen zur Herkunft.',
    ],
    [
        'Ich kann für eine Gartenbank die passende Gebrauchsklasse bestimmen.',
        'Ich kann zwei Holzarten nach Dauerhaftigkeit, Herkunft und Preis vergleichen.',
        'Ich kann einem Kunden meine Empfehlung in wenigen Sätzen begründen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft zeigt Muster der Holzarten und zwei Angebote für eine Gartenbank (eines aus Bangkirai, eines aus Lärche, Beispielpreise). Frage: Welche Bank würden Sie kaufen, und was möchten Sie vorher noch wissen?'),
        ph('Erarbeitung', 60, 'Gruppenarbeit', 'Jede Gruppe erarbeitet mit Tabellenbuch und Merkblättern ein bis zwei Holzarten: natürliche Dauerhaftigkeit, Eignung für die Gebrauchsklasse, Herkunftsregion, Transportweg, Verfügbarkeit im Holzhandel, Preis je Kubikmeter (Beispielwerte, die die Lehrkraft prüft). Die Gruppe mit Thermoholz klärt zusätzlich, wie die Modifizierung die Eigenschaften verändert.'),
        ph('Bewertungsmatrix', 40, 'Plenum', 'Die Gruppen tragen ihre Ergebnisse in eine gemeinsame Matrix ein. Die Klasse legt Gewichte für die Kriterien fest und diskutiert, wie sich Herkunftsnachweise (zum Beispiel Zertifikate für nachhaltige Waldwirtschaft) und die Rechtslage zu Holz aus illegalem Einschlag auf die Beschaffung auswirken.'),
        ph('Kundengespräch', 45, 'Partnerarbeit', 'Die Paare formulieren eine Empfehlung für den Kunden und üben das Gespräch im Rollenspiel. Die beobachtende Person achtet darauf, ob Dauerhaftigkeit, Herkunft und Preis verständlich erklärt werden.'),
        ph('Sicherung', 20, 'Plenum', 'Die Klasse hält fest, welche Holzarten sich für den Außenbereich eignen und welche Angaben beim Einkauf zu prüfen sind.'),
    ],
    ('Bewertungsmatrix', 'Hat die Klasse für jede Holzart die Herkunft und nicht nur die Dauerhaftigkeit bewertet?', 'Fehlt die Herkunft, am Beispiel eines Tropenholzes klären, welche Informationen der Holzhandel liefern muss und woran sich nachhaltige Waldwirtschaft erkennen lässt.'),
    'Bewertungsmatrix mit Gewichtung, begründete Empfehlung und Prüfliste für den Holzeinkauf.',
    ('Ausbildungsbetrieb (freiwillig)', 'Wer möchte, fragt im Praktikumsbetrieb nach, welche Hölzer für Außenprodukte eingesetzt werden und welche Herkunftsnachweise vorliegen, und berichtet der Klasse.'),
    (['Holzmuster', 'Tabellenbuch'],
     ['Zwei Beispielangebote', 'Merkblätter zu Dauerhaftigkeit und Gebrauchsklassen', 'Preisangaben als Beispielwerte (aktuell prüfen)', 'Informationen zu Zertifizierung und zur aktuellen Rechtslage beim Holzhandel']),
    [
        fv('Tropenholz ist immer die schlechtere Wahl.', 'Entscheidend sind Herkunft und Bewirtschaftung. Tropenholz aus nachweislich nachhaltiger Waldwirtschaft kann vertretbar sein, Holz ohne Herkunftsnachweis nicht. Heimische Hölzer haben meist kürzere Transportwege.'),
        fv('Je dauerhafter das Holz, desto nachhaltiger das Produkt.', 'Dauerhaftigkeit verlängert die Nutzungsdauer, ersetzt aber nicht die Frage nach Herkunft und Transport. Ein guter konstruktiver Holzschutz kann auch weniger dauerhafte Hölzer geeignet machen (siehe Idee zum konstruktiven Holzschutz).'),
    ],
    ('Ein Kunde möchte eine Gartenbank, die ohne Anstrich mindestens 15 Jahre hält. Vergleichen Sie Lärche und Bangkirai nach drei Kriterien und geben Sie eine begründete Empfehlung.',
     'Kriterien zum Beispiel Dauerhaftigkeit (Bangkirai höher, Lärche mittel), Herkunft und Transportweg (Lärche heimisch, Bangkirai aus Südostasien), Preis und Herkunftsnachweis. Empfehlung offen, muss aber Dauerhaftigkeit und Herkunft verbinden, etwa Lärche mit konstruktivem Holzschutz oder Bangkirai nur mit Nachweis nachhaltiger Waldwirtschaft.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Dauerhaftigkeit, Herkunft und Kosten ab. Überprüfbar über Matrix und Aufgabe.'),
     gk(1, 'gefoerdert', 'Die Lernenden beziehen die Herkunftsregionen der Hölzer in ihre Entscheidung ein.')],
)

HOLZSCHUTZ = idee(
    'Konstruktiven Holzschutz an einem Außenprodukt planen',
    'Die Klasse untersucht an Fotos und Musterstücken, wo Holz im Außenbereich feucht wird und Schäden entstehen (Hirnholz, waagerechte Flächen, Bodenkontakt, Fugen). Sie überarbeitet den Entwurf eines Pflanzkastens oder einer Bank so, dass Wasser schnell abläuft und das Holz trocknen kann, und vergleicht die Lösung mit chemischem Holzschutz.',
    '3 UE', [1], [12, 15], ['Konstruktiver Holzschutz und ökologische Aspekte'],
    'Wie konstruiert die Klasse ein Außenprodukt so, dass es lange hält, ohne dass chemischer Holzschutz nötig wird?',
    [
        'Die Lernenden erklären Quellen, Schwinden und Ausgleichsfeuchte als Ursache für Schäden im Außenbereich.',
        'Die Lernenden wenden Regeln des konstruktiven Holzschutzes auf einen Entwurf an.',
        'Die Lernenden vergleichen konstruktiven und chemischen Holzschutz nach Wirkung, Umwelt und Gesundheit.',
    ],
    [
        'Ich kann drei Stellen benennen, an denen Holz im Außenbereich besonders gefährdet ist.',
        'Ich kann einen Entwurf mit mindestens drei Maßnahmen des konstruktiven Holzschutzes verbessern.',
        'Ich kann erklären, warum konstruktiver Holzschutz Vorrang hat.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Fotos verwitterter Holzprodukte aus der Umgebung der Schule (Bank, Zaun, Hochbeet). Frage: Wo hat das Holz zuerst Schaden genommen, und warum gerade dort?'),
        ph('Erarbeitung', 40, 'Gruppenarbeit', 'Die Gruppen untersuchen Musterstücke (Hirnholz, Brett mit stehendem Wasser, Brett mit Gefälle) und erarbeiten mit dem Fachbuch die Regeln des konstruktiven Holzschutzes: Wasser ableiten, Hirnholz abdecken, Abstand zum Boden, Fugen zum Trocknen, Kontaktflächen klein halten.'),
        ph('Überarbeitung', 45, 'Partnerarbeit', 'Die Paare erhalten den Entwurf eines Pflanzkastens mit typischen Fehlern und überarbeiten ihn in einer Skizze. Jede Änderung wird mit der Regel begründet, die sie umsetzt.'),
        ph('Vergleich', 20, 'Plenum', 'Die Klasse stellt konstruktiven und chemischen Holzschutz gegenüber: Wirkdauer, Pflegeaufwand, Belastung für Umwelt und Gesundheit, Entsorgung des Holzes am Ende der Nutzung.'),
        ph('Sicherung', 15, 'Einzelarbeit', 'Alle notieren die Regeln als Prüfliste für die eigene Fertigung im Lernfeld.'),
    ],
    ('Überarbeitung', 'Begründen die Paare jede Änderung mit einer Regel?', 'Werden nur Maße geändert, an einem Musterstück zeigen, wohin das Wasser läuft, und die Regel gemeinsam formulieren.'),
    'Überarbeiteter Entwurf mit begründeten Maßnahmen und Prüfliste konstruktiver Holzschutz.',
    None,
    (['Musterstücke aus der Werkstatt', 'Fachbuch'],
     ['Fotos verwitterter Holzprodukte', 'Entwurf eines Pflanzkastens mit typischen Fehlern', 'Informationen zu chemischen Holzschutzmitteln (aktuelle Regelungen prüfen)']),
    [
        fv('Ein guter Anstrich ersetzt die Konstruktion.', 'Anstriche altern und reißen. Dringt Wasser ein und kann nicht abtrocknen, entsteht der Schaden darunter. Die Konstruktion entscheidet, ob Holz wieder trocknen kann.'),
        fv('Chemischer Holzschutz ist im Außenbereich immer nötig.', 'Bei geeigneter Holzart und gutem konstruktivem Holzschutz kann er oft entfallen. Chemischer Holzschutz kommt erst in Frage, wenn konstruktive Maßnahmen nicht ausreichen.'),
    ],
    ('Ein Hochbeet aus Douglasie steht direkt auf der Erde, die Oberkanten der Bretter sind waagerecht und offen. Nennen Sie drei Verbesserungen und begründen Sie sie.',
     'Abstand zum Boden (Füße, Unterlage), Abdeckung der Oberkanten mit Gefälle, Innenseite gegen Erdkontakt schützen (zum Beispiel Folie mit Abstand), Fugen zur Belüftung. Gute Antworten nennen jeweils den Wasserweg.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden denken die Nutzungsdauer des Produkts bei der Konstruktion voraus. Überprüfbar über die überarbeitete Skizze.'),
     gk(4, 'gefoerdert', 'Die Lernenden wägen Risiken chemischer Holzschutzmittel ab.')],
)

SAEGE = idee(
    'Betriebsanweisung für die Formatkreissäge erarbeiten',
    'Bevor die Klasse zum ersten Mal an der Formatkreissäge arbeitet, erarbeitet sie aus Betriebsanleitung und berufsgenossenschaftlichen Informationen eine Betriebsanweisung in eigenen Worten. Sie vergleicht ihr Ergebnis mit der Betriebsanweisung der Werkstatt und übt die Abläufe beim Werkzeugwechsel ohne laufende Maschine.',
    '3 UE', [1], [3, 8], ['Sicherer Umgang mit Holzbearbeitungsmaschinen'],
    'Was muss jede Person in der Klasse wissen, bevor sie an der Formatkreissäge arbeitet?',
    [
        'Die Lernenden entnehmen der Betriebsanleitung Gefährdungen und Schutzeinrichtungen der Formatkreissäge.',
        'Die Lernenden gliedern die Informationen nach dem Aufbau einer Betriebsanweisung.',
        'Die Lernenden beschreiben das Vorgehen bei Werkzeugwechsel, Störung und Unfall.',
    ],
    [
        'Ich kann die Schutzeinrichtungen der Formatkreissäge benennen und ihre Aufgabe erklären.',
        'Ich kann die Abschnitte einer Betriebsanweisung nennen.',
        'Ich kann beschreiben, wie ich vor einem Werkzeugwechsel vorgehe.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft zeigt die Formatkreissäge im Stillstand und benennt die Schutzeinrichtungen nicht. Frage: Welche Teile dieser Maschine schützen Sie, und wovor?'),
        ph('Erarbeitung', 45, 'Gruppenarbeit', 'Die Gruppen bearbeiten je einen Abschnitt der Betriebsanweisung (Anwendungsbereich, Gefahren für Mensch und Umwelt, Schutzmaßnahmen und Verhaltensregeln, Verhalten bei Störungen, Verhalten bei Unfällen, Instandhaltung) mit Betriebsanleitung und Informationen der Berufsgenossenschaft.'),
        ph('Zusammenführung', 30, 'Plenum', 'Die Abschnitte werden zu einer Betriebsanweisung zusammengefügt und mit der Betriebsanweisung der Werkstatt verglichen. Abweichungen werden besprochen und mit der Lehrkraft geklärt.'),
        ph('Übung', 35, 'Gruppenarbeit', 'An der vom Netz getrennten Maschine üben die Gruppen unter Aufsicht die Schritte vor einem Werkzeugwechsel und das Einstellen von Spaltkeil und Schutzhaube. Eine Person liest die Schritte vor, eine führt aus, eine beobachtet.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle unterschreiben, dass sie die Betriebsanweisung kennen, und notieren eine offene Frage für die erste Maschinenunterweisung.'),
    ],
    ('Übung', 'Ist die Maschine vor jedem Handgriff sicher vom Netz getrennt?', 'Wenn nicht, die Übung unterbrechen und gemeinsam klären, warum ein ausgeschalteter Schalter nicht genügt.'),
    'Betriebsanweisung der Klasse für die Formatkreissäge und geübte Abläufe beim Werkzeugwechsel.',
    None,
    (['Formatkreissäge der Werkstatt', 'Betriebsanleitung des Herstellers', 'Betriebsanweisung der Werkstatt'],
     ['Vorlage Betriebsanweisung', 'Informationen der Berufsgenossenschaft zur Formatkreissäge (aktuellen Stand prüfen)']),
    [
        fv('Die Schutzhaube behindert nur und kann bei schmalen Teilen entfallen.', 'Gerade bei schmalen Teilen ist die Gefahr des Rückschlags und des Kontakts mit dem Sägeblatt groß. Dafür gibt es Schiebestock und passende Einstellungen der Haube.'),
        fv('Erfahrene Fachkräfte brauchen keine Betriebsanweisung.', 'Die Betriebsanweisung gilt für alle. Viele Unfälle an Holzbearbeitungsmaschinen geschehen bei erfahrenen Personen, die eine Schutzeinrichtung weglassen.'),
    ],
    ('Beim Längsschnitt an der Formatkreissäge wird ein schmales Werkstück zurückgeschleudert. Nennen Sie zwei mögliche Ursachen und zwei Schutzmaßnahmen.',
     'Ursachen zum Beispiel fehlender oder falsch eingestellter Spaltkeil, Klemmen des Werkstücks zwischen Sägeblatt und Anschlag, stumpfes Sägeblatt. Schutzmaßnahmen: Spaltkeil richtig einstellen, Schiebestock verwenden, Parallelanschlag passend einstellen, seitlich vom Werkstück stehen.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen die Gefahren einer Maschine und leiten Verhaltensregeln ab. Überprüfbar über Betriebsanweisung und Aufgabe.'),
     gk(5, 'gefoerdert', 'Die Gruppen erarbeiten die Betriebsanweisung arbeitsteilig.')],
)

# ---------------------------------------------------------------- LF 3

TREPPE = idee(
    'Treppenmaße nach Nutzungssicherheit prüfen',
    'Die Klasse misst Treppen im Schulgebäude und zu Hause, berechnet Steigungsverhältnis und Schrittmaß und vergleicht die Werte mit der Norm und der Schrittmaßregel. Sie erörtert, für welche Personen (Kinder, ältere Menschen, Menschen mit Gehhilfe) eine Treppe sicher und bequem begehbar ist, und plant ihre eigene Treppe danach.',
    '3 UE', [1], [3, 11], ['Sicher begehbare Treppe nach Norm'],
    'Wie plant die Klasse eine Treppe, die auch für Kinder und ältere Menschen sicher begehbar ist?',
    [
        'Die Lernenden ermitteln Steigung, Auftritt und Schrittmaß an vorhandenen Treppen.',
        'Die Lernenden vergleichen die Werte mit der Norm und der Schrittmaßregel.',
        'Die Lernenden leiten Anforderungen an eine sicher begehbare Treppe ab und wenden sie auf die eigene Planung an.',
    ],
    [
        'Ich kann das Steigungsverhältnis einer Treppe messen und berechnen.',
        'Ich kann mit der Schrittmaßregel prüfen, ob eine Treppe bequem begehbar ist.',
        'Ich kann zwei Merkmale nennen, die eine Treppe für ältere Menschen sicherer machen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Frage: Auf welcher Treppe sind Sie schon einmal gestolpert, und woran lag es? Die Antworten werden gesammelt (zu hohe Stufen, ungleiche Stufen, fehlender Handlauf, schlechtes Licht).'),
        ph('Messung', 40, 'Gruppenarbeit', 'Die Gruppen messen zwei bis drei Treppen im Schulgebäude (Steigung, Auftritt, Laufbreite, Handlauf) und berechnen Steigungsverhältnis und Schrittmaß. Sie notieren, ob alle Stufen gleich sind.'),
        ph('Auswertung', 35, 'Gruppenarbeit', 'Die Gruppen vergleichen ihre Werte mit den Anforderungen der Norm und der Schrittmaßregel. Sie erörtern, welche Werte für Kinder, ältere Menschen oder Menschen mit Gehhilfe ungünstig sind, und welche Rolle Handlauf und Beleuchtung spielen.'),
        ph('Anwendung', 35, 'Partnerarbeit', 'Die Paare berechnen für die Geschosshöhe ihrer Übungstreppe die Stufenzahl und das Steigungsverhältnis in zwei Varianten und wählen die Variante, die sich sicherer begehen lässt.'),
        ph('Sicherung', 15, 'Plenum', 'Die Klasse hält eine kurze Prüfliste für sicher begehbare Treppen fest.'),
    ],
    ('Auswertung', 'Haben die Gruppen Abweichungen zwischen einzelnen Stufen festgestellt?', 'Wenn alle nur Mittelwerte berechnet haben, klären, warum schon eine abweichende Stufe zum Stolpern führen kann.'),
    'Messprotokoll mit Bewertung, berechnete Treppenvarianten und Prüfliste für sicher begehbare Treppen.',
    ('Schule (Hausverwaltung)', 'Fallen bei der Messung im Schulgebäude Mängel auf (fehlender Handlauf, beschädigte Stufenkante), gibt die Klasse eine kurze Mitteilung an die Hausverwaltung. Ergebnis offen.'),
    (['Treppen im Schulgebäude', 'Zollstock oder Maßband'],
     ['Messprotokoll', 'Auszug aus der Treppennorm (aktuellen Stand prüfen)', 'Geschosshöhe der Übungstreppe']),
    [
        fv('Eine steile Treppe ist nur unbequem, aber nicht gefährlich.', 'Hohe Stufen mit kurzem Auftritt erhöhen die Sturzgefahr, vor allem beim Abwärtsgehen. Stürze auf Treppen gehören zu den häufigen Unfällen im Haushalt.'),
        fv('Wenn die Treppe in die Öffnung passt, stimmt sie auch.', 'Passen heißt noch nicht sicher begehbar. Steigungsverhältnis und Gleichmäßigkeit der Stufen entscheiden über die Nutzungssicherheit.'),
    ],
    ('Eine Treppe hat eine Steigung von 20 cm und einen Auftritt von 22 cm. Prüfen Sie sie mit der Schrittmaßregel (2 s + a = 59 bis 65 cm) und beurteilen Sie sie für ältere Menschen.',
     '2 · 20 cm + 22 cm = 62 cm, die Schrittmaßregel ist erfüllt. Die Steigung ist aber hoch und der Auftritt kurz, für ältere Menschen ist die Treppe ungünstig. Gute Antworten erkennen, dass die Regel allein nicht genügt, und nennen flachere Steigung, längeren Auftritt und beidseitigen Handlauf.'),
    [gk(11, 'gefoerdert', 'Die Lernenden versetzen sich in Menschen, für die Treppen ein Hindernis sein können.'),
     gk(4, 'ueberpruefbar', 'Die Lernenden schätzen Sturzrisiken anhand von Messwerten ein. Überprüfbar über Messprotokoll und Aufgabe.')],
)

# ---------------------------------------------------------------- LF 4

PLATTEN = idee(
    'Platteneinteilung einer Trockenbauwand mit Zuschnittliste planen',
    'Für eine Trennwand mit Türöffnung plant die Klasse die Einteilung der Gipsplatten so, dass möglichst wenig Verschnitt entsteht und die Fugen den Regeln entsprechen. Sie vergleicht zwei Einteilungen, berechnet Plattenbedarf und Verschnitt und überträgt die bessere Lösung in eine Zuschnittliste.',
    '3 UE', [1], [12], ['Ressourcenverbrauch durch gründliche Arbeitsvorbereitung reduzieren'],
    'Wie teilt die Klasse die Platten einer Wand ein, damit möglichst wenig Material im Container landet?',
    [
        'Die Lernenden planen die Platteneinteilung einer Wand unter Beachtung der Fugenregeln.',
        'Die Lernenden berechnen Plattenbedarf und Verschnitt für zwei Varianten.',
        'Die Lernenden erstellen eine Zuschnittliste und begründen die Wahl der Variante.',
    ],
    [
        'Ich kann eine Platteneinteilung zeichnen, die die Fugenregeln einhält.',
        'Ich kann den Verschnitt einer Variante berechnen.',
        'Ich kann erklären, wie Reststücke sinnvoll eingeplant werden.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Foto eines Containers mit Gipsplattenresten von einer Baustelle. Frage: Wie viel davon hätte man vermeiden können, und was kostet es?'),
        ph('Regeln', 20, 'Plenum', 'Die Lehrkraft erläutert mit Herstellerunterlagen die Regeln für die Platteneinteilung (Fugenversatz, keine Fugen in Verlängerung der Türkanten, Mindestbreiten von Reststücken).'),
        ph('Planung', 50, 'Partnerarbeit', 'Die Paare zeichnen auf Rasterpapier zwei Einteilungen für die vorgegebene Wand: eine mit Beginn an der linken Wandecke und eine, die vom Türsturz ausgeht. Sie berechnen Plattenbedarf, Verschnitt in Prozent und Anzahl der Schnitte.'),
        ph('Vergleich', 25, 'Plenum', 'Zwei Paare stellen ihre Varianten vor. Die Klasse wählt die bessere Lösung nach Verschnitt, Fugenbild und Arbeitsaufwand.'),
        ph('Sicherung', 30, 'Einzelarbeit', 'Alle übertragen die gewählte Einteilung in eine Zuschnittliste und markieren Reststücke, die an anderer Stelle der Wand eingesetzt werden.'),
    ],
    ('Planung', 'Halten beide Varianten die Fugenregeln ein?', 'Liegen Fugen in Verlängerung der Türkanten, an der Zeichnung zeigen, wo Risse entstehen, und eine Variante gemeinsam korrigieren.'),
    'Zwei Platteneinteilungen mit Verschnittberechnung und Zuschnittliste der gewählten Variante.',
    None,
    (['Herstellerunterlagen zum Trockenbau', 'Rasterpapier'],
     ['Grundriss und Ansicht einer Trennwand mit Türöffnung', 'Plattenformate und Beispielpreise (aktuell prüfen)', 'Vorlage Zuschnittliste']),
    [
        fv('Weniger Verschnitt heißt immer weniger Arbeit.', 'Eine Einteilung mit wenig Verschnitt kann mehr Schnitte und mehr Fugen bedeuten. Die Planung wägt Material, Arbeitszeit und Qualität ab.'),
        fv('Reststücke kann man überall einsetzen.', 'Zu schmale Reststücke und Fugen an ungünstigen Stellen führen zu Rissen. Reststücke werden nur nach den Regeln des Herstellers eingeplant.'),
    ],
    ('Eine Wand ist 4,10 m lang und 2,60 m hoch, die Platten messen 1,25 m mal 2,60 m. Berechnen Sie die Anzahl der Platten für eine Seite ohne Öffnung und den Verschnitt in Prozent, wenn das Reststück nicht weiterverwendet wird.',
     '4,10 m geteilt durch 1,25 m = 3,28, also 4 Platten. Eingesetzte Fläche 4 · 1,25 m · 2,60 m = 13,0 m², benötigte Fläche 4,10 m · 2,60 m = 10,66 m², Verschnitt (13,0 minus 10,66) geteilt durch 13,0 = rund 18 Prozent. Gute Antworten schlagen vor, das Reststück auf der zweiten Wandseite zu verwenden.'),
    [gk(10, 'gefoerdert', 'Die Lernenden planen die Einteilung selbstständig.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Verschnitt, Arbeitszeit und Fugenbild ab. Überprüfbar über den Variantenvergleich.')],
)

BAUPRODUKTE = idee(
    'Unterkonstruktion und Dämmstoff einer Trennwand nach Umweltkriterien vergleichen',
    'Für eine Trennwand mit Anforderungen an den Schallschutz vergleicht die Klasse Unterkonstruktionen aus Metallprofilen und aus Holz sowie Dämmstoffe aus Mineralwolle und aus Holzfasern. Kriterien sind die bauphysikalische Eignung, Herstellung und Rohstoff, Verarbeitung (Staub, Schutzmaßnahmen) und die Trennbarkeit bei einem späteren Rückbau.',
    '3 UE', [], [12], ['Auswahl von Bauprodukten und Dämmstoffen'],
    'Welche Bauprodukte würde die Klasse für eine Trennwand wählen, wenn neben der Funktion auch Umwelt und Gesundheit zählen?',
    [
        'Die Lernenden vergleichen Unterkonstruktionen und Dämmstoffe nach bauphysikalischen Anforderungen.',
        'Die Lernenden entnehmen Herstellerunterlagen und Sicherheitsdatenblättern Angaben zu Rohstoff, Verarbeitung und Entsorgung.',
        'Die Lernenden begründen eine Auswahl und benennen Zielkonflikte.',
    ],
    [
        'Ich kann zwei Dämmstoffe nach Schallschutz und Brandverhalten vergleichen.',
        'Ich kann eine Angabe zu Verarbeitung oder Entsorgung in einer Herstellerunterlage finden.',
        'Ich kann einen Zielkonflikt bei der Auswahl beschreiben.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Muster von Metallprofil, Holzlatte, Mineralwolle und Holzfaserdämmung liegen aus. Frage: Woraus bestehen diese Produkte, und was geschieht mit ihnen, wenn die Wand in 30 Jahren abgerissen wird?'),
        ph('Erarbeitung', 50, 'Gruppenarbeit', 'Die Gruppen erarbeiten je ein Bauprodukt mit Herstellerunterlagen, technischen Merkblättern und Sicherheitsdatenblatt: Eignung für die Anforderung (Schallschutz, Brandverhalten, Feuchte), Rohstoff und Herstellung, Schutzmaßnahmen bei der Verarbeitung, Hinweise zu Rückbau und Entsorgung.'),
        ph('Vergleich', 35, 'Plenum', 'Die Ergebnisse werden in einer Tabelle zusammengeführt. Die Klasse diskutiert Zielkonflikte (zum Beispiel Brandschutz und nachwachsender Rohstoff, Preis und Verarbeitung) und wo die Anforderung keine Wahl lässt.'),
        ph('Entscheidung', 20, 'Partnerarbeit', 'Die Paare wählen für die Übungswand eine Kombination und begründen sie in drei Sätzen.'),
        ph('Sicherung', 15, 'Plenum', 'Die Klasse hält fest, welche Angaben vor der Auswahl eines Bauprodukts zu prüfen sind.'),
    ],
    ('Vergleich', 'Wird die Eignung für die Anforderung vor den Umweltkriterien geprüft?', 'Wird ein Produkt nur wegen des Rohstoffs gewählt, klären, dass zuerst die Anforderungen (Schallschutz, Brandschutz) erfüllt sein müssen und die Umweltkriterien unter den geeigneten Produkten entscheiden.'),
    'Vergleichstabelle der Bauprodukte und begründete Auswahl für die Übungswand.',
    None,
    (['Muster der Bauprodukte', 'Herstellerunterlagen'],
     ['Technische Merkblätter und Sicherheitsdatenblätter', 'Anforderungen an die Übungswand (Schallschutz, Brandschutz)']),
    [
        fv('Natürliche Dämmstoffe sind immer besser.', 'Sie haben Vorteile beim Rohstoff, müssen aber dieselben Anforderungen erfüllen. Je nach Einsatz sind Brandschutz, Feuchte oder Preis entscheidend.'),
        fv('Was in der Wand verschwindet, spielt für die Umwelt keine Rolle.', 'Bauprodukte werden beim Rückbau wieder zu Abfall. Ob sie sich trennen und verwerten lassen, entscheidet sich schon bei der Planung.'),
    ],
    ('Für eine Trennwand in einem Wohnhaus stehen Mineralwolle und Holzfaserdämmung zur Wahl, beide erfüllen den Schallschutz. Nennen Sie je einen Vorteil und einen Nachteil und geben Sie eine begründete Empfehlung.',
     'Zum Beispiel Mineralwolle: nicht brennbar, meist günstiger; Nachteil Faserstaub bei der Verarbeitung, Entsorgung als eigener Abfall. Holzfaser: nachwachsender Rohstoff; Nachteil höherer Preis, Brandverhalten beachten. Empfehlung offen, muss die Anforderungen voranstellen.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden benennen Zielkonflikte bei der Auswahl von Bauprodukten. Überprüfbar über Tabelle und Aufgabe.'),
     gk(2, 'gefoerdert', 'Die Lernenden denken den späteren Rückbau der Wand mit.')],
)

RESTSTOFFE = idee(
    'Reststoffe beim Trockenbau trennen und Entsorgungswege festlegen',
    'Nach dem Bau der Übungswand sortiert die Klasse die angefallenen Reststoffe (Gipsplattenreste, Metallprofile, Holzreste, Dämmstoffreste, Verpackungen, Spachtelreste). Sie ordnet jeder Fraktion einen Entsorgungs- oder Verwertungsweg zu, klärt, warum Gips getrennt gesammelt wird, und schreibt eine Anleitung für die Schulwerkstatt.',
    '2 UE', [], [12], ['Reststoffe trennen und umweltschonend entsorgen'],
    'Wie trennt die Klasse ihre Reststoffe so, dass möglichst viel verwertet werden kann?',
    [
        'Die Lernenden unterscheiden die Reststoffe einer Trockenbauarbeit nach Material.',
        'Die Lernenden ordnen den Fraktionen Verwertungs- und Entsorgungswege zu.',
        'Die Lernenden begründen, warum gipshaltige Abfälle getrennt gesammelt werden.',
    ],
    [
        'Ich kann die Reststoffe meiner Arbeit richtig sortieren.',
        'Ich kann für drei Fraktionen den Verwertungsweg nennen.',
        'Ich kann erklären, warum Gips nicht in den Bauschutt gehört.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Reststoffe der Übungswand liegen gemischt auf einer Plane. Frage: Was davon ist Abfall, und was ist Rohstoff?'),
        ph('Sortieren', 25, 'Gruppenarbeit', 'Die Gruppen sortieren die Reststoffe in Fraktionen und schätzen die Mengen. Sie notieren, welche Stücke sich noch verwenden lassen (zum Beispiel größere Plattenreste, Profilstücke).'),
        ph('Entsorgungswege', 30, 'Gruppenarbeit', 'Mit einem Informationsblatt (Abfallarten auf Baustellen, Hinweise des Herstellers, Angebot des örtlichen Entsorgers) ordnen die Gruppen jeder Fraktion einen Weg zu. Sie klären, warum Gips getrennt gesammelt wird und was mit Dämmstoffresten zu tun ist.'),
        ph('Anleitung', 25, 'Plenum', 'Die Klasse erstellt eine kurze, bebilderte Anleitung zur Trennung der Reststoffe für die Schulwerkstatt.'),
    ],
    ('Entsorgungswege', 'Haben die Gruppen gipshaltige Reste getrennt von mineralischem Bauschutt eingeordnet?', 'Wenn nicht, klären, dass Gips im Bauschutt dessen Verwertung erschwert und Gipsplattenreste eigens recycelt werden können.'),
    'Sortierte Reststoffe, Zuordnung der Entsorgungswege und Anleitung für die Schulwerkstatt.',
    ('Schule (Werkstattleitung)', 'Die Anleitung wird der Werkstattleitung übergeben. Die Klasse schlägt vor, ob ein eigener Sammelbehälter für Gipsreste sinnvoll ist. Ergebnis offen.'),
    (['Reststoffe der Übungswand', 'Plane, Behälter'],
     ['Informationsblatt zu Abfallarten auf Baustellen und zur Getrenntsammlung (aktuelle Rechtslage und Angebot des örtlichen Entsorgers prüfen)', 'Herstellerhinweise zu Rücknahme und Recycling']),
    [
        fv('Trockenbaureste sind alle Bauschutt.', 'Gips, Metall, Holz, Dämmstoffe und Verpackungen sind unterschiedliche Abfallarten mit eigenen Verwertungswegen. Gemischt sind sie schwer zu verwerten und meist teurer in der Entsorgung.'),
    ],
    ('Nach dem Bau einer Trennwand fallen Gipsplattenreste, Metallprofile, Mineralwollereste und Folienverpackungen an. Ordnen Sie jeder Fraktion einen Entsorgungs- oder Verwertungsweg zu.',
     'Gipsplattenreste getrennt sammeln und dem Gipsrecycling zuführen, Metallprofile zum Schrott, Mineralwollereste staubdicht verpackt als eigener Abfall nach Vorgabe des Entsorgers, Folien zu den Verpackungsabfällen. Gute Antworten prüfen zuerst, ob größere Reste weiterverwendet werden können.'),
    [gk(10, 'gefoerdert', 'Die Klasse setzt die Trennung an der eigenen Baustelle um.'),
     gk(7, 'gefoerdert', 'Die Anleitung soll auch andere Klassen zur Trennung bewegen.')],
)

# ---------------------------------------------------------------- LF 5

WERKSTOFFE = idee(
    'Werkstoffwahl für ein Produkt aus Holz, Glas und Kunststoff nach ökologischen und wirtschaftlichen Kriterien',
    'Für einen Kundenauftrag (zum Beispiel eine Vitrine oder ein Wandschränkchen mit Glasfront) vergleicht die Klasse Massivholz, Holzwerkstoffe, Glas und Kunststoffe nicht nur nach Formstabilität, Ästhetik und Kosten, sondern auch nach Rohstoff, Emissionen und der Frage, ob sich die Werkstoffe am Ende der Nutzung wieder trennen lassen. Sie entscheidet sich für eine Werkstoffkombination und für Verbindungen, die eine Trennung ermöglichen.',
    '4 UE', [1, 2], [12], ['Produktentwurf nach ökologischen, wirtschaftlichen und fertigungstechnischen Kriterien'],
    'Wie entwirft die Klasse ein Produkt, das dem Kunden gefällt, bezahlbar ist und sich am Ende wieder in seine Werkstoffe zerlegen lässt?',
    [
        'Die Lernenden vergleichen Werkstoffe nach Verwendbarkeit, Kosten und ökologischen Kriterien.',
        'Die Lernenden unterscheiden lösbare und unlösbare Verbindungen im Hinblick auf die spätere Trennung.',
        'Die Lernenden begründen eine Werkstoffkombination für einen Kundenauftrag.',
    ],
    [
        'Ich kann zwei Holzwerkstoffe nach Formstabilität, Kosten und Emissionen vergleichen.',
        'Ich kann erklären, welche Verbindung ein späteres Trennen erleichtert.',
        'Ich kann meine Werkstoffwahl mit ökologischen und wirtschaftlichen Gründen belegen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Ein ausgedientes Möbelstück mit Glas, Kunststoffkanten und verleimten Holzwerkstoffen steht im Raum. Frage: Wie bekäme man die Werkstoffe wieder auseinander, und lohnt sich das?'),
        ph('Werkstoffvergleich', 55, 'Gruppenarbeit', 'Jede Gruppe erarbeitet mit technischen Merkblättern einen Werkstoff (Massivholz, Spanplatte, Mehrschichtplatte, Glas, Acrylglas): Verwendbarkeit (Formstabilität, Festigkeit, Oberfläche), Preis (Beispielwerte), Rohstoff, Emissionsklasse oder Hinweise zu Emissionen, Möglichkeiten der Verwertung.'),
        ph('Verbindungen', 35, 'Plenum', 'Die Klasse ordnet die im Plan genannten Verbindungen (Vollholzverbindungen, Verbindungen für Holzwerkstoffe, Glas und Kunststoff mit Holz, Klebstoffe) danach, ob sie sich lösen lassen. Sie bespricht, wann eine Klebung nötig ist und wann eine Schraub-, Klemm- oder Steckverbindung genügt.'),
        ph('Entwurf', 50, 'Partnerarbeit', 'Die Paare legen für den Kundenauftrag Werkstoffe und Verbindungen fest und begründen ihre Wahl in einer Tabelle mit fertigungstechnischen, wirtschaftlichen und ökologischen Kriterien.'),
        ph('Sicherung', 25, 'Plenum', 'Zwei Paare stellen ihren Entwurf vor. Die Klasse prüft, ob alle drei Kriterienarten berücksichtigt sind, und gibt Optimierungsvorschläge.'),
    ],
    ('Entwurf', 'Begründen die Paare ihre Wahl auch mit ökologischen Kriterien und nicht nur mit dem Preis?', 'Fehlen ökologische Gründe, die Tabelle aus dem Werkstoffvergleich erneut heranziehen und eine Spalte für Rohstoff und Trennbarkeit ergänzen lassen.'),
    'Werkstoffvergleich, Zuordnung der Verbindungen und begründeter Entwurf mit Werkstoff- und Verbindungsliste.',
    None,
    (['Muster der Werkstoffe', 'Technische Merkblätter'],
     ['Ausgedientes Möbelstück zum Zerlegen', 'Kundenauftrag mit Anforderungen', 'Preise und Emissionsangaben als Beispielwerte (aktuell prüfen)']),
    [
        fv('Massivholz ist immer ökologischer als Holzwerkstoffe.', 'Holzwerkstoffe nutzen auch Holzsortimente, die für Massivholz nicht geeignet sind, und sind formstabil. Entscheidend sind auch Bindemittel, Emissionen und Verwertbarkeit.'),
        fv('Was hält, muss verklebt sein.', 'Viele Verbindungen halten auch lösbar dauerhaft. Lösbare Verbindungen erleichtern Reparatur, Umbau und das Trennen der Werkstoffe.'),
    ],
    ('Ein Wandschränkchen soll eine Glastür erhalten. Vergleichen Sie eine eingeklebte Glasscheibe mit einer in eine Nut eingelegten und mit Glashalteleisten gesicherten Scheibe nach Fertigung, Kosten und Trennbarkeit.',
     'Eingeklebt: schnelle Fertigung, Scheibe beim Bruch schwer zu tauschen, Werkstoffe kaum zu trennen. Eingelegt mit Leisten: etwas mehr Aufwand, Scheibe austauschbar, Holz und Glas lassen sich trennen. Gute Antworten verbinden Reparierbarkeit und Trennbarkeit.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen fertigungstechnische, wirtschaftliche und ökologische Kriterien ab. Überprüfbar über die Begründungstabelle.'),
     gk(2, 'gefoerdert', 'Die Lernenden denken das Ende der Nutzung bei der Werkstoffwahl mit.')],
)

STAUB = idee(
    'Schutz vor Holzstaub und Klebstoffdämpfen in der Werkstatt',
    'Die Klasse untersucht, welche Gesundheitsgefahren beim Bearbeiten von Holz, Holzwerkstoffen und Kunststoffen und beim Verkleben entstehen. Sie beschäftigt sich vor allem mit Hartholzstaub (zum Beispiel Eiche und Buche), prüft die Absaugung in der Werkstatt und leitet Schutzmaßnahmen nach der Rangfolge ab.',
    '3 UE', [2], [3, 8], ['Unfallverhütung und Gesundheitsschutz im Umgang mit den Werkstoffen'],
    'Wie schützt die Klasse sich und andere bei der Bearbeitung unterschiedlicher Werkstoffe vor Staub und Dämpfen?',
    [
        'Die Lernenden nennen Gesundheitsgefahren durch Holzstaub, Kunststoffspäne und Klebstoffe.',
        'Die Lernenden entnehmen Sicherheitsdatenblättern und Betriebsanweisungen Schutzmaßnahmen.',
        'Die Lernenden prüfen die Absaugung an einer Maschine und leiten Schutzmaßnahmen nach der Rangfolge ab.',
    ],
    [
        'Ich kann erklären, warum Hartholzstaub besonders gefährlich ist.',
        'Ich kann in einem Sicherheitsdatenblatt die Schutzmaßnahmen finden.',
        'Ich kann Schutzmaßnahmen nach der Rangfolge ordnen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft schaltet eine Schleifmaschine ohne Absaugung kurz ein, ein Lichtstrahl macht den Staub in der Luft sichtbar. Frage: Wo bleibt dieser Staub?'),
        ph('Erarbeitung', 45, 'Gruppenarbeit', 'Die Gruppen bearbeiten je ein Thema mit Informationsblättern: Holzstaub und Hartholzstaub, Stäube von Holzwerkstoffen und Kunststoffen, Klebstoffe und Lösemittel (mit Sicherheitsdatenblatt). Sie notieren Gefahren, Grenz- oder Richtwerte als Beispielwerte und Schutzmaßnahmen.'),
        ph('Prüfung', 35, 'Gruppenarbeit', 'An einer Maschine der Werkstatt prüfen die Gruppen mit der Lehrkraft die Absaugung: Ist sie angeschlossen und eingeschaltet, sind Schläuche dicht, wird der Staub an der Entstehungsstelle erfasst? Sie halten Mängel fest.'),
        ph('Zusammenführung', 25, 'Plenum', 'Die Klasse ordnet alle Maßnahmen nach der Rangfolge (Ersatzstoff oder anderes Verfahren, Absaugung, organisatorische Regeln wie Reinigen ohne Druckluft, persönliche Schutzausrüstung) und ergänzt die Werkstattregeln.'),
        ph('Sicherung', 15, 'Einzelarbeit', 'Alle notieren für ihr eigenes Werkstück, welche Werkstoffe sie bearbeiten und welche Schutzmaßnahmen sie anwenden.'),
    ],
    ('Prüfung', 'Wird der Staub an der Entstehungsstelle erfasst oder nur später aufgekehrt?', 'Wird vor allem gekehrt oder abgeblasen, klären, dass dabei Feinstaub aufgewirbelt wird, und Absaugen und Reinigen mit Industriesauger vergleichen.'),
    'Übersicht der Gefahren und Schutzmaßnahmen, Prüfprotokoll der Absaugung und ergänzte Werkstattregeln.',
    ('Schule (Werkstattleitung)', 'Festgestellte Mängel an der Absaugung meldet die Klasse mit dem Prüfprotokoll der Werkstattleitung.'),
    (['Maschinen mit Absaugung', 'Sicherheitsdatenblätter der verwendeten Klebstoffe'],
     ['Informationsblätter zu Holzstaub und Klebstoffen (aktuellen Stand der Technischen Regeln für Gefahrstoffe und der Informationen der Berufsgenossenschaft prüfen)', 'Prüfprotokoll Absaugung', 'Taschenlampe für den Einstieg']),
    [
        fv('Holz ist ein Naturstoff, sein Staub ist harmlos.', 'Holzstaub kann die Atemwege reizen und Allergien auslösen. Staub von Eiche und Buche gilt als krebserzeugend. Deshalb gelten strenge Regeln für Absaugung und Reinigung.'),
        fv('Eine Staubmaske genügt.', 'Persönliche Schutzausrüstung steht am Ende der Rangfolge. Zuerst wird der Staub an der Entstehungsstelle abgesaugt, damit er gar nicht erst in die Raumluft gelangt.'),
    ],
    ('Ein Mitschüler schleift ein Werkstück aus Eiche und bläst danach den Staub mit Druckluft von der Werkbank. Nennen Sie zwei Fehler und die richtigen Maßnahmen.',
     'Schleifen ohne wirksame Absaugung: Schleifmaschine mit Absaugung verwenden. Abblasen mit Druckluft wirbelt den Staub auf: Reinigen mit geeignetem Sauger. Gute Antworten nennen, dass Eichenstaub als krebserzeugend gilt.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden schätzen Gesundheitsgefahren ein und leiten Schutzmaßnahmen ab. Überprüfbar über Prüfprotokoll und Aufgabe.'),
     gk(5, 'gefoerdert', 'Die Klasse sorgt gemeinsam für saubere Luft in der Werkstatt.')],
)

PFLEGE = idee(
    'Pflegeanleitung für eine lange Nutzungsdauer verfassen',
    'Zum fertigen Werkstück schreibt die Klasse eine Pflegeanleitung für den Kunden. Sie klärt, welche Oberfläche das Produkt hat, wie es gereinigt und nachbehandelt wird, wie kleine Schäden zu beheben sind und welche Teile sich ersetzen lassen. Ziel ist eine Anleitung, die die Nutzungsdauer verlängert und verständlich ist.',
    '2 UE', [], [12], ['Pflegeanleitung für das Produkt'],
    'Was muss der Kunde wissen, damit das Produkt der Klasse viele Jahre gut aussieht und funktioniert?',
    [
        'Die Lernenden entnehmen technischen Merkblättern Hinweise zu Reinigung und Pflege der Oberflächen.',
        'Die Lernenden formulieren eine kundengerechte Pflegeanleitung mit Hinweisen zu Reparatur und Ersatzteilen.',
        'Die Lernenden erklären die Anleitung in einem Fachgespräch.',
    ],
    [
        'Ich kann für mein Produkt passende Pflegehinweise aus einem Merkblatt entnehmen.',
        'Ich kann eine Anleitung schreiben, die ein Kunde ohne Fachwissen versteht.',
        'Ich kann erklären, wie Pflege die Nutzungsdauer verlängert.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Zwei Fotos desselben Möbelstücks nach zehn Jahren, einmal gepflegt, einmal vernachlässigt. Frage: Was hat den Unterschied gemacht?'),
        ph('Recherche', 25, 'Partnerarbeit', 'Die Paare klären mit den technischen Merkblättern der verwendeten Oberflächenmittel und Beschläge, wie das Produkt gereinigt und nachbehandelt wird und welche Teile verschleißen.'),
        ph('Schreiben', 35, 'Einzelarbeit', 'Alle verfassen eine Pflegeanleitung mit den Abschnitten Reinigung, Pflege, kleine Schäden selbst beheben, Ersatzteile und Reparatur. Fachbegriffe werden erklärt, Bilder oder Skizzen sind erwünscht.'),
        ph('Fachgespräch', 20, 'Partnerarbeit', 'Die Partner prüfen gegenseitig, ob die Anleitung ohne Fachwissen verständlich ist, und spielen kurz die Übergabe an einen Kunden.'),
    ],
    ('Schreiben', 'Enthält die Anleitung Hinweise, die über das Reinigen hinausgehen?', 'Wenn nur Reinigung beschrieben ist, gemeinsam überlegen, was in fünf Jahren an dem Produkt kaputt gehen könnte und wie man es dann repariert.'),
    'Pflegeanleitung zum eigenen Werkstück, im Fachgespräch erprobt.',
    ('Empfänger des Werkstücks', 'Die Pflegeanleitung wird dem Werkstück beigelegt, wenn es an Familie, Kunden oder eine Einrichtung übergeben wird.'),
    (['Fertige Werkstücke', 'Technische Merkblätter der Oberflächenmittel und Beschläge'],
     ['Fotos gepflegter und vernachlässigter Möbel', 'Gliederung der Pflegeanleitung']),
    [
        fv('Eine Pflegeanleitung ist nur ein Zettel, den niemand liest.', 'Kurze, bebilderte Anleitungen werden genutzt, wenn ein Problem auftritt. Sie vermeiden Schäden durch falsche Reinigungsmittel und unnötigen Ersatz.'),
    ],
    ('Ein Kunde reinigt seinen geölten Esstisch mit einem scharfen Allzweckreiniger. Beschreiben Sie die Folgen und formulieren Sie zwei Sätze für die Pflegeanleitung.',
     'Der Reiniger kann das Öl aus der Oberfläche lösen, das Holz wird fleckig und nimmt Feuchtigkeit auf. Pflegehinweise: nur nebelfeucht mit mildem Mittel reinigen, je nach Beanspruchung nachölen. Gute Antworten formulieren verständlich und ohne Fachjargon.'),
    [gk(10, 'gefoerdert', 'Die Lernenden verfassen die Anleitung selbstständig.'),
     gk(2, 'gefoerdert', 'Die Lernenden denken die Nutzung des Produkts über Jahre voraus.')],
)

# ---------------------------------------------------------------- LF 6

LANGLEBIG = idee(
    'Anforderungsliste für ein langlebiges und reparierbares Möbel',
    'Die Klasse erarbeitet für einen Einrichtungsgegenstand (zum Beispiel ein Regal oder einen Hocker für den Klassenraum) eine Anforderungsliste. Neben Funktion und Form nimmt sie Kriterien für Langlebigkeit, Reparierbarkeit und Zerlegbarkeit auf und prüft damit die Entwürfe der Teams.',
    '3 UE', [5], [12], ['Anforderungsliste für Einrichtungsgegenstände'],
    'Welche Anforderungen nimmt die Klasse in ihre Liste auf, damit ihr Möbel viele Jahre genutzt und bei Bedarf repariert werden kann?',
    [
        'Die Lernenden erstellen eine Anforderungsliste mit Festforderungen und Wünschen.',
        'Die Lernenden formulieren prüfbare Kriterien für Langlebigkeit, Reparierbarkeit und Zerlegbarkeit.',
        'Die Lernenden prüfen Entwürfe mit der Anforderungsliste und leiten Verbesserungen ab.',
    ],
    [
        'Ich kann Festforderungen und Wünsche unterscheiden.',
        'Ich kann zwei prüfbare Kriterien für Reparierbarkeit formulieren.',
        'Ich kann einen Entwurf mit der Anforderungsliste bewerten.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Ein beschädigtes Möbelstück aus der Schule (wackeliger Stuhl, ausgerissene Schraube) wird betrachtet. Frage: Lässt es sich reparieren, und was hätte bei der Konstruktion anders sein müssen?'),
        ph('Anforderungen', 40, 'Gruppenarbeit', 'Die Gruppen sammeln Anforderungen an den Einrichtungsgegenstand: Funktion, Maße, Belastung, Gestaltung, Kosten. Danach ergänzen sie Kriterien für eine lange Nutzung (austauschbare Verschleißteile, lösbare Verbindungen, robuste Oberflächen, Nachkaufbarkeit von Beschlägen) und formulieren sie prüfbar.'),
        ph('Liste', 25, 'Plenum', 'Die Klasse führt die Ergebnisse zu einer Anforderungsliste zusammen und unterscheidet Festforderungen und Wünsche. Sie einigt sich, welche Kriterien für die Langlebigkeit Festforderung sind.'),
        ph('Prüfung', 35, 'Gruppenarbeit', 'Die Teams prüfen ihre Entwurfsskizzen mit der Liste, markieren nicht erfüllte Punkte und überarbeiten den Entwurf.'),
        ph('Sicherung', 20, 'Plenum', 'Die Teams stellen je eine Änderung vor, die ihr Möbel langlebiger oder reparierbarer macht.'),
    ],
    ('Liste', 'Sind die Kriterien für Langlebigkeit prüfbar formuliert?', 'Steht dort nur „soll lange halten“, gemeinsam umformulieren, zum Beispiel „Beschläge sind ohne Zerstörung austauschbar“.'),
    'Anforderungsliste mit prüfbaren Kriterien für Langlebigkeit und überarbeitete Entwürfe.',
    ('Schule (Klassenraum oder Einrichtung)', 'Wird das Möbel für den Klassenraum oder eine Einrichtung gebaut, übergibt die Klasse es mit Pflege- und Reparaturhinweisen. Wo es sich anbietet, nimmt sie die künftigen Nutzerinnen und Nutzer in die Anforderungsliste auf.'),
    (['Beschädigtes Möbelstück', 'Entwurfsskizzen der Teams'],
     ['Vorlage Anforderungsliste mit Festforderungen und Wünschen']),
    [
        fv('Langlebig heißt massiv und schwer.', 'Langlebigkeit entsteht auch durch austauschbare Verschleißteile, lösbare Verbindungen und eine passende Oberfläche. Ein leichtes Möbel kann lange halten, wenn es reparierbar ist.'),
    ],
    ('Formulieren Sie für einen Hocker drei prüfbare Anforderungen, die eine Reparatur erleichtern, und ordnen Sie sie als Festforderung oder Wunsch ein.',
     'Zum Beispiel: Beine sind verschraubt und einzeln austauschbar (Festforderung), Sitzfläche lässt sich ohne Werkzeugwechsel abnehmen (Wunsch), Oberfläche lässt sich örtlich ausbessern (Wunsch). Gute Antworten sind prüfbar formuliert.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden denken Nutzung und Reparatur des Möbels voraus. Überprüfbar über die Anforderungsliste.'),
     gk(6, 'gefoerdert', 'Die Klasse entscheidet gemeinsam über die Festforderungen.')],
)

CNC = idee(
    'Materialausnutzung bei der CNC-Fertigung durch Verschachtelung',
    'Die Teams fertigen Einzelteile ihrer Einrichtungsgegenstände auf der CNC-Maschine. Die Klasse vergleicht eine Anordnung der Teile Platte für Platte mit einer verschachtelten Anordnung mehrerer Teams auf gemeinsamen Platten, berechnet die Materialausnutzung und erörtert Bearbeitungszeit und Energiebedarf.',
    '3 UE', [5], [9, 12], ['Rationeller Maschineneinsatz mit CNC'],
    'Wie ordnet die Klasse die Teile auf den Platten an, damit möglichst wenig Material und Maschinenzeit verbraucht wird?',
    [
        'Die Lernenden ordnen Einzelteile auf Plattenformaten an und berechnen die Materialausnutzung.',
        'Die Lernenden vergleichen eine Anordnung je Team mit einer gemeinsamen verschachtelten Anordnung.',
        'Die Lernenden erörtern Bearbeitungszeit, Werkzeugwege und Energiebedarf als weitere Kriterien.',
    ],
    [
        'Ich kann die Materialausnutzung einer Plattenbelegung berechnen.',
        'Ich kann erklären, warum eine gemeinsame Belegung Material spart.',
        'Ich kann einen Nachteil der Verschachtelung nennen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft zeigt eine CNC-bearbeitete Platte, aus der wenige Teile herausgefräst wurden. Frage: Was geschieht mit dem Rest, und wie hätte man das vermeiden können?'),
        ph('Belegung je Team', 35, 'Gruppenarbeit', 'Die Teams ordnen ihre Teile auf einem Plattenformat an (in der CAD- oder CAM-Software oder auf Papier) und berechnen die Materialausnutzung in Prozent.'),
        ph('Gemeinsame Belegung', 40, 'Plenum', 'Die Klasse legt die Teile aller Teams, die aus demselben Werkstoff bestehen, gemeinsam auf möglichst wenigen Platten an. Wo die Software eine automatische Verschachtelung bietet, wird sie mit der Anordnung von Hand verglichen.'),
        ph('Bewertung', 25, 'Gruppenarbeit', 'Die Gruppen vergleichen beide Belegungen nach Materialausnutzung, Anzahl der Platten, Bearbeitungszeit und Werkzeugwegen. Sie halten fest, was gegen eine gemeinsame Belegung sprechen kann (Faserrichtung, Dekor, Termine der Teams).'),
        ph('Sicherung', 20, 'Plenum', 'Die Klasse entscheidet, welche Belegung für die Fertigung verwendet wird, und notiert die Materialausnutzung im Projektdokument.'),
    ],
    ('Gemeinsame Belegung', 'Berücksichtigt die Klasse Faserrichtung oder Dekor beim Verschachteln?', 'Wenn nicht, an einem Teil mit Maserung zeigen, dass ein Drehen um 90 Grad das Aussehen verändert, und die Belegung anpassen.'),
    'Zwei Plattenbelegungen mit berechneter Materialausnutzung und begründete Entscheidung für die Fertigung.',
    None,
    (['CNC-Maschine mit CAD- oder CAM-Software', 'Fertigungsunterlagen der Teams'],
     ['Plattenformate und Beispielpreise (aktuell prüfen)', 'Vorlage zur Berechnung der Materialausnutzung']),
    [
        fv('Die Software findet immer die beste Lösung.', 'Automatische Verschachtelung optimiert meist die Fläche. Faserrichtung, Dekor, Spannmöglichkeiten und Reihenfolge der Fertigung muss die Fachkraft prüfen.'),
        fv('CNC ist so genau, dass Planung keine Rolle mehr spielt.', 'Die Maschine fertigt genau, was programmiert ist. Wie viel Material und Zeit verbraucht wird, entscheidet die Planung.'),
    ],
    ('Auf einer Platte von 2,80 m mal 2,07 m werden Teile mit zusammen 4,2 m² angeordnet. Berechnen Sie die Materialausnutzung und nennen Sie zwei Möglichkeiten, sie zu erhöhen.',
     'Plattenfläche 2,80 m · 2,07 m = 5,80 m², Ausnutzung 4,2 m² geteilt durch 5,80 m² = rund 72 Prozent. Möglichkeiten: Teile anderer Aufträge gleichen Werkstoffs mit anordnen, Teile drehen, wo Faserrichtung oder Dekor es zulassen, Reststücke für kleine Teile einplanen.'),
    [gk(5, 'gefoerdert', 'Die Teams stimmen ihre Fertigung für eine gemeinsame Belegung ab.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Materialausnutzung gegen Gestaltung und Organisation ab. Überprüfbar über die Bewertung der Belegungen.')],
)

UNTERWEISUNG = idee(
    'Kurzunterweisung an einer Maschine für Mitschülerinnen und Mitschüler',
    'In der Projektfertigung übernehmen Teams die Verantwortung für einzelne Maschinen. Jedes Team bereitet eine Kurzunterweisung vor (Gefährdungen, Schutzeinrichtungen, sichere Arbeitsweise, Verhalten bei Störungen) und führt sie mit anderen Teams durch. Die Unterweisungen werden als Karten an den Maschinen hinterlegt.',
    '3 UE', [2, 5], [3, 8], ['Unfallverhütungsvorschriften in der Projektfertigung'],
    'Wie sorgt die Klasse dafür, dass in der Projektfertigung alle an jeder Maschine sicher arbeiten?',
    [
        'Die Lernenden wählen aus Betriebsanweisung und Betriebsanleitung die wesentlichen Inhalte für eine Kurzunterweisung aus.',
        'Die Lernenden führen eine Unterweisung durch und prüfen, ob sie verstanden wurde.',
        'Die Lernenden geben und erhalten Rückmeldung zur Verständlichkeit.',
    ],
    [
        'Ich kann die wichtigsten Gefährdungen einer Maschine in wenigen Sätzen erklären.',
        'Ich kann prüfen, ob meine Unterweisung verstanden wurde.',
        'Ich kann eine Rückmeldung zu einer Unterweisung geben.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Frage: Woran erkennen Sie, ob jemand eine Unterweisung wirklich verstanden hat? Die Klasse sammelt Merkmale (kann es vormachen, kann Fragen beantworten, weiß, was bei Störung zu tun ist).'),
        ph('Vorbereitung', 40, 'Gruppenarbeit', 'Jedes Team übernimmt eine Maschine (zum Beispiel Formatkreissäge, Dübelfräse, Bandsäge, CNC-Maschine) und bereitet mit Betriebsanweisung und Betriebsanleitung eine Unterweisung von höchstens zehn Minuten vor. Dazu gehören eine Karte für die Maschine und zwei Kontrollfragen.'),
        ph('Durchführung', 50, 'Gruppenarbeit', 'Die Teams unterweisen in wechselnden Runden je ein anderes Team an der Maschine (ohne Bearbeitung von Werkstücken oder unter Aufsicht der Lehrkraft). Die Unterwiesenen beantworten die Kontrollfragen und machen die sichere Arbeitsweise vor.'),
        ph('Rückmeldung', 20, 'Plenum', 'Die Teams geben sich Rückmeldung zu Verständlichkeit und Vollständigkeit. Die Lehrkraft ergänzt, was fehlt.'),
        ph('Sicherung', 15, 'Gruppenarbeit', 'Die Teams überarbeiten ihre Karte und hängen sie an der Maschine aus.'),
    ],
    ('Durchführung', 'Können die Unterwiesenen das Verhalten bei einer Störung beschreiben?', 'Wenn nicht, das Team bitten, diesen Teil noch einmal am Not-Halt und an der Trennung vom Netz zu zeigen.'),
    'Kurzunterweisungen und Unterweisungskarten an den Maschinen der Werkstatt.',
    ('Schule (nachfolgende Klassen)', 'Die Karten bleiben an den Maschinen und werden der Werkstattleitung zur Nutzung durch andere Klassen angeboten. Die formale Unterweisung durch die Lehrkraft ersetzen sie nicht.'),
    (['Maschinen der Werkstatt', 'Betriebsanweisungen und Betriebsanleitungen'],
     ['Vorlage Unterweisungskarte', 'Rundenplan für die Durchführung']),
    [
        fv('Eine Unterweisung ist erledigt, wenn alles gesagt wurde.', 'Eine Unterweisung ist erst wirksam, wenn die Unterwiesenen die sichere Arbeitsweise verstanden haben und anwenden. Deshalb gehören Kontrollfragen und Vormachen dazu.'),
    ],
    ('Sie sollen eine neue Mitschülerin an der Bandsäge unterweisen. Nennen Sie vier Inhalte Ihrer Unterweisung und eine Kontrollfrage.',
     'Inhalte zum Beispiel: Gefährdungen (Schnitt, Bandriss), Einstellung der oberen Bandführung knapp über dem Werkstück, Zuführen mit Schiebeholz, Verhalten bei Bandriss oder Störung (Not-Halt, nicht in die auslaufende Maschine greifen). Kontrollfrage zum Beispiel: Wie hoch stellen Sie die Bandführung ein, und warum?'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden wählen die wesentlichen Gefährdungen einer Maschine aus und vermitteln sie. Überprüfbar über Unterweisungskarte und Kontrollfragen.'),
     gk(7, 'gefoerdert', 'Die Lernenden übernehmen Verantwortung für die Sicherheit anderer.')],
)

# ---------------------------------------------------------------- Lernfelder


def lf(nr, titel, fach, stunden, fpl, seite, kompetenz, bezuege, ideen):
    return {'nr': nr, 'titel': titel, 'jgst': '10', 'fach': fach, 'stunden': stunden, 'fpl': fpl,
            'fundstelle': f'LPR S. {seite}', 'kompetenz': kompetenz, 'bezuege': bezuege, 'ideen': ideen, 'hinweis': ''}


S = lambda seite, wo: f'LPR S. {seite}, {wo}'

LF = [
    lf(1, 'Einfache Produkte aus Holz herstellen', 'ghp', 282, 180, '17 f.',
       'Anforderungen an einfache Produkte aus Holz ermitteln, Lösungen skizzieren und zeichnen, auch rechnergestützt Fertigungsunterlagen und Holzlisten erstellen, material- und produktbezogene Berechnungen durchführen, Hölzer auswählen, mit Handwerkzeugen und handgeführten Maschinen fertigen, die Sicherheit am Arbeitsplatz beachten und das Ergebnis nach Qualitätskriterien bewerten.',
       [
           bz('direkt', 'Sicherheit am Arbeitsplatz für sich und andere', 'Die Schülerinnen und Schüler übernehmen Verantwortung für die Sicherheit am Arbeitsplatz (Berufsgenossenschaftliche Vorschriften/Unfallverhütungsvorschriften) für sich und andere', S(18, 'Absatz 4'), [3, 8], zitat=True),
           bz('direkt', 'Ergonomische Einrichtung des Arbeitsplatzes', 'Sie richten ihren Arbeitsplatz nach betrieblichen und ergonomischen Vorgaben (Arbeitshaltung) ein.', S(17, 'Absatz 3'), [3, 8], zitat=True),
           bz('indirekt', 'Materialberechnung und Auswahl der vorhandenen Hölzer', 'Die Schülerinnen und Schüler berechnen Material einschließlich Verschnitt und beurteilen die Verwendbarkeit der vorhandenen Hölzer. Daran lässt sich der sparsame Umgang mit dem Rohstoff Holz anschließen.', S(17, 'Absatz 2 und 3 („Verschnitt“, „Verwendbarkeit der vorhandenen Hölzer“)'), [12, 15]),
       ],
       [GEFAEHRDUNG, HOLZLISTE]),
    lf(2, 'Holzprodukte für den Außenbereich herstellen', 'ghp', 92, 56, '19 f.',
       'Einfache Holzprodukte für den Außenbereich nach Kundenwünschen planen, Beanspruchung beurteilen, Holzarten und Verbindungen nach Dauerhaftigkeit wählen, konstruktiven Holzschutz anwenden, Fertigungsunterlagen erstellen, mit stationären Holzbearbeitungsmaschinen sicher fertigen und den Arbeitsprozess gemeinsam prüfen.',
       [
           bz('explizit', 'Konstruktiver Holzschutz und ökologische Aspekte', 'Die Schülerinnen und Schüler planen und fertigen einfache Holzprodukte für den Außenbereich unter Berücksichtigung des konstruktiven Holzschutzes und ökologischer Aspekte.', S(19, 'Kernkompetenz und Absatz 3 („konstruktiver Holzschutz“)'), [12, 15], zitat=True),
           bz('explizit', 'Holzartenwahl unter ökologischen und ökonomischen Gesichtspunkten', 'beurteilen die Verwendung unter ökologischen und ökonomischen Gesichtspunkten (Nachhaltigkeit)', S(19, 'Absatz 2 (Holzarten Lärche, Douglasie, Eiche, Teakholz und Bangkirai, Thermoholz, Beschaffung der Hölzer)'), [12, 15], zitat=True),
           bz('direkt', 'Sicherer Umgang mit Holzbearbeitungsmaschinen', 'Sie berücksichtigen die Gefahren im Umgang mit den Holzbearbeitungsmaschinen und agieren verantwortungsvoll und zuverlässig (Werkzeugwechsel, Wartung und Instandhaltung, Gefährdung, Schutzmaßnahmen, Betriebsanleitung).', S(19, 'Absatz 4 (Formatkreissäge, Bandsäge)'), [3, 8], zitat=True),
       ],
       [HOLZART, HOLZSCHUTZ, SAEGE]),
    lf(3, 'Einfache Treppen herstellen', 'gia', 68, 44, 21,
       'Bauliche Situation erfassen und Bauaufmaß darstellen, Konstruktionsmaße nach Norm berechnen (Steigungsverhältnis, Schrittmaßregel), Bauart und Holzart wählen, Fertigung und Montage planen, Konstruktionsteile fertigen, die Treppe montieren und den Arbeitsprozess im Team reflektieren.',
       [
           bz('indirekt', 'Sicher begehbare Treppe nach Norm', 'Die Schülerinnen und Schüler berechnen unter Berücksichtigung der grundlegenden Norm die Konstruktionsmaße (Steigungsverhältnis, Schrittmaßregel). Daran lässt sich die Nutzungssicherheit von Treppen für Kinder, ältere Menschen und Menschen mit Gehhilfe anschließen.', S(21, 'Absatz 2'), [3, 11]),
       ],
       [TREPPE]),
    lf(4, 'Einfache Trockenbaukonstruktionen herstellen', 'gia', 68, 44, 22,
       'Anforderungen an Trockenbaukonstruktionen festlegen, Bauprodukte und Systeme nach konstruktiven, bauphysikalischen und gestalterischen Anforderungen beurteilen, Anschlüsse planen, den Ressourcenverbrauch durch Arbeitsvorbereitung verringern, beplanken und verspachteln, Reststoffe trennen und das Ergebnis nach Qualitätsstufen beurteilen.',
       [
           bz('explizit', 'Ressourcenverbrauch durch gründliche Arbeitsvorbereitung reduzieren', 'Die Schülerinnen und Schüler reduzieren den Ressourcenverbrauch durch eine gründliche Arbeitsvorbereitung (Zuschnittliste, Platteneinteilung).', S(22, 'Absatz 2'), [12], zitat=True),
           bz('explizit', 'Reststoffe trennen und umweltschonend entsorgen', 'Sie trennen Reststoffe und prüfen die Voraussetzungen für eine umweltschonende Entsorgung.', S(22, 'Absatz 4'), [12], zitat=True),
           bz('indirekt', 'Auswahl von Bauprodukten und Dämmstoffen', 'Sie beurteilen, mit welchen Bauprodukten (Metallprofile, Holzquerschnitte, Gipsplatten, Dämmstoffe) und Systemen die Anforderungen erfüllt werden können. Hier lassen sich Rohstoff, Verarbeitung und Rückbau der Bauprodukte als weitere Kriterien einbeziehen.', S(22, 'Absatz 2'), [12]),
       ],
       [PLATTEN, BAUPRODUKTE, RESTSTOFFE]),
    lf(5, 'Produkte aus unterschiedlichen Werkstoffen herstellen', 'ht', 238, 130, '30 f.',
       'Kundenaufträge analysieren und Qualitätsmerkmale formulieren, Produktentwürfe nach ökologischen, wirtschaftlichen und fertigungstechnischen Kriterien erarbeiten, Holz, Holzwerkstoffe, Glas und Kunststoffe vergleichen und verbinden, normgerechte Fertigungsunterlagen erstellen, die Werkstoffe materialgerecht und sicher bearbeiten und das Produkt mit Pflegeanleitung präsentieren.',
       [
           bz('explizit', 'Produktentwurf nach ökologischen, wirtschaftlichen und fertigungstechnischen Kriterien', 'Die Schülerinnen und Schüler erarbeiten, unter Berücksichtigung ökologischer, wirtschaftlicher und fertigungstechnischer Kriterien, einen Produktentwurf (Proportionen).', S(30, 'Absatz 2'), [12], zitat=True),
           bz('direkt', 'Unfallverhütung und Gesundheitsschutz im Umgang mit den Werkstoffen', 'Dabei berücksichtigen sie besonders die Unfallverhütungsvorschriften (Sicherheitshinweise, Sicherheitseinrichtungen an Maschinen) und den Gesundheitsschutz im Umgang mit den verschiedenen Werkstoffen.', S(31, 'Absatz 3'), [3, 8], zitat=True),
           bz('indirekt', 'Pflegeanleitung für das Produkt', 'Die Schülerinnen und Schüler erklären den Umgang mit dem Produkt (Pflegeanleitung). Daran lässt sich die Nutzungsdauer von Produkten als Ziel anschließen.', S(31, 'Absatz 4'), [12]),
       ],
       [WERKSTOFFE, STAUB, PFLEGE]),
    lf(6, 'Einfache Einrichtungsgegenstände planen und herstellen', 'ht', 272, 158, 32,
       'Anforderungen an Funktion und Form von Einrichtungsgegenständen in einer Anforderungsliste erfassen, im Team Entwürfe nach Gestaltungsprinzipien entwickeln und präsentieren, Fertigungsunterlagen auch rechnergestützt erstellen, die Fertigung im Projektteam organisieren, Einzelteile mit rationellem Maschineneinsatz (CNC) herstellen, montieren und das Projekt dokumentieren und bewerten.',
       [
           bz('indirekt', 'Anforderungsliste für Einrichtungsgegenstände', 'Die Schülerinnen und Schüler erfassen und strukturieren Anforderungen an die Funktion und die Form der Einrichtungsgegenstände in einer Anforderungsliste. Hier lassen sich Langlebigkeit, Reparierbarkeit und Zerlegbarkeit als Anforderungen aufnehmen.', S(32, 'Absatz 1'), [12]),
           bz('indirekt', 'Rationeller Maschineneinsatz mit CNC', 'Sie stellen die Einzelteile mit einem rationellen Maschineneinsatz (CNC, variable Programmierung) her. Daran lässt sich die Ausnutzung von Material und Maschinenzeit betrachten.', S(32, 'Absatz 3'), [9, 12]),
           bz('direkt', 'Unfallverhütungsvorschriften in der Projektfertigung', 'Sie beachten die Unfallverhütungsvorschriften und führen die Arbeiten umsichtig aus.', S(32, 'Absatz 3'), [3, 8], zitat=True),
       ],
       [LANGLEBIG, CNC, UNTERWEISUNG]),
]

URL_LPR = 'https://www.isb.bayern.de/fileadmin/user_upload/Berufliche_Schulen/Berufsschule/Lehrplan/bs_lp_bgj_bau_holz_26_7.pdf'

BERUF = {
    'id': 'bgj-holztechnik',
    'name': 'Berufsgrundschuljahr Holztechnik (Tischler/-in)',
    'berufsfeld': 'holztechnik',
    'dauer_monate': 36,
    'stand': '2026-12-18',
    'quellen': [
        {'art': 'Lehrplan Bayern', 'titel': 'Lehrpläne für die Berufsschule, Berufsgrundschuljahr Zimmerer und Berufsgrundschuljahr Holztechnik, gemeinsame Beschulung in der Berufsgruppe BGJ Bau-Holz, Jahrgangsstufe 10', 'herausgeber': 'ISB München im Auftrag des StMUK', 'stand': '2026-07', 'gueltig_ab': 'Schuljahr 2026/27 (genehmigt mit Verfügung vom 18.07.2014, zuletzt aktualisiert mit Verfügung vom 20.07.2026)', 'url': URL_LPR, 'kuerzel': 'LPR'},
        {'art': 'Rahmenlehrplan KMK', 'titel': 'Rahmenlehrplan für den Ausbildungsberuf Tischler/Tischlerin (LF 1 bis 4 im 1. Ausbildungsjahr)', 'stand': 'Beschluss vom 13.01.2006. Die LPR nennt einen Rahmenlehrplan für das Berufsgrundschuljahr Holztechnik vom 08.03.2006, der im Downloadbereich der KMK nicht angeboten wird', 'url': 'https://www.kmk.org/service/servicebereich-berufliche-schulen/downloadbereich-rahmenlehrplaene?tx_fedownloads_single%5Baction%5D=forceDownload&tx_fedownloads_single%5Bcontroller%5D=Downloads&tx_fedownloads_single%5Bdownload%5D=12887&type=150', 'kuerzel': 'RLP'},
        {'art': 'Ausbildungsordnung', 'titel': 'Verordnung über die Berufsausbildung zum Tischler/zur Tischlerin (TischlAusbV 2006)', 'stand': 'vom 25.01.2006, BGBl. I S. 245', 'url': 'https://www.gesetze-im-internet.de/tischlausbv_2006/', 'kuerzel': 'AO'},
    ],
    'standardberufsbildposition_nachhaltigkeit': False,
    'jahrgangsstufen': [
        {'id': '10', 'name': 'Jahrgangsstufe 10', 'ausbildungsjahr': 'Berufsgrundschuljahr in Vollzeit (1. Ausbildungsjahr)',
         'hinweis': 'LF 1 bis 4 gelten auch für das Berufsgrundschuljahr Zimmerer und die gemeinsame Beschulung in der Berufsgruppe BGJ Bau-Holz. LF 5 und 6 sind berufsspezifisch und müssen nacheinander unterrichtet werden, ihre Leistungen werden zur Notenbildung den Fächern Gestalten und konstruieren, Arbeit vorbereiten, Fertigen sowie Montieren und Service bieten zugeordnet (LPR S. 11 und 15). Dazu kommen ein vierwöchiges Betriebspraktikum und eine abschließende Projektarbeit (LPR S. 13).'},
    ],
    'faecher': [
        {'id': 'ghp', 'name': 'Grundlagen Holzprodukte'},
        {'id': 'gia', 'name': 'Grundlagen Innenausbau'},
        {'id': 'ht', 'name': 'Gestalten und konstruieren, Arbeit vorbereiten, Fertigen, Montieren und Service bieten'},
    ],
    'stundentafel': {
        'fundstelle': 'LPR S. 9 und 10',
        'vollzeit': {
            'beschreibung': 'Vollzeitunterricht im Berufsgrundschuljahr, Wochenstunden bei 34 Unterrichtswochen. Die Stunden gelten auch bei gemeinsamer Beschulung in der Berufsgruppe BGJ Bau-Holz (LF 1 bis 4 gemeinsam, LF 5 und 6 berufsspezifisch).',
            'spalten': ['10'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [1]},
                {'fach': 'Deutsch', 'werte': [2]},
                {'fach': 'Politik und Gesellschaft', 'werte': [2]},
                {'fach': 'Sport', 'werte': [2]},
                {'fach': 'Grundlagen Holzprodukte', 'werte': [11]},
                {'fach': 'Grundlagen Innenausbau', 'werte': [4]},
                {'fach': 'Gestalten und konstruieren', 'werte': [2]},
                {'fach': 'Arbeit vorbereiten', 'werte': [2]},
                {'fach': 'Fertigen', 'werte': [10]},
                {'fach': 'Montieren und Service bieten', 'werte': [1]},
            ],
        },
    },
    'einleitung': 'Im Berufsgrundschuljahr Holztechnik lernen angehende Tischlerinnen und Tischler (in Bayern Schreinerinnen und Schreiner) ein Jahr lang in Vollzeit an der Berufsschule. Sie wählen Hölzer und Werkstoffe aus, fertigen mit Handwerkzeugen und Maschinen und entscheiden dabei über Rohstoffverbrauch, Herkunft des Holzes, Nutzungsdauer der Produkte und die eigene Gesundheit. Der Plan nennt ökologische Aspekte und Nachhaltigkeit ausdrücklich bei Holzprodukten für den Außenbereich (LF 2), den sparsamen Ressourcenverbrauch und die umweltschonende Entsorgung im Trockenbau (LF 4) und ökologische Kriterien beim Produktentwurf (LF 5). Die Vorbemerkungen machen den Einsatz von Maschinen, Materialien und Energie unter Aspekten der Nachhaltigkeit zum Ziel aller Lernfelder.',
    'uebergreifend': [
        bz('explizit', 'Maschinen, Materialien und Energie unter Aspekten der Nachhaltigkeit', 'der Einsatz von Maschinen, Materialien und Energie unter wirtschaftlichen, umweltverträglichen und sozialen Aspekten der Nachhaltigkeit', 'LPR S. 13, Berufsbezogene Vorbemerkungen (durchgängiges Ziel aller Lernfelder)', [7, 8, 12], zitat=True),
        bz('direkt', 'Arbeitssicherheit und Gesundheitsschutz in allen Lernfeldern', 'Arbeitssicherheit sowie Gesundheits- und Umweltschutz sind durchgängige Ziele aller Lernfelder. Das Berufsgrundschuljahr deckt außerdem die Inhalte des G-TSM an stationären Maschinen und Handmaschinen ab.', 'LPR S. 13 und 15, Berufsbezogene Vorbemerkungen und berufsspezifische Hinweise', [3, 8]),
        bz('explizit', 'Umweltschutz in der Ausbildungsordnung', 'Umweltschutz ist ein Teil des Ausbildungsberufsbildes. Die Auszubildenden tragen zur Vermeidung betriebsbedingter Umweltbelastungen bei, nutzen Möglichkeiten der wirtschaftlichen und umweltschonenden Energie- und Materialverwendung, vermeiden Abfälle und führen Stoffe und Materialien einer umweltschonenden Entsorgung zu.', 'AO § 4 Nr. 4 und Anlage, lfd. Nr. 4', [7, 12]),
        bz('indirekt', 'Projektarbeit mit Freiräumen für eigene Ideen', 'Zum Ende des Berufsgrundschuljahres wird eine umfassende Projektarbeit durchgeführt, die den Schülerinnen und Schülern Freiräume für eigene Ideen und Entscheidungen lässt. Hier kann die Klasse ein Projekt mit Nutzen über den Unterricht hinaus wählen, zum Beispiel Möbel für eine Einrichtung.', 'LPR S. 13 f., Berufsbezogene Vorbemerkungen', [4, 12]),
    ],
    'lernfelder': LF,
}

with open('data/berufe/bgj-holztechnik.json', 'w', encoding='utf8') as h:
    json.dump(BERUF, h, ensure_ascii=False, indent=2)
    h.write('\n')
print('geschrieben: bgj-holztechnik')

# Gemeinsame Grundstufe für den Beruf Tischler/-in (Jgst. 10 = Berufsgrundschuljahr Holztechnik).
# Dieselben Lernfelder, ohne den Bezug aus der Ausbildungsordnung (den führt der Beruf selbst).
VZ = BERUF['stundentafel']['vollzeit']
GRUNDSTUFE = {
    'berufsfeld': 'holztechnik',
    'titel': 'Berufsgrundschuljahr Holztechnik, Jahrgangsstufe 10',
    'stand': BERUF['stand'],
    'hinweis': 'Die Jahrgangsstufe 10 ist das Berufsgrundschuljahr Holztechnik in Vollzeit (Lehrplan BGJ Bau-Holz, Juli 2026, gültig ab 2026/27). Die Lehrplanrichtlinien Tischler/Tischlerin bauen darauf auf (LPR Tischler S. 10). ' + BERUF['jahrgangsstufen'][0]['hinweis'].replace('LPR', 'LP BGJ'),
    'quellen': [dict(BERUF['quellen'][0], kuerzel='LP BGJ')],
    'faecher': BERUF['faecher'],
    'stundentafel': {'beschreibung': VZ['beschreibung'], 'spalten': VZ['spalten'], 'zeilen': VZ['zeilen'], 'fundstelle': 'LP BGJ S. 9 und 10'},
    'uebergreifend': [dict(x, fundstelle=x['fundstelle'].replace('LPR', 'LP BGJ')) for x in BERUF['uebergreifend'] if not x['fundstelle'].startswith('AO')],
    'lernfelder': [dict(lf, fundstelle=lf['fundstelle'].replace('LPR', 'LP BGJ')) for lf in json.loads(json.dumps(LF))],
}
for lf in GRUNDSTUFE['lernfelder']:
    for x in lf.get('bezuege', []):
        x['fundstelle'] = x['fundstelle'].replace('LPR', 'LP BGJ')
with open('data/berufsfelder/holztechnik-jgst10.json', 'w', encoding='utf8') as h:
    json.dump(GRUNDSTUFE, h, ensure_ascii=False, indent=2)
    h.write('\n')
print('geschrieben: berufsfelder/holztechnik-jgst10')
