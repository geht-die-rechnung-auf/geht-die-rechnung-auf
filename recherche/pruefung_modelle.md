> Bericht zur Fassung vor der Korrektur. Eingearbeitet sind Grundfreibetrag, Alterung der Rente, Zufallsziehung, Eichung und Zuwanderung. Offen ist die Überschneidung bei T05.

# Prüfung der Rechenmodelle A und B
Stand: 12.12.2026. Keine Hausregeln gefunden, allgemeiner Maßstab. Prüfobjekte nicht geändert, keine Freigabe. Einzelwerte der Maßnahmen wurden nicht erneut geprüft.

Abkürzungen: BIP Bruttoinlandsprodukt (Wirtschaftsleistung). IW Institut der deutschen Wirtschaft. IAB Institut für Arbeitsmarkt- und Berufsforschung. SGB II Sozialgesetzbuch, zweites Buch (Bürgergeld). S2 Tragfähigkeitslücke, ein dauerhafter Durchschnittswert über unendliche Zeit. T- und T+ ungünstige und günstige Variante des 6. Tragfähigkeitsberichts.

## URTEIL
| Teil | Urteil |
|---|---|
| **Modell A** | **BELASTBAR MIT AUFLAGEN.** Rechenkern unabhängig nachgebaut, gleiche Werte. Die offenen Punkte verschieben die Lücke 2036 (211) auf grob 190 bis 225, das Bild bleibt. |
| **Modell B, Rente** | **MIT AUFLAGEN.** 2050 und 2070 halten als Größenordnung, 2036 ist zu hoch. |
| **Modell B, Kinder** | **MIT AUFLAGEN.** Rund 40 Jahre hält. Die 20 % halten nur als Wenn-dann-Aussage mit Spanne. |
| **Modell B, Zuwanderung** | **NICHT BELASTBAR** in der jetzigen Form. Formel und Vorzeichen stimmen, aber Eichsumme doppelt gezählt, Werding falsch verglichen, Integration 45 Jahre eingefroren. |
| **Modell B, Schutzsuchende** | **MIT AUFLAGEN.** Nur als Teilvergleich mit Spanne 6 bis 8 und 10 bis 37 Jahre. |

Wiederholung: Beide Skripte liefern bytegleich `ergebnis_a.json` und `ergebnis_b.json`. Alle 14 Tests laufen.

## A1. Rechenfehler (eindeutig falsch, Korrektur nötig)
**F1. Eichung zählt Ausgaben doppelt** (`modell_b.py:21`, `:139-140`, `:133`, `:143`). Das Modell addiert die sechs Bereiche. Der Bericht zieht Zahlungen zwischen den Kassen ab, ausdrücklich "um Doppelzählungen zu vermeiden" (Drs. 20/11235, Abschnitt 4.7, Tabelle 9). Die richtige Zeile "Summe" steht in `ausgaben_amtlich.csv`, wird aber nicht benutzt.

| Anstieg ab 2025 in Punkten | Summe der Teile (Modell "amtlich") | Amtliche Summe | Modellwert |
|---|---:|---:|---:|
| T- 2035 | 3,4 | **3,0** | 4,8 |
| T- 2050 | 6,6 | **5,6** | 6,1 |
| T- 2070 | 10,2 | **8,8** | 9,3 |
| T+ 2035 | 1,7 | **1,8** | 3,9 |
| T+ 2070 | 3,8 | **3,5** | 4,4 |

Wirkung: Zuwanderung null statt 250.000 bei voller Integration 2070 sinkt von 4,8 auf grob 4,1 bis 4,5. Das ist eine Skalierung, keine neue Eichung. Die anderen Fälle: 1,9 auf rund 1,6 und -0,5 auf rund -0,6.

**F2. Vergleich mit Werding ist falsch gestellt** (`modell_b.py:160`, `test_modell_b.py`, Test `zuwanderung_nahe_werding`). Zwei Fehler:
- 2,46 ist die Differenz der S2-Lücke, kein Jahreswert. Werding nennt den Jahreswert selbst: 2035 30,5 gegen 29,8, 2070 35,3 gegen 32,4, also **0,7 und 2,9**.
- Das Modell vergleicht mit voller Integration. Werding rechnet mit dem Durchschnitt früherer Zuwanderer: niedrigere Löhne, mehr Arbeitslosigkeit, Rückstand bleibt dauerhaft.

| 150.000 gegen 350.000 | Werding | Modell, volle Integration | Modell, "wie alle Ausländer heute" |
|---|---:|---:|---:|
| 2035 | 0,7 | 0,65 | 0,38 |
| 2070 | 2,9 | 2,97 | **1,30** |

Bei gleicher Annahme liegt das Modell also bei weniger als der Hälfte. Die Übereinstimmung 2,97 zu 2,9 kommt zustande, weil im Modell Zugewanderte wie der Durchschnitt aller arbeiten. Sie ist keine Bestätigung.

**F3. Einkommensteuerreform 2027 doppelt in A** (`korrekturen.csv`, Zeile S02; `grundlinie.csv`). Die Projektion des Stabilitätsrats enthält den "Entwurf eines Einkommensteuerreformgesetzes 2027" (Drs. 21/9010, Seite 21). Der Grundfreibetrag von 12.900 Euro steckt also in der Grundlinie, S02 rechnet aber gegen 12.348 Euro. Laut `pruefung_massnahmen.md` Abschnitt 5 wären es dann -17 bis -19 statt -22,9.
- Wirkung: Lücke 2036 sinkt von 211 auf **206 bis 208**, Schuldenquote von 136,0 auf rund 135 %. Das Modell rechnet hier zulasten des Programms.
- T05 (Tarifeckwerte, -28) überschneidet sich vermutlich ebenfalls. Höhe offen, weil die Eckwerte des Entwurfs hier nicht vorlagen.
- Dieselbe Fundstelle stützt die Entscheidung S03 = 0: Ein Ausgleich ist in der Grundlinie enthalten.

**F4. Kleiner Zugfehler im Zufallsteil** (`modell_a.py:107`). Das erste und letzte Jahr der Geschichte (1997 und 2025, beide schwach) werden nur halb so oft gezogen. Das Wachstum liegt dadurch im Schnitt 0,06 Punkte je Jahr zu hoch. Der Mittelwert der Grundlinie ist 93,3 statt rund 94,1 %, beim Programm 135,2 statt rund 136,3 %. Korrektur: Start über alle Jahre ziehen und am Ende umbrechen. Wirkung unter 1,5 Punkten, der Abstand bleibt gleich (41,6 gegen 41,7).

## A2. Anfechtbare Annahmen
**F5. Rente: Altenquotient ist zu grob** (`modell_b.py:149`).
- **Basis geklärt.** R01 nutzt die Rentenausgaben **2025** (379,4) und vergleicht mit dem Rentenniveau von **2040** (46,4 %). R02 ist ebenfalls auf 2025 bezogen. Mengen sind also nicht auf später hochgerechnet. Eine Skalierung mit der Alterung zählt **nicht doppelt**. `pruefung_massnahmen.md` sagt selbst, der Wert sei deshalb "eher niedrig".
- **Skalierung zu hoch.** Personen ab 67 je Person von 20 bis 66 steigen 2025 bis 2036 um 32 %. 2025 liegt die Altersgrenze aber noch unter 67, und mehr Ältere arbeiten. Rentner je Beitragszahler laut EU Ageing Report (Deutschland, Seite 259) steigen nur um **17 %**.
- Gegenprobe: In T- steigen die Rentenausgaben bis 2035 um 12,5 %, bei sinkendem Rentenniveau. Das passt zu 17 %, nicht zu 32 %.

| Mittlere Lesart, % des BIP | Modell | mit Rentnern je Beitragszahler | dazu weiter sinkendes Niveau nach 2040 (eigene Schätzung) |
|---|---:|---:|---:|
| 2036 | 2,3 | **2,0** | entfällt |
| 2050 | 3,5 | 3,3 | 3,7 |
| 2070 | 4,0 | 3,5 | 4,1 |

2050 und 2070 halten, weil sich zwei Vereinfachungen aufheben. Das muss im Text stehen. Spanne der Lesarten 2070: 2,2 bis 5,9.

**Welcher Wert gehört in A?** Ohne Alterung sind es 78,7. Das Modell B ergibt 103,7 in Werten von 2025. Die genannten 106 entstehen nur mit dem BIP von 2026. Richtig ist rund **92** (Faktor 1,17 im Jahr 2036, Band 88 bis 104). Die Lücke steigt dann von 211 auf **224**, die Schuldenquote von 136,0 auf **137,2 %**. Zusammen mit F3 heben sich die Korrekturen fast auf: rund **220** und **136,2 %**.

**F6. Integration 45 Jahre eingefroren** (`modell_b.py:31-35`, `:81`). Der Unterschied 2070 umfasst 15,1 Mio. Menschen. Geburten sind darin kumuliert mit rund 4,3 Mio. enthalten. Auch diese Kinder erhalten im Modell dauerhaft die heutige Arbeits- und Bürgergeldquote von Ausländern oder Asylherkunftsländern. Der dritte Fall unterstellt zudem, dass die **gesamte** Nettozuwanderung so verläuft. Wirkung 2070, Originalformel:

| Änderung | alle Ausländer (1,9) | Asylherkunftsländer (-0,5) |
|---|---:|---:|
| Rückstand halbiert sich | 3,2 | 1,9 |
| Lohn 0,75 statt 0,85 / 0,95 statt 0,85 | 1,3 / 2,6 | entfällt |
| Renten folgen dem niedrigeren Lohn | 2,1 | -0,2 |
| Kosten je Kopf: allgemeine Leistungen und Gesundheit unter 67 (Annahme 8,75 % des BIP) | 1,6 | -1,2 |
| Grundsicherung nicht über die Alterung | 1,5 | -0,7 |

**Das Vorzeichen im dritten Fall ist nicht gesichert.** Die Fehler wirken in beide Richtungen: Eingefrorene Integration und volle Renten belasten die Zuwanderung zu stark, fehlende Kosten je Kopf entlasten sie.

**F7. Grundsicherung: Überschneidung, aber keine klare Doppelzählung** (`modell_b.py:82-84`). Der Zuschlag nutzt nur die Abweichung von 8,1 %, das ist richtig, ebenso das Vorzeichen. Die Elastizität (0,99 am Altenquotienten) schreibt der Zuwanderung aber zugleich eine Entlastung bei der Grundsicherung zu: 0,7 Punkte bei voller Integration, 0,4 und 0,2 in den anderen Fällen. Inhaltlich ist das kaum begründet, weil in der Tabelle auch Arbeitslosengeld und Bürgergeld stecken. Die Werte fallen dadurch zugunsten der Zuwanderung um diese Beträge zu hoch aus.

**F8. Wertebereich verlassen.** Geeicht ist bis zu einem Altenquotienten von 0,56. Zuwanderung null ergibt 0,63. Der Fall ist eine Verlängerung über die Eichung hinaus.

**F9. Kinder: Schwelle von 20 % ist sehr empfindlich** (`modell_b.py:152-155`). Formel richtig.

| Annahme | Kosten je Geburt | Nötiger Anstieg | mit allgemeinen Staatsausgaben |
|---|---:|---:|---:|
| S16 und F01 günstig | 28.500 | **10 %** | 52 % |
| mittel | 50.900 | **20 %** | 158 % |
| ungünstig | 106.400 | **54 %** | nie |
| mittel, dazu Spardepot (R06) | 68.300 | 29 % | 461 % |
| mittel, dazu Spardepot und Familiensplitting (S04) | 101.100 | 50 % | nie |
| mittel, Zins 0,5 / 1,0 Punkte über Wachstum | 50.900 | 31 % / 57 % | nicht gerechnet |

- Das Alter wird in beiden Fassungen gezeigt (40 und 44), die Schwelle nur in der günstigen. Das ist uneinheitlich.
- Spardepot und Splitting fehlen. Das begünstigt das Programm. Beide haben allerdings auch andere Zwecke.
- **Keine Doppelzählung** mit den Programmkosten: Elterngeld und Kita stecken in der IW-Bilanz, F01 ist um beide bereinigt.
- Gerechnet wird mit dem Durchschnittskind. Ob zusätzliche Kinder gleich abschneiden, ist offen. Die IW-Werte reichen von -377.100 bis +943.000 Euro je Bildungsweg. Steuern auf Unternehmensgewinne fehlen beim IW, das wirkt zugunsten der Kinder.

**F10. Kinder: Verteilung über das Alter** (`modell_b.py:27`). Die Summen stimmen mit Abb. 5-5 und Tab. 5-2 überein. Alter 40 ist stabil gegen Ende der Arbeit mit 66 und gegen die Verteilung der Elternkosten. Steigen die Abgaben erst bis 40 auf ihr volles Niveau (Annahme: Start bei 35 %), wird es 43, mit allgemeinen Ausgaben 47. Werden die Programmkosten je Geburt dazugezählt, sind es 42 und 46. Das IW rechnet mit 81 Lebensjahren, das Modell verteilt auf 85. Das ändert die 44 nicht.

**F11. Schutzsuchende: 6 Jahre liegt auf der Kante** (`modell_b.py:38-39`, `:115-125`). Nötig sind 47,7 % in Arbeit, im Jahr 6 sind es 48 %. Schon 2 % weniger Lohn ergeben Jahr 7.

| Änderung | laufend | aufsummiert |
|---|---:|---:|
| Modell | 6 | 14 |
| Lohn minus 10 % / plus 10 % | 7 / 6 | 16 / 12 |
| Leistung plus 10 % / minus 20 % | 7 / 6 | 16 / 10 |
| Bürgergeld mit Gesundheit (10.321) ab Jahr 4 | 6 | 11 |
| Gesundheitskosten der Beschäftigten 2.840 / 4.733 Euro | 7 / 8 | 20 / 32 |
| Umsatzsteuer weglassen | 7 | 18 |
| Rentenbeiträge nicht als Gewinn zählen | 8 | 37 |

Der Vergleich ist nicht gleich gebaut: Umsatzsteuer zählt nur bei Beschäftigten, Gesundheit nur bei Leistungsbeziehern. Kinder, Schule, Kurse und spätere Renten fehlen. Andererseits bekommt jeder ohne Arbeit die volle Leistung, und Steuern auf Gewinne fehlen. Die Quoten gelten für 18 bis 64 Jahre und den Jahrgang 2015.

**F12. Weitere Annahmen in A**
- Alle Posten wachsen mit dem BIP (`modell_a.py:83`). Feste Eurobeträge tun das nicht. Bleiben nur Prämie und Spardepot fest, sind es 206 statt 211. Bleiben auch Grundfreibetrag, Sparerpauschbetrag, CO2-Preis und Energiesteuer fest, sind es 189 und 132,8 %.
- Rückfluss durch Wachstum (17,7 %) wirkt sofort, das BIP im Nenner bleibt aber gleich (`modell_a.py:52`). Mit passendem BIP wären es rund 134 statt 136 %. Ohne jeden Rückfluss wären es 243 und 143,6 %.
- Die Grundlinie nach 2030 enthält keine weitere Alterung. Amtlich sind das 2030 bis 2035 0,7 (T+) bis 1,3 Punkte (T-). Im geltenden Recht tragen höhere Beiträge einen Teil. Die Grundlinie ist daher eher zu günstig.
- S05 hat in der günstigen Lesart keinen Verlauf (`massnahmen_geprueft.py:45`). Vertretbar, aber zu nennen: Dort fehlen 2027 bis 2031 zusammen rund 40.

## A3. Darstellungsfragen
- **D1. Preisstände gemischt** (`seite_vorlage.html:45` und `:120`). Die Lücke von 211 steht in Werten von 2025, die Zinsen von 311 gegen 181 sind Euro des Jahres 2036. Gleich gerechnet: Lücke 293 in Euro von 2036, oder Zinsen 224 gegen 130 in Werten von 2025. Am besten: Zinsen 4,9 % gegen 2,9 % des BIP.
- **D2.** "Gegenprobe an T+" verschweigt, dass das Modell 2035 rund doppelt so viel zeigt wie die amtliche Summe (3,9 gegen 1,8). T+ stammt außerdem aus demselben Gutachten und ist keine unabhängige Quelle.
- **D3.** Raffelhüschen kommt zum umgekehrten Vorzeichen (Lücke ohne Zuwanderung 149,7 Punkte kleiner). Das muss neben den eigenen Werten stehen.
- **D4.** 301.900 Euro sind nicht abgezinst. Das IW begründet das mit Zins gleich Wachstum (Seite 12). Es muss genannt werden, weil 1 Punkt mehr die Bilanz auf 141.100 Euro senkt.

## EINZELQUELLEN-REGISTER
| Zahl | Quelle | Urteil |
|---|---|---|
| Kind 301.900 und 83.100 | IW-Report 43/2026 | HÄLT (single), arbeitgebernahes Institut, nennen |
| Arbeitsquoten Schutzsuchender | IAB 17/2025 | HÄLT (single) |
| 13.871 Euro Leistung | Sekundärquelle, Wert 2024 | NACHRECHERCHIEREN |
| 15.208 Euro Abgaben | eigene Herleitung, drei Annahmen | nur mit Band |
| Ausgabenpfade T- und T+, Werding | ein Modell (SIM.21) | zusammen eine Quelle |

## ANNAHMEN-REGISTER
| Annahme | gekennzeichnet | Band | ersetzt durch |
|---|---|---|---|
| Lohn aller Ausländer 0,85 | ja | 0,75 bis 0,95 | Entgeltstatistik der Bundesagentur |
| Integration bleibt konstant | **nein** | 0 bis halbe Annäherung | Quoten nach Aufenthaltsdauer und Geburtsland |
| Abgaben gleichmäßig von 22 bis 65 | ja | Ausgleich 40 bis 43 | Altersprofil des IW |
| Zinsaufschlag 3 Basispunkte | ja | 0 ergibt 132,8 % | Studienband |
| Anlauf Rente 15 Jahre | ja | fehlt | keine Messung möglich |

## FREIGEGEBENE PRÜFPUNKTE (HÄLT)
Alle 22 Korrekturzeilen richtig übernommen, Summen -102,0 / -281,8 / -472,5. S05-Verlauf folgt dem Gesetz. Zins- und Schuldenformel, Zinseszins, Sondereffekte: eigener Nachbau identisch (94,1 / 106,6 / 136,0 / 169,1 %). Selbstfinanzierung nur auf Steuern. Gleiche Zufallszüge für Grundlinie und Programm. Nullzinsgrenze ohne Wirkung. Startwert ändert den Mittelwert um höchstens 0,7 Punkte. Grundlinie trifft 78 ¼ % im Jahr 2030. Tabellen 3, 7, 8, 9 und IW-Werte stimmen mit dem Original. Kein Ausgleich der Familienleistungen bis 2070: gilt in jedem geprüften Fall, selbst bei 50 % mehr Geburten.

## OFFEN
Eckwerte und Volumen der Drs. 21/8235 (Überschneidung T05). Keine Neueichung auf die amtliche Summe gerechnet, nur skaliert. Amtliches Rentenniveau nach 2040. Destatis-Tabellen nicht Zelle für Zelle verglichen. Tabellen 4 bis 6 nur über die Endwerte im Text.

Quellen: Drs. 20/11235, Drs. 21/9010, IW-Report 43/2026, Werding 2025, EU Ageing Report 2024, lokal gelesen. Eigene Rechnungen: `pruef_modelle/a.py`, `b.py`, `c.py`, nicht enthalten.
