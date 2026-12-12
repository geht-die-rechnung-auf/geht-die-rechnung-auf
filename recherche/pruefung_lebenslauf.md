# Rechnung C: ein Leben. Quellen, Annahmen, Prüfung
Stand: 12.12.2026. Code: `rechnung/modell_c.py`, Daten: `gemeinsam/gesundheit_alter.csv`.

Abkürzungen: IW Institut der deutschen Wirtschaft. IAB Institut für Arbeitsmarkt- und Berufsforschung. BAS Bundesamt für Soziale Sicherung. BMF Bundesministerium der Finanzen. ZEW Zentrum für Europäische Wirtschaftsforschung. Drs. Bundestags-Drucksache.

**Frage:** Was kostet und bringt ein Erwachsener, der mit 27 nach Deutschland flieht, die Staatskasse bis zum Lebensende? Nur die Person selbst, ohne ihre Kinder. Preise 2025, ohne Abzinsung.

## Ergebnis, Tausend Euro
| Verlauf ab Jahr 10 | Leben, nur die Person | mit Straßen, Polizei, Verwaltung | Gewerbe- und Körperschaftsteuer zusätzlich, rechnerisch |
|---|---|---|---|
| bleibt auf dem Stand nach 9 Jahren | -294 | -440 | 35 |
| holt auf wie Einheimische ohne Berufsabschluss | -133 bis -18 | -279 bis -163 | 42 bis 52 |
| holt auf wie Einheimische mit Berufsabschluss | +89 bis +160 | -56 bis +14 | 57 bis 64 |

Die Seite rundet auf 10.000 Euro, die Gewerbe- und Körperschaftsteuer auf 5.000. Sie ist ein Durchschnitt je Euro Lohn: Gewinne entstehen auch durch Kapital, andererseits fehlen Einkommensteuer der Inhaber und Steuern auf Ausschüttungen. Welcher Verlauf eintritt, ist offen. Nach den Daten liegt ein Verlauf zwischen den ersten beiden am nächsten.

## Quellen
| Größe | Quelle |
|---|---|
| Arbeit, Lohn, Bürgergeld der 2015 Gekommenen, Jahre 1 bis 9 | [IAB-Kurzbericht 17/2025](https://doku.iab.de/kurzber/2025/kb2025-17.pdf), S. 2 bis 5, Abb. A1 und A2 |
| Arbeit, Lohn, Leistungen Einheimischer, Beitragssätze, Rente, Pflege, Verbrauchsteuer, allgemeine Kosten | [IW-Report 43/2026](https://www.iwkoeln.de/fileadmin/user_upload/Studien/Report/PDF/2026/IW-Report_2026-Fiskalische-Effekte-von-Kindern.pdf), S. 13 bis 33 |
| Gesundheitsausgaben nach Alter und Geschlecht, mit Krankengeld | [BAS, Ausgabenprofile 1996 bis 2024](https://www.bundesamtsozialesicherung.de/fileadmin/redaktion/Risikostrukturausgleich/Datenzusammenstellung_und_Auswertung/20260112_GKV_Altersausgabenprofile_1996-2024.xlsx), Blatt 2024, Euro je Versichertentag mal 365 |
| Asylbewerberleistungen 13.900 Euro je Person | 5,9 Mrd. Euro netto durch das Mittel aus 461.000 und 389.600 Empfängern, siehe `daten_zuwanderung.md` |
| Sprachkurs 4,58 Euro je Stunde | [Drs. 21/3320](https://dserver.bundestag.de/btd/21/033/2103320.pdf), S. 5 |
| Verwaltung des Bürgergelds | Drs. 21/6855, nur Bundesanteil |
| Vollzeitlöhne 2023 ohne und mit Berufsabschluss: 2.831 und 3.658 Euro | Bundesagentur für Arbeit, [über Presse](https://www.evangelisch.de/inhalte/232064/22-07-2024/vollzeitbeschaeftigte-verdienten-2023-deutlich-mehr), zweite Hand |
| Gewerbesteuer 2025: 76,4 Mrd. Euro | [Statistisches Bundesamt](https://www.destatis.de/DE/Themen/Staat/Steuern/Steuereinnahmen/_inhalt.html) |
| Körperschaftsteuer 2025: 39,164 Mrd. Euro | [BMF-Monatsbericht Januar 2026](https://www.bundesfinanzministerium.de/Monatsberichte/Ausgabe/2026/01/Inhalte/Kapitel-3-Wirtschafts-und-Finanzlage/3-2-steuereinnahmen-dezember-2025.html) |
| Bruttolöhne 2025: 2.032,072 Mrd. Euro | [Statistisches Bundesamt](https://www.destatis.de/DE/Themen/Wirtschaft/Volkswirtschaftliche-Gesamtrechnungen-Inlandsprodukt/Tabellen/bip-einkommensverteilung.html) |

## Annahmen
- Alles ab Jahr 10. Angleichung an Einheimische ohne Abschluss bis zum 15. Jahr nach Ankunft, mit Berufsabschluss bis zum 20. Jahr.
- Zielwert beim Lohn: zwei Fassungen, weil die Quellen verschieden messen (IW-Befragung oder Abstand bei der Bundesagentur). Das ergibt die Spannen.
- Grundsicherung im Alter füllt die Lücke ganz, halb oder gar nicht, je nach Verlauf.
- Der Lohn steigt zwischen Jahr 1 und 8 in gerader Linie. Das IAB nennt nur Anfang und Ende.
- Jahr 1 und 2: Wer nicht arbeitet, bekommt Leistungen.
- 700 Stunden Sprachkurs für alle. Umfang aus der Integrationskursverordnung, nicht im Original nachgelesen. Berufssprachkurse fehlen.
- Minijob-Anteile sind zum Teil aus einer Abbildung abgemessen. Kinderzeiten bei der Rente wie beim IW.

## Was fehlt und wie viel es ausmachen kann
Wirkung auf die Summe im mittleren Verlauf, Tausend Euro, aus der Gegenprüfung.

| Lücke | Wirkung |
|---|---|
| Ankunftsjahr vor dem ersten Beobachtungsjahr | bis -16 |
| Angehörige, die nachkommen und nie arbeiten | -92 je 10 % der Gruppe |
| Wegzug, 1 % im Jahr | +55, tatsächliche Quote unbekannt |
| Rentner, die im Ausland leben, 20 % | +30 |
| Geld in der Zukunft zählt weniger (1,5 % im Jahr) | +69 |
| Höherer oder niedrigerer Gesundheitsbedarf, 20 % | 54 in beide Richtungen |
| Kosten der Länder für die Erstaufnahme, Eingliederung in Arbeit | zusätzliche Kosten, nicht vollständig beziffert |
| Kinder und Enkel | nicht gerechnet |
| Höhere Löhne anderer, fehlende Arbeitskräfte | für Deutschland keine Zahl gefunden |

## Prüfung
- Probe an Einheimischen: Beiträge und Verbrauchsteuern treffen das IW auf 3 %, Einkommensteuer auf 8 %, Rentenpunkte auf 7 % (`test_modell_c.py`).
- Ein zweiter KI-Prüfer hat den mittleren Verlauf mit eigenem Skript nachgerechnet, ohne den Code vorher im Detail zu lesen. Seine Pflichtkorrekturen sind eingearbeitet, bis auf das Ankunftsjahr und die Eichung der Gesundheitskosten (rund -20).
- „Im Durchschnitt nach 7 bis 9 Jahren im Jahr im Plus“ hält. Frauen sind im Jahr 9 noch im Minus, rund 4.400 Euro ohne allgemeine Kosten.
- Nicht haltbar sind „Geflüchtete rechnen sich“ und „Geflüchtete sind immer ein Verlustgeschäft“.

## Vergleich mit einer fertigen Studie
[Bonin 2016](https://www.boell.de/sites/default/files/160427_bb_teilhabe_holger_bonin.pdf), gerechnet am ZEW für die Heinrich-Böll-Stiftung, die den Grünen nahesteht, rechnet Kinder und Enkel mit. Gleich ist die Kernaussage: Es hängt vor allem davon ab, wie viele so gut verdienen wie Einheimische mit Berufsausbildung. Ihr günstiger Fall kippt ebenfalls nach rund 8 Jahren ins Plus. Andere Fälle kippen später oder nie, weil dort die Aufnahmekosten langsamer sinken. Text und Abbildung der Studie passen an einer Stelle nicht zusammen (119 Mrd. Euro im Text, rund 159 aus der Kurve), deshalb nutzen wir ihre Zahlen nicht.

## Letzte Prüfung vor der Veröffentlichung
Ein weiterer KI-Prüfer hat Gewinnsteuern, Texte und englische Fassung geprüft. Fünf Textkorrekturen sind eingearbeitet. Dabei fiel auf, dass unsere ältere Kind-Kurve das Leben bis 84 streckte. Der IW-Report rechnet mit 81 Jahren und Rente ab 67 (S. 13). `modell_b.py` ist korrigiert, Summen und gerundete Aussagen bleiben gleich, der Höchststand liegt jetzt bei 66 statt 65 Jahren.
