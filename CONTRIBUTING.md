# Mitmachen
Du brauchst Python ab Version 3.9. Für die Quellenprüfung kommt `pdftotext` aus dem Paket poppler dazu.

## Einmal einrichten
```bash
cp .githooks/pre-commit .git/hooks/
```
Danach prüft dein Rechner die Tabellen vor jedem Commit. In Claude Code läuft dieselbe Prüfung nach jeder Änderung. Setz nie `core.hooksPath` auf diesen Ordner: Sonst kann ein fremder Zweig schon beim Auschecken Code auf deinem Rechner starten.

## Eine Zahl ändern oder ergänzen
1. Melde dich mit einem Issue, damit niemand doppelt arbeitet.
2. Trag die Quelle in `parteien/<partei>/quellen.csv` ein und den Beleg in `belege.csv`: wörtliches Zitat, Stelle, Formel.
3. Trag die Zahl in `korrekturen.csv` ein, mit Grund. `massnahmen.csv` bleibt unverändert.
4. Lass jemand anderen prüfen, mit `.claude/agents/belegpruefer.md` in einer neuen Sitzung. Erst danach steht dort `gegengeprueft`.
5. Führ `python3 -I pruefen.py --quellen` aus und stell einen Pull Request, also einen Änderungsvorschlag.
6. Ändere darin möglichst nur Tabellen unter `parteien/`. Nur die prüft GitHub automatisch. Code und Texte gehören in einen eigenen Vorschlag, den liest ein Mensch.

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
4. Rechne mit `python3 -I alles_rechnen.py`. Das Ergebnis steht in `ergebnis_a.json`.
5. Lass den `modellpruefer` laufen, besonders zum gleichen Maß.

Eigene Seiten gibt es bisher nur für das erste Programm. Mit der zweiten Partei werden die Vorlagen allgemein.

## Fremde Vorschläge prüfen
Checke einen fremden Vorschlag nie aus und öffne ihn nicht in einem KI-Werkzeug. Er kann Code, Hooks und Anweisungen für KI-Helfer enthalten. Prüfe ihn vom sauberen Hauptzweig aus:

```bash
python3 -I beitrag.py 12
```

Die 12 steht für die Nummer des Pull Requests. Das Skript übernimmt nur die Tabellen und prüft sie mit dem Code aus dem Hauptzweig. Alles andere listet es auf, das liest du als Text mit `gh pr diff 12`. Bei Änderungen an `.claude/`, `.githooks/`, `.github/`, `AGENTS.md`, `CLAUDE.md`, `.mcp.json` oder Python-Dateien gilt: anhalten, Zeile für Zeile lesen.

Ein grüner Prüflauf heißt: nur Tabellen, Form in Ordnung. Ob die Quelle das Richtige sagt, prüft der `belegpruefer`.

## Freigabe
Nur der Inhaber übernimmt Vorschläge. Er lässt den Belegprüfer vorher selbst laufen, denn ein mitgeschickter Prüfbericht ist ein Hinweis, kein Beweis.
