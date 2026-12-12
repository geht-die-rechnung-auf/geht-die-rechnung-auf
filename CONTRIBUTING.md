# Mitmachen
Du brauchst Python ab Version 3.9. Für die Quellenprüfung kommt `pdftotext` aus dem Paket poppler dazu.

## Einmal einrichten
```bash
git config core.hooksPath .githooks
```
Danach prüft dein Rechner die Tabellen vor jedem Commit. In Claude Code läuft dieselbe Prüfung nach jeder Änderung.

## Eine Zahl ändern oder ergänzen
1. Melde dich mit einem Issue, damit niemand doppelt arbeitet.
2. Trag die Quelle in `parteien/<partei>/quellen.csv` ein und den Beleg in `belege.csv`: wörtliches Zitat, Stelle, Formel.
3. Trag die Zahl in `korrekturen.csv` ein, mit Grund. `massnahmen.csv` bleibt unverändert.
4. Lass jemand anderen prüfen, mit `.claude/agents/belegpruefer.md` in einer neuen Sitzung. Erst danach steht dort `gegengeprueft`.
5. Führ `python3 pruefen.py --quellen` aus und stell einen Pull Request, also einen Änderungsvorschlag.

Ändert sich eine Zahl, die im Artikel steht, meldet der Prüfer das. Dann gehören Artikeltext und `erwartet.csv` zum selben Vorschlag. Auch einige Tests in `rechnung/test_modell_a.py` enthalten feste Sollwerte, die dann mit Begründung angepasst werden.

## Belege
| Spalte | Bedeutung |
|---|---|
| `lesart` | `guenstig`, `mittel` oder `unguenstig`. Leer, wenn nur der Wortlaut belegt wird |
| `art` | `zitiert`: Zahl steht im Zitat. `hergeleitet`: mit Formel gerechnet. `modell`: eigenes Skript in `recherche/`. `annahme`: mit Begründung |
| `formel` | Nur Zahlen und `+ - * / ( )`. Jede Zahl steht im Zitat oder in der Begründung. Gerundet werden darf um höchstens 2 % |
| `status` | `entwurf`, `gegengeprueft` oder `strittig` |

## Eine weitere Partei
1. Lies `METHODE.md`. Wer eine Regel ändern will, ändert sie für alle Parteien.
2. Leg `parteien/<partei>-<jahr>/` mit denselben Tabellen an. Der Code bleibt unverändert.
3. Zieh die Vorhaben mit Seite und Wortlaut aus dem Programm. Was keine Zahl hat, kommt in `offen.csv`.
4. Rechne mit `python3 alles_rechnen.py`. Das Ergebnis steht in `ergebnis_a.json`.
5. Lass den `modellpruefer` laufen, besonders zum gleichen Maß.

Eigene Seiten gibt es bisher nur für das erste Programm. Mit der zweiten Partei werden die Vorlagen allgemein.

## Freigabe
Nur der Inhaber übernimmt Vorschläge. Er lässt den Belegprüfer vorher selbst laufen, denn ein mitgeschickter Prüfbericht ist ein Hinweis, kein Beweis.
