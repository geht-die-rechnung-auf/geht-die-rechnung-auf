# Sprache: ein Wort für eine Sache
Gilt für alle Seiten und Berichte. Wer ein Wort ändert, ändert es überall.

1. Kurze Sätze, ein Gedanke je Satz. Zuerst die Aussage, dann die Erklärung.
2. Alltagswörter. Fachwörter nur, wenn es nicht anders geht, und dann sofort erklärt.
3. Große Zahlen greifbar machen: je Einwohner, je 100 Euro, im Vergleich zu etwas Bekanntem.
4. Beschreiben, nicht werten.
5. Deutsch und Englisch sagen dasselbe, mit denselben Vorbehalten.

## Feste Wörter
| Nicht mehr | Immer | Englisch |
|---|---|---|
| günstige, mittlere, ungünstige Auslegung | Rechnung mit niedrigen, mittleren, hohen Kosten | low, medium, high cost calculation |
| Lücke (Geld) | Fehlbetrag | shortfall |
| Lücke (fehlende Angabe) | Lücke | gap |
| Defizit | Minus | deficit |
| Staatsfinanzen, Haushaltslage | Staatskasse | public finances |
| Grundlinie | ohne Programm | without the programme |
| Wirtschaftsleistung | bleibt, beim ersten Mal erklärt: alles, was das Land in einem Jahr erwirtschaftet | economic output |
| Lauf, Rechenlauf | Variante, beim ersten Mal erklärt | version |
| gegensteuern | etwas dagegen tun | act against it |
| Posten, Maßnahme | Vorhaben | plan |
| offenes Vorhaben | Vorhaben ohne Zahl | plan without a figure |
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
