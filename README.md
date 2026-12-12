# Geht die Rechnung auf?
Was bedeutet ein Wahlprogramm für die deutsche Staatskasse? Dieses Projekt rechnet es nach. Den Anfang macht das Wahlprogramm der Alternative für Deutschland (AfD) zur Bundestagswahl 2025.

**Website:** https://geht-die-rechnung-auf.pages.dev (Deutsch und Englisch)

**Ergebnis in einem Satz:** Nach unserer mittleren Rechnung fehlen im Jahr 2036 rund 214 Milliarden Euro im Jahr, zusätzlich zum heutigen Defizit. Bei überall niedrigen Kosten sind es 79, bei überall hohen Kosten 379. Zahlen Beschäftigte und Arbeitgeber die höhere Rente über Beiträge, sind es rund 123.

Das ist keine Vorhersage und keine Wahlempfehlung. Es ist eine Rechnung mit offenen Annahmen. Wir freuen uns, wenn jemand Fehler findet.

## Was liegt wo
| Ordner | Inhalt |
|---|---|
| `docs/` | Die fertige Website: Artikel, Kosten bis 2036, Zukunft bis 2070, Aussagen des Programms mit Originaltext und Klartext, die Fassung in sehr einfacher Sprache |
| `parteien/afd-2025/` | Alles zu diesem Programm: Maßnahmen, Korrekturen, Quellen, Belege, offene Vorhaben, Ergebnisse |
| `gemeinsam/` | Daten, die für jede Partei gleich sind |
| `rechnung/` | Rechencode, Tests und Seitenvorlagen |
| `recherche/` | Gesammelte Daten mit Fundstellen und die Prüfberichte |
| `METHODE.md` | Die Regeln, gleich für jede Partei |
| `AUFGABEN.md` | Was noch niemand gerechnet hat |
| `pruefen.py` | Fester Prüfer ohne künstliche Intelligenz |
| `beitrag.py` | Prüft fremde Vorschläge, ohne Code daraus auszuführen |
| `AGENTS.md`, `.claude/agents/` | Regeln und Aufträge für KI-Helfer |

## Selbst nachrechnen
Es braucht nur Python ab Version 3.9, keine weiteren Pakete.

```bash
python3 -I alles_rechnen.py
```

Das Skript rechnet alles neu, führt die Tests aus und baut die Website. Bei gleichen Eingaben kommt dasselbe heraus, auch beim Zufall, denn die Startwerte sind fest.

Ablauf: `massnahmen.csv` und `korrekturen.csv` ergeben die geprüfte Maßnahmentabelle. Daraus rechnet `modell_a.py` die Staatskasse bis 2036 und `modell_b.py` Alterung, Rente, Geburten und Zuwanderung bis 2070. `modell_c.py` rechnet das Leben eines Geflüchteten von der Ankunft bis zum Ende. Danach bauen drei Skripte die Seiten.

## Wichtigste Annahmen
- Wo das Programm offen ist, gibt es drei Rechnungen: mit niedrigen, mittleren und hohen Kosten.
- Ohne Programm gilt bis 2030 die amtliche Vorausschau des Stabilitätsrats. Danach bleibt das Defizit ohne Zinsen gleich groß, gemessen an der Wirtschaftsleistung.
- 17,7 % der Steuersenkungen kommen durch Wachstum zurück (Deutsches Institut für Wirtschaftsforschung, DIW).
- Die Form der Zufallsverteilung der Programmkosten ist unsere Annahme.
- Niemand steuert gegen.

## Stand der Prüfung
Recherche, Rechnung und Texte sind mit Hilfe von künstlicher Intelligenz (KI) entstanden. Die Maßnahmentabelle und alle drei Modelle hat ein zweiter KI-Prüfer nachgerechnet, seine Berichte liegen in `recherche/`. Die Befunde sind eingearbeitet. Auch die Verteilung der Programmkosten, die Zuwanderung und der Artikel sind inzwischen gegengeprüft. Eine Prüfung durch Fachleute gab es nicht.

## Mitmachen
Der Weg steht in [CONTRIBUTING.md](CONTRIBUTING.md). Kurz: Jede Zahl braucht ein wörtliches Zitat mit Fundstelle, jemand anderes prüft sie, und der Inhaber gibt sie frei. Eine weitere Partei ist besonders willkommen.

## Was der feste Prüfer kann und was nicht
`pruefen.py` stellt fest, ob ein Zitat wörtlich in der verlinkten Quelle steht, ob die Zahl im Zitat vorkommt, ob die Formel aufgeht und was sich am Ergebnis ändert. Ob die Quelle gut ist und dasselbe meint wie das Programm, kann kein Skript entscheiden. Das prüfen Menschen und KI-Helfer.

Die meisten Posten stehen noch auf `altbestand`. Ihre Quellen sind genannt, aber noch nicht im neuen Format mit Zitat hinterlegt.

## Lizenz und fremde Daten
Code: MIT-Lizenz, siehe `LICENSE`. Eigene Texte und Tabellen: Creative Commons Namensnennung 4.0 (CC BY 4.0). Daten und Zitate Dritter gehören ihren Urhebern, darunter Statistisches Bundesamt, Eurostat, Deutscher Bundestag, DIW, Institut der deutschen Wirtschaft und das Wahlprogramm der AfD. Studien sind verlinkt, nicht kopiert.
