> Erste Fassung der Tabelle mit Rechenwegen und Quellen. Gültig sind die Werte aus `massnahmen_geprueft.csv`, also nach den Korrekturen in `korrekturen.csv`.

# Maßnahmentabelle zum AfD-Bundestagswahlprogramm 2025

Stand: 12.12.2026. Grundlage ist `plan_staatsmodell.md`. Alle Beträge in Mrd. Euro pro Jahr im Endausbau, bezogen auf 2025. Minus verschlechtert den Saldo des Gesamtstaats, Plus verbessert ihn. "Günstig" heißt günstig für den Haushalt, nicht für die Bürger. Diese Datei wertet nicht.

**Noch nicht unabhängig geprüft.**

Dateien: `massnahmen.csv` (eine Zeile je Posten, mit ausgeschriebener Formel je Lesart) und `massnahmen_summen.py` (rechnet jede Formel und alle Summen nach).

Abkürzungen:
- DIW: Deutsches Institut für Wirtschaftsforschung. IW: Institut der deutschen Wirtschaft. ifo: Institut für Wirtschaftsforschung in München. IAB: Institut für Arbeitsmarkt- und Berufsforschung. ZEW: Leibniz-Zentrum für Europäische Wirtschaftsforschung.
- EEG: Erneuerbare-Energien-Gesetz. GKV: gesetzliche Krankenversicherung. BAföG: Ausbildungsförderung für Schüler und Studierende. SGB II: Sozialgesetzbuch, zweites Buch, also Bürgergeld.
- ODA: Official Development Assistance, öffentliche Entwicklungsausgaben.
- GG: Grundgesetz. EMRK: Europäische Menschenrechtskonvention. BVerfG: Bundesverfassungsgericht. VO und RL: Verordnung und Richtlinie der EU. EWR: Europäischer Wirtschaftsraum.
- BMF: Bundesfinanzministerium. Drs.: Bundestagsdrucksache. PD: Pressemitteilung des Statistischen Bundesamts (Destatis).

## 1. Ergebnis

```
Eingabe: massnahmen.csv, 77 Zeilen, SHA-256 059deebe152e88ad
Mrd. Euro pro Jahr, Endausbau                  guenstig     mittel unguenstig
Summe Klasse A                                   -169.3     -182.6     -223.8
Summe Klasse A und B                             -172.8     -292.8     -506.6

Nach Bereich (A und B)
  Steuerpaket DIW                                -167.8     -181.2     -222.4
  Steuern außerhalb DIW                            -5.2       -9.4      -38.4
  Rente                                           -77.0     -118.2     -188.1
  Familie                                         -14.2      -27.9      -64.4
  Familie und Wohnen                                0.8        0.0       -3.0
  Arbeit                                            4.6        2.0        0.3
  Verteidigung                                     -1.4       -8.0      -14.0
  Klima und Energie                                40.0       24.5       13.9
  EU und Entwicklung                               20.7       13.1        5.6
  Staat und Medien                                  9.4        8.6        5.2
  Zuwanderung                                       8.7        2.9       -0.4
  Bürgergeld                                        8.7        0.7       -0.9

  davon Verbesserungen                            109.0       68.3       41.4
  davon Verschlechterungen                       -281.8     -361.2     -548.1
Eigene Zeile: Selbstfinanzierung Steuern           28.7       32.1       42.0
A und B mit Selbstfinanzierung                   -144.0     -260.8     -464.6

Acht größte Posten nach Betrag der Mitte
  R01 Rentenniveau gut 70 % des letzten Net       -60.3      -94.7     -152.8
  F01 Betreuungsgehalt bis zum 3. Geburtsta       -14.2      -27.9      -64.4
  S02 Grundfreibetrag 15.000 Euro                 -24.0      -24.0      -62.9
  S14 CO2-Bepreisung beenden (EU und nation       -21.4      -22.1      -22.1
  S05 Unternehmensteuern senken (DIW: Körpe       -21.6      -21.6      -21.6
  S04 Familiensplitting ohne Obergrenze           -21.0      -21.0      -21.0
  S15 Energie- und Stromsteuer auf EU-Minim       -20.5      -20.5      -20.5
  K02 Klimaförderung im Klima- und Transfor        23.5       17.4       10.4

Klasse C, nicht summiert: 33 Posten
Verschiebungen: 6 Posten, jede bezifferte in Summe null
Prüfungen: alle bestanden
```

**Die Spalten "günstig" und "ungünstig" sind Extremfälle.** Sie unterstellen, dass jede einzelne Lesart zugleich günstig oder zugleich ungünstig ausfällt. Das ist kein wahrscheinlicher Bereich. Das Modell soll die Posten einzeln variieren.

Weitere Grenzen der Summe:
- 33 Posten der Klasse C fehlen. Darunter sind Kosten (Pflege, Krankenhäuser, Witwenrente) und Einsparungen (Nichtregierungsorganisationen, Öffentlichkeitsarbeit). Die Summe ist also in beide Richtungen unvollständig.
- Endausbau heißt: Alle Posten wirken voll. Das ist nie im selben Jahr der Fall. Die Rente braucht viele Jahre, das Spardepot 18, die Energieförderung 20.
- Werte beziehen sich auf das Recht von 2025. Einige Forderungen sind seither ganz oder teilweise Gesetz. Im Modell darf derselbe Betrag nicht auch in der Grundlinie stehen. Betroffen: S02, S05, S13, T01, T04. Beträge dazu sind nur teilweise belegt.

## 2. Auslegungsregeln

1. **Güteklasse A:** veröffentlichte Schätzung eines Instituts zu genau dieser Forderung oder amtlicher Ist-Wert, der direkt passt. **B:** eigene Rechnung Menge mal Preis mit belegten Mengen und gekennzeichneten Annahmen. **C:** nicht bezifferbar, nur Liste. Die Klasse gilt für den mittleren Wert. Randwerte bei Klasse A können eigene Annahmen enthalten (S02, S13).
2. **Steuerpaket:** Die Mitte ist immer der DIW-Wert. Die 16 Teile ergeben minus 181,2.
3. **"Drastisch":** 75, 50 und 25 % Kürzung (günstig, mittel, ungünstig). Eigene Regel, das Programm nennt keine Zahl.
4. **"Deutlich":** 50, 30 und 10 %. Eigene Regel.
5. **"Abschaffen" und "beenden":** 100 %, aber zugesagte Zahlungen laufen weiter, wenn das Programm es sagt (EEG, S. 41).
6. **Rechtliche Hürden** senken keinen Wert. Sie stehen als Merkmal daneben. Ausnahmen mit Vollzugsquote: ASY1 bis ASY3, weil dort die tatsächliche Ausreise zählt, und BG1, weil das Existenzminimum die Leistungshöhe selbst bestimmt.
7. **Anlaufzeit:** Steuern 1 bis 2 Jahre, Ausgabenprogramme 3 bis 5 Jahre, jeweils gleichmäßig. Längere Zeiten nur, wenn der Posten von selbst wächst. Für das Rentenniveau nennt das Programm ein "ferneres Ziel" (S. 17). Angesetzt sind 15 Jahre, das ist Annahme.
8. **Kassensicht:** Gerechnet wird der jährliche Saldo. Spätere Rentenansprüche, Bildungserträge und Wachstum gehören in Rechnung B.
9. **Verlorene Wirtschaftsleistung** ist keine Haushaltszahl. Sie steht nur als Merkposten daneben. Die 690 Mrd. Euro des IW zum EU-Austritt fließen nirgends ein.

## 3. Tabelle

| ID | Seite | Posten | Ebene | Klasse | günstig | mittel | ungünstig | Anlauf (Jahre) | Rechtliche Hürde | Überschneidung |
|---|---|---|---|---|---:|---:|---:|---:|---|---|
| S01 | 14, 57 | Solidaritätszuschlag abschaffen | Bund | A | -12,5 | -12,5 | -12,5 | 2 | keine | keine |
| S02 | 58 | Grundfreibetrag 15.000 Euro | Bund, Länder, Kommunen | A | -24,0 | -24,0 | -62,9 | 2 | keine | S03, S04 |
| S03 | 58 | Tarif an die Inflation binden (Wirkung eines Jahres) | Bund, Länder, Kommunen | A | -5,5 | -5,5 | -5,5 | 2 | keine | S02 |
| S04 | 59 | Familiensplitting ohne Obergrenze | Bund, Länder, Kommunen | A | -21,0 | -21,0 | -21,0 | 2 | keine | S02 |
| S05 | 14, 58 | Unternehmensteuern senken (DIW: Körperschaftsteuer, Gesamtsatz 24 %) | Bund, Länder, Kommunen | A | -21,6 | -21,6 | -21,6 | 4 | keine | S07 |
| S06 | 60 | Sparerpauschbetrag, Teil 1.000 auf 2.000 Euro | Bund, Länder, Kommunen | A | -1,5 | -1,5 | -1,5 | 2 | keine | T02 schließt an, keine Doppelung |
| S07 | 56, 58 | Steuerrecht vereinfachen | Bund, Länder, Kommunen | A | 0,0 | -10,0 | -10,0 | 2 | keine | S05 |
| S08 | 36 | Grunderwerbsteuer für Selbstnutzer abschaffen | Länder | A | -6,5 | -6,5 | -6,5 | 2 | keine | keine |
| S09 | 36, 58 | Grundsteuer abschaffen | Kommunen | A | -16,2 | -16,2 | -16,2 | 2 | Art. 28, 106 GG | S10 |
| S10 | 58 | Kommunaler Zuschlag auf Einkommen- und Körperschaftsteuer als Ersatz | Kommunen | A | +16,2 | +16,2 | +16,2 | 2 | Art. 106 GG | S09 |
| S11 | 60 | Erbschaft- und Schenkungsteuer abschaffen | Länder | A | -10,1 | -10,1 | -10,1 | 2 | keine | keine |
| S12 | 36, 173 | Rundfunkbeitrag abschaffen (Einnahmeseite) | Länder | A | -8,7 | -9,0 | -9,0 | 2 | Rundfunkfreiheit Art. 5 GG, Staatsverträge der Länder | N01 (Ausgabenseite) |
| S13 | 14, 57 | Umsatzsteuer Gastronomie 7 % | Bund, Länder, Kommunen | A | -4,3 | -4,3 | -6,1 | 1 | keine | keine |
| S14 | 36, 57 | CO2-Bepreisung beenden (EU und national) | Bund | A | -21,4 | -22,1 | -22,1 | 2 | EU-Emissionshandel ist EU-Recht | K02 (Einnahmen speisen den Fonds) |
| S15 | 57 | Energie- und Stromsteuer auf EU-Minimum | Bund | A | -20,5 | -20,5 | -20,5 | 2 | keine | K02 (Entlastungen beim Strompreis) |
| S16 | 20, 147 | Willkommensprämie 20.000 Euro je Kind | Bund | A | -10,2 | -12,6 | -13,1 | 2 | Gleichbehandlung (Art. 3 GG, EU-Recht) | keine |
| T01 | 20 | Freibetrag 12.000 Euro für Rentner | Bund, Länder, Kommunen | B | -0,9 | -2,8 | -28,0 | 1 | Gleichbehandlung Art. 3 GG | S02 |
| T02 | 60 | Sparerpauschbetrag, Teil 2.000 auf 6.672 Euro | Bund, Länder, Kommunen | B | -2,0 | -3,9 | -7,0 | 1 | keine | S06 schließt an |
| T03 | 147 | Umsatzsteuer 7 % für Kinderbedarf | Bund, Länder, Kommunen | B | -0,1 | -0,7 | -1,3 | 1 | EU-Mehrwertsteuerrichtlinie, Katalog | keine |
| T04 | 46 | Luftverkehrsteuer abschaffen | Bund | A | -2,1 | -2,1 | -2,1 | 1 | keine | keine |
| R01 | 17, 18 | Rentenniveau gut 70 % des letzten Nettoeinkommens | Sozialversicherung, Bund | B | -60,3 | -94,7 | -152,8 | 15 | keine | R02, T01 |
| R02 | 18 | Abschlagsfreie Rente nach 45 Beitragsjahren ohne Altersgrenze | Sozialversicherung | B | -5,7 | -11,4 | -22,9 | 15 | keine | R01 (Mitte Ragnitz 100 Mrd. enthält beides) |
| R06 | 19 | Junior-Spardepot 100 Euro im Monat bis 18 | Bund | B | -11,1 | -12,1 | -12,5 | 18 | Gleichbehandlung EU-Recht | S16 (andere Leistung, gleiche Kinder) |
| F01 | 20, 147, 148 | Betreuungsgehalt bis zum 3. Geburtstag | Bund, Länder, Kommunen | B | -14,2 | -27,9 | -64,4 | 3 | Gesetzgebung Bund, Kita bei Ländern | Elterngeld ersetzt und abgezogen; BG1 |
| F04 | 37 | Wohngeld ausweiten statt sozialer Wohnungsbau | Bund, Länder, Kommunen | B | +0,8 | 0,0 | -3,0 | 3 | keine | keine |
| A01 | 21 | Arbeitslosengeld erst nach 3 Jahren, 6 Monate | Sozialversicherung | B | +4,6 | +2,0 | +0,3 | 40 | Eigentumsschutz Art. 14 GG für Anwartschaften | BG1, BG3 (Rückfall in Bürgergeld abgezogen) |
| W01 | 88 | Wehrpflicht mit Ersatzdienst | Bund, Länder, Sozialversicherung | B | -1,4 | -8,0 | -14,0 | 5 | Reaktivierung Art. 12a GG; nur Männer | Verteidigungsetat in der Grundlinie |
| K01 | 40, 41 | Förderung erneuerbarer Energien (EEG) für Neuanlagen beenden | Bund | B | +16,5 | +7,1 | +3,5 | 20 | Bestandsschutz; EU-Ziele für Erneuerbare | S14 |
| K02 | 43, 54 | Klimaförderung im Klima- und Transformationsfonds beenden | Bund | B | +23,5 | +17,4 | +10,4 | 3 | Bewilligte Förderbescheide | S14, S15; K01 ist nicht enthalten |
| E01 | 54, 140 | EU-Beitrag drastisch senken | Bund, EU | B | +11,1 | +7,4 | +3,7 | 4 | EU-Verträge, Einstimmigkeit im Rat | D01; Rückflüsse gegengerechnet |
| D01 | 95, 96 | Entwicklungsausgaben deutlich senken | Bund, Länder | B | +9,5 | +5,7 | +1,9 | 3 | Laufende Zusagen | N02 (Stiftungsmittel abgezogen), ASY (Flüchtlingskosten abgezogen), E01 (EU-Anteil nicht trennbar) |
| N01 | 173, 174 | Wegfallende Ausgaben der Rundfunkanstalten bei kleinem Grundfunk | Länder | B | +8,7 | +8,0 | +4,5 | 4 | Rundfunkfreiheit, Pensionszusagen | S12 (Einnahmeseite) |
| N02 | 136 | Parteinahe Stiftungen nicht mehr fördern | Bund | A | +0,7 | +0,7 | +0,7 | 2 | Urteil BVerfG 2023 zu Stiftungen | D01 (dort abgezogen) |
| ASY1 | 101, 104, 107 | Ausreisepflichtige verlassen das Land | Länder, Kommunen, Bund, Sozialversicherung | B | +2,5 | +0,9 | +0,1 | 4 | Abschiebungshindernisse, 199.271 mit Duldung | ASY2, ASY3 (andere Personen) |
| ASY2 | 102, 103, 105 | Keine neuen Asylverfahren im Inland | Länder, Kommunen, Bund | B | +3,3 | +1,3 | +0,1 | 4 | Art. 16a GG, EU-Asylrecht, Genfer Konvention | ASY1 |
| ASY3 | 107 | Schutzstatus syrischer Staatsangehöriger widerrufen | Bund, Länder, Kommunen, Sozialversicherung | B | +3,0 | +0,7 | -0,7 | 5 | Einzelfallprüfung, Genfer Konvention, Art. 3 EMRK | BG1 (andere Personen) |
| BG1 | 25 | Bürgergeld für Ausländer erst nach 10 Arbeitsjahren, höchstens 1 Jahr (ohne Ukraine) | Bund, Kommunen, Länder | B | +8,2 | +1,0 | -0,6 | 2 | Existenzminimum Art. 1 GG, VO (EU) 492/2011, RL 2011/95/EU | ASY3 (dessen Personen abgezogen), BG2 |
| BG2 | 25 | Geflüchtete aus der Ukraine wie Asylbewerber stellen | Bund, Länder, Kommunen | B | +0,4 | -0,3 | -0,3 | 2 | EU-Richtlinie zum vorübergehenden Schutz | BG1 (getrennte Personen) |


## 4. Rechenwege

| ID | Rechenweg | Schon Recht 2026? | Quellen |
|---|---|---|---|
| S01 | DIW-Wert in allen drei Lesarten; keine belegte Alternative | nein oder nicht geprüft | Q1 |
| S02 | Ungünstig: Programm verlangt auch die Verschiebung der Tarifeckwerte. 5,5 Mrd. je 2,1 % Verschiebung (2,1 % ist Annahme) mal 24,0 % Anhebung | Grundfreibetrag seit 2025 teilweise erhöht | Q1, P |
| S03 | DIW-Wert. Wirkt jedes Jahr neu, hier nur ein Jahr. Siehe Lücken | Ausgleich früher regelmäßig per Einzelgesetz | Q1 |
| S04 | DIW-Wert in allen drei Lesarten; keine belegte Alternative | nein oder nicht geprüft | Q1 |
| S05 | Programm nennt keinen Satz, DIW setzt 24 % | Stufenweise Senkung auf 10 % bis 2032 ist Gesetz, Teil schon in der Grundlinie | Q1 |
| S06 | DIW-Wert in allen drei Lesarten; keine belegte Alternative | nein oder nicht geprüft | Q1 |
| S07 | Günstig: S. 56 nennt weniger Abschreibungsmodelle als Gegenfinanzierung, also aufkommensneutral | nein oder nicht geprüft | Q1 |
| S08 | DIW-Wert in allen drei Lesarten; keine belegte Alternative | nein oder nicht geprüft | Q1 |
| S09 | DIW-Wert in allen drei Lesarten; keine belegte Alternative | nein oder nicht geprüft | Q1 |
| S10 | DIW-Wert in allen drei Lesarten; keine belegte Alternative | nein oder nicht geprüft | Q1 |
| S11 | DIW-Wert in allen drei Lesarten; keine belegte Alternative | nein oder nicht geprüft | Q1 |
| S12 | Günstig: Beitragserträge 2025 von 8,72 Mrd. | nein oder nicht geprüft | Q1, Q20 |
| S13 | Ungünstig: auch Getränke wie im Programm; Getränkeanteil 30 % am Umsatz ist Annahme | Speisen seit 1.1.2026 Gesetz, schon in der Grundlinie | Q1, P |
| S14 | Günstig: Ist-Erlöse 2025 von 21,4 Mrd. | nein oder nicht geprüft | Q1, Q19 |
| S15 | DIW-Wert in allen drei Lesarten; keine belegte Alternative | Stromsteuer für Industrie bereits gesenkt, Umfang nicht geprüft | Q1 |
| S16 | Günstig: nur deutsche Kinder ohne Geburtsortprinzip (78,2 %). Ungünstig: alle 654.300 Geburten 2025 | nein oder nicht geprüft | Q1, Q8, Q9 |
| T01 | Text spricht von Arbeitsanreizen. Günstig: nur Arbeitslohn wie Aktivrente. Mittel: auch Selbständige (Aktivrente laut IW, Obergrenze, da Freibetrag dort doppelt so hoch). Ungünstig: alle Einkünfte der 9,34 Mio. steuerzahlenden Rentner, Grenzsatz 25 % (Annahme) | Aktivrente (24.000 Euro) seit 1.1.2026 Gesetz, wirkt ähnlich, schon in der Grundlinie | Q10, Q11 |
| T02 | DIW: 1,5 Mrd. für die ersten 1.000 Euro. Jede weiteren 1.000 Euro kosten 40 % (günstig), 20 % (mittel) oder 0 % (ungünstig) weniger; Abnahme ist Annahme | nein oder nicht geprüft | Q1, Q12 |
| T03 | Umsatz mal 12/119. Günstig: Babykleidung und Babypflege. Mittel: plus Spielwaren (Teil davon nicht für Kinder). Ungünstig: doppelte Basis für Kinderkleidung und Schulbedarf, Annahme | nein oder nicht geprüft | Q13 |
| T04 | Ist-Aufkommen 2025 | Senkung seit 1.7.2026, etwa 0,35 Mrd. davon in der Grundlinie | Q14 |
| R01 | Rentenausgaben 2025 mal Niveausprung, abzüglich 12,15 % Kranken- und Pflegebeitrag der Rentner und 10 % Steuer (Annahme). Günstig: 49 auf 59 % (Eurostat). Mittel: 53 auf 70 % (Programmwerte). Ungünstig: 48 auf 70 % (Sicherungsniveau), ohne Steuerrückfluss | Rentenniveau 48 % bis 2031 gesichert | Q2, Q3, Q4, P |
| R02 | DIW: 10 Monate späterer Beginn spart 9,53 Mrd. je Jahrgang, hier umgekehrt. Vorziehen um 6, 12 oder 24 Monate ist Annahme | Altersrente für besonders langjährig Versicherte besteht | Q5 |
| R06 | 18 Jahrgänge mal deutsche Neugeborene mal 1.200 Euro. Anteil deutscher Kinder 85,26 % (2024), günstig 78,2 % ohne Geburtsortprinzip, ungünstig Geburten 2024. Wächst je Jahr um ein Achtzehntel | Frühstart-Rente: Stand nicht geprüft | Q8, Q9 |
| F01 | Kinder unter 3 mal Inanspruchnahme mal Nettolohn, minus Elterngeld 7,17, minus gesparte Kita-Plätze (12.000 Euro), plus entfallende Abgaben. Günstig: nur die heute nicht betreuten Kinder zuvor erwerbstätiger Mütter (76 %). Mittel: 75 % Inanspruchnahme, 1.776 Euro. Ungünstig: 90 %, 2.782 Euro. Quoten sind Annahmen | nein oder nicht geprüft | Q15, Q16, Q17, Q18 |
| F04 | Keine Zahl im Programm. Sozialer Wohnungsbau 2,03 (Bund, Abfluss 2025) entfällt, Wohngeld steigt um 25 % oder 100 % (Annahme). Mittel: reine Umschichtung | nein oder nicht geprüft | Q21 |
| A01 | Ausgaben 26,47 mal Kürzung 25, 15 oder 5 % mal Anteil, der nicht als Bürgergeld zurückkommt (70, 50, 20 %). Alles Annahmen. Gilt nur für ab 2026 erstmals Beschäftigte, daher sehr lange Anlaufzeit | nein oder nicht geprüft | Q22 |
| W01 | Nur entfallende Abgaben: ifo-Einkommensverlust bei 5 %, 25 % und (zwischen 25 und 100 % interpoliert) 43 % eines Jahrgangs mal Einnahmequote 47,2 %. Sold und Sachkosten als im Verteidigungsetat gedeckt angenommen | Wehrdienst-Modernisierungsgesetz (849 Mio. 2029) in der Grundlinie | Q23, Q24 |
| K01 | Bestand bleibt laut S. 41. Günstig: ganze Förderung 2025 läuft aus. Ungünstig: nur Anteil Neuanlagen 2030 (21 % von 16,6). Mittel: dieselben Neuanlagen liefern 49 % des Stroms, hochgerechnet auf 100 % | nein oder nicht geprüft | Q6, Q25 |
| K02 | Ist 2025 26,6 minus Gasspeicherumlage 3,1. Mittel: investiver Teil. Ungünstig: nur Gebäude und Mobilität nach Anteilen 2026 (44 %) | nein oder nicht geprüft | Q6, Q7 |
| E01 | Regel 'drastisch' 75, 50, 25 % des Nettobeitrags 2025. Nicht brutto, weil Rückflüsse sonst verloren gingen | Finanzrahmen ab 2028 in Verhandlung | Q26 |
| D01 | Regel 'deutlich' 50, 30, 10 % von rund 19 Mrd. (ohne Flüchtlinge im Inland 17 %, Studienplätze 8,5 %, Stiftungen 0,331) | Etat wird bereits gekürzt | Q27, Q28 |
| N01 | Gegenposten zu S12. Mittel: Grundfunk mit 10 % des heutigen Etats aus Steuern. Günstig: kein Steuergeld. Ungünstig: nur halber Abbau (Annahme) | nein oder nicht geprüft | Q1, Q20 |
| N02 | Wert 2024 laut Programm | nein oder nicht geprüft | P |
| ASY1 | Personen mal Vollzug (100, 50, 25 %) mal (Leistungsbezug mal 13.871 Euro minus Beschäftigte mal 15.207 Euro Abgaben). Beschäftigtenanteile 15, 25, 40 % sind Annahme. Einmalkosten der Rückführung getrennt genannt | Rückführungen steigen bereits | Q29, Q30, Q31 |
| ASY2 | Bestand mit Aufenthaltsgestattung, gleicher Rechenweg wie ASY1, plus Anteil der Bundesausgaben für Aufnahme und Verfahren (1,4; 75, 40, 0 %). Kosten für Zentren im Ausland unbekannt | Antragszahlen sinken bereits stark | Q29, Q30, Q7 |
| ASY3 | 546.189 Personen mit Schutzstatus; Bürgergeldbezug und Jobs anteilig (59,6 % aller Syrer). Günstig: nur Leistungsbezieher gehen. Mittel: die Hälfte geht, Querschnitt. Ungünstig: 10 % der Bezieher und 50 % der Beschäftigten gehen | Widerrufsprüfungen laufen | Q29, Q32, Q33, Q34, Q35, Q36 |
| BG1 | Günstig: EU-Bürger und Drittstaatler verlieren alles ohne Ersatz, Asylherkunft fällt auf Asylbewerberniveau. Mittel: alle fallen auf Asylbewerberniveau (Regelsatz 441 statt 563 Euro). Ungünstig: Wechsel kostet netto wie bei der Ukraine-Reform berechnet | Grundsicherung seit 1.7.2026 verschärft | Q32, Q37, Q38 |
| BG2 | Mittel und ungünstig: Nettoergebnis der Bundesregierung 2026 und 2027 je Euro SGB-II-Ersparnis, auf den ganzen Bestand übertragen. Günstig: niedrigerer Regelsatz ohne Mehraufwand | Gesetzentwurf für neu Eingereiste, Stand nicht geprüft | Q32, Q37 |


Formeln der Mitte für Klasse B. Alle drei Lesarten stehen in der CSV.

- T01 mittel: `-2.8`
- T02 mittel: `-(1.500392*(0.8+0.64+0.512+0.4096+0.672*0.32768))`
- T03 mittel: `-((1.18+0.07466+5.26)*0.12/1.19)`
- R01 mittel: `-(379.4*(70/53-1)*(1-0.1215-0.10))`
- R02 mittel: `-(9.53/10*12)`
- R06 mittel: `-(18*654300*0.8526*1200/1e9)`
- F01 mittel: `-(801281/0.378*(0.75*1776*12-(0.75-0.622)*12000+(0.75-0.622)*1776*0.76*12)/1e9-7.17)`
- F04 mittel: `0.0`
- A01 mittel: `26.47*0.15*0.5`
- W01 mittel: `-(17*2137.9/4529.7)`
- K01 mittel: `16.6*0.21/0.49`
- K02 mittel: `17.4`
- E01 mittel: `14.855*0.5`
- D01 mittel: `(26*(1-0.17-0.085)-0.331)*0.3`
- N01 mittel: `9.0-0.1*10.13`
- ASY1 mittel: `258845*0.5*(0.75*6.4e9/461400-0.25*2912*0.8*12*0.544)/1e9`
- ASY2 mittel: `236153*0.5*(0.75*6.4e9/461400-0.25*2912*0.8*12*0.544)/1e9+1.4*0.4`
- ASY3 mittel: `0.5*(289353*((682-165)*12+6.788e9/5316378)+546189*(0.6*4732.93)-160316*2822*0.8*12*0.544)/1e9`
- BG1 mittel: `(391912+556897+594824)*(731-165-6.788e9/2359*599/5316378)*12*(1-441/563)/1e9`
- BG2 mittel: `-(862-831)/730*5.99`

### 4.1 Steuerpaket: was das DIW enthält und was nicht

Die DIW-Tabelle wurde im Original gelesen (Blatt AfD).
- **Enthalten:** Familiensplitting, Umsatzsteuer auf Speisen, Willkommensprämie, Rundfunkbeitrag, Sparerpauschbetrag nur bis 2.000 Euro.
- **Nicht enthalten:** Freibetrag für Rentner, Sparerpauschbetrag von 2.000 bis 6.672 Euro, Umsatzsteuer für Kinderbedarf, Luftverkehrsteuer, Verschiebung der Tarifeckwerte, Getränke, Kinderfreibetrag.
- **Selbstfinanzierung:** Das DIW rechnet mit 32,1 Mrd. Euro Rückfluss, das sind 17,7 % der 181,2. Das Skript wendet die Prozentsätze des DIW je Einzelposten an. Sie gelten nur für das Steuerpaket.
- Das DIW zählt den Rundfunkbeitrag als Einnahmeverlust. Dann müssen auch die wegfallenden Ausgaben der Sender zählen. Das leistet N01. Ob die Sender statistisch zum Staat gehören, wurde nicht geklärt. Gehören sie nicht dazu, sind S12 und N01 beide null, und es bleibt nur der steuerfinanzierte Grundfunk mit etwa minus 1,0. Das Ergebnis der Mitte ist in beiden Fällen gleich.

### 4.2 Rentenniveau 70 %: welches Maß gilt

Drei Maße sind im Umlauf. Sie sind nicht vergleichbar.

| Maß | Heute | Ziel | Verwendet für |
|---|---:|---:|---|
| Netto-Ersatzquote laut Eurostat (letztes Arbeitseinkommen, ganze Bevölkerung) | 49 | 59 (EU-Durchschnitt) | günstig |
| Anteil am letzten Nettogehalt laut Programm | 53 | 70 | mittel |
| Sicherungsniveau vor Steuern (amtliches Maß) | 48 | 70 | ungünstig |

Das Programm meint ausdrücklich das letzte Nettoeinkommen, nicht das Sicherungsniveau.

Rechnung der Mitte: 379,4 Mrd. Euro mal (70 durch 53 minus 1) ergibt 121,7 brutto. Davon fließen 12,15 % als Kranken- und Pflegebeitrag der Rentner zurück (halber Beitrag 8,55 % plus Pflege 3,6 %) und geschätzt 10 % als Steuer. Es bleiben 94,7.

Gegenprobe: Joachim Ragnitz (ifo Dresden) nennt rund 100 Mrd. Euro im Jahr für Rentenniveau und Rente nach 45 Jahren zusammen. R01 und R02 ergeben zusammen rund 106. Die Herleitung von Ragnitz liegt nicht vor. Der Aufsatz von Ragnitz und Thum im ifo Schnelldienst 1/2025 war nicht abrufbar. Das ist also eine Größenprobe, keine Bestätigung.

Offen bleibt, ob das Ziel auch über Betriebsrenten oder private Vorsorge erreicht werden soll. Dann wäre R01 kleiner.

### 4.3 Betreuungsgehalt

Kinder unter 3 Jahren: 801.281 betreute Kinder sind 37,8 % aller, also rund 2,12 Millionen. Das Programm nennt als Höhe etwa den durchschnittlichen Nettolohn vor der Geburt. Verwendet: 1.776 Euro (Frauen vor der Geburt, Elterngeldstatistik) oder 2.782 Euro (Durchschnitt aller Arbeitnehmer). Eine veröffentlichte Kostenschätzung wurde nicht gefunden. Nicht abgezogen: Mehrfachzahlung bei Geschwistern, Anrechnung auf Bürgergeld, Beiträge auf das Gehalt. Die Spanne ist deshalb groß.

### 4.4 Nettobeitrag zur EU

Das Programm nennt knapp 30 Mrd. Euro. Das ist brutto. Netto waren es 2025 laut IW 14,9 Mrd. Euro, nach anderer Abgrenzung 17,8 (nur Suchtreffer). Wer brutto kürzt, verliert auch Rückflüsse.

## 5. Zuwanderung und Bürgergeld

### 5.1 Ergebnis

| Posten | günstig | mittel | ungünstig |
|---|---:|---:|---:|
| Zuwanderung (ASY1 bis ASY3) | +8,7 | +2,9 | -0,4 |
| Bürgergeld (BG1, BG2) | +8,7 | +0,7 | -0,9 |

Warum die Mitte klein ist:
- Wer geht, kostet nichts mehr, zahlt aber auch keine Steuern und Beiträge mehr. Beides ist verrechnet.
- Wer bleibt, hat Anspruch auf ein Existenzminimum. Ein Wechsel ins Asylbewerberrecht spart nur die Differenz der Regelsätze und verlagert Kosten auf Länder und Kommunen. Die Bundesregierung rechnet bei der Ukraine für 2026 mit 831 Mio. Euro Ersparnis und 862 Mio. Euro Mehrausgaben.
- Der günstige Wert bei BG1 unterstellt, dass rund 950.000 Menschen ihre Leistung ohne Ersatz verlieren.

### 5.2 Werte je Person und Jahr

| Größe | Euro | Herkunft |
|---|---:|---|
| Bürgergeld je syrischem Leistungsberechtigten ohne Sozialbeiträge | 6.204 | (682 minus 165) mal 12, Q32. 682 Euro gelten für alle nicht europäischen Asylherkunftsländer |
| Verwaltung Bürgergeld | 1.277 | 6,788 Mrd. durch 5,316 Mio., Q32 |
| Gesundheit | 2.840 | 60 % von 4.733 Euro, weil die Gruppe jünger ist. Der Abschlag ist Annahme, Q36 |
| Asylbewerberleistung | 13.871 | 6,4 Mrd. netto durch 461.400 Empfänger am Jahresende 2024, Q30 |
| Abgaben je Beschäftigten aus Asylherkunftsländern | 15.208 | 2.912 Euro Vollzeitlohn mal 0,8 mal 12 mal 54,4 % |

Die 54,4 % bestehen aus 42 % Sozialbeiträgen (beide Seiten), 5 % Lohnsteuer und 7,4 % Umsatzsteuer, bezogen auf den Bruttolohn. Der Faktor 0,8 für Teilzeit, die Lohnsteuer und der Umsatzsteueranteil sind Annahmen.

Zahlungsansprüche sind keine Ist-Ausgaben. Für 2025 stehen 46,65 Mrd. Euro Ansprüche 41,5 Mrd. Euro Ist des Bundes gegenüber. Im Ist des Bundes fehlt der kommunale Anteil an der Unterkunft. Eine Umrechnung je Gruppe ist nicht belegt. Gerechnet wird mit den Ansprüchen, das überschätzt die Ersparnis eher.

### 5.3 Gleicher Maßstab für alle: Leistung und Abgaben aus Arbeit

Vergleich 2025, nur Bürgergeld mit Verwaltung gegen Abgaben aus sozialversicherungspflichtiger Arbeit, überall mit demselben Teilzeitfaktor 0,8. **Keine Gesamtbilanz:** Renten, Gesundheit, Schule, Kindergeld, Asylbewerberleistungen, Beamte und Selbständige fehlen.

| Gruppe | Bürgergeld und Verwaltung | Abgaben aus Arbeit | Lohnkosten als Maß der Wirtschaftsleistung |
|---|---:|---:|---:|
| Deutsche | 22,9 | 733,6 | 1.494,2 |
| EU-Osterweiterung (11 Länder) | 2,1 | 27,4 | 60,9 |
| Ukraine | 5,5 | 4,7 | 10,4 |
| Asylherkunftsländer (nicht europäisch) | 6,6 | 10,5 | 23,5 |
| darunter Syrien | 3,6 | 4,0 | 8,8 |

Für Westbalkan fehlt der Lohn. Für übrige EU, Fachkräfte und Familiennachzug fehlen getrennte Daten. Die Abgaben der Deutschen finanzieren auch Renten und andere Leistungen an Deutsche. Die Zeilen zeigen deshalb keine Überschüsse. Bei Syrien ist die Zahl der Leistungsberechtigten nur aus einer Sekundärquelle bekannt.

### 5.4 Beispiel: Widerruf des Schutzes für Syrer (ASY3)

546.189 Personen haben Schutzstatus (262.208 nach Genfer Konvention, 283.981 subsidiär). Das sind 59,6 % der 915.840 Syrer. Bürgergeldbezug und Arbeit sind anteilig angesetzt, das ist Annahme.

Gingen alle: gespart 2,2 Bürgergeld und Verwaltung sowie 1,6 Gesundheit, entfallen 2,4 Abgaben. Netto plus 1,4. Dazu entfällt Wirtschaftsleistung im Wert von mindestens 5,3 Mrd. Euro Lohnkosten (kein Haushaltsposten).

Entscheidend ist, wer geht. Gehen nur Leistungsbezieher, sind es plus 3,0. Gehen vor allem Beschäftigte, sind es minus 0,7.

### 5.5 Einmalkosten der Rückführung, nicht in der Summe

Für Charterflüge nach Afghanistan nennen die Fragesteller einer Anfrage rund 9.450 Euro je Person. Auf alle 258.845 Ausreisepflichtigen übertragen wären das einmalig etwa 2,4 Mrd. Euro. Das ist eine Obergrenze aus einem teuren Einzelfall. Haftplätze und Personal fehlen.

### 5.6 Doppelzählung der Migrationsausgaben

Der Bund nennt 24,8 Mrd. Euro flüchtlingsbezogene Ausgaben 2025: Fluchtursachen 6,4, Aufnahme und Verfahren 1,3, Integration 2,6, Sozialtransfers nach dem Asylverfahren 13,2, Entlastung der Länder und Kommunen 1,3. Die 13,2 stecken im Bürgergeld. Die 6,4 überschneiden sich mit der Entwicklungshilfe (D01). Die Summe wird hier nirgends addiert.

### 5.7 Langfristwirkung

Martin Werding: 200.000 zusätzliche Nettozuwanderer im Jahr verbessern die Staatsfinanzen langfristig um rund 104 Mrd. Euro pro Jahr. Bernd Raffelhüschen: Ohne künftige Zuwanderung wäre die Nachhaltigkeitslücke kleiner. Beide Ergebnisse gehören in Rechnung B. Sie hängen vor allem an der Erwerbsquote. Einzelheiten in `daten_zuwanderung.md`.

## 6. Verschiebungen zwischen Staatsebenen (Summe null)

| ID | Seite | Posten | Bund | Länder | Kommunen | Sozialversicherung | Summe | Hinweis |
|---|---|---|---:|---:|---:|---:|---:|---|
| V01 | 17, 18 | Versicherungsfremde Leistungen der Rente aus dem Bundeshaushalt | -45,5 | 0,0 | 0,0 | +45,5 | 0,0 | 12 % der Beiträge und Mittel (379,4 mal 0,12). Nur neutral, solange der Beitragssatz nicht sinkt |
| V02 | 21 | Krankenkassenbeiträge für Bürgergeldempfänger voll vom Bund | -10,0 | 0,0 | 0,0 | +10,0 | 0,0 | Lücke rund 10 Mrd. laut GKV-Spitzenverband, einer Partei im Rechtsstreit |
| V03 | 18 | Neue Beamte in die Rentenversicherung | offen | offen | offen | offen | 0,0 | Arbeitgeberanteil der Länder und des Bundes fließt an die Rentenkasse. Höhe nicht belegt, Vorzeichen: Länder und Bund minus, Sozialversicherung plus, Summe null |
| V04 | 25 | Ukraine: Bund spart Bürgergeld, Länder und Kommunen zahlen | +6,0 | -3,0 | -3,0 | 0,0 | 0,0 | Gleiche Leistung unterstellt, Mehrkosten stehen in BG2. Teilung zwischen Ländern und Kommunen hälftig, Annahme |
| V05 | 25 | Nicht Erwerbsfähige aus den Jobcentern zu den Sozialämtern | offen | offen | offen | offen | 0,0 | Leistung bleibt gleich, Träger wechselt. Höhe nicht belegt |
| V06 | 36, 58 | Grundsteuer durch Zuschlag ersetzt | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | Beide Seiten bei den Kommunen, siehe S09 und S10 |


## 7. Klasse C: nicht beziffert, nicht summiert

| ID | Seite | Posten | Ebene | Warum keine Zahl |
|---|---|---|---|---|
| C01 | 20, 147 | Ehe-Start-Kredit | Bund | Kein Betrag im Programm. Kosten wären nur Zinsvorteil, Erlass und Ausfall |
| C02 | 147 | BAföG-Schulden bei Geburt erlassen | Bund | Zahl der Schuldner mit Kindern in der Frist nicht belegt. Wahrscheinlich klein |
| C03 | 147 | Höherer Kinderfreibetrag | Bund, Länder, Kommunen | Kein Betrag. Überschneidet sich mit S04 |
| C04 | 19 | Förderung privater Vorsorge mit Aktien und Fonds | Bund, Länder | Kein Fördersatz |
| C05 | 19 | Witwenrente ohne Einkommensanrechnung | Sozialversicherung | Volumen der Anrechnung nicht gefunden. Verschlechtert den Saldo |
| C06 | 19 | Elternschaft in der Rente höher vergüten | Sozialversicherung, Bund | Kein Umfang genannt. Verschlechtert den Saldo |
| C07 | 18 | Beamte und Politiker in die Rentenversicherung | alle | Über Jahrzehnte nahe null im Gesamtstaat, siehe V03. Langfristwirkung gehört in Rechnung B |
| C08 | 28 | Häusliche Pflege deutlich höher honorieren | Sozialversicherung | Kein Betrag. Verschlechtert den Saldo. Möglicherweise groß |
| C09 | 27 | Fallpauschalen abschaffen, Entbudgetierung, Personalbemessung | Sozialversicherung, Länder | Kein Umfang. Verschlechtert den Saldo wahrscheinlich |
| C10 | 21 | Kranken- und Pflegeversicherung zusammenlegen | Sozialversicherung | Verwaltungsersparnis nicht beziffert |
| C11 | 55 | Zuwendungen an über 500 Nichtregierungsorganisationen prüfen und kürzen | Bund | Keine Gesamtsumme. Liste in Drs. 21/7968 nicht summiert. Verbessert den Saldo |
| C12 | 56 | Öffentlichkeitsarbeit der Regierung drastisch kürzen | Bund | Keine Gesamtsumme gefunden. Verbessert den Saldo |
| C13 | 25 | Gemeinnützige Arbeit nach 6 Monaten Bürgergeld | Bund, Kommunen | Wirkung und Kosten der Plätze nicht belegt. Vorzeichen offen |
| C14 | 26 | Biometrie gegen Mehrfachbezug | Bund, Länder, Kommunen | Schadenssumme nicht belegt. Verbessert den Saldo wahrscheinlich |
| C15 | 108 | Familiennachzug beenden oder einschränken | alle | Leistungen und Abgaben der Nachgezogenen nicht getrennt erfasst. Vorzeichen offen |
| C16 | 113 | Punktesystem für Erwerbszuwanderung | alle | Änderung der Zahl nicht genannt. Vorzeichen offen |
| C17 | 107, 108 | Abschiebehaft, Grenzschutz, Rückkehrförderung | Länder, Bund | Plätze und Personal nicht genannt. Einmalkosten siehe Text |
| C18 | 105, 108 | Sachleistungen und Absenkung für Asylbewerber | Länder, Kommunen | Wirkung auf verbleibende Asylbewerber nicht belegt |
| C19 | 101, 107 | Weniger Zuwanderung insgesamt, Langfristwirkung | alle | Werding und Raffelhüschen kommen zu entgegengesetzten Vorzeichen. Rechnung B |
| C20 | 88 | Bundeswehr besser ausstatten | Bund | Grundlinie enthält bereits den Aufwuchs, kein Betrag darüber hinaus |
| C21 | 89 | Zivilschutz und Schutzräume | Bund, Länder | Kein Umfang. Finanzplan sieht bereits 2,7 bis 2,8 Mrd. Euro im Jahr vor |
| C22 | 117 | Mehr Personal für Polizei und Ermittler | Bund, Länder | Keine Stellenzahl |
| C23 | 40, 41 | Wiedereinstieg in die Kernkraft, Kohle länger nutzen | Bund | Keine Kosten im Programm. Plan: steht daneben |
| C24 | 92 | Russland-Sanktionen aufheben, Nord Stream instand setzen | Bund | Plan: steht daneben |
| C25 | 61 bis 67 | Euro verlassen | alle | Plan: eigener Textkasten |
| C26 | 73, 140 | EU umbauen, gemeinsame Agrarpolitik beenden | EU, Bund, Länder | Nationaler Ersatz für Agrarhilfen offen. Überschneidet sich mit E01 |
| C27 | 36 | 20 % Grunderwerbsteuer für Käufer von außerhalb der EU | Länder | Zahl der Käufe nicht gefunden. Verbessert den Saldo |
| C28 | 163 | Studiengebühren für Studierende von außerhalb des EWR | Länder | Keine Höhe genannt. Verbessert den Saldo |
| C29 | 173 | Künstler von der Umsatzsteuer befreien | Bund, Länder, Kommunen | Keine Grenze genannt. Wahrscheinlich klein |
| C30 | 42, 45, 14 | Straßen, Schiene, Infrastruktur ausbauen | Bund, Länder, Kommunen | Kein Betrag. Grundlinie enthält das Sondervermögen Infrastruktur |
| C31 | 164, 165 | Keine Subventionen für Techniken und Halbleiter | Bund | Nicht trennbar vom Klimafonds (K02). Verbessert den Saldo |
| C32 | 22 | Schonvermögen in der Grundsicherung im Alter anheben | Bund | Zahl zusätzlicher Berechtigter nicht belegt. Verschlechtert den Saldo |
| C33 | 45 | Deutschlandticket zum ehrlichen Preis | Bund, Länder | Mittel sollen im Nahverkehr bleiben, also Umschichtung ohne Saldo |


## 8. Antworten auf die offenen Datenfragen

### 8.1 Nettokreditaufnahme des Bundes einschließlich Sondervermögen

Eigene Addition aus Drs. 21/7301, in Mrd. Euro.

| Jahr | Kernhaushalt | Sondervermögen Infrastruktur | Sondervermögen Bundeswehr | Summe |
|---|---:|---:|---:|---:|
| 2026 | 98,0 | 58,1 | etwa 26 | etwa 182 |
| 2027 | 118,7 | 54,9 | 30,0 | 203,6 |
| 2028 | 148,8 | 56,7 | aufgebraucht | 205,5 |
| 2029 | 152,0 | 57,9 | aufgebraucht | 209,9 |
| 2030 | 167,3 | 52,2 | aufgebraucht | 219,5 |

Zusammen rund 1.020. Die KfW nennt 182 für 2026 und 204 für 2027, das passt. Das IW nennt 972 für fünf Jahre. Der Unterschied ist nicht geklärt, vermutlich ein älterer Planungsstand.

### 8.2 Defizit 2025: 119,1 oder 132,1

Destatis hat im August 2026 die Volkswirtschaftlichen Gesamtrechnungen überarbeitet und das Defizit höher ausgewiesen (3,0 % der Wirtschaftsleistung). Am 30.09.2026 wurde der Wert wegen eines Rechenfehlers auf 2,9 % berichtigt. 132,1 durch 4.529,7 ergibt 2,92 %, das passt. Gegenüber Februar sind die Ausgaben um 10,7 höher und die Einnahmen um 2,3 niedriger. Welche Einzelposten dahinterstehen, sagen die gelesenen Quellen nicht. Modellbasis bleibt 132,1.

## 9. Quellen und Lesestatus

Status: O = im Original an der Stelle gelesen. S = nur Suchauszug oder Sekundärquelle, vor Veröffentlichung nachlesen.

| Nr. | Quelle | Status |
|---|---|---|
| P | AfD, Bundestagswahlprogramm 2025, Seiten laut Tabelle | O |
| Q1 | DIW, Steuermodell zur Wahl 2025, https://www.diw.de/steuern2025.xlsx | O |
| Q2 | Rentenversicherungsbericht 2026, https://dserver.bundestag.de/btd/21/093/2109300.pdf | O |
| Q3 | Eurostat, Datensatz ilc_pnp3 | O in der Vorprüfung |
| Q4 | Ragnitz laut cash-online, https://www.cash-online.de/a/afd-verspricht-70-prozent-rente-oekonom-rechnet-mit-100-milliarden-euro-mehrkosten-731235/ | O (Pressebericht); Studie nicht abrufbar |
| Q5 | DIW für Bertelsmann Stiftung 2026, https://www.bertelsmann-stiftung.de/fileadmin/files/BiW/Abschaffung_der_abschlagsfreien_Fruehverrentung_Zusammenfassung.pdf | O (Zusammenfassung) |
| Q6 | BMF-Monatsbericht Januar 2026, https://www.bundesfinanzministerium.de/Monatsberichte/Ausgabe/2026/01/Inhalte/Kapitel-2-Analysen/2-1-abschluss-bundeshaushalt-ktf-svik-2025.html | O |
| Q7 | Finanzplan 2026 bis 2030, Bundestags-Drucksache 21/7301, https://dserver.bundestag.de/btd/21/073/2107301.pdf | O |
| Q8 | Geburten 2025, https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/04/PD26_146_126.html | O, vorläufiger Wert |
| Q9 | Geburten 2024 nach Staatsangehörigkeit (577.331 deutsche, davon 47.582 mit zwei ausländischen Eltern), Destatis über Statista | S |
| Q10 | Rentenbesteuerung, https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/08/PD26_273_73111.html | O |
| Q11 | Aktivrente: 0,89 laut Gesetz, 2,8 laut IW (Beznoska und andere 2025) | S |
| Q12 | Sparerpauschbetrag 2022, hib 230/2022: 199 Euro mehr kosten 0,32 Mrd. | S, nur als Gegenprobe |
| Q13 | Statista: Babybekleidung 1,18, Babypflege 0,075 (2025), Spielwaren 5,26 (2024) | S |
| Q14 | Destatis, Luftverkehrsteuer 2025 | S |
| Q15 | Bundesfamilienministerium, 801.281 Kinder, 37,8 % am 1.3.2025 | S |
| Q16 | Elterngeld Geburtsjahr 2023, https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Elterngeld/geburten.html; Ausgaben 7,17 (2024) | O; Ausgaben S |
| Q17 | Nettolöhne 2025, sozialpolitik-aktuell.de, Abbildung abbII10 | O |
| Q18 | IW-Kurzbericht 104/2025: 10.330 bis 14.309 Euro je betreutes Kind 2023; 12.000 ist gewählt, für unter Dreijährige eher zu niedrig | O |
| Q19 | Umweltbundesamt, Erlöse aus CO2-Preisen 2025 | S |
| Q20 | Rundfunk: Beiträge 8,72, Gesamterträge 10,13; Grundfunk mit einem Zehntel des Etats laut Presse | S |
| Q21 | Wohngeld 2025, Destatis PD26_339; Wohnraumförderung Abfluss 2,03 | S |
| Q22 | Bundesagentur für Arbeit, Finanzentwicklung 2025, https://www.arbeitsagentur.de/datei/2025-bericht-finanzentwicklung-arbeitslosenversicherung_ba056264.pdf | O |
| Q23 | ifo 2024 zur Wehrpflicht, https://www.ifo.de/pressemitteilung/2024-07-10/wiedereinfuehrung-der-wehrpflicht | S |
| Q24 | Eurostat Einnahmen 2025 und Wirtschaftsleistung; Gesetzentwurf Wehrdienst Bundestags-Drucksache 21/1853 | O |
| Q25 | Prognose 2030: 16,6 gesamt; 21 % der Kosten und 49 % der Mengen aus Neuanlagen, Stellungnahme im Lobbyregister | S |
| Q26 | IW-Report 2026 zum EU-Haushalt, https://www.iwkoeln.de/fileadmin/user_upload/Studien/Report/PDF/2026/IW-Report_2026-EU-Haushalt-2025.pdf | O |
| Q27 | ODA 2025: 29,089 Mrd. US-Dollar, https://www.bmz.de/resource/blob/316734/2-1-geber-im-vergleich-2026.pdf; rund 26 Mrd. Euro und Anteile 17 und 8,5 % | O; Euro und Anteile S |
| Q28 | Entwicklungsprojekte der Stiftungen 2024: 330,8 Mio. Euro, Haushaltstitel | S |
| Q29 | Bundestags-Drucksache 21/7815, Bestand am 30.06.2026, https://dserver.bundestag.de/btd/21/078/2107815.pdf | O |
| Q30 | Asylbewerberleistungen 2024, https://www.destatis.de/DE/Presse/Pressemitteilungen/2025/09/PD25_328_222.html | S |
| Q31 | Bundestags-Drucksache 21/6472, Kosten je Person bei Charterflügen, Rechnung der Fragesteller | S |
| Q32 | Bürgergeld 2025, Bundestags-Drucksache 21/6855, https://dserver.bundestag.de/btd/21/068/2106855.pdf | O in `daten_zuwanderung.md` |
| Q33 | Beschäftigte nach Staatsangehörigkeit, Bundestags-Drucksache 21/6247, https://dserver.bundestag.de/btd/21/062/2106247.pdf | O |
| Q34 | Löhne nach Staatsangehörigkeit, Bundestags-Drucksache 21/7621 | O |
| Q35 | 915.840 Syrer (hib 692/2026); 485.240 Leistungsberechtigte im Juni 2025 (buergergeld.org mit Verweis auf die Bundesagentur) | S |
| Q36 | Endgültige Rechnung der Krankenkassen 2025: 4.732,93 Euro je Versicherten, https://www.bundesgesundheitsministerium.de/fileadmin/Dateien/3_Downloads/Statistiken/GKV/Finanzergebnisse/KJ1_2025_bf.pdf | O |
| Q37 | Ukraine-Rechtswechsel, Bundestags-Drucksache 21/3539 | O |
| Q38 | Asylbewerber-Regelsatz 441 Euro (2025), https://www.asyl.net/view/grundleistungen-des-asylbewerberleistungsgesetzes-fallen-2025-niedriger-aus; Bürgergeld 563 Euro, Bundesregierung | O; 563 S |
| Q39 | GKV-Spitzenverband, 01.12.2025, https://www.gkv-spitzenverband.de/gkv_spitzenverband/presse/pressemitteilungen_und_statements/pressemitteilung_2160877.jsp | S, Partei im Rechtsstreit |

Weitere, für Abschnitt 8: https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/08/PD26_305_813.html (O), https://dserver.bundestag.de/btd/21/090/2109010.pdf (O), https://www.kfw.de/PDF/Download-Center/Konzernthemen/Research/KfW-Research-Chartbook/KfW-Research-Chartbook-Bundeshaushalt-August-2026.pdf (O).

## 10. Schwächste Annahmen

1. **F01 Betreuungsgehalt:** Inanspruchnahme 75 % und Höhe. Spanne 50 Mrd. Euro.
2. **R01 Rentenniveau:** Wahl des Maßes. Spanne über 90 Mrd. Euro.
3. **S02, ungünstig:** Verschiebung aller Tarifeckwerte, aus der Inflationsbereinigung hochgerechnet. Sie beruht auf angenommenen 2,1 % Inflation.
4. **T01, ungünstig:** Grenzsteuersatz 25 % für alle steuerzahlenden Rentner.
5. **W01 Wehrpflicht:** ifo-Wert zur Wirtschaftsleistung mal Einnahmequote. Kein veröffentlichter Haushaltswert.
6. **A01 Arbeitslosengeld:** Kürzungssätze ohne Quelle.
7. **E01 und D01:** Die Prozentsätze für "drastisch" und "deutlich" sind gesetzt, nicht gemessen.
8. **ASY1 und ASY2:** Anteile mit Arbeit und mit Leistungsbezug sind Annahme.

## 11. Lücken

- Aufsatz Ragnitz und Thum (ifo 2025) nicht abrufbar, Herleitung der 100 Mrd. Euro unbekannt.
- Indexierung des Steuertarifs (S03) zählt nur ein Jahr. Über zehn Jahre wächst der Betrag. Das Modell muss klären, ob die Grundlinie den regelmäßigen Ausgleich schon enthält.
- Wechselwirkungen im Steuerpaket: Grundfreibetrag, Splitting und Soli beeinflussen sich. Nur ein Steuermodell kann das rechnen.
- Asylbewerberleistungen 2025 (Ausgaben), Beschäftigung und Leistungsbezug von Geduldeten: nicht gefunden.
- Familiennachzug und Erwerbszuwanderung: keine getrennten Leistungen und Abgaben, daher keine Zahl.
- Bürgergeld: Wie viele Ausländer zehn Arbeitsjahre erfüllen, ist nicht belegt. Nicht abgezogen, dadurch ist BG1 eher zu hoch.
- Bürgergeld nach arbeitslos, Ausbildung oder Pflege und nach Alter je Gruppe: nicht ausgewertet.
- Teilzeitquoten nach Staatsangehörigkeit: nicht gefunden, einheitlich 0,8 gesetzt.
- Gesamtausgaben der Länder und Kommunen für Flucht, Schule und Integration: nicht konsolidiert vorhanden.
- Entfallende Klimaförderung: Strafzahlungen bei verfehlten EU-Klimazielen nicht enthalten.
- Förderung von Nichtregierungsorganisationen und Öffentlichkeitsarbeit: keine Gesamtsumme.
- Stand der Gesetze zu Frühstart-Rente, Ukraine-Rechtswechsel und Stromsteuer nicht geprüft.
