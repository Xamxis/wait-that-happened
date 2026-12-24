# Fehlende Teaser – Aufteilung (Stand 23.12.2026 ~23:00 Wien, Teaser-Thread A)

Fehlend = kein `out/pending/<DATE>_tN_*.mp4`. Pro langem Video 3 Teaser (t1+t2 am Datum, t3 am Folgetag). Aufteilung nach ganzen langen Videos (alle 3 Teaser eines Videos bleiben im selben Thread, damit die Blickwinkel zusammenpassen). Nichts hochladen.

Schon vorhanden (nichts zu tun): 13.12., 16.12., 20.12./21.12. (t2/t3 in pending, Rest hochgeladen), 23.12./24.12., 27.12./28.12., 30.12./31.12., 03.01./04.01., 06.01./07.01.

## Thread A (erste Hälfte, 12 Teaser)
| Langes Video | t1 | t2 | t3 |
|---|---|---|---|
| 10.01. Hot Wheels vs Matchbox | 10.01. | 10.01. | 11.01. |
| 13.01. Mars vs Hershey (E.T./Reese's) – FERTIG (hat der lange-Video-Thread selbst gerendert, 23.12. 22:55) | ✓ | ✓ | ✓ |
| 17.01. Shrek vs Disney | 17.01. | 17.01. | 18.01. |
| 20.01. Nintendo vs Sega | 20.01. | 20.01. | 21.01. |

## Thread B (zweite Hälfte, 9 Teaser)
| Langes Video | t1 | t2 | t3 |
|---|---|---|---|
| 24.01. Atari E.T. (Teaser-Builder liegt schon: stories/2027-01-24_atari_et_teasers_build.py) | 24.01. | 24.01. | 25.01. |
| 27.01. Sony Walkman | 27.01. | 27.01. | 28.01. |
| 31.01. Simpsons | 31.01. | 31.01. | 01.02. |

Neue lange Videos (Mi/So nach 31.01.), die später in topics.md auftauchen: nimmt Thread B.

## Koordination
- Teaser können erst gerendert werden, wenn die Story des langen Videos (stories/<DATE>_*_long_build.py) steht. Fehlt sie noch: warten, `git pull`.
- Vor jedem Teaser `git pull` und prüfen, dass nicht schon `out/pending/<DATE>_tN_*` existiert (die langen Threads bauen teils selbst Teaser).
- Fortschritt Thread A: siehe unten.

## Fortschritt A
- 13.01. t1/t2/t3 schon fertig (vom Mars-Thread), nichts zu tun.

## Fortschritt B (24.12. ~01:15 Wien)
- FERTIG in out/pending (je mp4+json): 24.01. t1/t2 + 25.01. t3 (Atari), 27.01. t1/t2 + 28.01. t3 (Walkman), 31.01. t1/t2 + 01.02. t3 (Simpsons). Builder: stories/2027-01-{24_atari_et,27_walkman,31_simpsons}_teasers_build.py. Nichts hochgeladen, Drive-Kopie nicht gemacht.
- 24.12. 00:40: Thread A komplett: 10.01. (t1,t2,t3@11.01.), 17.01. (t1,t2,t3@18.01.), 20.01. (t1,t2,t3@21.01.) in out/pending, 13.01. vom Mars-Thread. Drive-Kopie nicht gemacht (macht der Upload-Lauf).
