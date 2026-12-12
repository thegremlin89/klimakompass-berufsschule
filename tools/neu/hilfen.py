"""Gemeinsame Hilfsfunktionen für die Erzeugerskripte in tools/neu/."""



def bz(stufe, thema, text, fundstelle, sdg, zitat=False):
    return {'stufe': stufe, 'thema': thema, 'text': text, 'zitat': zitat, 'fundstelle': fundstelle, 'sdg': sdg}


def ph(phase, minuten, sozialform, text):
    return {'phase': phase, 'min': minuten, 'sozialform': sozialform, 'text': text}


def gk(nr, stufe, lern):
    return {'nr': nr, 'stufe': stufe, 'lern': lern}


def fv(vorstellung, klaerung):
    return {'vorstellung': vorstellung, 'klaerung': klaerung}


def idee(titel, beschreibung, dauer, baut_auf, sdg, zu, leitfrage, ziele, erfolgskriterien, ablauf,
         zwischencheck, ergebnis, wirkung, material, fehlvorstellungen, aufgabe, gestaltungskompetenz):
    i = {'titel': titel, 'beschreibung': beschreibung, 'dauer': dauer, 'baut_auf': baut_auf, 'sdg': sdg, 'zu': zu,
         'leitfrage': leitfrage, 'ziele': ziele, 'erfolgskriterien': erfolgskriterien, 'ablauf': ablauf,
         'zwischencheck': dict(zip(('phase', 'text', 'dann'), zwischencheck)), 'ergebnis': ergebnis}
    if wirkung:
        i['wirkung'] = dict(zip(('an', 'text'), wirkung))
    i.update({'material': dict(zip(('vorhanden', 'vorbereiten'), material)), 'fehlvorstellungen': fehlvorstellungen,
              'aufgabe': dict(zip(('text', 'erwartung'), aufgabe)), 'gestaltungskompetenz': gestaltungskompetenz})
    soll = int(dauer.split()[0]) * 45
    ist = sum(p['min'] for p in ablauf)
    assert soll == ist, (titel, soll, ist)
    return i
