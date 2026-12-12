# Mitmachen
Du brauchst Python ab Version 3.9. Für die Quellenprüfung kommt `pdftotext` aus dem Paket poppler dazu.

## Einmal einrichten
```bash
cp .githooks/pre-commit .git/hooks/
```
Danach prüft dein Rechner die Tabellen vor jedem Commit. In Claude Code läuft dieselbe Prüfung nach jeder Änderung. Setz nie `core.hooksPath` auf diesen Ordner: Sonst kann ein fremder Zweig schon beim Auschecken Code auf deinem Rechner starten.

## So kommt eine Änderung ins Projekt
Jede Änderung kommt als Pull Request, also als Änderungsvorschlag. Das gilt auch für den Inhaber.

1. Such dir eine [offene Aufgabe](https://github.com/geht-die-rechnung-auf/geht-die-rechnung-auf/issues) oder beschreib deine Idee in einem Issue, damit niemand doppelt arbeitet.
2. Arbeite in einem eigenen Zweig, ohne Schreibrecht in einer Kopie des Projekts (Fork). Ein Vorschlag enthält nur ein Thema.
3. Führ `python3 -I pruefen.py --quellen` aus und stell den Pull Request.
4. GitHub prüft ihn automatisch. Was geprüft wird, hängt davon ab, woher er kommt:

| Vorschlag aus | Nur Tabellen | Text oder Code |
|---|---|---|
| einem Zweig in diesem Projekt | alles wird geprüft | alles wird geprüft |
| einer Kopie (Fork) | Tabellen werden geprüft | bleibt rot, weil wir fremden Code nicht ausführen. Das ist kein Fehler von dir, ein Mensch liest ihn |

Nach dem Übernehmen stellt der Inhaber die Website neu online.

## Text ändern
Lies `SPRACHE.md`. Die Texte stehen in `rechnung/`, nie direkt in `docs/` ändern. Deutsch und Englisch gehören in denselben Vorschlag. Danach `python3 -I alles_rechnen.py` ausführen und die neu gebauten Seiten mit einchecken.

## Eine Zahl ändern oder ergänzen
1. Trag die Quelle in `parteien/<partei>/quellen.csv` ein und den Beleg in `belege.csv`: wörtliches Zitat, Stelle, Formel.
2. Trag die Zahl in `korrekturen.csv` ein, mit Grund. `massnahmen.csv` bleibt unverändert.
3. Lass jemand anderen prüfen, mit `.claude/agents/belegpruefer.md` in einer neuen Sitzung. Erst danach steht dort `gegengeprueft`.
4. Ändere in diesem Vorschlag möglichst nur Tabellen unter `parteien/`. Code und Texte gehören in einen eigenen.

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

Den Prüflauf für eine Kopie muss der Inhaber auf GitHub erst zulassen. Vorher nachsehen, dass der Vorschlag nichts unter `.github/` ändert, sonst ist das Ergebnis wertlos. Grün heißt dort: nur Tabellen, Form in Ordnung. Ob die Quelle das Richtige sagt, prüft der `belegpruefer`.

## Freigabe
Nur der Inhaber übernimmt Vorschläge. Er lässt den Belegprüfer vorher selbst laufen, denn ein mitgeschickter Prüfbericht ist ein Hinweis, kein Beweis.
