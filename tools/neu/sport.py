#!/usr/bin/env python3
"""Erzeugt data/faecher/sport.json.

Quelle: quellen/sport_lp-bayern-2019.txt (Lehrplan für die Berufsschule und Berufsfachschule,
Unterrichtsfach Sport, Juli 2019). Seitenangaben sind die gedruckten Seitenzahlen des Lehrplans.

Abbildung auf das Datenmodell der Fächer:
- Der Plan gilt unabhängig von der Jahrgangsstufe (S. 7), daher eine einzige Jahrgangsstufe
  „10 bis 12/13“.
- Module sind die sieben Sportlichen Handlungsfelder (S. 12 bis 17), Art W: Die Lehrkraft wählt im
  Teilzeitunterricht in der Regel zwei, im Vollzeitunterricht drei Handlungsfelder (S. 7).
- Die sieben Kompetenzbereiche (S. 9 bis 11) gelten für alle Handlungsfelder. Ihre Bezüge stehen
  in „uebergreifend“, beim jeweiligen Handlungsfeld nur, wo der Plan sie dort konkretisiert.
- Zeitrichtwerte nennt der Plan nicht, daher stunden null.
Aufruf im Hauptordner: python3 tools/neu/sport.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from hilfen import bz, ph, gk, fv, idee  # noqa: E402

LP = 'LP Sport (2019)'
MODULE = []
JG = '10 bis 12/13'
IN = 'Inhalte'


def fs(seite, wo):
    return f'{LP} S. {seite}, {wo}'


def modul(nr, titel, seite, bezuege=(), ideen=(), hinweis=''):
    m = {'nr': nr, 'titel': titel, 'jgst': JG, 'bereich': 'Sportliche Handlungsfelder', 'art': 'W',
         'stunden': None, 'fundstelle': f'{LP} S. {seite}', 'bezuege': list(bezuege), 'ideen': list(ideen)}
    if hinweis:
        m['hinweis'] = hinweis
    MODULE.append(m)


OHNE = ('Wie alle Handlungsfelder nennt es Gesundheitsaspekte und Sicherheitsmaßnahmen. Einen eigenen Bezug zur '
        'nachhaltigen Entwicklung enthält es nicht. Der Kompetenzbereich Gesundheit (übergreifende Bezüge) gilt auch hier.')

# ============================================================ Handlungsfeld 1

modul('1', 'Gesundheitsorientierte Fitness, berufsspezifischer Ausgleich und Prävention', 12,
      [bz('direkt', 'Berufsspezifischer Ausgleich und Prävention', 'Inhalte sind unter anderem „gesundheitsgerechte Bewegungen, Körperhaltungen und Koordination beim Heben und Tragen von Lasten, beim Sitzen, beim Stehen und beim Gehen“ sowie „berufsspezifische Ausgleichsübungen“. Im Kompetenzbereich Gesundheit erkennen die Schülerinnen und Schüler gesundheitsfördernde und gesundheitsgefährdende Faktoren in ihrem Beruf und gleichen einseitige Belastungen aus (S. 9). Dem Handlungsfeld kommt eine besondere Bedeutung zu (S. 7).', fs(12, IN), [3, 8]),
       bz('direkt', 'Trends aus Gesundheit, Fitness und Ernährung beurteilen', 'Die Schülerinnen und Schüler setzen ihre Kenntnisse ein, „um Trends aus dem Gesundheits-, Fitness- und Ernährungsbereich zu analysieren, zu beurteilen und in ihrer Lebensführung“ zu berücksichtigen (Kompetenzbereich Gesundheit). Das Handlungsfeld nennt dazu wesentliche Kenntnisse zu Gesundheit und Fitness, unter anderem Ernährung und Gesunderhaltung.', fs('9 und 12', 'Kompetenzbereich Gesundheit und Inhalte'), [3]),
       bz('direkt', 'Entspannung und psychische Gesundheit', 'Inhalte sind Entspannungstechniken (zum Beispiel Atemübungen, Progressive Muskelrelaxation, Phantasiereise) sowie Spannungs- und Entspannungsübungen. Der Kompetenzbereich Gesundheit versteht Gesundheit als „vollständiges körperliches, geistiges und soziales Wohlbefinden“ und nennt die psychische Leistungsfähigkeit (S. 9).', fs(12, IN), [3])],
      [idee('Ausgleichsprogramm für den eigenen Arbeitsplatz',
            'Die Lernenden analysieren typische Belastungen ihres Ausbildungsberufs (Heben und Tragen, langes Stehen, Arbeiten über Kopf, Sitzen am Bildschirm), üben gesundheitsgerechtes Heben und Tragen und entwickeln in Gruppen ein kurzes Ausgleichsprogramm, das sich in einer Arbeitspause durchführen lässt.',
            '2 UE', [], [3, 8], ['Berufsspezifischer Ausgleich und Prävention'],
            'Welches Ausgleichsprogramm entwickeln die Lernenden, damit sie ihren Beruf auch in vielen Jahren noch gesund ausüben können?',
            ['Die Lernenden beschreiben typische körperliche Belastungen ihres Berufs.',
             'Die Lernenden führen gesundheitsgerechtes Heben und Tragen technisch korrekt aus.',
             'Die Lernenden entwickeln und präsentieren ein Ausgleichsprogramm für eine Arbeitspause.'],
            ['Ich kann zwei Belastungen meines Berufs und die betroffenen Körperregionen nennen.',
             'Ich hebe eine Last mit geradem Rücken aus den Beinen und nah am Körper.',
             'Ich kann drei Ausgleichsübungen anleiten, die zu meinem Beruf passen.'],
            [ph('Aufwärmen', 10, 'Klasse', 'Funktionelles Aufwärmen mit Mobilisation von Wirbelsäule, Schultern und Hüfte. Die Lehrkraft fragt dabei, welche Bewegungen im Beruf häufig vorkommen.'),
             ph('Belastungsanalyse', 20, 'Gruppen', 'Gruppen nach Berufen oder Tätigkeiten markieren auf einer Körperumrisskarte, wo ihr Beruf belastet (zum Beispiel Lendenwirbelsäule beim Heben, Nacken bei Arbeit über Kopf oder am Bildschirm, Beine beim Stehen).'),
             ph('Heben und Tragen', 20, 'Partner', 'Die Lehrkraft demonstriert gesundheitsgerechtes Heben und Tragen (Beine statt Rücken, Last nah am Körper, keine Drehung unter Last). Die Paare üben mit Kästen, Medizinbällen oder Matten und geben sich Rückmeldung nach einer Beobachtungskarte.'),
             ph('Programm entwickeln', 25, 'Gruppen', 'Jede Gruppe entwickelt ein Ausgleichsprogramm von drei bis fünf Minuten mit Übungen gegen die gefundenen Belastungen (Mobilisation, Dehnung, Kräftigung), das ohne Geräte am Arbeitsplatz möglich ist, und hält es auf einer Karte fest.'),
             ph('Präsentation', 15, 'Klasse', 'Zwei bis drei Gruppen leiten ihr Programm mit der ganzen Klasse an. Die Klasse gibt Rückmeldung zur Ausführbarkeit im Betrieb. Abschluss mit kurzer Entspannung.')],
            ('Heben und Tragen', 'Heben alle Lernenden mit geradem Rücken und Last nah am Körper?', 'Wenn nicht, mit leichterer Last und Spiegelbild oder Partnerhilfe wiederholen.'),
            'Belastungskarten je Beruf, geübte Hebetechnik und Karten mit Ausgleichsprogrammen.',
            ('Ausbildungsbetrieb', 'Wer möchte, probiert das Programm in einer Pause mit Kolleginnen und Kollegen aus oder gibt die Karte an die Ausbildungsleitung oder die Fachkraft für Arbeitssicherheit weiter.'),
            (['Kästen, Medizinbälle, Matten', 'Turnhalle'],
             ['Körperumrisskarten', 'Beobachtungskarte Heben und Tragen', 'Vorlage Programmkarte']),
            [fv('Rückenschmerzen kommen erst im Alter, in der Ausbildung muss man darauf nicht achten.', 'Belastungen summieren sich über Jahre. Gewohnheiten, die in der Ausbildung entstehen, prägen die Haltung im ganzen Berufsleben.'),
             fv('Ausgleich heißt, nach der Arbeit noch mehr vom Gleichen zu trainieren.', 'Ausgleich setzt dort an, wo der Beruf einseitig belastet: Wer viel steht, mobilisiert und entlastet die Beine; wer viel sitzt, bewegt und kräftigt den Rumpf.')],
            ('Beschreiben Sie eine typische Belastung Ihres Berufs und stellen Sie zwei Ausgleichsübungen vor, die Sie in einer Pause durchführen können.',
             'Gute Antworten nennen eine konkrete Tätigkeit und die belastete Körperregion (zum Beispiel Arbeiten über Kopf, Nacken und Schultern) und wählen passende Übungen (zum Beispiel Schulterkreisen und Brustmuskeldehnung am Türrahmen), beschrieben mit Ausführung und Dauer. Praktisch bewertet werden die korrekte Hebetechnik und die Anleitung des Programms.'),
            [gk(10, 'gefoerdert', 'Die Lernenden planen selbst, wie sie ihre Gesundheit im Beruf erhalten.'),
             gk(5, 'gefoerdert', 'Die Gruppen entwickeln gemeinsam ein Programm.')]),
       idee('Fitness und Ernährungstrends aus sozialen Medien prüfen',
            'Die Lernenden untersuchen Fitness- und Ernährungstrends aus sozialen Medien (zum Beispiel kurze Trainingsprogramme, Nahrungsergänzungsmittel, bestimmte Diäten), probieren einzelne Übungen praktisch aus und prüfen die Versprechen mit ihrem Wissen über Training, Ernährung und Gesunderhaltung.',
            '2 UE', ['1'], [3], ['Trends aus Gesundheit, Fitness und Ernährung beurteilen'],
            'Nach welchen Kriterien entscheiden die Lernenden, ob ein Fitness- oder Ernährungstrend ihnen guttut?',
            ['Die Lernenden beschreiben Versprechen aktueller Fitness- und Ernährungstrends.',
             'Die Lernenden prüfen Trends mit Grundkenntnissen über Training und Ernährung.',
             'Die Lernenden entwickeln Kriterien für eine eigene Entscheidung.'],
            ['Ich kann das Versprechen eines Trends in einem Satz wiedergeben.',
             'Ich kann einen Trend mit zwei Kriterien prüfen.',
             'Ich kann sagen, ob ich einen Trend übernehme, und das begründen.'],
            [ph('Aufwärmen', 10, 'Klasse', 'Aufwärmen mit einem kurzen Trend-Workout, das die Lehrkraft vorher ausgewählt hat. Frage danach: Was verspricht dieses Programm?'),
             ph('Trends sammeln', 15, 'Klasse', 'Die Lernenden nennen Trends, die ihnen begegnen. Die Lehrkraft ordnet sie an der Wand: Training, Ernährung, Nahrungsergänzung, Körperbild.'),
             ph('Ausprobieren', 30, 'Gruppen', 'Stationen mit je einem Trainingstrend (zum Beispiel hochintensives Intervalltraining, Mobilitätsroutine, Plank-Challenge). Die Gruppen führen die Übung aus und bewerten nach Kriterien: Ist die Belastung angemessen? Wird die Technik erklärt? Für wen ist das geeignet und für wen nicht?'),
             ph('Prüfung', 25, 'Gruppen', 'Die Gruppen prüfen je einen Ernährungstrend oder ein Nahrungsergänzungsmittel mit einem Kurztext zu Grundlagen der Ernährung: Was wird versprochen, was ist belegt, wer verdient daran? Ernährungsangaben aktuell prüfen.'),
             ph('Kriterien', 10, 'Klasse', 'Die Klasse fasst Kriterien für einen kritischen Umgang mit Trends zusammen (zum Beispiel Belege, Belastungsdosierung, Kosten, Wirkung auf das Körperbild).')],
            ('Prüfung', 'Hat jede Gruppe zwischen Versprechen und Beleg unterschieden?', 'Wenn nicht, die Fragen „Woher stammt die Aussage?“ und „Wer verdient daran?“ gezielt stellen.'),
            'Bewertete Trainingsstationen und Kriterien für den Umgang mit Fitness- und Ernährungstrends.',
            None,
            (['Turnhalle', 'Matten'],
             ['Stationskarten mit Trendübungen', 'Kurztexte zu Ernährungstrends (aktuell prüfen)']),
            [fv('Was viele Klicks hat, wirkt auch.', 'Reichweite sagt nichts über Wirksamkeit oder Sicherheit. Viele Beiträge sind Werbung oder zeigen Ergebnisse, die mit Bildbearbeitung oder Leistungssport zustande kommen.'),
             fv('Nahrungsergänzungsmittel braucht man für jedes Training.', 'Bei ausgewogener Ernährung ist für Freizeitsport in der Regel keine Ergänzung nötig. Bei besonderen Bedarfen ist ärztlicher Rat sinnvoll.')],
            ('Wählen Sie einen Fitness- oder Ernährungstrend und beurteilen Sie ihn mit zwei Kriterien aus dem Unterricht.',
             'Gute Antworten beschreiben den Trend und sein Versprechen, wenden zwei Kriterien zutreffend an (zum Beispiel: tägliche Plank-Challenge, Belastung steigt schnell, Technik wird nicht erklärt, für Einsteiger mit Rückenproblemen ungeeignet) und kommen zu einem begründeten eigenen Urteil.'),
            [gk(9, 'ueberpruefbar', 'Die Lernenden reflektieren Körper- und Leistungsbilder aus Medien. Überprüfbar über Kriterien und Aufgabe.')]),
       idee('Entspannungstechniken für Prüfungs- und Arbeitsstress',
            'Die Lernenden erproben verschiedene Entspannungstechniken (Atemübungen, Progressive Muskelrelaxation, Phantasiereise, Ballmassage), beobachten ihre Wirkung und wählen eine Technik aus, die sie in Prüfungssituationen oder bei Stress im Betrieb anwenden können.',
            '2 UE', ['1'], [3], ['Entspannung und psychische Gesundheit'],
            'Welche Entspannungstechnik wählen die Lernenden für sich, wenn Prüfung oder Arbeit sie unter Druck setzen?',
            ['Die Lernenden führen mindestens drei Entspannungstechniken durch.',
             'Die Lernenden beschreiben die Wirkung der Techniken auf sich selbst.',
             'Die Lernenden wählen eine Technik für eine konkrete Stresssituation aus.'],
            ['Ich kann eine Atemübung anleiten, die ich in einer Minute durchführen kann.',
             'Ich kann beschreiben, wie sich mein Körper vor und nach einer Übung anfühlt.',
             'Ich weiß, welche Technik ich vor meiner nächsten Prüfung einsetze.'],
            [ph('Einstieg', 10, 'Klasse', 'Kurzes intensives Bewegungsspiel. Danach schätzen die Lernenden Puls und Anspannung auf einer Skala von 1 bis 10 ein. Die Lehrkraft fragt, wo im Alltag Anspannung entsteht (Prüfung, Zeitdruck, Konflikt).'),
             ph('Atemübungen', 15, 'Einzeln', 'Die Lehrkraft leitet zwei Atemübungen an (zum Beispiel verlängerte Ausatmung, Atemzählen). Erneute Einschätzung auf der Skala.'),
             ph('Muskelrelaxation', 25, 'Einzeln', 'Progressive Muskelrelaxation in Kurzform auf der Matte. Die Lernenden notieren danach, was sie wahrgenommen haben. Wer nicht mitmachen möchte, sitzt ruhig dabei.'),
             ph('Ballmassage', 20, 'Partner', 'Die Paare massieren sich mit Igelbällen Rücken und Schultern nach Anleitung. Vorher wird vereinbart, wer was möchte, Stopp ist jederzeit möglich. Alternativ Selbstmassage.'),
             ph('Auswahl', 20, 'Klasse', 'Die Lernenden vergleichen die Techniken: Was hat gewirkt, wo ist es anwendbar (in der Prüfung am Tisch, in der Pause, abends)? Jede Person wählt eine Technik und notiert, wann sie sie einsetzt. Hinweis auf Unterstützung an der Schule bei anhaltender Belastung.')],
            ('Muskelrelaxation', 'Können die Lernenden den Unterschied zwischen Anspannung und Entspannung beschreiben?', 'Wenn nicht, eine Muskelgruppe einzeln und langsamer wiederholen.'),
            'Erprobte Entspannungstechniken, Einschätzungen auf der Skala und eine persönliche Auswahl.',
            None,
            (['Matten', 'Igelbälle', 'Musikanlage'],
             ['Anleitung Progressive Muskelrelaxation in Kurzform', 'Skala zur Selbsteinschätzung', 'Kontakt der Beratungsangebote der Schule']),
            [fv('Entspannung ist nur etwas für Menschen, die keine Belastung aushalten.', 'Auch im Leistungssport wird Entspannung gezielt trainiert. Wer sich entspannen kann, ist belastbarer und konzentrierter.'),
             fv('Eine Technik wirkt bei allen gleich.', 'Menschen reagieren unterschiedlich. Darum werden mehrere Techniken erprobt, und jede Person wählt die passende.')],
            ('Beschreiben Sie eine Entspannungstechnik und erklären Sie, in welcher Situation Ihrer Ausbildung Sie sie einsetzen.',
             'Gute Antworten beschreiben den Ablauf zutreffend (zum Beispiel verlängerte Ausatmung: vier Sekunden ein, sechs bis acht Sekunden aus, eine Minute lang) und nennen eine passende Situation (zum Beispiel vor der praktischen Zwischenprüfung). Praktisch bewertet wird die Anleitung einer Übung für eine Partnerin oder einen Partner.'),
            [gk(10, 'gefoerdert', 'Die Lernenden finden eine eigene Strategie für belastende Situationen.')])])

# ============================================================ Handlungsfeld 2

modul('2', 'Laufen, Springen, Werfen', 12, hinweis=OHNE)

# ============================================================ Handlungsfeld 3

modul('3', 'Sich im Wasser bewegen, Schwimmen, Retten und Tauchen', 13,
      [bz('direkt', 'Rettungsschwimmen und Erste Hilfe', 'Inhalte sind „grundlegende Elemente des Rettungsschwimmens“ mit Eigenrettung (zum Beispiel Kleiderschwimmen, Krampflösung) und Fremdrettung (zum Beispiel Transportschwimmen, An-Land-Bringen, Rettungshilfen) sowie Kenntnisse zu Baderegeln, Sicherheitsmaßnahmen und Erster Hilfe.', fs(13, IN), [3])],
      [idee('Eigenrettung und Fremdrettung im Wasser',
            'Die Lernenden üben Elemente des Rettungsschwimmens: Kleiderschwimmen, Krampflösung, Transportschwimmen und An-Land-Bringen. Sie besprechen Baderegeln und Erste Hilfe nach einem Badeunfall und entwickeln Regeln für einen sicheren Badeausflug mit Freunden oder Kollegen.',
            '2 UE', [], [3], ['Rettungsschwimmen und Erste Hilfe'],
            'Wie sorgen die Lernenden dafür, dass bei einem Ausflug an den See alle sicher wieder nach Hause kommen?',
            ['Die Lernenden führen Techniken der Eigenrettung aus.',
             'Die Lernenden führen eine einfache Fremdrettung mit Transportschwimmen aus.',
             'Die Lernenden nennen Baderegeln und Erste-Hilfe-Maßnahmen nach einem Badeunfall.'],
            ['Ich kann mit Kleidung zehn Minuten im Wasser bleiben und ruhig atmen.',
             'Ich kann eine Partnerin oder einen Partner 15 Meter transportieren.',
             'Ich kann die Schritte nach der Rettung einer bewusstlosen Person nennen.'],
            [ph('Einstieg', 10, 'Klasse', 'Am Beckenrand: Die Lehrkraft nennt typische Ursachen von Badeunfällen (Selbstüberschätzung, Alkohol, kaltes Wasser, unbekannte Gewässer). Die Klasse sammelt Baderegeln. Aktuelle Zahlen zu Badeunfällen von der Lehrkraft prüfen.'),
             ph('Eigenrettung', 25, 'Einzeln', 'Kleiderschwimmen mit langer Hose und T-Shirt: Ruhelage, Wassertreten, Ausziehen im Wasser. Krampflösung an Wade und Fuß, zunächst am Rand, dann im Wasser.'),
             ph('Fremdrettung', 30, 'Partner', 'Die Paare üben Transportschwimmen (Kopfgriff oder Achselgriff) über 15 bis 25 Meter, Rettungshilfen (Ball, Nudel, Kleidungsstück) und das An-Land-Bringen am Beckenrand. Die Lehrkraft sichert, die Rollen wechseln.'),
             ph('Erste Hilfe', 15, 'Klasse', 'Am Beckenrand: Ablauf nach der Rettung (Ansprechen, Atmung prüfen, Notruf 112, stabile Seitenlage oder Herzdruckmassage). Kurze Übung der stabilen Seitenlage auf der Matte.'),
             ph('Sicherung', 10, 'Klasse', 'Die Klasse formuliert fünf Regeln für einen sicheren Badeausflug. Hinweis auf Kurse zum Rettungsschwimmabzeichen bei Wasserrettungsorganisationen.')],
            ('Fremdrettung', 'Halten die Retterinnen und Retter beim Transport das Gesicht der geretteten Person über Wasser?', 'Wenn nicht, den Griff an Land vorführen und auf kürzerer Strecke wiederholen.'),
            'Geübte Eigen- und Fremdrettung, Ablauf der Ersten Hilfe und Regeln für einen sicheren Badeausflug.',
            ('Freundeskreis oder Verein', 'Wer möchte, erwirbt das Rettungsschwimmabzeichen bei einer Wasserrettungsorganisation oder gibt die Regeln vor dem nächsten Ausflug weiter.'),
            (['Schwimmbad', 'Rettungshilfen, Matten'],
             ['Kleidung zum Kleiderschwimmen (Elterninformation vorher)', 'Ablaufkarte Erste Hilfe nach Badeunfall']),
            [fv('Wer schwimmen kann, ertrinkt nicht.', 'Viele Badeunfälle betreffen Menschen, die schwimmen können. Ursachen sind oft Selbstüberschätzung, Erschöpfung, Kälteschock oder Alkohol.'),
             fv('Ertrinkende rufen laut um Hilfe.', 'Ertrinken geschieht oft still: Die Person kämpft darum, den Kopf über Wasser zu halten, und kann nicht rufen oder winken.')],
            ('Beschreiben Sie, wie Sie vorgehen, wenn eine Person in einem See um Hilfe ringt, und begründen Sie, warum Sie sich selbst nicht gefährden dürfen.',
             'Gute Antworten nennen: Notruf absetzen oder absetzen lassen, möglichst eine Rettungshilfe zuwerfen oder reichen, nur bei sicherer eigener Fähigkeit ins Wasser gehen, von hinten annähern, transportieren, an Land Atmung prüfen und Erste Hilfe leisten. Begründung: Ein zweites Opfer hilft niemandem. Praktisch bewertet werden Eigenrettung und Transportschwimmen.'),
            [gk(11, 'gefoerdert', 'Die Lernenden übernehmen Verantwortung für andere.'),
             gk(4, 'gefoerdert', 'Die Lernenden schätzen Risiken im Wasser realistisch ein.')])])

# ============================================================ Handlungsfeld 4

modul('4', 'Spielen und Wetteifern mit und ohne Gerät', '13 f.',
      [bz('direkt', 'Fair Play und Integration aller', 'In den Spielsportarten werden die Kompetenzbereiche Kommunikation und Kooperation sowie Verantwortung und Initiative besonders wirksam: Die Schülerinnen und Schüler lösen Konflikte friedlich, passen Regeln gemeinsam an, unterstützen „die Integration aller Beteiligten in die Gemeinschaft“ (S. 10) und übernehmen Verantwortung für sich und andere „unabhängig von Herkunft, Geschlecht und Leistungsfähigkeit“; sie akzeptieren Regeln „im Sinne des Fair Play“ (S. 11). Das Handlungsfeld nennt Regelkunde und allgemeine Spielfähigkeit in unterschiedlichen Spielformen.', fs('10, 11 und 13 f.', 'Kompetenzbereiche und Inhalte'), [10, 16])],
      [idee('Spielregeln für ein Spiel, bei dem alle mitspielen',
            'Die Lernenden spielen ein Sportspiel (zum Beispiel Basketball oder Fußball) zunächst nach den üblichen Regeln und beobachten, wer viel und wer wenig beteiligt ist. Danach verändern sie in Gruppen die Regeln so, dass alle unabhängig von Leistung, Geschlecht oder Herkunft mitspielen, erproben die neuen Regeln und regeln Konflikte ohne Schiedsrichter nach dem Prinzip Fair Play.',
            '2 UE', [], [10, 16], ['Fair Play und Integration aller'],
            'Wie verändern die Lernenden die Regeln, damit in ihrem Spiel wirklich alle mitspielen und Konflikte fair gelöst werden?',
            ['Die Lernenden beobachten die Beteiligung im Spiel nach Kriterien.',
             'Die Lernenden verändern Spielregeln gezielt, um die Beteiligung aller zu erhöhen.',
             'Die Lernenden lösen Konflikte im Spiel selbstständig und fair.'],
            ['Ich kann sagen, wer in unserem Spiel kaum beteiligt war und warum.',
             'Ich kann eine Regel vorschlagen, die mehr Beteiligung ermöglicht.',
             'Ich kann einen Konflikt im Spiel ohne Schiedsrichter klären.'],
            [ph('Aufwärmen', 10, 'Klasse', 'Lauf- und Passspiele mit Ball zur Spielsportart.'),
             ph('Spiel 1', 15, 'Mannschaften', 'Spiel nach üblichen Regeln. Je Mannschaft beobachten zwei Lernende mit einer Strichliste, wer wie oft den Ball erhält.'),
             ph('Auswertung', 10, 'Klasse', 'Die Beobachtenden stellen ihre Strichlisten vor, ohne Namen zu nennen. Die Klasse fragt: Wer bleibt außen vor, und woran liegt es (Regeln, Taktik, Verhalten)?'),
             ph('Regeln ändern', 15, 'Gruppen', 'Jede Mannschaft entwickelt zwei Regeländerungen (zum Beispiel „Ein Korb zählt erst, wenn alle den Ball einmal hatten“, „Wer getroffen hat, wechselt auf eine andere Position“, Zonen für unterschiedliche Leistungsstärken) und eine Regel für Konflikte (Fair-Play-Ruf, Spielunterbrechung, Einigung durch die Beteiligten).'),
             ph('Spiel 2', 25, 'Mannschaften', 'Spiel mit den neuen Regeln ohne Schiedsrichter. Die Beobachtenden zählen erneut. Konflikte klären die Spielerinnen und Spieler selbst nach ihrer Regel.'),
             ph('Reflexion', 15, 'Klasse', 'Vergleich der Strichlisten. Die Klasse diskutiert: Was hat sich verändert? Wie wurden Konflikte gelöst? Was lässt sich davon auf Teams im Betrieb übertragen?')],
            ('Regeln ändern', 'Zielt jede Regeländerung auf mehr Beteiligung und nicht nur auf mehr Tore?', 'Wenn nicht, mit der Strichliste aus Spiel 1 nachfragen, wen die Regel einbezieht.'),
            'Strichlisten aus zwei Spielen, veränderte Regeln und Erfahrungen mit Konfliktlösung ohne Schiedsrichter.',
            None,
            (['Turnhalle', 'Bälle, Leibchen'],
             ['Strichlisten für Beobachtende', 'Karten für Regeländerungen']),
            [fv('Faire Regeln heißen, dass alle das Gleiche dürfen.', 'Gleiche Regeln können ungleiche Wirkung haben, wenn Voraussetzungen verschieden sind. Fair ist eine Regel, die allen eine echte Chance auf Beteiligung gibt.'),
             fv('Ohne Schiedsrichter gibt es nur Streit.', 'Viele Spiele, etwa im Ultimate Frisbee, werden ohne Schiedsrichter gespielt. Wer Regeln selbst vereinbart, hält sie oft besser ein.')],
            ('Beschreiben Sie eine Regeländerung aus dem Unterricht und begründen Sie, wie sie die Beteiligung aller erhöht.',
             'Gute Antworten beschreiben die Regel genau und begründen sie mit der Beobachtung (zum Beispiel: Ein Korb zählt erst nach drei Pässen, damit schwächere Spielerinnen und Spieler angespielt werden müssen). Praktisch bewertet werden faires Verhalten und die selbstständige Konfliktlösung im Spiel.'),
            [gk(5, 'gefoerdert', 'Die Mannschaften entwickeln gemeinsam Regeln.'),
             gk(12, 'ueberpruefbar', 'Die Lernenden nutzen Gerechtigkeit als Maßstab für Regeln. Überprüfbar über die Aufgabe.')])])

# ============================================================ Handlungsfeld 5

modul('5', 'Sich an und mit Geräten bewegen', '14 f.', hinweis=OHNE)

# ============================================================ Handlungsfeld 6

modul('6', 'Sich körperlich ausdrücken und Bewegung gestalten', 15,
      [bz('direkt', 'Tänze aus Bayern und den Herkunftsländern', 'Als Tanzform nennt der Lehrplan unter anderem „Folkloretanz, z. B. aus Bayern oder den Herkunftsländern der Schülerinnen und Schüler“. Zu den Kenntnissen gehören „kulturelle Unterschiede“ und der „kulturgeschichtliche Hintergrund der Tänze“.', fs(15, IN), [10])],
      [idee('Tänze aus den Herkunftsländern der Klasse',
            'Die Lernenden stellen einander Tänze aus Bayern und aus den Herkunftsländern der Klasse vor, lernen Grundschritte und den kulturgeschichtlichen Hintergrund kennen und gestalten in Gruppen eine gemeinsame Choreografie, die Elemente aus mehreren Tänzen verbindet.',
            '2 UE', [], [10], ['Tänze aus Bayern und den Herkunftsländern'],
            'Wie verbinden die Lernenden Tänze aus verschiedenen Ländern zu einer gemeinsamen Choreografie, in der sich alle wiederfinden?',
            ['Die Lernenden führen Grundschritte von mindestens zwei Folkloretänzen aus.',
             'Die Lernenden beschreiben den kulturgeschichtlichen Hintergrund eines Tanzes.',
             'Die Lernenden gestalten und präsentieren eine gemeinsame Choreografie.'],
            ['Ich kann die Grundschritte eines bayerischen Tanzes und eines weiteren Folkloretanzes ausführen.',
             'Ich kann erklären, wann und warum ein Tanz traditionell getanzt wird.',
             'Ich kann meinen Teil der Choreografie im Takt zeigen.'],
            [ph('Aufwärmen', 10, 'Klasse', 'Rhythmusspiele zu Musik in verschiedenen Taktarten (zum Beispiel Dreivierteltakt, Viervierteltakt).'),
             ph('Bayerischer Tanz', 15, 'Klasse', 'Die Lehrkraft vermittelt die Grundschritte eines einfachen bayerischen Volkstanzes (zum Beispiel Zwiefacher oder Boarischer) und erklärt kurz seinen Hintergrund.'),
             ph('Tänze vorstellen', 25, 'Gruppen', 'Lernende, die einen Tanz aus ihrem Herkunftsland oder ihrer Familie kennen und vorstellen möchten, leiten eine Gruppe an. Alternativ erarbeiten Gruppen einen Tanz mit vorbereiteten Videos (zum Beispiel Sirtaki, Kolo, Dabke, Horon). Jede Gruppe notiert, wann der Tanz getanzt wird.'),
             ph('Choreografie', 25, 'Gruppen', 'Die Gruppen gestalten eine Choreografie von etwa einer Minute, die Schritte aus mindestens zwei Tänzen verbindet, mit Raumwegen und Aufstellungen.'),
             ph('Präsentation', 15, 'Klasse', 'Die Gruppen präsentieren. Die Klasse gibt wertschätzende Rückmeldung nach Kriterien (Takt, Raum, Zusammenspiel) und spricht darüber, was Tänze über Gemeinschaft in verschiedenen Kulturen zeigen.')],
            ('Tänze vorstellen', 'Kann jede Gruppe die Grundschritte ihres Tanzes im Takt zeigen?', 'Wenn nicht, Tempo der Musik verringern und die Schritte zunächst ohne Musik zählen.'),
            'Erlernte Grundschritte, Kurzinformationen zu den Tänzen und präsentierte Choreografien.',
            ('Schulgemeinschaft', 'Wer möchte, zeigt die Choreografie bei einem Schulfest oder einer interkulturellen Veranstaltung der Schule.'),
            (['Turnhalle', 'Musikanlage'],
             ['Musik und Videos zu Folkloretänzen', 'Kurzinformationen zum Hintergrund der Tänze', 'Kriterienkarte für die Rückmeldung']),
            [fv('Folkloretanz ist altmodisch und hat mit heute nichts zu tun.', 'Viele Volkstänze werden bei Festen, Hochzeiten und in Vereinen bis heute getanzt. Sie stiften Gemeinschaft über Generationen.'),
             fv('Wer aus einem Land kommt, kennt dessen Tänze.', 'Nicht alle kennen die Tänze ihres Herkunftslandes oder möchten sie vorstellen. Die Beteiligung als Expertin oder Experte ist freiwillig.')],
            ('Beschreiben Sie einen Folkloretanz aus dem Unterricht mit Grundschritt, Takt und Anlass und erklären Sie, was er über die Kultur aussagt, aus der er stammt.',
             'Gute Antworten beschreiben Grundschritt und Takt zutreffend (zum Beispiel Zwiefacher: Wechsel zwischen Dreher und Walzer, wechselnde Taktarten), nennen einen Anlass (zum Beispiel Kirchweih) und deuten ihn (zum Beispiel gemeinsames Feiern im Dorf). Praktisch bewertet werden Ausführung und Gestaltung der Choreografie.'),
            [gk(11, 'gefoerdert', 'Die Lernenden nehmen kulturelle Vielfalt in der Klasse wertschätzend wahr.'),
             gk(5, 'gefoerdert', 'Die Gruppen gestalten gemeinsam eine Choreografie.')])])

# ============================================================ Handlungsfeld 7

modul('7', 'Gleiten, Fahren, Rollen', '16 f.',
      [bz('explizit', 'Verantwortung für die Umwelt beim Sport in der Natur', 'Im Kompetenzbereich Verantwortung und Initiative übernehmen die Schülerinnen und Schüler „Verantwortung für ihr eigenes Berufs- und Freizeitverhalten sowie für die Umwelt“ (S. 11). Das Handlungsfeld nennt beim Gleiten „Erfahrungen und Erlebnisse in Natur oder Schnee oder Eis“ sowie „Gesundheits- und Umweltaspekte“, beim Fahren „Verkehrs- und Umweltregeln“ und beim Rollen „Hallen- und Umweltregeln“.', fs('11, 16 und 17', 'Kompetenzbereich Verantwortung und Initiative und Inhalte'), [13, 15]),
       bz('indirekt', 'Fahrradcheck und Wartung', 'Beim Fahren nennt der Lehrplan die „Gewöhnung an das Fahrrad als Sportgerät“, „sicherheitsbewusstes Fahren, auch in der Gruppe“ sowie Kenntnisse zu „Fahrradcheck, einfache Wartungsarbeiten am Fahrrad“. Hier lässt sich das Fahrrad als Verkehrsmittel für den Arbeitsweg aufgreifen.', fs('16 f.', IN), [11])],
      [idee('Umweltregeln beim Sport in der Natur',
            'Die Lernenden erarbeiten vor oder während einer Radtour oder eines Wintersporttages, wie Sport in der Natur Tiere, Pflanzen und Landschaft belastet und welche Umweltregeln es gibt (Wege nicht verlassen, Schutzgebiete und Wildruhezonen beachten, Abfall mitnehmen, Anreise). Sie wenden die Regeln praktisch an und entwickeln Verhaltensregeln für ihre Klasse.',
            '2 UE', [], [13, 15], ['Verantwortung für die Umwelt beim Sport in der Natur'],
            'Wie gestalten die Lernenden ihren Sport in der Natur so, dass Tiere, Pflanzen und Landschaft möglichst wenig belastet werden?',
            ['Die Lernenden beschreiben Belastungen der Natur durch Sport im Freien.',
             'Die Lernenden wenden Umwelt- und Verkehrsregeln bei einer Ausfahrt an.',
             'Die Lernenden entwickeln Verhaltensregeln für Sport in der Natur.'],
            ['Ich kann zwei Wirkungen von Sport in der Natur auf Tiere oder Pflanzen nennen.',
             'Ich halte mich während der Ausfahrt an die vereinbarten Regeln.',
             'Ich kann eine Verhaltensregel nennen und begründen.'],
            [ph('Einstieg', 10, 'Klasse', 'Am Startpunkt: Die Lehrkraft zeigt auf einer Karte die geplante Strecke mit Schutzgebieten, Wald und Wiesen. Frage: Wer außer uns ist hier unterwegs oder lebt hier?'),
             ph('Belastungen', 15, 'Gruppen', 'Die Gruppen erhalten Karten mit Situationen (zum Beispiel Fahren abseits der Wege, Lärm in der Dämmerung, Abkürzung über die Wiese, Müll, Anreise mit vielen Autos, beim Wintersport Fahren im Tiefschnee durch Wald). Sie beschreiben die Wirkung auf Tiere, Pflanzen und Landschaft.'),
             ph('Ausfahrt', 45, 'Gruppen', 'Ausfahrt mit dem Fahrrad (oder Einheit beim Gleiten) auf festgelegter Strecke. An zwei Haltepunkten beobachten die Gruppen die Umgebung und prüfen, welche Regeln hier gelten (Beschilderung, Wegeführung, Schutzgebiet). Die Lehrkraft achtet auf Verkehrs- und Sicherheitsregeln.'),
             ph('Regeln entwickeln', 20, 'Klasse', 'Am Ziel formuliert die Klasse fünf Verhaltensregeln für Sport in der Natur und bespricht, wie die Anreise zu Sportorten mit weniger Belastung möglich ist (Fahrrad, öffentliche Verkehrsmittel, Fahrgemeinschaften).')],
            ('Ausfahrt', 'Haben die Gruppen an den Haltepunkten mindestens eine geltende Regel gefunden?', 'Wenn nicht, die Beschilderung gemeinsam ansehen und auf der Karte das Schutzgebiet zeigen.'),
            'Beschriebene Belastungen, eine Ausfahrt nach Umwelt- und Verkehrsregeln und Verhaltensregeln der Klasse.',
            ('Verein oder Freundeskreis', 'Wer möchte, gibt die Verhaltensregeln an den eigenen Sportverein oder eine Freizeitgruppe weiter.'),
            (['Fahrräder und Helme oder Wintersportausrüstung', 'Karte des Gebiets'],
             ['Situationskarten', 'Informationen zu Schutzgebieten an der Strecke (aktuell prüfen)', 'Einverständnis und Sicherheitsplanung nach den Bekanntmachungen zur Sicherheit im Sportunterricht']),
            [fv('Ein einzelner Radfahrer im Wald stört niemanden.', 'Einzelne Störungen summieren sich, wenn viele Menschen dieselben Wege nutzen. Gerade in der Dämmerung und im Winter brauchen Wildtiere Ruhe, weil jede Flucht Energie kostet.'),
             fv('Umweltschutz beim Sport bedeutet, auf Sport in der Natur zu verzichten.', 'Ziel ist ein Verhalten, das Natur erlebbar macht und zugleich schont. Wer die Natur kennt, setzt sich häufig auch für sie ein.')],
            ('Erklären Sie an einem Beispiel, wie Sport in der Natur Tiere oder Pflanzen belasten kann, und begründen Sie eine Verhaltensregel.',
             'Gute Antworten nennen eine konkrete Wirkung (zum Beispiel Fahren abseits der Wege zerstört Bodenvegetation und schreckt Wild auf, im Winter verbraucht das Tier dabei Energiereserven) und begründen eine passende Regel (auf befestigten Wegen bleiben, Wildruhezonen meiden). Praktisch bewertet werden Fahrtechnik und regelgerechtes Verhalten.'),
            [gk(11, 'gefoerdert', 'Die Lernenden nehmen Rücksicht auf Tiere und Pflanzen.'),
             gk(10, 'gefoerdert', 'Die Lernenden planen ihr eigenes Verhalten beim Sport in der Natur.')]),
       idee('Fahrradcheck und Arbeitsweg mit dem Fahrrad',
            'Die Lernenden führen an ihren Fahrrädern einen Fahrradcheck durch (Bremsen, Licht, Reifen, Kette, Schaltung), lernen einfache Wartungsarbeiten (Reifen flicken, Kette ölen, Bremse einstellen) und prüfen anschließend, ob und unter welchen Bedingungen der eigene Weg zur Schule oder zum Betrieb mit dem Fahrrad zurückgelegt werden kann.',
            '2 UE', ['7'], [11], ['Fahrradcheck und Wartung'],
            'Unter welchen Bedingungen fahren die Lernenden mit dem Fahrrad zur Schule oder zum Betrieb, und was brauchen sie dafür?',
            ['Die Lernenden führen einen Fahrradcheck nach einer Liste durch.',
             'Die Lernenden führen einfache Wartungsarbeiten aus.',
             'Die Lernenden beurteilen, ob ihr Arbeits- oder Schulweg mit dem Fahrrad möglich ist.'],
            ['Ich kann prüfen, ob Bremsen, Licht und Reifen meines Fahrrads verkehrssicher sind.',
             'Ich kann einen Schlauch flicken oder eine Kette ölen.',
             'Ich kann sagen, was ich bräuchte, um öfter mit dem Fahrrad zu fahren.'],
            [ph('Einstieg', 10, 'Klasse', 'Die Lernenden stellen sich auf einer Linie auf: Wie weit ist ihr Weg zur Schule oder zum Betrieb? Die Lehrkraft fragt, wer ihn schon mit dem Fahrrad zurückgelegt hat und was dafür oder dagegen spricht.'),
             ph('Fahrradcheck', 20, 'Partner', 'Die Paare prüfen ihre Fahrräder oder Schulräder nach einer Checkliste (Bremsen, Beleuchtung, Klingel, Reifen und Luftdruck, Kette, Schaltung, Reflektoren) und notieren Mängel.'),
             ph('Wartung', 30, 'Gruppen', 'Stationen: Schlauch flicken, Kette reinigen und ölen, Bremse einstellen, Sattel und Lenker anpassen. Lernende mit Vorerfahrung, etwa aus Kfz- oder Zweiradberufen, können eine Station anleiten.'),
             ph('Probefahrt', 15, 'Klasse', 'Kurze Fahrt im Parcours auf dem Schulgelände mit Bremsen, Kurvenfahren und Hindernissen, um die Wartung zu prüfen.'),
             ph('Arbeitsweg', 15, 'Einzeln', 'Jede Person prüft ihren Arbeits- oder Schulweg mit einer Karte oder einem Routenplaner: Entfernung, Fahrzeit, Steigungen, sichere Wege. Sie notiert, was sie bräuchte, um ihn mit dem Fahrrad zurückzulegen (zum Beispiel Abstellplatz, Dusche, Regenkleidung, Kombination mit Bahn oder Bus). Kein Druck: Für viele ist der Weg zu weit.')],
            ('Fahrradcheck', 'Hat jedes Paar die Checkliste vollständig bearbeitet?', 'Wenn nicht, die fehlenden Punkte an einem Musterfahrrad gemeinsam zeigen.'),
            'Ausgefüllte Checklisten, gewartete Fahrräder und eine Einschätzung des eigenen Weges.',
            ('Schule oder Ausbildungsbetrieb', 'Wer möchte, schlägt der Schule oder dem Betrieb vor, was das Radfahren erleichtern würde, etwa überdachte Abstellplätze oder einen Reparaturtag.'),
            (['Fahrräder, Werkzeug, Flickzeug, Luftpumpe, Kettenöl'],
             ['Checkliste Fahrradcheck', 'Stationskarten Wartung', 'Parcours auf dem Schulgelände']),
            [fv('Ein Fahrrad muss man nur reparieren, wenn es kaputt ist.', 'Regelmäßige Pflege wie Kette ölen und Luftdruck prüfen verlängert die Lebensdauer und erhöht die Sicherheit. Viele Mängel, etwa an den Bremsen, bemerkt man erst, wenn es zu spät ist.'),
             fv('Mit dem Fahrrad zur Arbeit lohnt sich nur bei kurzen Wegen.', 'Mit Pedelec oder in Kombination mit Bahn oder Bus sind auch längere Wege möglich. Ob es passt, hängt von Strecke, Arbeitszeit und Möglichkeiten im Betrieb ab.')],
            ('Nennen Sie fünf Punkte eines Fahrradchecks und beschreiben Sie, wie Sie einen Mangel an einem davon beheben.',
             'Gute Antworten nennen zum Beispiel Bremsen, Beleuchtung, Reifen, Kette und Klingel und beschreiben eine Behebung fachgerecht (zum Beispiel Kette reinigen, ölen, überschüssiges Öl abwischen). Praktisch bewertet werden Durchführung des Checks und einer Wartungsarbeit.'),
            [gk(10, 'gefoerdert', 'Die Lernenden prüfen eigene Möglichkeiten für ihren Weg zur Arbeit.'),
             gk(1, 'gefoerdert', 'Die Lernenden bauen praktisches Wissen über Wartung auf.')])])

UEBERGREIFEND = [
    bz('explizit', 'Mitgestaltung in sozialer, ökonomischer und ökologischer Verantwortung', 'Die Schülerinnen und Schüler werden „zur Mitgestaltung der Arbeitswelt und der Gesellschaft in sozialer, ökonomischer und ökologischer Verantwortung“ qualifiziert. Der Sportunterricht leistet dazu Beiträge zu den fächer- und schulartübergreifenden Bildungs- und Erziehungszielen.', fs(5, 'Bildungs- und Erziehungsauftrag'), [4]),
    bz('direkt', 'Gesundheit als körperliches, geistiges und soziales Wohlbefinden', 'Im Kompetenzbereich Gesundheit verstehen die Schülerinnen und Schüler Gesundheit als „vollständiges körperliches, geistiges und soziales Wohlbefinden“, erkennen gesundheitsfördernde und gesundheitsgefährdende Faktoren im Beruf und werden sich der Bedeutung von Unfallverhütung bewusst. Wird das Handlungsfeld Gesundheit nicht gewählt, ist der Kompetenzbereich Gesundheit in jeder Unterrichtseinheit fester Bestandteil (S. 7).', fs(9, 'Kompetenzbereich Gesundheit'), [3]),
    bz('direkt', 'Konflikte friedlich lösen und Integration aller', 'Im Kompetenzbereich Kommunikation und Kooperation lernen die Schülerinnen und Schüler, sich in soziale Beziehungsgefüge zu integrieren, „Konflikte friedlich zu lösen“, und unterstützen „die Integration aller Beteiligten in die Gemeinschaft“.', fs(10, 'Kompetenzbereich Kommunikation und Kooperation'), [16]),
    bz('direkt', 'Verantwortung unabhängig von Herkunft und Geschlecht', 'Im Kompetenzbereich Verantwortung und Initiative übernehmen die Schülerinnen und Schüler Verantwortung für sich und andere „unabhängig von Herkunft, Geschlecht und Leistungsfähigkeit“. Bei koedukativem Unterricht ist die jeweilige Minderheit besonders zu berücksichtigen (S. 7).', fs(11, 'Kompetenzbereich Verantwortung und Initiative'), [5, 10]),
]

FACH = {
    'id': 'sport',
    'name': 'Sport',
    'art': 'Allgemeinbildendes Fach',
    'modularten': {'W': 'Sportliches Handlungsfeld zur Wahl'},
    'bereich_bezeichnung': 'Teil des Plans',
    'einleitung': 'Der Lehrplan Sport gilt für alle Berufsschulen und Berufsfachschulen, unabhängig von Jahrgangsstufe und Unterrichtsform. Handlungskompetenz entsteht in sieben Kompetenzbereichen, die in sieben Sportlichen Handlungsfeldern erworben werden. Bezüge zur nachhaltigen Entwicklung liegen vor allem in der Gesundheit (berufsspezifischer Ausgleich, Prävention, Entspannung, Rettungsschwimmen), im fairen und integrierenden Miteinander und im Handlungsfeld Gleiten, Fahren, Rollen, wo der Plan Verantwortung für die Umwelt und Umweltregeln nennt.',
    'planhinweise': [
        'Der Plan gilt unabhängig von der Jahrgangsstufe. Die Handlungsfelder werden innerhalb der Fachschaft, der Berufsgruppe oder des Berufs über die Jahrgangsstufen abgestimmt (S. 7).',
        'Im Teilzeitunterricht werden in der Regel zwei, im Vollzeitunterricht in der Regel drei Handlungsfelder ausgewählt, je nach Interessen, Qualifikation der Lehrkraft und örtlichen Gegebenheiten (S. 7).',
        'Dem Handlungsfeld Gesundheitsorientierte Fitness, berufsspezifischer Ausgleich und Prävention kommt besondere Bedeutung zu. Wird es nicht gewählt, ist der Kompetenzbereich Gesundheit in jeder Unterrichtseinheit fester Bestandteil (S. 7).',
        'Zeitrichtwerte nennt der Plan nicht. Die Kompetenzbereiche (S. 9 bis 11) gelten für alle Handlungsfelder.',
    ],
    'quellen': [{'kuerzel': 'LP Sport', 'titel': 'Lehrplan für die Berufsschule und Berufsfachschule, Unterrichtsfach Sport', 'stand': 'Juli 2019', 'herausgeber': 'Staatsinstitut für Schulqualität und Bildungsforschung, München'}],
    'uebergreifend': UEBERGREIFEND,
    'jahrgangsstufen': [{'id': JG, 'name': 'Alle Jahrgangsstufen'}],
    'module': MODULE,
}

with open('data/faecher/sport.json', 'w', encoding='utf8') as h:
    json.dump(FACH, h, ensure_ascii=False, indent=2)
    h.write('\n')
print('geschrieben,', len(MODULE), 'Module,', sum(len(m['bezuege']) for m in MODULE), 'Bezüge,', sum(len(m['ideen']) for m in MODULE), 'Ideen')
