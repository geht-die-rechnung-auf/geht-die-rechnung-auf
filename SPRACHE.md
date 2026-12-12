# Sprache: so schreiben wir
Gilt für alle Seiten und Berichte. Maßstab ist ein guter Zeitungstext. Nur Klartext bleibt bei ganz kurzen Sätzen.

1. Schreib, wie du es einem Bekannten erklären würdest. Das Wichtigste steht zuerst.
2. Verbinde Sätze mit „weil“, „aber“, „deshalb“. Über 25 Wörter ist ein Warnzeichen, drei sehr kurze Sätze hintereinander auch.
3. Alltagswörter. Fachwörter nur, wenn es nicht anders geht, und dann einmal erklärt. Was jeder kennt, erklären wir nicht.
4. Ein Vorbehalt steht einmal, dort, wo er etwas ändert. Der Rest steht gesammelt unter „So haben wir gerechnet“.
5. Keine Merksätze am Absatzende und keine Gegensätze nach dem Muster „nicht X, sondern Y“.
6. Große Zahlen greifbar machen: je Einwohner, je 100 Euro, im Vergleich zu etwas Bekanntem.
7. Beschreiben, nicht werten.
8. Deutsch und Englisch haben dieselben Zahlen, Aussagen und Vorbehalte. Das Englische wird frei formuliert, nicht Satz für Satz übersetzt.

## Feste Wörter
Sie gelten in Tabellen, Diagrammen und Überschriften. Im Fließtext sind natürliche Wörter erlaubt, solange klar bleibt, was gemeint ist: „es fehlen“, „das Loch“, „Forderung“.

| Nicht mehr | Immer | Englisch |
|---|---|---|
| günstige, mittlere, ungünstige Auslegung | Rechnung mit niedrigen, mittleren, hohen Kosten | low, central, high estimate |
| Lücke (Geld) | Fehlbetrag | gap |
| Lücke (fehlende Angabe) | Lücke | missing information |
| Defizit | Minus | deficit |
| Staatsfinanzen, Haushaltslage | Staatskasse | public finances |
| Grundlinie | ohne Programm | without the AfD's plans |
| Wirtschaftsleistung | bleibt, beim ersten Mal erklärt: alles, was das Land in einem Jahr erwirtschaftet | economic output |
| Lauf, Rechenlauf | Variante, beim ersten Mal erklärt | scenario |
| Posten, Maßnahme, Vorhaben | Forderung | pledge |
| offenes Vorhaben | Forderung ohne Zahl | pledge without a figure |
| Wahlprogramm | bleibt | manifesto |
| Grundfreibetrag | steuerfreier Betrag (Grundfreibetrag) | tax-free allowance |
| Rentenniveau | Rente von gut 70 % des letzten Nettoeinkommens | pension of about 70% of final take-home pay |
| Bürgergeld | bleibt | Bürgergeld (basic income support) |
| Grundsicherung | bleibt | Grundsicherung (basic security benefit) |
| Ersatzdienst | bleibt | substitute service |

Im Code und in den Tabellen bleiben die alten Spaltennamen `guenstig`, `mittel` und `unguenstig`.

## Englische Fassung
Jede Seite außer Klartext gibt es auf Deutsch und Englisch, mit denselben Zahlen aus derselben Rechnung.

| Text | Datei |
|---|---|
| Artikel | `rechnung/artikel_text.en.html` |
| Klartext, sehr einfache Sprache, nur Deutsch | `rechnung/klartext_vorlage.html` |
| Die anderen drei Seiten | `rechnung/<seite>.en.json`, Paare aus deutschem und englischem Text |
| Texte aus den Tabellen | `parteien/<partei>/englisch.csv` |

Ändert sich ein deutscher Text, meldet der Bau oder `pruefen.py` die Stelle. Dann gehört die Übersetzung in denselben Vorschlag. Titel von Quellen bleiben deutsch, damit man sie findet.
