#!/usr/bin/env python3
"""Erzeugt data/berufe/zimmerer.json (Zimmerer/-in) und data/berufsfelder/bgj-zimmerer-jgst10.json.

Quellen:
- quellen/zimmerer_lpsv-bayern-2026.txt (Lehrplanstrukturvorgabe Fachklassen Ausbaufacharbeiter/-in Schwerpunkt
  Zimmerarbeiten, Zimmerer/-in, Jgst. 11 und 12, Juli 2026, gültig ab Schuljahr 2027/28). Kürzel LPSV.
  Die fachlichen Pflichtfächer tragen in der LPSV keine Nummern. Sie übernehmen die Lernfelder des
  KMK-Rahmenlehrplans unverändert (LPSV S. 6), deshalb tragen sie hier dessen Nummern (RLP LF 7 bis 9, 11 bis 18).
  RLP LF 10 (Leichte Trennwände einziehen) deckt in Bayern das BGJ ab (LPSV S. 11).
- quellen/bgj-bau-holz_lp-bayern-2026.txt (Berufsgrundschuljahr Zimmerer, Jgst. 10). Kürzel LP BGJ.
  LF 1 bis 4 sind gemeinsam mit dem BGJ Holztechnik und werden mit Bezügen und Ideen aus
  data/berufe/bgj-holztechnik.json übernommen (vorher tools/neu/bgj-holztechnik.py ausführen).
  LF 5 bis 9 sind berufsspezifisch und hier erfasst.
- quellen/zimmerer_rlp-kmk-2023.txt (KMK-Rahmenlehrplan Ausbauberufe 2023), verlinkt.
Seitenangaben sind die gedruckten Seitenzahlen. Fundstellen nach den Handlungsschritten der Pflichtfächer
(Analysieren, Informieren, Planen, Durchführen, Beurteilen, Reflektieren).
Aufruf im Hauptordner: python3 tools/neu/zimmerer.py
"""
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from hilfen import bz, ph, gk, fv, idee  # noqa: E402

B = lambda seite, wo: f'LP BGJ S. {seite}, {wo}'
P = lambda seite, wo: f'LPSV S. {seite}, {wo}'

# ================================================================ BGJ Zimmerer, LF 5 bis 9

WANDUWERT = idee(
    'U-Wert einer Holzrahmenbauwand mit verschiedenen Dämmstoffen berechnen',
    'Für eine Außenwand in Holzrahmenbauweise berechnen die Lernenden den U-Wert mit zwei Dämmstoffen (zum Beispiel Holzfaser und Mineralwolle) und vergleichen die Ergebnisse mit einem Zielwert. Sie stellen dazu Rohstoff, Herkunft und Entsorgung der Dämmstoffe gegenüber und begründen eine Auswahl.',
    '2 UE', [4], [7, 12, 13], ['U-Wert und energetischer Standard der Wandkonstruktion', 'Auswahl der Bauprodukte für Wand und Decke'],
    'Mit welchem Wandaufbau hält das Haus über Jahrzehnte die Wärme, und welche Baustoffe wählt die Klasse dafür?',
    [
        'Die Lernenden berechnen den U-Wert eines mehrschichtigen Wandaufbaus mit Gefachanteil.',
        'Die Lernenden vergleichen zwei Dämmstoffe nach Wärmeleitfähigkeit, Rohstoff und Entsorgung.',
        'Die Lernenden begründen eine Materialentscheidung mit mindestens zwei Kriterien.',
    ],
    [
        'Ich kann den U-Wert eines Wandaufbaus Schritt für Schritt berechnen.',
        'Ich kann erklären, warum Holzständer im Gefach den U-Wert verschlechtern.',
        'Ich kann eine Dämmstoffwahl technisch und ökologisch begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt zwei Wandmuster oder Schnitte gleicher Dicke mit unterschiedlichem Dämmstoff. Frage: Welche Wand hält die Wärme besser, und woran lässt sich das berechnen?'),
        ph('Erarbeitung', 35, 'Partnerarbeit', 'Die Paare berechnen mit einem Schichtenblatt (Wärmeleitfähigkeiten als Beispielwerte aus Herstellerangaben) den U-Wert für beide Dämmstoffe, zuerst im Gefach, dann mit dem Holzanteil der Ständer.'),
        ph('Vergleich', 25, 'Gruppenarbeit', 'Die Gruppen ergänzen eine Tabelle: Rohstoff (nachwachsend, mineralisch, erdölbasiert), Herstellung, sommerlicher Wärmeschutz, Verarbeitung, Rückbau und Entsorgung. Grundlage sind Produktdatenblätter, die die Lehrkraft bereitstellt.'),
        ph('Entscheidung', 15, 'Plenum', 'Die Gruppen stellen ihre Wahl vor und begründen sie. Abweichende Entscheidungen bleiben nebeneinander stehen, wenn sie begründet sind.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren den Rechenweg und ihre Begründung im Heft.'),
    ],
    ('Erarbeitung', 'Haben die Paare die Wärmeübergangswiderstände innen und außen berücksichtigt?', 'Fehlen sie, am Schichtenblatt gemeinsam die erste und letzte Zeile ergänzen und den Unterschied im Ergebnis zeigen.'),
    'Berechnete U-Werte für zwei Wandaufbauten und eine begründete Dämmstoffwahl.',
    None,
    (['Taschenrechner', 'Tabellenbuch'], ['Wandmuster oder Schnittzeichnungen', 'Schichtenblatt', 'Produktdatenblätter zweier Dämmstoffe (Beispielwerte, aktuelle Angaben prüfen)']),
    [
        fv('Der dickere Dämmstoff ist immer der bessere.', 'Entscheidend sind Dicke und Wärmeleitfähigkeit zusammen. Dazu kommen Eigenschaften wie Wärmespeicherung, Feuchteverhalten und Entsorgung.'),
        fv('Die Holzständer spielen für den U-Wert keine Rolle.', 'Holz leitet Wärme besser als die meisten Dämmstoffe. Der Ständeranteil verschlechtert den U-Wert der Wand spürbar.'),
    ],
    ('Eine Wand erreicht mit 160 mm Dämmstoff den Zielwert nicht. Nennen Sie zwei Möglichkeiten, den U-Wert zu verbessern, und je eine Folge für Kosten oder Material.',
     'Zum Beispiel dickere Dämmung oder zusätzliche Installationsebene (mehr Material, mehr Kosten, weniger Wohnfläche), Dämmstoff mit geringerer Wärmeleitfähigkeit (andere Kosten und Eigenschaften), Holzfaserplatte außen (verringert Wärmebrücken). Gute Antworten nennen die Folge zur Maßnahme.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden schätzen die Wirkung des Wandaufbaus über die Nutzungsdauer ab. Überprüfbar über Rechnung und Aufgabe.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Wärmeschutz, Kosten und Ökologie gegeneinander ab.')],
)

ABBUND = idee(
    'Handabbund und CNC-Abbund nach Materialeinsatz und Arbeitsbelastung vergleichen',
    'Die Lernenden stellen für ein einfaches Sparrendach den Abbund nach Aufriss und den Abbund mit Abbundsoftware und Abbundanlage gegenüber. Sie vergleichen Zeitbedarf, Verschnitt, Fehlerquellen und körperliche Belastung und beurteilen, wo welches Verfahren sinnvoll ist.',
    '2 UE', [5], [8, 9, 12], ['Herkömmliche und CNC-unterstützte Herstellung des Dachtragwerks'],
    'Wie lässt sich ein Dachstuhl so abbinden, dass möglichst wenig Holz verloren geht und die Arbeit gesund bleibt?',
    [
        'Die Lernenden beschreiben die Arbeitsschritte des Abbunds nach Aufriss und mit Abbundsoftware.',
        'Die Lernenden vergleichen beide Verfahren nach Zeit, Verschnitt, Fehlerquellen und Belastung.',
        'Die Lernenden begründen, für welchen Auftrag sich welches Verfahren eignet.',
    ],
    [
        'Ich kann die Arbeitsschritte beider Verfahren in der richtigen Reihenfolge nennen.',
        'Ich kann zwei Vorteile und zwei Nachteile des CNC-Abbunds begründen.',
        'Ich kann erklären, warum ein Fehler beim Anreißen Holz kostet.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein falsch abgebundenes Holz aus der Werkstatt oder ein Foto davon. Frage: Was kostet dieser Fehler, außer Zeit?'),
        ph('Erarbeitung', 30, 'Gruppenarbeit', 'Eine Hälfte der Gruppen beschreibt den Abbund nach Aufriss in der Schulwerkstatt, die andere den Ablauf mit Abbundsoftware anhand eines Kurzvideos eines Herstellers oder einer Betriebserkundung. Beide halten Zeitbedarf, Verschnitt und Fehlerquellen fest.'),
        ph('Vergleich', 25, 'Gruppenarbeit', 'Je eine Gruppe beider Hälften vergleicht in einer Tabelle: Zeit, Holzverbrauch, Genauigkeit, Heben und Tragen, Lärm und Staub, Kosten der Anlage, Eignung für Einzelstücke und Serien.'),
        ph('Diskussion', 20, 'Plenum', 'Die Klasse diskutiert, ob das Anreißen von Hand im Beruf noch gebraucht wird (Reparaturen, Altbau, Ausfall der Anlage) und was der Abbund mit Maschine für die Gesundheit bedeutet.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren ihr Fazit in drei Sätzen.'),
    ],
    ('Vergleich', 'Nennen die Gruppen auch die Arbeitsbelastung und nicht nur Zeit und Kosten?', 'Fehlt sie, die Frage stellen, wer im Betrieb die Hölzer bewegt und wie oft am Tag.'),
    'Vergleichstabelle beider Verfahren und ein begründetes Fazit.',
    None,
    (['Schulwerkstatt', 'Pläne eines einfachen Sparrendachs'], ['Kurzvideo oder Erkundung einer Abbundanlage', 'Vergleichstabelle']),
    [
        fv('Mit der Abbundanlage entsteht kein Verschnitt.', 'Die Anlage arbeitet genau, aber Eingabefehler und ungünstige Holzlängen erzeugen weiterhin Verschnitt. Die Planung der Holzliste bleibt entscheidend.'),
        fv('Handabbund ist veraltet und nicht mehr nötig.', 'Bei Reparaturen, im Altbau und bei Einzelstücken ist das Anreißen von Hand weiterhin Teil des Berufs.'),
    ],
    ('Ein Betrieb bindet einen Carport ab und einen Dachstuhl für ein Mehrfamilienhaus. Begründen Sie für beide Aufträge, welches Verfahren Sie wählen würden.',
     'Carport als Einzelstück auch von Hand oder mit Handmaschinen möglich, Dachstuhl mit vielen gleichen Teilen eher mit Abbundsoftware und Anlage (Genauigkeit, Zeit, weniger Heben). Gute Antworten nennen Kriterien und keine pauschale Wertung.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden technische, wirtschaftliche und gesundheitliche Gesichtspunkte.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Zeit, Kosten, Material und Gesundheit ab.')],
)

ABSTURZ = idee(
    'Absturzsicherung beim Eindecken eines Dachs planen',
    'Bevor die Klasse ein Übungsdach eindeckt, plant sie die Schutzmaßnahmen gegen Absturz: Gerüst, Seitenschutz, Dachlatten als Arbeitsplatz und persönliche Schutzausrüstung gegen Absturz. Sie dokumentiert die Maßnahmen und prüft sie vor Arbeitsbeginn gemeinsam.',
    '2 UE', [1], [3, 8], ['Arbeitssicherheit und Gesundheitsschutz beim Eindecken'],
    'Wie organisiert die Klasse das Eindecken so, dass niemand stürzt?',
    [
        'Die Lernenden nennen Absturzkanten und Gefährdungen beim Eindecken eines geneigten Dachs.',
        'Die Lernenden ordnen Schutzmaßnahmen nach der Rangfolge kollektiv vor individuell.',
        'Die Lernenden erstellen eine Checkliste für die Prüfung vor Arbeitsbeginn.',
    ],
    [
        'Ich kann die Absturzkanten an einem Übungsdach zeigen.',
        'Ich kann erklären, warum ein Seitenschutz Vorrang vor dem Auffanggurt hat.',
        'Ich kann mit der Checkliste eine Schutzmaßnahme prüfen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse betrachtet das Übungsdach oder Fotos einer Baustelle. Frage: Wo kann man hier abstürzen, und was verhindert es?'),
        ph('Erkundung', 25, 'Gruppenarbeit', 'Die Gruppen markieren auf einer Skizze alle Absturzkanten (Traufe, Ortgang, Öffnungen) und informieren sich mit Unterlagen der Berufsgenossenschaft über Gerüst, Dachfanggerüst, Seitenschutz und Anschlageinrichtungen.'),
        ph('Planung', 25, 'Gruppenarbeit', 'Jede Gruppe legt für einen Abschnitt des Übungsdachs die Maßnahmen fest, ordnet sie nach der Rangfolge und regelt, wer was vor Arbeitsbeginn prüft. Sie beachtet die Lattung als Arbeitsplatz (Lattenabstand, Tragfähigkeit).'),
        ph('Checkliste', 20, 'Plenum', 'Aus den Gruppenergebnissen entsteht eine gemeinsame Checkliste. Die Klasse prüft damit vor Ort eine aufgebaute Sicherung.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle tragen die Maßnahmen in die Dokumentation zum Lernfeld ein.'),
    ],
    ('Planung', 'Beginnen die Gruppen mit kollektiven Maßnahmen oder sofort mit dem Gurt?', 'Steht der Gurt zuerst, fragen, was passiert, wenn jemand vergisst, sich einzuhaken.'),
    'Skizze mit Absturzkanten, Maßnahmenplan und gemeinsame Checkliste.',
    ('Schule (Werkstattleitung)', 'Die Checkliste geht an die Werkstattleitung und kann bei jedem Übungsdach der Schule verwendet werden.'),
    (['Übungsdach oder Dachmodell', 'Gerüst und Seitenschutz der Schule'], ['Unterlagen der Berufsgenossenschaft zur Absturzsicherung (aktuelle Fassung prüfen)', 'Skizze des Übungsdachs']),
    [
        fv('Auf einem niedrigen Dach braucht es keine Absturzsicherung.', 'Auch Stürze aus geringer Höhe führen zu schweren Verletzungen. Die Vorschriften legen Absturzhöhen fest, ab denen Sicherungen nötig sind.'),
        fv('Wer angeseilt ist, ist sicher.', 'Persönliche Schutzausrüstung wirkt nur bei richtiger Anwendung und geeignetem Anschlagpunkt. Kollektive Maßnahmen schützen alle, ohne dass jemand etwas tun muss.'),
    ],
    ('Auf einem Dach mit 40 Grad Neigung soll eine Traufe neu eingedeckt werden. Nennen Sie zwei Schutzmaßnahmen in der richtigen Rangfolge und begründen Sie die Reihenfolge.',
     'Zuerst kollektiv, zum Beispiel Gerüst mit Dachfang oder Seitenschutz, danach individuell, zum Beispiel Anseilschutz an geprüftem Anschlagpunkt. Kollektiver Schutz wirkt unabhängig vom Verhalten Einzelner.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefährdungen und wägen Schutzmaßnahmen ab.'),
     gk(5, 'gefoerdert', 'Die Klasse plant die Sicherung gemeinsam und prüft sie gemeinsam.')],
)

DACHKLIMA = idee(
    'Dachdeckung nach Wetterbeanspruchung und regionaler Bauweise planen',
    'Die Lernenden planen die Deckung für ein Dach an einem bestimmten Standort. Sie werten aus, welchen Beanspruchungen das Dach dort ausgesetzt ist (Starkregen, Sturm, Schnee, Hagel), und leiten daraus Regensicherheit, Windsogsicherung und Zusatzmaßnahmen ab. Dazu betrachten sie die regionale Baukultur am Beispiel der Ortgangausbildung.',
    '2 UE', [6], [11, 13], ['Anforderungen an die Dachdeckung nach klimatischen Verhältnissen', 'Optisches Erscheinungsbild und regionale Baukultur'],
    'Welche Deckung hält am Standort der Klasse auch künftige Unwetter aus und passt zum Ort?',
    [
        'Die Lernenden ermitteln Wind- und Schneelastzone sowie die Regensicherheit für einen Standort.',
        'Die Lernenden leiten Zusatzmaßnahmen (Unterdeckung, Klammerung) aus Dachneigung und Beanspruchung ab.',
        'Die Lernenden beschreiben regionale Merkmale der Dachgestaltung.',
    ],
    [
        'Ich kann für einen Standort die Wind- und Schneelastzone bestimmen.',
        'Ich kann begründen, wann eine Unterdeckung oder zusätzliche Klammerung nötig ist.',
        'Ich kann zwei regionale Merkmale von Dächern in der Umgebung nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos von Sturmschäden an Dächern aus einer regionalen Zeitung. Frage: Was hat hier versagt?'),
        ph('Erarbeitung', 30, 'Partnerarbeit', 'Die Paare ermitteln für den Schulort und einen zweiten Ort (zum Beispiel im Alpenvorland) Wind- und Schneelastzone und entnehmen den Herstellerunterlagen Regeldachneigung und Anforderungen an die Befestigung.'),
        ph('Planung', 25, 'Partnerarbeit', 'Die Paare legen für ein Dach mit vorgegebener Neigung Unterdeckung, Lattung, Klammerung und Schneefang fest und begründen die Wahl.'),
        ph('Baukultur', 15, 'Plenum', 'Die Klasse sammelt, wie Dächer in der Region aussehen (Dachneigung, Deckmaterial, Ortgang, Farbe), und bespricht, warum sich Bauweisen regional unterscheiden.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle halten fest, welche Maßnahme die Deckung gegen welche Beanspruchung sichert.'),
    ],
    ('Planung', 'Begründen die Paare die Zusatzmaßnahmen mit Dachneigung und Beanspruchung?', 'Wenn nicht, eine Tabelle mit den Spalten Beanspruchung, Maßnahme, Begründung vorgeben.'),
    'Deckungsplanung für zwei Standorte mit begründeten Zusatzmaßnahmen.',
    None,
    (['Herstellerunterlagen für Dachziegel oder Dachsteine', 'Fachregeln oder Tabellenbuch'], ['Fotos von Sturmschäden', 'Karte der Wind- und Schneelastzonen (aktuelle Fassung prüfen)']),
    [
        fv('Ein Ziegeldach ist von selbst sturmsicher, weil die Ziegel schwer sind.', 'Bei starkem Wind entsteht Sog. Je nach Windzone, Dachbereich und Neigung müssen Ziegel zusätzlich befestigt werden.'),
        fv('Die Regeldachneigung darf man nicht unterschreiten.', 'Unterschreitungen sind mit Zusatzmaßnahmen nach Fachregeln möglich. Wichtig ist, sie zu planen und zu begründen.'),
    ],
    ('Ein Kunde möchte bei einem Neubau die Deckung möglichst günstig ausführen. Erläutern Sie ihm, warum Sie an der Windsogsicherung nicht sparen würden.',
     'Sturmschäden führen zu Folgeschäden an Dämmung und Innenraum und zu hohen Kosten. Die Befestigung richtet sich nach Windzone und Dachbereich. Gute Antworten sprechen sachlich, ohne Panikmache.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden beziehen künftige Beanspruchungen in die Planung ein.'),
     gk(1, 'gefoerdert', 'Die Lernenden betrachten regionale Bauweisen als Antwort auf örtliche Bedingungen.')],
)

BETON = idee(
    'Fundament für einen Holzbau nach Baustoff und Betonmenge vergleichen',
    'Für ein kleines Holzbauwerk (zum Beispiel einen Geräteschuppen) vergleichen die Lernenden ein Streifenfundament, Einzelfundamente und Schraubfundamente. Sie berechnen die Betonmenge, schätzen mit Beispielwerten die Emissionen des Zements ab und beurteilen Kosten, Aufwand und Rückbau.',
    '2 UE', [2], [9, 12, 13], ['Vor- und Nachteile der Baustoffe hinsichtlich wirtschaftlicher, umweltverträglicher und nachhaltiger Aspekte', 'Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft'],
    'Welche Gründung trägt den Schuppen sicher und braucht dabei so wenig Beton wie nötig?',
    [
        'Die Lernenden berechnen die Betonmenge für drei Gründungsarten.',
        'Die Lernenden vergleichen die Varianten nach Tragfähigkeit, Kosten, Emissionen und Rückbau.',
        'Die Lernenden planen den Umgang mit Restbeton und Reinigungswasser.',
    ],
    [
        'Ich kann das Volumen eines Fundaments berechnen.',
        'Ich kann erklären, warum Zement bei der Herstellung viel Kohlenstoffdioxid freisetzt.',
        'Ich kann zwei Maßnahmen gegen Umweltbelastungen auf der Baustelle nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt den Grundriss eines Geräteschuppens und drei Fotos von Gründungen. Frage: Welche Gründung würde die Klasse wählen, und warum?'),
        ph('Berechnung', 30, 'Partnerarbeit', 'Die Paare berechnen die Betonmenge für Streifenfundament und Einzelfundamente und ermitteln mit einem Beispielwert für die Emissionen je Kubikmeter Beton die Größenordnung. Für Schraubfundamente notieren sie Stahlmenge und Einbau.'),
        ph('Bewertung', 25, 'Gruppenarbeit', 'Die Gruppen bewerten die Varianten nach Baugrund, Tragfähigkeit, Kosten, Arbeitszeit, Emissionen und Rückbau und einigen sich auf eine Empfehlung.'),
        ph('Baustelle', 15, 'Plenum', 'Die Klasse sammelt, wie Restbeton, Zementschlämme und Reinigungswasser auf der Baustelle zu behandeln sind (nicht in Boden oder Kanal, Absetzbecken, Rückgabe an das Werk).'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren ihre Empfehlung mit Begründung.'),
    ],
    ('Berechnung', 'Liegen die Betonmengen in einer plausiblen Größenordnung?', 'Bei Abweichungen gemeinsam ein Fundament im Maßstab an die Tafel zeichnen und Länge, Breite und Tiefe prüfen.'),
    'Mengenvergleich dreier Gründungen, begründete Empfehlung und Regeln für den Umgang mit Restbeton.',
    None,
    (['Taschenrechner', 'Tabellenbuch'], ['Grundriss eines Geräteschuppens', 'Beispielwerte für Emissionen von Beton und Kosten (aktuelle Werte prüfen)']),
    [
        fv('Mehr Beton ist immer sicherer.', 'Das Fundament muss zum Baugrund und zur Last passen. Überdimensionierung kostet Geld und verursacht unnötige Emissionen.'),
        fv('Restbeton kann man einfach in eine Grube kippen.', 'Frischer Beton und Zementwasser sind stark alkalisch und belasten Boden und Gewässer. Sie müssen getrennt und ordnungsgemäß behandelt werden.'),
    ],
    ('Ein Kunde wünscht für einen Carport ein durchgehendes Streifenfundament. Begründen Sie eine Alternative und nennen Sie eine Voraussetzung, die dafür erfüllt sein muss.',
     'Zum Beispiel Einzelfundamente unter den Stützen, weniger Beton und Aushub. Voraussetzung: ausreichend tragfähiger Baugrund und statischer Nachweis. Gute Antworten verbinden Material und Tragfähigkeit.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Statik, Kosten und Emissionen.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Sicherheit, Kosten und Umweltwirkung ab.')],
)

HAUTSCHUTZ = idee(
    'Hautschutz beim Umgang mit Frischbeton und Mörtel',
    'Die Lernenden untersuchen, warum Zement die Haut schädigt, und legen für das Betonieren und Mauern im Lernfeld einen Hautschutzplan fest: Handschuhe, Schutzbrille, Hautschutz vor, Reinigung und Pflege nach der Arbeit.',
    '1 UE', [], [3, 8], ['Unfallverhütung und Hautschutz beim Betonieren'],
    'Wie schützt sich die Klasse beim Betonieren, damit die Haut über das ganze Berufsleben gesund bleibt?',
    [
        'Die Lernenden erklären die Wirkung von Frischbeton auf die Haut (alkalisch, Chromat).',
        'Die Lernenden erstellen einen Hautschutzplan für die Arbeit im Lernfeld.',
    ],
    [
        'Ich kann erklären, warum Frischbeton Verätzungen und Ekzeme verursachen kann.',
        'Ich kann die drei Schritte Schutz, Reinigung und Pflege nennen.',
    ],
    [
        ph('Einstieg', 5, 'Plenum', 'Die Lehrkraft zeigt das Sicherheitsdatenblatt eines Zements. Frage: Was steht hier zur Haut?'),
        ph('Erarbeitung', 20, 'Partnerarbeit', 'Die Paare entnehmen dem Sicherheitsdatenblatt und einem Merkblatt der Berufsgenossenschaft Gefährdungen und Schutzmaßnahmen und wählen geeignete Handschuhe aus (Material, Länge, Innenfutter).'),
        ph('Hautschutzplan', 15, 'Plenum', 'Die Klasse erstellt einen Hautschutzplan für die Schulwerkstatt und hängt ihn am Waschplatz aus.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren die drei Schritte und ihre Handschuhgröße.'),
    ],
    ('Erarbeitung', 'Haben die Paare erkannt, dass Leder- oder Stoffhandschuhe nicht genügen?', 'Wenn nicht, die Frage stellen, was mit nassem Beton in einem Stoffhandschuh geschieht.'),
    'Hautschutzplan für die Schulwerkstatt.',
    ('Schule (Werkstatt)', 'Der Hautschutzplan hängt am Waschplatz der Werkstatt und gilt für alle Klassen, die dort betonieren und mauern.'),
    (['Sicherheitsdatenblatt eines Zements', 'Schutzhandschuhe zur Ansicht'], ['Merkblatt der Berufsgenossenschaft zum Hautschutz (aktuelle Fassung prüfen)']),
    [
        fv('Hautschutzcreme ersetzt Handschuhe.', 'Hautschutzmittel ergänzen Handschuhe, sie ersetzen sie beim Umgang mit Frischbeton nicht.'),
    ],
    ('Ein Kollege arbeitet mit nassen Händen ohne Handschuhe, weil er so mehr spürt. Was sagen Sie ihm?',
     'Frischbeton ist stark alkalisch, es drohen Verätzungen und auf Dauer Zementekzeme, die zur Berufsaufgabe führen können. Geeignete Handschuhe mit Innenfutter verwenden. Gute Antworten bleiben sachlich.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen eine langfristige Gefährdung der Gesundheit.')],
)

PROJEKT9 = idee(
    'Holzbaukonstruktion für einen Nutzer an der Schule planen',
    'Die Klasse plant als Projekt eine einfache Holzbaukonstruktion mit echtem Nutzen, zum Beispiel einen überdachten Fahrradständer, einen Unterstand oder eine Sitzgruppe für den Schulhof. Sie erstellt eine Anforderungsliste mit dem Nutzer und bringt Gestaltung, Funktion, Konstruktion, Holzherkunft, Materialeinsatz und Kosten in Einklang.',
    '3 UE', [2, 5, 6], [11, 12, 15], ['Ästhetische, funktionale, technisch-konstruktive und ökologisch-ökonomische Erfordernisse in Einklang bringen'],
    'Was soll die Konstruktion für ihre Nutzer leisten, und wie baut die Klasse sie dauerhaft, schön und mit vertretbarem Aufwand?',
    [
        'Die Lernenden erstellen mit einem Nutzer eine Anforderungsliste mit Forderungen und Wünschen.',
        'Die Lernenden entwickeln im Team Entwürfe und bewerten sie mit einer Bewertungsmatrix.',
        'Die Lernenden begründen Holzart, Herkunft und konstruktiven Holzschutz.',
    ],
    [
        'Ich kann Forderungen und Wünsche in einer Anforderungsliste unterscheiden.',
        'Ich kann einen Entwurf nach Gestaltung, Funktion, Konstruktion, Ökologie und Kosten bewerten.',
        'Ich kann erklären, wie der Entwurf das Holz ohne chemischen Holzschutz dauerhaft schützt.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Ein Nutzer (zum Beispiel Schulleitung, Hausmeister oder eine Kindertagesstätte in der Nähe) schildert seinen Bedarf, alternativ liegt eine schriftliche Anfrage vor. Die Klasse stellt Rückfragen.'),
        ph('Anforderungsliste', 25, 'Gruppenarbeit', 'Die Gruppen erstellen eine Anforderungsliste: Forderungen (Maße, Tragfähigkeit, Sicherheit) und Wünsche (Aussehen, Kosten). Sie ergänzen Kriterien zu Holzherkunft, Holzschutz und Lebensdauer.'),
        ph('Entwurf', 45, 'Gruppenarbeit', 'Jede Gruppe skizziert einen Entwurf und baut bei Bedarf ein einfaches Modell. Sie wählt Holzart und Verbindungen und notiert konstruktive Holzschutzmaßnahmen (Abstand zum Boden, Dachüberstand, Hirnholzschutz).'),
        ph('Bewertung', 30, 'Plenum', 'Die Entwürfe werden vorgestellt. Die Klasse bewertet sie mit einer Matrix (Gestaltung, Funktion, Konstruktion, Ökologie, Kosten) und entscheidet sich für einen Entwurf oder eine Kombination.'),
        ph('Wirkung', 20, 'Plenum', 'Die Klasse bereitet die Vorstellung des Entwurfs beim Nutzer vor und klärt, ob und wann er gebaut werden kann.'),
    ],
    ('Entwurf', 'Enthalten die Entwürfe konstruktive Maßnahmen gegen stehende Nässe?', 'Fehlen sie, an einem Foto eines vergrauten, faulenden Pfostens die Ursache besprechen.'),
    'Anforderungsliste, bewertete Entwürfe und ein ausgewählter Entwurf für den Nutzer.',
    ('Nutzer an der Schule oder in der Nachbarschaft', 'Die Klasse stellt den Entwurf dem Nutzer vor. Er entscheidet, ob er gebaut wird. Auch eine Ablehnung ist ein brauchbares Ergebnis, wenn die Gründe festgehalten werden.'),
    (['Schulwerkstatt', 'Modellbaumaterial'], ['Anfrage oder Gesprächstermin mit einem Nutzer', 'Bewertungsmatrix', 'Holzartentabelle mit Dauerhaftigkeitsklassen']),
    [
        fv('Eine schöne Konstruktion ist teurer.', 'Gute Gestaltung ergibt sich oft aus klaren Proportionen und sauberen Details, nicht aus mehr Material.'),
        fv('Ohne Holzschutzmittel hält Holz im Freien nicht lange.', 'Konstruktiver Holzschutz und die Wahl einer dauerhaften Holzart schützen wirksam. Chemischer Holzschutz ist oft nicht nötig.'),
    ],
    ('Begründen Sie für Ihren Entwurf eine Holzart und zwei Maßnahmen des konstruktiven Holzschutzes.',
     'Zum Beispiel Lärche oder Douglasie aus regionaler Herkunft, Pfostenschuh mit Abstand zum Boden, Dachüberstand, abgeschrägte Oberkanten. Gute Antworten verbinden Holzart, Beanspruchung und Konstruktion.'),
    [gk(5, 'gefoerdert', 'Die Klasse plant das Projekt gemeinsam mit einem Nutzer.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Gestaltung, Funktion, Ökologie und Kosten in der Bewertungsmatrix ab.')],
)

GERUEST = idee(
    'Gefährdungsbeurteilung für Arbeiten auf Gerüst und Leiter erstellen',
    'Vor dem Aufrichten der Projektkonstruktion erstellt die Klasse eine Gefährdungsbeurteilung für Arbeiten auf Arbeitsgerüst und Leiter. Sie prüft, ob eine Leiter überhaupt das geeignete Arbeitsmittel ist, und legt Prüfungen vor Arbeitsbeginn fest.',
    '1 UE', [7], [3, 8], ['Gefährdungsbeurteilung und Unfallverhütung bei Gerüst und Leiter'],
    'Wann ist die Leiter das richtige Arbeitsmittel und wann muss ein Gerüst her?',
    [
        'Die Lernenden ermitteln Gefährdungen bei Arbeiten auf Leiter und Arbeitsgerüst.',
        'Die Lernenden begründen die Wahl des Arbeitsmittels für eine konkrete Aufgabe.',
    ],
    [
        'Ich kann drei Gefährdungen auf der Leiter nennen.',
        'Ich kann begründen, warum für eine Arbeit ein Gerüst nötig ist.',
    ],
    [
        ph('Einstieg', 5, 'Plenum', 'Die Klasse betrachtet die geplanten Arbeitsschritte beim Aufrichten der Projektkonstruktion. Frage: Wo arbeiten wir in der Höhe?'),
        ph('Erarbeitung', 20, 'Gruppenarbeit', 'Die Gruppen ordnen jedem Arbeitsschritt ein Arbeitsmittel zu und tragen Gefährdungen und Maßnahmen in ein Formblatt zur Gefährdungsbeurteilung ein. Grundlage ist ein Merkblatt der Berufsgenossenschaft.'),
        ph('Abgleich', 15, 'Plenum', 'Die Gruppen vergleichen ihre Zuordnungen. Die Klasse einigt sich auf Arbeitsmittel und Prüfungen vor Arbeitsbeginn.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle unterschreiben die Gefährdungsbeurteilung als Teilnehmende der Unterweisung.'),
    ],
    ('Erarbeitung', 'Wird die Leiter auch für Arbeiten mit beiden Händen oder schweren Teilen eingesetzt?', 'Wenn ja, nachfragen, wie man sich dabei festhält.'),
    'Gefährdungsbeurteilung für die Arbeiten beim Aufrichten.',
    None,
    (['Leitern und Arbeitsgerüst der Schule'], ['Formblatt Gefährdungsbeurteilung', 'Merkblatt der Berufsgenossenschaft zu Leitern und Tritten (aktuelle Fassung prüfen)']),
    [
        fv('Für kurze Arbeiten reicht immer die Leiter.', 'Entscheidend sind Höhe, Art der Arbeit und Kraftaufwand. Bei Arbeiten, die beide Hände brauchen, ist ein Gerüst oder eine Hubarbeitsbühne meist das sicherere Arbeitsmittel.'),
    ],
    ('Ein Pfettenanker soll in 3,5 m Höhe verschraubt werden. Begründen Sie, welches Arbeitsmittel Sie wählen.',
     'Für das Verschrauben braucht man beide Hände und Kraft, deshalb ein Arbeitsgerüst oder eine fahrbare Arbeitsbühne. Die Leiter nur, wenn Sicherheit und Standfestigkeit gegeben sind und die Arbeit kurz und leicht ist.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden beurteilen Gefährdungen für die eigene Arbeit.')],
)

# ================================================================ Fachstufe Jgst. 11 und 12
# Nummern 10 bis 20 setzen die Zählung des BGJ fort (LPSV ohne Nummern), RLP-Nummer im Hinweis.

DACHSTUHL = idee(
    'Holzbedarf und Arbeitsablauf eines Pfettendachstuhls nachhaltig planen',
    'Für einen Pfettendachstuhl über rechteckigem Grundriss erstellen die Lernenden Holzliste und Arbeitsablauf. Sie prüfen Querschnitte, Längen und Verschnitt, vergleichen Konstruktionsholz aus der Region mit Brettschichtholz und entwickeln Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich.',
    '2 UE', [6, 9], [9, 12, 15], ['Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich', 'Bewertung von Maschineneinsatz, Arbeitsablauf und Dachkonstruktion nach wirtschaftlichen und umweltverträglichen Aspekten'],
    'Wie plant die Klasse den Dachstuhl so, dass Holz, Energie und Arbeitskraft sinnvoll eingesetzt werden?',
    [
        'Die Lernenden erstellen eine Holzliste und ermitteln den Verschnitt bei handelsüblichen Längen.',
        'Die Lernenden vergleichen Bauholz und Brettschichtholz nach Kosten, Verfügbarkeit, Transport und Verarbeitung.',
        'Die Lernenden formulieren umsetzbare Vorschläge für nachhaltiges Handeln im Betrieb oder auf der Baustelle.',
    ],
    [
        'Ich kann aus einer Zeichnung eine Holzliste mit Verschnitt erstellen.',
        'Ich kann zwei Vorteile und einen Nachteil von Brettschichtholz gegenüber Vollholz nennen.',
        'Ich kann einen eigenen Vorschlag für nachhaltiges Handeln begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt einen Restholzcontainer einer Zimmerei (Foto). Frage: Was davon hätte sich bei der Planung vermeiden lassen?'),
        ph('Holzliste', 30, 'Partnerarbeit', 'Die Paare erstellen die Holzliste für Sparren, Pfetten, Stiele und Kopfbänder, ordnen die Teile handelsüblichen Längen zu und berechnen den Verschnitt.'),
        ph('Vergleich', 20, 'Gruppenarbeit', 'Die Gruppen vergleichen Konstruktionsvollholz aus der Region und Brettschichtholz (Herkunft, Transport, Leimanteil, Maßhaltigkeit, Preis als Beispielwert).'),
        ph('Vorschläge', 20, 'Gruppenarbeit', 'Jede Gruppe formuliert zwei Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich, zum Beispiel Restholzverwertung, Bündelung von Fahrten, Absaugung und Reststoffe beim Abbund, und schätzt Aufwand und Nutzen ein.'),
        ph('Sicherung', 10, 'Plenum', 'Die Vorschläge werden gesammelt und nach Umsetzbarkeit geordnet.'),
    ],
    ('Holzliste', 'Ist der Verschnitt realistisch, oder rechnen die Paare mit Maßlängen ohne Zugabe?', 'Gemeinsam an einem Sparren Zugaben für Kappen und Abbund ergänzen.'),
    'Holzliste mit Verschnitt, Vergleich zweier Holzprodukte und eine geordnete Liste von Vorschlägen.',
    ('Ausbildungsbetriebe (freiwillig)', 'Wer möchte, bespricht einen Vorschlag mit dem Ausbildungsbetrieb. Ob er umgesetzt wird, entscheidet der Betrieb, die Rückmeldung kann in der Klasse geteilt werden.'),
    (['Pläne eines Pfettendachs', 'Tabellenbuch'], ['Foto eines Restholzcontainers', 'Preisliste mit Beispielwerten (aktuell prüfen)', 'Produktinformationen Konstruktionsvollholz und Brettschichtholz']),
    [
        fv('Verschnitt lässt sich nicht vermeiden, also lohnt die Planung nicht.', 'Ein Teil des Verschnitts ist unvermeidbar. Durch passende Längen, Kombination von Teilen und Nutzung der Reste lässt er sich deutlich verringern.'),
        fv('Brettschichtholz ist wegen des Leims schlechter für die Umwelt.', 'Der Leimanteil ist gering. Brettschichtholz ermöglicht große Querschnitte aus kleineren Hölzern. Die Bewertung hängt von Herkunft, Transport und Einsatz ab.'),
    ],
    ('Begründen Sie einen Vorschlag, wie in Ihrem Arbeitsbereich Holz oder Energie gespart werden kann, und nennen Sie eine mögliche Hürde.',
     'Zum Beispiel Reststücke für Kopfbänder oder Klötze sammeln (Hürde: Lagerplatz), Fahrten bündeln (Hürde: Terminplanung), Maschinen nicht leer laufen lassen. Gute Antworten sind konkret und realistisch.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Kosten, Aufwand und Umweltwirkung ab.'),
     gk(10, 'gefoerdert', 'Die Lernenden entwickeln eigene Vorschläge für ihren Arbeitsbereich.')],
)

RICHTEN = idee(
    'Richten eines Dachstuhls mit Absturzsicherung planen',
    'Die Lernenden planen das Aufrichten des abgebundenen Dachstuhls: Reihenfolge der Bauteile, Gerüst und Seitenschutz, Absturzsicherung an offenen Kanten und Kommunikation im Team. Sie erstellen einen Ablaufplan mit den Schutzmaßnahmen je Schritt.',
    '2 UE', [7, 9], [3, 8], ['Sicherheit am Arbeitsplatz und Absturzsicherungen beim Richten'],
    'Wie richtet das Team den Dachstuhl so, dass bei jedem Schritt alle gesichert sind?',
    [
        'Die Lernenden legen die Reihenfolge des Richtens fest.',
        'Die Lernenden ordnen jedem Schritt Absturzsicherungen zu.',
        'Die Lernenden vereinbaren Regeln für die Kommunikation beim Richten.',
    ],
    [
        'Ich kann die Reihenfolge des Richtens begründen.',
        'Ich kann für jeden Schritt eine Absturzsicherung nennen.',
        'Ich kann erklären, warum klare Zeichen und Absprachen Unfälle verhindern.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse betrachtet einen Bauablauf mit Fotos vom Richten. Frage: In welchem Moment ist das Risiko am größten?'),
        ph('Ablauf', 30, 'Gruppenarbeit', 'Die Gruppen erstellen einen Ablaufplan (Pfetten, Stiele, Sparren, Aussteifung) und markieren, wann offene Kanten entstehen.'),
        ph('Sicherung', 25, 'Gruppenarbeit', 'Die Gruppen ordnen jedem Schritt Maßnahmen zu: Gerüst mit Seitenschutz, Auffangnetze, Anschlageinrichtungen, Absperrung unter dem Arbeitsbereich. Sie nutzen ein Merkblatt der Berufsgenossenschaft.'),
        ph('Kommunikation', 15, 'Plenum', 'Die Klasse vereinbart Zeichen und Zuständigkeiten (wer gibt Kommandos, wer sichert, wer räumt) und übt sie kurz am Übungsdach.'),
        ph('Abschluss', 10, 'Einzelarbeit', 'Alle notieren den kritischsten Schritt und die zugehörige Maßnahme.'),
    ],
    ('Sicherung', 'Sind auch Personen unter dem Arbeitsbereich berücksichtigt?', 'Wenn nicht, nach herabfallenden Teilen fragen und Absperrung ergänzen.'),
    'Ablaufplan für das Richten mit Schutzmaßnahmen und Teamregeln.',
    None,
    (['Übungsdach oder Dachmodell', 'Gerüst der Schule'], ['Fotos eines Richtablaufs', 'Merkblatt der Berufsgenossenschaft zu Arbeiten auf Dächern (aktuelle Fassung prüfen)']),
    [
        fv('Erfahrene Zimmerer brauchen beim Richten keine Sicherung.', 'Absturzunfälle betreffen auch Erfahrene. Routine und Zeitdruck erhöhen das Risiko eher.'),
    ],
    ('Beim Aufstellen der Sparren entsteht an der Traufe eine offene Kante. Nennen Sie zwei geeignete Maßnahmen.',
     'Zum Beispiel Gerüst mit Seitenschutz oder Dachfang an der Traufe, Auffangnetz, Anseilschutz an geprüfter Anschlageinrichtung. Kollektive Maßnahmen zuerst.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefährdungen im Ablauf.'),
     gk(5, 'gefoerdert', 'Das Team plant und übt den Ablauf gemeinsam.')],
)

DACHDAEMMUNG = idee(
    'Dämmstoffe für eine Aufsparrendämmung nach Wärmeschutz und Nachhaltigkeit vergleichen',
    'Für die Erneuerung eines Steildachs vergleichen die Lernenden drei Aufsparrendämmsysteme (zum Beispiel Holzfaser, Polyurethan, Mineralwolle). Sie weisen den Wärmeschutz rechnerisch nach und beurteilen sommerlichen Wärmeschutz, Rohstoff, Herstellung, Rückbau und Entsorgung.',
    '2 UE', [5, 7], [7, 12, 13], ['Ressourcenschonende Verwendung der Baustoffe und Bauteile', 'Nachhaltigkeit der eingesetzten Baustoffe beurteilen', 'Wärme- und Feuchteschutz mit rechnerischem Nachweis'],
    'Welcher Dachaufbau hält das Haus im Winter warm, im Sommer kühl und lässt sich später gut rückbauen?',
    [
        'Die Lernenden berechnen den U-Wert für drei Dachaufbauten.',
        'Die Lernenden vergleichen sommerlichen Wärmeschutz und Feuchteverhalten der Dämmstoffe.',
        'Die Lernenden beurteilen Rohstoff, Herstellung und Entsorgung und begründen eine Empfehlung.',
    ],
    [
        'Ich kann für einen Dachaufbau den U-Wert berechnen.',
        'Ich kann erklären, warum Dichte und Wärmespeicherfähigkeit für den Sommer wichtig sind.',
        'Ich kann eine Empfehlung mit mindestens drei Kriterien begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft schildert einen Kunden: Das Dachgeschoss ist im Winter kalt und im Sommer zu heiß. Frage: Was erwartet der Kunde vom neuen Dach?'),
        ph('Nachweis', 30, 'Partnerarbeit', 'Die Paare berechnen für drei Aufbauten den U-Wert mit Beispielwerten aus Herstellerunterlagen und prüfen den Zielwert.'),
        ph('Bewertung', 25, 'Gruppenarbeit', 'Die Gruppen ergänzen eine Bewertungstabelle: Dichte und sommerlicher Wärmeschutz, Feuchteverhalten, Rohstoff, Herstellung, Brandverhalten, Rückbau und Entsorgung, Preis als Beispielwert.'),
        ph('Empfehlung', 20, 'Plenum', 'Jede Gruppe stellt eine Empfehlung an den Kunden vor. Die Klasse diskutiert Zielkonflikte (Dicke gegen Wärmeschutz, Preis gegen Rückbau).'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren ihre Empfehlung.'),
    ],
    ('Bewertung', 'Beziehen die Gruppen den Rückbau und die Entsorgung ein?', 'Wenn nicht, fragen, was in 40 Jahren mit dem Dämmstoff geschieht.'),
    'U-Wert-Nachweise, Bewertungstabelle und eine begründete Kundenempfehlung.',
    None,
    (['Tabellenbuch', 'Taschenrechner'], ['Herstellerunterlagen dreier Aufsparrendämmsysteme (Beispielwerte, aktuell prüfen)', 'Bewertungstabelle']),
    [
        fv('Ein guter U-Wert schützt auch vor Sommerhitze.', 'Der U-Wert beschreibt den Wärmedurchgang im Beharrungszustand. Für den Sommer zählen zusätzlich Wärmespeicherfähigkeit und Phasenverschiebung.'),
        fv('Natürliche Dämmstoffe sind immer die beste Wahl.', 'Sie haben Vorteile bei Rohstoff und Sommerwärmeschutz, brauchen aber oft mehr Dicke. Die Wahl hängt vom Auftrag ab und wird begründet.'),
    ],
    ('Ein Kunde möchte die dünnste mögliche Dämmung, weil die Dachhöhe begrenzt ist. Wägen Sie zwei Lösungen ab.',
     'Dünnere Dämmung mit geringer Wärmeleitfähigkeit (zum Beispiel Polyurethan, weniger Sommerwärmeschutz, schwierigere Entsorgung) oder Kombination mit Untersparrendämmung aus Holzfaser. Gute Antworten nennen Vor- und Nachteile und keine Pauschalurteile.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden beurteilen die Wirkung über die Nutzungsdauer bis zum Rückbau.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Wärmeschutz, Platz, Preis und Ökologie ab.')],
)

ALTDAEMMUNG = idee(
    'Rückbau alter Dämmstoffe unter Staubschutz planen',
    'Bei einer Dacherneuerung müssen alte Dämmstoffe ausgebaut werden. Die Lernenden prüfen, ob es sich um alte Mineralwolle (vor 1996) oder andere Gefahrstoffe handeln kann, und planen Schutzmaßnahmen, Verpackung, Kennzeichnung und Entsorgung.',
    '2 UE', [4], [3, 12], ['Staubschutz, Rückbau und Entsorgung von Dämmstoffen und Gefahrstoffen'],
    'Wie baut das Team alte Dämmung so aus, dass niemand gefährdet wird und der Abfall richtig entsorgt wird?',
    [
        'Die Lernenden erkennen Hinweise auf alte Mineralwolle und andere Gefahrstoffe im Dach.',
        'Die Lernenden planen Schutzmaßnahmen nach der Rangfolge.',
        'Die Lernenden legen Verpackung, Kennzeichnung und Entsorgungsweg fest.',
    ],
    [
        'Ich kann erklären, warum alte Mineralwolle anders behandelt wird als neue.',
        'Ich kann drei Schutzmaßnahmen beim Ausbau nennen.',
        'Ich kann den Entsorgungsweg für alte Mineralwolle beschreiben.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos aus einem Altbaudach mit vergilbter Mineralwolle. Frage: Was muss vor dem Ausbau geklärt sein?'),
        ph('Recherche', 25, 'Gruppenarbeit', 'Die Gruppen entnehmen Merkblättern der Berufsgenossenschaft und der Gefahrstoffverordnung (in der Fassung, die die Lehrkraft bereitstellt), wie alte Mineralwolle, Holzschutzmittel und Asbest im Dach erkannt und behandelt werden.'),
        ph('Planung', 30, 'Gruppenarbeit', 'Die Gruppen erstellen einen Arbeitsplan: Abschottung, Befeuchtung, staubarme Arbeitsweise, Absaugung, Schutzkleidung und Atemschutz, Verpackung in reißfesten Säcken, Kennzeichnung, Zwischenlager und Entsorgungsnachweis.'),
        ph('Abgleich', 20, 'Plenum', 'Die Gruppen vergleichen ihre Pläne. Die Klasse klärt, wann eine Fachfirma hinzugezogen werden muss.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren die drei wichtigsten Maßnahmen.'),
    ],
    ('Planung', 'Steht die persönliche Schutzausrüstung erst nach staubarmen Arbeitsverfahren?', 'Wenn nicht, an der Rangfolge der Schutzmaßnahmen gemeinsam umordnen.'),
    'Arbeitsplan für den Rückbau alter Dämmstoffe mit Entsorgungsweg.',
    None,
    (['Schutzausrüstung der Schule zur Ansicht'], ['Fotos aus einem Altbaudach', 'Merkblätter der Berufsgenossenschaft zu Mineralwolle und Gefahrstoffen beim Rückbau (aktuelle Fassung prüfen)']),
    [
        fv('Mineralwolle ist Mineralwolle, egal wie alt.', 'Bei vor etwa 1996 hergestellter Mineralwolle sind krebserzeugende Fasern möglich. Sie wird mit besonderen Schutzmaßnahmen ausgebaut und getrennt entsorgt.'),
        fv('Eine Staubmaske genügt.', 'Atemschutz ist die letzte Stufe. Zuerst kommen staubarme Verfahren, Befeuchtung, Absaugung und Abschottung.'),
    ],
    ('Beim Öffnen eines Dachs finden Sie gelbliche, alte Mineralwolle. Beschreiben Sie Ihr Vorgehen in vier Schritten.',
     'Arbeit unterbrechen und Vorgesetzte informieren, Einstufung klären, Schutzmaßnahmen nach Rangfolge festlegen (staubarm, befeuchten, absaugen, Schutzausrüstung), in gekennzeichneten Säcken verpacken und über einen zugelassenen Entsorger entsorgen.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen und bewerten Gefahrstoffrisiken.')],
)

EINBLAS = idee(
    'Holzrahmenwand mit eingeblasenem Dämmstoff aus nachwachsenden Rohstoffen planen',
    'Die Lernenden planen den Aufbau einer tragenden Außenwand in Holzrahmenbauweise mit eingeblasener Dämmung aus Zellulose oder Holzfaser. Sie berechnen U-Wert und Dämmstoffmenge, planen den konstruktiven Holzschutz und die Luftdichtheit und vergleichen das Einblasverfahren mit Dämmplatten.',
    '2 UE', [5, 11], [7, 12, 15], ['Ressourcenschonende Verwendung natürlicher Dämmstoffe', 'Wärmeschutz und konstruktiver Holzschutz der Wand'],
    'Wie baut die Klasse eine Wand, die gut dämmt, lange hält und aus nachwachsenden Rohstoffen besteht?',
    [
        'Die Lernenden planen einen Wandaufbau mit allen Schichten und ihren Aufgaben.',
        'Die Lernenden berechnen U-Wert und Einblasmenge.',
        'Die Lernenden vergleichen Einblasdämmung und Dämmplatten nach Verarbeitung, Verschnitt und Hohlräumen.',
    ],
    [
        'Ich kann die Schichten einer Holzrahmenwand von innen nach außen nennen und begründen.',
        'Ich kann die Einblasmenge aus Gefachvolumen und Einblasdichte berechnen.',
        'Ich kann zwei Maßnahmen des konstruktiven Holzschutzes an der Wand nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos einer Wand vor und nach dem Einblasen. Frage: Wozu dienen die Löcher in der Platte?'),
        ph('Aufbau', 25, 'Partnerarbeit', 'Die Paare zeichnen den Wandaufbau (Installationsebene, Luftdichtheitsschicht, Gefach, Holzfaserplatte, Hinterlüftung, Bekleidung) und ordnen jeder Schicht ihre Aufgabe zu.'),
        ph('Berechnung', 25, 'Partnerarbeit', 'Die Paare berechnen U-Wert und Einblasmenge für eine Wand mit Fenstern (Beispielwerte aus Herstellerunterlagen).'),
        ph('Vergleich', 20, 'Plenum', 'Die Klasse vergleicht Einblasdämmung und Dämmplatten: Verschnitt, Hohlräume, Verarbeitung im Werk und auf der Baustelle, Rückbau.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren die Aufgaben der Schichten und zwei Holzschutzmaßnahmen.'),
    ],
    ('Aufbau', 'Liegt die Luftdichtheitsschicht auf der warmen Seite?', 'Wenn nicht, mit einer Skizze des Temperaturverlaufs den Ort des Tauwassers zeigen.'),
    'Wandaufbau mit Schichtenfunktionen, U-Wert, Einblasmenge und Vergleich der Verfahren.',
    None,
    (['Tabellenbuch', 'Taschenrechner'], ['Fotos oder Muster einer eingeblasenen Wand', 'Herstellerunterlagen zur Einblasdämmung (Beispielwerte, aktuell prüfen)']),
    [
        fv('Zellulose ist Altpapier und brennt deshalb leicht.', 'Einblasdämmstoffe aus Zellulose werden für den Brandschutz behandelt und sind für den Einsatz in Gebäuden geprüft. Maßgeblich ist die Klassifizierung des Produkts.'),
    ],
    ('Begründen Sie, warum eine eingeblasene Dämmung Hohlräume besser vermeidet als zugeschnittene Platten, und nennen Sie eine Bedingung dafür.',
     'Der lose Dämmstoff füllt das Gefach vollständig, auch an Installationen und Ecken. Bedingung: richtige Einblasdichte, sonst setzt sich der Dämmstoff. Gute Antworten nennen die Kontrolle der Dichte.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Bauphysik, Holzschutz und Ressourcen.')],
)

VORFERTIGUNG = idee(
    'Vorfertigung im Werk und Fertigung auf der Baustelle vergleichen',
    'Die Lernenden vergleichen für ein Einfamilienhaus in Holzrahmenbauweise die Vorfertigung der Wände im Werk mit der Fertigung auf der Baustelle. Sie bewerten Materialeinsatz, Maschineneinsatz, Witterungsschutz, Transport, Arbeitsbedingungen und Bauzeit.',
    '2 UE', [5], [8, 9, 12], ['Bewertung von Materialien, Maschineneinsatz und Arbeitsablauf nach wirtschaftlichen und umweltverträglichen Aspekten', 'Vorfertigung, Transport und Montage tragender Holzwände'],
    'Wo entsteht die Wand am besten, im Werk oder auf der Baustelle, und für wen ist das besser?',
    [
        'Die Lernenden beschreiben die Abläufe beider Fertigungsarten.',
        'Die Lernenden bewerten sie nach Material, Energie, Transport, Qualität und Arbeitsbedingungen.',
        'Die Lernenden begründen eine Entscheidung für einen konkreten Auftrag.',
    ],
    [
        'Ich kann die Arbeitsschritte der Vorfertigung beschreiben.',
        'Ich kann zwei Vorteile für die Arbeitsbedingungen im Werk nennen.',
        'Ich kann begründen, wann die Fertigung auf der Baustelle sinnvoller ist.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein Foto eines Wandelements am Kran und eines Rohbaus im Regen. Frage: Welche Unterschiede in der Arbeit fallen auf?'),
        ph('Erarbeitung', 30, 'Gruppenarbeit', 'Eine Hälfte der Gruppen beschreibt die Vorfertigung (Fertigungsstraße, Witterungsschutz, Transport, Kran), die andere die Fertigung auf der Baustelle. Beide nutzen Erfahrungen aus den Betrieben und Unterlagen der Lehrkraft.'),
        ph('Bewertung', 25, 'Gruppenarbeit', 'Je zwei Gruppen bewerten beide Verfahren nach Material und Verschnitt, Energie und Maschinen, Transport, Qualität, Arbeitsschutz und Ergonomie, Bauzeit und Kosten.'),
        ph('Entscheidung', 20, 'Plenum', 'Die Klasse entscheidet für zwei Aufträge (Neubau auf freiem Grundstück, Anbau in enger Innenstadtlage), welches Verfahren sie wählt.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren ihre Entscheidung für einen der Aufträge.'),
    ],
    ('Bewertung', 'Werden Arbeitsbedingungen und Gesundheit berücksichtigt?', 'Wenn nicht, die Frage stellen, wo man lieber im Januar arbeitet.'),
    'Bewertungstabelle beider Verfahren und begründete Entscheidungen für zwei Aufträge.',
    ('Klasse (freiwillig: Ausbildungsbetriebe)', 'Wer möchte, fragt im Betrieb nach, wie dort entschieden wird, und berichtet in der nächsten Stunde.'),
    (['Erfahrungen aus den Betrieben'], ['Fotos von Vorfertigung und Baustellenfertigung', 'Bewertungstabelle']),
    [
        fv('Vorfertigung bedeutet Fließbandarbeit ohne handwerkliches Können.', 'Auch in der Vorfertigung sind Planung, Abbund, Qualitätskontrolle und Montage handwerkliche Aufgaben. Die Bedingungen ändern sich, das Können bleibt gefragt.'),
    ],
    ('Für einen Anbau in einer engen Gasse ist kein Kranstandort möglich. Begründen Sie Ihr Fertigungsverfahren.',
     'Ohne Kran sind große Elemente schwer zu montieren, deshalb kleinere Elemente oder Fertigung vor Ort, mit Witterungsschutz und Hebehilfen. Gute Antworten verbinden Baustellenbedingungen und Verfahren.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Kosten, Umwelt und Arbeitsbedingungen ab.'),
     gk(5, 'gefoerdert', 'Die Gruppen entscheiden gemeinsam.')],
)

DECKE = idee(
    'Deckensysteme aus Holz nach Schallschutz, Brandschutz und Materialbedarf vergleichen',
    'Für eine Geschossdecke in einem Mehrfamilienhaus vergleichen die Lernenden Holzbalkendecke, Massivholzdecke und Holz-Beton-Verbunddecke. Sie bewerten Tragfähigkeit, Schall- und Brandschutz, Materialbedarf, Gewicht, Bauzeit und Rückbau und entwickeln Vorschläge für nachhaltiges Handeln.',
    '2 UE', [5, 12], [3, 11, 12], ['Vorschläge für nachhaltiges Handeln bei der Deckenkonstruktion', 'Schall- und Brandschutz in Bezug auf die Nutzung'],
    'Welche Decke sorgt für ruhige und sichere Wohnungen und kommt mit möglichst wenig Material aus?',
    [
        'Die Lernenden beschreiben Aufbau und Eigenschaften dreier Deckensysteme.',
        'Die Lernenden vergleichen Schall- und Brandschutz für eine Wohnnutzung.',
        'Die Lernenden formulieren Vorschläge zu Material, Verschnitt und Rückbau.',
    ],
    [
        'Ich kann die drei Deckensysteme unterscheiden.',
        'Ich kann erklären, wie ein schwimmender Estrich oder eine Schüttung den Trittschall verbessert.',
        'Ich kann einen Vorschlag für nachhaltiges Handeln bei der Decke begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft spielt die Geräusche von Schritten aus der Wohnung darüber vor oder schildert die Beschwerde eines Mieters. Frage: Was muss eine Decke im Mehrfamilienhaus leisten?'),
        ph('Erarbeitung', 30, 'Gruppenarbeit', 'Drei Gruppen bearbeiten je ein System anhand von Herstellerunterlagen und stellen Aufbau, Schallschutz, Brandschutz, Gewicht und Materialbedarf auf einem Plakat dar.'),
        ph('Vergleich', 25, 'Plenum', 'Die Klasse vergleicht die Plakate und diskutiert Zielkonflikte, zum Beispiel Masse für den Schallschutz gegen Gewicht und Beton gegen Rückbau.'),
        ph('Vorschläge', 20, 'Gruppenarbeit', 'Die Gruppen formulieren Vorschläge für nachhaltiges Handeln: Verlegepläne gegen Verschnitt, trennbare Verbindungen, Schüttungen aus Recyclingmaterial, Schutz der Elemente vor Nässe.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren einen Vorschlag mit Begründung.'),
    ],
    ('Vergleich', 'Wird erkannt, dass Schallschutz oft Masse braucht?', 'Wenn nicht, an einem Beispiel die Wirkung einer Schüttung auf den Trittschall zeigen.'),
    'Plakate zu drei Deckensystemen und Vorschläge für nachhaltiges Handeln.',
    None,
    (['Tabellenbuch'], ['Herstellerunterlagen zu Holzbalken-, Massivholz- und Holz-Beton-Verbunddecken (Beispielwerte, aktuell prüfen)', 'Plakatpapier']),
    [
        fv('Holzdecken sind beim Brand gefährlicher als Betondecken.', 'Massive Holzquerschnitte bilden eine schützende Kohleschicht und behalten lange ihre Tragfähigkeit. Brandschutz wird über Querschnitte und Bekleidungen nachgewiesen.'),
    ],
    ('Ein Bauherr wünscht eine Holzdecke mit sehr gutem Schallschutz. Nennen Sie zwei Maßnahmen und eine Folge für Gewicht oder Material.',
     'Zum Beispiel Schüttung, schwimmender Estrich, abgehängte Unterdecke oder Holz-Beton-Verbund. Folge: mehr Gewicht oder zusätzliche Baustoffe, teils schwerer trennbar.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Schallschutz, Gewicht und Ressourcen ab.'),
     gk(3, 'gefoerdert', 'Die Lernenden verbinden Bauphysik, Statik und Ökologie.')],
)

LADUNG = idee(
    'Ladeplan und Anschlagen von Deckenelementen sicher planen',
    'Die Lernenden planen den Transport vorgefertigter Deckenelemente zur Baustelle und das Einheben mit dem Kran. Sie erstellen einen Ladeplan mit Ladungssicherung, wählen Lastaufnahmemittel und Anschlagpunkte und legen Regeln für das Arbeiten unter schwebender Last fest.',
    '2 UE', [10], [3, 8], ['Unfallverhütung bei Transport, Ladungssicherung und Beförderung'],
    'Wie kommen die Elemente sicher vom Werk auf die Decke, ohne dass jemand gefährdet wird?',
    [
        'Die Lernenden erstellen einen Ladeplan in Einbaureihenfolge.',
        'Die Lernenden wählen Ladungssicherung und Anschlagmittel nach Gewicht und Form aus.',
        'Die Lernenden legen Verhaltensregeln beim Einheben fest.',
    ],
    [
        'Ich kann erklären, warum die Ladereihenfolge der Einbaureihenfolge folgt.',
        'Ich kann ein Anschlagmittel nach Last und Neigungswinkel auswählen.',
        'Ich kann zwei Regeln für das Arbeiten mit dem Kran nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein Foto eines verrutschten Elementstapels auf einem Lkw. Frage: Was ist hier schiefgegangen?'),
        ph('Ladeplan', 25, 'Gruppenarbeit', 'Die Gruppen erstellen für einen Verlegeplan den Ladeplan (Reihenfolge, Lage, Zwischenhölzer, Gewicht je Element) und wählen die Ladungssicherung.'),
        ph('Anschlagen', 25, 'Gruppenarbeit', 'Die Gruppen bestimmen das Elementgewicht, wählen Anschlagpunkte und Anschlagmittel mit Tragfähigkeit und Neigungswinkel aus und prüfen die Ablegereife anhand von Bildern.'),
        ph('Regeln', 20, 'Plenum', 'Die Klasse legt Regeln fest: Kommunikation mit dem Kranführer, kein Aufenthalt unter schwebender Last, Führungsseile, Absturzsicherung beim Verlegen.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle notieren die Regeln und die Auswahl der Anschlagmittel.'),
    ],
    ('Anschlagen', 'Berücksichtigen die Gruppen den Neigungswinkel bei der Tragfähigkeit?', 'Wenn nicht, mit der Tabelle der Anschlagmittel zeigen, wie die Tragfähigkeit mit dem Winkel sinkt.'),
    'Ladeplan, Auswahl der Anschlagmittel und Verhaltensregeln beim Einheben.',
    None,
    (['Tabellenbuch'], ['Foto eines verrutschten Elementstapels', 'Verlegeplan einer Elementdecke', 'Tabelle zu Anschlagmitteln und Merkblatt der Berufsgenossenschaft (aktuelle Fassung prüfen)']),
    [
        fv('Schwere Elemente rutschen wegen ihres Gewichts nicht.', 'Beim Bremsen und in Kurven wirken große Kräfte. Ohne Ladungssicherung rutscht auch schwere Ladung.'),
    ],
    ('Ein Deckenelement wiegt 1,2 t und wird mit einem Zweistranggehänge unter 60 Grad Spreizwinkel angehoben. Begründen Sie, worauf Sie bei der Wahl des Gehänges achten.',
     'Die Tragfähigkeit des Gehänges muss für den Neigungswinkel ausreichen (Tabellenwert nach Winkel), Anschlagpunkte müssen für die Last geeignet sein. Gute Antworten nennen die Abhängigkeit vom Winkel.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefährdungen bei Transport und Einheben.')],
)

TREPPE = idee(
    'Holztreppe nach Dauerhaftigkeit, Oberfläche und Nachhaltigkeit beurteilen',
    'Die Lernenden planen eine Wohnhaustreppe und beurteilen Holzart, Konstruktion und Oberflächenbehandlung. Sie vergleichen Öl, Wachs und Lack nach Abriebfestigkeit, Pflege, Emissionen und Reparierbarkeit und beurteilen die Dauerhaftigkeit und Nachhaltigkeit der gesamten Treppe.',
    '2 UE', [3], [3, 12, 15], ['Gesundheits- und umwelttechnische Eigenschaften der Holzarten und Oberflächen', 'Dauerhaftigkeit und Nachhaltigkeit der Treppenkonstruktion'],
    'Welche Treppe wird von einer Familie viele Jahrzehnte gerne genutzt, ohne Raumluft und Umwelt zu belasten?',
    [
        'Die Lernenden vergleichen Holzarten für Trittstufen nach Härte, Herkunft und Preis.',
        'Die Lernenden vergleichen Oberflächen nach Beanspruchbarkeit, Pflege, Emissionen und Reparierbarkeit.',
        'Die Lernenden beurteilen eine Treppe nach Dauerhaftigkeit und Nachhaltigkeit.',
    ],
    [
        'Ich kann zwei heimische Holzarten nennen, die sich für Trittstufen eignen.',
        'Ich kann erklären, warum eine geölte Oberfläche leichter auszubessern ist als eine lackierte.',
        'Ich kann eine Treppe mit drei Kriterien bewerten.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos einer abgetretenen alten Treppe und einer neuen Treppe. Frage: Was soll eine Treppe nach 30 Jahren noch können?'),
        ph('Holzart', 20, 'Partnerarbeit', 'Die Paare vergleichen Eiche, Buche, Esche und eine Tropenholzart nach Härte, Herkunft, Verfügbarkeit und Preis (Beispielwerte).'),
        ph('Oberfläche', 30, 'Gruppenarbeit', 'Die Gruppen vergleichen Öl, Hartwachsöl und Lack mit technischen Merkblättern und Sicherheitsdatenblättern: Abrieb, Rutschhemmung, Pflege, Emissionen beim Verarbeiten und im Raum, Ausbesserung.'),
        ph('Beurteilung', 20, 'Plenum', 'Die Klasse beurteilt zwei Treppenvarianten nach Dauerhaftigkeit, Nachhaltigkeit und Kosten über die Nutzungsdauer.'),
        ph('Sicherung', 10, 'Einzelarbeit', 'Alle schreiben eine kurze Pflegeempfehlung für den Kunden.'),
    ],
    ('Oberfläche', 'Werden Verarbeitung und spätere Nutzung getrennt betrachtet?', 'Wenn nicht, fragen, wen Emissionen beim Verarbeiten und wen sie im Wohnraum betreffen.'),
    'Vergleich von Holzarten und Oberflächen, Beurteilung zweier Treppen und eine Pflegeempfehlung.',
    ('Kunden (Pflegeempfehlung)', 'Die Pflegeempfehlung ist so formuliert, dass sie einer Treppe beigelegt werden kann. Wer möchte, stellt sie dem Ausbildungsbetrieb zur Verfügung.'),
    (['Holzmuster', 'Tabellenbuch'], ['Technische Merkblätter und Sicherheitsdatenblätter zu Öl, Hartwachsöl und Lack', 'Fotos von Treppen']),
    [
        fv('Lack schützt immer am besten.', 'Lack ist abriebfest, lässt sich aber bei Schäden schwer örtlich ausbessern. Geölte Flächen können ausgebessert werden. Die Wahl hängt von Nutzung und Pflege ab.'),
        fv('Natürliche Öle sind ohne Risiko.', 'Auch natürliche Öle können beim Verarbeiten Dämpfe abgeben, und ölgetränkte Lappen können sich selbst entzünden. Sicherheitsdatenblatt beachten.'),
    ],
    ('Ein Kunde mit kleinen Kindern fragt nach der Oberfläche seiner Eichentreppe. Beraten Sie ihn mit zwei Argumenten.',
     'Zum Beispiel Hartwachsöl: emissionsarm nach dem Aushärten, örtlich ausbesserbar, rutschhemmend bei richtiger Pflege. Alternativ Lack mit hoher Abriebfestigkeit. Gute Antworten begründen und nennen die Pflege.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Haltbarkeit, Gesundheit und Pflegeaufwand ab.'),
     gk(2, 'gefoerdert', 'Die Lernenden betrachten die Treppe über ihre ganze Nutzungsdauer.')],
)

KRAN = idee(
    'Kranstandort und Lastaufnahme für das Richten eines Walmdachs festlegen',
    'Die Lernenden planen für ein Walmdach über zusammengesetztem Grundriss das Einrüsten und Richten. Sie bestimmen Standort und Art der Hebeeinrichtung, Lastaufnahmeeinrichtung, Anschlagpunkte und Anschlagmittel und dokumentieren den Ablauf.',
    '2 UE', [10, 13], [3, 8], ['Hebeeinrichtung und Unfallverhütung beim Richten'],
    'Wo steht der Kran, und wie werden die Hölzer angeschlagen, damit das Richten sicher und zügig gelingt?',
    [
        'Die Lernenden bestimmen einen Kranstandort nach Reichweite, Last und Umgebung.',
        'Die Lernenden wählen Lastaufnahmeeinrichtungen und Anschlagmittel für die Bauteile aus.',
        'Die Lernenden dokumentieren Einrüstung und Richtablauf.',
    ],
    [
        'Ich kann mit einer Lastkurve prüfen, ob der Kran die Last an einem Punkt heben kann.',
        'Ich kann Anschlagmittel für einen Gratsparren auswählen.',
        'Ich kann den Richtablauf in einer Dokumentation darstellen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Klasse betrachtet einen Lageplan mit Nachbarbebauung, Stromleitung und Zufahrt. Frage: Wo darf der Kran nicht stehen?'),
        ph('Standort', 30, 'Gruppenarbeit', 'Die Gruppen prüfen mit Lastkurve und Gewichten der schwersten Hölzer zwei Kranstandorte. Sie beachten Abstände zu Leitungen, Baugrund und Schwenkbereich.'),
        ph('Anschlagen', 25, 'Gruppenarbeit', 'Die Gruppen wählen Anschlagpunkte und Anschlagmittel für Pfetten, Gratsparren und vormontierte Teile und legen die Einweisung des Kranführers fest.'),
        ph('Dokumentation', 20, 'Partnerarbeit', 'Die Paare dokumentieren Einrüstung, Absperrung und Richtablauf in einem Formblatt.'),
        ph('Sicherung', 5, 'Plenum', 'Die Klasse benennt den kritischsten Schritt des Ablaufs.'),
    ],
    ('Standort', 'Berücksichtigen die Gruppen Freileitungen und den Schwenkbereich über Nachbargrundstücken?', 'Wenn nicht, auf dem Lageplan die Gefahrenbereiche gemeinsam einzeichnen.'),
    'Begründeter Kranstandort, Auswahl der Anschlagmittel und dokumentierter Richtablauf.',
    None,
    (['Tabellenbuch'], ['Lageplan mit Umgebung', 'Lastkurve eines Baukrans (Beispiel)', 'Merkblatt der Berufsgenossenschaft zu Kranarbeiten (aktuelle Fassung prüfen)']),
    [
        fv('Der Kranführer ist allein für die Sicherheit verantwortlich.', 'Auch wer anschlägt und einweist, trägt Verantwortung. Falsch angeschlagene Lasten gefährden alle.'),
    ],
    ('Ein Gratsparren wiegt 180 kg und soll in 18 m Ausladung gehoben werden. Beschreiben Sie, wie Sie prüfen, ob der Kran geeignet ist.',
     'In der Lastkurve die zulässige Last bei 18 m ablesen, Gewicht von Last und Lastaufnahmemittel addieren, vergleichen. Zusätzlich Anschlagpunkte und Schwerpunkt beachten.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden beurteilen Risiken beim Heben.'),
     gk(5, 'gefoerdert', 'Die Gruppen planen den Ablauf gemeinsam.')],
)

SOLARDACH = idee(
    'Photovoltaik, Solarthermie und Dachflächenfenster in einer Entscheidungsvorlage abwägen',
    'Ein Kunde möchte sein Dachgeschoss ausbauen und überlegt, was auf das Dach soll: Dachflächenfenster, Gaube, Photovoltaik oder Solarthermie. Die Lernenden bereiten eine Entscheidungsvorlage vor, die bauphysikalische und konstruktive Umsetzbarkeit, Gestaltung, Wirtschaftlichkeit und Nachhaltigkeit gegenüberstellt.',
    '2 UE', [11, 15], [7, 11, 13], ['Anforderungen an Dachbauteile hinsichtlich Umsetzbarkeit, Gestaltung, Wirtschaftlichkeit und Nachhaltigkeit'],
    'Wie hilft die Klasse dem Kunden, eine gute Entscheidung für sein Dach zu treffen, ohne ihm etwas aufzudrängen?',
    [
        'Die Lernenden beschreiben Anforderungen an Einbau und Anschluss der Dachbauteile.',
        'Die Lernenden vergleichen die Bauteile nach Umsetzbarkeit, Gestaltung, Wirtschaftlichkeit und Nachhaltigkeit.',
        'Die Lernenden erstellen eine sachliche Entscheidungsvorlage für den Kunden.',
    ],
    [
        'Ich kann erklären, worauf es beim Anschluss eines Dachflächenfensters ankommt.',
        'Ich kann den Ertrag einer Photovoltaikanlage mit Beispielwerten abschätzen.',
        'Ich kann eine Entscheidungsvorlage ohne Wertung gegenüber dem Kunden formulieren.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft stellt das Dach des Kunden vor (Ausrichtung, Neigung, Fläche, Denkmalschutz ja oder nein). Frage: Was will der Kunde eigentlich erreichen?'),
        ph('Erarbeitung', 35, 'Gruppenarbeit', 'Vier Gruppen bearbeiten je ein Bauteil mit Herstellerunterlagen: Einbau und Anschlüsse, Lasten und Verankerung, Belichtung oder Ertrag, Kosten und Förderung als Beispielwerte, Gestaltung, Wartung und Rückbau.'),
        ph('Vorlage', 25, 'Gruppenarbeit', 'Die Gruppen tragen ihre Ergebnisse in eine gemeinsame Entscheidungsvorlage ein. Kombinationen sind erlaubt (zum Beispiel Fenster auf der Nordseite, Photovoltaik auf der Südseite).'),
        ph('Kundengespräch', 15, 'Rollenspiel', 'Zwei Lernende stellen die Vorlage im Rollenspiel einem Kunden vor. Die Klasse achtet darauf, dass sachlich beraten wird.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren, welche Information für den Kunden am wichtigsten war.'),
    ],
    ('Erarbeitung', 'Prüfen die Gruppen auch die Anschlüsse an Dämmung und Luftdichtheit?', 'Wenn nicht, ein Schadensbild an einem undichten Fensteranschluss zeigen.'),
    'Entscheidungsvorlage für den Kunden mit vier Dachbauteilen.',
    ('Interessierte Angehörige oder Bekannte (freiwillig)', 'Die Vorlage ist allgemein gehalten. Wer möchte, nutzt sie für ein Gespräch im eigenen Umfeld. Die Entscheidung bleibt bei den Eigentümern.'),
    (['Herstellerunterlagen', 'Tabellenbuch'], ['Beschreibung des Kundendachs', 'Beispielwerte für Ertrag, Kosten und Förderung (aktuell prüfen)', 'Vorlage Entscheidungsmatrix']),
    [
        fv('Photovoltaik lohnt nur auf Süddächern.', 'Auch Ost- und Westdächer liefern nennenswerte Erträge, verteilt über den Tag. Entscheidend sind Verschattung, Neigung und Verbrauch.'),
        fv('Zimmerer haben mit Solaranlagen nichts zu tun.', 'Lastabtragung, Verankerung und Dachdurchdringungen gehören zu den Aufgaben des Zimmerers, die Elektroinstallation übernimmt das Elektrohandwerk.'),
    ],
    ('Ein Kunde fragt, ob er wegen der Photovoltaik auf ein Dachflächenfenster verzichten muss. Antworten Sie sachlich mit zwei Gesichtspunkten.',
     'Zum Beispiel Flächenaufteilung nach Ausrichtung, Belichtung des Wohnraums, Abstände und Anschlüsse, Kosten. Gute Antworten zeigen Möglichkeiten und überlassen die Entscheidung dem Kunden.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Gestaltung, Wirtschaftlichkeit und Nachhaltigkeit ab.'),
     gk(6, 'gefoerdert', 'Die Lernenden bereiten eine Entscheidung vor, die andere treffen.')],
)

BEWOHNT = idee(
    'Einbau eines Dachbauteils im bewohnten Haus planen',
    'Eine Gaube oder ein Dachflächenfenster wird in ein bewohntes Haus eingebaut. Die Lernenden planen Schutzmaßnahmen für Innenraum und Bewohner, Absturzsicherung auf dem Dach mit Gefährdungsbeurteilung und die Abstimmung mit den Bewohnern.',
    '2 UE', [15], [3, 8, 11], ['Schutzmaßnahmen für den bewohnten Innenraum und die Bewohner', 'Gefährdungsbeurteilung und Schutzmaßnahmen auf dem Dach'],
    'Wie baut das Team ein, ohne die Bewohner zu gefährden oder unnötig zu belasten?',
    [
        'Die Lernenden planen Staub-, Lärm- und Witterungsschutz für den Innenraum.',
        'Die Lernenden erstellen eine Gefährdungsbeurteilung für die Arbeiten auf dem Dach.',
        'Die Lernenden formulieren eine verständliche Information für die Bewohner.',
    ],
    [
        'Ich kann drei Schutzmaßnahmen für den Innenraum nennen.',
        'Ich kann Dachfanggerüst, Dachschutzwand und persönliche Schutzausrüstung gegen Absturz unterscheiden.',
        'Ich kann eine Bewohnerinformation klar und höflich formulieren.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft schildert: Eine ältere Bewohnerin lebt allein im Haus und arbeitet im Homeoffice im Raum unter dem Einbauort. Frage: Was bedeutet die Baustelle für sie?'),
        ph('Innenraum', 25, 'Gruppenarbeit', 'Die Gruppen planen Abdeckung, Staubschutzwände, Absaugung, Wetterschutz bei geöffnetem Dach, Arbeitszeiten und Reinigung.'),
        ph('Dach', 25, 'Gruppenarbeit', 'Die Gruppen erstellen eine Gefährdungsbeurteilung für die Dacharbeiten und legen Schutzmaßnahmen fest (Dachfanggerüst, Dachschutzwand, Anseilschutz) mit Checkliste zur Prüfung.'),
        ph('Information', 20, 'Partnerarbeit', 'Die Paare schreiben eine Information an die Bewohnerin: Ablauf, Zeiten, Einschränkungen, Ansprechperson.'),
        ph('Sicherung', 10, 'Plenum', 'Zwei Informationen werden vorgelesen und auf Verständlichkeit geprüft.'),
    ],
    ('Information', 'Ist die Information ohne Fachbegriffe verständlich?', 'Wenn nicht, gemeinsam Fachbegriffe durch Alltagssprache ersetzen.'),
    'Schutzplan für den Innenraum, Gefährdungsbeurteilung mit Checkliste und eine Bewohnerinformation.',
    None,
    (['Merkblätter der Berufsgenossenschaft (aktuelle Fassung prüfen)'], ['Fallbeschreibung', 'Formblatt Gefährdungsbeurteilung', 'Checkliste Absturzsicherung']),
    [
        fv('Was im Haus passiert, ist Sache der Bewohner.', 'Wer im bewohnten Haus arbeitet, ist für den Schutz vor Staub, Nässe und Gefahren durch die eigene Arbeit verantwortlich.'),
    ],
    ('Während des Einbaus zieht ein Gewitter auf, das Dach ist offen. Beschreiben Sie Ihr Vorgehen.',
     'Arbeiten auf dem Dach sicher beenden, Öffnung mit vorbereiteter Plane wetterfest schließen, Innenraum kontrollieren, Bewohner informieren. Gute Antworten nennen die vorbereitete Abdeckung als Teil der Planung.'),
    [gk(11, 'gefoerdert', 'Die Lernenden versetzen sich in die Lage der Bewohner.'),
     gk(4, 'ueberpruefbar', 'Die Lernenden beurteilen Gefährdungen auf dem Dach.')],
)

HYBRID = idee(
    'Verbundkonstruktionen nach Herstellung und Rückbau vergleichen',
    'Die Lernenden vergleichen für eine Decke oder Wand eine Holz-Beton-Verbundkonstruktion, eine Massivholzkonstruktion und eine Hybridkonstruktion mit Stahl. Sie bewerten die Möglichkeiten einer nachhaltigen Herstellung und des Rückbaus und entwickeln Vorschläge zur Optimierung der gewählten Konstruktion.',
    '2 UE', [13], [9, 12, 13], ['Nachhaltige Herstellung und Rückbau von Verbundkonstruktionen', 'Konstruktionsauswahl hinsichtlich Nachhaltigkeit reflektieren und optimieren'],
    'Wie wird eine Verbundkonstruktion gebaut, damit sie sich am Ende ihrer Nutzung wieder trennen lässt?',
    [
        'Die Lernenden beschreiben Aufbau und Tragwirkung verschiedener Verbundkonstruktionen.',
        'Die Lernenden bewerten Herstellung, Transport und Rückbau.',
        'Die Lernenden schlagen Optimierungen für Trennbarkeit und Materialeinsatz vor.',
    ],
    [
        'Ich kann erklären, wie Holz und Beton in einer Verbunddecke zusammenwirken.',
        'Ich kann lösbare und nicht lösbare Verbindungen unterscheiden.',
        'Ich kann einen Vorschlag zur besseren Trennbarkeit begründen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt ein Foto vom Abriss eines Gebäudes mit gemischtem Bauschutt. Frage: Was müsste ein Gebäude können, damit man es später wieder auseinanderbauen kann?'),
        ph('Erarbeitung', 30, 'Gruppenarbeit', 'Drei Gruppen bearbeiten je eine Konstruktion mit Herstellerunterlagen: Aufbau, Tragwirkung, Materialien, Verbindungsmittel, Gewicht, Herstellung im Werk oder vor Ort.'),
        ph('Rückbau', 25, 'Gruppenarbeit', 'Die Gruppen beschreiben, wie ihre Konstruktion in 60 Jahren zurückgebaut wird: welche Teile sich trennen lassen, was wiederverwendet, recycelt oder entsorgt wird.'),
        ph('Optimierung', 20, 'Plenum', 'Die Klasse sammelt Vorschläge zur Optimierung (lösbare Verbinder, Trennlagen, Elementierung, Kennzeichnung der Materialien) und ordnet sie nach Aufwand.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren einen Vorschlag mit Begründung.'),
    ],
    ('Rückbau', 'Unterscheiden die Gruppen Wiederverwenden und Recyceln?', 'Wenn nicht, am Beispiel eines Balkens zeigen, was ganz bleibt und was zerkleinert wird.'),
    'Vergleich dreier Verbundkonstruktionen mit Rückbaukonzept und Optimierungsvorschlägen.',
    None,
    (['Tabellenbuch'], ['Herstellerunterlagen zu Verbundsystemen', 'Foto eines Abrisses mit gemischtem Bauschutt']),
    [
        fv('Rückbau ist Sache des Abbruchunternehmens, nicht des Zimmerers.', 'Ob sich ein Bauteil trennen lässt, entscheidet sich bei Planung und Einbau. Der Zimmerer legt mit Verbindungen und Schichten den Grundstein.'),
    ],
    ('Nennen Sie zwei Maßnahmen, mit denen eine Holz-Beton-Verbunddecke beim Rückbau besser getrennt werden kann.',
     'Zum Beispiel Trennlage zwischen Holz und Beton bei vorgefertigten Elementen, lösbare Verbindungsmittel, Elementierung mit Kennzeichnung. Gute Antworten nennen die Folgen für Tragwirkung und Aufwand.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden denken die Konstruktion bis zum Rückbau voraus.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Tragwirkung, Aufwand und Trennbarkeit ab.')],
)

BINDER = idee(
    'Hallenbinder nach Materialeinsatz, Dauerhaftigkeit und Arbeitsablauf beurteilen',
    'Für eine Lagerhalle vergleichen die Lernenden einen Brettschichtholzbinder als Vollwandträger und einen Fachwerkbinder mit Nagelplatten. Sie bewerten Holzbedarf, Herstellung, Transport, Montage und Dauerhaftigkeit und entwickeln Vorschläge für nachhaltiges Handeln bei Fertigung und Richten.',
    '2 UE', [10, 17], [9, 12], ['Vorschläge für nachhaltiges Handeln und Dauerhaftigkeit und Nachhaltigkeit der Binderkonstruktion'],
    'Welcher Binder trägt die Halle mit wenig Material, lässt sich gut montieren und hält lange?',
    [
        'Die Lernenden unterscheiden Binderarten und ihre statischen Systeme.',
        'Die Lernenden vergleichen Holzbedarf, Transport und Montage zweier Binderarten.',
        'Die Lernenden beurteilen Dauerhaftigkeit und Nachhaltigkeit und formulieren Vorschläge.',
    ],
    [
        'Ich kann Vollwandträger und Fachwerkträger unterscheiden.',
        'Ich kann erklären, warum ein Fachwerkbinder oft weniger Holz braucht.',
        'Ich kann zwei Voraussetzungen für eine lange Nutzungsdauer eines Binders nennen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos einer Halle mit Brettschichtholzbindern und einer mit Fachwerkbindern. Frage: Was ist gleich, was ist verschieden?'),
        ph('Vergleich', 30, 'Partnerarbeit', 'Die Paare vergleichen anhand von Beispielplänen Holzvolumen je Binder, Verbindungsmittel, Gewicht, Transportlänge und Montageaufwand.'),
        ph('Dauerhaftigkeit', 20, 'Gruppenarbeit', 'Die Gruppen sammeln Einflüsse auf die Dauerhaftigkeit: Feuchte und Nutzung der Halle, Korrosion der Verbindungsmittel, konstruktiver Holzschutz, Kontrolle und Wartung.'),
        ph('Vorschläge', 25, 'Gruppenarbeit', 'Die Gruppen formulieren Vorschläge für nachhaltiges Handeln bei Fertigung und Richten (zum Beispiel Verschnitt, Transportplanung, Schutz vor Nässe, ergonomische Hebehilfen) und schätzen Aufwand und Nutzen ein.'),
        ph('Sicherung', 5, 'Plenum', 'Die Klasse hält die drei überzeugendsten Vorschläge fest.'),
    ],
    ('Vergleich', 'Wird auch das Gewicht für Transport und Montage berücksichtigt?', 'Wenn nicht, fragen, welche Hebeeinrichtung für jeden Binder nötig ist.'),
    'Vergleich zweier Binderarten, Einflüsse auf die Dauerhaftigkeit und Vorschläge für nachhaltiges Handeln.',
    None,
    (['Tabellenbuch'], ['Beispielpläne eines Vollwand- und eines Fachwerkbinders', 'Fotos von Hallen']),
    [
        fv('Ein größerer Querschnitt hält automatisch länger.', 'Die Dauerhaftigkeit hängt vor allem von Feuchte, Holzschutz und Verbindungen ab. Überdimensionierung verbraucht Material ohne Gewinn an Lebensdauer.'),
    ],
    ('Die Halle soll als Reithalle mit hoher Luftfeuchte genutzt werden. Nennen Sie zwei Folgen für die Wahl und Ausführung der Binder.',
     'Zum Beispiel korrosionsgeschützte Verbindungsmittel, Nutzungsklasse beachten, Belüftung und konstruktiver Holzschutz, regelmäßige Kontrolle. Gute Antworten verbinden Nutzung und Konstruktion.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Material, Aufwand und Dauerhaftigkeit ab.')],
)

SANIERUNG = idee(
    'Sanierungskonzept für Steildach und Außenwand mit nachwachsenden Rohstoffen erstellen',
    'Die Lernenden analysieren ein Bestandsgebäude mit Wärmebildern und Messergebnissen einer Luftdichtheitsprüfung, erfassen die Mängel und erstellen ein Sanierungskonzept für Dach und Außenwand. Dabei nutzen sie vorrangig nachwachsende Rohstoffe, planen Abfallvermeidung und verbessern den sommerlichen Wärmeschutz.',
    '3 UE', [11, 12], [7, 11, 12, 13], ['Wirtschaftliche und nachhaltige Sanierung mit nachwachsenden Rohstoffen und Abfallvermeidung', 'Analyse und Maßnahmen gegen Wärmeverlust und Feuchteschäden'],
    'Wie macht die Klasse ein altes Haus fit für die nächsten Jahrzehnte, mit möglichst wenig neuem Material und Abfall?',
    [
        'Die Lernenden werten Wärmebilder und Ergebnisse einer Luftdichtheitsprüfung aus.',
        'Die Lernenden planen Maßnahmen für Dach und Außenwand mit nachwachsenden Rohstoffen.',
        'Die Lernenden planen Abfallvermeidung und begründen das Konzept gegenüber dem Kunden.',
    ],
    [
        'Ich kann auf einem Wärmebild Wärmebrücken und Undichtheiten erkennen.',
        'Ich kann zwei Sanierungsmaßnahmen mit nachwachsenden Dämmstoffen beschreiben.',
        'Ich kann erklären, wie bei der Sanierung Abfälle vermieden werden.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Lehrkraft zeigt Wärmebilder eines Hauses aus den 1970er Jahren und die Beschreibung der Bewohner (kalte Ecken, Schimmel im Schlafzimmer, heißes Dachgeschoss). Frage: Welche Ursachen vermutet die Klasse?'),
        ph('Analyse', 30, 'Gruppenarbeit', 'Die Gruppen werten Wärmebilder und Messprotokoll aus, markieren Mängel auf einem Schnitt und ordnen Ursachen zu (Wärmebrücke, Leckage, fehlende Dämmung, Feuchte).'),
        ph('Konzept', 45, 'Gruppenarbeit', 'Die Gruppen planen Maßnahmen für Dach und Außenwand: Dämmstoffe aus nachwachsenden Rohstoffen, Luftdichtheit, sommerlicher Wärmeschutz, Erhalt vorhandener Bauteile, Abfallvermeidung beim Rückbau. Sie schätzen den Materialbedarf ab.'),
        ph('Vorstellung', 30, 'Plenum', 'Die Gruppen stellen ihr Konzept als Kundenberatung vor. Die Klasse prüft, ob die Mängel behoben sind und ob die Maßnahmen wirtschaftlich vertretbar sind.'),
        ph('Sicherung', 15, 'Einzelarbeit', 'Alle schreiben eine kurze Begründung, warum ihr Konzept nachhaltig ist, mit Bezug auf Material, Energie und Abfall.'),
    ],
    ('Konzept', 'Werden vorhandene Bauteile erhalten, wo es möglich ist?', 'Wenn alles ausgebaut wird, fragen, welche Schicht noch funktionsfähig ist und bleiben kann.'),
    'Mängelanalyse und Sanierungskonzept mit Materialbedarf und Begründung.',
    ('Kunden (Rollenspiel), freiwillig: eigenes Umfeld', 'Das Konzept wird als Kundenberatung vorgestellt. Wer möchte, nutzt die Mängelanalyse für ein Gespräch über ein Gebäude im eigenen Umfeld, ohne Bewertung der Eigentümer.'),
    (['Tabellenbuch'], ['Wärmebilder und Messprotokoll einer Luftdichtheitsprüfung (Beispiel)', 'Schnittzeichnung des Bestandsgebäudes', 'Herstellerunterlagen nachwachsender Dämmstoffe (Beispielwerte, aktuell prüfen)']),
    [
        fv('Bei einer Sanierung muss alles raus.', 'Funktionsfähige Bauteile zu erhalten spart Material, Kosten und Abfall. Die Analyse zeigt, was bleiben kann.'),
        fv('Eine dichtere Hülle führt zu Schimmel.', 'Schimmel entsteht durch Tauwasser an kalten Stellen und durch Feuchte. Eine luftdichte, gut gedämmte Hülle mit angepasstem Lüften verringert das Risiko.'),
    ],
    ('Das Wärmebild zeigt an der Traufe einen dunklen, also kalten Bereich innen. Nennen Sie eine mögliche Ursache und eine Maßnahme.',
     'Zum Beispiel fehlende oder verrutschte Dämmung, Luftundichtheit an der Fußpfette. Maßnahme: Dämmung schließen, Luftdichtheitsschicht anschließen. Gute Antworten verbinden Bild, Ursache und Maßnahme.'),
    [gk(3, 'ueberpruefbar', 'Die Lernenden verbinden Messwerte, Bauphysik und Materialwahl.'),
     gk(2, 'ueberpruefbar', 'Die Lernenden planen für die künftige Nutzung des Gebäudes.')],
)

RUECKBAU = idee(
    'Rückbau mit Gefahrstoffverdacht und Wertstofftrennung planen',
    'Vor der Sanierung eines Dachs aus den 1960er Jahren planen die Lernenden den Rückbau: Sie prüfen den Verdacht auf Asbest (zum Beispiel Faserzementplatten), alte Mineralwolle und Holzschutzmittel, legen Arbeitsschutz fest und organisieren die Trennung der Stoffe für Wiederverwertung oder Entsorgung.',
    '2 UE', [4, 11], [3, 12], ['Arbeitsschutz bei Asbest und Mineralfaserdämmung', 'Umweltschonende Wiederverwertung oder Entsorgung beim Rückbau'],
    'Wie baut das Team das alte Dach so zurück, dass alle gesund bleiben und möglichst viel wiederverwertet wird?',
    [
        'Die Lernenden erkennen Bauteile mit Gefahrstoffverdacht im Bestand.',
        'Die Lernenden legen fest, wann eine Fachfirma mit Sachkunde zuständig ist.',
        'Die Lernenden planen die Trennung der Stoffe nach Wiederverwendung, Recycling und Entsorgung.',
    ],
    [
        'Ich kann drei Bauteile nennen, bei denen im Altbau Gefahrstoffe vorkommen können.',
        'Ich kann erklären, warum bei Asbestverdacht die Arbeit unterbrochen wird.',
        'Ich kann einen Plan zur Trennung der Rückbaustoffe erstellen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos eines Altbaudachs mit Wellplatten, alter Dämmung und behandelten Hölzern. Frage: Was darf man hier nicht einfach abreißen?'),
        ph('Gefahrstoffe', 25, 'Gruppenarbeit', 'Die Gruppen ordnen Bauteile möglichen Gefahrstoffen zu und entnehmen Merkblättern der Berufsgenossenschaft, welche Arbeiten nur mit Sachkunde und Anzeige zulässig sind.'),
        ph('Trennplan', 30, 'Gruppenarbeit', 'Die Gruppen erstellen einen Trennplan: Ziegel und Balken zur Wiederverwendung, Holz nach Altholzkategorie, Metall, Dämmstoffe, gefährliche Abfälle. Sie planen Container, Kennzeichnung und Nachweise.'),
        ph('Abgleich', 20, 'Plenum', 'Die Gruppen vergleichen ihre Pläne. Die Klasse klärt offene Fragen zur Zuständigkeit.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren das Vorgehen bei einem Gefahrstoffverdacht.'),
    ],
    ('Trennplan', 'Wird behandeltes Altholz getrennt von unbehandeltem erfasst?', 'Wenn nicht, die Altholzkategorien kurz gemeinsam ansehen.'),
    'Zuordnung der Gefahrstoffverdachte und Trennplan für den Rückbau.',
    None,
    (['Tabellenbuch'], ['Fotos eines Altbaudachs', 'Merkblätter der Berufsgenossenschaft zu Asbest, Mineralwolle und Holzschutzmitteln (aktuelle Fassung prüfen)', 'Übersicht der Altholzkategorien']),
    [
        fv('Asbestplatten kann man mit Schutzmaske selbst abnehmen.', 'Arbeiten an asbesthaltigen Bauteilen sind nur mit Sachkunde, Anzeige und besonderen Schutzmaßnahmen zulässig. Bei Verdacht wird die Arbeit unterbrochen.'),
        fv('Altholz ist immer Abfall.', 'Unbehandeltes, gut erhaltenes Holz kann wiederverwendet oder stofflich verwertet werden. Behandeltes Holz wird nach Kategorie getrennt.'),
    ],
    ('Beim Abdecken eines Schuppendachs finden Sie Wellplatten aus den 1970er Jahren. Beschreiben Sie Ihr Vorgehen.',
     'Arbeit nicht beginnen oder unterbrechen, Vorgesetzte informieren, Material prüfen lassen, bei Asbest nur durch sachkundige Fachkräfte mit Anzeige ausbauen lassen, Entsorgung als gefährlicher Abfall.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefahren und handeln vorsichtig.')],
)

PROTHESE = idee(
    'Schadhaften Fachwerkbalken mit einer Holzprothese erhalten',
    'An einem historischen Fachwerk ist ein Ständer am Fuß durch Feuchte zerstört. Die Lernenden dokumentieren den Schaden, ermitteln die Ursache und planen eine Prothese mit traditioneller Verbindung, sodass möglichst viel originale Bausubstanz erhalten bleibt. Sie vergleichen die Reparatur mit dem Austausch des ganzen Ständers.',
    '2 UE', [5, 19], [11, 12, 15], ['Erhaltenswerte Bausubstanz erkennen und Schadensursachen ermitteln'],
    'Wie viel vom alten Holz lässt sich retten, und warum lohnt sich das?',
    [
        'Die Lernenden dokumentieren einen Schaden und ermitteln seine Ursache.',
        'Die Lernenden planen eine Prothese mit geeigneter Verbindung.',
        'Die Lernenden vergleichen Reparatur und Austausch nach Bausubstanz, Material, Aufwand und Denkmalschutz.',
    ],
    [
        'Ich kann einen Schaden mit Foto, Skizze und Beschreibung dokumentieren.',
        'Ich kann eine Verbindung für eine Prothese auswählen und begründen.',
        'Ich kann erklären, warum der Erhalt originaler Bausubstanz wichtig ist.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Fotos eines Fachwerkhauses in der Region und eines zerstörten Ständerfußes. Frage: Warum ist das Holz hier kaputt, und was würde der Denkmalschutz sagen?'),
        ph('Dokumentation', 20, 'Partnerarbeit', 'Die Paare dokumentieren den Schaden anhand von Fotos oder einem Werkstück: Lage, Ausmaß, Ursache (Spritzwasser, Sockel, Anstrich), weitere Prüfung (Bohrwiderstand).'),
        ph('Planung', 35, 'Gruppenarbeit', 'Die Gruppen planen die Prothese: Schnittführung, Verbindung (zum Beispiel schräges Blatt, Zapfen), Holzart und Feuchte des Ersatzholzes, temporäre Abfangung, Behebung der Ursache.'),
        ph('Vergleich', 20, 'Plenum', 'Die Klasse vergleicht Prothese und Austausch nach erhaltener Substanz, Materialbedarf, Aufwand und Anforderungen des Denkmalschutzes.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren, warum die Ursache behoben werden muss.'),
    ],
    ('Planung', 'Beheben die Gruppen auch die Schadensursache?', 'Wenn nicht, fragen, was mit der neuen Prothese in zehn Jahren geschieht.'),
    'Schadensdokumentation, Planung einer Prothese und Vergleich mit dem Austausch.',
    None,
    (['Werkstück mit Schaden oder Fotos', 'Tabellenbuch'], ['Fotos eines Fachwerkhauses der Region', 'Skizzenvorlage für Holzverbindungen']),
    [
        fv('Neues Holz ist immer besser als altes.', 'Altes, trockenes Holz ist oft sehr tragfähig. Sein Erhalt spart Material und bewahrt die historische Substanz.'),
    ],
    ('Ein Bauherr möchte den ganzen Ständer erneuern, weil es schneller geht. Nennen Sie ihm zwei Gründe für eine Prothese.',
     'Mehr originale Bausubstanz bleibt erhalten (Denkmalschutz, Wert des Hauses), weniger Eingriff in angrenzende Bauteile und Gefache, geringerer Materialbedarf. Gute Antworten bleiben sachlich und nennen auch den Aufwand.'),
    [gk(1, 'gefoerdert', 'Die Lernenden betrachten das Gebäude als Teil der Baukultur.'),
     gk(8, 'ueberpruefbar', 'Die Lernenden wägen Erhalt, Aufwand und Kosten ab.')],
)

ALTHOLZSCHUTZ = idee(
    'Holzschutz im Fachwerk planen und belastetes Altholz sicher handhaben',
    'Die Lernenden planen für eine Fachwerksanierung den Schutz des Holzes und ziehen dabei konstruktive Maßnahmen chemischen vor. Sie prüfen, ob altes Holz mit früheren Holzschutzmitteln belastet sein kann, und legen Gesundheitsschutz und Entsorgung fest.',
    '2 UE', [2, 19], [3, 12, 15], ['Konstruktiver und chemischer Holzschutz unter bauphysikalischen und ökologischen Anforderungen', 'Umgang mit Gefahrstoffen, Gesundheitsschutz und Entsorgung'],
    'Wie schützt die Klasse das Fachwerk für die nächsten hundert Jahre, ohne Menschen und Umwelt zu belasten?',
    [
        'Die Lernenden ordnen Holzschutzmaßnahmen nach dem Vorrang konstruktiv vor chemisch.',
        'Die Lernenden erkennen Hinweise auf frühere Holzschutzmittel im Altholz.',
        'Die Lernenden planen Gesundheitsschutz und Entsorgung beim Bearbeiten belasteten Holzes.',
    ],
    [
        'Ich kann drei Maßnahmen des konstruktiven Holzschutzes am Fachwerk nennen.',
        'Ich kann erklären, warum chemischer Holzschutz nur bei Bedarf eingesetzt wird.',
        'Ich kann beschreiben, wie belastetes Altholz entsorgt wird.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt dunkel verfärbte Balken aus einem Dachstuhl der 1970er Jahre und ein altes Holzschutzmittelgebinde (Foto). Frage: Was kann in diesem Holz stecken?'),
        ph('Holzschutz', 30, 'Gruppenarbeit', 'Die Gruppen planen den Holzschutz für ein sanierungsbedürftiges Fachwerk: Sockel, Spritzwasserschutz, Wetterseite, Ausfachung, diffusionsoffene Anstriche. Sie prüfen, wo chemischer Schutz nach den Regeln der Technik nötig wäre.'),
        ph('Altholz', 25, 'Gruppenarbeit', 'Die Gruppen entnehmen Merkblättern, wie frühere Holzschutzmittel (zum Beispiel PCP, Lindan) erkannt und behandelt werden, und planen Staubschutz, Absaugung, Schutzausrüstung und Entsorgung als gefährlicher Abfall.'),
        ph('Abgleich', 20, 'Plenum', 'Die Klasse vergleicht die Planungen und hält fest, welche Fragen eine Analyse durch Fachleute klärt.'),
        ph('Sicherung', 5, 'Einzelarbeit', 'Alle notieren den Vorrang des konstruktiven Holzschutzes mit Begründung.'),
    ],
    ('Holzschutz', 'Beginnen die Gruppen mit konstruktiven Maßnahmen?', 'Wenn sofort ein Mittel gewählt wird, nach der Ursache des Schadens fragen.'),
    'Holzschutzplanung für ein Fachwerk und Regeln für den Umgang mit belastetem Altholz.',
    None,
    (['Tabellenbuch'], ['Fotos von belastetem Altholz', 'Merkblätter zu früheren Holzschutzmitteln und zur Entsorgung von Altholz (aktuelle Fassung prüfen)']),
    [
        fv('Viel Holzschutzmittel hilft viel.', 'Chemischer Holzschutz wird nur eingesetzt, wenn konstruktive Maßnahmen nicht genügen. Überdosierung belastet Gesundheit und Umwelt ohne zusätzlichen Schutz.'),
        fv('Altes Holz ist unbedenklich, weil die Mittel längst verflogen sind.', 'Manche früheren Wirkstoffe sind langlebig und gelangen beim Bearbeiten mit dem Staub in die Atemluft.'),
    ],
    ('Ein Kunde möchte die alten Balken seines Fachwerks abschleifen und offen zeigen. Was klären Sie vorher?',
     'Ob die Balken mit früheren Holzschutzmitteln behandelt wurden (Analyse), Schutzmaßnahmen beim Schleifen, Entsorgung des Staubs. Gute Antworten nennen den Schutz der Bewohner.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken und wägen Schutzmaßnahmen ab.'),
     gk(2, 'gefoerdert', 'Die Lernenden planen den Holzschutz für eine lange Nutzungsdauer.')],
)

# ================================================================ Lernfelder


def lf(nr, titel, jgst, fach, stunden, fpl, fundstelle, kompetenz, bezuege, ideen, hinweis=''):
    return {'nr': nr, 'titel': titel, 'jgst': jgst, 'fach': fach, 'stunden': stunden, 'fpl': fpl,
            'fundstelle': fundstelle, 'kompetenz': kompetenz, 'bezuege': bezuege, 'ideen': ideen, 'hinweis': hinweis}


RLP = lambda n: f'Im KMK-Rahmenlehrplan Lernfeld {n}. Die LPSV nummeriert die fachlichen Pflichtfächer nicht, die Nummer hier setzt die Zählung des Berufsgrundschuljahres fort.'

# LF 1 bis 4 aus dem BGJ Holztechnik (gemeinsame Lernfelder), Fundstellen auf LP BGJ umgestellt.
with open('data/berufe/bgj-holztechnik.json', encoding='utf8') as h:
    BGJ_HO = json.load(h)
LF_GEMEINSAM = []
for x in copy.deepcopy([l for l in BGJ_HO['lernfelder'] if l['nr'] <= 4]):
    x['fundstelle'] = x['fundstelle'].replace('LPR', 'LP BGJ')
    for b in x.get('bezuege', []):
        b['fundstelle'] = b['fundstelle'].replace('LPR', 'LP BGJ')
    LF_GEMEINSAM.append(x)

LF_BGJ = LF_GEMEINSAM + [
    lf(5, 'Wand- und Deckenkonstruktionen herstellen', '10', 'wdk', 136, 82, 'LP BGJ S. 23 f.',
       'Historische Wand- und Deckenkonstruktionen (Fachwerk, Blockbau) und ihren Erhaltungswert erläutern, mit modernen Systemen vergleichen, einfache Wand- und Deckenkonstruktionen nach gestalterischen, konstruktiven, statischen und bauphysikalischen Anforderungen entwickeln, Materialbedarf und U-Wert ermitteln, Bauprodukte und Verbindungen wählen, Ausführungszeichnungen erstellen und die Bauteile rationell fertigen.',
       [
           bz('direkt', 'U-Wert und energetischer Standard der Wandkonstruktion', 'Die Schülerinnen und Schüler berücksichtigen bauphysikalische Anforderungen (Wärme- und Schallschutz, energetischer Standard, Wind- und Luftdichtheit) und ermitteln die Wärmedämmkennwerte (U-Wert).', B(23, 'Absatz 4'), [7, 13]),
           bz('indirekt', 'Auswahl der Bauprodukte für Wand und Decke', 'Sie entscheiden sich für die geeigneten Bauprodukte (Dämmstoff, BSH, KVH, Holzwerkstoffe, Gipsfaserplatte). Rohstoff, Herkunft und Entsorgung der Bauprodukte lassen sich als weitere Kriterien einbeziehen.', B(23, 'Absatz 4'), [12, 15]),
       ],
       [WANDUWERT]),
    lf(6, 'Einfache Pfetten- und Sparrendächer herstellen', '10', 'dk', 136, 76, 'LP BGJ S. 25',
       'Dachtragwerke und ihre funktions- und konstruktionsbedingten Anforderungen erläutern, Lastabtragung und Aussteifung für ein einfaches Pfetten- oder Sparrendach planen, Abbundmaße ermitteln und einen Abbundplan erstellen, das Dachtragwerk nach herkömmlichen, rechnerischen und CNC-unterstützten Techniken fertigen und vergleichen und Mängel analysieren.',
       [
           bz('indirekt', 'Herkömmliche und CNC-unterstützte Herstellung des Dachtragwerks', 'Die Schülerinnen und Schüler vergleichen den Arbeitsablauf und die Herstellungsweise nach herkömmlichen (Aufriss), rechnerischen, EDV- und CNC-unterstützten Techniken (Abbund Software). Daran lassen sich Materialeinsatz, Verschnitt und körperliche Belastung vergleichen.', B(25, 'Absatz 5'), [8, 9, 12]),
       ],
       [ABBUND]),
    lf(7, 'Dacheindeckungen mit Dachziegeln und -steinen herstellen', '10', 'dk', 68, 32, 'LP BGJ S. 26',
       'Schutzaufgaben und Konstruktionsprinzipien des Daches erläutern, Anforderungen wie Regensicherheit und Flugschnee nach Dachneigung, Nutzung und klimatischen Verhältnissen ableiten, die Deckung objektspezifisch und unter Berücksichtigung der regionalen Baukultur planen, Maßnahmen zur Arbeitssicherheit dokumentieren, ein Dach eindecken und Deckarten vergleichen.',
       [
           bz('direkt', 'Arbeitssicherheit und Gesundheitsschutz beim Eindecken', 'Die Schülerinnen und Schüler dokumentieren die notwendigen Maßnahmen zur Arbeitssicherheit und zum Gesundheitsschutz (Dachlatten als Arbeitsplatz, Absturzsicherungen).', B(26, 'Absatz 4'), [3, 8], zitat=True),
           bz('indirekt', 'Anforderungen an die Dachdeckung nach klimatischen Verhältnissen', 'Sie identifizieren vorhandene Anforderungen (Regensicherheit, Treibregen, Flugschnee, Eisschanzen, Flugfeuer) und beschreiben unter Berücksichtigung relevanter Faktoren (Dachneigung, Nutzung, Konstruktion, klimatische Verhältnisse) die notwendigen konstruktiven Maßnahmen. Hier lässt sich die Anpassung an häufigere Wetterextreme aufgreifen.', B(26, 'Absatz 2'), [13]),
           bz('indirekt', 'Optisches Erscheinungsbild und regionale Baukultur', 'Die Schülerinnen und Schüler planen objektspezifisch das Decken eines geneigten Daches. Dabei berücksichtigen sie auch das optische Erscheinungsbild und die regionale Baukultur (Ortgangausbildung).', B(26, 'Absatz 3'), [11], zitat=True),
       ],
       [ABSTURZ, DACHKLIMA]),
    lf(8, 'Fundamente und Sockel herstellen', '10', 'ghk', 102, 60, 'LP BGJ S. 27 f.',
       'Vermessungsarbeiten durchführen, eine Gründung nach Baugrund ermitteln, Baugruben herstellen, Stahlbetonbauteil und einschaliges Mauerwerk planen, Schalung und Bewehrung herstellen, betonieren und mauern, dabei Unfallverhütung, Ergonomie und Umweltbelastungen beachten und die Baustoffe nach wirtschaftlichen, umweltverträglichen und nachhaltigen Aspekten beurteilen.',
       [
           bz('explizit', 'Vor- und Nachteile der Baustoffe hinsichtlich wirtschaftlicher, umweltverträglicher und nachhaltiger Aspekte', 'Sie beschreiben die Vor- und Nachteile der verwendeten Baustoffe hinsichtlich wirtschaftlicher, umweltverträglicher sowie nachhaltiger Aspekte.', B(28, 'Absatz 2'), [9, 12, 13], zitat=True),
           bz('explizit', 'Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft', 'Sie achten auf […] Möglichkeiten zur Vermeidung betriebsbedingter Belastungen für Umwelt und Gesellschaft im eigenen Aufgabenbereich (Entsorgung, Recycling).', B(27, 'Absatz 6'), [12], zitat=True),
           bz('direkt', 'Unfallverhütung und Hautschutz beim Betonieren', 'Sie achten auf die Unfallverhütungsvorschriften (Hautschutz, Augenschutz) und ergonomische Arbeitsabläufe.', B(27, 'Absatz 6'), [3, 8], zitat=True),
       ],
       [BETON, HAUTSCHUTZ]),
    lf(9, 'Einfache Holzbaukonstruktionen planen und herstellen', '10', 'ghk', 68, 38, 'LP BGJ S. 29',
       'Anforderungen an eine Holzbaukonstruktion in einer Anforderungsliste erfassen, Entwürfe im Team entwickeln und präsentieren, Fertigungsunterlagen erstellen, die Fertigung im Projektteam organisieren, rationell und unter Beachtung der Gefährdungsbeurteilung herstellen, Projektfortschritte steuern, dokumentieren und präsentieren (Richtspruch) und die Qualität bewerten.',
       [
           bz('explizit', 'Ästhetische, funktionale, technisch-konstruktive und ökologisch-ökonomische Erfordernisse in Einklang bringen', 'Hierbei bringen sie die ästhetischen und funktionalen Anforderungen mit den technisch-konstruktiven sowie den ökologisch-ökonomischen Erfordernissen in Einklang.', B(29, 'Kernkompetenz'), [11, 12, 15], zitat=True),
           bz('direkt', 'Gefährdungsbeurteilung und Unfallverhütung bei Gerüst und Leiter', 'Dabei beachten sie die Gefährdungsbeurteilung und Unfallverhütungsvorschriften (Arbeitsgerüst, Leitern) und führen die Arbeiten umsichtig aus.', B(29, 'Absatz 4'), [3, 8], zitat=True),
       ],
       [PROJEKT9, GERUEST]),
]

LF_FACH = [
    lf(10, 'Gleich geneigte Dächer planen und richten', '11', 'gd', 54, None, 'LPSV S. 13',
       'Auftragsbezogene Vorgaben analysieren, Dachformen und Verbindungstechniken unterscheiden, Pfetten- und Sparrendächer sowie Hänge- und Sprengwerke entwerfen und planen, wahre Längen und Flächen ermitteln, Zeichnungen und Materiallisten erstellen, Arbeitsabläufe unter ergonomischen, ökologischen und ökonomischen Gesichtspunkten beschreiben, Dachkonstruktionen fertigen und errichten, prüfen und bewerten.',
       [
           bz('explizit', 'Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich', 'Sie beschreiben die Arbeitsabläufe unter Berücksichtigung ergonomischer, ökologischer und ökonomischer Gesichtspunkte und entwickeln Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich.', P(13, 'Planen'), [8, 12], zitat=True),
           bz('explizit', 'Bewertung von Maschineneinsatz, Arbeitsablauf und Dachkonstruktion nach wirtschaftlichen und umweltverträglichen Aspekten', 'Die Schülerinnen und Schüler bewerten den Maschineneinsatz, den Arbeitsablauf und die Dachkonstruktion hinsichtlich wirtschaftlicher und umweltverträglicher Aspekte.', P(13, 'Beurteilen'), [9, 12], zitat=True),
           bz('direkt', 'Sicherheit am Arbeitsplatz und Absturzsicherungen beim Richten', 'Dabei achten sie auf Sicherheit am Arbeitsplatz für sich und andere und die Einhaltung der geplanten Unfallverhütungsmaßnahmen (Absturzsicherungen).', P(13, 'Durchführen'), [3, 8], zitat=True),
       ],
       [DACHSTUHL, RICHTEN], RLP(7)),
    lf(11, 'Steildach-Aufbauten herstellen', '11', 'sa', 45, None, 'LPSV S. 14',
       'Kundenauftrag und örtliche Gegebenheiten analysieren, Dachaufbauten und ihre konstruktiven und bauphysikalischen Anforderungen beschreiben, Wärme- und Feuchteschutz rechnerisch nachweisen, Belüftung und Zusatzmaßnahmen planen, Baustoffe ressourcenschonend festlegen, Dachabschlüsse zeichnen, Steildach-Aufbauten unter Staubschutz und sicherer Entsorgung herstellen und die Nachhaltigkeit der Baustoffe beurteilen.',
       [
           bz('explizit', 'Ressourcenschonende Verwendung der Baustoffe und Bauteile', 'Sie legen die Baustoffe des Dachaufbaus und die Deckarten im Hinblick auf eine ressourcenschonende Verwendung der Baustoffe und Bauteile fest.', P(14, 'Planen'), [12], zitat=True),
           bz('explizit', 'Nachhaltigkeit der eingesetzten Baustoffe beurteilen', 'Die Schülerinnen und Schüler beurteilen die Dachaufbauten hinsichtlich der Erfüllung der konstruktiven und bauphysikalischen Anforderungen, der Vorgaben des Kundenauftrags sowie der Nachhaltigkeit der eingesetzten Baustoffe.', P(14, 'Beurteilen'), [12, 13], zitat=True),
           bz('direkt', 'Wärme- und Feuchteschutz mit rechnerischem Nachweis', 'Dazu berücksichtigen sie die Vorgaben des Wärme- und Feuchteschutzes (Luftdichtheit, Winddichtheit, rechnerischer Nachweis Wärmeschutz).', P(14, 'Planen'), [7, 13], zitat=True),
           bz('direkt', 'Staubschutz, Rückbau und Entsorgung von Dämmstoffen und Gefahrstoffen', 'Dabei achten auf Sicherheit am Arbeitsplatz für sich und andere (Staubschutz, Rückbau und Entsorgung von Dämmstoffen, Gefahrstoffe in vorhandenen Untergründen und Bauteilen).', P(14, 'Durchführen'), [3, 12], zitat=True),
       ],
       [DACHDAEMMUNG, ALTDAEMMUNG], RLP(8)),
    lf(12, 'Tragende Holzwände errichten', '11', 'th', 45, None, 'LPSV S. 15',
       'Bauweisen tragender Wände (Fachwerk, Holztafel- und Holzrahmenbau, Holzmassivbau) und ihre baugeschichtliche Entwicklung beschreiben, Wandaufbauten mit Wärme- und Feuchteschutz und konstruktivem Holzschutz planen, Baustoffe ressourcenschonend wählen, Vorfertigung, Transport und Montage berücksichtigen, Wände fertigen und stellen, Ausführung prüfen und Materialien und Abläufe wirtschaftlich und umweltbezogen bewerten.',
       [
           bz('explizit', 'Ressourcenschonende Verwendung natürlicher Dämmstoffe', 'Sie achten auf eine ressourcenschonende Verwendung bei den Baustoffen (natürliche Dämmstoffe) und unterscheiden Einbringverfahren (Einblasverfahren).', P(15, 'Planen'), [12, 15], zitat=True),
           bz('direkt', 'Wärmeschutz und konstruktiver Holzschutz der Wand', 'Die Schülerinnen und Schüler planen die Wandaufbauten (Wärme- und Feuchteschutz, konstruktiven Holzschutz, haustechnischen Installationen) und prüfen die Ausführung hinsichtlich des Wärmeschutzes, konstruktivem Holzschutz und Maßhaltigkeit.', P(15, 'Planen und Beurteilen'), [7, 13]),
           bz('explizit', 'Bewertung von Materialien, Maschineneinsatz und Arbeitsablauf nach wirtschaftlichen und umweltverträglichen Aspekten', 'Sie bewerten die eingesetzten Materialien, den Maschineneinsatz und den organisatorischen Arbeitsablauf hinsichtlich wirtschaftlicher und umweltverträglicher Aspekte.', P(15, 'Beurteilen'), [9, 12], zitat=True),
           bz('indirekt', 'Vorfertigung, Transport und Montage tragender Holzwände', 'Die Schülerinnen und Schüler erfassen die Vorteile der unterschiedlichen Bauweisen sowie die Vorfertigung, den Transport und die Montage der tragenden Holzwände. Hier lassen sich Arbeitsbedingungen, Witterungsschutz und Materialeinsatz vergleichen.', P(15, 'Informieren'), [8, 9]),
       ],
       [EINBLAS, VORFERTIGUNG], RLP(9)),
    lf(13, 'Holzdecken einbauen', '11', 'hd', 36, None, 'LPSV S. 16',
       'Vorgaben des Kundenauftrags analysieren, Konstruktionsarten von Holzdecken mit Tragfähigkeit, Schall- und Brandschutz unterscheiden, Deckenkonstruktionen entwerfen und planen, Auflagerkräfte ermitteln, Pläne und Materiallisten erstellen, wirtschaftlich ausführen, Vorschläge für nachhaltiges Handeln entwickeln, Decken mit Hölzern oder Elementen unter sicherem Transport errichten und Ausführung beurteilen.',
       [
           bz('explizit', 'Vorschläge für nachhaltiges Handeln bei der Deckenkonstruktion', 'Dabei achten sie auf eine wirtschaftliche Ausführung (Arbeitsrichtwerte, Lohnkosten, Materialkosten) und entwickeln Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich.', P(16, 'Planen'), [12], zitat=True),
           bz('direkt', 'Schall- und Brandschutz in Bezug auf die Nutzung', 'Dabei berücksichtigen sie den Einfluss der Tragfähigkeit und die Anforderungen aus Schall- und Brandschutz auch in Bezug auf die Nutzung (Bodenaufbau, Installationen).', P(16, 'Informieren'), [3, 11]),
           bz('direkt', 'Unfallverhütung bei Transport, Ladungssicherung und Beförderung', 'die Einhaltung der geplanten Unfallverhütungsmaßnahmen bei Transport (Ladeplan, Ladungssicherung, Transportgeräte) und Beförderung (Lastaufnahmeeinrichtung, Anschlagpunkte, Anschlagmittel).', P(16, 'Durchführen'), [3, 8], zitat=True),
       ],
       [DECKE, LADUNG], RLP(11) + ' RLP-Lernfeld 10 (Leichte Trennwände einziehen) wird in Bayern durch das Berufsgrundschuljahr abgedeckt (LPSV S. 11, LP BGJ S. 14).'),
    lf(14, 'Treppen herstellen', '11', 'tr', 63, None, 'LPSV S. 17',
       'Vorgaben zur Treppe analysieren, gesetzliche Vorschriften und Treppenarten unterscheiden, Verbindungsmittel, Holzarten und Oberflächenbehandlung mit ihren gesundheits- und umwelttechnischen Eigenschaften berücksichtigen, Treppen auch mit Software entwerfen, wirtschaftlich ausführen und Vorschläge für nachhaltiges Handeln entwickeln, fertigen und errichten, Qualität sichern und Dauerhaftigkeit und Nachhaltigkeit beurteilen.',
       [
           bz('direkt', 'Gesundheits- und umwelttechnische Eigenschaften der Holzarten und Oberflächen', 'Sie unterscheiden die Verbindungsmittel, die Holzarten im Treppenbau, deren Oberflächenbehandlung und berücksichtigen deren gesundheits- und umwelttechnische Eigenschaften.', P(17, 'Informieren'), [3, 12], zitat=True),
           bz('explizit', 'Dauerhaftigkeit und Nachhaltigkeit der Treppenkonstruktion', 'Sie wählen Bearbeitungswerkzeuge aus, achten auf eine wirtschaftliche Ausführung und entwickeln Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich. Am Ende beurteilen sie die Dauerhaftigkeit und Nachhaltigkeit der gesamten Treppenkonstruktion.', P(17, 'Planen und Reflektieren'), [12, 15]),
       ],
       [TREPPE], RLP(12)),
    lf(15, 'Ungleichgeneigte Dächer richten', '12', 'ud', 72, None, 'LPSV S. 18',
       'Geometrie des Daches nach Kundenauftrag analysieren, Dachflächen, Dachlinien und Schiftungshölzer über zusammengesetzten Grundrissen bestimmen und austragen, Abbundplan erstellen, Maschinendaten erzeugen, Transport, Vormontage und Richten planen, Hebeeinrichtung bestimmen, Dachkonstruktion errichten, Aufmaß erstellen, Wirtschaftlichkeit prüfen und Ergebnisse den Kunden präsentieren.',
       [
           bz('direkt', 'Hebeeinrichtung und Unfallverhütung beim Richten', 'Dabei achten sie auf die Einhaltung der geplanten Unfallverhütungsmaßnahmen. Sie rüsten die Baustelle ein und dokumentieren dies. Sie bestimmen Standort und Art der Hebeeinrichtung (Lastaufnahmeeinrichtung, Anschlagpunkte, Anschlagmittel).', P(18, 'Durchführen'), [3, 8], zitat=True),
       ],
       [KRAN], RLP(13)),
    lf(16, 'Dachbauteile einbauen', '12', 'db', 36, None, 'LPSV S. 19',
       'Dachsituation analysieren, Anforderungen an Dachbauteile wie Gauben, Dachflächenfenster, Photovoltaik und Solarthermie nach Umsetzbarkeit, Gestaltung, Wirtschaftlichkeit und Nachhaltigkeit beurteilen und eine Entscheidung mit dem Kunden vorbereiten, Einbau planen, Bauteile montieren und anschließen, Bewohner schützen, Qualität prüfen und den Prozess im Team reflektieren.',
       [
           bz('explizit', 'Anforderungen an Dachbauteile hinsichtlich Umsetzbarkeit, Gestaltung, Wirtschaftlichkeit und Nachhaltigkeit', 'Die Schülerinnen und Schüler informieren sich über die Anforderungen an Dachbauteile wie Gauben, Dachflächenfenster, Photovoltaikelemente und Solarthermiekollektoren hinsichtlich bauphysikalischer und konstruktiver Umsetzbarkeit, Gestaltung, Wirtschaftlichkeit und Nachhaltigkeit und bereiten eine Entscheidung mit dem Kunden vor.', P(19, 'Informieren'), [7, 13]),
           bz('direkt', 'Schutzmaßnahmen für den bewohnten Innenraum und die Bewohner', 'Sie ergreifen und dokumentieren Schutzmaßnahmen für den bewohnten Innenraum und minimieren die Beeinträchtigungen für die Bewohner.', P(19, 'Durchführen'), [3, 11], zitat=True),
           bz('direkt', 'Gefährdungsbeurteilung und Schutzmaßnahmen auf dem Dach', 'Die Schülerinnen und Schüler ermitteln mögliche Gefährdungen im Arbeitsprozess (Gefährdungsbeurteilung), legen geeignete Schutzmaßnahmen fest (Dachfanggerüst, Dachschutzwand, PSAgA) und gewährleisten die Funktionsfähigkeit (Checkliste). Optionaler Inhalt zur Differenzierung.', P(19, 'Optionale Inhalte'), [3, 8]),
       ],
       [SOLARDACH, BEWOHNT], RLP(14)),
    lf(17, 'Verbundkonstruktionen herstellen', '12', 'vk', 36, None, 'LPSV S. 20',
       'Kundenauftrag und bauliche Situation analysieren, Verbund-, Hybrid- und Massivholzkonstruktionen mit ihren Anforderungen an Tragfähigkeit, Wärme-, Schall- und Brandschutz unterscheiden, nachhaltige Herstellung und Rückbau berücksichtigen, Konstruktion mit Tabellen bemessen, Anschlussdetails entwickeln, unter Absturzsicherung errichten und die Konstruktionsauswahl hinsichtlich Nachhaltigkeit reflektieren.',
       [
           bz('explizit', 'Nachhaltige Herstellung und Rückbau von Verbundkonstruktionen', 'Sie berücksichtigen deren Anforderungen (Tragfähigkeit, Wärme-, Schall- und den Brandschutz) und unterscheiden Möglichkeiten der nachhaltigen Herstellung und des Rückbaus.', P(20, 'Informieren'), [12], zitat=True),
           bz('explizit', 'Konstruktionsauswahl hinsichtlich Nachhaltigkeit reflektieren und optimieren', 'Die Schülerinnen und Schüler reflektieren die Konstruktionsauswahl hinsichtlich ihrer Nachhaltigkeit und entwickeln Vorschläge zur Optimierung.', P(20, 'Reflektieren'), [9, 12, 13], zitat=True),
       ],
       [HYBRID], RLP(15)),
    lf(18, 'Hallenbinder fertigen und richten', '12', 'hb', 36, None, 'LPSV S. 21',
       'Vorgaben zum Einsatz der Hallenbinder analysieren, Binderarten, Binderformen und statische Systeme vergleichen, Verbindungsarten unterscheiden, Herstellung, Zusammenbau, Transport und Richten planen, Binder unter wirtschaftlichen und ergonomischen Abläufen fertigen, Vorschläge für nachhaltiges Handeln entwickeln, richten und Dauerhaftigkeit und Nachhaltigkeit der Binderkonstruktion beurteilen.',
       [
           bz('explizit', 'Vorschläge für nachhaltiges Handeln und Dauerhaftigkeit und Nachhaltigkeit der Binderkonstruktion', 'Sie entwickeln Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich. […] Die Schülerinnen und Schüler reflektieren den Montageprozesse und beurteilen die Dauerhaftigkeit und Nachhaltigkeit der gesamten Binderkonstruktion.', P(21, 'Durchführen und Reflektieren'), [9, 12], zitat=True),
       ],
       [BINDER], RLP(16)),
    lf(19, 'Bestandsgebäude sanieren', '12', 'bs', 36, None, 'LPSV S. 22',
       'Bauliche Situation mit Thermografie und Luftdichtheitsprüfung analysieren und Mängel dokumentieren, Sanierungsmaßnahmen für Steildach und Außenwand erkunden, wirtschaftliche und nachhaltige Sanierung mit nachwachsenden Rohstoffen und Abfallvermeidung planen, Arbeitsschutz bei Asbest und Mineralfaser berücksichtigen, Stoffe beim Rückbau umweltschonend verwerten oder entsorgen, Kunden zur Instandhaltung beraten und die Maßnahme beurteilen.',
       [
           bz('explizit', 'Wirtschaftliche und nachhaltige Sanierung mit nachwachsenden Rohstoffen und Abfallvermeidung', 'Sie wählen Verfahren, die eine wirtschaftliche und nachhaltige Sanierung ermöglichen, indem sie vorrangig nachwachsende Rohstoffe nutzen und die Vermeidung von Abfällen planen.', P(22, 'Planen'), [12, 13, 15], zitat=True),
           bz('direkt', 'Analyse und Maßnahmen gegen Wärmeverlust und Feuchteschäden', 'Die Schülerinnen und Schüler analysieren die bauliche Situation unter bauphysikalischen Gesichtspunkten auch mit digitalen Medien (Thermografie, Luftdichtheitsprüfung) und informieren sich über Sanierungsmaßnahmen (Maßnahmen gegen Wärmeverlust und Feuchteschäden, Verbesserung des sommerlichen Wärmeschutzes, des Schallschutzes, des Raumklimas).', P(22, 'Analysieren und Informieren'), [7, 11, 13]),
           bz('direkt', 'Arbeitsschutz bei Asbest und Mineralfaserdämmung', 'Sie berücksichtigen den Arbeitsschutz (Asbest, Mineralfaserdämmung) sowie die Unfallverhütungsmaßnahmen.', P(22, 'Planen'), [3, 8], zitat=True),
           bz('explizit', 'Umweltschonende Wiederverwertung oder Entsorgung beim Rückbau', 'Beim Rückbau führen sie Stoffe und Materialien einer umweltschonenden Wiederverwertung oder Entsorgung zu (Gefahrstoffe, Rückbau, Recycling).', P(22, 'Durchführen'), [12], zitat=True),
       ],
       [SANIERUNG, RUECKBAU], RLP(17)),
    lf(20, 'Historische Fachwerke sanieren', '12', 'hf', 27, None, 'LPSV S. 23',
       'Baulichen Zustand historischer Fachwerke mit Laserscanning, Tachymetrie und Bohrwiderstandsmessung analysieren und dokumentieren, Fachwerkstile, Zunft und Brauchtum kennen, erhaltenswerte Bausubstanz und Schadensursachen erkennen, Erhalt und Schutz der Bausubstanz unter Denkmalschutz sowie bauphysikalischen und ökologischen Anforderungen planen, Holzbauteile ersetzen und ergänzen, Gefahrstoffe sicher handhaben und Qualität und Dauerhaftigkeit beurteilen.',
       [
           bz('direkt', 'Erhaltenswerte Bausubstanz erkennen und Schadensursachen ermitteln', 'Sie erkennen erhaltenswerte Bausubstanz, ermitteln die Schadensursachen und unterscheiden Verfahren zur Sanierung von Holzkonstruktionen.', P(23, 'Informieren'), [11, 12], zitat=True),
           bz('explizit', 'Konstruktiver und chemischer Holzschutz unter bauphysikalischen und ökologischen Anforderungen', 'Die Schülerinnen und Schüler planen die Maßnahmen zum Erhalt und Schutz der Bausubstanz (konstruktiver, chemischer Holzschutz) unter Berücksichtigung […] der auftragsspezifischen Vorgaben (Denkmalschutz) sowie der bauphysikalischen und ökologischen Anforderungen.', P(23, 'Planen'), [11, 15], zitat=True),
           bz('direkt', 'Umgang mit Gefahrstoffen, Gesundheitsschutz und Entsorgung', 'Dabei achten sie auf Sicherheit am Arbeitsplatz für sich und andere, die Einhaltung der geplanten Unfallverhütungsmaßnahmen sowie den Umgang mit Gefahrstoffen (Gesundheitsschutz, Entsorgung).', P(23, 'Durchführen'), [3, 12], zitat=True),
       ],
       [PROTHESE, ALTHOLZSCHUTZ], RLP(18)),
]

# ================================================================ Grundstufe BGJ Zimmerer

URL_BGJ = 'https://www.isb.bayern.de/fileadmin/user_upload/Berufliche_Schulen/Berufsschule/Lehrplan/bs_lp_bgj_bau_holz_26_7.pdf'
FAECHER_BGJ = [
    {'id': 'ghp', 'name': 'Grundlagen Holzprodukte'},
    {'id': 'gia', 'name': 'Grundlagen Innenausbau'},
    {'id': 'wdk', 'name': 'Wand- und Deckenkonstruktionen'},
    {'id': 'dk', 'name': 'Dachkonstruktionen'},
    {'id': 'ghk', 'name': 'Gründungen und Holzbaukonstruktionen'},
]

GRUNDSTUFE = {
    'berufsfeld': 'bautechnik',
    'titel': 'Berufsgrundschuljahr Zimmerer, Jahrgangsstufe 10',
    'stand': '2026-12-19',
    'hinweis': 'Die Jahrgangsstufe 10 ist das Berufsgrundschuljahr Zimmerer in Vollzeit (Lehrplan BGJ Bau-Holz, Juli 2026, gültig ab 2026/27). Die Lehrplanstrukturvorgabe Zimmerer/-in baut darauf auf (LPSV S. 9 und 11). LF 1 bis 4 gelten auch für das Berufsgrundschuljahr Holztechnik und die gemeinsame Beschulung in der Berufsgruppe BGJ Bau-Holz, LF 5 bis 9 sind berufsspezifisch. Dazu kommen ein sechswöchiges Betriebspraktikum (drei Wochen in der Schulzeit, drei in den Ferien) und eine abschließende Projektarbeit (LP BGJ S. 13 f.).',
    'quellen': [
        {'art': 'Lehrplan Bayern', 'titel': 'Lehrpläne für die Berufsschule, Berufsgrundschuljahr Zimmerer und Berufsgrundschuljahr Holztechnik, gemeinsame Beschulung in der Berufsgruppe BGJ Bau-Holz, Jahrgangsstufe 10', 'herausgeber': 'ISB München im Auftrag des StMUK', 'stand': '2026-07', 'gueltig_ab': 'Schuljahr 2026/27', 'url': URL_BGJ, 'kuerzel': 'LP BGJ'},
    ],
    'faecher': FAECHER_BGJ,
    'stundentafel': {
        'beschreibung': 'Vollzeitunterricht im Berufsgrundschuljahr Zimmerer, Wochenstunden bei 34 Unterrichtswochen. Die Stunden gelten auch bei gemeinsamer Beschulung in der Berufsgruppe BGJ Bau-Holz (LF 1 bis 4 gemeinsam, LF 5 bis 9 berufsspezifisch).',
        'spalten': ['10'],
        'zeilen': [
            {'fach': 'Religionslehre', 'werte': [1]},
            {'fach': 'Deutsch', 'werte': [2]},
            {'fach': 'Politik und Gesellschaft', 'werte': [2]},
            {'fach': 'Sport', 'werte': [2]},
            {'fach': 'Grundlagen Holzprodukte', 'werte': [11]},
            {'fach': 'Grundlagen Innenausbau', 'werte': [4]},
            {'fach': 'Wand- und Deckenkonstruktionen', 'werte': [4]},
            {'fach': 'Dachkonstruktionen', 'werte': [6]},
            {'fach': 'Gründungen und Holzbaukonstruktionen', 'werte': [5]},
        ],
        'fundstelle': 'LP BGJ S. 8 und 10',
    },
    'uebergreifend': [
        bz('explizit', 'Maschinen, Materialien und Energie unter Aspekten der Nachhaltigkeit', 'der Einsatz von Maschinen, Materialien und Energie unter wirtschaftlichen, umweltverträglichen und sozialen Aspekten der Nachhaltigkeit', 'LP BGJ S. 13, Berufsbezogene Vorbemerkungen (durchgängiges Ziel aller Lernfelder)', [7, 8, 12], zitat=True),
        bz('direkt', 'Arbeitssicherheit und Gesundheitsschutz mit Gefährdungsbeurteilung', 'Die berufsgenossenschaftlichen Vorschriften für Arbeitssicherheit und Gesundheitsschutz, insbesondere im Rahmen der Gefährdungsbeurteilung, sind in allen Lernfeldern situationsbezogen zu unterrichten. Das Berufsgrundschuljahr deckt die Inhalte des ZM 1 an stationären Maschinen und Handmaschinen ab.', 'LP BGJ S. 14, Berufsspezifische Hinweise Zimmerer', [3, 8]),
    ],
    'lernfelder': LF_BGJ,
}

# ================================================================ Beruf

BERUF = {
    'id': 'zimmerer',
    'name': 'Zimmerer/-in',
    'berufsfeld': 'bautechnik',
    'dauer_monate': 36,
    'stand': '2026-12-19',
    'quellen': [
        {'art': 'Lehrplan Bayern', 'titel': 'Lehrplanstrukturvorgabe für die Berufsschule, Fachklassen Ausbaufacharbeiter/-in Schwerpunkt Zimmerarbeiten, Zimmerer/-in, Jahrgangsstufen 11 bis 12', 'herausgeber': 'ISB München im Auftrag des StMUK', 'stand': '2026-07', 'gueltig_ab': 'Schuljahr 2027/28 (Verfügung vom 20.07.2026)', 'url': 'https://www.isb.bayern.de/fileadmin/user_upload/Berufliche_Schulen/Berufsschule/Lehrplan/bs_lpsv_zimmerer_26_7.pdf', 'kuerzel': 'LPSV'},
        {'art': 'Rahmenlehrplan KMK', 'titel': 'Rahmenlehrplan für die Berufsausbildung in Ausbauberufen (unter anderem Ausbaufacharbeiter/-in und Zimmerer/-in)', 'stand': 'Beschluss vom 29.09.2023', 'url': 'https://www.kmk.org/service/servicebereich-berufliche-schulen/downloadbereich-rahmenlehrplaene?tx_fedownloads_single%5Baction%5D=forceDownload&tx_fedownloads_single%5Bcontroller%5D=Downloads&tx_fedownloads_single%5Bdownload%5D=49606&type=150', 'kuerzel': 'RLP'},
        {'art': 'Ausbildungsordnung', 'titel': 'Verordnung über die Berufsausbildung in Ausbauberufen (Ausbauberufeausbildungsverordnung, AusbauBAusbV), Zimmerer und Zimmerin in § 5', 'stand': 'vom 03.06.2024, BGBl. 2024 I Nr. 179 (Artikel 3), geändert am 23.12.2024 (BGBl. 2024 I Nr. 425)', 'url': 'https://www.gesetze-im-internet.de/ausbaubausbv/', 'kuerzel': 'AO'},
    ],
    'standardberufsbildposition_nachhaltigkeit': True,
    'jahrgangsstufen': [
        {'id': '10', 'name': 'Jahrgangsstufe 10', 'ausbildungsjahr': 'Berufsgrundschuljahr Zimmerer in Vollzeit (1. Ausbildungsjahr)'},
        {'id': '11', 'name': 'Jahrgangsstufe 11', 'ausbildungsjahr': '2. Ausbildungsjahr', 'hinweis': 'Die Reihenfolge der fachlichen Pflichtfächer innerhalb einer Jahrgangsstufe ist nicht verbindlich (LPSV S. 6). Die Jahrgangsstufe 11 gilt auch für Ausbaufacharbeiterinnen und Ausbaufacharbeiter Schwerpunkt Zimmerarbeiten (zweijährige Ausbildung).'},
        {'id': '12', 'name': 'Jahrgangsstufe 12', 'ausbildungsjahr': '3. Ausbildungsjahr'},
    ],
    'faecher': [
        {'id': 'gd', 'name': 'Gleich geneigte Dächer planen und richten'},
        {'id': 'sa', 'name': 'Steildach-Aufbauten herstellen'},
        {'id': 'th', 'name': 'Tragende Holzwände errichten'},
        {'id': 'hd', 'name': 'Holzdecken einbauen'},
        {'id': 'tr', 'name': 'Treppen herstellen'},
        {'id': 'ud', 'name': 'Ungleichgeneigte Dächer richten'},
        {'id': 'db', 'name': 'Dachbauteile einbauen'},
        {'id': 'vk', 'name': 'Verbundkonstruktionen herstellen'},
        {'id': 'hb', 'name': 'Hallenbinder fertigen und richten'},
        {'id': 'bs', 'name': 'Bestandsgebäude sanieren'},
        {'id': 'hf', 'name': 'Historische Fachwerke sanieren'},
    ],
    'stundentafel': {
        'fundstelle': 'LPSV S. 8 und 9',
        'block': {
            'beschreibung': 'Blockunterricht, je 9 Blockwochen, Wochenstunden. Jedes Lernfeld ist ein eigenes fachliches Pflichtfach, 0 heißt: in dieser Jahrgangsstufe nicht unterrichtet. Die Jahrgangsstufe 10 ist das Berufsgrundschuljahr in Vollzeit (eigene Stundentafel oben). Dazu Wahlunterricht nach BSO.',
            'spalten': ['11', '12'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [3, 3]},
                {'fach': 'Deutsch', 'werte': [3, 3]},
                {'fach': 'Politik und Gesellschaft', 'werte': [4, 4]},
                {'fach': 'Sport', 'werte': [2, 2]},
                {'fach': 'Gleich geneigte Dächer richten', 'werte': [6, 0]},
                {'fach': 'Steildach-Aufbauten herstellen', 'werte': [5, 0]},
                {'fach': 'Tragende Holzwände errichten', 'werte': [5, 0]},
                {'fach': 'Holzdecken einbauen', 'werte': [4, 0]},
                {'fach': 'Treppen herstellen', 'werte': [7, 0]},
                {'fach': 'Ungleichgeneigte Dächer richten', 'werte': [0, 8]},
                {'fach': 'Dachbauteile einbauen', 'werte': [0, 4]},
                {'fach': 'Verbundkonstruktionen herstellen', 'werte': [0, 4]},
                {'fach': 'Hallenbinder fertigen und richten', 'werte': [0, 4]},
                {'fach': 'Bestandsgebäude sanieren', 'werte': [0, 4]},
                {'fach': 'Historische Fachwerke sanieren', 'werte': [0, 3]},
            ],
        },
    },
    'einleitung': 'Zimmerinnen und Zimmerer planen, fertigen und errichten Dachstühle, Holzhäuser, Hallentragwerke, Treppen und Decken, sanieren Bestandsgebäude und erhalten historische Fachwerke. Die Jahrgangsstufe 10 ist das Berufsgrundschuljahr Zimmerer in Vollzeit, die Jahrgangsstufen 11 und 12 folgen im Blockunterricht nach der neuen Lehrplanstrukturvorgabe (ab 2027/28). Die Vorbemerkungen verbinden das Bauen mit dem nachwachsenden Rohstoff Holz ausdrücklich mit dem Klimawandel und nennen das Sanieren und Modernisieren unter Berücksichtigung von Energieeffizienz und Nachhaltigkeit. Fast alle Pflichtfächer nennen ökologische Gesichtspunkte in der Kernkompetenz, Vorschläge für nachhaltiges Handeln im eigenen Arbeitsbereich, die ressourcenschonende Verwendung der Baustoffe, nachwachsende Rohstoffe, Abfallvermeidung und Rückbau.',
    'uebergreifend': [
        bz('explizit', 'Mitgestaltung von Arbeitswelt und Gesellschaft in sozialer, ökonomischer und ökologischer Verantwortung', 'Damit werden die Schülerinnen und Schüler zur Erfüllung der spezifischen Aufgaben im Beruf sowie zur Mitgestaltung der Arbeitswelt und der Gesellschaft in sozialer, ökonomischer und ökologischer Verantwortung […] befähigt. Das Bildungsangebot soll außerdem eine nachhaltige Entwicklung der Arbeits- und Lebenswelt unterstützen.', 'LPSV S. 2 f., Bildungs- und Erziehungsauftrag', [4, 8, 12]),
        bz('explizit', 'Bauen mit Holz, Energieeffizienz und Nachhaltigkeit im Zuge des Klimawandels', 'Im Zuge des Klimawandels gewinnt außerdem das Bauen mit dem nachwachsenden Rohstoff Holz eine stetig wachsende Bedeutung. Daher werden im Zimmererhandwerk das Sanieren und Modernisieren von bestehenden Gebäuden unter Berücksichtigung der Energieeffizienz und Nachhaltigkeit immer wichtiger.', 'LPSV S. 10, Berufsbezogene Vorbemerkungen', [7, 11, 13, 15], zitat=True),
        bz('explizit', 'Umweltschutz und Nachhaltigkeit in der Ausbildungsordnung', 'Umweltschutz und Nachhaltigkeit ist eine der integrativ zu vermittelnden Berufsbildpositionen der Ausbildung zum Zimmerer und zur Zimmerin. Sie wird während der gesamten Ausbildung zusammen mit den berufsprofilgebenden Inhalten vermittelt.', 'AO § 5 Abs. 3 Nr. 3', [4, 12]),
        bz('direkt', 'Arbeitssicherheit, Gerüste und Montagesicherungen', 'Großer Wert wird ebenso auf die Arbeitssicherheit gelegt. Zimmerinnen und Zimmerer lernen beispielsweise wie sie Gerüste und Montagesicherungen bauen.', 'LPSV S. 10, Berufsbezogene Vorbemerkungen', [3, 8], zitat=True),
        bz('indirekt', 'Geschichte des Zimmererhandwerks', 'Die Auseinandersetzung mit der Geschichte des Zimmererhandwerks soll eine angemessene Rolle spielen, um ein Traditionsbewusstsein aufzubauen. Daran lässt sich der Erhalt von Baukultur und historischer Bausubstanz anschließen.', 'LPSV S. 10, Berufsbezogene Vorbemerkungen', [11]),
    ],
    'lernfelder': LF_FACH,
}

with open('data/berufsfelder/bgj-zimmerer-jgst10.json', 'w', encoding='utf8') as h:
    json.dump(GRUNDSTUFE, h, ensure_ascii=False, indent=2)
    h.write('\n')
with open('data/berufe/zimmerer.json', 'w', encoding='utf8') as h:
    json.dump(BERUF, h, ensure_ascii=False, indent=2)
    h.write('\n')
n_b = sum(len(l['bezuege']) for l in LF_FACH) + sum(len(l['bezuege']) for l in LF_BGJ[4:])
n_i = sum(len(l['ideen']) for l in LF_FACH) + sum(len(l['ideen']) for l in LF_BGJ[4:])
print(f'geschrieben: zimmerer ({len(LF_FACH)} Lernfelder) und bgj-zimmerer-jgst10 (LF 5 bis 9 neu), {n_b} neue Bezüge, {n_i} neue Ideen')
