# Projekt Finance Intelligence – Erklärvideo (Rundgang)

Das Video wird per Python-Code erzeugt: Die Aufnahme des Dashboards (`assets/aufnahme.mp4`) wird zugeschnitten, gezoomt, hervorgehoben und mit Texten versehen. Ergebnis: Video ohne Ton, 1920×1080, 30 Bilder/s.

## Einrichtung
Python 3.10+, ffmpeg, dann `pip install -r requirements.txt`. Die Rohaufnahme als `assets/aufnahme.mp4` ablegen, die neu gedrehte Sequenz Interaktive BWA (`Business Intelligence Demo Video_ab 4-41.mp4`, 04.12.2026) als `assets/aufnahme_bwa.mp4`.

## Video erzeugen
| Wunsch | Befehl |
|---|---|
| Standbilder prüfen | `python build.py vorschau 1:10.5 3:22.0` (Abschnitt:Sekunde) |
| Alles rendern | `python build.py render` |
| Komplettes Video (mit Abfrage + Abspann) | `python build.py zusammenfuegen` |
| Version für die Website + Poster | `python build.py web` |
| Rendern bei Zeitlimit, in Teilstücken | `python render_teile.py 100` wiederholen, bis `ALLES FERTIG` erscheint |

Abschnitte: 0 Einstieg · 1 Überblick · 2 Ursachen · 3 Ausblick · 4 Handeln · 5 Abfrage · 6 Abspann.

## Was wo geändert wird
- `inhalt.py`: Texte (`T`, `OPTS`), Ausschnitte (`CL_B` bis `CL_E`), Stationen (`SPEC_B` bis `SPEC_E`). Zeiten sind direkte Videozeiten, Rechtecke Pixel des Originalbildes.
- `engine.py`: Farben, Schriften, Ausschnitt der Aufnahme (x 68, y 0, 1788×1006).
- `build.py`: Zeichen- und Render-Logik.

## Hinweise
- Das Video enthält synthetische Beispieldaten; das steht im Bild.
- Zeiten und Rechtecke sind auf die Aufnahme "Business Intelligence Demo Video" (Dateidatum 25.11.2026) abgestimmt.
