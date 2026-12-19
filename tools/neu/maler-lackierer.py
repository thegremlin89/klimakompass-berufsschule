#!/usr/bin/env python3
"""Erzeugt die Berufsdateien Maler/-in und Lackierer/-in, eine je Fachrichtung:
data/berufe/maler-lackierer-ausbautechnik.json, -bauten-korrosionsschutz.json, -energieeffizienz.json,
-gestaltung-instandhaltung.json und -kirchenmalerei.json.

Quellen:
- quellen/maler-lackierer_lpr-bayern-2021.txt (Lehrplanrichtlinien Maler/-in und Lackierer/-in, Jgst. 10 bis 12,
  August 2021, gültig ab 2021/22). Kürzel LPR. Seitenangaben sind die gedruckten Seitenzahlen, Absätze zählen
  die Absätze der Zielformulierung einschließlich des ersten (fett gedruckten) Satzes.
- quellen/maler-lackierer_rlp-kmk-2020.txt (KMK-Rahmenlehrplan vom 18.12.2020), verlinkt.
LF 1 bis 8 sind für alle Fachrichtungen gleich, LF 9 bis 11 für AO, BK, EG und GI (LPR S. 19).
LF 12AO, 12BK, 12EG und 12GI tragen hier die Nummer 12, die Lernfelder 9KD bis 12KD die Nummern 9 bis 12.
Aufruf im Hauptordner: python3 tools/neu/maler-lackierer.py
"""
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from hilfen import bz, ph, gk, fv, idee  # noqa: E402

S = lambda seite, wo: f'LPR S. {seite}, {wo}'

# ================================================================ Ideen Jgst. 10

WERKZEUGREINIGUNG = idee(
    'Reinigung von Werkzeugen und Entsorgung von Restmengen organisieren',
    'Die Lernenden reinigen Pinsel, Rollen und Gefäße nach Arbeiten mit wasserverdünnbaren und lösemittelhaltigen Beschichtungsstoffen und vergleichen dabei verschiedene Vorgehensweisen. Sie legen fest, wie Restmengen, Reinigungswasser und leere Gebinde in der Schulwerkstatt erfasst und entsorgt werden, und halten das in einer Arbeitsanweisung fest.',
    '2 UE', [], [6, 12], ['Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft'],
    'Wie richtet die Klasse ihren Arbeitsplatz so ein, dass vom Beschichten nichts ins Abwasser oder in den Restmüll gelangt, was dort nicht hingehört?',
    [
        'Die Lernenden unterscheiden die Reinigung von Werkzeugen bei wasserverdünnbaren und lösemittelhaltigen Stoffen.',
        'Die Lernenden ordnen Restmengen, Reinigungswasser und Gebinde einem Entsorgungsweg zu.',
        'Die Lernenden formulieren eine Arbeitsanweisung für die Werkzeugreinigung in der Schulwerkstatt.',
    ],
    [
        'Ich kann erklären, warum Farbreste nicht in den Ausguss gehören.',
        'Ich kann Werkzeug mit wenig Wasser oder Lösemittel gründlich reinigen.',
        'Ich kann für jede Art von Rest den richtigen Sammelbehälter nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein Glas mit trübem Reinigungswasser vom Vortag. Frage: Wohin damit, und wie hätte weniger davon entstehen können?'),
        ph('Erprobung', 30, 'Gruppenarbeit', 'Die Gruppen reinigen je eine Rolle und einen Pinsel nach zwei Verfahren (zum Beispiel ausstreichen und in mehreren kleinen Wassermengen auswaschen gegen Auswaschen unter fließendem Wasser). Sie messen die verbrauchte Wassermenge und vergleichen das Ergebnis.'),
        ph('Information', 20, 'Partnerarbeit', 'Die Paare lesen auf dem technischen Merkblatt und dem Sicherheitsdatenblatt eines Beschichtungsstoffs die Hinweise zur Reinigung und Entsorgung und markieren, was für die Werkstatt gilt.'),
        ph('Arbeitsanweisung', 25, 'Plenum', 'Die Klasse erstellt gemeinsam eine Arbeitsanweisung: Restmengen im Gebinde lassen und verschließen, Werkzeug ausstreichen, Reinigungswasser sammeln und absetzen lassen, eingetrocknete Reste und leere Gebinde getrennt erfassen.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren drei Regeln, die sie ab der nächsten Stunde anwenden.'),
    ],
    ('Erprobung', 'Messen die Gruppen tatsächlich die Wassermenge, oder schätzen sie nur?', 'Wird nur geschätzt, einen Messbecher ausgeben und den Versuch mit dem zweiten Werkzeug wiederholen lassen.'),
    'Messergebnisse zum Wasserverbrauch und eine Arbeitsanweisung zur Werkzeugreinigung.',
    ('Schule (Werkstattleitung)', 'Die Arbeitsanweisung wird mit der Werkstattleitung abgestimmt und am Waschplatz ausgehängt.'),
    (['Schulwerkstatt mit Waschplatz', 'Pinsel, Rollen, Beschichtungsstoffe'], ['Messbecher', 'technisches Merkblatt und Sicherheitsdatenblatt eines Beschichtungsstoffs (aktuelle Fassung)', 'Sammelbehälter für Reste']),
    [
        fv('Wasserverdünnbare Farbe ist harmlos und darf in den Ausguss.', 'Auch wasserverdünnbare Beschichtungsstoffe enthalten Bindemittel, Pigmente und Zusatzstoffe, die nicht ins Abwasser gehören. Reste werden gesammelt und nach Herstellerangaben entsorgt.'),
        fv('Je mehr Wasser beim Reinigen, desto sauberer das Werkzeug.', 'Mehrere kleine Wassermengen nacheinander reinigen meist genauso gut und erzeugen deutlich weniger belastetes Wasser.'),
    ],
    ('Nach einem Arbeitstag bleiben ein halb voller Eimer Dispersionsfarbe, eingetrocknete Farbreste und ein leerer Lackeimer. Beschreiben Sie, was Sie mit jedem dieser Reste tun.',
     'Halb voller Eimer gut verschließen und weiterverwenden, eingetrocknete Reste und leere, restentleerte Gebinde nach betrieblicher Regelung und Herstellerangabe entsorgen, flüssige Lackreste als gefährlichen Abfall sammeln. Gute Antworten nennen die Weiterverwendung zuerst.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Folgen ihres Arbeitsverhaltens für Abwasser und Abfall. Überprüfbar über die Aufgabe.'),
     gk(6, 'gefoerdert', 'Die Klasse legt eine gemeinsame Regel für die Werkstatt fest.')],
)

GEFAHRSTOFF = idee(
    'Gefahrstoffkennzeichnung und Betriebsanweisung für einen Beschichtungsstoff auswerten',
    'Die Lernenden werten Etikett, Sicherheitsdatenblatt und Betriebsanweisung eines Beschichtungsstoffs aus. Sie leiten daraus Schutzmaßnahmen und die Persönliche Schutzausrüstung für einen Arbeitsauftrag ab und prüfen, ob sich ein Stoff mit geringerem Gefährdungspotential einsetzen ließe.',
    '2 UE', [], [3, 8], ['Gefährdungen am Arbeitsplatz und Persönliche Schutzausrüstung'],
    'Welche Informationen braucht die Klasse, um mit einem Beschichtungsstoff gesund zu arbeiten, und wo findet sie diese?',
    [
        'Die Lernenden deuten Gefahrenpiktogramme sowie H- und P-Sätze auf einem Gebinde.',
        'Die Lernenden leiten aus der Betriebsanweisung Schutzmaßnahmen und Persönliche Schutzausrüstung ab.',
        'Die Lernenden vergleichen zwei Produkte nach ihrem Gefährdungspotential.',
    ],
    [
        'Ich kann die Piktogramme auf einem Gebinde erklären.',
        'Ich kann für einen Auftrag die passende Schutzausrüstung festlegen.',
        'Ich kann begründen, wann ein anderes Produkt die bessere Wahl ist.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft stellt zwei Gebinde nebeneinander (zum Beispiel einen lösemittelhaltigen Lack und einen wasserverdünnbaren Lack). Frage: Woran ist zu erkennen, welcher Stoff gefährlicher ist?'),
        ph('Erarbeitung', 30, 'Partnerarbeit', 'Die Paare werten Etikett und Sicherheitsdatenblatt beider Produkte aus und tragen Piktogramme, wichtige H- und P-Sätze, Schutzausrüstung und Hinweise zur Lüftung in eine Tabelle ein.'),
        ph('Betriebsanweisung', 25, 'Gruppenarbeit', 'Die Gruppen ergänzen für einen konkreten Auftrag (Lackieren einer Tür im Innenraum) eine Betriebsanweisung nach Vorlage: Gefahren, Schutzmaßnahmen, Verhalten im Gefahrfall, Erste Hilfe, Entsorgung.'),
        ph('Vergleich', 15, 'Plenum', 'Die Gruppen stellen vor. Die Klasse diskutiert, ob für den Auftrag ein Produkt mit geringerem Gefährdungspotential möglich ist und was dagegen sprechen könnte (Haltbarkeit, Untergrund, Verarbeitung).'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle tragen die Schutzausrüstung für den Auftrag in ihre Arbeitsplanung ein.'),
    ],
    ('Erarbeitung', 'Finden die Paare im Sicherheitsdatenblatt die Abschnitte zu Schutzausrüstung und Entsorgung?', 'Wenn nicht, gemeinsam das Inhaltsverzeichnis des Sicherheitsdatenblatts durchgehen und die Abschnittsnummern an die Tafel schreiben.'),
    'Vergleichstabelle zweier Produkte und eine ausgefüllte Betriebsanweisung für einen Auftrag.',
    None,
    (['Gebinde verschiedener Beschichtungsstoffe', 'Persönliche Schutzausrüstung der Werkstatt'], ['Sicherheitsdatenblätter (aktuelle Fassung beim Hersteller)', 'Vorlage Betriebsanweisung']),
    [
        fv('Ohne Totenkopf auf dem Etikett ist der Stoff ungefährlich.', 'Auch Stoffe mit anderen Piktogrammen oder nur mit Hinweisen im Sicherheitsdatenblatt können reizen, sensibilisieren oder langfristig schaden.'),
        fv('Eine Staubmaske schützt auch vor Lösemitteldämpfen.', 'Partikelfilter halten keine Dämpfe zurück. Gegen Lösemitteldämpfe sind Gasfilter oder Kombinationsfilter nötig, vorrangig aber gute Lüftung.'),
    ],
    ('Auf einem Gebinde steht ein Ausrufezeichen und der Satz „Kann allergische Hautreaktionen verursachen.“ Nennen Sie zwei Schutzmaßnahmen.',
     'Geeignete Schutzhandschuhe tragen, Hautkontakt vermeiden, Hautschutzplan beachten, verschmutzte Kleidung wechseln. Gute Antworten begründen die Maßnahme mit dem Satz.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden schätzen Gefährdungen ein und leiten Maßnahmen ab.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Gefährdungspotential und Eignung zweier Produkte ab.')],
)

SCHLEIFSTAUB = idee(
    'Staubarme Untergrundvorbereitung planen',
    'Vor dem Schleifen und Spachteln eines Untergrunds planen die Lernenden die Schutzmaßnahmen für sich, die Kundschaft und die Umgebung. Sie vergleichen Schleifen mit und ohne Absaugung, prüfen, ob Altbeschichtungen Schadstoffe enthalten könnten, und legen Schutzausrüstung, Abdeckung und Reinigung fest.',
    '2 UE', [1], [3, 12], ['Maßnahmen zum Arbeits- und Umweltschutz bei der Untergrundvorbereitung'],
    'Wie bereitet die Klasse einen Untergrund so vor, dass der Staub im Sauger landet und nicht in Lunge und Wohnung?',
    [
        'Die Lernenden beschreiben Gefährdungen durch Schleifstaub für Beschäftigte und Bewohner.',
        'Die Lernenden vergleichen Schleifen mit und ohne Absaugung.',
        'Die Lernenden legen Schutzmaßnahmen nach der Rangfolge technisch, organisatorisch, persönlich fest.',
    ],
    [
        'Ich kann erklären, warum feiner Staub gesundheitsschädlich ist.',
        'Ich kann eine Schleifmaschine mit Absaugung richtig einsetzen.',
        'Ich kann begründen, warum ich Altanstriche vor dem Schleifen prüfe.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft schleift kurz eine Probeplatte ohne Absaugung vor einer dunklen Fläche oder zeigt ein Foto davon. Frage: Wohin geht dieser Staub, wenn niemand etwas tut?'),
        ph('Versuch', 30, 'Gruppenarbeit', 'Die Gruppen schleifen gleich große Probeflächen von Hand, mit Maschine ohne und mit Absaugung. Sie beurteilen Staub auf einer Abdeckfolie daneben und notieren Zeitbedarf und Ergebnis.'),
        ph('Information', 20, 'Partnerarbeit', 'Die Paare informieren sich mit Unterlagen der Berufsgenossenschaft über Staubklassen von Saugern und über Altbeschichtungen, die vor dem Schleifen zu prüfen sind (zum Beispiel bleihaltige Anstriche).'),
        ph('Planung', 25, 'Gruppenarbeit', 'Jede Gruppe plant die Untergrundvorbereitung für eine bewohnte Wohnung: Abdeckung, Absaugung, Lüftung, Schutzausrüstung, Reinigung am Ende, Entsorgung des Staubs.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren die Rangfolge der Schutzmaßnahmen mit je einem Beispiel.'),
    ],
    ('Planung', 'Steht die Atemschutzmaske an erster Stelle der Maßnahmen?', 'Dann fragen, wie die Bewohner geschützt werden, die keine Maske tragen.'),
    'Versuchsprotokoll und Plan für eine staubarme Untergrundvorbereitung in einer bewohnten Wohnung.',
    None,
    (['Schleifmaschine mit und ohne Absaugung', 'Probeplatten, Abdeckfolie'], ['Unterlagen der Berufsgenossenschaft zu Staub (aktuelle Fassung prüfen)', 'Planungsvorlage']),
    [
        fv('Was man nicht sieht, schadet nicht.', 'Gerade feinste Staubteilchen sind kaum sichtbar und gelangen tief in die Lunge. Deshalb ist Absaugung an der Quelle wichtig.'),
        fv('Feucht wischen am Ende reicht als Staubschutz.', 'Reinigung am Ende ist nötig, ersetzt aber nicht die Absaugung beim Schleifen. Der Staub ist bis dahin längst eingeatmet oder verteilt.'),
    ],
    ('Eine Tür in einem Altbau soll angeschliffen und neu lackiert werden. Nennen Sie in der richtigen Reihenfolge drei Maßnahmen, bevor Sie schleifen.',
     'Altbeschichtung prüfen (Alter, mögliche Schadstoffe), Raum abdecken und abkleben, Schleifmaschine mit geeigneter Absaugung bereitstellen, Schutzausrüstung festlegen. Gute Antworten beginnen mit der Prüfung.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken für sich und andere und wählen Schutzmaßnahmen.'),
     gk(3, 'gefoerdert', 'Die Lernenden verbinden Arbeitsschutz, Kundenschutz und Entsorgung.')],
)

GEFAEHRLICHEABFAELLE = idee(
    'Entsorgungsweg für gefährliche Abfälle beim Beschichten von Metall festlegen',
    'Für einen Auftrag mit Entrostung und Beschichtung eines Stahlgeländers ermitteln die Lernenden, welche Abfälle entstehen (Rost und Altbeschichtung, Strahlmittel, Reste von Mehrkomponentenstoffen, Lösemittel, verschmutzte Putzlappen). Sie unterscheiden gefährliche und nicht gefährliche Abfälle und planen Transport, Lagerung und Entsorgung.',
    '2 UE', [1], [6, 12], ['Transport, Lagerung und Entsorgung gefährlicher Abfälle'],
    'Was bleibt nach dem Beschichten eines Geländers übrig, und wie gelangt es sicher dorthin, wo es hingehört?',
    [
        'Die Lernenden listen die Abfälle eines Beschichtungsauftrags auf Metall vollständig auf.',
        'Die Lernenden unterscheiden gefährliche von nicht gefährlichen Abfällen mit Hilfe des Sicherheitsdatenblatts.',
        'Die Lernenden planen Transport und Lagerung gefährlicher Abfälle bis zur Entsorgung.',
    ],
    [
        'Ich kann alle Abfälle eines Auftrags nennen.',
        'Ich kann erklären, warum ausgehärtete und flüssige Reste unterschiedlich behandelt werden.',
        'Ich kann beschreiben, wie Lösemittel und Lappen sicher gelagert werden.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt eine Kiste mit typischen Resten eines Auftrags (leere Gebinde, Lappen, Schleifscheiben, angemischter Rest). Frage: Was davon ist gefährlich?'),
        ph('Sortieren', 25, 'Gruppenarbeit', 'Die Gruppen ordnen Abfallkärtchen den Gruppen gefährlich und nicht gefährlich zu und begründen ihre Wahl mit dem Abschnitt Entsorgung im Sicherheitsdatenblatt.'),
        ph('Planung', 30, 'Gruppenarbeit', 'Jede Gruppe plant für den Auftrag: Wie viel Mehrkomponentenmaterial wird angemischt, damit wenig Rest bleibt? Wie werden Lösemittelreste und getränkte Lappen transportiert und gelagert (dicht schließende, nicht brennbare Behälter)? Wer übernimmt die Entsorgung?'),
        ph('Abgleich', 20, 'Plenum', 'Die Klasse vergleicht die Pläne mit der Entsorgungsregelung der Schule oder eines Ausbildungsbetriebs (freiwillig mitgebracht) und ergänzt Lücken.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren den Entsorgungsweg für drei Abfälle.'),
    ],
    ('Sortieren', 'Werden ausgehärtete und flüssige Reste von Mehrkomponentenstoffen unterschieden?', 'Wenn nicht, ein ausgehärtetes und ein flüssiges Muster zeigen und die Hinweise im Sicherheitsdatenblatt vergleichen.'),
    'Abfallliste mit Zuordnung und ein Plan für Transport, Lagerung und Entsorgung.',
    None,
    (['Sicherheitsdatenblätter eines Mehrkomponentenstoffs und eines Verdünners'], ['Abfallkärtchen', 'Kiste mit typischen Resten (gereinigt oder als Foto)', 'Entsorgungsregelung der Schule']),
    [
        fv('Leere Gebinde sind immer normaler Abfall.', 'Nur restentleerte Gebinde können je nach Inhalt und Regelung anders entsorgt werden. Gebinde mit flüssigen Resten gefährlicher Stoffe bleiben gefährlicher Abfall.'),
        fv('Lösemittelgetränkte Lappen kann man im Container sammeln.', 'Getränkte Lappen können sich bei manchen Stoffen selbst entzünden und gehören in dicht schließende, nicht brennbare Behälter.'),
    ],
    ('Sie haben zu viel Zweikomponenten-Beschichtungsstoff angemischt. Was tun Sie, und wie vermeiden Sie das beim nächsten Mal?',
     'Rest nach Herstellerangabe aushärten lassen oder als gefährlichen Abfall entsorgen, je nach Sicherheitsdatenblatt. Künftig Materialbedarf aus Fläche und Ergiebigkeit berechnen und in Teilmengen anmischen.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken von Abfällen für Umwelt und Gesundheit.'),
     gk(2, 'gefoerdert', 'Die Lernenden planen vorausschauend, damit wenig Abfall entsteht.')],
)

KORROSIONSSCHUTZ = idee(
    'Korrosionsschutz und Nutzungsdauer eines Stahlbauteils abschätzen',
    'Die Lernenden untersuchen Korrosionsschäden an einem Stahlbauteil (Geländer, Tor) und ordnen die Umgebungsbedingungen ein. Sie vergleichen zwei Beschichtungssysteme mit unterschiedlicher Schutzdauer und schätzen mit Beispielwerten ab, was die Wahl für Material, Arbeit und Kosten über die Nutzungsdauer bedeutet.',
    '2 UE', [1, 2], [9, 12], ['Korrosion und Korrosionsschutz für eine lange Nutzungsdauer'],
    'Wie lange soll das Geländer halten, und welcher Korrosionsschutz macht das möglich?',
    [
        'Die Lernenden erklären die Entstehung von Korrosion an einem Stahlbauteil.',
        'Die Lernenden ordnen Umgebungsbedingungen und Korrosionsbelastung einander zu.',
        'Die Lernenden vergleichen zwei Beschichtungssysteme über die Nutzungsdauer.',
    ],
    [
        'Ich kann beschreiben, unter welchen Bedingungen Stahl rostet.',
        'Ich kann erklären, warum eine dickere Beschichtung länger schützt.',
        'Ich kann zwei Systeme über mehrere Jahre vergleichen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse betrachtet ein rostiges Bauteil oder Fotos vom Schulgelände. Frage: Warum rostet es gerade an diesen Stellen?'),
        ph('Erkundung', 25, 'Gruppenarbeit', 'Die Gruppen beschreiben Rostgrad, Lage der Schäden (Kanten, Schweißnähte, Wasserablauf) und Umgebung (innen, Land, Stadt, Streusalz) und ordnen die Belastung ein.'),
        ph('Vergleich', 30, 'Partnerarbeit', 'Die Paare vergleichen mit technischen Merkblättern zwei Systeme (einfache Grund- und Deckbeschichtung gegen mehrschichtiges System mit höherer Schichtdicke). Mit Beispielwerten für Material, Arbeitszeit und Erneuerungsintervall berechnen sie die Aufwendungen über 25 Jahre.'),
        ph('Diskussion', 20, 'Plenum', 'Die Klasse diskutiert, wie sich Material, Arbeitszeit und Abfall bei häufiger Erneuerung entwickeln und wie sie eine Kundin oder einen Kunden beraten würde.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle halten ihre Empfehlung mit zwei Gründen fest.'),
    ],
    ('Vergleich', 'Rechnen die Paare nur den Anschaffungspreis?', 'Dann nach der Zahl der Erneuerungen in 25 Jahren und dem Aufwand je Erneuerung fragen.'),
    'Beschreibung des Schadensbilds und eine begründete Empfehlung für ein Beschichtungssystem.',
    None,
    (['rostiges Bauteil oder Fotos', 'Tabellenbuch'], ['technische Merkblätter zweier Korrosionsschutzsysteme', 'Beispielwerte für Preise und Intervalle (von der Lehrkraft zu prüfen)']),
    [
        fv('Rost entsteht nur durch Regen.', 'Feuchtigkeit genügt, auch Kondenswasser. Salze und Luftschadstoffe beschleunigen die Korrosion.'),
        fv('Das billigste System ist für die Kundschaft das günstigste.', 'Über die Nutzungsdauer gerechnet kann ein haltbareres System weniger Arbeit, Material und Kosten verursachen.'),
    ],
    ('Ein Treppengeländer an einer Straße mit Streusalz soll neu beschichtet werden. Nennen Sie zwei Gründe für ein System mit höherer Schutzdauer.',
     'Höhere Belastung durch Salz und Feuchtigkeit, längere Intervalle bis zur Erneuerung, weniger Material und Arbeitsaufwand über die Jahre, geringere Folgeschäden am Stahl.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden denken die Nutzungsdauer vorausschauend mit. Überprüfbar über Berechnung und Aufgabe.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Kosten, Haltbarkeit und Ressourcen ab.')],
)

EMISSIONSARM = idee(
    'Emissionsarme Beschichtungsstoffe für eine Wandgestaltung auswählen',
    'Für eine Gestaltung in einem Kinderzimmer oder einem Klassenzimmer vergleichen die Lernenden Beschichtungsstoffe nach Gestaltungswirkung, Verarbeitung und Emissionen. Sie werten Kennzeichnungen und Angaben in technischen Merkblättern aus und begründen eine Auswahl gegenüber der Kundschaft.',
    '2 UE', [1], [3, 12], ['Umwelt-, Gesundheits- und Arbeitsschutz bei Gestaltungsarbeiten'],
    'Wie wählt die Klasse Stoffe für eine Gestaltung aus, die gut aussieht und in einem Raum, in dem Kinder schlafen oder lernen, die Raumluft möglichst wenig belastet?',
    [
        'Die Lernenden werten Angaben zu Emissionen und Inhaltsstoffen in technischen Merkblättern aus.',
        'Die Lernenden vergleichen Kennzeichnungen von Beschichtungsstoffen.',
        'Die Lernenden begründen eine Stoffauswahl gegenüber der Kundschaft.',
    ],
    [
        'Ich finde im Merkblatt die Angaben zu Emissionen und Inhaltsstoffen.',
        'Ich kann erklären, was eine Kennzeichnung aussagt und was nicht.',
        'Ich kann der Kundschaft meine Auswahl in einfachen Worten begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft beschreibt einen Auftrag: Wandgestaltung mit Muster in einem Kinderzimmer, die Eltern fragen nach Gerüchen und Schadstoffen. Frage: Was antwortet die Klasse?'),
        ph('Recherche', 30, 'Partnerarbeit', 'Die Paare vergleichen drei Produkte anhand technischer Merkblätter und Kennzeichnungen (Gehalt an flüchtigen organischen Verbindungen, Konservierungsmittel, Umweltzeichen). Sie notieren auch, was die Angaben nicht aussagen.'),
        ph('Gestaltung', 25, 'Gruppenarbeit', 'Die Gruppen prüfen, ob sich die gewünschte Gestaltung (Farbton, Glanzgrad, Struktur) mit dem emissionsärmsten Produkt erreichen lässt, und legen eine Musterfläche an oder beschreiben sie.'),
        ph('Beratung', 15, 'Plenum', 'Zwei Paare spielen das Gespräch mit den Eltern. Die Klasse gibt Rückmeldung zu Verständlichkeit und Ehrlichkeit der Aussagen.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle schreiben drei Sätze für eine Kundeninformation.'),
    ],
    ('Recherche', 'Unterscheiden die Paare zwischen Angaben im Merkblatt und Werbeaussagen?', 'Wenn nicht, je eine Aussage aus Merkblatt und Werbeprospekt nebeneinanderstellen und fragen, welche überprüfbar ist.'),
    'Vergleich dreier Produkte, Musterfläche oder Gestaltungsbeschreibung und eine kurze Kundeninformation.',
    None,
    (['Beschichtungsstoffe der Werkstatt', 'Musterplatten'], ['technische Merkblätter dreier Produkte (aktuelle Fassung)', 'Übersicht über Kennzeichnungen von Bauprodukten']),
    [
        fv('Was nicht riecht, gibt auch nichts ab.', 'Manche Stoffe geben Emissionen ab, ohne dass sie zu riechen sind. Verlässlicher sind Prüfangaben und Kennzeichnungen.'),
        fv('Ein Umweltzeichen bedeutet, dass das Produkt keine Schadstoffe enthält.', 'Umweltzeichen legen Grenzwerte und Kriterien fest. Sie sagen nicht, dass gar keine Inhaltsstoffe mit Wirkung enthalten sind.'),
    ],
    ('Eine Kundin möchte einen kräftigen Farbton in hochglänzender Ausführung im Kinderzimmer. Was klären Sie bei der Stoffauswahl?',
     'Ob der Farbton und Glanzgrad mit einem emissionsarmen, wasserverdünnbaren Produkt erreichbar ist, Angaben zu Emissionen und Inhaltsstoffen im Merkblatt, Lüftung und Trocknungszeit vor dem Bezug. Gute Antworten verbinden Gestaltung und Gesundheit.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Gestaltung, Gesundheit und Umwelt in einer Entscheidung.'),
     gk(1, 'gefoerdert', 'Die Lernenden prüfen Herstellerangaben auf ihre Aussagekraft.')],
)

# ================================================================ Ideen Jgst. 11

UEBERHOLUNG = idee(
    'Überholungs- oder Erneuerungsbeschichtung eines Holzfensters begründet entscheiden',
    'Die Lernenden beurteilen den Zustand der Beschichtung eines Holzfensters mit baustellenüblichen Prüfverfahren. Sie entscheiden, ob eine Überholungsbeschichtung genügt oder eine Erneuerung nötig ist, vergleichen Aufwand, Material und Abfall beider Wege und schreiben für die Kundschaft einen Pflege- und Wartungshinweis mit Instandhaltungsintervall.',
    '2 UE', [2], [12], ['Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich', 'Pflege, Wartung und Instandhaltungsintervalle'],
    'Wann genügt es, eine Beschichtung zu überholen, und wie hilft die Klasse der Kundschaft, dass das Fenster lange hält?',
    [
        'Die Lernenden prüfen den Zustand einer vorhandenen Beschichtung mit Gitterschnitt, Klebebandabriss und Sichtprüfung.',
        'Die Lernenden vergleichen Überholung und Erneuerung nach Arbeitsaufwand, Material und Abfall.',
        'Die Lernenden verfassen einen Pflege- und Wartungshinweis für die Kundschaft.',
    ],
    [
        'Ich kann aus den Prüfergebnissen ableiten, ob überholt oder erneuert wird.',
        'Ich kann zwei Vorteile einer rechtzeitigen Überholung nennen.',
        'Ich kann einer Kundin verständlich erklären, wann das Fenster wieder gepflegt werden muss.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt zwei Fensterflügel oder Fotos: einer mit leicht verwitterter, einer mit abblätternder Beschichtung. Frage: Was muss jeweils geschehen?'),
        ph('Prüfung', 25, 'Gruppenarbeit', 'Die Gruppen prüfen Musterflügel oder Probeplatten mit Sichtprüfung, Gitterschnitt und Klebebandabriss und protokollieren das Ergebnis.'),
        ph('Vergleich', 25, 'Partnerarbeit', 'Die Paare vergleichen für ihren Befund Überholung und Erneuerung: Arbeitsschritte, Zeit, Materialmenge, entstehende Abfälle (Schleifstaub, Altbeschichtung) und Kosten mit Beispielwerten.'),
        ph('Kundenhinweis', 20, 'Partnerarbeit', 'Die Paare schreiben einen Pflege- und Wartungshinweis: Reinigung, Kontrolle der Wetterseite, Zeitpunkt der nächsten Überholung.'),
        ph('Sicherung', 10, 'Plenum', 'Zwei Hinweise werden vorgelesen und auf Verständlichkeit geprüft.'),
    ],
    ('Prüfung', 'Leiten die Gruppen ihre Entscheidung aus dem Prüfergebnis ab oder aus dem Eindruck?', 'Bei bloßem Eindruck nach dem Kennwert des Gitterschnitts fragen und die Entscheidung daran knüpfen.'),
    'Prüfprotokoll, Vergleich beider Wege und ein Pflege- und Wartungshinweis für die Kundschaft.',
    ('Kundschaft', 'Der Pflegehinweis kann im Ausbildungsbetrieb als Vorlage für die Übergabe an Kundinnen und Kunden angeboten werden. Ob er genutzt wird, entscheidet der Betrieb.'),
    (['Gitterschnittgerät, Klebeband', 'Musterflügel oder Probeplatten'], ['Fotos verwitterter Fenster', 'Beispielwerte für Material und Arbeitszeit']),
    [
        fv('Eine Erneuerung ist immer die gründlichere und damit bessere Lösung.', 'Eine rechtzeitige Überholung erhält die tragfähige Altbeschichtung, spart Material und Arbeit und erzeugt weniger Abfall.'),
        fv('Pflege ist Sache der Kundschaft und gehört nicht zum Auftrag.', 'Die Information über Pflege und Instandhaltungsintervalle ist Teil des Auftrags. Sie entscheidet mit darüber, wie lange die Beschichtung hält.'),
    ],
    ('Ein Fenster zeigt auf der Wetterseite feine Risse, die Beschichtung haftet aber gut. Was empfehlen Sie, und warum?',
     'Überholungsbeschichtung: reinigen, anschleifen, Risse schließen, neu beschichten. Die Altbeschichtung ist tragfähig, so werden Material, Arbeitszeit und Abfall gespart. Dazu den nächsten Kontrolltermin nennen.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden planen über die Nutzungsdauer hinaus. Überprüfbar über die Aufgabe.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Überholung und Erneuerung ab.')],
)

ENTSCHICHTUNG = idee(
    'Entschichtungsverfahren nach Emissionen und Abwasser vergleichen',
    'Die Lernenden vergleichen Abbeizen, Schleifen, Heißluft und Strahlen für das Entfernen einer Altbeschichtung. Sie bewerten die Verfahren nach Stäuben, Gasen, Dämpfen, Lärm und Abwässern und nach dem Schutz von Beschäftigten, Kundschaft und Umgebung und wählen für zwei Aufträge ein Verfahren aus.',
    '2 UE', [1, 2, 3], [3, 6, 12], ['Umweltschutz bei Stäuben, Gasen, Dämpfen, Lärm und Abwässern'],
    'Wie entfernt die Klasse eine alte Beschichtung, ohne dass Staub, Dämpfe oder belastetes Wasser in die Umgebung gelangen?',
    [
        'Die Lernenden beschreiben vier Entschichtungsverfahren und ihre Emissionen.',
        'Die Lernenden bewerten die Verfahren in einer Matrix nach Umwelt- und Arbeitsschutz.',
        'Die Lernenden wählen für zwei Aufträge ein Verfahren und begründen die Schutzmaßnahmen.',
    ],
    [
        'Ich kann für jedes Verfahren die wichtigste Belastung nennen.',
        'Ich kann erklären, wie Abwasser beim Abbeizen aufgefangen wird.',
        'Ich kann für einen Auftrag ein Verfahren begründet auswählen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft stellt zwei Aufträge vor: eine Holztür im bewohnten Treppenhaus und ein Gartentor aus Stahl. Frage: Wie kommt die alte Beschichtung jeweils herunter?'),
        ph('Expertengruppen', 25, 'Gruppenarbeit', 'Je eine Gruppe erarbeitet ein Verfahren (Abbeizen, Schleifen, Heißluft, Strahlen) mit Merkblättern und Unterlagen der Berufsgenossenschaft: Ablauf, Stäube, Gase, Dämpfe, Lärm, Abwasser, Schutzmaßnahmen.'),
        ph('Matrix', 25, 'Gruppenarbeit', 'In gemischten Gruppen füllen die Lernenden eine Bewertungsmatrix für alle vier Verfahren aus und ergänzen eine Zeile zu Altbeschichtungen mit möglichen Schadstoffen.'),
        ph('Entscheidung', 20, 'Plenum', 'Die Gruppen wählen für beide Aufträge ein Verfahren und nennen die nötigen Schutzmaßnahmen. Unterschiedliche begründete Entscheidungen bleiben stehen.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle übertragen die Matrix in ihre Unterlagen.'),
    ],
    ('Matrix', 'Wird bei der Heißluft an die Dämpfe der erhitzten Altbeschichtung gedacht?', 'Wenn nicht, die Hinweise zur Temperatur und zu Zersetzungsprodukten im Merkblatt lesen lassen.'),
    'Bewertungsmatrix der Verfahren und begründete Verfahrenswahl für zwei Aufträge.',
    None,
    (['Unterlagen der Berufsgenossenschaft zu Entschichtungsverfahren (aktuelle Fassung prüfen)'], ['technische Merkblätter eines Abbeizmittels und eines Heißluftgeräts', 'Bewertungsmatrix']),
    [
        fv('Abbeizen ist sauber, weil kein Staub entsteht.', 'Beim Abbeizen entstehen Dämpfe und belastete Reste. Abgelöste Beschichtung und Spülwasser müssen aufgefangen und entsorgt werden.'),
        fv('Mit Heißluft entsteht keine Belastung, es wird nur erwärmt.', 'Bei zu hoher Temperatur zersetzen sich Altbeschichtungen und setzen schädliche Dämpfe frei.'),
    ],
    ('Ein Kunde möchte eine alte Haustür im Hof mit dem Hochdruckreiniger entschichten lassen. Was geben Sie zu bedenken?',
     'Abwasser mit Beschichtungsresten gelangt in Boden oder Kanalisation, mögliche Schadstoffe in der Altbeschichtung, Auffangen des Wassers nötig, eventuell anderes Verfahren wählen. Gute Antworten bieten eine Alternative an.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden schätzen Risiken der Verfahren für Mensch und Umwelt ein.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Verfahren nach mehreren Kriterien ab.')],
)

KONTRAST = idee(
    'Kontrastreiche Farbgestaltung für einen Flur in einer Pflegeeinrichtung planen',
    'Die Lernenden planen die Farbgestaltung eines Flurs, in dem Menschen mit eingeschränktem Sehvermögen oder mit Demenz wohnen. Sie nutzen Farbkontraste, Hellbezugswerte und Farbpsychologie, um Orientierung und Sicherheit zu unterstützen, und stimmen den Entwurf mit den Wünschen der Einrichtung ab.',
    '2 UE', [4], [3, 10, 11], ['Farbpsychologie, Kontraste und Raumwirkung für die Nutzenden'],
    'Wie gestaltet die Klasse einen Flur so, dass sich auch Menschen mit schlechtem Sehvermögen sicher darin bewegen?',
    [
        'Die Lernenden erklären Hell-Dunkel-Kontrast und Hellbezugswert.',
        'Die Lernenden planen Kontraste an Boden, Wand, Türen und Handlauf für die Orientierung.',
        'Die Lernenden begründen einen Farbentwurf mit Farbwirkung und Nutzungsanforderung.',
    ],
    [
        'Ich kann erklären, warum ein deutlicher Hell-Dunkel-Kontrast bei der Orientierung hilft.',
        'Ich kann Hellbezugswerte aus einer Farbkarte ablesen und vergleichen.',
        'Ich kann meinen Entwurf mit den Bedürfnissen der Bewohnerinnen und Bewohner begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse betrachtet Fotos eines Flurs mit gleichfarbigen Wänden, Türen und Boden durch eine milchige Folie oder Brille. Frage: Wo ist die Tür, wo endet der Boden?'),
        ph('Erarbeitung', 25, 'Partnerarbeit', 'Die Paare lesen Hellbezugswerte aus Farbkarten ab und prüfen an Musterkarten, welche Farbpaare sich auch mit eingeschränkter Sicht deutlich unterscheiden.'),
        ph('Entwurf', 30, 'Gruppenarbeit', 'Die Gruppen erstellen einen Farbentwurf für einen Flurabschnitt: Boden, Sockel, Wand, Türen, Türzargen, Handlauf und Beschriftung. Sie berücksichtigen Farbwirkung (beruhigend, anregend) und vermeiden Muster, die wie Hindernisse wirken können.'),
        ph('Abstimmung', 15, 'Plenum', 'Die Gruppen stellen vor. Die Lehrkraft übernimmt die Rolle der Einrichtungsleitung und bringt Wünsche ein (wohnliche Wirkung, Pflegeleichtigkeit).'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren drei Gestaltungsregeln für Räume mit Menschen mit eingeschränktem Sehvermögen.'),
    ],
    ('Entwurf', 'Prüfen die Gruppen die Kontraste mit den Hellbezugswerten oder nur nach Farbton?', 'Bei Farbton allein zwei Farben mit unterschiedlichem Farbton, aber gleichem Hellbezugswert durch die Folie betrachten lassen.'),
    'Farbentwurf für einen Flurabschnitt mit begründeten Kontrasten.',
    ('Einrichtung', 'Der Entwurf kann einer Pflegeeinrichtung oder der eigenen Schule (Flure, Treppen) als Anregung angeboten werden.'),
    (['Farbkarten mit Hellbezugswerten', 'Zeichenmaterial oder Software für Farbentwürfe'], ['milchige Folie oder Simulationsbrille', 'Fotos eines Flurs', 'Grundriss eines Flurabschnitts']),
    [
        fv('Unterschiedliche Farbtöne sind automatisch ein guter Kontrast.', 'Entscheidend für die Erkennbarkeit ist vor allem der Helligkeitsunterschied. Rot und Grün können bei gleicher Helligkeit kaum zu unterscheiden sein.'),
        fv('Kräftige Muster am Boden machen den Flur freundlicher.', 'Starke Muster oder dunkle Flächen am Boden können als Stufen oder Löcher wahrgenommen werden und verunsichern.'),
    ],
    ('Eine Tür soll sich gut von der Wand abheben. Die Wand hat einen Hellbezugswert von 80. Welche Tür wählen Sie, und warum?',
     'Eine deutlich dunklere Tür oder Türzarge, zum Beispiel mit einem Hellbezugswert um 30 oder darunter, damit der Helligkeitsunterschied groß ist. Gute Antworten begründen mit dem Helligkeitsunterschied, nicht mit dem Farbton.'),
    [gk(11, 'gefoerdert', 'Die Lernenden berücksichtigen die Bedürfnisse von Menschen mit eingeschränktem Sehvermögen in der Gestaltung.'),
     gk(3, 'gefoerdert', 'Die Lernenden verbinden Farbwirkung, Sicherheit und Wohnlichkeit.')],
)

WANDBEKLEIDUNG = idee(
    'Wandbekleidung und Klebstoff nach Raumluft, Rückbau und Entsorgung auswählen',
    'Für die Renovierung eines Büros vergleichen die Lernenden Wandbekleidungen (Papiertapete, Vliestapete, Glasgewebe, Vinyltapete) und passende Klebstoffe. Sie bewerten Gestaltungsmöglichkeiten, Emissionen, spätere Ablösbarkeit und Entsorgung und legen der Kundschaft einen begründeten Vorschlag vor.',
    '2 UE', [4, 5], [12, 3], ['Wandbekleidungen, Klebemittel und Bodenbeläge'],
    'Welche Wandbekleidung wählt die Klasse, wenn auch die nächste Renovierung leicht und sauber gehen soll?',
    [
        'Die Lernenden vergleichen vier Wandbekleidungen nach Gestaltung, Eigenschaften und Rückbau.',
        'Die Lernenden ordnen den Wandbekleidungen geeignete Klebstoffe zu.',
        'Die Lernenden begründen einen Vorschlag mit Gestaltung, Gesundheit und Entsorgung.',
    ],
    [
        'Ich kann erklären, warum sich manche Tapeten trocken abziehen lassen.',
        'Ich kann den passenden Klebstoff für eine Wandbekleidung auswählen.',
        'Ich kann meine Auswahl einer Kundin begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein Stück Wand, an dem mehrere Tapetenschichten übereinander kleben. Frage: Was kostet es, das zu entfernen?'),
        ph('Materialprobe', 30, 'Gruppenarbeit', 'Die Gruppen kleben Proben verschiedener Wandbekleidungen auf Platten (vorbereitet aus der letzten Stunde oder von der Lehrkraft) und versuchen, sie trocken und nass abzulösen. Sie notieren Aufwand und Rückstände.'),
        ph('Recherche', 25, 'Partnerarbeit', 'Die Paare werten Produktinformationen zu Zusammensetzung, Emissionen, Klebstoff und Entsorgung aus und ergänzen eine Vergleichstabelle.'),
        ph('Vorschlag', 15, 'Plenum', 'Die Gruppen stellen einen Vorschlag für das Büro vor. Die Klasse prüft, ob Gestaltungswunsch und Rückbau zusammenpassen.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle schreiben eine kurze Begründung für die Kundschaft.'),
    ],
    ('Materialprobe', 'Werden Rückstände am Untergrund beachtet und nicht nur die Tapete selbst?', 'Wenn nicht, die Platte nach dem Ablösen betrachten lassen und nach dem Aufwand für die nächste Beschichtung fragen.'),
    'Vergleichstabelle der Wandbekleidungen und ein begründeter Vorschlag für die Kundschaft.',
    None,
    (['Tapetenproben, Klebstoffe, Probeplatten'], ['Produktinformationen der Hersteller (aktuelle Fassung)', 'Vergleichstabelle']),
    [
        fv('Tapete ist Papier und damit immer leicht zu entsorgen.', 'Viele Wandbekleidungen enthalten Kunststoffe oder Glasfasern und werden zusammen mit Klebstoff und Beschichtung entsorgt.'),
        fv('Eine robuste Tapete ist immer die nachhaltigere Wahl.', 'Robustheit verlängert die Nutzung, kann aber den Rückbau erschweren. Beides gehört in die Abwägung.'),
    ],
    ('Ein Vermieter möchte für eine Wohnung eine Wandbekleidung, die sich bei jedem Mieterwechsel schnell erneuern lässt. Was schlagen Sie vor?',
     'Zum Beispiel eine trocken abziehbare Vliestapete mit geeignetem Klebstoff, überstreichbar. Begründung: geringer Aufwand beim Wechsel, wenig Schäden am Untergrund. Gute Antworten nennen auch Emissionen oder Entsorgung.'),
    [gk(2, 'gefoerdert', 'Die Lernenden denken die nächste Renovierung bei der Auswahl mit.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Gestaltung, Haltbarkeit und Rückbau ab.')],
)

TROCKENBAURESTE = idee(
    'Verschnitt im Trockenbau planen und Reste getrennt erfassen',
    'Die Lernenden erstellen einen Verlegeplan für eine Trennwand so, dass möglichst wenig Verschnitt entsteht. Sie legen Transport, Lagerung und Entsorgung der Materialien fest, erfassen Gipsplattenreste, Metallprofile und Verpackungen getrennt und entwickeln Vorschläge für nachhaltiges Handeln, die sie dem Ausbildungsbetrieb vorlegen können.',
    '2 UE', [2], [12], ['Transport, Lagerung, Entsorgung und Vorschläge für nachhaltiges Handeln'],
    'Wie viel von einer Trennwand landet im Container, und wie kann die Klasse das verringern?',
    [
        'Die Lernenden erstellen einen Verlegeplan mit geringem Verschnitt.',
        'Die Lernenden planen Transport und Lagerung, damit kein Material beschädigt wird.',
        'Die Lernenden entwickeln Vorschläge für die getrennte Erfassung der Reste im Betrieb.',
    ],
    [
        'Ich kann einen Verlegeplan mit Plattenversatz und wenig Verschnitt zeichnen.',
        'Ich kann erklären, warum Gipsplatten trocken gelagert werden müssen.',
        'Ich kann zwei Vorschläge für weniger Abfall auf der Baustelle begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein Foto eines Baustellencontainers mit gemischten Abfällen. Frage: Was davon hätte nicht hineingemusst?'),
        ph('Verlegeplan', 30, 'Partnerarbeit', 'Die Paare erstellen für eine Trennwand mit Türöffnung zwei Verlegepläne mit unterschiedlichen Plattenformaten und berechnen den Verschnitt in Quadratmetern.'),
        ph('Logistik', 20, 'Gruppenarbeit', 'Die Gruppen legen Transport und Lagerung fest (trocken, liegend, Kanten geschützt) und ordnen alle Reste einem Sammelweg zu: Gipsplattenreste, Metallprofile, Dämmstoffreste, Verpackungen.'),
        ph('Vorschläge', 20, 'Gruppenarbeit', 'Jede Gruppe formuliert zwei Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich, zum Beispiel Plattenformate nach Raumhöhe bestellen, Reststücke für Laibungen nutzen, Sammelbehälter für Gips aufstellen.'),
        ph('Sicherung', 10, 'Plenum', 'Die Klasse sammelt die Vorschläge in einer Liste.'),
    ],
    ('Verlegeplan', 'Berechnen die Paare den Verschnitt, oder schätzen sie?', 'Bei Schätzung ein Rechenbeispiel für eine Platte gemeinsam durchführen.'),
    'Zwei Verlegepläne mit Verschnittberechnung, Logistikplan und eine Liste mit Vorschlägen.',
    ('Ausbildungsbetrieb', 'Wer möchte, legt die Vorschläge im Ausbildungsbetrieb vor. Ob und wie sie umgesetzt werden, entscheidet der Betrieb.'),
    (['Grundriss mit Trennwand', 'Tabellenbuch'], ['Produktinformationen zu Plattenformaten', 'Foto eines Baustellencontainers']),
    [
        fv('Gipsplattenreste sind Bauschutt und können zum Beton.', 'Gips stört im Recycling von mineralischem Bauschutt und wird deshalb getrennt erfasst.'),
        fv('Verschnitt lässt sich nicht vermeiden, er ist eingepreist.', 'Mit passendem Plattenformat und Planung lässt sich der Verschnitt deutlich verringern. Das spart Material, Entsorgung und Kosten.'),
    ],
    ('Für eine Decke stehen Platten in 2000 mm und 2500 mm Länge zur Wahl, der Raum ist 4,50 m lang. Welche Länge wählen Sie, und warum?',
     'Zum Beispiel 2500 mm und 2000 mm kombiniert ergibt 4,50 m ohne Verschnitt, oder Platten so wählen, dass Reststücke in der nächsten Reihe weiterverwendet werden. Gute Antworten rechnen und nennen den Plattenversatz.'),
    [gk(7, 'gefoerdert', 'Die Klasse entwickelt gemeinsam Vorschläge für den Betrieb.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Formate, Aufwand und Abfall ab.')],
)

SCHALLSCHUTZ = idee(
    'Brand-, Schall- und Feuchteschutz einer Trennwand nach der Raumnutzung festlegen',
    'Die Lernenden planen eine Trennwand zwischen einem Klassenzimmer und einem Flur oder zwischen zwei Wohnungen. Sie leiten aus der Nutzung die Anforderungen an Brand-, Schall- und Feuchteschutz ab, wählen Bauart und Beplankung und erklären, welche Folgen Ausführungsfehler für die Nutzenden haben.',
    '2 UE', [2], [3, 11], ['Brand-, Schall- und Feuchteschutz für die Nutzenden'],
    'Wie baut die Klasse eine Wand, hinter der man ungestört lernen oder schlafen kann und die im Brandfall schützt?',
    [
        'Die Lernenden leiten aus der Raumnutzung Anforderungen an Brand-, Schall- und Feuchteschutz ab.',
        'Die Lernenden wählen Bauart, Dämmung und Beplankung mit Hilfe von Herstellerunterlagen.',
        'Die Lernenden beschreiben Ausführungsfehler, die den Schutz verringern.',
    ],
    [
        'Ich kann für einen Raum die wichtigsten Schutzanforderungen nennen.',
        'Ich kann erklären, warum eine Fuge oder Steckdose den Schallschutz verschlechtern kann.',
        'Ich kann die gewählte Wand mit den Anforderungen begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse hört eine Tonaufnahme durch eine dünne Wand (oder die Lehrkraft spricht hinter einer Tür). Frage: Was muss eine Wand leisten, damit nebenan gelernt werden kann?'),
        ph('Anforderungen', 20, 'Partnerarbeit', 'Die Paare erhalten je eine Nutzung (Klassenzimmer, Wohnungstrennwand, Bad, Fluchtweg) und leiten mit Herstellerunterlagen die Anforderungen ab.'),
        ph('Planung', 30, 'Gruppenarbeit', 'Die Gruppen wählen für ihre Nutzung Unterkonstruktion, Dämmung und Beplankung aus einer Systemübersicht und skizzieren Anschlüsse an Boden, Decke und Wand.'),
        ph('Fehleranalyse', 20, 'Plenum', 'Die Lehrkraft zeigt Fotos typischer Ausführungsfehler (offene Anschlussfuge, durchgehende Steckdosen, fehlende Dämmung). Die Klasse beschreibt die Folgen für die Nutzenden.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren für ihre Wand die Anforderungen und zwei kritische Ausführungspunkte.'),
    ],
    ('Planung', 'Denken die Gruppen auch an die Anschlüsse und nicht nur an die Wandfläche?', 'Wenn nicht, eine Detailskizze des Deckenanschlusses ausgeben und nach dem Weg des Schalls fragen.'),
    'Ausgewählter Wandaufbau mit Anschlussskizzen und eine Liste kritischer Ausführungspunkte.',
    None,
    (['Systemübersichten eines Herstellers', 'Tabellenbuch'], ['Fotos von Ausführungsfehlern', 'Tonaufnahme oder Vorführung']),
    [
        fv('Mehr Dämmstoff in der Wand bringt immer mehr Schallschutz.', 'Entscheidend sind auch Masse der Beplankung, Entkopplung und dichte Anschlüsse. Eine offene Fuge kann viel verderben.'),
        fv('Brandschutz betrifft nur die Feuerwehr, nicht den Trockenbau.', 'Brandschutzwände halten Feuer und Rauch nur, wenn sie genau nach System gebaut sind. Das schützt Menschen auf Fluchtwegen.'),
    ],
    ('In einer Wohnungstrennwand sollen Steckdosen auf beiden Seiten genau gegenüber eingebaut werden. Was raten Sie?',
     'Steckdosen versetzt anordnen oder Schallschutzdosen verwenden, damit keine Schallbrücke entsteht. Gute Antworten nennen die Folge für die Bewohner.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Folgen von Ausführungsfehlern für die Nutzenden.'),
     gk(3, 'gefoerdert', 'Die Lernenden verbinden Bauphysik mit Gesundheit und Sicherheit der Nutzenden.')],
)

PUTZREINIGUNG = idee(
    'Arbeitsmittel beim Putzen ohne Zementschlamm im Abwasser reinigen',
    'Nach einer Putzarbeit reinigen die Lernenden Putzmaschine, Mischgefäße und Werkzeug so, dass kein Zement- oder Kalkschlamm in Kanal oder Boden gelangt. Sie planen ein Absetzverfahren für das Reinigungswasser, vermeiden Reste durch genaue Materialberechnung und ordnen Säcke, Restputz und Verpackungen einem Verwertungs- oder Entsorgungsweg zu.',
    '2 UE', [2, 6], [6, 12], ['Abfallvermeidung, Wiederverwertung und ökologisch verantwortliches Reinigen'],
    'Wohin geht das Wasser, mit dem die Klasse ihre Putzwerkzeuge reinigt, und was macht der Zement darin?',
    [
        'Die Lernenden erklären die Wirkung von zementhaltigem Reinigungswasser auf Gewässer und Kanal.',
        'Die Lernenden planen ein Absetzverfahren für das Reinigungswasser auf der Baustelle.',
        'Die Lernenden berechnen den Materialbedarf so, dass wenig Restputz bleibt.',
    ],
    [
        'Ich kann erklären, warum zementhaltiges Wasser nicht in den Gully darf.',
        'Ich kann ein einfaches Absetzbecken aufbauen und benutzen.',
        'Ich kann die Putzmenge für eine Fläche aus Kennwerten berechnen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft prüft mit einem Teststreifen den pH-Wert von Leitungswasser und von Wasser, in dem eine Kelle mit Zementputz ausgewaschen wurde. Frage: Was bedeutet das für Fische im Bach?'),
        ph('Materialbedarf', 20, 'Partnerarbeit', 'Die Paare berechnen für eine Wandfläche mit Kennwerten aus dem Merkblatt die Putzmenge und planen das Anmischen in Teilmengen.'),
        ph('Absetzverfahren', 30, 'Gruppenarbeit', 'Die Gruppen bauen mit Eimern oder einer Wanne ein Absetzverfahren auf, reinigen Werkzeug und Mischgefäß mit wenig Wasser und beobachten das Absetzen. Sie halten fest, was mit dem Bodensatz und dem klaren Wasser geschieht.'),
        ph('Zuordnung', 15, 'Plenum', 'Die Klasse ordnet Restputz, ausgehärteten Bodensatz, Papiersäcke und Folien einem Verwertungs- oder Entsorgungsweg zu.'),
        ph('Sicherung', 15, 'Einzelarbeit', 'Alle schreiben eine Kurzanleitung zur Reinigung der Arbeitsmittel auf der Baustelle.'),
    ],
    ('Absetzverfahren', 'Wird das Reinigungswasser mehrfach verwendet, bevor es abgesetzt wird?', 'Wenn nicht, fragen, wie mit einem Eimer Wasser alle Werkzeuge vorgereinigt werden könnten.'),
    'Materialberechnung, erprobtes Absetzverfahren und eine Kurzanleitung zur Reinigung.',
    ('Schule (Werkstattleitung)', 'Die Kurzanleitung wird mit der Werkstattleitung abgestimmt und für den Waschplatz der Putzwerkstatt verwendet.'),
    (['Putzwerkstatt mit Werkzeug', 'Merkblatt eines Putzes'], ['pH-Teststreifen', 'Eimer oder Wanne für das Absetzen']),
    [
        fv('Zement ist ein Naturstoff und schadet im Wasser nicht.', 'Zementhaltiges Wasser ist stark alkalisch und schädigt Lebewesen in Gewässern. Feststoffe können Leitungen zusetzen.'),
        fv('Es ist sparsamer, lieber zu viel anzumischen, als nachmischen zu müssen.', 'Angesteifter Restputz ist nicht mehr verwendbar. Genaue Berechnung und Anmischen in Teilmengen vermeiden Abfall.'),
    ],
    ('Auf einer Baustelle gibt es keinen Wasseranschluss mit Abscheider. Wie reinigen Sie die Putzmaschine?',
     'Reinigungswasser in Behältern auffangen, absetzen lassen, klares Wasser wiederverwenden, ausgehärteten Bodensatz als Baustellenabfall entsorgen. Kein Einleiten in Gully oder Boden.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen die Folgen von Reinigungswasser für Gewässer.'),
     gk(2, 'gefoerdert', 'Die Lernenden planen Materialmenge und Reinigung vorausschauend.')],
)

HITZEBAUSTELLE = idee(
    'Putzarbeiten bei Hitze und Starkregen planen',
    'Die Lernenden planen eine Außenputzarbeit für eine Woche mit Hitze und angekündigtem Starkregen. Sie berücksichtigen Witterungs- und Klimabedingungen für das Material (Verarbeitungstemperatur, Austrocknung, Schutz der frischen Fläche) und für die Beschäftigten (Hitzeschutz, Pausen, Sonnenschutz, Staubminimierung) und legen Maßnahmen fest.',
    '2 UE', [1, 6], [3, 8, 13], ['Witterungs- und Klimabedingungen bei der Ausführung', 'Staubminimierung, Klimatisierung und Persönliche Schutzausrüstung'],
    'Wie organisiert die Klasse eine Putzarbeit, wenn Hitze und Starkregen häufiger werden, damit Putz und Menschen keinen Schaden nehmen?',
    [
        'Die Lernenden lesen Verarbeitungsbedingungen aus Merkblättern ab.',
        'Die Lernenden planen Maßnahmen zum Schutz der frischen Putzfläche vor Hitze und Regen.',
        'Die Lernenden planen Maßnahmen zum Schutz der Beschäftigten vor Hitze, UV-Strahlung und Staub.',
    ],
    [
        'Ich kann die zulässigen Temperaturen für einen Putz nennen.',
        'Ich kann zwei Maßnahmen gegen zu schnelles Austrocknen begründen.',
        'Ich kann erklären, wie ich mich auf der Baustelle vor Hitze und Sonne schütze.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt eine Wettervorhersage mit 34 Grad und einem Gewitter am Donnerstag. Frage: Was bedeutet das für die Fassade, die diese Woche geputzt werden soll?'),
        ph('Material', 25, 'Partnerarbeit', 'Die Paare entnehmen dem Merkblatt Verarbeitungs- und Untergrundtemperaturen und Hinweise zur Nachbehandlung. Sie planen Schutzmaßnahmen: Gerüstplane, Arbeitszeit am Morgen, Vornässen, feucht halten, Abdecken vor Regen.'),
        ph('Gesundheit', 25, 'Gruppenarbeit', 'Die Gruppen informieren sich mit Unterlagen der Berufsgenossenschaft über Hitze und UV-Strahlung auf Baustellen und über Staubminimierung beim Anmischen. Sie ergänzen Maßnahmen: Trinkwasser, Pausen im Schatten, Kopf- und Nackenschutz, Sonnenschutzmittel, Absaugung oder staubarme Mischverfahren.'),
        ph('Wochenplan', 20, 'Plenum', 'Die Klasse erstellt einen gemeinsamen Wochenplan mit Arbeitszeiten und Maßnahmen und diskutiert, warum solche Planungen mit dem Klimawandel häufiger nötig werden.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren je drei Maßnahmen für Material und für Menschen.'),
    ],
    ('Gesundheit', 'Denken die Gruppen nur an das Material oder auch an sich selbst?', 'Wenn nur das Material vorkommt, fragen, wer am Donnerstagmittag auf dem Gerüst steht.'),
    'Wochenplan für eine Außenputzarbeit mit Maßnahmen für Material und Beschäftigte.',
    None,
    (['Merkblatt eines Außenputzes'], ['Wettervorhersage als Beispiel', 'Unterlagen der Berufsgenossenschaft zu Hitze und UV-Strahlung (aktuelle Fassung prüfen)']),
    [
        fv('Bei Hitze trocknet Putz schneller und ist damit früher fertig.', 'Zu schnelles Austrocknen führt zu Rissen und mangelnder Festigkeit. Der Putz braucht Zeit und Feuchtigkeit zum Erhärten.'),
        fv('Sonnenbrand gehört auf dem Bau dazu.', 'UV-Strahlung kann langfristig Hautkrebs verursachen. Schutz ist Teil des Arbeitsschutzes.'),
    ],
    ('Für Mittwoch sind 33 Grad und volle Sonne auf der Südfassade angekündigt. Nennen Sie je zwei Maßnahmen für den Putz und für die Beschäftigten.',
     'Putz: früh am Morgen arbeiten, Gerüstplane als Schatten, Untergrund vornässen, Fläche feucht halten. Beschäftigte: Pausen und Trinkwasser, Kopf- und Nackenschutz, Sonnenschutzmittel, Arbeiten in der Mittagshitze vermeiden.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden planen vorausschauend mit Wetter und Klima. Überprüfbar über die Aufgabe.'),
     gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken für Material und Gesundheit.')],
)

# ================================================================ Ideen Jgst. 12, LF 9 bis 11 (AO, BK, EG, GI)

VORBEREITUNGSVERFAHREN = idee(
    'Vorbereitungsverfahren für eine Betonbodenbeschichtung nach Umweltschutz und Ergonomie bewerten',
    'Für die Beschichtung eines Betonbodens in einer Werkstatt vergleichen die Lernenden Schleifen, Fräsen und Kugelstrahlen. Sie bewerten Wirtschaftlichkeit, technische Machbarkeit, Arbeitsschutz, Umweltschutz und Ergonomie, entwickeln Verbesserungen für die Ausführung und halten sie als Vorschlag für den eigenen Aufgabenbereich fest.',
    '2 UE', [5], [3, 8, 12], ['Belastungen für Umwelt und Gesellschaft vermeiden und Verfahren weiterentwickeln'],
    'Wie bereitet die Klasse einen Betonboden vor, damit die Beschichtung hält und dabei weder Staub noch Lärm noch Rückenschmerzen übrig bleiben?',
    [
        'Die Lernenden beschreiben drei Vorbereitungsverfahren für Betonböden.',
        'Die Lernenden bewerten die Verfahren nach fünf Kriterien in einer Matrix.',
        'Die Lernenden entwickeln einen Vorschlag zur Verringerung der Belastungen.',
    ],
    [
        'Ich kann erklären, warum ein Betonboden vor dem Beschichten vorbereitet wird.',
        'Ich kann jedes Verfahren nach Staub, Lärm und körperlicher Belastung einordnen.',
        'Ich kann einen begründeten Verbesserungsvorschlag formulieren.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos einer abgelösten Bodenbeschichtung. Frage: Was ist bei der Vorbereitung schiefgegangen?'),
        ph('Expertengruppen', 25, 'Gruppenarbeit', 'Drei Gruppen erarbeiten je ein Verfahren mit Herstellerunterlagen und Unterlagen der Berufsgenossenschaft: Wirkung auf den Untergrund, Leistung, Staub, Lärm, Vibration, Gewicht der Maschine, Absaugung, Entsorgung.'),
        ph('Matrix', 25, 'Gruppenarbeit', 'In gemischten Gruppen bewerten die Lernenden alle Verfahren nach Wirtschaftlichkeit, technischer Machbarkeit, Arbeitsschutz, Umweltschutz und Ergonomie und gewichten die Kriterien für den Auftrag.'),
        ph('Weiterentwicklung', 20, 'Plenum', 'Die Klasse sammelt Möglichkeiten, die Belastungen zu verringern (Absaugung, Gehörschutz, Wechsel der Tätigkeit, Maschinen mit Fahrwerk, Arbeitszeiten bei Nutzung durch andere) und formuliert sie als Vorschlag.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren ihre Verfahrenswahl mit Begründung.'),
    ],
    ('Matrix', 'Gewichten die Gruppen die Kriterien, oder zählen sie nur Punkte?', 'Bei bloßem Zählen fragen, ob Lärm in einer leeren Halle und neben einem Büro gleich schwer wiegt.'),
    'Bewertungsmatrix mit Gewichtung, begründete Verfahrenswahl und ein Vorschlag zur Verringerung der Belastungen.',
    ('Ausbildungsbetrieb', 'Wer möchte, bespricht den Vorschlag im Ausbildungsbetrieb. Ob er umgesetzt wird, entscheidet der Betrieb.'),
    (['Herstellerunterlagen zu Schleif-, Fräs- und Strahlgeräten'], ['Unterlagen der Berufsgenossenschaft zu Staub, Lärm und Vibration (aktuelle Fassung prüfen)', 'Bewertungsmatrix']),
    [
        fv('Das schnellste Verfahren ist das wirtschaftlichste.', 'Zur Wirtschaftlichkeit gehören auch Absaugung, Entsorgung, Ausfallzeiten der Nutzer und die Gesundheit der Beschäftigten.'),
        fv('Gehörschutz löst das Lärmproblem.', 'Gehörschutz ist die letzte Maßnahme. Leisere Verfahren und Abstand zu anderen Personen haben Vorrang.'),
    ],
    ('Ein Betonboden in einer Schulmensa soll in den Ferien beschichtet werden. Welche Kriterien gewichten Sie hoch, und welches Verfahren wählen Sie?',
     'Haftung und Untergrund, Staub und Lärm weniger kritisch in den Ferien, Arbeitsschutz der Beschäftigten bleibt wichtig. Wahl begründet, zum Beispiel Kugelstrahlen mit Absaugung. Gute Antworten gewichten nachvollziehbar.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen mehrere Kriterien gegeneinander ab.'),
     gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gesundheitsrisiken der Verfahren.')],
)

BODENSICHERHEIT = idee(
    'Rutschhemmende Bodenbeschichtung und Markierung für eine Fläche mit Publikumsverkehr planen',
    'Die Lernenden planen für eine Tiefgarage oder einen Eingangsbereich eine Bodenbeschichtung mit Markierungen und Sicherheitskennzeichnungen. Sie leiten aus der Nutzung die Anforderungen an Rutschhemmung, Erkennbarkeit und Belastbarkeit ab und informieren die Betreiber über Nutzung, Pflege und Instandhaltungsintervalle.',
    '2 UE', [5], [3, 11], ['Sicherheitsanforderungen bei Objekten mit Publikumsverkehr'],
    'Wie gestaltet die Klasse einen Boden, auf dem Menschen sicher gehen und Wege gut erkennen, auch bei Nässe und Dämmerung?',
    [
        'Die Lernenden leiten aus der Nutzung Anforderungen an Rutschhemmung und Erkennbarkeit ab.',
        'Die Lernenden planen Beschichtungsaufbau, Abstreuung und Markierungen.',
        'Die Lernenden verfassen eine Information zu Nutzung, Pflege und Instandhaltung.',
    ],
    [
        'Ich kann erklären, warum ein glatter Boden bei Nässe gefährlich wird.',
        'Ich kann Markierungen so planen, dass Gehwege und Gefahrenstellen erkennbar sind.',
        'Ich kann dem Betreiber Pflege und Prüfintervalle nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse betrachtet Fotos eines Eingangsbereichs bei Regen und einer Tiefgarage. Frage: Wo stürzen Menschen hier, und wo werden sie übersehen?'),
        ph('Anforderungen', 20, 'Partnerarbeit', 'Die Paare ermitteln mit Herstellerunterlagen und einer Übersicht zu Bewertungsgruppen der Rutschhemmung die Anforderungen für ihren Bereich.'),
        ph('Planung', 30, 'Gruppenarbeit', 'Die Gruppen planen Beschichtungsaufbau, Abstreuung, Gehwegmarkierung, Kennzeichnung von Stufen, Rampen und Fluchtwegen. Sie zeichnen einen Markierungsplan.'),
        ph('Information', 20, 'Partnerarbeit', 'Die Paare schreiben eine Betreiberinformation: Trocknungs- und Härtungszeit vor der Freigabe, Belastbarkeit, Reinigung, Kontrolle der Markierungen, Instandhaltungsintervall.'),
        ph('Sicherung', 10, 'Plenum', 'Die Gruppen stellen ihre Markierungspläne vor und prüfen sie gegenseitig auf Erkennbarkeit.'),
    ],
    ('Planung', 'Planen die Gruppen auch für Menschen mit Rollator oder mit eingeschränktem Sehvermögen?', 'Wenn nicht, eine Person mit Rollator in die Szene setzen und fragen, was sie braucht.'),
    'Markierungsplan mit Beschichtungsaufbau und eine Betreiberinformation.',
    None,
    (['Herstellerunterlagen zu Bodenbeschichtungen und Abstreumitteln'], ['Übersicht zu Bewertungsgruppen der Rutschhemmung (aktuelle Fassung prüfen)', 'Grundriss einer Tiefgarage oder eines Eingangsbereichs']),
    [
        fv('Je rauer der Boden, desto besser.', 'Zu raue Oberflächen sind schwer zu reinigen und belasten Reifen und Schuhe. Die Rutschhemmung wird passend zur Nutzung gewählt.'),
        fv('Markierungen sind Gestaltung und nicht sicherheitsrelevant.', 'Markierungen und Kennzeichnungen lenken Menschen und Fahrzeuge und warnen vor Gefahrenstellen. Ihre Erkennbarkeit muss erhalten bleiben.'),
    ],
    ('Der Betreiber einer Tiefgarage möchte die neue Beschichtung schon am nächsten Morgen freigeben. Was antworten Sie?',
     'Freigabe erst nach der im Merkblatt genannten Härtungszeit, abhängig von Temperatur. Sonst Schäden an der Beschichtung und Sicherheitsrisiken. Gute Antworten nennen eine Alternative, zum Beispiel abschnittsweise Ausführung.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefahren für Nutzende und planen Maßnahmen.'),
     gk(11, 'gefoerdert', 'Die Lernenden berücksichtigen Menschen mit Einschränkungen.')],
)

BIOZIDFASSADE = idee(
    'Algenschutz einer Fassade mit und ohne Biozide abwägen',
    'An einer Fassade mit Algenbefall untersuchen die Lernenden die Ursachen (Feuchtigkeit, Lage, Bauweise). Sie vergleichen biozidhaltige Beschichtungen mit Maßnahmen ohne Biozide (konstruktiver Schutz, Beschichtungssysteme mit anderen Eigenschaften, Wartung) und berücksichtigen dabei die Auswaschung von Wirkstoffen in Boden und Gewässer.',
    '2 UE', [5, 10], [6, 15], ['Biozide, Hydrophobierung und Holzschutz an der Fassade'],
    'Wie hält die Klasse eine Fassade sauber, ohne dass mit jedem Regen Wirkstoffe in Boden und Gewässer gelangen?',
    [
        'Die Lernenden erklären die Ursachen von Algen- und Pilzbefall an Fassaden.',
        'Die Lernenden beschreiben die Wirkung und die Auswaschung von Bioziden.',
        'Die Lernenden wägen Maßnahmen mit und ohne Biozide für einen Auftrag ab.',
    ],
    [
        'Ich kann drei Ursachen für Algenbefall an einer Fassade nennen.',
        'Ich kann erklären, warum Biozide nicht dauerhaft in der Beschichtung bleiben.',
        'Ich kann der Kundschaft Vor- und Nachteile beider Wege darstellen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse betrachtet Fotos einer Fassade mit grünem Belag auf der Nordseite und unter dem Dachüberstand ohne Belag. Frage: Warum gerade dort?'),
        ph('Ursachen', 20, 'Partnerarbeit', 'Die Paare ordnen Ursachen zu: Tauwasser auf gedämmten Fassaden, fehlender Dachüberstand, Bepflanzung, Lage, Spritzwasser. Sie nutzen dazu ihr Wissen aus dem Lernfeld Wärmedämmung.'),
        ph('Vergleich', 30, 'Gruppenarbeit', 'Die Gruppen vergleichen mit technischen Merkblättern und Hinweisen zur Kennzeichnung zwei Wege: Beschichtung mit Bioziden (Wirkung, Dauer, Auswaschung) und Maßnahmen ohne Biozide (konstruktiver Schutz, mineralische Systeme, Reinigung in Intervallen). Sie halten Kosten, Wirkung und Folgen für die Umwelt fest.'),
        ph('Beratung', 20, 'Plenum', 'Zwei Gruppen spielen ein Kundengespräch mit einem Hausbesitzer, der eine dauerhaft grünfreie Fassade erwartet. Die Klasse gibt Rückmeldung.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle formulieren ihre Empfehlung für die Beispielfassade.'),
    ],
    ('Vergleich', 'Wird die Auswaschung der Biozide mit dem Regen berücksichtigt?', 'Wenn nicht, die Angabe zur Wirkdauer im Merkblatt suchen lassen und fragen, wo der Wirkstoff danach ist.'),
    'Ursachenanalyse, Vergleich beider Wege und eine begründete Empfehlung.',
    None,
    (['Fotos befallener Fassaden'], ['technische Merkblätter einer biozidhaltigen und einer biozidfreien Fassadenbeschichtung (aktuelle Fassung)', 'Übersicht über konstruktiven Fassadenschutz']),
    [
        fv('Biozide in der Farbe wirken für immer.', 'Biozide werden mit der Zeit ausgewaschen. Die Wirkung lässt nach, die Wirkstoffe gelangen in Boden und Gewässer.'),
        fv('Ohne Biozide wird jede Fassade grün.', 'Konstruktiver Schutz, geeignete Systeme und regelmäßige Wartung können Befall deutlich verringern. Entscheidend sind die Ursachen.'),
    ],
    ('Eine gedämmte Nordfassade ohne Dachüberstand zeigt nach drei Jahren Algen. Nennen Sie eine Ursache und zwei Maßnahmen ohne Biozide.',
     'Ursache: Tauwasser auf der kühlen Oberfläche, wenig Sonne, Schlagregen ohne Dachüberstand. Maßnahmen: Reinigung und Überholung in Intervallen, Beschichtungssystem mit anderem Feuchteverhalten, Bepflanzung zurückschneiden, Spritzwasserschutz.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden wägen Risiken für Gewässer und Boden ab.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden berücksichtigen den Zielkonflikt zwischen Kundenwunsch und Umweltschutz.')],
)

FASSADENSERVICE = idee(
    'Serviceangebot für Überholungsbeschichtungen einer Fassade in Intervallen entwickeln',
    'Die Lernenden entwickeln für eine frisch beschichtete Fassade ein Serviceangebot mit Kontrollen und Überholungsbeschichtungen in Intervallen. Sie vergleichen mit Beispielwerten die Aufwendungen bei regelmäßiger Wartung und bei Erneuerung nach starkem Schaden und beziehen Arbeits- und Umweltschutz bei der Ausführung ein.',
    '2 UE', [5, 9], [8, 12], ['Arbeits- und Umweltschutz und Serviceleistungen an der Fassade'],
    'Wie kann die Klasse der Kundschaft ein Angebot machen, das die Fassade über Jahrzehnte erhält und dabei Material und Arbeit spart?',
    [
        'Die Lernenden planen Kontrollen und Überholungsbeschichtungen in Intervallen.',
        'Die Lernenden vergleichen Wartung und Erneuerung über einen langen Zeitraum.',
        'Die Lernenden formulieren ein Serviceangebot für die Kundschaft.',
    ],
    [
        'Ich kann erklären, was bei einer Fassadenkontrolle geprüft wird.',
        'Ich kann zwei Wege über 30 Jahre rechnerisch vergleichen.',
        'Ich kann ein Serviceangebot verständlich beschreiben.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt zwei Fotos derselben Fassadenart nach 15 Jahren, einmal gepflegt, einmal mit Rissen und Abplatzungen. Frage: Was ist dazwischen passiert?'),
        ph('Kontrollplan', 20, 'Partnerarbeit', 'Die Paare legen fest, was bei einer Kontrolle geprüft wird (Risse, Anschlüsse, Verschmutzung, Befall, Holzbauteile) und in welchen Abständen.'),
        ph('Vergleich', 30, 'Gruppenarbeit', 'Die Gruppen berechnen mit Beispielwerten die Aufwendungen über 30 Jahre: regelmäßige Wartung mit Überholungsbeschichtungen gegen Erneuerung nach Schaden mit Gerüst, Untergrundsanierung und mehr Abfall.'),
        ph('Angebot', 20, 'Gruppenarbeit', 'Die Gruppen formulieren ein Serviceangebot mit Leistungen, Intervallen und Hinweisen zum Arbeits- und Umweltschutz bei der Ausführung (Reinigungswasser, Gerüstschutz, Entsorgung).'),
        ph('Sicherung', 10, 'Plenum', 'Zwei Angebote werden vorgestellt und nach Verständlichkeit für die Kundschaft beurteilt.'),
    ],
    ('Vergleich', 'Berücksichtigen die Gruppen das Gerüst und die Untergrundsanierung bei der Erneuerung?', 'Wenn nicht, die Positionen eines Leistungsverzeichnisses für eine Fassadenerneuerung zeigen.'),
    'Kontrollplan, Vergleichsrechnung und ein Serviceangebot für die Kundschaft.',
    ('Ausbildungsbetrieb', 'Das Serviceangebot kann im Ausbildungsbetrieb als Anregung vorgestellt werden. Ob es angeboten wird, entscheidet der Betrieb.'),
    (['Tabellenbuch'], ['Fotos gepflegter und vernachlässigter Fassaden', 'Beispielwerte für Kosten und Intervalle (von der Lehrkraft zu prüfen)']),
    [
        fv('Eine Fassade braucht nach dem Anstrich jahrzehntelang nichts.', 'Witterung, Verschmutzung und kleine Risse wirken laufend. Rechtzeitige Kontrolle und Überholung verhindern größere Schäden.'),
        fv('Wartungsangebote sind nur ein Verkaufstrick.', 'Regelmäßige Wartung kann über die Nutzungsdauer Material, Arbeit und Kosten sparen. Das lässt sich mit einer Vergleichsrechnung prüfen.'),
    ],
    ('Ein Kunde fragt, warum er nach fünf Jahren eine Kontrolle bezahlen soll, obwohl die Fassade noch gut aussieht. Was antworten Sie?',
     'Kleine Schäden wie Risse an Anschlüssen oder beginnender Befall sind früh günstig zu beheben, später drohen Feuchteschäden, Gerüst und Erneuerung. Gute Antworten nennen ein konkretes Beispiel.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden beurteilen Entwicklungen über eine lange Nutzungsdauer.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen kurzfristige und langfristige Kosten ab.')],
)

DAEMMSTOFFE = idee(
    'Dämmstoffe nach Wärmeleitfähigkeit, Brandverhalten und Entsorgung vergleichen',
    'Die Lernenden vergleichen für ein Wärmedämmverbundsystem drei Dämmstoffe (zum Beispiel expandiertes Polystyrol, Mineralwolle, Holzfaser). Sie werten Wärmeleitfähigkeit, Brandverhalten, Herstellung, Verarbeitung und Entsorgung aus, berechnen die nötige Dämmstoffdicke für einen Zielwert und begründen eine Auswahl.',
    '2 UE', [6, 7], [7, 12, 13], ['Dämmstoffe nach Eigenschaften und Nachhaltigkeit vergleichen'],
    'Welchen Dämmstoff wählt die Klasse, wenn das Haus warm bleiben, sicher sein und der Stoff später nicht zum Problem werden soll?',
    [
        'Die Lernenden vergleichen drei Dämmstoffe nach technologischen Eigenschaften und Nachhaltigkeit.',
        'Die Lernenden berechnen die Dämmstoffdicke für einen vorgegebenen U-Wert.',
        'Die Lernenden begründen eine Auswahl mit mindestens drei Kriterien.',
    ],
    [
        'Ich kann die Wärmeleitfähigkeit aus dem Datenblatt ablesen und deuten.',
        'Ich kann die nötige Dämmstoffdicke berechnen.',
        'Ich kann erklären, warum die Entsorgung bei der Auswahl zählt.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft legt drei Dämmstoffproben auf den Tisch. Frage: Welche würden Sie für Ihr eigenes Haus nehmen, und warum?'),
        ph('Kennwerte', 25, 'Partnerarbeit', 'Die Paare werten Produktdatenblätter aus: Wärmeleitfähigkeit, Baustoffklasse, Rohdichte, Feuchteverhalten, Hinweise zu Herstellung und Entsorgung. Sie tragen die Werte in eine Tabelle ein.'),
        ph('Rechnung', 25, 'Partnerarbeit', 'Die Paare berechnen für eine Bestandswand die Dämmstoffdicke, mit der ein vorgegebener U-Wert erreicht wird, für alle drei Stoffe.'),
        ph('Bewertung', 25, 'Gruppenarbeit', 'Die Gruppen gewichten die Kriterien für zwei Fälle (Einfamilienhaus, Mehrfamilienhaus mit höheren Anforderungen an den Brandschutz) und begründen ihre Wahl. Unterschiedliche begründete Entscheidungen bleiben stehen.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren ihre Wahl für einen Fall mit drei Gründen.'),
    ],
    ('Rechnung', 'Gehen die Paare von der richtigen Wärmeleitfähigkeit aus (Bemessungswert)?', 'Bei Unklarheit gemeinsam im Datenblatt den Bemessungswert markieren.'),
    'Vergleichstabelle, Dickenberechnung und begründete Dämmstoffwahl für zwei Fälle.',
    None,
    (['Dämmstoffproben', 'Tabellenbuch'], ['Produktdatenblätter dreier Dämmstoffe (aktuelle Fassung)', 'Wandaufbau einer Bestandswand']),
    [
        fv('Der Dämmstoff mit der geringsten Wärmeleitfähigkeit ist immer der beste.', 'Die Wärmeleitfähigkeit ist ein Kriterium. Brandverhalten, Feuchteverhalten, Herstellung, Verarbeitung und Entsorgung gehören ebenso zur Auswahl.'),
        fv('Dämmstoffe lassen sich nach dem Rückbau einfach wiederverwenden.', 'Verklebte und verputzte Dämmstoffe lassen sich oft nur schwer trennen. Die spätere Entsorgung sollte bei der Planung bedacht werden.'),
    ],
    ('Für ein Mehrfamilienhaus wird ein Wärmedämmverbundsystem geplant. Nennen Sie zwei Kriterien, die Sie hier besonders gewichten, und begründen Sie.',
     'Brandverhalten (Schutz der Bewohner, Anforderungen an Brandriegel), Wärmeleitfähigkeit (Dicke und Wohnfläche), Entsorgung beim späteren Rückbau, Schallschutz. Gute Antworten begründen die Gewichtung mit dem Gebäude.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Bauphysik, Brandschutz und Umweltwirkung.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden gewichten Kriterien für unterschiedliche Fälle.')],
)

DAEMMBERATUNG = idee(
    'Kundschaft zu einer Wärmedämmmaßnahme nach den drei Dimensionen der Nachhaltigkeit beraten',
    'Die Lernenden bereiten ein Beratungsgespräch für die Dämmung eines Mehrfamilienhauses vor. Sie schätzen mit Beispielwerten die Einsparung an Heizenergie und Treibhausgasen ab und berücksichtigen wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte, zum Beispiel Kosten, Belastungen der Bewohner während der Bauzeit und Wohnkomfort.',
    '2 UE', [7], [7, 11, 13], ['Gebäude vor Energieverlust schützen', 'Wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit'],
    'Wie überzeugt die Klasse eine Eigentümergemeinschaft von einer Dämmung, ohne zu übertreiben und ohne die Bewohner zu vergessen?',
    [
        'Die Lernenden schätzen die Einsparung an Heizenergie und Treibhausgasen mit Beispielwerten ab.',
        'Die Lernenden ordnen Argumente der ökologischen, ökonomischen und sozialen Dimension zu.',
        'Die Lernenden führen ein sachliches Beratungsgespräch mit Zahlen, die sie belegen können.',
    ],
    [
        'Ich kann aus U-Werten vor und nach der Dämmung die Wärmeverluste abschätzen.',
        'Ich kann zu jeder Dimension der Nachhaltigkeit ein Argument nennen.',
        'Ich kann im Gespräch sagen, welche Zahlen Beispielwerte sind.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft liest die Fragen einer Eigentümerversammlung vor: Lohnt sich das? Wie laut wird es? Wird es danach schimmeln? Frage: Was muss die Beratung beantworten können?'),
        ph('Abschätzung', 30, 'Partnerarbeit', 'Die Paare berechnen mit vorgegebenen Werten (Wandfläche, U-Wert vor und nach der Dämmung, Gradtagzahl, Emissionsfaktor und Energiepreis als Beispielwerte) die Einsparung an Heizenergie, Kosten und Treibhausgasen pro Jahr.'),
        ph('Argumente', 20, 'Gruppenarbeit', 'Die Gruppen ordnen Argumente und Fragen den drei Dimensionen zu: Energie und Klima, Kosten und Werterhalt, Wohnkomfort, Bauzeit, Lärm und Staub für die Bewohner, Mieterhöhung. Sie markieren offene Fragen, die die Fachplanung klären muss.'),
        ph('Rollenspiel', 20, 'Plenum', 'Zwei Lernende führen das Gespräch mit der Eigentümergemeinschaft (Lehrkraft und Klasse). Die Beobachtenden achten darauf, ob Zahlen erläutert und Grenzen der Beratung genannt werden.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren je ein Argument pro Dimension und eine Frage, die sie an die Fachplanung weitergeben würden.'),
    ],
    ('Abschätzung', 'Kennzeichnen die Paare ihre Ergebnisse als Abschätzung mit Beispielwerten?', 'Wenn nicht, fragen, woher die Zahlen kommen und wer sie im echten Auftrag liefert.'),
    'Abschätzung der Einsparung, Argumentliste nach Dimensionen und ein durchgeführtes Beratungsgespräch.',
    None,
    (['Tabellenbuch, Taschenrechner'], ['Beispielwerte für Flächen, U-Werte, Gradtagzahl, Energiepreis und Emissionsfaktor (von der Lehrkraft zu prüfen)', 'Rollenkarten für die Eigentümergemeinschaft']),
    [
        fv('Eine Dämmung zahlt sich immer in wenigen Jahren aus.', 'Die Amortisation hängt von Ausgangszustand, Energiepreis, Kosten und Förderung ab. Seriöse Beratung nennt Annahmen und Spannbreiten.'),
        fv('Gedämmte Häuser schimmeln, weil sie nicht mehr atmen.', 'Schimmel entsteht durch Feuchte auf kalten Oberflächen. Eine fachgerechte Dämmung erhöht die Oberflächentemperatur innen. Wichtig sind Anschlüsse und Lüften.'),
    ],
    ('Eine Bewohnerin fragt, ob sie während der Dämmarbeiten Nachteile hat. Was sagen Sie?',
     'Gerüst vor den Fenstern, Lärm und Staub zu bestimmten Zeiten, eingeschränkte Lüftung und Belichtung, Dauer der Arbeiten. Dazu, wie der Betrieb Belastungen verringert und informiert. Gute Antworten sind ehrlich und konkret.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Bauphysik, Kosten und soziale Folgen.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden berücksichtigen Zielkonflikte zwischen Kosten, Klima und Bewohnern.')],
)

TAUPUNKT = idee(
    'Taupunkt und Schimmelrisiko bei einer Innendämmung beurteilen',
    'Die Lernenden bestimmen für eine Außenwand mit und ohne Innendämmung die Oberflächentemperatur innen und vergleichen sie mit der Taupunkttemperatur der Raumluft. Sie erklären, wann Schimmel entsteht, wie Anschlüsse und Trennschichten ausgeführt werden müssen und was Bewohner zum Lüften wissen sollten.',
    '2 UE', [7], [3, 11], ['Taupunkt, Schimmel- und Algenbildung'],
    'Wie dämmt die Klasse eine Wand von innen, ohne dass sich dahinter oder an den Ecken Schimmel bildet?',
    [
        'Die Lernenden bestimmen die Taupunkttemperatur aus Raumtemperatur und relativer Luftfeuchte.',
        'Die Lernenden vergleichen die Oberflächentemperatur einer Wand mit und ohne Innendämmung.',
        'Die Lernenden beschreiben Ausführungsdetails und Lüftungshinweise, die Schimmel vorbeugen.',
    ],
    [
        'Ich kann den Taupunkt aus einer Tabelle ablesen.',
        'Ich kann erklären, warum kalte Ecken besonders gefährdet sind.',
        'Ich kann Bewohnern verständlich erklären, wie sie lüften sollen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein Foto einer Raumecke mit Schimmel hinter einem Schrank. Frage: Warum genau dort?'),
        ph('Messung', 20, 'Partnerarbeit', 'Die Paare messen im Klassenraum Temperatur und Luftfeuchte und, wenn vorhanden, mit einem Infrarotthermometer die Oberflächentemperatur an Außenwand, Fensterlaibung und Ecke. Sie bestimmen die Taupunkttemperatur mit einer Tabelle.'),
        ph('Rechnung', 25, 'Partnerarbeit', 'Die Paare berechnen mit vorgegebenen Werten die innere Oberflächentemperatur einer ungedämmten und einer innen gedämmten Wand und vergleichen sie mit dem Taupunkt.'),
        ph('Ausführung', 25, 'Gruppenarbeit', 'Die Gruppen beschreiben mit Herstellerunterlagen, wie Anschlüsse an Decken, Innenwände und Fensterlaibungen bei der Innendämmung ausgeführt werden und welche Rolle diffusionsbremsende Schichten oder kapillaraktive Systeme spielen. Sie formulieren drei Lüftungshinweise für Bewohner.'),
        ph('Sicherung', 10, 'Plenum', 'Die Klasse sammelt die Lüftungshinweise und prüft sie auf Verständlichkeit.'),
    ],
    ('Rechnung', 'Ziehen die Paare die richtigen Schlüsse aus dem Vergleich (Oberfläche wärmer als Taupunkt, kein Tauwasser)?', 'Bei Unsicherheit eine Zahlengerade an die Tafel zeichnen und beide Temperaturen eintragen.'),
    'Messprotokoll, Vergleichsrechnung und Hinweise zu Ausführung und Lüften.',
    None,
    (['Thermometer, Hygrometer', 'Tabellenbuch mit Taupunkttabelle'], ['Infrarotthermometer, falls vorhanden', 'Herstellerunterlagen zu Innendämmsystemen']),
    [
        fv('Schimmel kommt von zu wenig Heizen, nicht von der Wand.', 'Schimmel entsteht, wo feuchte Raumluft auf kalte Oberflächen trifft. Bauteil, Heizen und Lüften wirken zusammen.'),
        fv('Bei einer Innendämmung kann man auf eine Planung der Anschlüsse verzichten.', 'An Anschlüssen entstehen Wärmebrücken. Dort ist das Risiko für Tauwasser besonders hoch, wenn sie nicht fachgerecht ausgeführt werden.'),
    ],
    ('Raumluft 20 Grad bei 60 Prozent relativer Luftfeuchte, Oberfläche in der Ecke 11 Grad. Besteht Tauwassergefahr? Begründen Sie.',
     'Taupunkt bei 20 Grad und 60 Prozent etwa 12 Grad. Die Oberfläche liegt darunter, es fällt Tauwasser aus, Schimmelgefahr. Maßnahmen: Wärmebrücke verringern, lüften, Möbel abrücken.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gesundheitsrisiken durch Schimmel und deren Ursachen.'),
     gk(2, 'gefoerdert', 'Die Lernenden denken die Nutzung des Raums nach der Dämmung mit.')],
)

# ================================================================ Ideen Jgst. 12, fachrichtungsspezifisch

WAERMEBRUECKE = idee(
    'Wärmebrücken an den Anschlüssen einer Vorsatzschale erkennen und vermeiden',
    'Die Lernenden werten Thermografieaufnahmen eines Altbaus aus und erkennen Wärmebrücken an Decken, Fensterlaibungen und Installationen. Sie planen für eine Vorsatzschale mit Dämmung die Anschlussdetails so, dass Wärmebrücken, Undichtheiten und Tauwasser vermieden werden, und erklären die Folgen von Ausführungsfehlern.',
    '2 UE', [6, 10], [7, 13], ['Bauphysik bei Ausbau und Montage: Winddichtigkeit, Wärmebrücken, Hinterlüftung'],
    'Wo geht in einem Raum trotz Dämmung Wärme verloren, und wie verhindert die Klasse das bei der Montage?',
    [
        'Die Lernenden deuten Thermografieaufnahmen und benennen Wärmebrücken.',
        'Die Lernenden planen Anschlussdetails einer Vorsatzschale mit durchgehender Dämm- und Dichtebene.',
        'Die Lernenden erklären die Folgen von Wärmebrücken für Energiebedarf und Bauteil.',
    ],
    [
        'Ich kann auf einer Thermografie Wärmebrücken zeigen.',
        'Ich kann einen Anschluss so zeichnen, dass die Dämmung nicht unterbrochen ist.',
        'Ich kann erklären, warum eine Wärmebrücke zu Schimmel führen kann.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt eine Thermografieaufnahme einer Fassade von außen und eines Raums von innen. Frage: Wo verliert dieses Haus Wärme?'),
        ph('Auswertung', 20, 'Partnerarbeit', 'Die Paare markieren auf ausgedruckten Aufnahmen Wärmebrücken und ordnen sie Ursachen zu (Deckenauflager, Laibung, Rollladenkasten, Steckdosen, fehlende Dämmung).'),
        ph('Detailplanung', 35, 'Gruppenarbeit', 'Die Gruppen zeichnen für eine Vorsatzschale an einer Außenwand die Anschlüsse an Decke, Boden, Innenwand und Fensterlaibung. Sie legen Dämmung, Luftdichtheitsschicht, Installationsebene und Abdichtung der Durchdringungen fest.'),
        ph('Prüfung', 15, 'Plenum', 'Die Gruppen tauschen ihre Zeichnungen und prüfen mit einem Stift, ob Dämm- und Dichtebene ohne Unterbrechung umlaufen (Stiftregel).'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren drei Stellen, an denen sie bei der Montage besonders sorgfältig arbeiten.'),
    ],
    ('Detailplanung', 'Ist die Luftdichtheitsschicht an Steckdosen und Leitungen geschlossen?', 'Wenn nicht, ein Foto einer offenen Durchdringung mit Tauwasserschaden zeigen.'),
    'Ausgewertete Thermografien und geprüfte Anschlussdetails einer Vorsatzschale.',
    None,
    (['Tabellenbuch, Zeichenmaterial'], ['Thermografieaufnahmen eines Altbaus (Beispielbilder)', 'Herstellerunterlagen zu Vorsatzschalen und Luftdichtheitsschichten']),
    [
        fv('Eine kleine Lücke in der Dämmung macht nichts aus.', 'Gerade an kleinen Unterbrechungen kühlt die Oberfläche ab. Es entstehen Wärmeverluste und Tauwasser mit Schimmelgefahr.'),
        fv('Luftdichtheit ist ungesund, weil das Haus nicht atmen kann.', 'Der Luftaustausch geschieht über Lüften. Undichtheiten in der Wand führen feuchte Luft in das Bauteil und verursachen Schäden.'),
    ],
    ('Bei der Montage einer Vorsatzschale wird eine Steckdose ohne Abdichtung der Luftdichtheitsschicht gesetzt. Welche Folgen kann das haben?',
     'Warme, feuchte Raumluft strömt in die Wand, kühlt ab, Tauwasser fällt aus, Schimmel und Schäden an der Dämmung, Wärmeverluste. Abhilfe: luftdichte Dose oder Manschette.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden schätzen Folgen von Ausführungsfehlern für Energiebedarf und Bauteil ab.'),
     gk(3, 'gefoerdert', 'Die Lernenden verbinden Bauphysik und handwerkliche Ausführung.')],
)

MONTAGEERGONOMIE = idee(
    'Deckenmontage von Trockenbauplatten ergonomisch und sicher planen',
    'Die Lernenden planen die Montage einer Unterdecke aus Trockenbauplatten in einem Klassenraum. Sie ermitteln Plattengewichte, vergleichen Arbeitsweisen ohne und mit Plattenheber, planen Gerüst oder Arbeitsbühne, Teamarbeit und Pausen und leiten Maßnahmen zum Arbeits- und Gesundheitsschutz ab.',
    '2 UE', [6], [3, 8], ['Arbeits- und Gesundheitsschutz bei Ausbau und Montage'],
    'Wie montiert die Klasse eine Decke so, dass am Ende des Tages niemand Schmerzen in Schultern oder Rücken hat?',
    [
        'Die Lernenden berechnen Gewichte von Platten und Lasten bei der Deckenmontage.',
        'Die Lernenden vergleichen Arbeitsweisen nach körperlicher Belastung.',
        'Die Lernenden planen Hilfsmittel, Arbeitsorganisation und Schutzmaßnahmen.',
    ],
    [
        'Ich kann das Gewicht einer Platte aus Flächengewicht und Format berechnen.',
        'Ich kann erklären, warum Überkopfarbeit besonders belastet.',
        'Ich kann einen Montageablauf mit Hilfsmitteln und Pausen planen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse hält in Zweiergruppen eine leichte Platte zwei Minuten über Kopf. Frage: Wie fühlt sich das nach 200 Platten an?'),
        ph('Berechnung', 20, 'Partnerarbeit', 'Die Paare berechnen Plattengewichte für verschiedene Formate und Dicken und die Gesamtmasse, die für die Decke gehoben wird.'),
        ph('Vergleich', 25, 'Gruppenarbeit', 'Die Gruppen vergleichen mit Unterlagen der Berufsgenossenschaft Montage zu zweit ohne Hilfsmittel, mit Plattenheber und mit kleineren Formaten. Sie bewerten Belastung von Schultern und Rücken, Zeit und Unfallgefahr.'),
        ph('Ablaufplan', 25, 'Gruppenarbeit', 'Die Gruppen erstellen einen Montageablauf: Gerüst oder Arbeitsbühne, Hilfsmittel, Rollen im Team, Wechsel der Tätigkeiten, Pausen, Schutzbrille beim Überkopfschrauben.'),
        ph('Sicherung', 10, 'Plenum', 'Die Klasse vergleicht die Abläufe und hält gemeinsame Regeln fest.'),
    ],
    ('Vergleich', 'Bewerten die Gruppen die Belastung oder nur die Arbeitszeit?', 'Bei Zeit allein nach Ausfalltagen durch Schulter- und Rückenbeschwerden fragen.'),
    'Gewichtsberechnung, Bewertung der Arbeitsweisen und ein Montageablauf mit Schutzmaßnahmen.',
    None,
    (['Trockenbauplatten der Werkstatt', 'Tabellenbuch'], ['Unterlagen der Berufsgenossenschaft zu Heben, Tragen und Überkopfarbeit (aktuelle Fassung prüfen)', 'Herstellerangaben zu Flächengewichten']),
    [
        fv('Wer stark ist, braucht keinen Plattenheber.', 'Die Belastung entsteht durch Wiederholung und Haltung über viele Jahre. Hilfsmittel schützen auch kräftige Menschen.'),
        fv('Ergonomie kostet nur Zeit.', 'Hilfsmittel und gute Organisation können die Montage beschleunigen und Fehler verringern, weil Platten ruhig und genau gehalten werden.'),
    ],
    ('Eine Decke von 60 Quadratmetern soll an einem Tag zu zweit beplankt werden, ein Plattenheber ist nicht vorhanden. Was schlagen Sie vor?',
     'Plattenheber besorgen oder ausleihen, sonst kleinere Formate, Montage auf zwei Tage verteilen, dritte Person, Tätigkeiten wechseln, Pausen. Gute Antworten begründen mit der Belastung.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen langfristige Gesundheitsrisiken und wägen Maßnahmen ab.'),
     gk(5, 'gefoerdert', 'Das Team plant die Arbeitsteilung gemeinsam.')],
)

EINHAUSUNG = idee(
    'Einhausung und Arbeitsschutz für Strahlarbeiten an einer Stahlbrücke planen',
    'Für die Instandsetzung des Korrosionsschutzes einer Fußgängerbrücke über einen Bach planen die Lernenden Abplanungen und Einhausungen, damit Strahlmittel, Altbeschichtung und Staub nicht in das Gewässer und die Umgebung gelangen. Sie ermitteln die Gefahrstoffbelastungen der Beschäftigten und legen Schutzmaßnahmen fest.',
    '2 UE', [3, 9], [3, 6, 14], ['Umweltschutz mit Abplanungen und Einhausungen', 'Gefahrstoffbelastungen bei Bauten- und Korrosionsschutzarbeiten'],
    'Wie strahlt die Klasse eine Brücke über einem Bach, ohne dass der Bach und die Beschäftigten Schaden nehmen?',
    [
        'Die Lernenden beschreiben die Belastungen beim Strahlen für Umwelt und Beschäftigte.',
        'Die Lernenden planen eine Einhausung mit Unterdruck, Auffangvorrichtung und Entsorgung.',
        'Die Lernenden legen Schutzmaßnahmen für die Beschäftigten fest.',
    ],
    [
        'Ich kann erklären, was beim Strahlen ohne Einhausung in die Umgebung gelangt.',
        'Ich kann den Aufbau einer Einhausung skizzieren.',
        'Ich kann die nötige Schutzausrüstung beim Strahlen nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos einer eingehausten und einer offenen Brückenbaustelle. Frage: Was hält die Plane zurück?'),
        ph('Belastungen', 20, 'Partnerarbeit', 'Die Paare ermitteln, was beim Strahlen freigesetzt wird (Strahlmittel, Rost, Altbeschichtung mit möglichen Schadstoffen, Staub, Lärm) und welche Wege es in die Umgebung nimmt.'),
        ph('Planung', 35, 'Gruppenarbeit', 'Die Gruppen skizzieren eine Einhausung: Gerüst, Planen, Auffangwanne über dem Wasser, Unterdruck mit Filteranlage, Schleuse, Sammlung und Entsorgung des Strahlguts. Dazu legen sie Schutzmaßnahmen für die Beschäftigten fest (Strahlerschutzanzug mit Frischluft, Gehörschutz, Schwarz-Weiß-Bereich).'),
        ph('Prüfung', 15, 'Plenum', 'Die Gruppen stellen vor. Die Klasse prüft, ob alle Wege in die Umgebung geschlossen sind und ob der Schutz der Beschäftigten vollständig ist.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren die drei wichtigsten Schutzmaßnahmen für Umwelt und Mensch.'),
    ],
    ('Planung', 'Ist die Entsorgung des gesammelten Strahlguts geplant?', 'Wenn nicht, fragen, wie viele Säcke nach einem Tag gefüllt sind und wohin sie gehen.'),
    'Skizze einer Einhausung mit Schutzmaßnahmen für Umwelt und Beschäftigte.',
    None,
    (['Fotos von Brückenbaustellen'], ['Unterlagen der Berufsgenossenschaft zum Strahlen (aktuelle Fassung prüfen)', 'Herstellerunterlagen zu Strahl- und Filteranlagen']),
    [
        fv('Strahlsand ist Sand und kann liegen bleiben.', 'Gebrauchtes Strahlmittel enthält abgetragene Altbeschichtung und Rost. Es wird gesammelt und nach Untersuchung entsorgt.'),
        fv('Die Einhausung schützt vor allem die Anwohner, nicht die Beschäftigten.', 'In der Einhausung ist die Staubbelastung hoch. Deshalb brauchen die Beschäftigten Atemschutz mit Frischluft und eine Trennung von Schwarz- und Weißbereich.'),
    ],
    ('Bei einer Brückenbaustelle reißt die Plane über dem Wasser ein. Was tun Sie?',
     'Strahlarbeiten sofort unterbrechen, Plane instand setzen, Auffangvorrichtung prüfen, Vorfall melden. Gute Antworten nennen, dass kein Strahlgut ins Wasser gelangen darf.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken für Gewässer und Gesundheit und planen Schutzmaßnahmen.'),
     gk(3, 'gefoerdert', 'Die Lernenden verbinden Technik, Arbeitsschutz und Umweltschutz.')],
)

SCHUTZDAUER = idee(
    'Korrosionsschutzsystem nach Schutzdauer und Lebenszykluskosten wählen',
    'Für ein Stahltragwerk in einer stark belasteten Umgebung vergleichen die Lernenden ein Beschichtungssystem, eine Feuerverzinkung und ein Duplexsystem. Sie berücksichtigen Korrosivitätskategorie, Schutzdauer, Instandhaltungsintervalle sowie wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte und beraten den Bauherrn.',
    '2 UE', [3, 9], [9, 12], ['Schutzdauer und Instandhaltung von Bauwerken', 'Wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit'],
    'Wie schützt die Klasse ein Stahlbauwerk so, dass es Jahrzehnte hält und dabei möglichst wenig Material und Instandhaltung braucht?',
    [
        'Die Lernenden ordnen einem Standort eine Korrosivitätskategorie zu.',
        'Die Lernenden vergleichen drei Schutzsysteme nach Schutzdauer und Lebenszykluskosten.',
        'Die Lernenden beziehen Instandhaltung, Sperrungen und Umweltwirkung in die Beratung ein.',
    ],
    [
        'Ich kann erklären, was eine Korrosivitätskategorie aussagt.',
        'Ich kann zwei Systeme über 40 Jahre vergleichen.',
        'Ich kann erklären, warum eine seltene Instandsetzung auch den Nutzern dient.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft beschreibt ein Lärmschutzwand-Tragwerk an einer Autobahn. Frage: Wie oft möchte der Betreiber hier mit Gerüst und Sperrung anrücken?'),
        ph('Einordnung', 20, 'Partnerarbeit', 'Die Paare ordnen den Standort mit einer Übersicht einer Korrosivitätskategorie zu und lesen für drei Systeme die Schutzdauer aus Unterlagen ab.'),
        ph('Lebenszyklus', 30, 'Gruppenarbeit', 'Die Gruppen berechnen mit Beispielwerten die Aufwendungen über 40 Jahre: Erstschutz, Instandsetzungen, Gerüst, Sperrungen. Sie notieren Materialeinsatz und Abfall bei jeder Instandsetzung.'),
        ph('Beratung', 20, 'Plenum', 'Die Gruppen beraten den Bauherrn (Lehrkraft) und begründen ihre Empfehlung mit wirtschaftlichen, umweltverträglichen und sozialen Gesichtspunkten (Sperrungen, Arbeitsbelastung, Sicherheit).'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle halten die Empfehlung mit drei Gründen fest.'),
    ],
    ('Lebenszyklus', 'Rechnen die Gruppen die Kosten der Sperrungen und des Gerüsts mit?', 'Wenn nicht, nach dem größten Kostenblock einer Instandsetzung an einer Autobahn fragen.'),
    'Lebenszyklusvergleich dreier Systeme und eine begründete Empfehlung.',
    None,
    (['Tabellenbuch'], ['Übersicht der Korrosivitätskategorien und Schutzdauern (aktuelle Norm prüfen)', 'Beispielwerte für Kosten (von der Lehrkraft zu prüfen)']),
    [
        fv('Verzinkter Stahl rostet nie.', 'Auch Zink wird langsam abgetragen. Die Schutzdauer hängt von der Belastung ab, ein Duplexsystem verlängert sie.'),
        fv('Die günstigste Erstbeschichtung spart dem Bauherrn Geld.', 'Häufigere Instandsetzungen mit Gerüst und Sperrungen können über die Nutzungsdauer deutlich teurer sein.'),
    ],
    ('Ein Stahlgeländer an einer Brücke über einer Bahnlinie soll geschützt werden. Warum kann hier ein System mit langer Schutzdauer sinnvoll sein?',
     'Instandsetzung erfordert Sperrungen des Bahnverkehrs und aufwendige Sicherung, hohe Kosten je Einsatz, Belastungen für Beschäftigte und Nutzer. Ein langlebiges System verringert die Zahl der Einsätze.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden beurteilen Entwicklungen über die Nutzungsdauer eines Bauwerks.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Kosten, Material und Belastungen ab.')],
)

SANIERUNGSKONZEPT = idee(
    'Energetisches Instandsetzungskonzept für ein Einfamilienhaus der 1960er Jahre entwickeln',
    'Die Lernenden analysieren ein Einfamilienhaus aus den 1960er Jahren mit Plänen, Fotos und Messwerten. Sie erfassen energetische Mängel, vergleichen eine Außendämmung mit einer Innendämmung für die straßenseitige Fassade mit Stuckelementen und entwickeln ein Konzept, das Energieeinsparung, Gestaltung, Kosten und Nachhaltigkeit verbindet.',
    '2 UE', [10, 11], [7, 11, 13], ['Energetische Instandsetzung auf gesetzlicher Grundlage', 'Gesichtspunkte der Nachhaltigkeit bei der energetischen Instandsetzung'],
    'Wie macht die Klasse ein altes Haus energiesparend, ohne sein Gesicht zur Straße zu verlieren?',
    [
        'Die Lernenden erfassen energetische Mängel eines Gebäudes aus Messungen und Unterlagen.',
        'Die Lernenden vergleichen Außen- und Innendämmung für eine gestaltete Fassade.',
        'Die Lernenden entwickeln und präsentieren ein Instandsetzungskonzept mit Begründung.',
    ],
    [
        'Ich kann aus Thermografie und Bauteilaufbau die größten Schwachstellen nennen.',
        'Ich kann Vor- und Nachteile von Außen- und Innendämmung erklären.',
        'Ich kann ein Konzept mit Energie, Gestaltung und Kosten begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt das Haus mit Stuckfassade zur Straße und schlichter Rückseite sowie eine Thermografie. Frage: Wo würden Sie anfangen?'),
        ph('Analyse', 20, 'Partnerarbeit', 'Die Paare erfassen Mängel (Außenwand, Fenster, Rollladenkästen, Sockel, Dachboden) und ordnen sie nach Wärmeverlust und Aufwand. Sie notieren, welche gesetzlichen Anforderungen bei der Maßnahme gelten (Recherche in der aktuellen Fassung, Lehrkraft prüft).'),
        ph('Konzept', 35, 'Gruppenarbeit', 'Die Gruppen entwickeln ein Konzept: Außendämmung an der Rückseite, Innendämmung oder Wärmedämmputz an der Straßenseite oder eine andere begründete Lösung. Sie berücksichtigen Sockel und erdberührende Bauteile, Anschlüsse, Materialwahl und Entsorgung.'),
        ph('Präsentation', 15, 'Plenum', 'Die Gruppen stellen ihr Konzept vor und begründen es mit Energieeinsparung, Gestaltung, Kosten und Nachhaltigkeit. Unterschiedliche Lösungen bleiben nebeneinander stehen.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren die drei Maßnahmen ihres Konzepts mit Reihenfolge.'),
    ],
    ('Konzept', 'Wird die Gestaltung der Straßenfassade ebenso ernst genommen wie die Energie?', 'Wenn nicht, die Rolle der Eigentümerin einnehmen, die den Stuck ihrer Großeltern erhalten möchte.'),
    'Mängelanalyse und ein begründetes energetisches Instandsetzungskonzept.',
    None,
    (['Tabellenbuch'], ['Pläne, Fotos und Thermografie eines Beispielhauses', 'Herstellerunterlagen zu Außendämmung, Innendämmung und Wärmedämmputz', 'aktuelle gesetzliche Anforderungen an Bestandsgebäude (von der Lehrkraft zu prüfen)']),
    [
        fv('Energetisch sanieren heißt, alles mit Dämmplatten einzupacken.', 'Je nach Bauteil, Gestaltung und Bauphysik kommen Außendämmung, Innendämmung, Wärmedämmputz oder System- und Fertigelemente in Frage.'),
        fv('Bei einer Innendämmung ist die Fassade energetisch gelöst und alles andere egal.', 'Innendämmung erfordert sorgfältige Planung der Anschlüsse und der Feuchte. Fenster, Dach und Sockel wirken mit.'),
    ],
    ('Die Eigentümer möchten die Straßenfassade mit Stuck erhalten, aber Heizkosten sparen. Nennen Sie zwei mögliche Maßnahmen und je eine Bedingung.',
     'Innendämmung (Anschlüsse und Feuchte planen), Wärmedämmputz (geringere Dämmwirkung, Gestaltung bleibt erhalten), Dämmung von Rückseite, Dach und Kellerdecke (keine Wirkung auf Straßenseite, aber hohe Einsparung). Gute Antworten nennen die Bedingung.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Bauphysik, Gestaltung und Kosten.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden berücksichtigen den Zielkonflikt zwischen Energieeinsparung und Erhalt der Gestaltung.')],
)

WDVSRUECKBAU = idee(
    'Rückbau und Entsorgung eines alten Wärmedämmverbundsystems planen',
    'Vor einer energetischen Instandsetzung muss ein altes Wärmedämmverbundsystem entfernt werden. Die Lernenden ermitteln Schichten und Materialien, klären mögliche Schadstoffe und Entsorgungswege, planen Arbeitsschutz und Trennung der Stoffe und vergleichen für die neue Dämmung Systeme, die sich später leichter zurückbauen lassen.',
    '2 UE', [10], [3, 12], ['Arbeitsschutz- und Entsorgungsvorschriften bei der energetischen Instandsetzung'],
    'Was passiert mit der alten Dämmung, und wie plant die Klasse die neue so, dass der nächste Rückbau leichter wird?',
    [
        'Die Lernenden beschreiben den Schichtaufbau eines Wärmedämmverbundsystems.',
        'Die Lernenden planen Arbeitsschutz, Trennung und Entsorgung beim Rückbau.',
        'Die Lernenden vergleichen Befestigungsarten nach ihrer späteren Rückbaubarkeit.',
    ],
    [
        'Ich kann die Schichten eines Wärmedämmverbundsystems benennen.',
        'Ich kann erklären, warum vor dem Rückbau Schadstoffe geklärt werden.',
        'Ich kann zwei Systeme nach Rückbaubarkeit vergleichen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt einen Schnitt durch ein altes Wärmedämmverbundsystem. Frage: Wie bekommt man diese Schichten wieder auseinander?'),
        ph('Analyse', 20, 'Partnerarbeit', 'Die Paare benennen die Schichten (Kleber, Dämmstoff, Dübel, Armierung, Oberputz, Anstrich) und ermitteln mit Hinweisen der Lehrkraft, welche Schadstoffe in älteren Systemen vorkommen können und wer sie untersucht.'),
        ph('Rückbauplan', 30, 'Gruppenarbeit', 'Die Gruppen planen den Rückbau: Untersuchung, Staubminimierung, Schutzausrüstung, Trennung von Dämmstoff, Putz und Dübeln, Sammelbehälter, Entsorgungsnachweis.'),
        ph('Vergleich', 20, 'Gruppenarbeit', 'Die Gruppen vergleichen für die neue Dämmung verklebte, gedübelte und mechanisch befestigte Systeme sowie vorgehängte Fassaden nach Rückbaubarkeit, Kosten und Dämmwirkung.'),
        ph('Sicherung', 10, 'Plenum', 'Die Klasse hält in einer Übersicht fest, welche Planungsentscheidungen den späteren Rückbau erleichtern.'),
    ],
    ('Rückbauplan', 'Ist vor Beginn eine Untersuchung auf Schadstoffe vorgesehen?', 'Wenn nicht, fragen, woran man einem Dämmstoff ansehen könnte, ob er Schadstoffe enthält.'),
    'Rückbauplan mit Arbeitsschutz und Entsorgung und ein Vergleich neuer Systeme nach Rückbaubarkeit.',
    None,
    (['Schnittmodell oder Foto eines Wärmedämmverbundsystems'], ['Hinweise zu Schadstoffen in älteren Dämmsystemen und zu Entsorgungswegen (aktuelle Regelung prüfen)', 'Herstellerunterlagen zu Befestigungsarten']),
    [
        fv('Alte Dämmplatten können einfach in den Bauschutt.', 'Dämmstoffe werden getrennt erfasst, manche ältere Stoffe gelten wegen ihrer Inhaltsstoffe als gefährlicher Abfall. Vorher ist eine Untersuchung nötig.'),
        fv('Rückbau ist Sache der nächsten Generation.', 'Wie leicht sich ein System später trennen lässt, entscheidet sich bei der Planung und Ausführung heute.'),
    ],
    ('Ein Kunde fragt, ob er die alte Dämmung belassen und einfach eine neue darüberkleben kann. Was klären Sie?',
     'Tragfähigkeit und Zustand des Altsystems, Brandschutz der Gesamtdicke, Anschlüsse an Fenster und Dach, Zulassung für Aufdopplung, spätere Entsorgung des Mehrschichtaufbaus. Gute Antworten nennen die Aufdopplung als mögliche Lösung unter Bedingungen.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden denken den späteren Rückbau bei der Planung mit.'),
     gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken durch Schadstoffe beim Rückbau.')],
)

RAUMAUSSTATTUNG = idee(
    'Boden- und Wandbeläge für einen Büroraum über den Lebenszyklus auswählen',
    'Für die Neugestaltung eines Büros vergleichen die Lernenden zwei Gestaltungskonzepte mit unterschiedlichen Boden- und Wandbelägen. Sie bewerten Gestaltung, Herkunft der Rohstoffe, Emissionen, Haltbarkeit, Pflege, Rückbau und Kosten und stellen der Kundschaft ein Konzept vor, das wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte verbindet.',
    '2 UE', [8], [3, 12], ['Gesichtspunkte der Nachhaltigkeit bei Produkten, Waren und Ausführungen'],
    'Wie gestaltet die Klasse ein Büro, das schön aussieht, gesund ist und dessen Beläge lange halten?',
    [
        'Die Lernenden vergleichen Boden- und Wandbeläge nach Gestaltung und Lebenszyklus.',
        'Die Lernenden werten Produktinformationen zu Rohstoffen, Emissionen und Rücknahme aus.',
        'Die Lernenden stellen ein begründetes Gestaltungskonzept vor.',
    ],
    [
        'Ich kann für einen Belag Rohstoff, Nutzungsdauer und Entsorgung nennen.',
        'Ich kann erklären, warum Pflege und Haltbarkeit zur Nachhaltigkeit gehören.',
        'Ich kann mein Konzept mit Gestaltung und Nachhaltigkeit begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt zwei Moodboards für dasselbe Büro. Frage: Welches würden Sie wählen, und was wissen Sie noch nicht?'),
        ph('Recherche', 30, 'Partnerarbeit', 'Die Paare werten für je zwei Beläge Produktinformationen aus: Rohstoffe, Emissionen, Nutzungsklasse, Pflege, Nutzungsdauer, Rücknahme oder Entsorgung, Preis als Beispielwert.'),
        ph('Konzept', 25, 'Gruppenarbeit', 'Die Gruppen entwickeln ein Gestaltungskonzept mit Farb- und Materialplan und begründen ihre Belagswahl. Sie prüfen, ob die gewünschte Raumwirkung erreicht wird.'),
        ph('Präsentation', 15, 'Plenum', 'Die Gruppen präsentieren der Kundschaft (Lehrkraft) und gehen auf Rückfragen zu Kosten und Haltbarkeit ein.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren für ihr Konzept die zwei wichtigsten Argumente.'),
    ],
    ('Recherche', 'Berücksichtigen die Paare die Nutzungsdauer und nicht nur den Preis pro Quadratmeter?', 'Wenn nicht, die Kosten pro Jahr der Nutzung berechnen lassen.'),
    'Vergleich der Beläge, ein Farb- und Materialplan und ein präsentiertes Gestaltungskonzept.',
    None,
    (['Musterkollektionen von Belägen'], ['Produktinformationen der Hersteller (aktuelle Fassung)', 'Moodboards oder Fotos', 'Grundriss eines Büros']),
    [
        fv('Natürliche Materialien sind immer nachhaltiger.', 'Auch natürliche Materialien unterscheiden sich in Herkunft, Haltbarkeit, Pflege und Entsorgung. Es kommt auf den ganzen Lebenszyklus an.'),
        fv('Nachhaltige Gestaltung sieht immer gleich aus.', 'Nachhaltigkeit beschränkt die Gestaltung nicht auf einen Stil. Farben, Muster und Strukturen bleiben frei wählbar.'),
    ],
    ('Eine Kundin möchte für ein stark genutztes Büro den günstigsten Teppichboden. Was geben Sie zu bedenken?',
     'Nutzungsklasse und Haltbarkeit, Kosten pro Jahr der Nutzung, Pflegeaufwand, Emissionen, Rücknahme oder Entsorgung. Gute Antworten schlagen eine begründete Alternative vor, ohne den Wunsch abzuwerten.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Gestaltung, Gesundheit, Kosten und Umwelt.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Preis, Haltbarkeit und Gestaltung ab.')],
)

LEITSYSTEM = idee(
    'Leit- und Orientierungssystem für ein öffentliches Gebäude gestalten',
    'Die Lernenden gestalten für ein Gebäude mit Publikumsverkehr, zum Beispiel die eigene Schule oder ein Rathaus, ein Leit- und Orientierungssystem aus Farben, Schriften und Symbolen. Sie beachten Lesbarkeit, Kontraste und verständliche Symbole, damit sich auch Menschen mit Einschränkungen oder ohne Deutschkenntnisse zurechtfinden.',
    '2 UE', [8], [10, 11], ['Kommunikative Gestaltung und Raumwirkung'],
    'Wie gestaltet die Klasse Wegweiser, die alle Menschen verstehen, auch wer schlecht sieht oder kein Deutsch liest?',
    [
        'Die Lernenden analysieren ein bestehendes Leitsystem nach Lesbarkeit und Verständlichkeit.',
        'Die Lernenden wählen Schriften, Kontraste und Symbole für ein Leitsystem aus.',
        'Die Lernenden entwerfen ein Leitsystem für einen Gebäudeabschnitt.',
    ],
    [
        'Ich kann erklären, was eine Schrift gut lesbar macht.',
        'Ich kann Symbole auswählen, die ohne Sprache verständlich sind.',
        'Ich kann einen Entwurf mit Farbe, Schrift und Symbol begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse sucht im Schulhaus einen Raum mit Hilfe der vorhandenen Beschilderung und berichtet, wo sie gezögert hat.'),
        ph('Analyse', 20, 'Partnerarbeit', 'Die Paare bewerten Fotos vorhandener Schilder nach Schriftgröße, Schriftart, Kontrast, Symbolen, Anbringungshöhe und Einheitlichkeit.'),
        ph('Entwurf', 35, 'Gruppenarbeit', 'Die Gruppen entwerfen manuell oder digital ein Leitsystem für einen Gebäudeabschnitt: Farbcodes für Bereiche, Schriftwahl, Symbole, Platzierung. Sie prüfen den Entwurf auf Hell-Dunkel-Kontrast und Lesbarkeit aus Entfernung.'),
        ph('Test', 15, 'Plenum', 'Andere Gruppen testen die Entwürfe: Raum finden aus 5 Metern Entfernung, mit milchiger Brille, ohne die Schrift zu lesen.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren drei Regeln für gut lesbare Beschriftungen.'),
    ],
    ('Entwurf', 'Kommen die Symbole ohne Text aus?', 'Wenn nicht, den Entwurf jemandem zeigen lassen, der den Text abdeckt.'),
    'Analyse vorhandener Schilder und ein getesteter Entwurf eines Leitsystems.',
    ('Schulleitung', 'Der Entwurf wird der Schulleitung als Vorschlag für eine bessere Beschilderung vorgestellt. Ob er umgesetzt wird, entscheidet die Schule.'),
    (['Zeichenmaterial oder Gestaltungssoftware', 'Farbkarten mit Hellbezugswerten'], ['Fotos der Beschilderung im Schulhaus', 'milchige Folie oder Simulationsbrille', 'Grundriss eines Gebäudeabschnitts']),
    [
        fv('Eine schöne Zierschrift wirkt hochwertiger und ist deshalb besser.', 'Für Leitsysteme zählt die Lesbarkeit. Klare Schriften mit eindeutigen Buchstabenformen werden schneller erkannt.'),
        fv('Farbcodes allein reichen für die Orientierung.', 'Farbe sollte nie die einzige Information sein. Symbole, Schrift und Kontrast ergänzen sie, damit auch Menschen mit Farbsehschwäche sich zurechtfinden.'),
    ],
    ('Ein Rathaus möchte die Bereiche mit Rot und Grün kennzeichnen. Was raten Sie?',
     'Farben mit deutlich unterschiedlicher Helligkeit wählen, zusätzlich Symbole und Schrift verwenden, weil Rot und Grün bei Farbsehschwäche schwer zu unterscheiden sind. Gute Antworten nennen eine Ergänzung.'),
    [gk(11, 'gefoerdert', 'Die Lernenden gestalten für Menschen mit Einschränkungen und ohne Deutschkenntnisse.'),
     gk(5, 'gefoerdert', 'Die Gruppen testen ihre Entwürfe gegenseitig.')],
)

# ================================================================ Ideen Fachrichtung Kirchenmalerei und Denkmalpflege

HISTPIGMENTE = idee(
    'Gefahrenpotential historischer Pigmente und Bindemittel einschätzen',
    'Die Lernenden ordnen historische Pigmente und Bindemittel (zum Beispiel Bleiweiß, Zinnober, Grünspan, Kalk, Kasein, Leinöl) nach Epoche und Verwendung und ermitteln ihr Gefahrenpotential. Sie planen Schutzmaßnahmen für das Herstellen historischer Rezepturen und für das Arbeiten an Altbeständen und vergleichen mit heutigen Ersatzstoffen.',
    '2 UE', [1, 5], [3, 8], ['Gefahrenpotentiale historischer und moderner Werkstoffe'],
    'Welche Gefahren stecken in den Farben der alten Meister, und wie arbeitet die Klasse damit sicher?',
    [
        'Die Lernenden ordnen historische Pigmente und Bindemittel zeitlich und stilistisch ein.',
        'Die Lernenden ermitteln das Gefahrenpotential mit Sicherheitsdatenblättern und Fachliteratur.',
        'Die Lernenden planen Schutzmaßnahmen und prüfen den Einsatz von Ersatzstoffen.',
    ],
    [
        'Ich kann drei historische Pigmente mit ihrem Gefahrenpotential nennen.',
        'Ich kann Schutzmaßnahmen für das Anreiben von Pigmenten festlegen.',
        'Ich kann abwägen, wann ein Ersatzstoff für die Denkmalpflege vertretbar ist.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt eine Pigmentsammlung oder Fotos davon. Frage: Welche dieser Farben würden Sie ohne Handschuhe anfassen?'),
        ph('Recherche', 30, 'Partnerarbeit', 'Die Paare erstellen für je zwei Pigmente oder Bindemittel einen Steckbrief: Herkunft, Epoche, typische Verwendung, Gefahrenpotential, Schutzmaßnahmen, heutiger Ersatzstoff.'),
        ph('Austausch', 20, 'Gruppenarbeit', 'In Gruppen ordnen die Lernenden die Steckbriefe auf einer Zeitleiste und markieren die Stoffe mit hohem Gefahrenpotential.'),
        ph('Abwägung', 20, 'Plenum', 'Die Klasse diskutiert: Wann verlangt die Denkmalpflege den historischen Stoff, wann ist ein Ersatzstoff vertretbar? Welche Schutzmaßnahmen sind beim Abnehmen alter Fassungen nötig?'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren Schutzmaßnahmen für das Anreiben von Pigmentpulver.'),
    ],
    ('Recherche', 'Unterscheiden die Paare zwischen dem Pulver beim Anreiben und der fertigen, gebundenen Farbe?', 'Wenn nicht, fragen, in welchem Zustand der Stoff in die Lunge gelangen kann.'),
    'Steckbriefe auf einer Zeitleiste und Schutzmaßnahmen für das Arbeiten mit historischen Stoffen.',
    None,
    (['Pigmentsammlung oder Fotos', 'Fachliteratur zu historischen Maltechniken'], ['Sicherheitsdatenblätter historischer Pigmente (aktuelle Fassung)', 'Vorlage Steckbrief']),
    [
        fv('Historische Farben sind Naturstoffe und deshalb harmlos.', 'Viele historische Pigmente enthalten Blei, Quecksilber, Arsen oder Kupfer und sind giftig, besonders als Pulver.'),
        fv('An alten Fassungen gibt es keine Gefahr mehr, weil sie längst trocken sind.', 'Beim Schleifen, Abnehmen oder Reinigen alter Fassungen werden Stoffe als Staub oder gelöst wieder freigesetzt.'),
    ],
    ('Für die Rekonstruktion einer barocken Fassung soll Bleiweiß angerieben werden. Welche Schutzmaßnahmen treffen Sie?',
     'Prüfen, ob ein Ersatzstoff denkmalpflegerisch vertretbar ist, sonst staubarm arbeiten (angeteigt statt Pulver), Absaugung, Atemschutz, Handschuhe, nicht essen und trinken am Arbeitsplatz, Reste als gefährlichen Abfall entsorgen.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken historischer Stoffe und wägen Maßnahmen ab.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden berücksichtigen den Zielkonflikt zwischen Werktreue und Gesundheitsschutz.')],
)

KALKFARBE = idee(
    'Kalk- und Kaseinfarbe nach historischer Rezeptur mit einer modernen Innenfarbe vergleichen',
    'Die Lernenden stellen eine Kalkfarbe und eine Kaseinfarbe nach historischen Rezepturen her und vergleichen sie an Musterflächen mit einer modernen Dispersionsfarbe. Sie bewerten Inhaltsstoffe, Herstellung, Verarbeitung, Wirkung auf den Untergrund und Belastungen für Umwelt und Gesellschaft und tragen ihre Erfahrungen für den eigenen Aufgabenbereich zusammen.',
    '2 UE', [4, 7], [12, 3], ['Belastungen für Umwelt und Gesellschaft bei wandgebundenen Techniken vermeiden'],
    'Was können alte Rezepturen, was moderne Farben nicht können, und was bedeutet das für Umwelt und Bauwerk?',
    [
        'Die Lernenden stellen Kalk- und Kaseinfarbe nach historischen Rezepturen her.',
        'Die Lernenden vergleichen historische und moderne Farben nach festgelegten Kriterien.',
        'Die Lernenden leiten Hinweise für die Vermeidung von Belastungen im eigenen Aufgabenbereich ab.',
    ],
    [
        'Ich kann eine Kalkfarbe sicher ansetzen.',
        'Ich kann erklären, warum Kalkfarbe auf einem Kalkputz gut haftet und Feuchte aufnehmen kann.',
        'Ich kann Vor- und Nachteile beider Farbarten für einen Auftrag benennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt eine historische Rezeptur und eine Inhaltsangabe einer Dispersionsfarbe. Frage: Was ist bekannt, was nicht?'),
        ph('Herstellung', 30, 'Gruppenarbeit', 'Die Gruppen setzen unter Schutzmaßnahmen (Schutzbrille, Handschuhe beim Kalk) Kalkfarbe und Kaseinfarbe nach Rezeptur an und streichen Musterflächen auf Kalkputzplatten. Eine Fläche erhält Dispersionsfarbe.'),
        ph('Vergleich', 25, 'Gruppenarbeit', 'Die Gruppen vergleichen nach Kriterien: Inhaltsstoffe, Konservierung, Haltbarkeit des Gebindes, Verarbeitung, Deckvermögen, Wirkung auf den Untergrund (Feuchte, Haftung), Reste und Reinigung.'),
        ph('Auswertung', 15, 'Plenum', 'Die Klasse trägt zusammen, wann historische Farben denkmalpflegerisch und bauphysikalisch sinnvoll sind und wie sich Belastungen bei Herstellung und Reinigung vermeiden lassen.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren ihre Rezeptur mit Erfahrungen für die eigene Arbeit.'),
    ],
    ('Herstellung', 'Werden beim Umgang mit Kalk Schutzbrille und Handschuhe getragen?', 'Wenn nicht, sofort unterbrechen und die Gefahr durch Kalk für die Augen erklären.'),
    'Musterflächen, ausgefüllte Vergleichskriterien und eine dokumentierte Rezeptur mit Erfahrungen.',
    None,
    (['Kalkputzplatten', 'Sumpfkalk, Quark oder Kasein, Pigmente', 'Dispersionsfarbe'], ['historische Rezepturen aus Fachliteratur', 'Sicherheitsdatenblatt Kalk (aktuelle Fassung)']),
    [
        fv('Kalkfarbe ist ungefährlich, weil sie natürlich ist.', 'Kalk ist ätzend und kann die Augen schwer schädigen. Beim Ansetzen sind Schutzbrille und Handschuhe nötig.'),
        fv('Moderne Farbe ist auf jedem Untergrund besser.', 'Auf historischen Kalkputzen kann eine wenig durchlässige Beschichtung Feuchte einschließen und Schäden verursachen. Die Wahl hängt vom Untergrund ab.'),
    ],
    ('Ein Pfarrer möchte die Wände einer Dorfkirche mit Kalkputz mit einer günstigen Dispersionsfarbe streichen lassen. Was geben Sie zu bedenken?',
     'Verträglichkeit mit dem Kalkputz, Feuchteverhalten, denkmalpflegerische Vorgaben, spätere Entfernbarkeit, Abstimmung mit der Denkmalpflege. Gute Antworten bieten eine begründete Alternative an.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Materialkunde, Denkmalpflege und Umwelt.'),
     gk(1, 'gefoerdert', 'Die Lernenden nutzen historisches Wissen als Perspektive für heutiges Handeln.')],
)

BLATTGOLD = idee(
    'Materialeinsatz und Herkunft bei der Vergoldung bewerten',
    'Die Lernenden berechnen für die Vergoldung eines Ausstattungsgegenstands den Bedarf an Blattmetall, Poliment und Kreidegrund. Sie vergleichen Blattgold, Schlagmetall und Bronzen nach Wirkung, Haltbarkeit und Verbrauch und informieren sich über Gewinnung und Herkunft von Gold, um wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte in die Beratung einzubeziehen.',
    '2 UE', [9], [8, 12], ['Gesichtspunkte der Nachhaltigkeit bei Mal-, Fass- und Vergoldetechniken'],
    'Wie viel Gold braucht ein Bilderrahmen, woher kommt es, und wie geht die Klasse sparsam und verantwortungsvoll damit um?',
    [
        'Die Lernenden berechnen den Materialbedarf für eine Vergoldung.',
        'Die Lernenden vergleichen Blattgold, Schlagmetall und Bronzen.',
        'Die Lernenden beziehen Herkunft und Gewinnung von Gold in eine Beratung ein.',
    ],
    [
        'Ich kann den Bedarf an Blattgold aus der Fläche berechnen.',
        'Ich kann erklären, warum Schlagmetall anders altert als Blattgold.',
        'Ich kann zwei Folgen des Goldabbaus für Mensch und Umwelt nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein Heftchen Blattgold und ein Stück Schlagmetall. Frage: Was unterscheidet die beiden, und was kostet ein Blatt?'),
        ph('Berechnung', 20, 'Partnerarbeit', 'Die Paare berechnen für einen Rahmen die zu vergoldende Fläche, den Bedarf an Blättern mit Zuschlag für Verluste und den Materialpreis mit Beispielwerten.'),
        ph('Vergleich', 25, 'Gruppenarbeit', 'Die Gruppen vergleichen Blattgold, Schlagmetall und Bronzen nach Wirkung, Alterung, Schutzbedarf, Verbrauch und Eignung für Innen und Außen.'),
        ph('Herkunft', 25, 'Gruppenarbeit', 'Die Gruppen informieren sich mit bereitgestellten Texten über Goldgewinnung (Energie, Chemikalien, Arbeitsbedingungen) und über Recyclinggold und Nachweise der Herkunft. Sie formulieren, was sie Kundinnen und Kunden dazu sagen können.'),
        ph('Sicherung', 10, 'Plenum', 'Die Klasse hält Regeln für einen sparsamen Umgang mit Blattmetall in der Werkstatt fest.'),
    ],
    ('Berechnung', 'Berücksichtigen die Paare einen Zuschlag für Verluste beim Anschießen?', 'Wenn nicht, nach Erfahrungen aus der Werkstatt fragen, wie viele Blätter verloren gehen.'),
    'Materialberechnung, Vergleich der Blattmetalle und Hinweise für Beratung und Werkstatt.',
    None,
    (['Blattgold, Schlagmetall, Bronzen der Werkstatt'], ['Beispielwerte für Preise (von der Lehrkraft zu prüfen)', 'Texte zu Goldgewinnung und Recyclinggold (von der Lehrkraft ausgewählt)']),
    [
        fv('Blattgold ist so dünn, dass der Verbrauch keine Rolle spielt.', 'Das einzelne Blatt ist dünn, die Gewinnung des Goldes erfordert aber viel Energie und Gestein. Sparsamer Umgang und Wiederverwendung von Resten zählen.'),
        fv('Schlagmetall ist einfach billiges Gold.', 'Schlagmetall ist eine Kupfer-Zink-Legierung. Es oxidiert und muss geschützt werden. Die Wahl hängt von Wirkung, Ort und Anspruch ab.'),
    ],
    ('Eine Kirchengemeinde möchte ein Altarelement neu vergolden lassen und fragt nach der Herkunft des Goldes. Was antworten Sie?',
     'Herkunft beim Lieferanten erfragen, Recyclinggold oder Gold mit Herkunftsnachweis anbieten, sparsamer Einsatz, Wiederverwendung von Resten. Gute Antworten sind sachlich und versprechen nichts, was nicht belegbar ist.'),
    [gk(1, 'gefoerdert', 'Die Lernenden beziehen weltweite Folgen der Goldgewinnung ein.'),
     gk(12, 'gefoerdert', 'Die Lernenden bedenken Arbeitsbedingungen anderer Menschen bei ihrer Materialwahl.')],
)

DENKMALFASSUNG = idee(
    'Rekonstruktion oder Reproduktion einer Raumfassung nach denkmalpflegerischen Grundsätzen abwägen',
    'An einem Fallbeispiel einer historischen Raumfassung mit teilweise erhaltenem Bestand wägen die Lernenden ab, ob rekonstruiert, reproduziert oder nur gesichert wird. Sie lernen denkmalpflegerische Grundsätze kennen, planen die Dokumentation und begründen ihr Vorgehen gegenüber Eigentümern und Denkmalpflege.',
    '2 UE', [9, 10], [11], ['Verantwortung gegenüber historischen Bauwerken und Objekten'],
    'Wie viel Neues verträgt ein altes Bauwerk, und wer entscheidet darüber?',
    [
        'Die Lernenden unterscheiden Sicherung, Rekonstruktion und Reproduktion.',
        'Die Lernenden wägen das Vorgehen an einem Fallbeispiel nach denkmalpflegerischen Grundsätzen ab.',
        'Die Lernenden planen eine Dokumentation in Schrift, Zeichnung und Foto.',
    ],
    [
        'Ich kann die drei Begriffe an einem Beispiel erklären.',
        'Ich kann begründen, warum Bestand Vorrang vor Neuem hat.',
        'Ich kann eine Dokumentation so anlegen, dass Spätere sie nachvollziehen können.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt zwei Fotos derselben Kapelle: vor und nach einer umfassenden Neubemalung. Frage: Ist das noch dieselbe Kapelle?'),
        ph('Begriffe', 20, 'Partnerarbeit', 'Die Paare erarbeiten mit einem Fachtext die Begriffe Sicherung, Konservierung, Restaurierung, Rekonstruktion und Reproduktion und ordnen Beispiele zu.'),
        ph('Fallbeispiel', 30, 'Gruppenarbeit', 'Die Gruppen erhalten den Befund einer Raumfassung (Fotos, Befundbericht, Wünsche der Eigentümer) und erarbeiten einen Vorschlag: Was wird gesichert, was ergänzt, was neu gefasst? Sie begründen mit Bestand, Nutzung und Wirkung des Raums.'),
        ph('Abstimmung', 20, 'Plenum', 'Die Gruppen stellen ihre Vorschläge in einer Abstimmungsrunde mit Eigentümer, Denkmalpflege und Betrieb vor (Rollen). Die Klasse beobachtet, wie unterschiedliche Interessen ausgeglichen werden.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren, was in die Dokumentation ihres Vorschlags gehört.'),
    ],
    ('Fallbeispiel', 'Unterscheiden die Gruppen zwischen nachgewiesenem Befund und Vermutung?', 'Wenn nicht, im Befundbericht markieren lassen, was belegt ist und was nicht.'),
    'Begriffsübersicht, begründeter Vorschlag für das Fallbeispiel und Gliederung einer Dokumentation.',
    None,
    (['Fachliteratur zur Denkmalpflege'], ['Fotos und Befundbericht einer Raumfassung (Beispiel)', 'Rollenkarten für Eigentümer, Denkmalpflege und Betrieb']),
    [
        fv('Denkmalpflege heißt, alles wieder wie neu aussehen zu lassen.', 'Denkmalpflege erhält vorrangig den überlieferten Bestand. Ergänzungen bleiben erkennbar und werden dokumentiert.'),
        fv('Was der Eigentümer bezahlt, darf er bestimmen.', 'Bei Baudenkmälern stimmen Eigentümer, Denkmalpflege und Betrieb das Vorgehen ab, weil das Denkmal auch für die Allgemeinheit erhalten wird.'),
    ],
    ('In einer Kirche ist ein Ornamentfries nur zur Hälfte erhalten. Die Gemeinde wünscht einen vollständigen Fries. Welche Möglichkeiten gibt es?',
     'Bestand sichern und konservieren, fehlende Teile nach Befund ergänzen und erkennbar lassen, Reproduktion an anderer Stelle, Abstimmung mit der Denkmalpflege, Dokumentation. Gute Antworten nennen den Vorrang des Bestands.'),
    [gk(9, 'gefoerdert', 'Die Lernenden reflektieren ihr Leitbild vom Umgang mit historischer Substanz.'),
     gk(6, 'gefoerdert', 'Die Lernenden erleben eine Abstimmung zwischen unterschiedlichen Beteiligten.')],
)

LOESEMITTELGEL = idee(
    'Reinigungs- und Lösemittelgemische für eine Fassungsabnahme nach Wirkung, Gesundheit und Umwelt auswählen',
    'Für die Abnahme einer Übermalung auf einer historischen Fassung vergleichen die Lernenden Lösemittelgemische, Gele und wässrige Reinigungssysteme. Sie wählen das Verfahren mit der geringsten Wirkung, die zum Ziel führt, prüfen es an einer Probefläche und berücksichtigen wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte sowie den Arbeitsschutz.',
    '2 UE', [9, 11], [3, 12], ['Gesichtspunkte der Nachhaltigkeit bei Reinigungs- und Lösemittelgemischen'],
    'Wie entfernt die Klasse eine spätere Übermalung, ohne die Originalfassung, die eigene Gesundheit und die Umwelt zu schädigen?',
    [
        'Die Lernenden unterscheiden Lösemittelgemische, Gele und wässrige Systeme nach Wirkung.',
        'Die Lernenden planen eine Probefläche mit steigender Wirkung der Mittel.',
        'Die Lernenden legen Arbeitsschutz, Lüftung und Entsorgung fest.',
    ],
    [
        'Ich kann erklären, warum zuerst das mildeste Mittel geprüft wird.',
        'Ich kann erklären, warum ein Gel weniger Lösemittel freisetzt.',
        'Ich kann die Schutzmaßnahmen für das gewählte Mittel nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt eine Probetafel mit Originalfassung und Übermalung. Frage: Womit beginnen Sie, und woran merken Sie, dass es zu viel ist?'),
        ph('Erarbeitung', 25, 'Partnerarbeit', 'Die Paare ordnen mit Fachliteratur und Sicherheitsdatenblättern Reinigungssysteme nach Wirkung und Gefährdung: wässrige Lösungen, milde Lösemittel, Gemische, gelförmige Systeme mit verringerter Verdunstung.'),
        ph('Probefläche', 30, 'Gruppenarbeit', 'Die Gruppen planen und, wo möglich, erproben an Probetafeln eine Reihe von Testfeldern mit steigender Wirkung. Sie dokumentieren Wirkung, Einwirkzeit und Rückstände.'),
        ph('Schutz', 15, 'Plenum', 'Die Klasse legt für das gewählte Mittel Lüftung, Absaugung, Schutzausrüstung, Mengen und Entsorgung der Reste und Tupfer fest.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren die Reihenfolge der Testfelder und die Schutzmaßnahmen.'),
    ],
    ('Probefläche', 'Beginnen die Gruppen mit dem mildesten System?', 'Wenn nicht, fragen, was mit der Originalfassung geschieht, wenn das stärkste Mittel zuerst wirkt.'),
    'Dokumentierte Testfelder, begründete Auswahl des Reinigungssystems und festgelegte Schutzmaßnahmen.',
    None,
    (['Probetafeln mit Übermalung', 'Wattestäbchen und Tupfer'], ['Fachliteratur zu Reinigungssystemen', 'Sicherheitsdatenblätter der Mittel (aktuelle Fassung)']),
    [
        fv('Ein stärkeres Lösemittel spart Zeit und ist deshalb besser.', 'Zu starke Mittel können die Originalfassung angreifen. Das mildeste wirksame Mittel schont Bestand, Gesundheit und Umwelt.'),
        fv('Bei kleinen Mengen braucht man keinen Atemschutz.', 'Auch kleine Mengen verdunsten in die Atemluft, besonders bei langer Arbeit über Kopf. Lüftung, Absaugung und Gele verringern die Belastung.'),
    ],
    ('Eine Übermalung lässt sich mit Wasser nicht lösen. Wie gehen Sie weiter vor?',
     'Testfelder mit schrittweise stärkeren Mitteln anlegen, zuerst milde Lösemittel, dann Gemische oder Gele, Wirkung und Rückstände dokumentieren, Arbeitsschutz und Entsorgung beachten, Ergebnis mit der Denkmalpflege abstimmen.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden wägen Risiken für Bestand, Gesundheit und Umwelt ab.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden berücksichtigen den Zielkonflikt zwischen Wirkung und Schonung.')],
)

INSTANDHALTUNGSEMPFEHLUNG = idee(
    'Instandhaltungsempfehlung für eine restaurierte Kirchenausstattung verfassen',
    'Nach Abschluss einer Instandsetzung formulieren die Lernenden für Eigentümer und Nutzer eine Instandhaltungsempfehlung. Sie beschreiben Raumklima, Reinigung, Kontrolle und Intervalle so, dass die restaurierte Substanz lange erhalten bleibt, und berücksichtigen die Nutzung des Raums durch die Gemeinde.',
    '2 UE', [9, 11], [11, 12], ['Erhalt historischer Substanz und Instandhaltungsintervalle'],
    'Wie sorgt die Klasse dafür, dass eine restaurierte Ausstattung auch in 30 Jahren noch erhalten ist?',
    [
        'Die Lernenden beschreiben Einflüsse von Raumklima und Nutzung auf historische Fassungen.',
        'Die Lernenden legen Kontrollen, Reinigung und Intervalle fest.',
        'Die Lernenden verfassen eine verständliche Instandhaltungsempfehlung für Laien.',
    ],
    [
        'Ich kann erklären, warum schwankende Luftfeuchte Fassungen schädigt.',
        'Ich kann Reinigungshinweise für Laien formulieren.',
        'Ich kann Intervalle für Kontrollen begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos von Fassungsschäden durch Heizung, Kerzenruß und Feuchte. Frage: Was hätte die Gemeinde anders machen können?'),
        ph('Ursachen', 20, 'Partnerarbeit', 'Die Paare ordnen Schäden Ursachen zu: Heizen im Winter, Kondensat, Kerzenruß, Staub, Reinigung mit ungeeigneten Mitteln, Berührung.'),
        ph('Empfehlung', 35, 'Gruppenarbeit', 'Die Gruppen verfassen eine Instandhaltungsempfehlung: Raumklima (Heizverhalten, Lüften), Reinigung (Mittel, wer darf was), Kontrollen und Intervalle, Ansprechpartner. Sie verwenden Fachbegriffe nur mit Erklärung.'),
        ph('Prüfung', 15, 'Plenum', 'Eine Gruppe liest vor, die anderen nehmen die Rolle des Mesners oder der Mesnerin ein und fragen nach, was unklar ist.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle überarbeiten einen Abschnitt nach den Rückfragen.'),
    ],
    ('Empfehlung', 'Ist die Empfehlung für Laien verständlich?', 'Wenn nicht, jeden Fachbegriff markieren lassen und eine Erklärung in einem Satz ergänzen.'),
    'Eine verständliche Instandhaltungsempfehlung mit Intervallen und Ansprechpartnern.',
    ('Eigentümer', 'Die Empfehlung kann im Ausbildungsbetrieb als Vorlage für die Übergabe an Kirchengemeinden oder andere Eigentümer angeboten werden. Ob sie genutzt wird, entscheidet der Betrieb.'),
    (['Fachliteratur zu Raumklima und Denkmalpflege'], ['Fotos von Fassungsschäden', 'Gliederung einer Instandhaltungsempfehlung']),
    [
        fv('Nach der Restaurierung ist das Objekt für lange Zeit sicher.', 'Raumklima, Nutzung und Reinigung wirken weiter. Ohne Pflege und Kontrolle entstehen neue Schäden.'),
        fv('Warm heizen schützt die Ausstattung vor Feuchte.', 'Starkes Aufheizen trocknet Holz und Fassungen aus und führt zu Rissen. Gleichmäßige Bedingungen sind schonender.'),
    ],
    ('Eine Gemeinde heizt ihre Kirche nur zum Gottesdienst schnell auf 20 Grad. Welche Empfehlung geben Sie?',
     'Langsam und weniger stark heizen, Grundtemperatur halten, Luftfeuchte beobachten, nicht direkt auf Ausstattung blasen. Begründung: Schwankungen von Temperatur und Feuchte schädigen Holz und Fassungen.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden denken die Entwicklung des Objekts über Jahrzehnte voraus.'),
     gk(10, 'gefoerdert', 'Die Lernenden verfassen eigenständig eine Empfehlung für Dritte.')],
)

# ================================================================ Lernfelder


def lf(nr, titel, jgst, fach, stunden, fpl, fundstelle, kompetenz, bezuege, ideen, hinweis=''):
    return {'nr': nr, 'titel': titel, 'jgst': jgst, 'fach': fach, 'stunden': stunden, 'fpl': fpl,
            'fundstelle': fundstelle, 'kompetenz': kompetenz, 'bezuege': bezuege, 'ideen': ideen, 'hinweis': hinweis}


LF_GEMEINSAM = [
    lf(1, 'Oberflächen vorbereiten und beschichten', '10', 'ob', 70, 20, 'LPR S. 21',
       'Arbeitsplätze nach Gefährdungspotential einrichten und sicher nutzen, Untergrundvorbereitung, Beschichtungsaufbau und Applikationsverfahren planen, Persönliche Schutzausrüstung festlegen, Abklebe- und Abdeckarbeiten ausführen, Oberflächen erstbeschichten und die Oberflächenqualität kontrollieren.',
       [
           bz('explizit', 'Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft', 'Dabei beachten sie Möglichkeiten zur Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft im eigenen Aufgabenbereich (Entsorgung, Reinigen von Werkzeugen).', S(21, 'Absatz 5'), [6, 12], zitat=True),
           bz('direkt', 'Gefährdungen am Arbeitsplatz und Persönliche Schutzausrüstung', 'Die Lernenden analysieren den Arbeitsplatz nach seinem Gefährdungspotential (Gefahrstoffe, Ordnung am Arbeitsplatz, Betriebsanweisungen, Umgang mit elektrischem Strom) und legen die notwendige Persönliche Schutzausrüstung fest.', S(21, 'Absatz 2 und 3'), [3, 8]),
       ],
       [WERKZEUGREINIGUNG, GEFAHRSTOFF]),
    lf(2, 'Nichtmetallische Untergründe bearbeiten und beschichten', '10', 'ub', 70, 20, 'LPR S. 23',
       'Wechselwirkungen zwischen nichtmetallischen Untergründen und Beschichtungsstoffen erfassen, Arbeitsschritte zur Beseitigung von Untergrundmängeln planen, ein Beschichtungssystem auswählen, Flächen und Materialbedarf berechnen, beschichten, Ergebnisse kontrollieren und auf Pflegeanleitungen hinweisen.',
       [
           bz('explizit', 'Maßnahmen zum Arbeits- und Umweltschutz bei der Untergrundvorbereitung', 'Sie listen die Werkzeuge und Materialen auf, legen ihre Persönliche Schutzausrüstung fest und ergreifen Maßnahmen zum Arbeits- und Umweltschutz.', S(23, 'Absatz 4'), [3, 12], zitat=True),
       ],
       [SCHLEIFSTAUB]),
    lf(3, 'Metallische Untergründe bearbeiten und beschichten', '10', 'ub', 70, 20, 'LPR S. 24',
       'Wechselwirkungen zwischen metallischen Untergründen und Beschichtung erfassen (Umgebungsbedingungen, Korrosionsarten), Reinigungs- und Entrostungsverfahren und Applikation planen, Kennwerte auch aus fremdsprachigen Merkblättern ermitteln, Ein- und Mehrkomponentensysteme verarbeiten und die Qualität mit Schichtdicken- und Haftungsprüfungen kontrollieren.',
       [
           bz('explizit', 'Transport, Lagerung und Entsorgung gefährlicher Abfälle', 'Sie führen den Auftrag unter Beachtung der Arbeitsschutzvorschriften und des Umweltschutzes aus (Transport, Lagerung und Entsorgung von gefährlichen Abfällen).', S(24, 'Absatz 5'), [6, 12], zitat=True),
           bz('indirekt', 'Korrosion und Korrosionsschutz für eine lange Nutzungsdauer', 'Die Lernenden erfassen die Wechselwirkungen zwischen metallischen Untergründen (Umgebungsbedingungen, Korrosionsarten und -produkte) und der Beschichtung. Daran lässt sich zeigen, wie ein passender Korrosionsschutz die Nutzungsdauer verlängert und Material spart.', S(24, 'Absatz 2'), [9, 12]),
       ],
       [GEFAEHRLICHEABFAELLE, KORROSIONSSCHUTZ]),
    lf(4, 'Oberflächen gestalten', '10', 'ob', 70, 20, 'LPR S. 22',
       'Gestaltung nach den Grundsätzen der Farb- und Formgestaltung planen, Muster anlegen und mit der Kundschaft abstimmen, Farbtöne mischen, Übertragungstechniken anwenden, Oberflächen durch Beschichten und Kleben gestalten, manuell und digital entwerfen und Entwurf und Ausführung beurteilen.',
       [
           bz('explizit', 'Umwelt-, Gesundheits- und Arbeitsschutz bei Gestaltungsarbeiten', 'Sie berücksichtigen ökonomische und fertigungstechnische Möglichkeiten und beachten bei der Ausführung den Umwelt-, Gesundheits- und Arbeitsschutz.', S(22, 'Absatz 5'), [3, 12], zitat=True),
       ],
       [EMISSIONSARM],
       'Im Rahmenlehrplan Lernfeld 4. Die LPR ordnet es dem Fach Oberflächenbearbeitung zu und führt es in der Übersicht nach Lernfeld 1 (LPR S. 14). Die Lernfelder 1 bis 4 sind so gestaltet, dass eine gemeinsame Beschulung mit Fahrzeuglackiererinnen und Fahrzeuglackierern möglich ist (LPR S. 20).'),
    lf(5, 'Überholungs- und Erneuerungsbeschichtungen ausführen', '11', 'ob', 80, 24, 'LPR S. 25',
       'Zustand vorhandener Beschichtungen mit baustellenüblichen Prüfverfahren beurteilen, Instandhaltungsmaßnahmen ableiten, Untergrundvorbereitung, Holz- und Korrosionsschutz und Beschichtung planen, Aufmaß und Kosten berechnen, im Team ausführen und die Kundschaft über Pflege, Wartung und Instandhaltungsintervalle informieren.',
       [
           bz('explizit', 'Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich', 'Sie planen die Untergrundvorbereitung […], vorbeugende Schutzmaßnahmen (Holz- und Korrosionsschutz) und Beschichtungsarbeiten […] und entwickeln Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich.', S(25, 'Absatz 3'), [12], zitat=True),
           bz('explizit', 'Umweltschutz bei Stäuben, Gasen, Dämpfen, Lärm und Abwässern', 'Sie führen den Auftrag unter Beachtung der Arbeitsschutzvorschriften und des Umweltschutzes aus (Stäube, Gase, Dämpfe, Lärm, Abwässer).', S(25, 'Absatz 5'), [3, 6, 12], zitat=True),
           bz('indirekt', 'Pflege, Wartung und Instandhaltungsintervalle', 'Die Lernenden informieren die Kundschaft über Pflege, Wartung und Instandhaltungsintervalle. Rechtzeitige Pflege und Überholung verlängern die Nutzungsdauer von Beschichtung und Bauteil.', S(25, 'Absatz 7'), [12]),
       ],
       [UEBERHOLUNG, ENTSCHICHTUNG],
       'Findet der Unterricht als Einzeltagesunterricht statt, wird ein Lernfeld des Fachs Oberflächenbearbeitung der Jahrgangsstufe 11 bereits in der Jahrgangsstufe 10 unterrichtet (LPR S. 19 f.).'),
    lf(6, 'Trockenbauelemente verarbeiten', '11', 'tp', 60, 18, 'LPR S. 27',
       'Auftragssituation mit Grundrissen, Schnitten und Verlegeplänen analysieren, Unterkonstruktionen, Materialien und Montageregeln ermitteln, Bauart und Qualitätsstufe der Verspachtelung festlegen, Aufmaß und Kosten berechnen, Transport, Lagerung und Entsorgung festlegen und Bauelemente unter Beachtung des Brand-, Schall- und Feuchteschutzes montieren.',
       [
           bz('explizit', 'Transport, Lagerung, Entsorgung und Vorschläge für nachhaltiges Handeln', 'Sie erstellen einen Arbeitsablaufplan und legen Maßnahmen zum Transport, Lagerung und Entsorgung der Materialien fest. Dabei entwickeln sie Vorschläge für nachhaltiges Handeln für den eigenen Arbeitsbereich.', S(27, 'Absatz 4'), [12], zitat=True),
           bz('indirekt', 'Brand-, Schall- und Feuchteschutz für die Nutzenden', 'Die Lernenden montieren die Bauteile unter Beachtung des Brand-, Schall- und Feuchteschutzes und analysieren dazu die Nutzung der Räume. Daran lässt sich der Schutz von Gesundheit und Sicherheit der Menschen im Gebäude anschließen.', S(27, 'Absatz 2 und 5'), [3, 11]),
       ],
       [TROCKENBAURESTE, SCHALLSCHUTZ]),
    lf(7, 'Putzoberflächen erstellen und instand setzen', '11', 'tp', 60, 18, 'LPR S. 28',
       'Putze nach technischen und optischen Eigenschaften vergleichen, Untergründe auf Mängel und Eignung prüfen, Leistungen anderer Gewerke beurteilen, Putzverfahren und Instandsetzungsmaßnahmen auswählen, die Baustelle sichern, Putze verarbeiten und Oberflächen strukturieren, Witterungs- und Klimabedingungen berücksichtigen und Abfälle vermeiden.',
       [
           bz('explizit', 'Abfallvermeidung, Wiederverwertung und ökologisch verantwortliches Reinigen', 'Sie vermeiden Abfälle und führen Stoffe und Materialien einer umweltschonenden Wiederverwertung oder Entsorgung zu. Sie handeln beim Reinigen der Arbeitsmittel ökologisch verantwortlich.', S(28, 'Absatz 5'), [6, 12], zitat=True),
           bz('direkt', 'Staubminimierung, Klimatisierung und Persönliche Schutzausrüstung', 'Die Lernenden nutzen Gerüste und Personenaufnahmemittel, verwenden Anlagen zur Klimatisierung und Staubminimierung, setzen ihre Persönliche Schutzausrüstung ein und beachten die Betriebsanweisungen.', S(28, 'Absatz 5'), [3, 8]),
           bz('indirekt', 'Witterungs- und Klimabedingungen bei der Ausführung', 'Sie berücksichtigen Witterungs- und Klimabedingungen bei der Durchführung der Arbeiten. Daran lässt sich die Anpassung an zunehmende Hitze und Starkregen für Material und Beschäftigte anschließen.', S(28, 'Absatz 5'), [13, 8]),
       ],
       [PUTZREINIGUNG, HITZEBAUSTELLE]),
    lf(8, 'Oberflächen bekleiden und gestalten', '11', 'ob', 80, 24, 'LPR S. 26',
       'Auftragssituation nach Objektfunktion, vorhandenen Farben und Materialien analysieren, Wandbekleidungen, Klebemittel, pastöse und flüssige Gestaltungsstoffe und Bodenbeläge vergleichen, Entwürfe nach Form- und Farbenlehre entwickeln, Farbordnungssysteme nutzen, Schriften und Symbole anordnen und Klebe- und Gestaltungsarbeiten ausführen.',
       [
           bz('indirekt', 'Farbpsychologie, Kontraste und Raumwirkung für die Nutzenden', 'Die Lernenden planen die Auftragsausführung unter Beachtung der Form- und Farbenlehre (Kontraste, Farbklänge, Farbharmonie, Farbpsychologie) und ordnen Schriften und Symbole als Kommunikations- und Gestaltungsmittel an. Daran lässt sich eine Gestaltung anschließen, die Orientierung und Teilhabe aller Nutzenden unterstützt.', S(26, 'Absatz 3 und 4'), [3, 10, 11]),
           bz('indirekt', 'Wandbekleidungen, Klebemittel und Bodenbeläge', 'Die Lernenden informieren sich über die Verarbeitung von Wandbekleidungen (Klebemittel, Klebetechniken) und über Bodenbeläge. Emissionen, Rückbau und Entsorgung lassen sich als weitere Auswahlkriterien einbeziehen.', S(26, 'Absatz 2'), [12, 3]),
       ],
       [KONTRAST, WANDBEKLEIDUNG]),
]

# Lernfelder 9 bis 11 für AO, BK, EG und GI. Seiten je Fachrichtung (LF 9, LF 11, LF 10).
SEITEN_9_11 = {'ao': (29, 30, 31), 'bk': (33, 34, 35), 'eg': (38, 39, 40), 'gi': (42, 43, 44)}


def lf_9_11(fr):
    s9, s11, s10 = SEITEN_9_11[fr]
    return [
        lf(9, 'Schutz- und Spezialbeschichtungen ausführen', '12', 'ob', 80, 24, f'LPR S. {s9} f.',
           'Zustand von Stahl- und Betonbauteilen mit baustellenüblichen Prüfverfahren beurteilen, sicherheitsrelevante Anforderungen bei Objekten mit Publikumsverkehr erkennen, Vorbereitung und Korrosionsschutz-, Brandschutz-, Betonschutz- und Bodenbeschichtungen, Markierungen und Sicherheitskennzeichnungen planen und ausführen und die Kundschaft über Nutzung, Pflege und Instandhaltungsintervalle informieren.',
           [
               bz('explizit', 'Belastungen für Umwelt und Gesellschaft vermeiden und Verfahren weiterentwickeln', 'Sie wenden Möglichkeiten zur Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft im eigenen Aufgabenbereich an und tragen zur Weiterentwicklung dieser bei.', S(s9, 'Absatz 5'), [3, 8, 12], zitat=True),
               bz('direkt', 'Sicherheitsanforderungen bei Objekten mit Publikumsverkehr', 'Die Lernenden erkennen die Notwendigkeit besonders sicherheitsrelevanter Anforderungen bei Objekten mit Publikumsverkehr und planen Bodenbeschichtungen, Markierungen und Sicherheitskennzeichnungen.', S(s9, 'Absatz 2 und 3'), [3, 11]),
           ],
           [VORBEREITUNGSVERFAHREN, BODENSICHERHEIT],
           'Die Lernfelder 9 bis 11 sind für die Fachrichtungen Ausbautechnik und Oberflächengestaltung, Bauten- und Korrosionsschutz, Energieeffizienz- und Gestaltungstechnik sowie Gestaltung und Instandhaltung identisch, eine gemeinsame Beschulung ist möglich (LPR S. 19).'),
        lf(10, 'Wärmedämmmaßnahmen ausführen', '12', 'wd', 60, 18, f'LPR S. {s10}',
           'Gebäude durch Wärmedämmmaßnahmen vor Energieverlust schützen: Auftragssituation auf gesetzlicher Grundlage analysieren, klimatische Messungen auswerten, Innen- und Außendämmung mit ihren bauphysikalischen Abhängigkeiten unterscheiden, Dämmstoffe vergleichen, Kundschaft beraten, Dämmsysteme mit Anschlüssen und Fugen ausführen und abnehmen.',
           [
               bz('explizit', 'Gebäude vor Energieverlust schützen', 'Die Schülerinnen und Schüler besitzen die Kompetenz, nach Kundenauftrag Gebäude durch Wärmedämmmaßnahmen vor Energieverlust zu schützen.', S(s10, 'Absatz 1'), [7, 13], zitat=True),
               bz('explizit', 'Dämmstoffe nach Eigenschaften und Nachhaltigkeit vergleichen', 'Sie vergleichen die Dämmmaterialien hinsichtlich ihrer technologischen Eigenschaften und Nachhaltigkeit (Wärmeleitfähigkeit, Brandverhalten, Entsorgung).', S(s10, 'Absatz 3'), [7, 12, 13], zitat=True),
               bz('explizit', 'Wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit', 'Dabei berücksichtigen sie wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit.', S(s10, 'Absatz 6'), [8, 11, 12], zitat=True),
               bz('direkt', 'Taupunkt, Schimmel- und Algenbildung', 'Die Lernenden unterscheiden Innen- von Außendämmung einschließlich der bauphysikalischen Abhängigkeiten (Taupunkt, Schimmel- und Algenbildung). Schimmel in Wohnräumen ist ein Gesundheitsrisiko für die Bewohner.', S(s10, 'Absatz 3'), [3, 11]),
           ],
           [DAEMMSTOFFE, DAEMMBERATUNG, TAUPUNKT]),
        lf(11, 'Fassaden beschichten und gestalten', '12', 'ob', 60, 18, f'LPR S. {s11}',
           'Gebäude nach Baustil, Funktion und Umfeld analysieren, Untergründe prüfen, Schadensbeseitigung und Beschichtung von Holz- und mineralischen Untergründen planen, Fassaden mit Farben, Formen und Strukturen gliedern, vorbeugende Maßnahmen (Holzschutz, Biozide, Hydrophobierung, Verfestigung) auswählen, im Team ausführen und Serviceleistungen anbieten.',
           [
               bz('direkt', 'Biozide, Hydrophobierung und Holzschutz an der Fassade', 'Die Lernenden wählen Beschichtungsstoffe und -systeme unter Beachtung vorbeugender Maßnahmen (Holzschutz, Biozide, Hydrophobierung, Verfestigung) aus. Biozide werden mit der Zeit ausgewaschen und gelangen in Boden und Gewässer.', S(s11, 'Absatz 3'), [6, 15]),
               bz('explizit', 'Arbeits- und Umweltschutz und Serviceleistungen an der Fassade', 'Die Lernenden führen den Auftrag unter Beachtung des Arbeits- und Umweltschutzes aus, bieten Serviceleistungen an (Überholungsbeschichtungen in Intervallen) und entwickeln Maßnahmen zur Optimierung (Verfahren, Wirtschaftlichkeit, Umweltschutz, Arbeitsschutz).', S(s11, 'Absatz 5 und 7'), [8, 12]),
           ],
           [BIOZIDFASSADE, FASSADENSERVICE],
           'Findet der Unterricht als Einzeltagesunterricht statt, wird dieses Lernfeld in der Jahrgangsstufe 11 unterrichtet (LPR S. 20).'),
    ]


LF12 = {
    'ao': lf(12, 'Ausbau- und Montagearbeiten ausführen', '12', 'am', 80, 24, 'LPR S. 32',
             'Ausbau- und Montagearbeiten im Team nach Umgebungsbedingungen und Nutzungsanforderungen planen, bauphysikalische Erfordernisse beachten (Diffusion, Winddichtigkeit, Wärmebrücken, Hinterlüftung), Dämm- und Isolierstoffe und Systemausführungen wählen, Verlegepläne und Detailzeichnungen erstellen, Systemelemente montieren und Untergründe für die weitere Gestaltung herstellen.',
             [
                 bz('direkt', 'Bauphysik bei Ausbau und Montage: Winddichtigkeit, Wärmebrücken, Hinterlüftung', 'Die Lernenden planen Ausbau- und Montagearbeiten unter Beachtung bauphysikalischer Erfordernisse (Diffusion, Winddichtigkeit, Wärmebrücken, Hinterlüftung) und beachten die Regeln des Wärmeschutzes. Vermiedene Wärmebrücken verringern Wärmeverluste und Bauschäden.', S(32, 'Absatz 2 und 4'), [7, 13]),
                 bz('direkt', 'Arbeits- und Gesundheitsschutz bei Ausbau und Montage', 'Sie berücksichtigen die Vorschriften zum Arbeits- und Gesundheitsschutz.', S(32, 'Absatz 4'), [3, 8], zitat=True),
             ],
             [WAERMEBRUECKE, MONTAGEERGONOMIE],
             'Im Rahmenlehrplan Lernfeld 12AO, fachrichtungsspezifisch (LPR S. 19).'),
    'bk': lf(12, 'Bauten- und Korrosionsschutzmaßnahmen ausführen', '12', 'bk', 80, 24, 'LPR S. 36 f.',
             'Zustand komplexer Metall- und Betonkonstruktionen beurteilen, physikalische, chemische und atmosphärische Einflüsse erfassen (Korrosivitätskategorien, Schadensdiagnosen), Schutz- und Instandsetzungsmaßnahmen nach Regelwerken planen, Kundschaft über Systeme im Kontext von Schutzdauer und Beanspruchung beraten, Maßnahmen im Team ausführen, Qualität überwachen und dokumentieren.',
             [
                 bz('explizit', 'Umweltschutz mit Abplanungen und Einhausungen', 'Sie führen den Auftrag unter Beachtung der Arbeitsschutzvorschriften (Gefahrstoffbelastungen und Gefahrenpotentiale bei Bauten- und Korrosionsschutzarbeiten) und des Umweltschutzes (Abplanungen, Einhausungen) aus.', S(36, 'Absatz 5'), [3, 6, 14], zitat=True),
                 bz('explizit', 'Wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit', 'Sie berücksichtigen dabei im Hinblick auf Produkte, Waren und Ausführungen wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit.', S(36, 'Absatz 5'), [8, 12], zitat=True),
                 bz('direkt', 'Gefahrstoffbelastungen bei Bauten- und Korrosionsschutzarbeiten', 'Die Lernenden beachten die Arbeitsschutzvorschriften zu Gefahrstoffbelastungen und Gefahrenpotentialen bei Bauten- und Korrosionsschutzarbeiten und nutzen Anlagen zur Belüftung, Klimatisierung und Strahlanlagen.', S(36, 'Absatz 5'), [3, 8]),
                 bz('indirekt', 'Schutzdauer und Instandhaltung von Bauwerken', 'Die Lernenden beraten über Beschichtungs- und Instandsetzungssysteme im Kontext zur Schutzdauer und Beanspruchung der Objekte und informieren über Instandhaltungsintervalle. Daran lässt sich der langfristige Erhalt von Infrastruktur anschließen.', S(36, 'Absatz 3 und 5'), [9, 11]),
             ],
             [EINHAUSUNG, SCHUTZDAUER],
             'Im Rahmenlehrplan Lernfeld 12BK, fachrichtungsspezifisch (LPR S. 19).'),
    'eg': lf(12, 'Gebäude energetisch instand setzen', '12', 'ei', 80, 24, 'LPR S. 41',
             'Auftragssituation auf gesetzlicher Grundlage analysieren, energetische Mängel durch Prüfungen und Messungen erfassen, Sanierungskonzepte für Innen- und Außendämmung einschließlich Sockelzonen planen, Kundschaft beraten, Konzept nach Herstellervorgaben mit Anschlüssen und Bauteilfugen ausführen und kontrollieren.',
             [
                 bz('direkt', 'Energetische Instandsetzung auf gesetzlicher Grundlage', 'Die Lernenden analysieren den Auftrag auf gesetzlicher Grundlage, erfassen durch Prüfungen und Messungen die energetischen Mängel eines Gebäudes und planen energetische Sanierungskonzepte für Innen- und Außendämmung.', S(41, 'Absatz 2 und 3'), [7, 11, 13]),
                 bz('explizit', 'Gesichtspunkte der Nachhaltigkeit bei der energetischen Instandsetzung', 'Sie berücksichtigen dabei im Hinblick auf Produkte, Waren und Ausführungen wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit.', S(41, 'Absatz 5'), [8, 12], zitat=True),
                 bz('direkt', 'Arbeitsschutz- und Entsorgungsvorschriften bei der energetischen Instandsetzung', 'Sie halten die Arbeitsschutz- und Entsorgungsvorschriften ein.', S(41, 'Absatz 5'), [3, 12], zitat=True),
             ],
             [SANIERUNGSKONZEPT, WDVSRUECKBAU],
             'Im Rahmenlehrplan Lernfeld 12EG, fachrichtungsspezifisch (LPR S. 19).'),
    'gi': lf(12, 'Innenräume bekleiden und gestalten', '12', 'rg', 80, 24, 'LPR S. 45',
             'Konzepte zur Innenraumgestaltung nach Umgebungsbedingungen, Nutzungsanforderungen und Kundenvorstellungen erstellen, Decken-, Wand- und Bodenbeläge, Dekorelemente und dekorative Techniken planen, manuelle und digitale Gestaltungskonzepte, Material- und Verlegepläne erstellen, Beschichtungen, Tapezier-, Klebe-, Verlege- und Spannarbeiten ausführen und Beschriftungen anbringen.',
             [
                 bz('explizit', 'Gesichtspunkte der Nachhaltigkeit bei Produkten, Waren und Ausführungen', 'Sie berücksichtigen dabei im Hinblick auf Produkte, Waren und Ausführungen wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit. Sie beachten die Vorschriften zum Arbeits- und Umweltschutz.', S(45, 'Absatz 5'), [3, 12], zitat=True),
                 bz('indirekt', 'Kommunikative Gestaltung und Raumwirkung', 'Die Lernenden erstellen Konzepte zur Innenraumgestaltung und wenden Mittel zur kommunikativen Gestaltung an (Schriften, Symbole, Beschriftungen). Daran lässt sich eine Gestaltung anschließen, die Orientierung und Teilhabe aller Menschen unterstützt.', S(45, 'Absatz 1 und 2'), [10, 11]),
             ],
             [RAUMAUSSTATTUNG, LEITSYSTEM],
             'Im Rahmenlehrplan Lernfeld 12GI, fachrichtungsspezifisch (LPR S. 19).'),
}

KD = 'In der Fachrichtung Kirchenmalerei und Denkmalpflege werden alle Lernfelder der Jahrgangsstufe 12 fachrichtungsspezifisch unterrichtet (LPR S. 19).'
LF_KD = [
    lf(9, 'Wandgebundene Mal-, Fass- und Vergoldetechniken ausführen', '12', 'mfv', 60, 18, 'LPR S. 46',
       'Wandgebundene Mal-, Fass- und Vergoldetechniken (Fresco- und Seccotechniken) zeitlich und stilistisch einordnen, historische und moderne Werkstoffe auf Eignung und Gefahrenpotential prüfen, Farb- und Materialpläne erstellen, Beschichtungsstoffe nach historischen Rezepturen herstellen, Schablonen und Illusionsmalerei umsetzen und Gestaltungsarbeiten in Putz und Stuck ausführen.',
       [
           bz('explizit', 'Belastungen für Umwelt und Gesellschaft bei wandgebundenen Techniken vermeiden', 'Sie wenden Möglichkeiten zur Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft im eigenen Aufgabenbereich an und tragen zur Weiterentwicklung dieser bei.', S(46, 'Absatz 5'), [12], zitat=True),
           bz('direkt', 'Gefahrenpotentiale historischer und moderner Werkstoffe', 'Die Lernenden unterscheiden historische und moderne Werkstoffe, prüfen sie auf ihre Eignung, erkennen deren Gefahrenpotentiale und informieren sich über Sicherheitsvorkehrungen.', S(46, 'Absatz 2'), [3, 8]),
       ],
       [KALKFARBE, HISTPIGMENTE],
       'Im Rahmenlehrplan Lernfeld 9KD. ' + KD),
    lf(10, 'Nicht wandgebundene Mal-, Fass- und Vergoldetechniken ausführen', '12', 'mfv', 80, 24, 'LPR S. 47',
       'Mal-, Fass- und Vergoldetechniken sowie Pinselschriften an Ausstattungsgegenständen nach kunsthistorischen und objektspezifischen Besonderheiten unterscheiden, Untergründe auch digital prüfen, Gestaltungsentwürfe entwickeln, Kreidegründe, Polimente, Binde- und Überzugsmittel nach historischen Rezepturen herstellen und Mal-, Fass-, Imitations- und Vergoldetechniken anwenden.',
       [
           bz('explizit', 'Gesichtspunkte der Nachhaltigkeit bei Mal-, Fass- und Vergoldetechniken', 'Sie führen die Technik entsprechend dem Umsetzungskonzept aus. Dabei berücksichtigen sie wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit.', S(47, 'Absatz 5'), [8, 12], zitat=True),
       ],
       [BLATTGOLD],
       'Im Rahmenlehrplan Lernfeld 10KD. ' + KD),
    lf(11, 'Rekonstruktionen und Reproduktionen herstellen', '12', 'inst', 60, 18, 'LPR S. 48',
       'Historische Arbeitstechniken zeitlich und stilistisch einordnen, den Beschichtungsaufbau historischer Fassungen bestimmen, Reproduktion und Rekonstruktion unter denkmalpflegerischen Aspekten planen, Ornamente konstruieren, Abformungen und Abgüsse herstellen und Arbeitsprozesse schriftlich, zeichnerisch und fotografisch dokumentieren.',
       [
           bz('direkt', 'Verantwortung gegenüber historischen Bauwerken und Objekten', 'Sie handeln gemäß ihrer beruflichen und gesellschaftlichen Verantwortung respektvoll gegenüber historischen Bauwerken und Objekten.', S(48, 'Absatz 5'), [11], zitat=True),
       ],
       [DENKMALFASSUNG],
       'Im Rahmenlehrplan Lernfeld 11KD. ' + KD),
    lf(12, 'Instandsetzungsmaßnahmen im Rahmen der Denkmalpflege ausführen', '12', 'inst', 80, 24, 'LPR S. 49',
       'Befunduntersuchungen durchführen, Reinigungsverfahren im Hinblick auf die Bewahrung erhaltenswerter Substanz unterscheiden, Instandsetzungskonzepte mit Beteiligten abstimmen, Fassungen und Fassungsträger sichern, festigen, konservieren und restaurieren, Reinigungs- und Lösemittelgemische herstellen, Maßnahmen dokumentieren und über Instandhaltungsintervalle beraten.',
       [
           bz('explizit', 'Gesichtspunkte der Nachhaltigkeit bei Reinigungs- und Lösemittelgemischen', 'Sie stellen Reinigungs- und Lösemittelgemische sowie -gele her, setzen diese ein. Sie berücksichtigen dabei im Hinblick auf Produkte, Waren und Ausführungen wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit.', S(49, 'Absatz 5'), [3, 12], zitat=True),
           bz('direkt', 'Erhalt historischer Substanz und Instandhaltungsintervalle', 'Die Lernenden unterscheiden Reinigungsverfahren im Hinblick auf die Bewahrung erhaltenswerter Substanz, handeln respektvoll gegenüber historischen Bauwerken und beraten die Kundschaft über Instandhaltungsintervalle und Instandhaltungsmaßnahmen.', S(49, 'Absatz 2, 6 und 8'), [11, 12]),
       ],
       [LOESEMITTELGEL, INSTANDHALTUNGSEMPFEHLUNG],
       'Im Rahmenlehrplan Lernfeld 12KD. ' + KD),
]

# ================================================================ Berufe je Fachrichtung

URL_LPR = 'https://www.isb.bayern.de/fileadmin/user_upload/Berufliche_Schulen/Berufsschule/Lehrplan/bs_lpr_maler_und_lackierer.pdf'
URL_RLP = 'https://www.kmk.org/service/servicebereich-berufliche-schulen/downloadbereich-rahmenlehrplaene?tx_fedownloads_single%5Baction%5D=forceDownload&tx_fedownloads_single%5Bcontroller%5D=Downloads&tx_fedownloads_single%5Bdownload%5D=46879&type=150'
QUELLEN = [
    {'art': 'Lehrplanrichtlinien Bayern', 'titel': 'Lehrplanrichtlinien für die Berufsschule, Fachklassen Maler und Lackierer/Malerin und Lackiererin, Jahrgangsstufen 10 bis 12', 'herausgeber': 'ISB München im Auftrag des StMUK', 'stand': '2021-08', 'gueltig_ab': 'Schuljahr 2021/22 (Verfügung vom 20.08.2021)', 'url': URL_LPR, 'kuerzel': 'LPR'},
    {'art': 'Rahmenlehrplan KMK', 'titel': 'Rahmenlehrplan für den Ausbildungsberuf Maler und Lackierer und Malerin und Lackiererin', 'stand': 'Beschluss vom 18.12.2020', 'url': URL_RLP, 'kuerzel': 'RLP'},
    {'art': 'Ausbildungsordnung', 'titel': 'Verordnung über die Berufsausbildung zum Maler und Lackierer und zur Malerin und Lackiererin (Maler- und Lackiererausbildungsverordnung, MalerLackAusbV)', 'stand': 'vom 29.06.2021, BGBl. I S. 2300', 'url': 'https://www.gesetze-im-internet.de/malerlackausbv_2021/', 'kuerzel': 'AO'},
]

FAECHER_ALLE = {
    'ub': 'Untergrundbearbeitung', 'ob': 'Oberflächenbearbeitung', 'tp': 'Trockenbau und Putz', 'wd': 'Wärmedämmmaßnahmen',
    'am': 'Ausbau und Montagearbeiten', 'bk': 'Bauten- und Korrosionsschutz', 'ei': 'Energetische Instandsetzung',
    'rg': 'Raumgestaltung', 'mfv': 'Mal-, Fass- und Vergoldetechniken', 'inst': 'Instandsetzung',
}

FR = {
    'ao': ('maler-lackierer-ausbautechnik', 'Ausbautechnik und Oberflächengestaltung', 'am', 'S. 4 und 5',
           'Schwerpunkt sind Ausbau- und Montagearbeiten, Putz-, Dämm- und Trockenbauarbeiten sowie die Montage von System- und Fertigteilelementen im Innen- und Außenbereich (LPR S. 18).'),
    'bk': ('maler-lackierer-bauten-korrosionsschutz', 'Bauten- und Korrosionsschutz', 'bk', 'S. 6 und 7',
           'Schwerpunkt sind Korrosionsschutz- und Betonschutzmaßnahmen, dazu Brandschutz- und Abdichtungsmaßnahmen, Strahlanlagen, Einhausungen und Abplanungen, Sicherheitskennzeichnungen und Straßenmarkierungen (LPR S. 18).'),
    'eg': ('maler-lackierer-energieeffizienz', 'Energieeffizienz- und Gestaltungstechnik', 'ei', 'S. 8 und 9',
           'Schwerpunkt sind Energieeffizienzmaßnahmen an Innen- und Außenflächen, Wärmedämmverbundsysteme, die Gestaltung von Fassaden und die Montage von System- und Fertigelementen für die energetische Ertüchtigung (LPR S. 18).'),
    'gi': ('maler-lackierer-gestaltung-instandhaltung', 'Gestaltung und Instandhaltung', 'rg', 'S. 10 und 11',
           'Schwerpunkt sind Entwurf und Umsetzung von Konzepten für die Raum- und Fassadengestaltung, Decken-, Wand- und Bodenbeläge, Beschriftungen und Kommunikationsmittel sowie Holz- und Bautenschutz (LPR S. 18).'),
    'kd': ('maler-lackierer-kirchenmalerei', 'Kirchenmalerei und Denkmalpflege', None, 'S. 12 und 13',
           'Schwerpunkt sind Werk- und Beschichtungsstoffe nach historischen Rezepturen, historische und gestalterische Arbeitstechniken, Rekonstruktionen und Reproduktionen sowie Instandsetzungsmaßnahmen im Rahmen der Denkmalpflege (LPR S. 18).'),
}


def stundentafel(fr, fundstelle):
    allg_t = [('Religionslehre', [1, 1, 1]), ('Deutsch', [1, 1, 1]), ('Politik und Gesellschaft', [1, 1, 1])]
    allg_b = [('Religionslehre', [3, 3, 3]), ('Deutsch', [3, 3, 3]), ('Politik und Gesellschaft', [3, 3, 3]), ('Sport', [2, 2, 2])]
    if fr == 'kd':
        fach_t = [('Untergrundbearbeitung', [4, 0, 0]), ('Oberflächenbearbeitung', [6, 3, 0]), ('Trockenbau und Putz', [0, 3, 0]),
                  ('Mal-, Fass- und Vergoldetechniken', [0, 0, 3]), ('Instandsetzung', [0, 0, 3])]
        fach_b = [('Untergrundbearbeitung', [14, 0, 0]), ('Oberflächenbearbeitung', [14, 16, 0]), ('Trockenbau und Putz', [0, 12, 0]),
                  ('Mal-, Fass- und Vergoldetechniken', [0, 0, 14]), ('Instandsetzung', [0, 0, 14])]
    else:
        frf = FAECHER_ALLE[FR[fr][2]]
        fach_t = [('Untergrundbearbeitung', [4, 0, 0]), ('Oberflächenbearbeitung', [6, 3, 2]), ('Trockenbau und Putz', [0, 3, 0]),
                  ('Wärmedämmmaßnahmen', [0, 0, 2]), (frf, [0, 0, 2])]
        fach_b = [('Untergrundbearbeitung', [14, 0, 0]), ('Oberflächenbearbeitung', [14, 16, 14]), ('Trockenbau und Putz', [0, 12, 0]),
                  ('Wärmedämmmaßnahmen', [0, 0, 6]), (frf, [0, 0, 8])]
    z = lambda l: [{'fach': f, 'werte': w} for f, w in l]
    return {
        'fundstelle': f'LPR {fundstelle}',
        'teilzeit': {
            'beschreibung': 'Einzeltagesunterricht, Wochenstunden (Jgst. 10: 1,5 Tage, Jgst. 11 und 12: 1 Tag), 0 heißt: in dieser Jahrgangsstufe nicht unterrichtet. Dazu Wahlunterricht nach BSO.',
            'spalten': ['10', '11', '12'], 'zeilen': z(allg_t + fach_t)},
        'block': {
            'beschreibung': 'Blockunterricht, je 10 Wochen, Wochenstunden, 0 heißt: in dieser Jahrgangsstufe nicht unterrichtet. Dazu Wahlunterricht nach BSO.',
            'spalten': ['10', '11', '12'], 'zeilen': z(allg_b + fach_b)},
    }


UEBERGREIFEND = [
    bz('explizit', 'Mitgestaltung von Arbeitswelt und Gesellschaft in sozialer, ökonomischer und ökologischer Verantwortung', 'Damit werden die Schülerinnen und Schüler zur Erfüllung der spezifischen Aufgaben im Beruf sowie zur Mitgestaltung der Arbeitswelt und der Gesellschaft in sozialer, ökonomischer und ökologischer Verantwortung […] befähigt.', 'LPR S. 2, Bildungs- und Erziehungsauftrag', [4, 8, 12], zitat=True),
    bz('explizit', 'Umweltschutz und Nachhaltigkeit in der Ausbildungsordnung', 'Umweltschutz und Nachhaltigkeit ist eine der fachrichtungsübergreifenden Berufsbildpositionen, die während der gesamten Ausbildung integrativ vermittelt werden. Dazu gehört, Materialien und Energie unter wirtschaftlichen, umweltverträglichen und sozialen Gesichtspunkten der Nachhaltigkeit zu nutzen, Abfälle zu vermeiden und Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich zu entwickeln.', 'AO § 4 Abs. 8 Nr. 3 und Anlage, Abschnitt G, lfd. Nr. 3', [4, 12]),
    bz('explizit', 'Arbeitssicherheit, Gesundheits- und Umweltschutz als durchgängige Ziele', 'Die Förderung und Anwendung von Kompetenzen in den Bereichen Arbeitssicherheit, Gesundheits- und Umweltschutz sind durchgängige Ziele aller Lernfelder.', 'LPR S. 19, Berufsbezogene Vorbemerkungen', [3, 8, 12], zitat=True),
]
UEBERGREIFEND_FR = {
    'eg': bz('explizit', 'Energieeffizienzmaßnahmen als Schwerpunkt der Fachrichtung', 'Die Fachrichtung Energieeffizienz- und Gestaltungstechnik hat ihren Schwerpunkt beim Durchführen von Energieeffizienzmaßnahmen an Innen- und Außenflächen.', 'LPR S. 18, Berufsbezogene Vorbemerkungen', [7, 11, 13]),
    'kd': bz('direkt', 'Erhalt von Baudenkmälern als Schwerpunkt der Fachrichtung', 'Die Fachrichtung Kirchenmalerei und Denkmalpflege hat ihren Schwerpunkt im Herstellen von Werk- und Beschichtungsstoffen nach historischen Rezepturen, in historischen Arbeitstechniken und in Instandsetzungsmaßnahmen im Rahmen der Denkmalpflege. Das trägt zum Schutz des Kulturerbes bei.', 'LPR S. 18, Berufsbezogene Vorbemerkungen', [11]),
    'bk': bz('indirekt', 'Korrosions- und Betonschutz, Sicherheitskennzeichnungen und Straßenmarkierungen', 'Die Fachrichtung Bauten- und Korrosionsschutz führt Korrosionsschutz- und Betonschutzmaßnahmen, Sicherheitskennzeichnungen und Straßenmarkierungen durch. Daran lassen sich der Erhalt von Infrastruktur und die Verkehrssicherheit anschließen.', 'LPR S. 18, Berufsbezogene Vorbemerkungen', [9, 11]),
}


def beruf(fr):
    bid, frname, frfach, st_fund, schwerpunkt = FR[fr]
    if fr == 'kd':
        lfs = copy.deepcopy(LF_GEMEINSAM) + copy.deepcopy(LF_KD)
        ids = ['ub', 'ob', 'tp', 'mfv', 'inst']
        einl_12 = 'In der Jahrgangsstufe 12 folgen vier fachrichtungsspezifische Lernfelder zu Mal-, Fass- und Vergoldetechniken und zur Instandsetzung im Rahmen der Denkmalpflege.'
    else:
        lfs = copy.deepcopy(LF_GEMEINSAM) + copy.deepcopy(lf_9_11(fr)) + [copy.deepcopy(LF12[fr])]
        ids = ['ub', 'ob', 'tp', 'wd', frfach]
        einl_12 = 'In der Jahrgangsstufe 12 lernen die Fachrichtungen Ausbautechnik und Oberflächengestaltung, Bauten- und Korrosionsschutz, Energieeffizienz- und Gestaltungstechnik sowie Gestaltung und Instandhaltung die Lernfelder 9 bis 11 gemeinsam, dazu kommt ein fachrichtungsspezifisches Lernfeld 12. Das Lernfeld Wärmedämmmaßnahmen soll Gebäude ausdrücklich vor Energieverlust schützen und vergleicht Dämmstoffe nach ihrer Nachhaltigkeit.'
    ueb = copy.deepcopy(UEBERGREIFEND) + ([copy.deepcopy(UEBERGREIFEND_FR[fr])] if fr in UEBERGREIFEND_FR else [])
    return {
        'id': bid,
        'name': f'Maler/-in und Lackierer/-in, Fachrichtung {frname}',
        'berufsfeld': 'farbtechnik',
        'dauer_monate': 36,
        'stand': '2026-12-19',
        'quellen': copy.deepcopy(QUELLEN),
        'standardberufsbildposition_nachhaltigkeit': True,
        'jahrgangsstufen': [
            {'id': '10', 'name': 'Jahrgangsstufe 10', 'ausbildungsjahr': '1. Ausbildungsjahr', 'hinweis': 'Die Reihenfolge der Lernfelder innerhalb einer Jahrgangsstufe ist nicht verbindlich (LPR S. 3). Die Lernfelder 1 bis 4 sind für alle Fachrichtungen gleich und lassen eine gemeinsame Beschulung mit Fahrzeuglackiererinnen und Fahrzeuglackierern zu (LPR S. 20).'},
            {'id': '11', 'name': 'Jahrgangsstufe 11', 'ausbildungsjahr': '2. Ausbildungsjahr', 'hinweis': 'Die Lernfelder 1 bis 8 sind vor Teil 1 der gestreckten Abschlussprüfung zu unterrichten (LPR S. 20).'},
            {'id': '12', 'name': 'Jahrgangsstufe 12', 'ausbildungsjahr': '3. Ausbildungsjahr', 'hinweis': KD if fr == 'kd' else 'Die Lernfelder 9 bis 11 sind für die Fachrichtungen AO, BK, EG und GI identisch, nur Lernfeld 12 ist fachrichtungsspezifisch (LPR S. 19).'},
        ],
        'faecher': [{'id': i, 'name': FAECHER_ALLE[i]} for i in ids],
        'stundentafel': stundentafel(fr, st_fund),
        'einleitung': f'Malerinnen und Maler und Lackiererinnen und Lackierer bereiten Untergründe vor, beschichten, gestalten und bekleiden Oberflächen, bauen Trockenbauelemente ein und erstellen Putze. Schwerpunkt der Fachrichtung {frname} {schwerpunkt.removeprefix('Schwerpunkt ')} Die Lernfelder 1 bis 8 der Jahrgangsstufen 10 und 11 sind für alle fünf Fachrichtungen gleich. {einl_12} Arbeitssicherheit, Gesundheits- und Umweltschutz sind durchgängige Ziele aller Lernfelder. Mehrere Lernfelder nennen die Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft, Vorschläge für nachhaltiges Handeln, Abfallvermeidung und wirtschaftliche, umweltverträgliche und soziale Gesichtspunkte der Nachhaltigkeit wörtlich.',
        'uebergreifend': ueb,
        'lernfelder': lfs,
    }


n_b = n_i = 0
for fr in FR:
    b = beruf(fr)
    with open(f'data/berufe/{b["id"]}.json', 'w', encoding='utf8') as h:
        json.dump(b, h, ensure_ascii=False, indent=2)
        h.write('\n')
    print('geschrieben:', b['id'], len(b['lernfelder']), 'Lernfelder')
alle = LF_GEMEINSAM + lf_9_11('ao') + list(LF12.values()) + LF_KD
print(sum(len(l['bezuege']) for l in alle), 'Bezüge,', len({i['titel'] for l in alle for i in l['ideen']}), 'Ideen')
