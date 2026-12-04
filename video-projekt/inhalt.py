"""INHALT: Texte, Zeitpunkte und Hervorhebungen. Hier wird normalerweise geändert, nicht in build.py.

Aufbau eines Abschnitts (SPEC_B bis SPEC_E):
  clips : Ausschnitte der Aufnahme.  src=(von, bis) in Sekunden der Aufnahme, out=Dauer im Video
          (out größer als bis-von = Zeitlupe; freeze=True = Standbild).
  beats : Stationen mit Zeiten im Abschnitt (t0/t1 in Sekunden ab Abschnittsbeginn)
          zoom=Bereich der Kamerafahrt   rects=Rahmen   say=Text der Blase (Liste = Zeilen)
          side=Lage der Blase (below/above/left/right/bottom)   callout=Etikett oben
          dim=False -> Umgebung nicht abdunkeln   col=Rahmenfarbe
Die Zeiten sind direkt die Zeiten im fertigen Video (ruhiges Tempo, Übersicht mit Titel mindestens 5 s).
Rechtecke: R(x0, y0, x1, y1) in Pixeln des Original-Bildes (1920x1080).
"""
from engine import R, N, GREEN, RED, ACC

DAUER = dict(einstieg=7.4, abfrage=25.0, abspann=8.4)

T = dict(
    siegel='IMMER AKTUELL', hinweis='Synthetische Beispieldaten',
    eyebrow='Management-Cockpit', titel='FINANCE INTELLIGENCE',
    claim='Ihre Buchhaltung weiß mehr. Machen Sie es sichtbar.',
    frage1='Sie kennen Ihr Betriebsergebnis. Aber wissen Sie auch,', frage2='ob Ihre Liquidität in der nächsten Woche reicht?',
    cta1='Entdecken Sie,', cta2='was in Ihren Finanzdaten steckt.', cta3='Immer aktuell – auf dem Desktop und mit mobiler App abrufbar.',
    button='30-Minuten-Dashboard-Schulterblick vereinbaren', domain='betterdecisionsfaster.de',
    ask_kicker='KURZ INNEHALTEN', ask_q1='Welcher Aspekt hat für Ihre Situation', ask_q2='die höchste Relevanz?',
    ask_warte='Nehmen Sie sich 10 Sekunden.', ask_antwort='Antworten Sie einfach mit der Nummer:',
    ask_mail='kontakt@betterdecisionsfaster.de',
    ask_dank='Als Dankeschön: Ihre persönliche Kurz-Einschätzung zu diesem Thema.',
)

OPTS = ['Ergebnis- und Kostentreiber schneller verstehen', 'Liquiditätsengpässe früher erkennen',
        'Offene Posten gezielt abarbeiten', 'Weniger Excel-Aufwand im Reporting']

def still(t, d): return dict(src=(t, t), out=d, freeze=True)
def clip(a, b, d): return dict(src=(a, b), out=d)
def bwa(c): return dict(c, q='bwa')    # Clip aus assets/aufnahme_bwa.mp4

# ------------------------------------------------------------ 01 Überblick
KPIS = R(360, 125, 1530, 245); MONAT = R(1480, 2, 1672, 78); HINWEIS = R(535, 6, 1405, 105)
CL_B = [still(1.0, 5.0), clip(7.0, 10.0, 6.0), still(13.0, 13.0)]
SPEC_B = dict(label='01 · DER ÜBERBLICK', title='Ihr Finanz-Cockpit', clips=CL_B, beats=[
    dict(t0=0.6, t1=4.6, say=['Immer aktuell – auf dem Desktop', 'und mit mobiler App abrufbar.'], side='bottom', say_d=0.3),
    dict(t0=5.0, t1=12.0, zoom=R(360, 0, 1700, 365), rects=[MONAT], dim=False, say=['Monat wählen –', 'alle Kennzahlen reagieren sofort.'], side='bottom'),
    dict(t0=12.4, t1=17.8, zoom=HINWEIS, rects=[HINWEIS], say=['Der Management-Hinweis sagt', 'in Klartext, was sich verändert hat.'], side='below'),
    dict(t0=18.3, t1=23.4, rects=[KPIS], say=['Leistung, Ergebnis und Marge –', 'alles auf einen Blick.'], side='below')])

# ------------------------------------------------------------ 02 Ursachen
SCHALTER = R(1205, 6, 1380, 88); TREIBER = R(1013, 188, 1848, 600); PERSONAL = R(1013, 266, 1848, 308)
# neu gedrehte Sequenz Interaktive BWA (04.12.2026), Pixel der neuen Aufnahme
FILTER = N(1410, 135, 1675, 402); ZEILE = N(84, 164, 1036, 192); VERLAUF = N(100, 612, 1025, 985)
KONTEN = N(1040, 618, 1815, 975); TANT = N(1058, 737, 1812, 781)
CL_C = [still(44.0, 5.0), clip(73.5, 77.5, 7.0), still(80.0, 8.0),
        bwa(clip(4.5, 15.5, 15.0)), bwa(still(74.0, 7.0)), bwa(still(86.5, 16.0))]
SPEC_C = dict(label='02 · DIE URSACHEN', title='Was treibt Ihr Ergebnis?', clips=CL_C, beats=[
    dict(t0=5.0, t1=11.8, zoom=R(900, 0, 1750, 300), rects=[SCHALTER], dim=False, say=['Vergleich umschalten:', 'Vorjahr oder Vormonat.'], side='left'),
    dict(t0=12.4, t1=19.8, zoom=TREIBER, rects=[PERSONAL], col=RED, say=['Die größte Belastung', 'ist sofort sichtbar.'], side='left', callout='Personalkosten: −11,2 Tsd. € vs. Vormonat'),
    dict(t0=20.4, t1=34.6, rects=[FILTER], dim=False, say=['Ihre interaktive BWA:', 'Hauptgruppe wählen.'], side='below'),
    dict(t0=35.2, t1=41.8, rects=[ZEILE], dim=False, say=['Ein Klick auf die Position …'], side='below', dy=195),
    dict(t0=42.4, t1=49.2, zoom=VERLAUF, rects=[VERLAUF], say=['… zeigt die Entwicklung', 'über 12 Monate …'], side='above'),
    dict(t0=49.8, t1=57.4, zoom=KONTEN, rects=[TANT], col=RED, say=['… und die Konten', 'dahinter.'], side='bottom', callout='Tantiemen: 13,6 Tsd. € Mehrbelastung')])

# ------------------------------------------------------------ 03 Ausblick
KENNZ = R(605, 45, 1530, 232); SZENARIO = R(1550, 695, 1838, 762); ANNAHMEN = R(1200, 695, 1838, 888)
CL_D = [still(158.0, 11.0), clip(160.5, 165.0, 7.0), still(166.5, 6.5), clip(167.5, 170.2, 4.5), still(171.0, 5.5),
        clip(176.0, 187.0, 13.0), still(188.3, 6.5)]
SPEC_D = dict(label='03 · DER AUSBLICK', title='Reicht Ihre Liquidität?', clips=CL_D, beats=[
    dict(t0=5.0, t1=10.8, zoom=KENNZ, rects=[KENNZ], say=['Aus offenen Posten wird', 'Ihre Liquiditätsvorschau.'], side='below', callout='Basis-Szenario: Tiefpunkt −11,8 Tsd. €'),
    dict(t0=11.3, t1=17.6, rects=[SZENARIO], dim=False, say=['Was, wenn Kunden', 'nicht zahlen?'], side='left'),
    dict(t0=18.2, t1=24.2, zoom=KENNZ, rects=[KENNZ], col=RED, say=['Der Engpass wird sichtbar,', 'bevor er eintritt.'], side='below', callout='Stress-Szenario: Finanzierungslücke 43,8 Tsd. €'),
    dict(t0=24.7, t1=28.8, rects=[SZENARIO], dim=False, say=['Und im positiven Fall?'], side='left'),
    dict(t0=29.2, t1=34.3, zoom=KENNZ, rects=[KENNZ], col=GREEN, say=['Bei 75 % Forderungseinzug', 'entsteht keine Lücke.'], side='below', callout='Positiv-Szenario: Liquidität bleibt im Plus'),
    dict(t0=35.0, t1=46.8, rects=[ANNAHMEN], dim=False, say=['Eigene Annahmen einstellen –', 'die Prognose rechnet sofort mit.'], side='above'),
    dict(t0=47.6, t1=53.4, zoom=KENNZ, rects=[KENNZ], say=['50 % Einzug, 50 % Zahlung:', 'Sie sehen die Wirkung vorab.'], side='below', callout='Eigenes Szenario: Lücke 22,1 Tsd. €')])

# ------------------------------------------------------------ 04 Handeln
OKPI = R(600, 25, 1520, 262); TYP = R(190, 370, 488, 416); PARTNER = R(932, 340, 1180, 414); TREFFER = R(75, 468, 1725, 546)
CL_E = [still(196.0, 11.0), clip(197.5, 202.5, 8.0), clip(221.5, 228.3, 12.0), still(228.5, 7.0)]
SPEC_E = dict(label='04 · DAS HANDELN', title='Was ist jetzt zu tun?', clips=CL_E, beats=[
    dict(t0=5.0, t1=10.8, zoom=OKPI, rects=[OKPI], say=['Priorisiert statt gesucht:', 'Wen zuerst nachfassen?'], side='below', callout='10 A-Forderungen · 40,7 Tsd. €'),
    dict(t0=11.4, t1=18.6, rects=[TYP], dim=False, say=['Forderungen oder', 'Verbindlichkeiten – ein Klick.'], side='above'),
    dict(t0=19.4, t1=30.2, rects=[PARTNER], dim=False, say=['Einen Partner suchen …'], side='left'),
    dict(t0=31.2, t1=37.3, rects=[TREFFER], dim=False, say=['… und sofort die', 'nächste Maßnahme sehen.'], side='below')])
