#!/usr/bin/env python3
"""Erzeugt data/berufe/mechatroniker.json.

Quelle: quellen/mechatroniker_lpr-bayern-2018.txt (LPR Mechatroniker/Mechatronikerin, Oktober 2018,
Jgst. 10 bis 13). Die LPR hat die ältere Form mit Zielformulierung und Inhalten, ohne fpL-Anteile.
Die Lernfeldnummern stehen nur in der Übersicht (LPR S. 6 und 7), Seitenangaben sind die gedruckten Seitenzahlen.
Ideen, deren Inhalt zum Plan passt und deren Verweise auf frühere Lernfelder auch hier stimmen, werden mit
gleichem Titel aus anderen Berufen übernommen (`baut_auf` wird an die Nummerierung dieses Berufs angepasst).
Aufruf im Hauptordner: python3 tools/neu/mechatroniker.py
"""
import copy
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from hilfen import bz, ph, gk, fv, idee  # noqa: E402

QUELLEN = [json.load(open(p, encoding='utf8')) for p in
           ['data/berufsfelder/elektrotechnik-jgst10.json'] + sorted(glob.glob('data/berufe/*.json'))
           if not p.endswith('mechatroniker.json')]


def alt(titel, zu, baut_auf):
    """Ausgearbeitete Idee aus einem anderen Beruf übernehmen (gleicher Titel, gleiche PDF)."""
    for d in QUELLEN:
        for lf in d.get('lernfelder', []):
            for i in lf['ideen']:
                if i['titel'] == titel:
                    i = copy.deepcopy(i)
                    i['zu'] = zu
                    i['baut_auf'] = baut_auf
                    return i
    raise KeyError(titel)


# ---------------------------------------------------------------- neue Ideen

FLUESSE = idee(
    'Energie- und Stoffflüsse einer Sortieranlage darstellen und bewerten',
    'Die Klasse stellt für eine mechatronische Übungsanlage (zum Beispiel eine Sortier- oder Prüfstation) Signal-, Stoff- und Energiefluss in einem Blockschaltbild dar. Sie kennzeichnet, wo elektrische Energie, Druckluft und Material eingesetzt werden und wo Verluste oder Abfälle entstehen, und leitet daraus ökologische und ökonomische Fragen für die folgenden Lernfelder ab.',
    '3 UE', [], [9, 12], ['Ökologische und ökonomische Aspekte mechatronischer Systeme', 'Energiefluss in Blockschaltplänen'],
    'Wo verbraucht eine mechatronische Anlage Energie und Material, und an welchen Stellen kann die Klasse später ansetzen?',
    [
        'Die Lernenden stellen Signal-, Stoff- und Energiefluss einer Anlage in einem Blockschaltbild getrennt dar.',
        'Die Lernenden kennzeichnen Stellen, an denen Energieverluste, Ausschuss oder Abfälle entstehen.',
        'Die Lernenden formulieren ökologische und ökonomische Prüffragen zu der Anlage.',
    ],
    [
        'Ich kann die drei Flüsse einer Anlage in einem Blockschaltbild unterscheiden.',
        'Ich kann zwei Stellen nennen, an denen die Anlage Energie oder Material verliert.',
        'Ich kann eine ökologische und eine ökonomische Frage zu der Anlage begründen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Übungsanlage läuft vor der Klasse (alternativ ein Video). Frage: Was fließt in diese Anlage hinein, und was kommt heraus? Die Antworten werden ungeordnet an der Tafel gesammelt.'),
        ph('Erarbeitung', 45, 'Gruppenarbeit', 'Jede Gruppe erhält eine Teilfunktion (Zuführen, Prüfen, Sortieren, Ablegen) und zeichnet dafür ein Blockschaltbild mit drei Farben für Signal-, Stoff- und Energiefluss. Sie notiert, welche Energieform jeder Block benötigt (elektrische Energie, Druckluft) und was als Verlust (Wärme, Leckage, Leerlauf) oder Ausschuss anfällt.'),
        ph('Zusammenführung', 30, 'Plenum', 'Die Teilbilder werden zu einem Gesamtbild zusammengesetzt. Die Klasse markiert die drei Stellen, an denen sie die größten Verluste vermutet, und begründet die Auswahl.'),
        ph('Bewertung', 30, 'Partnerarbeit', 'Die Paare formulieren je eine ökologische und eine ökonomische Prüffrage (zum Beispiel: Wie viel Druckluft verbraucht die Anlage im Stillstand? Wie viel Ausschuss entsteht pro Schicht, und was kostet er?). Die Fragen werden gesammelt und den späteren Lernfeldern zugeordnet.'),
        ph('Sicherung', 15, 'Plenum', 'Das Gesamtbild mit markierten Verluststellen und die Fragensammlung werden im Klassenordner abgelegt. Hinweis: Die Druckluftfrage wird in LF 4 wieder aufgegriffen.'),
    ],
    ('Erarbeitung', 'Hat jede Gruppe den Energiefluss getrennt vom Signalfluss gezeichnet?', 'Werden Signal- und Energiefluss vermischt, an einem Ventil zeigen, dass das elektrische Signal nur schaltet, die Energie für die Bewegung aber aus der Druckluft kommt.'),
    'Blockschaltbild der Anlage mit getrenntem Signal-, Stoff- und Energiefluss, markierten Verluststellen und einer Fragensammlung für die folgenden Lernfelder.',
    None,
    (['Mechatronische Übungsanlage oder Video', 'Technische Unterlagen der Anlage'],
     ['Vorlage Blockschaltbild mit drei Farben', 'Karten für die Teilfunktionen']),
    [
        fv('Eine Anlage verbraucht nur Energie, wenn sie arbeitet.', 'Auch im Stillstand nehmen Steuerung, Antriebe in Bereitschaft und Druckluftnetz (Leckagen) Energie auf. Dieser Anteil fällt oft erst bei einer Messung auf.'),
        fv('Ökologie und Ökonomie sind bei einer Anlage Gegensätze.', 'Weniger Ausschuss und geringere Verluste senken in der Regel auch die Kosten. Zielkonflikte gibt es eher bei Investitionen, deren Nutzen erst über Jahre eintritt.'),
    ],
    ('Zeichnen Sie für eine einfache Hebebühne mit Elektromotor den Energiefluss vom Netzanschluss bis zur Last und benennen Sie zwei Stellen, an denen Verluste entstehen.',
     'Netz, Schutz- und Schaltgeräte, Motor, Getriebe, Spindel oder Seil, Last. Verluste zum Beispiel als Wärme im Motor und Reibung im Getriebe, dazu Bereitschaftsverluste der Steuerung. Gute Antworten trennen den Energiefluss vom Signalfluss.'),
    [gk(1, 'ueberpruefbar', 'Die Lernenden betrachten eine Anlage unter einem neuen Blickwinkel (Verluste und Abfälle). Überprüfbar über das Blockschaltbild.'),
     gk(2, 'gefoerdert', 'Die Prüffragen richten den Blick auf spätere Lernfelder.')],
)

BEREITSCHAFT = idee(
    'Bereitschaftszustand in einer Bewegungssteuerung programmieren',
    'Eine Übungssteuerung für einen Bewegungsablauf (zum Beispiel Zuführung mit Förderband und Pneumatikzylinder) erhält einen Bereitschaftszustand: Bleibt das Teil aus, schaltet die Steuerung Antrieb und Druckluftversorgung nach einer Wartezeit ab und startet sicher wieder. Die Klasse liest dazu Prozessdaten aus und vergleicht die Laufzeiten mit und ohne Bereitschaftszustand.',
    '4 UE', [1, 4], [7, 9], ['Programmierung von Bewegungsabläufen und Steuerungsfunktionen'],
    'Wie programmiert die Klasse eine Anlage so, dass sie ohne Werkstück keine Energie verschwendet und trotzdem sicher wieder anläuft?',
    [
        'Die Lernenden erweitern ein Steuerungsprogramm um einen Bereitschaftszustand mit Zeitfunktion.',
        'Die Lernenden stellen sicher, dass die Anlage nach dem Bereitschaftszustand nur kontrolliert wieder anläuft.',
        'Die Lernenden werten Laufzeiten aus Prozessdaten aus und schätzen die Einsparung ab.',
    ],
    [
        'Ich kann einen Bereitschaftszustand in einem Ablauf programmieren und testen.',
        'Ich kann erklären, warum ein Wiederanlauf eine Bedingung braucht.',
        'Ich kann aus Laufzeiten und Leistung eine Einsparung abschätzen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Die Übungsanlage läuft ohne Werkstücke weiter: Band dreht, Kompressor springt an. Frage: Was müsste die Steuerung tun, wenn zehn Minuten lang kein Teil kommt? Anforderungen werden gesammelt (Wartezeit, Abschalten, Anzeige, Wiederanlauf).'),
        ph('Planung', 30, 'Partnerarbeit', 'Die Paare ergänzen die Ablaufbeschreibung (Grafcet oder Ablaufdiagramm) um den Bereitschaftszustand mit Übergangsbedingungen. Sie legen fest, welche Aktoren abgeschaltet werden, welche Signale aktiv bleiben und unter welcher Bedingung die Anlage wieder anläuft.'),
        ph('Umsetzung', 60, 'Partnerarbeit', 'Die Paare programmieren den Bereitschaftszustand und testen ihn an der Anlage oder in der Simulation. Pflichtprüfungen: Abschaltung nach Wartezeit, kein selbsttätiger Anlauf, Anzeige des Zustands.'),
        ph('Auswertung', 45, 'Gruppenarbeit', 'Aus einem vorgegebenen Prozessdatensatz (Laufzeit und Leistungsaufnahme je Schicht) ermitteln die Gruppen den Anteil der Zeit ohne Werkstück und schätzen die eingesparte elektrische Energie pro Jahr ab. Beispielwerte, die die Lehrkraft prüft.'),
        ph('Sicherung', 30, 'Plenum', 'Zwei Paare stellen ihr Programm vor. Die Klasse hält eine Prüfliste für Bereitschaftszustände fest (Wartezeit, abgeschaltete Verbraucher, Wiederanlaufbedingung, Anzeige).'),
    ],
    ('Umsetzung', 'Läuft die Anlage nach dem Bereitschaftszustand nur nach einer Freigabe wieder an?', 'Läuft sie selbsttätig an, gemeinsam den Unterschied zwischen automatischem Weiterlauf und unerwartetem Anlauf klären und die Übergangsbedingung ergänzen.'),
    'Erweitertes Steuerungsprogramm mit Bereitschaftszustand, Prüfliste und Abschätzung der Einsparung.',
    ('Ausbildungsbetrieb (freiwillig)', 'Wer möchte, prüft an einer Anlage im Betrieb, ob es einen Bereitschaftszustand gibt, und bespricht das Ergebnis mit der Ausbilderin oder dem Ausbilder.'),
    (['Steuerung mit Programmiersoftware', 'Übungsanlage oder Simulation'],
     ['Ablaufbeschreibung der Anlage', 'Prozessdatensatz mit Laufzeiten (Beispielwerte)', 'Vorlage Prüfliste']),
    [
        fv('Abschalten und wieder Einschalten verbraucht mehr Energie als Durchlaufen lassen.', 'Bei elektrischen Antrieben und Druckluft ist der Anlaufbedarf meist klein gegenüber dem Leerlauf über längere Zeit. Die Wartezeit wird so gewählt, dass kurze Pausen überbrückt werden.'),
        fv('Ein Bereitschaftszustand ist nur eine Komfortfunktion.', 'Er betrifft auch die Sicherheit: Eine stehende Anlage darf nicht unerwartet anlaufen, deshalb braucht der Wiederanlauf eine klare Bedingung.'),
    ],
    ('Eine Zuführung läuft 16 Stunden am Tag, davon im Mittel 4 Stunden ohne Werkstück. Band und Druckluftversorgung nehmen zusammen 1,2 kW auf. Schätzen Sie die Einsparung pro Jahr (220 Arbeitstage) und nennen Sie zwei Bedingungen für den Wiederanlauf.',
     '4 h · 1,2 kW · 220 = 1056 kWh pro Jahr, abzüglich eines kleinen Anteils für die Wartezeit. Wiederanlauf zum Beispiel erst bei Teilemeldung und Freigabe durch Bedienperson, Schutzeinrichtungen geschlossen. Gute Antworten nennen die Werte als Abschätzung.'),
    [gk(2, 'ueberpruefbar', 'Die Lernenden planen eine Steuerungsfunktion vorausschauend und schätzen ihre Wirkung über ein Jahr ab. Überprüfbar über Programm und Aufgabe.'),
     gk(10, 'gefoerdert', 'Die Lernenden setzen eine eigene Lösung an der Anlage um.')],
)

DEMONTAGE = idee(
    'Demontageplan mit Trennung der Wertstoffe für eine Handhabungsstation',
    'Eine ausgediente Handhabungsstation wird demontiert. Die Klasse plant die Reihenfolge der Demontage so, dass Bauteile zur Weiterverwendung erhalten bleiben und die übrigen Teile nach Wertstoffen getrennt werden (Metalle, Kunststoffe, Elektronik, Betriebsstoffe). Sie legt für jede Fraktion den Entsorgungsweg fest.',
    '3 UE', [2], [12], ['Entsorgung und Recycling bei der Demontage'],
    'Wie plant die Klasse eine Demontage so, dass möglichst viele Teile weiterverwendet oder verwertet werden?',
    [
        'Die Lernenden erstellen aus betrieblichen Montageunterlagen eine Demontagereihenfolge.',
        'Die Lernenden ordnen die Bauteile den Wegen Weiterverwendung, stoffliche Verwertung und Entsorgung zu.',
        'Die Lernenden berücksichtigen Betriebsstoffe und Elektronikbauteile gesondert.',
    ],
    [
        'Ich kann eine Demontagereihenfolge begründen.',
        'Ich kann für fünf Bauteile den passenden Weg nennen.',
        'Ich kann erklären, warum Hydrauliköl und Leiterplatten getrennt behandelt werden.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Foto eines Containers mit gemischtem Schrott nach einer Anlagendemontage. Frage: Was ist in diesem Container verloren gegangen? Sammlung: wiederverwendbare Teile, sortenreine Metalle, Kosten der gemischten Entsorgung.'),
        ph('Erarbeitung', 50, 'Gruppenarbeit', 'Anhand der Stückliste und der Baugruppenzeichnung der Station legen die Gruppen die Demontagereihenfolge fest (Energie freischalten, Druckluft und Hydraulik entlasten, Betriebsstoffe ablassen, Baugruppen lösen). Jedes Bauteil wird einer Spalte zugeordnet: weiterverwenden, stofflich verwerten, als Elektroaltgerät oder gefährlicher Abfall entsorgen.'),
        ph('Abgleich', 30, 'Plenum', 'Die Gruppen vergleichen ihre Zuordnungen. Strittige Fälle (Verbundteile, Kabel, Zylinder mit Ölresten) werden geklärt. Die Lehrkraft ergänzt die Rahmenbedingungen im Betrieb (Sammelbehälter, Entsorgungsnachweise).'),
        ph('Sicherung', 40, 'Partnerarbeit', 'Die Paare übertragen das Ergebnis in einen Demontageplan mit Reihenfolge, Sicherheitsschritten und Entsorgungsweg je Bauteil und schätzen ab, welcher Anteil der Masse sortenrein verwertet werden kann.'),
    ],
    ('Erarbeitung', 'Wo stehen die Betriebsstoffe in der Reihenfolge?', 'Stehen sie am Ende, klären, dass Öle und Druckspeicher vor dem Lösen der Baugruppen entleert und entlastet werden müssen, sonst gefährden sie Beschäftigte und verunreinigen die Wertstoffe.'),
    'Demontageplan der Station mit Reihenfolge, Sicherheitsschritten und Entsorgungsweg je Bauteil.',
    ('Schule (Werkstattleitung)', 'Der Demontageplan wird der Werkstattleitung als Vorlage für die nächste Aussonderung einer Übungsanlage angeboten.'),
    (['Stückliste und Baugruppenzeichnung einer Station', 'Tabellenbuch'],
     ['Zuordnungstabelle mit drei Wegen', 'Informationen zu Entsorgungswegen im Betrieb (aktuelle Rechtslage zu Elektroaltgeräten und gefährlichen Abfällen prüfen)']),
    [
        fv('Schrott ist Schrott, beim Händler wird ohnehin alles sortiert.', 'Gemischter Schrott erzielt geringere Erlöse oder verursacht Kosten, und Verbundteile lassen sich später oft nicht mehr trennen. Sortenreine Trennung beim Ausbau ist meist einfacher.'),
        fv('Elektronikteile kommen zum Metallschrott.', 'Leiterplatten, Sensoren und Antriebsregler sind Elektroaltgeräte oder Teile davon und gehören in die getrennte Sammlung.'),
    ],
    ('Eine Pneumatikstation mit Steuerung, Ventilinsel, Aluminiumprofilen und Kunststoffabdeckungen wird abgebaut. Nennen Sie die ersten drei Schritte und ordnen Sie vier Bauteile einem Entsorgungsweg zu.',
     'Schritte: elektrisch freischalten, Druckluft absperren und entlüften, Steuerung und Leitungen abklemmen. Zuordnung: Ventilinsel weiterverwenden oder als Elektroaltgerät, Aluminiumprofile stofflich verwerten, Kunststoffabdeckungen sortenrein sammeln, Steuerung weiterverwenden oder als Elektroaltgerät. Gute Antworten prüfen zuerst die Weiterverwendung.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Aufwand der Trennung und Nutzen der Verwertung ab. Überprüfbar über den Demontageplan.'),
     gk(2, 'gefoerdert', 'Die Planung denkt das Ende der Nutzung einer Anlage mit.')],
)

HEBEZEUG = idee(
    'Montage mit Hebezeug sicher planen',
    'Für das Einsetzen einer schweren Baugruppe (zum Beispiel eines Getriebemotors) plant die Klasse den Einsatz eines Hebezeugs: Masse und Schwerpunkt ermitteln, Anschlagmittel auswählen, Gefahrenbereich absperren und Zuständigkeiten festlegen. Ergebnis ist ein kurzer Ablaufplan für das Team.',
    '2 UE', [6], [3, 8], ['Gesundheits- und Arbeitsschutz bei Montage und Demontage'],
    'Wie plant das Team eine Montage mit Hebezeug, damit niemand gefährdet wird?',
    [
        'Die Lernenden ermitteln Masse und Schwerpunkt einer Baugruppe aus den Unterlagen.',
        'Die Lernenden wählen Anschlagmittel nach Tragfähigkeit und Neigungswinkel aus.',
        'Die Lernenden legen Gefahrenbereich, Verständigung und Zuständigkeiten fest.',
    ],
    [
        'Ich kann die Tragfähigkeit eines Anschlagmittels aus der Tabelle bestimmen.',
        'Ich kann erklären, warum sich niemand unter einer schwebenden Last aufhält.',
        'Ich kann einen Ablaufplan für das Anheben vorstellen.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Foto einer Montage, bei der eine Person eine schwebende Last von Hand führt und darunter steht. Frage: Was ist hier gefährlich, und was hätte vorher geplant werden müssen?'),
        ph('Erarbeitung', 40, 'Gruppenarbeit', 'Mit Montageunterlagen und Tabellenbuch bestimmen die Gruppen Masse und Schwerpunkt der Baugruppe, wählen Anschlagmittel und Anschlagart (Tragfähigkeit, Neigungswinkel, Kantenschutz) und zeichnen den Gefahrenbereich in eine Skizze des Montageorts ein.'),
        ph('Ablaufplan', 25, 'Gruppenarbeit', 'Die Gruppen erstellen den Ablaufplan: Prüfung von Hebezeug und Anschlagmitteln, Absperrung, Einweisung, Handzeichen, Anheben, Absetzen. Sie legen fest, wer anschlägt, wer das Hebezeug bedient und wer die Verständigung übernimmt.'),
        ph('Sicherung', 15, 'Plenum', 'Zwei Gruppen stellen ihren Plan vor. Die Klasse ergänzt eine gemeinsame Prüfliste für Montagen mit Hebezeug.'),
    ],
    ('Erarbeitung', 'Mit welchem Neigungswinkel rechnet die Gruppe?', 'Wird die Tragfähigkeit ohne Neigungswinkel bestimmt, an der Tabelle zeigen, wie sie bei größerem Winkel sinkt.'),
    'Ablaufplan und Prüfliste für eine Montage mit Hebezeug.',
    None,
    (['Montageunterlagen einer Baugruppe', 'Tabellenbuch mit Tragfähigkeiten'],
     ['Skizze des Montageorts', 'Vorlage Ablaufplan (aktuelle DGUV-Vorschriften und Betriebsanweisungen für Hebezeuge prüfen)']),
    [
        fv('Bei einer kurzen Hebung genügt es, die Last von Hand zu führen.', 'Auch kurze Hebungen bergen das Risiko von Absturz oder Pendeln. Geführt wird mit Hilfsmitteln außerhalb des Gefahrenbereichs.'),
    ],
    ('Ein Getriebemotor mit 180 kg soll mit einem Zweistranggehänge bei 45° Neigungswinkel angehoben werden. Beschreiben Sie, wie Sie die Eignung des Gehänges prüfen, und nennen Sie zwei Maßnahmen für den Gefahrenbereich.',
     'Tragfähigkeit des Gehänges für 45° aus der Tabelle bzw. vom Kennzeichnungsanhänger ablesen und mit 180 kg vergleichen, Sichtprüfung auf Schäden. Gefahrenbereich absperren, niemand unter der Last, Verständigung über vereinbarte Zeichen. Gute Antworten nennen den Einfluss des Winkels.'),
    [gk(4, 'ueberpruefbar', 'Die Lernenden schätzen Gefahren vorausschauend ein. Überprüfbar über den Ablaufplan.'),
     gk(5, 'gefoerdert', 'Das Team plant die Montage gemeinsam und verteilt die Verantwortung.')],
)

FOLGEN = idee(
    'Folgen der Automatisierung für Arbeit, Umwelt und Wirtschaft abwägen',
    'Ein Betrieb plant, eine von Hand bestückte Prüfstation durch eine automatisierte Station zu ersetzen. Die Klasse stellt die Folgen in den drei Dimensionen ökonomisch, ökologisch und sozial gegenüber (Kosten, Qualität, Energie- und Materialbedarf, Arbeitsplätze, Belastungen, Qualifikation) und formuliert eine begründete Empfehlung mit Bedingungen.',
    '3 UE', [8, 9], [8, 9, 12], ['Einflüsse mechatronischer Systeme auf ökonomische, ökologische und soziale Bedingungen'],
    'Unter welchen Bedingungen würde die Klasse einem Betrieb die Automatisierung einer Station empfehlen?',
    [
        'Die Lernenden ordnen Folgen einer Automatisierung den drei Dimensionen der Nachhaltigkeit zu.',
        'Die Lernenden benennen Zielkonflikte zwischen den Dimensionen.',
        'Die Lernenden formulieren eine Empfehlung mit Bedingungen und begründen sie.',
    ],
    [
        'Ich kann je Dimension zwei Folgen nennen.',
        'Ich kann einen Zielkonflikt beschreiben.',
        'Ich kann eine Empfehlung mit Bedingungen begründen.',
    ],
    [
        ph('Einstieg', 15, 'Plenum', 'Fallbeschreibung: Prüfstation mit zwei Beschäftigten je Schicht, eintönige Tätigkeit, schwankende Fehlerquote. Angebot für eine automatisierte Station mit Kamera und Roboter. Erste Einschätzung per Handzeichen: dafür, dagegen, unentschieden.'),
        ph('Erarbeitung', 45, 'Gruppenarbeit', 'Drei Gruppen bearbeiten je eine Dimension mit Materialkarten (Investition und Betriebskosten, Ausschuss, Energiebedarf von Station und Kühlung, Herstellung und Lebensdauer der Komponenten, Wegfall und Veränderung von Tätigkeiten, Entlastung von monotoner Arbeit, Weiterbildung). Sie notieren Folgen und offene Fragen. Alle Zahlen sind Beispielwerte.'),
        ph('Austausch', 30, 'Gruppenpuzzle', 'Neue Gruppen mit je einem Mitglied aus jeder Dimension stellen die Ergebnisse zusammen und markieren Zielkonflikte (zum Beispiel weniger Ausschuss, aber mehr Energiebedarf; Entlastung, aber Wegfall von Tätigkeiten).'),
        ph('Empfehlung', 30, 'Gruppenarbeit', 'Jede Gruppe formuliert eine Empfehlung mit Bedingungen (zum Beispiel Weiterbildung der bisherigen Beschäftigten für Bedienung und Instandhaltung, Bereitschaftszustand, Rücknahme der Altanlage).'),
        ph('Sicherung', 15, 'Plenum', 'Die Empfehlungen werden verglichen. Erneute Abstimmung per Handzeichen und kurzes Gespräch darüber, was die Einschätzung verändert hat. Die Lehrkraft achtet darauf, dass unterschiedliche Positionen begründet stehen bleiben können.'),
    ],
    ('Austausch', 'Hat die Gruppe mindestens einen Zielkonflikt zwischen zwei Dimensionen benannt?', 'Fehlen Zielkonflikte, eine Folge herausgreifen und fragen, wie sie sich in den anderen beiden Dimensionen auswirkt.'),
    'Gegenüberstellung der Folgen in drei Dimensionen und eine begründete Empfehlung mit Bedingungen.',
    None,
    (['Fallbeschreibung', 'Tafel oder digitale Pinnwand'],
     ['Materialkarten zu den drei Dimensionen (Beispielwerte)', 'Vorlage Empfehlung']),
    [
        fv('Automatisierung vernichtet immer Arbeitsplätze.', 'Tätigkeiten verändern sich: Einfache Tätigkeiten fallen weg, Bedienung, Programmierung und Instandhaltung kommen hinzu. Wie sich das für die Beschäftigten auswirkt, hängt auch von Weiterbildung und betrieblichen Entscheidungen ab.'),
        fv('Eine automatisierte Anlage ist immer umweltfreundlicher.', 'Weniger Ausschuss spart Material, gleichzeitig benötigen Herstellung und Betrieb der Anlage Energie und Ressourcen. Die Bilanz hängt vom Einzelfall ab.'),
    ],
    ('Nennen Sie für die Automatisierung einer Verpackungsstation je eine ökonomische, ökologische und soziale Folge und formulieren Sie eine Bedingung, unter der Sie die Automatisierung empfehlen würden.',
     'Zum Beispiel ökonomisch geringere Stückkosten bei hoher Investition, ökologisch weniger Ausschuss bei zusätzlichem Energiebedarf, sozial Entlastung von schwerer oder eintöniger Arbeit bei Wegfall von Tätigkeiten. Bedingung zum Beispiel Weiterbildung der Beschäftigten. Gute Antworten benennen einen Zielkonflikt und bleiben in der Wertung begründet.'),
    [gk(8, 'ueberpruefbar', 'Die Lernenden wägen Zielkonflikte zwischen den drei Dimensionen ab. Überprüfbar über die Empfehlung.'),
     gk(9, 'gefoerdert', 'Die Lernenden reflektieren unterschiedliche Sichtweisen auf Automatisierung und die eigene Einschätzung.')],
)

EINWEISUNG = idee(
    'Einweisung des Bedienpersonals mit Hinweisen zum energiesparenden Betrieb',
    'Die Klasse plant die Einweisung des Bedienpersonals in eine mechatronische Anlage und ergänzt sie um einen Teil zum energiesparenden und materialschonenden Betrieb (Bereitschaftszustand, Abschalten der Druckluft bei Stillstand, Meldung von Leckagen und Ausschuss). Ergebnis ist eine einseitige Kurzanleitung für den Arbeitsplatz.',
    '2 UE', [7, 11], [4, 12], ['Übergabe an Kunden und Einweisung des Bedienpersonals'],
    'Was muss das Bedienpersonal wissen, damit die Anlage sicher und sparsam läuft, und wie bringt die Klasse das verständlich herüber?',
    [
        'Die Lernenden planen eine Einweisung mit Zielgruppe, Ablauf und Prüffragen.',
        'Die Lernenden ergänzen die Bedienungsanleitung um Hinweise zum energiesparenden Betrieb.',
        'Die Lernenden gestalten eine verständliche Kurzanleitung für den Arbeitsplatz.',
    ],
    [
        'Ich kann eine Einweisung in fünf Schritten planen.',
        'Ich kann drei Bedienhinweise zum sparsamen Betrieb begründen.',
        'Ich kann eine Kurzanleitung so gestalten, dass sie ohne Fachwissen verständlich ist.',
    ],
    [
        ph('Einstieg', 10, 'Plenum', 'Zwei Kurzanleitungen einer Anlage im Vergleich: eine mit zwölf Seiten Fließtext, eine mit einer Seite Bildern und Stichpunkten. Frage: Welche wird am Arbeitsplatz gelesen?'),
        ph('Erarbeitung', 35, 'Gruppenarbeit', 'Die Gruppen werten die Betriebsanleitung einer Übungsanlage (auch englischsprachige Abschnitte) aus und wählen aus: Sicherheitshinweise, Bedienschritte, Hinweise zum sparsamen Betrieb (Bereitschaftszustand aus LF 7, Druckluft bei Stillstand absperren, Leckagen und erhöhten Ausschuss melden). Sie planen den Ablauf der Einweisung mit zwei Prüffragen.'),
        ph('Erprobung', 30, 'Gruppenarbeit', 'Je eine Person aus einer anderen Gruppe übernimmt die Rolle einer Bedienperson ohne Fachwissen und wird eingewiesen. Sie meldet zurück, was unklar geblieben ist.'),
        ph('Sicherung', 15, 'Plenum', 'Die Gruppen überarbeiten ihre Kurzanleitung nach der Rückmeldung. Die besten Elemente werden zu einer gemeinsamen Vorlage zusammengeführt.'),
    ],
    ('Erprobung', 'Konnte die Bedienperson die Prüffragen beantworten?', 'Wenn nicht, gemeinsam klären, ob Fachbegriffe oder fehlende Bilder die Ursache waren, und die Anleitung entsprechend vereinfachen.'),
    'Einseitige Kurzanleitung für den Arbeitsplatz mit Sicherheitshinweisen, Bedienschritten und Hinweisen zum sparsamen Betrieb.',
    ('Schule oder Ausbildungsbetrieb', 'Die Kurzanleitung wird an einer Übungsanlage der Schule ausgehängt. Wer möchte, bietet sie im Betrieb für eine vergleichbare Anlage an.'),
    (['Betriebsanleitung einer Übungsanlage', 'Bildschirmfotos der Bedienoberfläche'],
     ['Zwei Beispielanleitungen für den Einstieg', 'Vorlage Kurzanleitung']),
    [
        fv('Eine Einweisung ist erledigt, wenn die Anleitung übergeben wurde.', 'Eine Einweisung ist erst wirksam, wenn die Bedienperson die wichtigen Schritte erklären und ausführen kann. Prüffragen machen das sichtbar.'),
    ],
    ('Formulieren Sie drei Bedienhinweise für eine Pneumatikanlage, die Energie und Material sparen, und begründen Sie einen davon.',
     'Zum Beispiel Druckluft bei längerem Stillstand absperren, Leckagegeräusche sofort melden, Bereitschaftszustand nicht überbrücken, Ausschuss dokumentieren. Begründung zum Beispiel: Leckagen verbrauchen auch im Stillstand Druckluft, deren Erzeugung viel elektrische Energie benötigt. Gute Antworten sind kurz und für Bedienpersonal verständlich.'),
    [gk(7, 'gefoerdert', 'Die Lernenden befähigen und motivieren das Bedienpersonal zu sparsamem Handeln.')],
)

# ---------------------------------------------------------------- Lernfelder


def lf(nr, titel, jgst, fach, stunden, seite, kompetenz, bezuege, ideen, hinweis=''):
    return {'nr': nr, 'titel': titel, 'jgst': jgst, 'fach': fach, 'stunden': stunden, 'fpl': None,
            'fundstelle': f'LPR S. {seite}', 'kompetenz': kompetenz, 'bezuege': bezuege, 'ideen': ideen, 'hinweis': hinweis}


S = lambda seite, wo: f'LPR S. {seite}, {wo}'

LF = [
    # Jahrgangsstufe 10
    lf(1, 'Analysieren von Funktionszusammenhängen in mechatronischen Systemen', '10', 'at', 36, 10,
       'Vorschriften und Regelwerke bei der Untersuchung technischer Anlagen anwenden, mit Blockschaltplänen Signal-, Stoff- und Energiefluss erkennen, Funktionszusammenhänge analysieren und dokumentieren, Arbeitsergebnisse mit Datenverarbeitung aufbereiten.',
       [
           bz('explizit', 'Ökologische und ökonomische Aspekte mechatronischer Systeme', 'Die Schülerinnen und Schüler sind für Probleme der Ökologie und der Ökonomie dieser Systeme sensibilisiert.', S(10, 'Zielformulierung und Inhalte („Ökologische und ökonomische Aspekte“)'), [9, 12], zitat=True),
           bz('indirekt', 'Energiefluss in Blockschaltplänen', 'Die Schülerinnen und Schüler erkennen anhand von Blockschaltplänen Signal-, Stoff- und Energiefluss. Daran lässt sich zeigen, wo eine Anlage Energie und Material verbraucht und wo Verluste entstehen.', S(10, 'Zielformulierung Absatz 2, Inhalte'), [7]),
       ],
       [FLUESSE]),
    lf(2, 'Herstellen mechanischer Teilsysteme', '10', 'mts', 84, 12,
       'Werk- und Hilfsstoffe beschreiben und ökonomisch einsetzen, Konstruktionszeichnungen lesen und ändern, mechanische Arbeitsverfahren auswählen, Teilsysteme herstellen und das Ergebnis bewerten.',
       [
           bz('explizit', 'Ökonomischer Einsatz von Werk- und Hilfsstoffen mit umwelt- und gesundheitsrelevanten Aspekten', 'Sie planen deren ökonomischen Einsatz und beachten die umwelt- und gesundheitsrelevanten Aspekte.', S(12, 'Zielformulierung Absatz 2, Inhalte („ökologische und ökonomische Aspekte“)'), [3, 12], zitat=True),
           bz('direkt', 'Arbeitsschutz bei der Herstellung', 'Die Schülerinnen und Schüler beachten bei Vorbereitung und Durchführung der Arbeit die Vorschriften des Arbeitsschutzes (Inhalte: Montagegerechte Lagerung, Sicherheitsaspekte, Arbeitsschutz).', S(12, 'Zielformulierung Absatz 3, Inhalte'), [3, 8]),
       ],
       [alt('Zuschnitt mit geringem Verschnitt planen', ['Ökonomischer Einsatz von Werk- und Hilfsstoffen mit umwelt- und gesundheitsrelevanten Aspekten'], []),
        alt('Betriebs- und Hilfsstoffe in der Werkstatt sicher lagern und entsorgen', ['Ökonomischer Einsatz von Werk- und Hilfsstoffen mit umwelt- und gesundheitsrelevanten Aspekten'], []),
        alt('Kühlschmierstoffe auswählen und sicher handhaben', ['Arbeitsschutz bei der Herstellung'], [])]),
    lf(3, 'Installieren elektrischer Betriebsmittel unter Beachtung sicherheitstechnischer Aspekte', '10', 'et', 96, 13,
       'Wirkung der elektrischen Energie in technischen Prozessen kennen, Grundschaltungen darstellen und untersuchen, elektrische Betriebsmittel berechnen und auswählen, Menschen und Anlagen vor den Gefahren der elektrischen Energie schützen und Betriebsmittel prüfen.',
       [
           bz('direkt', 'Schutz vor den Gefahren der elektrischen Energie', 'Die Schülerinnen und Schüler kennen die Gefahren der elektrischen Energie für Mensch und Technik, beherrschen die Schutzmaßnahmen und wenden die Vorschriften an (Inhalte: Stromwirkung auf den Organismus, Sicherheitsregeln, Hilfsmaßnahmen bei Unfällen).', S(13, 'Zielformulierung Absatz 2, Inhalte'), [3, 8]),
           bz('indirekt', 'Auswahl elektrischer Betriebsmittel', 'Bei der Auswahl elektrischer Betriebsmittel mit Berechnungen und Tabellen lassen sich Energiebedarf und Umweltwirkungen als zusätzliche Kriterien einführen.', S(13, 'Zielformulierung Absatz 1'), [7, 12]),
       ],
       [alt('Gefährdungen an einem Arbeitsplatz der Schulwerkstatt', ['Schutz vor den Gefahren der elektrischen Energie'], []),
        alt('Betriebsmittel nach ökologischen Aspekten auswählen', ['Auswahl elektrischer Betriebsmittel'], [])]),
    lf(4, 'Untersuchen der Energie- und Informationsflüsse in elektrischen und hydraulischen Baugruppen', '10', 'at', 48, 11,
       'Steuerungstechnische Grundschaltungen beherrschen, Schaltpläne lesen und ändern, technische Parameter elektrischer, pneumatischer und hydraulischer Baugruppen und Verfahren zur Erzeugung der Hilfsenergien kennen, Messverfahren sicher anwenden.',
       [
           bz('explizit', 'Energiemanagement, Arbeits- und Umweltschutz, Recycling', 'Ökonomische Aspekte, Energiemanagement, Arbeits- und Umweltschutz, Recycling', S(11, 'Inhalte; Zielformulierung: „Vorschriften des Arbeits- und Umweltschutzes werden von ihnen beachtet.“'), [7, 12], zitat=True),
       ],
       [alt('Druckluftleckagen an einer pneumatischen Anlage ermitteln', ['Energiemanagement, Arbeits- und Umweltschutz, Recycling'], [1])]),
    lf(5, 'Kommunizieren mit Hilfe von Datenverarbeitungssystemen', '10', 'ltk', 48, 14,
       'Einsatz von Datenverarbeitungsanlagen und vernetzten Systemen beschreiben, Sicherheitsanforderungen ableiten, Arbeitsaufträge analysieren und Informationen mit branchenüblicher Software aufbereiten.',
       [
           bz('direkt', 'Ergonomie von Computerarbeitsplätzen', 'Ergonomische Gesichtspunkte von Computerarbeitsplätzen', S(14, 'Inhalte'), [3, 8], zitat=True),
       ],
       [alt('Ergonomie eines Bildschirmarbeitsplatzes prüfen', ['Ergonomie von Computerarbeitsplätzen'], [])]),
    # Jahrgangsstufe 11
    lf(7, 'Realisieren mechatronischer Teilsysteme', '11', 'at', 96, 15,
       'Strukturen mechatronischer Teilsysteme beschreiben, Sensoren und Wandler erklären und justieren, Linear- und Rotationsbewegungen mit Steuerungen und Regelungen beeinflussen, einfache Bewegungsabläufe programmieren und Prozessdaten auswerten.',
       [
           bz('indirekt', 'Programmierung von Bewegungsabläufen und Steuerungsfunktionen', 'Bei der Programmierung einfacher Bewegungsabläufe und dem Auslesen von Prozessdaten lassen sich Funktionen ergänzen, die den Energiebedarf einer Anlage im Stillstand senken.', S(15, 'Zielformulierung Absatz 2 bis 4, Inhalte'), [7, 9]),
       ],
       [BEREITSCHAFT]),
    lf(6, 'Planen und Organisieren von Arbeitsabläufen', '11', 'ltk', 42, 16,
       'Betriebliche Organisationsstrukturen beschreiben, Teamarbeit organisieren, Betriebsbereitschaft der technischen Mittel herstellen, Verfahren zur Qualitätskontrolle anwenden und Arbeitsabläufe mit Datenverarbeitung planen und dokumentieren.',
       [
           bz('direkt', 'Gesundheits- und Arbeitsschutz bei der Arbeitsvorbereitung', 'Sie beachten bei der Arbeitsvorbereitung die Gesichtspunkte des Gesundheits- und Arbeitsschutzes.', S(16, 'Zielformulierung Absatz 3, Inhalte („Ergonomie und vorbeugender Unfallschutz“)'), [3, 8], zitat=True),
       ],
       [alt('Beinaheunfälle in der Werkstatt mit einem Ursachen-Wirkungs-Diagramm analysieren', ['Gesundheits- und Arbeitsschutz bei der Arbeitsvorbereitung'], [])]),
    lf(10, 'Planen der Montage und Demontage', '11', 'ltk', 42, 17,
       'Montage und Demontage mechatronischer Systeme planen und vorbereiten, Montagebedingungen am Aufstellungsort prüfen, Hilfsmittel einsetzen, Arbeit im Team organisieren und Arbeitsergebnisse beurteilen.',
       [
           bz('direkt', 'Entsorgung und Recycling bei der Demontage', 'Entsorgung und Recycling bei der Demontage', S(17, 'Inhalte'), [12], zitat=True),
           bz('direkt', 'Gesundheits- und Arbeitsschutz bei Montage und Demontage', 'Sie beziehen bereits in der Vorbereitungsphase Aspekte des Gesundheits- und Arbeitsschutzes in ihre Überlegungen ein.', S(17, 'Zielformulierung Absatz 2, Inhalte („Transportmittel, Hebezeuge und Montagehilfen“, „Sicherheitsmaßnahmen und deren Prüfung“)'), [3, 8], zitat=True),
       ],
       [DEMONTAGE, HEBEZEUG]),
    lf(8, 'Design und Erstellen mechatronischer Systeme', '11', 'mech', 132, 18,
       'Struktur und Signalverlauf mechatronischer Systeme beschreiben, Einfluss wechselnder Betriebsbedingungen analysieren, Geschwindigkeit und Drehzahl von Antrieben steuern und regeln, Antriebe anschließen und Schutzeinrichtungen auswählen, Bewegungsabläufe programmieren.',
       [
           bz('direkt', 'Gefahrenquellen und Schutzeinrichtungen', 'Die Schülerinnen und Schüler kennen Ursachen und Auswirkungen von Überlastungssituationen, wählen Schutzeinrichtungen aus, kennen die Gefahrenquellen und beachten die Vorschriften des Arbeits- und Gesundheitsschutzes.', S(18, 'Zielformulierung Absatz 2 und 3'), [3, 8]),
           bz('indirekt', 'Betriebskennwerte, Steuern und Regeln von Antrieben', 'Bei Betriebskennwerten und Kennlinien von Antrieben sowie beim Steuern und Regeln der Drehzahl lässt sich der Energiebedarf von Antrieben über ihre Nutzungsdauer betrachten.', S(18, 'Zielformulierung Absatz 2, Inhalte'), [7, 9]),
       ],
       [alt('Schutzeinrichtungen einer automatisierten Anlage prüfen', ['Gefahrenquellen und Schutzeinrichtungen'], [3]),
        alt('Lebenszykluskosten eines Motors', ['Betriebskennwerte, Steuern und Regeln von Antrieben'], [3])]),
    # Jahrgangsstufe 12/13
    lf(9, 'Untersuchen des Informationsflusses in komplexen mechatronischen Systemen', '12/13', 'at', 84, 19,
       'Informationsstrukturen in Systemen anhand von Schaltplänen beschreiben, Verknüpfungen der Komponenten darstellen, Informationsflüsse mit mess- und informationstechnischen Verfahren untersuchen, Signale analysieren und Diagnoseverfahren nutzen.',
       [
           bz('indirekt', 'Datenerfassung, Prozessvisualisierung und Prozessoptimierung', 'Bei Datenerfassung, -analyse und -verarbeitung sowie Prozessvisualisierung, -simulation und -optimierung lassen sich Energiedaten einer Anlage erfassen und anzeigen.', S(19, 'Inhalte'), [7, 9]),
       ],
       [alt('Energiemonitoring über ein Kommunikationssystem', ['Datenerfassung, Prozessvisualisierung und Prozessoptimierung'], [8])]),
    lf(13, 'Übergabe von mechatronischen Systemen an Kunden', '12/13', 'ltk', 42, 20,
       'Informationen über mechatronische Systeme aufbereiten und präsentieren, Einweisung von Betriebs- und Bedienungspersonal planen und durchführen, Kundenbeziehungen gestalten.',
       [
           bz('indirekt', 'Übergabe an Kunden und Einweisung des Bedienpersonals', 'Bei der Einweisung von Betriebs- und Bedienungspersonal und der Aufbereitung von Bedienungs- und Betriebsanleitungen lassen sich Hinweise zum energie- und materialsparenden Betrieb vermitteln.', S(20, 'Zielformulierung, Inhalte'), [4, 12]),
       ],
       [EINWEISUNG]),
    lf(11, 'Inbetriebnahme, Fehlersuche und Instandsetzung', '12/13', 'mech', 154, 21,
       'Gesamt- und Teilfunktionen eines Systems einschließlich der Schutzeinrichtungen darstellen, Inbetriebnahme planen, Diagnosesysteme nutzen, Wirksamkeit von Schutzmaßnahmen prüfen, Sensoren und Aktoren justieren, Fehler systematisch eingrenzen und Störungen beseitigen.',
       [
           bz('explizit', 'Einflüsse mechatronischer Systeme auf ökonomische, ökologische und soziale Bedingungen', 'Einflüsse von mechatronischen Systemen auf ökonomische, ökologische und soziale Bedingungen', S(21, 'Inhalte'), [8, 9, 12], zitat=True),
           bz('direkt', 'Wirksamkeit von Schutzmaßnahmen', 'Die Wirksamkeit von Schutzmaßnahmen wird von ihnen überprüft.', S(21, 'Zielformulierung Absatz 3, Inhalte („Elektrische und mechanische Schutzmaßnahmen, Schutzvorschriften“)'), [3, 8], zitat=True),
       ],
       [FOLGEN,
        alt('Schutzmaßnahmen in einer Werkstattinstallation prüfen', ['Wirksamkeit von Schutzmaßnahmen'], [3])]),
    lf(12, 'Vorbeugende Instandhaltung', '12/13', 'ih', 84, 22,
       'Einflüsse auf die Betriebssicherheit beschreiben, Wartungspläne nutzen und Wartungsbedarf feststellen, Sicherheitseinrichtungen prüfen und einstellen, Fehleranalysen statistisch aufbereiten und Unterlagen anpassen.',
       [
           bz('direkt', 'Sicherheitseinrichtungen prüfen und Gesundheits- und Arbeitsschutz', 'Sie können Sicherheitseinrichtungen prüfen, einstellen und justieren. Vorschriften des Gesundheits- und Arbeitsschutzes finden dabei Beachtung.', S(22, 'Zielformulierung Absatz 1'), [3, 8], zitat=True),
           bz('indirekt', 'Vorbeugende Instandhaltung und Systemzuverlässigkeit', 'Vorbeugende Instandhaltung, Verschleiß, Systemzuverlässigkeit und die Anpassung von Systemkomponenten an veränderte Anforderungen bieten Anknüpfungspunkte für eine längere Nutzungsdauer von Anlagen und den sparsamen Einsatz von Ersatzteilen.', S(22, 'Zielformulierung Absatz 1, Inhalte'), [9, 12]),
       ],
       [alt('Sicherheitsfunktionen einer automatisierten Anlage dokumentieren', ['Sicherheitseinrichtungen prüfen und Gesundheits- und Arbeitsschutz'], [8, 11]),
        alt('Vorausschauende Instandhaltung mit Zustandsdaten', ['Vorbeugende Instandhaltung und Systemzuverlässigkeit'], [9]),
        alt('Instandhaltungsstrategien im Vergleich', ['Vorbeugende Instandhaltung und Systemzuverlässigkeit'], [8, 11])]),
]

BERUF = {
    'id': 'mechatroniker',
    'name': 'Mechatroniker/-in',
    'berufsfeld': 'elektrotechnik',
    'dauer_monate': 42,
    'stand': '2026-12-18',
    'quellen': [
        {'art': 'Lehrplanrichtlinien Bayern', 'titel': 'Lehrplanrichtlinien für die Berufsschule, Fachklassen Mechatroniker/Mechatronikerin, Jahrgangsstufen 10 bis 13', 'herausgeber': 'ISB München im Auftrag des StMUK', 'stand': '2018-10', 'gueltig_ab': 'Schuljahr 2018/19, beginnend mit Jgst. 10 (Verfügung vom 22.10.2018)', 'url': 'https://www.isb.bayern.de/fileadmin/user_upload/Berufliche_Schulen/Berufsschule/Lehrplan/bs_lpr_mechatroniker.pdf', 'kuerzel': 'LPR'},
        {'art': 'Rahmenlehrplan KMK', 'titel': 'Rahmenlehrplan für den Ausbildungsberuf Mechatroniker/Mechatronikerin', 'stand': 'Beschluss vom 30.01.1998 in der Fassung vom 23.02.2018', 'url': 'https://www.kmk.org/service/servicebereich-berufliche-schulen/downloadbereich-rahmenlehrplaene?tx_fedownloads_single%5Baction%5D=forceDownload&tx_fedownloads_single%5Bcontroller%5D=Downloads&tx_fedownloads_single%5Bdownload%5D=41210&type=150', 'kuerzel': 'RLP'},
        {'art': 'Ausbildungsordnung', 'titel': 'Verordnung über die Berufsausbildung zum Mechatroniker und zur Mechatronikerin (Mechatroniker-Ausbildungsverordnung, MechatronikerAusbV)', 'stand': 'in der Fassung der Bekanntmachung vom 28.06.2018, BGBl. I S. 1057', 'url': 'https://www.gesetze-im-internet.de/mechatronikerausbv/', 'kuerzel': 'AO'},
    ],
    'standardberufsbildposition_nachhaltigkeit': False,
    'jahrgangsstufen': [
        {'id': '10', 'name': 'Jahrgangsstufe 10', 'ausbildungsjahr': '1. Ausbildungsjahr', 'hinweis': 'Die LPR ordnet die Lernfelder nach Fächern, hier stehen sie nach der Nummer des KMK-Rahmenlehrplans (LPR S. 6 und 7). Die Reihenfolge innerhalb einer Jahrgangsstufe ist laut LPR nicht verbindlich (S. 2).'},
        {'id': '11', 'name': 'Jahrgangsstufe 11', 'ausbildungsjahr': '2. Ausbildungsjahr'},
        {'id': '12/13', 'name': 'Jahrgangsstufe 12/13', 'ausbildungsjahr': '3. und 4. Ausbildungsjahr (bis zum 7. Halbjahr)'},
    ],
    'faecher': [
        {'id': 'at', 'name': 'Automatisierungstechnik'},
        {'id': 'mts', 'name': 'Mechanische Teilsysteme'},
        {'id': 'et', 'name': 'Elektrotechnik'},
        {'id': 'ltk', 'name': 'Logistik und technische Kommunikation'},
        {'id': 'mech', 'name': 'Mechatronik'},
        {'id': 'ih', 'name': 'Instandhaltung'},
    ],
    'stundentafel': {
        'fundstelle': 'LPR S. 4 und 5',
        'teilzeit': {
            'beschreibung': 'Einzeltagesunterricht, Wochenstunden (Jgst. 10: 1,5 Tage, Jgst. 11: 1,25 Tage, Jgst. 12 und 13: 1 Tag, Jgst. 13 mit 12 Unterrichtstagen)',
            'spalten': ['10', '11', '12', '13'],
            'zeilen': [
                {'fach': 'Religionslehre', 'werte': [1, 1, 1, 1]},
                {'fach': 'Deutsch', 'werte': [1, 1, 1, 1]},
                {'fach': 'Politik und Gesellschaft', 'werte': [1, 1, 1, 1]},
                {'fach': 'Englisch', 'werte': [0, 1, 1, 1]},
                {'fach': 'Automatisierungstechnik', 'werte': [3, 2, 1, 1]},
                {'fach': 'Mechanische Teilsysteme', 'werte': [2, 0, 0, 0]},
                {'fach': 'Elektrotechnik', 'werte': [3, 0, 0, 0]},
                {'fach': 'Logistik und technische Kommunikation', 'werte': [2, 1, 1, 1]},
                {'fach': 'Mechatronik', 'werte': [0, 4, 2, 2]},
                {'fach': 'Instandhaltung', 'werte': [0, 0, 1, 1]},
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
                {'fach': 'Englisch', 'werte': [2, 2, 2, 2]},
                {'fach': 'Automatisierungstechnik', 'werte': [7, 8, 6, 6]},
                {'fach': 'Mechanische Teilsysteme', 'werte': [7, 0, 0, 0]},
                {'fach': 'Elektrotechnik', 'werte': [8, 0, 0, 0]},
                {'fach': 'Logistik und technische Kommunikation', 'werte': [4, 7, 3, 3]},
                {'fach': 'Mechatronik', 'werte': [0, 11, 11, 11]},
                {'fach': 'Instandhaltung', 'werte': [0, 0, 6, 6]},
            ],
        },
    },
    'einleitung': 'Mechatronikerinnen und Mechatroniker bauen mechanische, elektrische, pneumatische und hydraulische Komponenten zu Anlagen zusammen, nehmen sie in Betrieb und halten sie instand. Sie beeinflussen damit, wie viel Energie und Material eine Anlage über ihre Nutzungsdauer benötigt und wie sicher Menschen an ihr arbeiten. Der Plan nennt ökologische und ökonomische Aspekte ausdrücklich in LF 1 und LF 2, Energiemanagement, Umweltschutz und Recycling in LF 4 und die Einflüsse mechatronischer Systeme auf ökonomische, ökologische und soziale Bedingungen in LF 11. Die berufsbezogenen Vorbemerkungen verlangen, negative Auswirkungen des Arbeitsprozesses auf die Umwelt zu minimieren.',
    'uebergreifend': [
        bz('explizit', 'Arbeitssicherheit, Gesundheits- und Umweltschutz in allen Lernfeldern', 'Die Förderung und Anwendung von Kompetenzen in den Bereichen Arbeitssicherheit, Gesundheits- und Umweltschutz sowie Digitalisierung der Arbeit, Datenschutz und Informationssicherheit sind durchgängige Ziele aller Lernfelder.', 'LPR S. 8, Berufsbezogene Vorbemerkungen', [3, 8, 12], zitat=True),
        bz('explizit', 'Ergonomische, ökonomische, ökologische und gesellschaftliche Aspekte der Arbeit', 'beachten bei der Organisation und Durchführung der Arbeit ergonomische, ökonomische, ökologische und gesellschaftliche Aspekte', 'LPR S. 8, Berufsbezogene Vorbemerkungen', [8, 12], zitat=True),
        bz('explizit', 'Negative Auswirkungen des Arbeitsprozesses auf die Umwelt minimieren', 'minimieren durch Verwendung geeigneter Materialien, verantwortungsbewusstes Handeln und Beachtung von Vorschriften des Umweltschutzes negative Auswirkungen des Arbeitsprozesses auf die Umwelt', 'LPR S. 8, Berufsbezogene Vorbemerkungen', [12], zitat=True),
        bz('explizit', 'Umweltschutz in der Ausbildungsordnung', 'Umweltschutz ist ein Teil des Ausbildungsberufsbildes. Die Auszubildenden tragen zur Vermeidung betriebsbedingter Umweltbelastungen bei, nutzen Möglichkeiten der wirtschaftlichen und umweltschonenden Energie- und Materialverwendung, vermeiden Abfälle und führen Stoffe und Materialien einer umweltschonenden Entsorgung zu.', 'AO § 3 Abs. 2 Nr. 4 und Anlage 1, lfd. Nr. 4', [7, 12]),
        bz('indirekt', 'Wartung und kostengünstige Lösungen', 'Die Schülerinnen und Schüler sichern durch Einhaltung von Wartungsvorschriften die störungsfreie Arbeit von Anlagen und zeigen kostengünstige Lösungen auf. Daran lässt sich eine lange Nutzungsdauer von Anlagen als ökonomisches und ökologisches Ziel anschließen.', 'LPR S. 9, Berufsbezogene Vorbemerkungen', [9, 12]),
    ],
    'lernfelder': sorted(LF, key=lambda x: (['10', '11', '12/13'].index(x['jgst']), x['nr'])),
}

with open('data/berufe/mechatroniker.json', 'w', encoding='utf8') as h:
    json.dump(BERUF, h, ensure_ascii=False, indent=2)
    h.write('\n')
print('geschrieben: mechatroniker')
