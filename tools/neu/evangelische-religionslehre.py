#!/usr/bin/env python3
"""Erzeugt data/faecher/evangelische-religionslehre.json.

Quelle: quellen/evangelische-religionslehre_lp-bayern-2013.txt (Lehrplan für die Berufsschule und
Berufsfachschule, Evangelische Religionslehre, Jahrgangsstufen 10 bis 12/13, Oktober 2013).
Seitenangaben sind die gedruckten Seitenzahlen des Lehrplans.

Abbildung auf das Datenmodell der Fächer:
- Fünf Themenstränge, je Jahrgangsstufe ein Lernbereich je Strang (S. 13 und 16), hier je ein Modul
  (10.1 bis 12.5), Art P.
- Der Plan nennt keine Zeitrichtwerte (S. 8), daher stunden null.
- Verweise des Plans auf Katholische Religionslehre (K), Sozialkunde (SK, Vorgänger von Politik und
  Gesellschaft) und Deutsch (D) stehen, wo sie für einen Bezug wichtig sind, im Text des Bezugs.
Aufruf im Hauptordner: python3 tools/neu/evangelische-religionslehre.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from hilfen import bz, ph, gk, fv, idee  # noqa: E402

LP = 'LP ER (2013)'
MODULE = []
KE = 'Kompetenzerwartungen'
IN = 'Inhalte zu den Kompetenzen'


def fs(seite, wo):
    return f'{LP} S. {seite}, {wo}'


def modul(nr, titel, seite, bezuege=(), ideen=(), hinweis=''):
    jg = nr.split('.')[0]
    m = {'nr': nr, 'titel': titel, 'jgst': '12/13' if jg == '12' else jg, 'bereich': 'Fachlehrplan', 'art': 'P',
         'stunden': None, 'fundstelle': f'{LP} S. {seite}', 'bezuege': list(bezuege), 'ideen': list(ideen)}
    if hinweis:
        m['hinweis'] = hinweis
    MODULE.append(m)


OHNE = 'Der Lernbereich enthält keinen Bezug zur nachhaltigen Entwicklung im Sinne dieses Nachschlagewerks.'

# ============================================================ Jahrgangsstufe 10

modul('10.1', 'Arbeit und Gerechtigkeit', 17,
      [bz('direkt', 'Gerechtigkeit im Arbeitsleben', 'Die Schülerinnen und Schüler beschreiben biblische Einsichten zu Gerechtigkeit und konkretisieren diese an Beispielen aus dem Arbeitsleben. Inhalte sind unter anderem prophetische Stimmen gegen Ungerechtigkeit (Amos), die Bergpredigt, das Gleichnis von den Arbeitern im Weinberg (Mt 20,1 bis 16) sowie „Anfragen an das Thema Gerechtigkeit im Arbeitsleben, z. B. Arbeitslosigkeit, Mobbing, Armut“. Verweis auf SK 10.2 Arbeitswelt im Wandel.', fs(17, f'{KE} und {IN}'), [8, 10])],
      [idee('Leistung und Gerechtigkeit nach dem Gleichnis von den Arbeitern im Weinberg',
            'Die Klasse vergleicht, nach welchen Maßstäben im Betrieb Lohn und Anerkennung verteilt werden, mit dem Maßstab im Gleichnis von den Arbeitern im Weinberg (Mt 20,1 bis 16) und mit der Kritik des Propheten Amos an Ausbeutung. Die Lernenden prüfen an Fällen aus dem Arbeitsleben (Arbeitslosigkeit, Niedriglohn, Mobbing), was gerecht ist, und formulieren eigene Maßstäbe.',
            '2 UE', [], [8, 10], ['Gerechtigkeit im Arbeitsleben'],
            'Nach welchen Maßstäben möchten die Lernenden, dass in ihrem Betrieb Lohn, Anerkennung und Chancen verteilt werden?',
            ['Die Lernenden unterscheiden Leistungsgerechtigkeit, Bedarfsgerechtigkeit und Chancengerechtigkeit.',
             'Die Lernenden deuten Mt 20,1 bis 16 und Am 8,4 bis 7 als biblische Anfragen an Gerechtigkeit in der Arbeitswelt.',
             'Die Lernenden beurteilen einen Fall aus dem Arbeitsleben mit begründeten Maßstäben.'],
            ['Ich kann drei Arten von Gerechtigkeit an je einem Beispiel erklären.',
             'Ich kann sagen, warum der Weinbergbesitzer allen denselben Lohn zahlt und warum das Anstoß erregt.',
             'Ich kann einen Fall aus dem Arbeitsleben beurteilen und meinen Maßstab nennen.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft stellt eine Situation vor: Zwei Auszubildende im selben Betrieb erhalten am Monatsende dieselbe Vergütung, obwohl eine von ihnen deutlich mehr Überstunden geleistet hat. Die Klasse stimmt ab, ob das gerecht ist, und sammelt Begründungen.'),
             ph('Gerechtigkeitsbegriffe', 15, 'Plenum', 'Die Lehrkraft ordnet die Begründungen drei Maßstäben zu: Leistung (wer mehr leistet, erhält mehr), Bedarf (wer mehr braucht, erhält mehr), Chancen (alle haben dieselben Möglichkeiten). Die Klasse sucht zu jedem Maßstab ein Beispiel aus dem Betrieb (Akkordlohn, Familienzuschlag, Zugang zu Weiterbildung).'),
             ph('Bibeltexte', 25, 'Partnerarbeit', 'Die Paare lesen Mt 20,1 bis 16 und Am 8,4 bis 7. Leitfragen: Nach welchem Maßstab zahlt der Weinbergbesitzer? Was bedeutet ein Denar für einen Tagelöhner und seine Familie? Was wirft Amos den Händlern vor? Die Paare ordnen beide Texte den drei Maßstäben zu.'),
             ph('Fallarbeit', 30, 'Gruppenarbeit', 'Die Gruppen erhalten je einen Fall: Kündigung eines älteren Beschäftigten, Lohn unterhalb des Existenzminimums trotz Vollzeit, Mobbing gegen eine leistungsschwächere Kollegin, ungleiche Bezahlung für gleiche Arbeit. Sie beurteilen den Fall mit mindestens zwei Maßstäben und einem biblischen Impuls und stellen ihr Urteil vor. Unterschiedliche Urteile bleiben nebeneinander stehen.'),
             ph('Sicherung', 10, 'Einzelarbeit', 'Jede Person ergänzt den Satz: In meinem Betrieb wäre es gerecht, wenn ... und begründet den gewählten Maßstab.')],
            ('Fallarbeit', 'Hat jede Gruppe ihr Urteil mit einem ausdrücklich genannten Maßstab begründet?', 'Wenn nicht, die drei Maßstäbe aus der zweiten Phase sichtbar machen und die Gruppen zuordnen lassen.'),
            'Drei Gerechtigkeitsmaßstäbe mit Beispielen, Deutung von Mt 20 und Am 8 und begründete Urteile zu Fällen aus dem Arbeitsleben.',
            None,
            (['Bibel', 'Tafel oder Whiteboard'],
             ['Fallkarten zu Gerechtigkeit im Arbeitsleben', 'Übersicht der drei Gerechtigkeitsmaßstäbe']),
            [fv('Gerecht ist nur, was der Leistung entspricht.', 'Leistung ist ein wichtiger Maßstab, aber nicht der einzige. Auch das Arbeitsrecht berücksichtigt Bedarf und Schutz, etwa durch Mindestlohn, Kündigungsschutz oder besonderen Schutz für Schwangere und schwerbehinderte Menschen.'),
             fv('Das Gleichnis fordert, dass alle Beschäftigten gleich bezahlt werden.', 'Das Gleichnis beschreibt die Güte Gottes, der jedem gibt, was er zum Leben braucht. Es ist keine Anleitung für Tarifverträge, stellt aber die Frage, ob ein Lohn zum Leben reicht.')],
            ('Ein Betrieb zahlt einer Reinigungskraft in Vollzeit einen Lohn, von dem sie ihre Familie nicht ernähren kann. Beurteilen Sie den Fall mit zwei Gerechtigkeitsmaßstäben und einem biblischen Text.',
             'Leistungsgerechtigkeit: Die Arbeit wird vollständig erbracht, der Lohn sollte ihr angemessen sein. Bedarfsgerechtigkeit: Ein Vollzeitlohn sollte den Lebensunterhalt sichern. Biblischer Bezug: Im Gleichnis Mt 20 erhalten alle den Denar, der für einen Tag zum Leben reicht; Amos kritisiert, wer die Armen ausnutzt. Urteil zum Beispiel: Der Lohn ist ungerecht, Abhilfe durch Tarifbindung, Mindestlohn oder Aufstockung. Bewertet werden zwei zutreffend angewendete Maßstäbe, ein passender Bibelbezug und ein begründetes Urteil.'),
            [gk(12, 'ueberpruefbar', 'Die Lernenden nutzen Gerechtigkeitsmaßstäbe als Grundlage für ein Urteil. Überprüfbar über Fallarbeit und Aufgabe.'),
             gk(9, 'gefoerdert', 'Die Lernenden reflektieren das eigene Verständnis von Leistung und Lohn.')])])

modul('10.2', 'Persönlichkeit und Identität', 18, hinweis=OHNE)

modul('10.3', 'Auf der Suche nach Gott', 19, hinweis=OHNE)

modul('10.4', 'Glauben und Handeln', 20,
      [bz('direkt', 'Diakonisches Handeln für Menschen am Rande der Gesellschaft', 'Die Schülerinnen und Schüler beschreiben anhand von persönlichem und kirchlichem Engagement den Zusammenhang von Glauben und Handeln. Inhalte sind „Umgang mit dem Nächsten und diakonisches Handeln, z. B. Menschen mit Behinderung, Kranke, Menschen am Rande der Gesellschaft, Einrichtungen der Diakonie“ sowie biblische Grundlagen wie das Doppelgebot der Liebe, die Werke der Barmherzigkeit (Mt 25) und der barmherzige Samariter.', fs(20, f'{KE} und {IN}'), [10])],
      [idee('Diakonische Einrichtungen am Schulort',
            'Die Klasse erkundet diakonische Einrichtungen am Schulort oder in der Region (zum Beispiel Werkstatt für Menschen mit Behinderung, Tafel, Wohnungslosenhilfe, Sozialstation) und ordnet ihre Arbeit den Werken der Barmherzigkeit (Mt 25,34 bis 46) zu. Die Lernenden prüfen, welche Menschen dort Unterstützung erhalten, welche Berufe dort arbeiten und wie Betriebe und Einzelne mitwirken können.',
            '2 UE', [], [10], ['Diakonisches Handeln für Menschen am Rande der Gesellschaft'],
            'Wie können die Lernenden mit ihrem Beruf und ihrer Zeit dazu beitragen, dass Menschen am Rande der Gesellschaft dazugehören?',
            ['Die Lernenden geben die Werke der Barmherzigkeit nach Mt 25,34 bis 46 wieder.',
             'Die Lernenden beschreiben Aufgaben und Zielgruppen einer diakonischen Einrichtung in der Region.',
             'Die Lernenden stellen den Zusammenhang von Glauben und Handeln an einem Beispiel dar.'],
            ['Ich kann vier Werke der Barmherzigkeit nennen.',
             'Ich kann eine diakonische Einrichtung in unserer Region und ihre Aufgabe beschreiben.',
             'Ich kann erklären, warum für Christen Glauben und Handeln zusammengehören.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt das Kronenkreuz der Diakonie und Fotos aus diakonischen Einrichtungen. Frage: Wer arbeitet hier, und für wen?'),
             ph('Bibeltext', 15, 'Partnerarbeit', 'Die Paare lesen Mt 25,34 bis 46 und notieren die genannten Werke (Hungrige speisen, Durstige tränken, Fremde aufnehmen, Nackte kleiden, Kranke und Gefangene besuchen). Sie fragen: Woran erkennt der Text, wer zu Gott gehört?'),
             ph('Erkundung', 35, 'Gruppenarbeit', 'Die Gruppen recherchieren je eine Einrichtung in der Region über deren Internetauftritt oder vorbereitetes Material: Wer erhält Unterstützung? Welche Berufe arbeiten dort (zum Beispiel Pflege, Hauswirtschaft, Handwerk, Verwaltung)? Wie finanziert sich die Einrichtung? Wo werden Ehrenamtliche oder Spenden gebraucht? Sie ordnen die Arbeit einem Werk der Barmherzigkeit zu.'),
             ph('Präsentation', 20, 'Plenum', 'Die Gruppen stellen ihre Einrichtung in drei Minuten vor. Die Klasse ergänzt eine gemeinsame Übersicht: Einrichtung, Zielgruppe, Werk der Barmherzigkeit, Möglichkeiten der Mitwirkung.'),
             ph('Sicherung', 10, 'Einzelarbeit', 'Jede Person notiert, welche Einrichtung sie am meisten überrascht hat und ob sie sich vorstellen kann, dort mitzuwirken. Die Notiz bleibt privat.')],
            ('Erkundung', 'Hat jede Gruppe die Zielgruppe ihrer Einrichtung konkret beschrieben?', 'Wenn nicht, nach einem typischen Tag eines Menschen fragen, der dort Unterstützung erhält.'),
            'Übersicht über diakonische Einrichtungen in der Region mit Zielgruppen, biblischem Bezug und Möglichkeiten der Mitwirkung.',
            ('Diakonische Einrichtung in der Region', 'Wer möchte, vereinbart mit der Lehrkraft einen Besuch, ein Interview mit einer Mitarbeiterin oder einem Mitarbeiter oder einen gemeinsamen Einsatz der Klasse, etwa bei einer Sammelaktion der Tafel.'),
            (['Bibel', 'Internetzugang'],
             ['Liste diakonischer Einrichtungen am Schulort und in der Region', 'Bilder aus diakonischen Einrichtungen']),
            [fv('Diakonie ist nur Ehrenamt.', 'Die Diakonie ist ein großer Arbeitgeber mit vielen hauptberuflich Beschäftigten in Pflege, Erziehung, Hauswirtschaft, Handwerk und Verwaltung. Ehrenamtliche ergänzen diese Arbeit.'),
             fv('Hilfe erhalten nur Mitglieder der Kirche.', 'Diakonische Einrichtungen stehen allen Menschen offen, unabhängig von Religion und Herkunft. Das entspricht dem Gleichnis vom barmherzigen Samariter.')],
            ('Wählen Sie eine diakonische Einrichtung aus dem Unterricht. Beschreiben Sie ihre Aufgabe und erklären Sie mit Mt 25,34 bis 46, warum Christen sich dort engagieren.',
             'Zum Beispiel: Die Tafel sammelt überschüssige Lebensmittel und gibt sie an Menschen mit geringem Einkommen weiter. Das entspricht dem Werk, Hungrige zu speisen. Nach Mt 25 begegnet Christus in den Bedürftigen, deshalb zeigt sich Glaube im Handeln. Bewertet werden eine zutreffende Beschreibung von Aufgabe und Zielgruppe und ein passender Bibelbezug.'),
            [gk(11, 'gefoerdert', 'Die Lernenden nehmen die Lage von Menschen am Rande der Gesellschaft wahr.'),
             gk(1, 'ueberpruefbar', 'Die Lernenden erschließen Wissen über soziale Einrichtungen der Region. Überprüfbar über Übersicht und Aufgabe.')])])

modul('10.5', 'Gelingendes Leben', 21,
      [bz('direkt', 'Abhängigkeit und Sucht', 'Inhalte sind „moderne Glücksangebote, z. B. Körperkult, Karriere, Konsum, Reichtum, Schönheit, Glücksspiel, Alkohol“ sowie „Gefahr von Missbrauch; Abhängigkeit und Sucht“. Die Schülerinnen und Schüler setzen sich mit den vielfältigen Glücksangeboten kritisch auseinander.', fs(21, f'{KE} und {IN}'), [3]),
       bz('indirekt', 'Glücksversprechen von Konsum und Reichtum', 'Die Schülerinnen und Schüler beschreiben biblische Vorstellungen von einem gelingenden Leben, unter anderem am reichen Jüngling (Lk 18,18 bis 27) und an den Seligpreisungen, und setzen sie zu den eigenen Lebensentwürfen in Beziehung. Hier lässt sich die Frage anschließen, wie viel Konsum ein gelingendes Leben braucht.', fs(21, f'{KE} und {IN}'), [12])],
      [idee('Glücksversprechen, Konsum und Sucht',
            'Die Klasse untersucht, welche Glücksversprechen Konsum, Reichtum, Glücksspiel und Alkohol machen und wann aus Genuss Abhängigkeit wird. Mit der Erzählung vom reichen Jüngling (Lk 18,18 bis 27) und den Seligpreisungen (Mt 5,1 bis 12) prüfen die Lernenden, was ein Leben trägt, und kennen Hilfsangebote bei Abhängigkeit.',
            '2 UE', [], [3, 12], ['Abhängigkeit und Sucht', 'Glücksversprechen von Konsum und Reichtum'],
            'Was brauchen die Lernenden wirklich für ein gelingendes Leben, und woran erkennen sie, wann ein Glücksangebot sie abhängig macht?',
            ['Die Lernenden beschreiben Glücksversprechen moderner Angebote und deren Grenzen.',
             'Die Lernenden unterscheiden Genuss, Missbrauch und Abhängigkeit an Merkmalen.',
             'Die Lernenden setzen eine biblische Vorstellung von gelingendem Leben zu eigenen Lebensentwürfen in Beziehung.'],
            ['Ich kann zu zwei Glücksangeboten sagen, was sie versprechen und was sie nicht halten.',
             'Ich kann drei Anzeichen nennen, an denen man Abhängigkeit erkennt.',
             'Ich kann eine Stelle aus Lk 18 oder Mt 5 auf mein eigenes Leben beziehen.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt Werbung für Sportwetten, ein Luxusprodukt und ein alkoholisches Getränk. Frage: Welches Gefühl wird hier versprochen?'),
             ph('Glücksangebote', 20, 'Gruppenarbeit', 'Die Gruppen untersuchen je ein Angebot (Konsum und Shopping, Reichtum, Glücksspiel, Alkohol, Körperkult). Leitfragen: Was verspricht es? Was kostet es, an Geld, Zeit, Gesundheit und Ressourcen? Wer verdient daran?'),
             ph('Abhängigkeit', 20, 'Plenum', 'Die Lehrkraft stellt Merkmale von Abhängigkeit vor (Kontrollverlust, Steigerung der Menge, Vernachlässigung anderer Bereiche, Entzugserscheinungen). Die Klasse ordnet zu, wann bei den Angeboten aus Genuss Missbrauch oder Abhängigkeit wird. Persönliche Erfahrungen werden nicht abgefragt. Die Lehrkraft nennt Beratungsstellen am Schulort.'),
             ph('Bibeltexte', 25, 'Partnerarbeit', 'Die Paare lesen Lk 18,18 bis 27 und Mt 5,1 bis 12. Leitfragen: Was hindert den reichen Mann, Jesus zu folgen? Wen preist Jesus glücklich? Was trägt nach diesen Texten ein Leben? Sie vergleichen mit einem Glücksversprechen aus der Gruppenarbeit.'),
             ph('Sicherung', 15, 'Einzelarbeit', 'Jede Person notiert drei Dinge, die zu ihrem gelingenden Leben gehören und nichts kosten, und eine Sache, auf die sie verzichten könnte. Die Notiz bleibt privat.')],
            ('Glücksangebote', 'Hat jede Gruppe neben dem Geld auch Kosten für Gesundheit oder Umwelt benannt?', 'Wenn nicht, nach Herstellung, Verpackung oder Folgen für das Umfeld fragen.'),
            'Analyse von Glücksangeboten, Merkmale von Abhängigkeit mit Hilfsangeboten und Vergleich mit biblischen Vorstellungen.',
            None,
            (['Bibel'],
             ['Werbebeispiele zu Glücksspiel, Konsum und Alkohol', 'Übersicht der Beratungsstellen am Schulort (aktuell prüfen)']),
            [fv('Abhängig sind nur Menschen, die jeden Tag Alkohol trinken.', 'Abhängigkeit zeigt sich an Merkmalen wie Kontrollverlust und Vernachlässigung anderer Bereiche, nicht nur an der Häufigkeit. Auch Glücksspiel, Kaufen oder Medien können abhängig machen.'),
             fv('Die Bibel verbietet Reichtum.', 'Die Bibel warnt davor, das Leben auf Besitz zu bauen und andere dabei zu übersehen. Entscheidend ist nach Lk 18, ob etwas wichtiger wird als Gott und die Nächsten.')],
            ('Beschreiben Sie das Glücksversprechen eines Angebots aus dem Unterricht, nennen Sie zwei Merkmale, an denen man eine Abhängigkeit erkennt, und beziehen Sie Lk 18,18 bis 27 darauf.',
             'Zum Beispiel Sportwetten: Versprechen von schnellem Geld und Spannung. Merkmale einer Abhängigkeit: Kontrollverlust über Einsätze, Verschuldung, Vernachlässigung von Freunden und Arbeit. Lk 18: Der reiche Mann kann sich vom Besitz nicht lösen; was das Leben bestimmt, kann es auch einengen. Bewertet werden ein zutreffendes Versprechen, zwei Merkmale und ein passender Bezug.'),
            [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Risiken von Glücksangeboten. Überprüfbar über die Merkmale von Abhängigkeit.'),
             gk(9, 'gefoerdert', 'Die Lernenden reflektieren eigene Vorstellungen von gelingendem Leben.')])])

# ============================================================ Jahrgangsstufe 11

modul('11.1', 'Arbeit und Freizeit', 22,
      [bz('direkt', 'Folgen der Sonntagsarbeit und Ruhezeiten', 'Die Schülerinnen und Schüler leiten aus der christlichen Deutung von Arbeit und Freizeit als geschenkter Lebenszeit Konsequenzen für Individuum und Gesellschaft ab. Inhalte sind „Sonn- und Feiertage als wertvolle Unterbrechung der Arbeitszeit“ (Gen 2,2f., Ex 20,8ff.), „Möglichkeiten des Innehaltens und bewussten Erlebens von Zeit und Ruhe“ und „Folgen der Sonntagsarbeit für die einzelne Person, für Familie und Gesellschaft“.', fs(22, f'{KE} und {IN}'), [3, 8])],
      [idee('Sonntagsruhe und Arbeitszeit im eigenen Beruf',
            'Die Klasse untersucht, in welchen Berufen und aus welchen Gründen am Sonntag gearbeitet wird, und vergleicht das mit dem biblischen Ruhetag (Gen 2,2 bis 3, Ex 20,8 bis 11) und dem Schutz des Sonntags im Grundgesetz. Die Lernenden beurteilen Folgen der Sonntagsarbeit für die einzelne Person, die Familie und die Gesellschaft und entwickeln Regeln für Ruhezeiten im eigenen Beruf.',
            '2 UE', [], [3, 8], ['Folgen der Sonntagsarbeit und Ruhezeiten'],
            'Wie möchten die Lernenden Arbeit und Ruhe in ihrem Beruf gestalten, damit Gesundheit, Familie und Gemeinschaft nicht zu kurz kommen?',
            ['Die Lernenden geben die Begründung des Ruhetags in Gen 2,2 bis 3 und Ex 20,8 bis 11 wieder.',
             'Die Lernenden beschreiben den rechtlichen Schutz von Sonn- und Feiertagen und Ausnahmen in ihrem Berufsfeld.',
             'Die Lernenden beurteilen Folgen der Sonntagsarbeit aus verschiedenen Perspektiven.'],
            ['Ich kann erklären, warum der Sabbat in der Bibel für alle gilt, auch für Knechte, Mägde und Fremde.',
             'Ich kann sagen, ob und warum in meinem Beruf am Sonntag gearbeitet wird.',
             'Ich kann eine Folge der Sonntagsarbeit für die Familie und eine für die Gesellschaft nennen.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Klasse stellt sich in einer Reihe auf: von „arbeite nie am Sonntag“ bis „arbeite jeden Sonntag“. Die Lernenden nennen, wo möglich, den Grund, etwa Pflege, Gastronomie, Schichtbetrieb, Notdienst.'),
             ph('Bibeltexte', 20, 'Partnerarbeit', 'Die Paare lesen Gen 2,2 bis 3 und Ex 20,8 bis 11. Leitfragen: Wer ruht? Für wen gilt das Gebot? Warum ist der Ruhetag auch ein Schutz für Abhängige? Sie halten den Gedanken fest, dass Zeit ein Geschenk ist und nicht nur Arbeitszeit.'),
             ph('Rechtslage', 15, 'Plenum', 'Die Lehrkraft stellt den Schutz des Sonntags vor (Art. 140 GG in Verbindung mit Art. 139 der Weimarer Reichsverfassung, Sonn- und Feiertagsruhe nach dem Arbeitszeitgesetz mit Ausnahmen, Ersatzruhetag, besondere Regeln für Jugendliche). Die Klasse prüft, welche Ausnahmen für ihr Berufsfeld gelten. Rechtslage aktuell prüfen.'),
             ph('Perspektiven', 30, 'Gruppenarbeit', 'Die Gruppen beurteilen einen Vorschlag, den verkaufsoffenen Sonntag in der Stadt deutlich auszuweiten, aus je einer Perspektive: Beschäftigte im Einzelhandel mit Kindern, Geschäftsinhaberin, Sportverein und Kirchengemeinde, Kundin, die unter der Woche lange arbeitet. Sie benennen Vorteile, Nachteile und gesundheitliche Folgen fehlender Ruhezeiten. In einem kurzen Gespräch treffen die Perspektiven aufeinander.'),
             ph('Sicherung', 15, 'Einzelarbeit', 'Jede Person formuliert zwei Regeln für Ruhezeiten, die sie sich im Beruf und in der Freizeit vornimmt, zum Beispiel feste freie Tage, erreichbar sein nur im Dienst.')],
            ('Perspektiven', 'Hat jede Gruppe Folgen für Gesundheit oder Familie und nicht nur wirtschaftliche Folgen genannt?', 'Wenn nicht, nach dem gemeinsamen freien Tag in der Familie oder im Verein fragen.'),
            'Biblische Begründung des Ruhetags, Übersicht über Rechtslage und Ausnahmen, Perspektivengespräch und eigene Regeln für Ruhezeiten.',
            None,
            (['Bibel', 'Grundgesetz'],
             ['Auszug aus dem Arbeitszeitgesetz zu Sonn- und Feiertagsruhe (aktuell prüfen)', 'Rollenkarten für das Perspektivengespräch']),
            [fv('Der Sonntag ist geschützt, weil die Kirche es so will.', 'Der Sonntag ist im Grundgesetz als Tag der Arbeitsruhe und der seelischen Erhebung geschützt. Das dient allen Menschen, auch denen, die nicht religiös sind, etwa für Familie, Vereine und Erholung.'),
             fv('Wer am Sonntag arbeitet, handelt gegen die Bibel.', 'Auch biblisch gibt es Ausnahmen, etwa um Leben zu retten oder zu helfen (Mk 2,27; Lk 14,5). Pflege, Rettungsdienst oder Versorgung sind notwendig. Wichtig ist, dass Ruhe an einem anderen Tag gesichert ist.')],
            ('Ein Betrieb plant, dass Auszubildende regelmäßig am Sonntag arbeiten, ohne dass es dafür einen betrieblichen Grund gibt. Beurteilen Sie das mit einem biblischen Text und mit dem Schutz des Sonntags.',
             'Ex 20,8 bis 11 gibt allen, auch Abhängigen, einen Ruhetag, Zeit ist nicht nur Arbeitszeit. Das Grundgesetz schützt den Sonntag als Tag der Arbeitsruhe, Ausnahmen bedürfen eines Grundes (zum Beispiel Pflege, Gastronomie, durchlaufende Produktion), für Jugendliche gelten strengere Regeln. Ohne Grund ist die Planung nicht zulässig und schadet Erholung und Familienleben. Bewertet werden ein zutreffender Bibelbezug, die Rechtslage und ein begründetes Urteil.'),
            [gk(8, 'ueberpruefbar', 'Die Lernenden wägen wirtschaftliche Interessen gegen Gesundheit und Gemeinschaft ab. Überprüfbar über Perspektivengespräch und Aufgabe.'),
             gk(10, 'gefoerdert', 'Die Lernenden planen eigene Ruhezeiten.')])])

modul('11.2', 'Interaktion und Kommunikation', 23,
      [bz('direkt', 'Konstruktive Konfliktlösung und Gewaltverzicht', 'Die Schülerinnen und Schüler „begreifen Konflikte als praktische und ethische Herausforderungen und entwickeln adäquate, auch christlich begründete Lösungsstrategien“. Inhalte sind unter anderem Kommunikation im Betrieb, die „Vielfalt von Konflikten und ihrer Ursachen; konstruktive Konfliktlösungen, z. B. das Modell der Streitschlichtung“ und biblische Impulse wie Gewaltverzicht und Versöhnung.', fs(23, f'{KE} und {IN}'), [16])],
      [idee('Streitschlichtung bei Konflikten im Betrieb',
            'Die Klasse analysiert einen typischen Konflikt im Ausbildungsbetrieb und erprobt das Modell der Streitschlichtung (Mediation) in Rollenspielen. Mit biblischen Impulsen zu Gewaltverzicht und Versöhnung (Mt 5,38 bis 48; Mt 18,15 bis 17) prüfen die Lernenden, wie ein Konflikt ohne Sieger und Verlierer gelöst werden kann.',
            '2 UE', [], [16], ['Konstruktive Konfliktlösung und Gewaltverzicht'],
            'Wie lösen die Lernenden Konflikte im Betrieb so, dass alle Beteiligten weiter gut zusammenarbeiten können?',
            ['Die Lernenden beschreiben Ursachen und Eskalationsstufen eines Konflikts.',
             'Die Lernenden wenden die Schritte der Streitschlichtung in einem Rollenspiel an.',
             'Die Lernenden deuten biblische Impulse zu Gewaltverzicht und Versöhnung als Lösungsstrategie.'],
            ['Ich kann die Ursache eines Konflikts von seinem Anlass unterscheiden.',
             'Ich kann die fünf Schritte der Streitschlichtung nennen und anwenden.',
             'Ich kann erklären, was Mt 18,15 bis 17 über den Umgang mit Konflikten sagt.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft schildert einen Konflikt: Zwei Auszubildende geraten in der Werkstatt aneinander, weil einer immer wieder Werkzeug liegen lässt, das der andere aufräumen muss. Die Auseinandersetzung setzt sich in der Chatgruppe fort. Die Klasse sammelt, wie es weitergehen könnte.'),
             ph('Konfliktanalyse', 15, 'Partnerarbeit', 'Die Paare unterscheiden Anlass und Ursache (zum Beispiel ungeklärte Zuständigkeit, fehlende Anerkennung) und ordnen den Verlauf Eskalationsstufen zu, von der Verhärtung bis zum offenen Angriff.'),
             ph('Bibelimpuls', 15, 'Plenum', 'Die Klasse liest Mt 18,15 bis 17 und Mt 5,38 bis 41. Leitfragen: In welcher Reihenfolge soll ein Konflikt angesprochen werden? Was bedeutet es, auf Vergeltung zu verzichten? Die Lehrkraft stellt die fünf Schritte der Streitschlichtung vor: Einleitung, Sichtweisen darstellen, Gefühle und Interessen klären, Lösungen sammeln, Vereinbarung treffen.'),
             ph('Rollenspiel', 35, 'Gruppenarbeit', 'In Dreiergruppen übernehmen zwei Lernende die Konfliktparteien und eine Person die Schlichtung. Sie spielen den Fall aus dem Einstieg oder einen eigenen, anonymisierten Fall durch und halten die Vereinbarung schriftlich fest. Danach wechseln die Rollen. Niemand muss eine eigene Konfliktgeschichte erzählen.'),
             ph('Auswertung', 15, 'Plenum', 'Die Klasse wertet aus: Welcher Schritt war schwierig? Was hat geholfen? Welche Anlaufstellen gibt es im Betrieb (Ausbilderin oder Ausbilder, Jugend- und Auszubildendenvertretung, Betriebsrat)?')],
            ('Rollenspiel', 'Enthält jede Vereinbarung eine Regel, die beide Seiten erfüllen?', 'Wenn nicht, zurück zum Schritt Interessen klären: Was braucht jede Seite wirklich?'),
            'Konfliktanalyse, schriftliche Vereinbarungen aus dem Rollenspiel und Übersicht über Anlaufstellen im Betrieb.',
            None,
            (['Bibel'],
             ['Fallkarte Konflikt in der Werkstatt', 'Ablaufkarte Streitschlichtung in fünf Schritten']),
            [fv('Gewaltverzicht heißt, sich alles gefallen zu lassen.', 'Mt 18,15 bis 17 fordert ausdrücklich, Unrecht anzusprechen. Gewaltverzicht bedeutet, auf Vergeltung zu verzichten und einen Weg zu suchen, der den anderen nicht vernichtet.'),
             fv('Bei einem Konflikt gibt es immer einen Schuldigen.', 'Konflikte haben oft mehrere Ursachen, etwa ungeklärte Zuständigkeiten. Die Streitschlichtung fragt nach Interessen statt nach Schuld und sucht eine Lösung für beide Seiten.')],
            ('Beschreiben Sie die fünf Schritte der Streitschlichtung und wenden Sie sie auf den Konflikt um das liegengelassene Werkzeug an.',
             'Einleitung (Regeln, Vertraulichkeit), Sichtweisen darstellen (beide schildern ohne Unterbrechung), Gefühle und Interessen klären (Ärger über Mehrarbeit, Wunsch nach Anerkennung), Lösungen sammeln (feste Zuständigkeit, Aufräumplan, Werkzeugtafel), Vereinbarung treffen (schriftlich, mit Termin zur Überprüfung). Bewertet werden die richtige Reihenfolge und eine Vereinbarung, die beide Interessen berücksichtigt.'),
            [gk(8, 'ueberpruefbar', 'Die Lernenden wägen die Interessen beider Konfliktparteien ab. Überprüfbar über Vereinbarung und Aufgabe.'),
             gk(11, 'gefoerdert', 'Die Lernenden versetzen sich in die Lage der anderen Konfliktpartei.')])])

modul('11.3', 'Jesus Christus', 24, hinweis=OHNE)

modul('11.4', 'Unverfügbarkeit menschlichen Lebens', 25,
      [bz('direkt', 'Schutz des Lebens in Medizin und Strafrecht', 'Die Schülerinnen und Schüler beschreiben an Problemstellungen aus Medizin, Strafrecht oder individueller Selbstbestimmung, wie über menschliches Leben verfügt wird, und beziehen begründet Position. Inhalte sind „die Frage nach dem Schutz des Lebens“ bei Themen wie Pränataldiagnostik, Organspende, Todesstrafe und Sterbehilfe sowie das Leben als Gabe Gottes. Verweis auf SK 11.1 Staatsziele und Staatsordnung.', fs(25, f'{KE} und {IN}'), [3, 16])],
      [idee('Organspende als Gewissensentscheidung',
            'Die Klasse informiert sich über die Organspende in Deutschland und die geltende Entscheidungslösung. Mit dem christlichen Verständnis des Lebens als Gabe Gottes und dem Doppelgebot der Liebe wägen die Lernenden Argumente ab und reflektieren die Rolle des Gewissens. Jede Person entscheidet frei, ob und wie sie ihre Entscheidung festhält.',
            '2 UE', [], [3], ['Schutz des Lebens in Medizin und Strafrecht'],
            'Wie entscheiden die Lernenden über eine mögliche Organspende, und wie begründen sie ihre Entscheidung vor sich selbst und anderen?',
            ['Die Lernenden beschreiben Ablauf und Rechtslage der Organspende in Deutschland.',
             'Die Lernenden stellen Argumente für und gegen die Organspende aus christlicher und nicht religiöser Sicht dar.',
             'Die Lernenden reflektieren die Rolle des Gewissens in einer Entscheidung über das eigene Leben und Sterben.'],
            ['Ich kann erklären, was die Entscheidungslösung bedeutet.',
             'Ich kann je zwei Argumente für und gegen eine Organspende nennen.',
             'Ich kann beschreiben, was eine Gewissensentscheidung ausmacht.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt einen Organspendeausweis und eine kurze Zahl zu Menschen auf der Warteliste (Beispielwert, aktuell prüfen). Frage: Was wäre, wenn ein Mensch aus Ihrem Umfeld auf ein Organ wartet?'),
             ph('Information', 20, 'Partnerarbeit', 'Die Paare erarbeiten mit Material der Bundeszentrale für gesundheitliche Aufklärung (aktuell prüfen): Wann ist eine Organspende möglich (Hirntod)? Was bedeutet die Entscheidungslösung? Wo kann man die Entscheidung festhalten (Ausweis, Register, Patientenverfügung)? Wer entscheidet, wenn nichts festgehalten ist?'),
             ph('Argumente', 25, 'Gruppenarbeit', 'Die Gruppen sammeln Argumente für und gegen die Organspende und ordnen sie: medizinisch, ethisch, religiös, persönlich. Sie lesen Mt 22,37 bis 40 und eine kurze Stellungnahme der evangelischen Kirche (aktuell prüfen) und prüfen, welche Argumente sich christlich begründen lassen. Die Lehrkraft macht deutlich, dass Christen zu unterschiedlichen Entscheidungen kommen.'),
             ph('Gewissen', 20, 'Plenum', 'Die Klasse klärt, was eine Gewissensentscheidung ausmacht: informiert, frei, begründet, verantwortet. Die Lernenden prüfen, warum die Organspende freiwillig bleiben muss und warum niemand zu einer Entscheidung gedrängt werden darf.'),
             ph('Sicherung', 15, 'Einzelarbeit', 'Jede Person notiert für sich, was sie zu einer Entscheidung noch wissen möchte oder wie sie entschieden hat. Die Entscheidung wird nicht abgefragt und nicht bewertet. Ein Organspendeausweis liegt freiwillig zum Mitnehmen aus.')],
            ('Argumente', 'Hat jede Gruppe Argumente beider Seiten gesammelt und nicht nur einer?', 'Wenn nicht, die Gruppe bitten, die Sicht einer Person einzunehmen, die anders entscheiden würde.'),
            'Information zu Organspende und Rechtslage, geordnete Argumente und Kriterien einer Gewissensentscheidung.',
            None,
            (['Bibel', 'Organspendeausweise'],
             ['Informationsmaterial der Bundeszentrale für gesundheitliche Aufklärung (aktuell prüfen)', 'Kurze Stellungnahme der evangelischen Kirche zur Organspende (aktuell prüfen)']),
            [fv('Christen müssen Organspender sein, weil Nächstenliebe es verlangt.', 'Die evangelische Kirche würdigt die Organspende als Zeichen der Nächstenliebe, betont aber, dass sie eine freie Gewissensentscheidung bleibt. Auch eine Ablehnung kann verantwortet sein.'),
             fv('Wer einen Ausweis hat, wird im Krankenhaus schlechter behandelt.', 'Die Behandlung richtet sich nach dem Ziel, das Leben zu retten. Eine Organspende kommt erst nach festgestelltem Hirntod in Betracht, der nach festgelegten Regeln von zwei Ärztinnen oder Ärzten unabhängig festgestellt wird.')],
            ('Erklären Sie die Entscheidungslösung bei der Organspende und begründen Sie, warum die Entscheidung eine Gewissensentscheidung ist.',
             'Nach der Entscheidungslösung wird niemand automatisch Organspenderin oder Organspender. Jede Person soll sich informieren und kann ihre Entscheidung in Ausweis oder Register festhalten, sonst entscheiden die Angehörigen nach dem mutmaßlichen Willen. Gewissensentscheidung, weil sie das eigene Sterben und das Leben anderer betrifft, frei getroffen und persönlich verantwortet werden muss. Bewertet werden die zutreffende Erklärung und die Merkmale einer Gewissensentscheidung, nicht die eigene Entscheidung.'),
            [gk(4, 'ueberpruefbar', 'Die Lernenden wägen Chancen und Unsicherheiten einer Entscheidung ab. Überprüfbar über Argumente und Aufgabe.'),
             gk(11, 'gefoerdert', 'Die Lernenden nehmen die Lage von Menschen wahr, die auf ein Organ warten.')])])

modul('11.5', 'Umgang mit Vergänglichkeit', 26, hinweis=OHNE)

# ============================================================ Jahrgangsstufe 12/13

modul('12.1', 'Arbeit und Weltwirtschaft', 27,
      [bz('explizit', 'Globalisierung, Klimawandel und Bewahrung der Schöpfung', 'Die Schülerinnen und Schüler analysieren Aspekte der Globalisierung und deren Folgen und setzen sich damit aus christlicher Perspektive auseinander. Inhalte sind „Globalisierung und deren Folgen, z. B. Produktionsverlagerung in Billiglohnländer, Klimawandel, Umgang mit Ressourcen“, „christliche Grundgedanken wie Gerechtigkeit, Teilhabe, Schöpfung bebauen und bewahren“ und „Umsetzungsmöglichkeiten des Mottos ‚Global denken, lokal handeln‘“. Verweis auf SK 12.2 Lebens- und Zukunftssicherung durch ökologisch nachhaltige Entwicklung.', fs(27, f'{KE} und {IN}'), [12, 13]),
       bz('direkt', 'Fairer Handel und Produktionsbedingungen', 'Die Schülerinnen und Schüler reflektieren das eigene Konsumverhalten und prüfen Alternativen. Inhalte sind Produktionsbedingungen und Handelswege von Konsumgütern wie Kaffee, Bananen, Fußbällen, Textilien und Blumen sowie „Sinn und Grundprinzipien des fairen Handels, z. B. angemessene Arbeitsbedingungen, gerechter Lohn, Ablehnung von Kinderarbeit“.', fs(27, f'{KE} und {IN}'), [8, 12])],
      [idee('Lieferkette eines Konsumguts und fairer Handel',
            'Die Klasse verfolgt die Lieferkette eines Konsumguts, das der Lehrplan nennt (Fußball, T-Shirt, Kaffee, Bananen oder Schnittblumen), vom Rohstoff bis zum Verkauf. Die Lernenden prüfen Arbeitsbedingungen, Lohn und Kinderarbeit an den einzelnen Stationen, vergleichen konventionellen und fairen Handel und beurteilen beides mit den christlichen Grundgedanken Gerechtigkeit und Teilhabe.',
            '2 UE', ['10.1'], [8, 12], ['Fairer Handel und Produktionsbedingungen'],
            'Was sind die Lernenden bereit, beim Einkauf und im Beruf für faire Arbeitsbedingungen in der Lieferkette zu tun?',
            ['Die Lernenden beschreiben Stationen und Arbeitsbedingungen in der Lieferkette eines Konsumguts.',
             'Die Lernenden erklären Grundprinzipien des fairen Handels.',
             'Die Lernenden beurteilen konventionellen und fairen Handel mit christlichen Grundgedanken.'],
            ['Ich kann vier Stationen der Lieferkette meines Produkts nennen.',
             'Ich kann drei Grundprinzipien des fairen Handels erklären.',
             'Ich kann begründen, was Gerechtigkeit und Teilhabe für den Handel bedeuten.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft legt einen Fußball, ein T-Shirt, eine Packung Kaffee, Bananen und eine Rose auf den Tisch. Die Lernenden schätzen, wie viele Kilometer und wie viele Hände jedes Produkt hinter sich hat.'),
             ph('Lieferkette', 30, 'Gruppenarbeit', 'Jede Gruppe wählt ein Produkt und stellt die Lieferkette mit vorbereitetem Material auf einem Plakat dar: Rohstoff, Verarbeitung, Transport, Handel, Verkauf. Zu jeder Station notiert sie Arbeitsbedingungen, Lohn oder Preis, Kinderarbeit und Umweltfolgen. Beispielwerte zur Verteilung des Verkaufspreises aktuell prüfen.'),
             ph('Fairer Handel', 20, 'Partnerarbeit', 'Die Paare erarbeiten die Grundprinzipien des fairen Handels (Mindestpreis, Prämie, angemessene Arbeitsbedingungen, Verbot ausbeuterischer Kinderarbeit, langfristige Handelsbeziehungen) und tragen ein, an welchen Stationen ihres Produkts sie wirken.'),
             ph('Beurteilung', 20, 'Plenum', 'Die Klasse liest Am 5,24 („Es ströme aber das Recht wie Wasser und die Gerechtigkeit wie ein nie versiegender Bach“) und beurteilt: Was bedeuten Gerechtigkeit und Teilhabe für die Menschen am Anfang der Lieferkette? Was leistet der faire Handel, wo liegen seine Grenzen (Marktanteil, Preis, Kontrolle)?'),
             ph('Sicherung', 10, 'Einzelarbeit', 'Jede Person notiert, wo sie selbst Einfluss auf eine Lieferkette hat: privat beim Einkauf und im Beruf, etwa bei Arbeitskleidung, Kantine, Beschaffung oder Beratung von Kundschaft.')],
            ('Lieferkette', 'Hat jede Gruppe an mindestens einer Station Lohn oder Arbeitsbedingungen konkret beschrieben?', 'Wenn nicht, mit dem Material die Station mit der geringsten Bezahlung suchen.'),
            'Plakate zu Lieferketten, Grundprinzipien des fairen Handels und Beurteilung mit christlichen Grundgedanken.',
            ('Schule oder Ausbildungsbetrieb', 'Wer möchte, prüft, welche fair gehandelten Produkte es in Schulcafeteria, Betriebskantine oder bei der Arbeitskleidung gibt, und schlägt der zuständigen Stelle eine Ergänzung vor.'),
            (['Bibel', 'Plakate', 'Produkte für den Einstieg'],
             ['Material zu Lieferketten der gewählten Produkte (aktuell prüfen)', 'Übersicht der Grundprinzipien und Siegel des fairen Handels']),
            [fv('Fair gehandelte Produkte sind nur teurer, das Geld kommt bei den Erzeugern nicht an.', 'Siegel des fairen Handels sichern Mindestpreise und Prämien, die kontrolliert werden. Wie viel bei einzelnen Beschäftigten ankommt, ist unterschiedlich. Fairer Handel löst nicht alle Probleme, verbessert aber die Bedingungen für viele Erzeuger.'),
             fv('Einzelne können an der Weltwirtschaft nichts ändern.', 'Einzelne Kaufentscheidungen wirken klein, zusammen verändern sie die Nachfrage. Im Beruf entscheiden Beschäftigte oft über größere Mengen, etwa beim Einkauf eines Betriebs.')],
            ('Wählen Sie ein Produkt aus dem Unterricht. Beschreiben Sie zwei Stationen seiner Lieferkette und erklären Sie, wie der faire Handel dort die Bedingungen verändern soll.',
             'Zum Beispiel Fußball: Nähen in Heimarbeit mit Stücklohn, Gefahr von Kinderarbeit; Handel und Verkauf mit hohem Anteil am Verkaufspreis. Fairer Handel: Mindestlohn oder Mindestpreis, Prämie für Gemeinschaftsprojekte, Verbot ausbeuterischer Kinderarbeit, Kontrollen. Bewertet werden zwei zutreffend beschriebene Stationen und eine passende Erklärung.'),
            [gk(1, 'ueberpruefbar', 'Die Lernenden bauen Wissen über globale Handelswege auf. Überprüfbar über Plakat und Aufgabe.'),
             gk(12, 'gefoerdert', 'Die Lernenden nutzen Gerechtigkeit und Teilhabe als Maßstab für den Handel.')]),
       idee('Global denken, lokal handeln im eigenen Alltag',
            'Die Klasse verbindet die Folgen der Globalisierung für Klima und Ressourcen mit dem Auftrag, die Schöpfung zu bebauen und zu bewahren (Gen 2,15). Die Lernenden prüfen ihr eigenes Konsumverhalten in einem Bereich (Ernährung, Kleidung, Elektronik oder Mobilität), recherchieren Alternativen und entwickeln ein Vorhaben nach dem Motto „Global denken, lokal handeln“ für Klasse, Schule oder Betrieb.',
            '2 UE', [], [12, 13], ['Globalisierung, Klimawandel und Bewahrung der Schöpfung'],
            'Welches Vorhaben setzen die Lernenden um, damit ihr Konsum Klima und Ressourcen weniger belastet?',
            ['Die Lernenden beschreiben Folgen der Globalisierung für Klima und Ressourcen an einem Konsumbereich.',
             'Die Lernenden erklären den Auftrag, die Schöpfung zu bebauen und zu bewahren.',
             'Die Lernenden prüfen eigenes Konsumverhalten und entwickeln ein umsetzbares Vorhaben.'],
            ['Ich kann an einem Beispiel zeigen, wie mein Konsum mit dem Klimawandel zusammenhängt.',
             'Ich kann erklären, was „bebauen und bewahren“ in Gen 2,15 bedeutet.',
             'Ich kann unser Vorhaben beschreiben und sagen, wer es umsetzt.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft schreibt das Motto „Global denken, lokal handeln“ an die Tafel. Die Klasse sammelt, was „global“ und was „lokal“ beim eigenen Smartphone, Frühstück oder der Kleidung bedeutet.'),
             ph('Schöpfungsauftrag', 15, 'Partnerarbeit', 'Die Paare lesen Gen 1,28 und Gen 2,15 und klären die Verben „herrschen“, „bebauen“ und „bewahren“. Sie halten fest, was der Auftrag für den Umgang mit Klima und Ressourcen bedeutet.'),
             ph('Konsumcheck', 25, 'Gruppenarbeit', 'Die Gruppen wählen einen Bereich (Ernährung, Kleidung, Elektronik, Mobilität). Sie beschreiben mit vorbereitetem Material Folgen für Klima und Ressourcen (zum Beispiel Treibhausgase, Wasserverbrauch, Rohstoffe, Abfall; Beispielwerte aktuell prüfen) und sammeln Alternativen: weniger, länger nutzen, reparieren, gebraucht, regional, fair. Eigenes Verhalten wird freiwillig und ohne Bewertung eingebracht.'),
             ph('Vorhaben', 30, 'Gruppenarbeit', 'Jede Gruppe entwickelt ein kleines Vorhaben für Klasse, Schule oder Betrieb, etwa Reparaturtreff, Kleidertausch, Mitfahrbörse, Angebot regionaler Produkte, Sammlung alter Mobiltelefone. Sie klären Ziel, Schritte, Beteiligte und wer zustimmen muss.'),
             ph('Sicherung', 10, 'Plenum', 'Die Gruppen stellen ihr Vorhaben in einem Satz vor. Die Klasse wählt, welches sie gemeinsam umsetzt oder weitergibt.')],
            ('Vorhaben', 'Hat jedes Vorhaben einen ersten Schritt mit Termin und verantwortlicher Person?', 'Wenn nicht, gemeinsam den kleinsten möglichen ersten Schritt festlegen.'),
            'Deutung des Schöpfungsauftrags, Konsumcheck mit Alternativen und Vorhaben nach dem Motto „Global denken, lokal handeln“.',
            ('Schule, Ausbildungsbetrieb oder Kirchengemeinde', 'Die Klasse setzt ein Vorhaben um oder gibt es an Schulleitung, Umweltgruppe der Schule, Jugend- und Auszubildendenvertretung oder Kirchengemeinde weiter. Ob und wie es umgesetzt wird, bleibt offen.'),
            (['Bibel', 'Plakate'],
             ['Material zu Klima- und Ressourcenfolgen der vier Konsumbereiche (Beispielwerte aktuell prüfen)', 'Planungsvorlage für ein Vorhaben']),
            [fv('Der Klimawandel ist nur Sache der Politik und der Industrie.', 'Politik und Industrie haben große Hebel. Konsum, Berufsalltag und Initiativen vor Ort tragen aber ebenfalls dazu bei, und sie zeigen, was Menschen wollen.'),
             fv('Der Auftrag „macht euch die Erde untertan“ erlaubt, die Natur beliebig zu nutzen.', 'Gen 2,15 spricht vom Bebauen und Bewahren. Viele Auslegungen verstehen die Herrschaft des Menschen als Fürsorge für die Schöpfung, nicht als Erlaubnis zur Ausbeutung.')],
            ('Erklären Sie den Zusammenhang zwischen Ihrem Konsum in einem Bereich und dem Klimawandel und begründen Sie mit Gen 2,15 eine Veränderung, die Sie umsetzen könnten.',
             'Zum Beispiel Kleidung: Herstellung und Transport verursachen Treibhausgase und hohen Wasserverbrauch, viele Stücke werden nur kurz getragen. Gen 2,15 beauftragt den Menschen, die Schöpfung zu bebauen und zu bewahren; das spricht für sparsamen Umgang. Veränderung: weniger kaufen, länger tragen, gebraucht kaufen, reparieren. Bewertet werden ein zutreffender Zusammenhang, ein passender Bibelbezug und eine umsetzbare Veränderung.'),
            [gk(7, 'gefoerdert', 'Die Lernenden motivieren sich und andere zu einem gemeinsamen Vorhaben.'),
             gk(3, 'ueberpruefbar', 'Die Lernenden verbinden globale Folgen mit dem Handeln vor Ort. Überprüfbar über Konsumcheck und Aufgabe.')])])

modul('12.2', 'Partnerschaft und Familie', 28,
      [bz('indirekt', 'Partnerschaft als gemeinsame Aufgabe', 'Inhalte sind „Bedingungen gelingender Partnerschaft, z. B. Respekt, Treue, verantwortliche Sexualität, Verständnis von Partnerschaft als gemeinsame Aufgabe“ und Grundzüge des evangelischen Eheverständnisses, unter anderem „beide Partner als Gebende und Nehmende“. Die Schülerinnen und Schüler unterscheiden Formen des Zusammenlebens und überprüfen ihre gesellschaftlichen Bewertungen auf Vorurteile. Hier lässt sich die gerechte Aufteilung von Erwerbsarbeit und Sorgearbeit anschließen.', fs(28, f'{KE} und {IN}'), [5])],
      [idee('Aufteilung von Erwerbsarbeit und Sorgearbeit in der Partnerschaft',
            'Die Klasse untersucht, wie Paare Erwerbsarbeit, Haushalt und Sorge für Kinder oder Angehörige aufteilen, und vergleicht Wunsch und Wirklichkeit. Mit dem evangelischen Verständnis der Partnerschaft als gemeinsamer Aufgabe, in der beide geben und nehmen, prüfen die Lernenden Rollenerwartungen auf Vorurteile und entwickeln eigene Vorstellungen einer gerechten Aufteilung.',
            '2 UE', ['11.1'], [5], ['Partnerschaft als gemeinsame Aufgabe'],
            'Wie möchten die Lernenden Beruf, Haushalt und Sorge für andere in einer künftigen Partnerschaft aufteilen?',
            ['Die Lernenden beschreiben Formen der Aufteilung von Erwerbsarbeit und Sorgearbeit.',
             'Die Lernenden erläutern das Verständnis von Partnerschaft als gemeinsamer Aufgabe, in der beide geben und nehmen.',
             'Die Lernenden prüfen Rollenerwartungen auf Vorurteile und formulieren eigene Vorstellungen.'],
            ['Ich kann erklären, was Sorgearbeit ist.',
             'Ich kann erklären, was „beide Partner als Gebende und Nehmende“ für den Alltag bedeutet.',
             'Ich kann eine Rollenerwartung nennen, die auf einem Vorurteil beruht.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft nennt Aufgaben eines Haushalts (Einkaufen, Kinder zum Arzt bringen, Steuererklärung, Reparaturen, Pflege der Großmutter, Wäsche). Die Lernenden ordnen spontan zu, wer das in vielen Familien übernimmt. Die Klasse betrachtet das Ergebnis.'),
             ph('Wunsch und Wirklichkeit', 25, 'Gruppenarbeit', 'Die Gruppen vergleichen vorbereitete Daten zur Zeitverwendung von Frauen und Männern für Erwerbsarbeit und Sorgearbeit (Beispielwerte, aktuell prüfen) mit Umfragen zu Wünschen junger Menschen. Sie halten Unterschiede fest und fragen nach Ursachen, etwa Lohnunterschiede, Teilzeit, Rollenbilder, Kinderbetreuung.'),
             ph('Eheverständnis', 20, 'Partnerarbeit', 'Die Paare erarbeiten aus dem Lehrplan genannte Grundzüge des evangelischen Verständnisses von Partnerschaft und Ehe (auf Dauer angelegt, Gabe Gottes, beide geben und nehmen, Bereitschaft zur Vergebung) und lesen Gal 6,2 („Einer trage des andern Last“). Sie übertragen: Was bedeutet das für die Aufteilung der Arbeit?'),
             ph('Vorurteile', 20, 'Plenum', 'Die Klasse prüft Aussagen auf Vorurteile, etwa „Männer können sich nicht um Säuglinge kümmern“, „Wer Teilzeit arbeitet, ist nicht ehrgeizig“, „Eine Familie besteht immer aus Vater, Mutter, Kind“. Unterschiedliche Lebensformen werden respektvoll besprochen. Persönliche Familiensituationen werden nicht abgefragt.'),
             ph('Sicherung', 15, 'Einzelarbeit', 'Jede Person entwirft für sich einen Wochenplan einer möglichen künftigen Partnerschaft mit Erwerbsarbeit, Haushalt und Freizeit. Der Plan bleibt privat.')],
            ('Wunsch und Wirklichkeit', 'Hat jede Gruppe mindestens eine strukturelle Ursache benannt und nicht nur persönliche Vorlieben?', 'Wenn nicht, nach Lohn, Arbeitszeitmodellen und Kinderbetreuung fragen.'),
            'Vergleich von Wunsch und Wirklichkeit bei der Aufteilung, Übertragung des evangelischen Partnerschaftsverständnisses und geprüfte Rollenerwartungen.',
            None,
            (['Bibel'],
             ['Daten zur Zeitverwendung und Umfragen zu Wünschen junger Menschen (aktuell prüfen)', 'Aussagekarten zu Rollenerwartungen']),
            [fv('Die Aufteilung ist Privatsache und hat mit Gerechtigkeit nichts zu tun.', 'Die Aufteilung wirkt sich auf Einkommen, Rente und berufliche Chancen aus. Sie hängt auch von Rahmenbedingungen wie Arbeitszeitmodellen und Kinderbetreuung ab und ist deshalb auch eine Frage der Gleichberechtigung.'),
             fv('Die Bibel schreibt eine feste Rollenverteilung vor.', 'Biblische Texte sind in ihrer Zeit entstanden und spiegeln deren Rollenbilder. Das evangelische Verständnis betont, dass beide Partner geben und nehmen und die Partnerschaft gemeinsam gestalten.')],
            ('Erklären Sie, was „beide Partner als Gebende und Nehmende“ für die Aufteilung von Erwerbsarbeit und Sorgearbeit bedeuten kann, und nennen Sie eine Rahmenbedingung, die eine gerechte Aufteilung erleichtert.',
             'Beide Partner bringen Zeit, Einkommen und Fürsorge ein und nehmen Unterstützung an; Aufgaben werden nach Absprache und nicht nach festem Rollenbild verteilt, zum Beispiel beide in vollzeitnaher Teilzeit, Elternzeit für beide. Rahmenbedingungen: flexible Arbeitszeiten, verlässliche Kinderbetreuung, gleicher Lohn für gleiche Arbeit. Bewertet werden eine zutreffende Übertragung und eine passende Rahmenbedingung.'),
            [gk(9, 'gefoerdert', 'Die Lernenden reflektieren eigene Leitbilder von Partnerschaft.'),
             gk(12, 'ueberpruefbar', 'Die Lernenden nutzen Gleichberechtigung als Maßstab. Überprüfbar über die Aufgabe.')])])

modul('12.3', 'Sichtweisen auf die Welt', 29,
      [bz('indirekt', 'Respektvolle Begegnung mit Religionen und Weltanschauungen', 'Die Schülerinnen und Schüler erläutern die Weltdeutung ausgewählter Weltreligionen, zeigen deren Auswirkung auf Alltag, Lebenspraxis und Lebensziele auf und „begegnen anderen Religionen und Weltanschauungen respektvoll und angemessen“. Hier lässt sich das friedliche Zusammenleben in einer religiös vielfältigen Arbeitswelt anschließen.', fs(29, KE), [16])],
      [idee('Religiöse Vielfalt im Arbeitsalltag',
            'Die Klasse untersucht, wie sich religiöse Praxis im Arbeitsalltag zeigt (Fastenzeiten, Gebetszeiten, Feiertage, Speisevorschriften, Kleidung) und welche Weltdeutung dahintersteht. Die Lernenden entwickeln für einen Betrieb Regeln, die Religionsfreiheit, betriebliche Abläufe und gegenseitigen Respekt verbinden.',
            '2 UE', [], [16], ['Respektvolle Begegnung mit Religionen und Weltanschauungen'],
            'Wie gestalten die Lernenden die Zusammenarbeit in einem Betrieb, in dem Menschen verschiedener Religionen und Weltanschauungen arbeiten?',
            ['Die Lernenden beschreiben Formen religiöser Praxis aus mindestens zwei Weltreligionen und deren Bedeutung für Gläubige.',
             'Die Lernenden erklären, wie Religionsfreiheit im Grundgesetz geschützt ist.',
             'Die Lernenden entwickeln Regeln für einen respektvollen Umgang mit religiöser Vielfalt im Betrieb.'],
            ['Ich kann zwei religiöse Feste oder Fastenzeiten und ihre Bedeutung beschreiben.',
             'Ich kann erklären, was Art. 4 GG schützt.',
             'Ich kann eine Regel für den Betrieb vorschlagen, die verschiedene Interessen berücksichtigt.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt einen Kalender mit Festen verschiedener Religionen im laufenden Jahr (zum Beispiel Ostern, Pessach, Ramadan und Fest des Fastenbrechens, Diwali). Die Lernenden markieren, welche Feste sie kennen.'),
             ph('Religiöse Praxis', 25, 'Gruppenarbeit', 'Die Gruppen erarbeiten je eine Religion (Judentum, Christentum, Islam, Hinduismus, Buddhismus) mit Material: Welche Praxis zeigt sich im Alltag (Gebet, Fasten, Feiertage, Speisevorschriften, Kleidung)? Welche Deutung von Gott, Mensch und Welt steht dahinter? Mitschülerinnen und Mitschüler können freiwillig aus eigener Praxis berichten, niemand wird dazu aufgefordert.'),
             ph('Rechtslage', 15, 'Plenum', 'Die Klasse liest Art. 4 Abs. 1 und 2 GG und klärt: Religionsfreiheit gilt für alle, auch für Menschen ohne Religion, und findet Grenzen an Rechten anderer. Die Lehrkraft nennt das Verbot der Benachteiligung wegen der Religion nach dem Allgemeinen Gleichbehandlungsgesetz. Rechtslage aktuell prüfen.'),
             ph('Betriebsregeln', 30, 'Gruppenarbeit', 'Die Gruppen erhalten Fälle: Ein Auszubildender fastet im Ramadan während der Montage in der Sommerhitze; eine Beschäftigte möchte an Jom Kippur frei nehmen; beim Betriebsfest gibt es nur Schweinefleisch; eine Kollegin macht sich über eine Halskette mit Kreuz lustig. Sie entwickeln Regeln, die Religionsfreiheit, Arbeitssicherheit und betriebliche Abläufe verbinden.'),
             ph('Sicherung', 10, 'Plenum', 'Die Klasse fasst die Regeln zu einem kurzen Leitfaden für respektvolle Zusammenarbeit zusammen.')],
            ('Betriebsregeln', 'Berücksichtigt jede Regel die Interessen beider Seiten und die Arbeitssicherheit?', 'Wenn nicht, die Gruppe bitten, den Fall aus Sicht der jeweils anderen Seite zu schildern.'),
            'Übersicht über religiöse Praxis im Alltag, Grundzüge der Religionsfreiheit und Leitfaden für respektvolle Zusammenarbeit im Betrieb.',
            ('Ausbildungsbetrieb oder Schule', 'Wer möchte, stellt den Leitfaden der Jugend- und Auszubildendenvertretung oder der Schülermitverantwortung vor.'),
            (['Grundgesetz'],
             ['Kalender mit religiösen Festen des laufenden Jahres', 'Material zu fünf Weltreligionen', 'Fallkarten zu religiöser Vielfalt im Betrieb']),
            [fv('Religion ist Privatsache und hat im Betrieb nichts zu suchen.', 'Glaube zeigt sich auch im Alltag, etwa beim Fasten oder an Feiertagen. Das Grundgesetz schützt die ungestörte Religionsausübung. Betriebe und Beschäftigte suchen gemeinsam Lösungen, wenn Arbeit und religiöse Praxis zusammentreffen.'),
             fv('Wer Rücksicht auf eine Religion nimmt, benachteiligt alle anderen.', 'Rücksicht bedeutet nicht Vorrang. Gute Regeln gelten für alle, zum Beispiel ein fairer Tausch von Urlaubstagen oder ein Speiseangebot, das verschiedene Bedürfnisse berücksichtigt.')],
            ('Ein Auszubildender fastet im Ramadan und arbeitet auf einer Baustelle bei großer Hitze. Schlagen Sie eine Regelung vor und begründen Sie sie mit der Religionsfreiheit und dem Arbeitsschutz.',
             'Art. 4 GG schützt die Religionsausübung, das Fasten ist für viele Muslime eine wichtige Pflicht. Der Arbeitsschutz verlangt, Gefährdungen durch Hitze und Erschöpfung zu vermeiden. Regelung zum Beispiel: Gespräch mit dem Ausbilder, Arbeiten mit hoher Belastung in die kühleren Morgenstunden legen, Pausen anpassen, bei gesundheitlicher Gefahr Arbeit unterbrechen. Bewertet werden die Berücksichtigung beider Gesichtspunkte und eine umsetzbare Regelung.'),
            [gk(1, 'gefoerdert', 'Die Lernenden integrieren die Perspektiven verschiedener Religionen.'),
             gk(8, 'ueberpruefbar', 'Die Lernenden wägen Religionsfreiheit, Arbeitsschutz und betriebliche Abläufe gegeneinander ab. Überprüfbar über Leitfaden und Aufgabe.')])])

modul('12.4', 'Frieden und Gerechtigkeit', 30,
      [bz('direkt', 'Formen von Gewalt und Hilfsangebote', 'Die Schülerinnen und Schüler beschreiben die Vielschichtigkeit von Gewalterfahrungen, erarbeiten Lösungsmöglichkeiten und bewerten diese. Inhalte sind „Formen von Gewalt, z. B. strukturelle, individuelle, seelische, körperliche, sexualisierte Gewalt“ und „Lösungsmöglichkeiten und Hilfsangebote zum Umgang mit Gewalt“.', fs(30, f'{KE} und {IN}'), [5, 16]),
       bz('direkt', 'Initiativen für Frieden und Menschenrechte', 'Die Schülerinnen und Schüler setzen sich mit Initiativen für ein friedliches Zusammenleben auseinander und bewerten deren Einflussmöglichkeiten. Genannt werden unter anderem die Vereinten Nationen mit der Allgemeinen Erklärung der Menschenrechte, Brot für die Welt, Projekt Weltethos, Aktion Sühnezeichen, amnesty international und der Friedensnobelpreis, dazu biblische Friedensvisionen (Mt 5, Mi 4,3, Jes 65,17 bis 25). Verweis auf SK 12.3 Internationale Beziehungen.', fs(30, f'{KE} und {IN}'), [16, 17])],
      [idee('Formen von Gewalt erkennen und Hilfsangebote nutzen',
            'Die Klasse unterscheidet individuelle, seelische, körperliche, sexualisierte und strukturelle Gewalt an Fallbeispielen aus Alltag und Arbeitswelt. Die Lernenden recherchieren Hilfsangebote am Schulort und bundesweit und bewerten, welche Lösungsmöglichkeiten in welcher Situation helfen. Die Bergpredigt (Mt 5,38 bis 48) dient als Impuls, Gewalt zu unterbrechen.',
            '2 UE', ['11.2'], [5, 16], ['Formen von Gewalt und Hilfsangebote'],
            'Wie können die Lernenden Gewalt in ihrem Umfeld erkennen, unterbrechen und Betroffene an die richtige Stelle verweisen?',
            ['Die Lernenden unterscheiden Formen von Gewalt einschließlich struktureller Gewalt.',
             'Die Lernenden beschreiben Hilfsangebote und Anlaufstellen.',
             'Die Lernenden bewerten Lösungsmöglichkeiten für verschiedene Gewaltsituationen.'],
            ['Ich kann fünf Formen von Gewalt an je einem Beispiel erklären.',
             'Ich kann zwei Hilfsangebote nennen und sagen, für wen sie da sind.',
             'Ich kann für eine Situation eine passende Lösungsmöglichkeit begründen.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft schreibt „Gewalt“ in die Mitte der Tafel. Die Klasse sammelt Begriffe. Die Lehrkraft weist darauf hin, dass niemand eigene Erfahrungen nennen muss, und nennt eine Ansprechperson an der Schule.'),
             ph('Formen von Gewalt', 25, 'Gruppenarbeit', 'Die Gruppen ordnen Fallbeispiele den Formen zu: Beleidigung in der Chatgruppe, Schlag auf dem Pausenhof, Kontrolle des Handys durch den Partner, anzügliche Bemerkungen eines Kollegen, ungleicher Lohn für gleiche Arbeit, fehlender barrierefreier Zugang zur Berufsschule. Die Lehrkraft erläutert strukturelle Gewalt als Benachteiligung durch Regeln und Verhältnisse.'),
             ph('Hilfsangebote', 20, 'Partnerarbeit', 'Die Paare recherchieren je ein Hilfsangebot (zum Beispiel Nummer gegen Kummer, Hilfetelefon Gewalt gegen Frauen, Hilfetelefon Gewalt an Männern, Opferhilfe, Beratungsstellen am Schulort; Kontaktdaten aktuell prüfen) und notieren Zielgruppe, Erreichbarkeit und Kosten. Sie ergänzen eine gemeinsame Übersicht.'),
             ph('Bibelimpuls und Bewertung', 25, 'Plenum', 'Die Klasse liest Mt 5,38 bis 48 und fragt, wie Feindesliebe und der Verzicht auf Vergeltung Gewalt unterbrechen können, ohne Unrecht hinzunehmen. Danach bewertet sie für drei Fälle, welche Lösung hilft: ansprechen, Hilfe holen, melden, schützen, Strukturen ändern.'),
             ph('Sicherung', 10, 'Einzelarbeit', 'Jede Person speichert oder notiert sich zwei Hilfsangebote aus der Übersicht.')],
            ('Formen von Gewalt', 'Hat jede Gruppe mindestens ein Beispiel für strukturelle Gewalt richtig zugeordnet?', 'Wenn nicht, die Frage stellen: Wer hat hier die Gewalt ausgeübt, eine Person oder eine Regel?'),
            'Zuordnung von Gewaltformen, Übersicht über Hilfsangebote und bewertete Lösungsmöglichkeiten.',
            None,
            (['Bibel'],
             ['Fallkarten zu Formen von Gewalt', 'Übersicht der Hilfsangebote am Schulort und bundesweit (Kontaktdaten aktuell prüfen)']),
            [fv('Gewalt ist nur, wenn jemand geschlagen wird.', 'Gewalt kann auch seelisch, sexualisiert oder strukturell sein, etwa durch Demütigung, Kontrolle oder Benachteiligung durch Regeln. Auch digitale Formen gehören dazu.'),
             fv('Wer Hilfe holt, verrät andere.', 'Hilfe holen schützt Betroffene und kann weitere Gewalt verhindern. Viele Beratungsstellen arbeiten vertraulich und auf Wunsch anonym.')],
            ('Ordnen Sie dem Fall einer Auszubildenden, die regelmäßig anzügliche Bemerkungen eines Kollegen erhält, eine Form von Gewalt zu und beschreiben Sie zwei Lösungsmöglichkeiten.',
             'Sexualisierte Gewalt in Form verbaler Belästigung. Lösungsmöglichkeiten: Verhalten klar zurückweisen und dokumentieren, Ausbilderin oder Ausbilder, Betriebsrat oder Jugend- und Auszubildendenvertretung informieren, Beschwerdestelle nach dem Allgemeinen Gleichbehandlungsgesetz nutzen, externe Beratung in Anspruch nehmen. Bewertet werden die zutreffende Zuordnung und zwei passende Lösungen.'),
            [gk(4, 'ueberpruefbar', 'Die Lernenden erkennen Gefahren und kennen Wege, sie abzuwenden. Überprüfbar über Übersicht und Aufgabe.'),
             gk(11, 'gefoerdert', 'Die Lernenden zeigen Solidarität mit Betroffenen.')]),
       idee('Initiativen für Frieden und Menschenrechte bewerten',
            'Die Klasse untersucht Initiativen, die der Lehrplan nennt (Vereinte Nationen mit der Allgemeinen Erklärung der Menschenrechte, Brot für die Welt, Aktion Sühnezeichen, amnesty international, Friedensnobelpreis), und setzt sie zu biblischen Friedensvisionen in Beziehung. Die Lernenden bewerten Einflussmöglichkeiten und prüfen, wo sie selbst mitwirken können.',
            '2 UE', ['12.3'], [16, 17], ['Initiativen für Frieden und Menschenrechte'],
            'Welche Initiative für Frieden und Menschenrechte halten die Lernenden für wirksam, und wo wirken sie selbst mit?',
            ['Die Lernenden geben biblische Friedensvisionen (Mi 4,3; Jes 65,17 bis 25) wieder.',
             'Die Lernenden beschreiben Ziele und Arbeitsweise einer Initiative für Frieden und Menschenrechte.',
             'Die Lernenden bewerten Einflussmöglichkeiten der Initiative mit Kriterien.'],
            ['Ich kann sagen, was „Schwerter zu Pflugscharen“ bedeutet.',
             'Ich kann Ziel und Arbeitsweise einer Initiative beschreiben.',
             'Ich kann die Wirksamkeit einer Initiative mit zwei Kriterien bewerten.'],
            [ph('Einstieg', 10, 'Plenum', 'Die Lehrkraft zeigt das Bild der Skulptur „Schwerter zu Pflugscharen“ vor dem Gebäude der Vereinten Nationen in New York und das Symbol der Friedensbewegung in der DDR. Die Klasse liest Mi 4,3 und fragt, was die Vision verspricht.'),
             ph('Friedensvisionen', 15, 'Partnerarbeit', 'Die Paare lesen Jes 65,17 bis 25 und Mt 5,9 und notieren, welche Kennzeichen von Frieden genannt werden (keine Gewalt, gesichertes Leben, Arbeit, die den Menschen nützt, Gerechtigkeit).'),
             ph('Initiativen', 30, 'Gruppenarbeit', 'Die Gruppen erarbeiten je eine Initiative mit deren Internetauftritt oder vorbereitetem Material: Ziel, Arbeitsweise, Beispiel einer Aktion, Finanzierung, Möglichkeiten der Mitwirkung. Sie ordnen die Initiative einem Kennzeichen der Friedensvisionen zu.'),
             ph('Bewertung', 25, 'Plenum', 'Die Gruppen stellen vor. Die Klasse bewertet die Einflussmöglichkeiten mit Kriterien: Reichweite, Dauerhaftigkeit, Unabhängigkeit, Beteiligung Betroffener, Möglichkeit für Einzelne mitzuwirken. Unterschiedliche Bewertungen bleiben stehen.'),
             ph('Sicherung', 10, 'Einzelarbeit', 'Jede Person notiert eine Form der Mitwirkung, die für sie in Frage kommt, zum Beispiel Petition, Spende, Freiwilligendienst, Teilnahme an einer Aktion.')],
            ('Initiativen', 'Hat jede Gruppe eine konkrete Aktion ihrer Initiative beschrieben?', 'Wenn nicht, auf der Internetseite nach dem Bereich Mitmachen oder Aktuelles suchen.'),
            'Kennzeichen biblischer Friedensvisionen, Steckbriefe der Initiativen und bewertete Einflussmöglichkeiten.',
            ('Initiative für Frieden und Menschenrechte', 'Wer möchte, beteiligt sich an einer Aktion einer Initiative, etwa an einem Briefmarathon von amnesty international oder einem Freiwilligendienst der Aktion Sühnezeichen, oder lädt eine Vertreterin oder einen Vertreter in die Klasse ein. Die Teilnahme ist freiwillig.'),
            (['Bibel', 'Internetzugang'],
             ['Bilder zu „Schwerter zu Pflugscharen“', 'Material zu den Initiativen (aktuell prüfen)', 'Kriterienraster zur Bewertung']),
            [fv('Frieden ist nur die Abwesenheit von Krieg.', 'Die biblischen Visionen beschreiben Frieden als gutes Leben für alle, mit Gerechtigkeit und gesichertem Auskommen. Dazu gehören auch Menschenrechte und gerechte Verhältnisse.'),
             fv('Initiativen von Einzelnen haben gegen Staaten keine Wirkung.', 'Initiativen wie amnesty international haben zur Freilassung von Gefangenen und zu neuen Regeln beigetragen. Ihre Wirkung beruht oft auf der Beteiligung vieler.')],
            ('Beschreiben Sie Ziel und Arbeitsweise einer Initiative aus dem Unterricht, bewerten Sie ihre Einflussmöglichkeiten mit zwei Kriterien und stellen Sie einen Bezug zu einer biblischen Friedensvision her.',
             'Zum Beispiel Brot für die Welt: Entwicklungswerk der evangelischen Kirchen, unterstützt Partnerorganisationen gegen Hunger, Armut und für Menschenrechte. Reichweite: Projekte in vielen Ländern; Beteiligung Betroffener: Arbeit mit lokalen Partnern. Bezug: Jes 65,21 bis 22, Menschen sollen die Früchte ihrer Arbeit selbst genießen. Bewertet werden eine zutreffende Beschreibung, zwei angewendete Kriterien und ein passender Bibelbezug.'),
            [gk(6, 'gefoerdert', 'Die Lernenden prüfen Möglichkeiten, sich an Initiativen zu beteiligen.'),
             gk(2, 'ueberpruefbar', 'Die Lernenden beurteilen die Wirksamkeit von Initiativen. Überprüfbar über die Bewertung.')])])

modul('12.5', 'Orientierung im Leben', 31, hinweis=OHNE)

UEBERGREIFEND = [
    bz('explizit', 'Erhaltung der natürlichen Lebensgrundlagen als Kernfrage', 'Der allgemeinbildende Unterricht soll auf Kernfragen der Zeit eingehen, unter anderem „Arbeit und Arbeitslosigkeit“, „friedliches Zusammenleben von Menschen, Völkern und Kulturen“, „Erhaltung der natürlichen Lebensgrundlagen“ und „Gewährleistung der Menschenrechte“.', fs(5, 'Bildungs- und Erziehungsauftrag'), [8, 13, 16]),
    bz('direkt', 'Umweltbedrohungen und Unfallgefahren', 'Die Berufsschule soll „auf die mit Berufsausübung und privater Lebensführung verbundenen Umweltbedrohungen und Unfallgefahren hinweisen und Möglichkeiten zu ihrer Vermeidung bzw. Verminderung aufzeigen“.', fs(5, 'Bildungs- und Erziehungsauftrag'), [3, 12], zitat=True),
    bz('direkt', 'Konsumverhalten vor dem Hintergrund christlicher Grundaussagen', 'Als grundlegende Kompetenz der Jahrgangsstufe 12/13 nennt der Lehrplan: Die Schülerinnen und Schüler „benennen globale Zusammenhänge im Bereich von Arbeit und Wirtschaft und prüfen eigenes Konsumverhalten vor dem Hintergrund christlicher Grundaussagen zu Arbeit und Wirtschaft“.', fs(15, 'Grundlegende Kompetenzen der Jahrgangsstufe 12/13'), [12], zitat=True),
    bz('direkt', 'Gerechtigkeit und Frieden als weltweite Herausforderung', 'Als grundlegende Kompetenz der Jahrgangsstufe 12/13 nennt der Lehrplan: Die Schülerinnen und Schüler „begreifen Gerechtigkeit und Frieden als persönliche und weltweite Herausforderung und diskutieren Möglichkeiten einer eigenen Beteiligung an diesem Prozess“.', fs(15, 'Grundlegende Kompetenzen der Jahrgangsstufe 12/13'), [16], zitat=True),
]

FACH = {
    'id': 'evangelische-religionslehre',
    'name': 'Evangelische Religionslehre',
    'art': 'Allgemeinbildendes Fach',
    'modularten': {'P': 'Lernbereich'},
    'bereich_bezeichnung': 'Teil des Plans',
    'einleitung': 'Evangelische Religionslehre ist an der Berufsschule ordentliches Lehrfach (Art. 7 Abs. 3 GG, Art. 136 Abs. 2 BV). Der Lehrplan gliedert sich in fünf Themenstränge (Mensch im Beruf, Leben in Beziehung, die Frage nach Gott, die Frage nach dem Menschen, die Frage nach dem Sinn) mit je einem Lernbereich in den Jahrgangsstufen 10, 11 und 12/13. Bezüge zur nachhaltigen Entwicklung liegen vor allem in der sozialen Dimension: Gerechtigkeit im Arbeitsleben, Diakonie, Sucht, Sonntagsruhe, Konfliktlösung, Schutz des Lebens, Partnerschaft, religiöse Vielfalt, Gewalt und Frieden. In der Jahrgangsstufe 12/13 nennt der Lehrplan ausdrücklich Klimawandel, Umgang mit Ressourcen, fairen Handel und die Bewahrung der Schöpfung.',
    'planhinweise': [
        'Fünf Themenstränge ziehen sich durch alle Jahrgangsstufen, je Jahrgangsstufe ein Lernbereich je Strang (S. 13 und 16).',
        'Zeitrichtwerte nennt der Plan nicht, die Reihenfolge innerhalb einer Jahrgangsstufe ist nicht verbindlich (S. 8).',
        'Der Plan ist für dreieinhalbjährige Ausbildungsgänge angelegt. Bei kürzerer Ausbildung wählt die Lehrkraft Lernbereiche und Schwerpunkte (S. 13).',
        'Verweise auf Katholische Religionslehre (K), Sozialkunde (SK, heute Politik und Gesellschaft) und Deutsch (D) zeigen Möglichkeiten der Zusammenarbeit (S. 13).',
        'Der Lehrplan wurde vom Landeskirchenrat der Evangelisch-Lutherischen Kirche in Bayern genehmigt und gilt seit dem Schuljahr 2014/2015.',
    ],
    'quellen': [{'kuerzel': 'LP ER', 'titel': 'Lehrplan für die Berufsschule und Berufsfachschule, Evangelische Religionslehre, Jahrgangsstufen 10 bis 12/13', 'stand': 'Oktober 2013', 'herausgeber': 'Staatsinstitut für Schulqualität und Bildungsforschung, München', 'url': 'https://www.isb.bayern.de/fileadmin/user_upload/Berufliche_Schulen/Berufsschule/Fachlehrplan/bs_lp_evangelische_religionslehre.pdf'}],
    'uebergreifend': UEBERGREIFEND,
    'jahrgangsstufen': [{'id': '10', 'name': 'Jahrgangsstufe 10'}, {'id': '11', 'name': 'Jahrgangsstufe 11'}, {'id': '12/13', 'name': 'Jahrgangsstufe 12/13'}],
    'module': MODULE,
}

with open('data/faecher/evangelische-religionslehre.json', 'w', encoding='utf8') as h:
    json.dump(FACH, h, ensure_ascii=False, indent=2)
    h.write('\n')
print('geschrieben,', len(MODULE), 'Module,', sum(len(m['bezuege']) for m in MODULE), 'Bezüge,', sum(len(m['ideen']) for m in MODULE), 'Ideen')
