> Bericht zur ersten Fassung der Tabelle. Die nötigen Korrekturen stehen in `parteien/afd-2025/korrekturen.csv`.

# Prüfung der Maßnahmentabelle (massnahmen.csv, massnahmen.md, massnahmen_summen.py)

Stand: 12.12.2026. Geprüfte Fassung: CSV mit SHA-256 (Prüfsumme) 059deebe152e88ad. Keine Hausregeln gefunden, allgemeiner Maßstab. Das Prüfobjekt wurde nicht geändert. Diese Datei gibt nichts frei.

Alle Beträge in Mrd. Euro pro Jahr im Endausbau. Minus verschlechtert den Saldo. Dreiergruppen immer in der Reihenfolge günstig / mittel / ungünstig.

Abkürzungen: DIW Deutsches Institut für Wirtschaftsforschung. IW Institut der deutschen Wirtschaft. BMF Bundesfinanzministerium. KTF Klima- und Transformationsfonds. SVIK Sondervermögen Infrastruktur und Klimaneutralität. EEG Erneuerbare-Energien-Gesetz. GKV gesetzliche Krankenversicherung. ODA Official Development Assistance, öffentliche Entwicklungsausgaben. SGB II Sozialgesetzbuch, zweites Buch (Bürgergeld). Drs. Bundestagsdrucksache. OECD Organisation für wirtschaftliche Zusammenarbeit und Entwicklung.

Status: `✅✅` mehrfach unabhängig belegt, `✅(single)` eine Primärquelle, `🟡(hergeleitet)` nachrechenbare Herleitung, `🟡(Annahme)` gekennzeichnete Schätzung, `🔴` falsch, doppelt gezählt oder Lücke.

## URTEIL: BELASTBAR MIT AUFLAGEN

**Die Größenordnung hält, der Satz "minus 293 gegenüber geltendem Recht" hält nicht.** Die Summe ist richtig gerechnet, bezieht sich aber auf das Recht von 2025. Rund 27 Mrd. Euro davon sind inzwischen Gesetz oder durch ein Gesetz überholt, davon 20 allein bei der Unternehmensteuer. Dem stehen zu niedrige Posten gegenüber, so dass sich die Fehler zum großen Teil aufheben.

| Fassung | günstig | mittel | ungünstig |
|---|---:|---:|---:|
| Vorgelegte Tabelle (Recht 2025) | -172,8 | **-292,8** | -506,6 |
| Nur Grundlinie bereinigt (6 Posten, Mitte) | | -265,8 | |
| Eigene Rechnung gegen geltendes Recht, Einkommensteuer nur nach DIW | -102 | **-259** | -445 |
| Eigene Rechnung, dazu die im Programm verlangte Verschiebung der Tarifeckwerte | -102 | **-287** | -478 |

Meine Mitte ist **rund -287**, wenn der Programmtext gilt, und **rund -259**, wenn der Plan beim Einkommensteuertarif streng beim DIW bleibt. Werden alle Posten einzeln und unabhängig variiert, liegt das Ergebnis meist zwischen etwa -330 und -250 (mit Tarifeckwerten). Das ist eine technische Spanne aus angenommenen Dreiecksverteilungen, keine Wahrscheinlichkeitsaussage.

Drei Aussagen müssen immer dabeistehen:
1. **Erstrunde.** Regel 5 des Plans nimmt 18 % Selbstfinanzierung als Mitte. Nach dieser Regel lautet die Zahl der vorgelegten Tabelle -260,8, nicht -292,8. In meiner Rechnung: -256 mit Tarifeckwerten, -235 ohne.
2. **Endausbau ist nie ein Jahr der Rechnung A.** Mit den eigenen Anlaufzeiten der Tabelle ergeben sich -220 im Jahr 5 und -257 im Jahr 10. Der Wert -293 wird erst ab Jahr 15 erreicht, die Rechnung A endet nach 10 Jahren. Meine Werte für Jahr 10: -248 mit, -220 ohne Tarifeckwerte.
3. **Finanzierungsbedarf, nicht automatisch Defizit.** Siehe Fund 2.

## 1. Skript und Summen

- Skript gelaufen, Rückgabewert 0. Alle Summen unabhängig aus den CSV-Formeln nachgerechnet: -172,78 / -292,84 / -506,64. **Hält.**
- DIW-Blatt "AfD" in der Originaldatei gelesen [1]: alle 16 Einzelwerte und die Summe -181,176 stimmen, ebenso 17,7 % Zweitrunde (32,07). **Hält.**
- Das Skript prüft Rechnung und Form, aber keine Grundlinie. Eine Spalte "davon schon Gesetz" fehlt als Zahl. Der Hinweis steht nur als Text.

## 2. Nötige Korrekturen nach Wirkung (Mitte)

Plus bedeutet: Das Programm kostet weniger als angegeben.

| Rang | Posten | alt | neu (günstig / mittel / ungünstig) | Wirkung |
|---|---|---:|---|---:|
| 1 | **Tarifeckwerte fehlen in der Mitte (neu, T05)** | 0 | 0 / -28 / -33 | -28 |
| 2 | **S05 Unternehmensteuer: schon Gesetz** | -21,6 | 0 / -1,3 / -3,4 | +20,3 |
| 3 | R01 Rentenniveau: falsche Vergleichsbasis nach 2031 | -94,7 | -60 / -105 / -150 | -10,3 |
| 4 | K02 Klimafonds: Finanzplan statt Ist 2025 | +17,4 | +34 / +26 / +15 | +8,6 |
| 5 | F01 Betreuungsgehalt: Geburten, Geschwister, Bürgergeld | -27,9 | -8 / -20 / -55 | +7,9 |
| 6 | E01 EU-Beitrag: Ersparnis des Staates zu klein | +7,4 | +30 / +12 / +3,7 | +4,6 |
| 7 | CO2-Preis und EEG hängen zusammen (neu, K03) | 0 | -2 / -4 / -7 | -4,0 |
| 8 | BG1 Bürgergeld für Ausländer | +1,0 | +8,2 / +4,1 / -0,3 | +3,1 |
| 9 | S13 Gastronomie: Speisen sind Gesetz | -4,3 | 0 / -1,8 / -2,5 | +2,5 |
| 10 | ASY2 Asylverfahren: künftiger Zugang fehlt | +1,3 | +6,0 / +3,5 / +0,5 | +2,2 |
| 11 | S11 Erbschaftsteuer: höheres Aufkommen | -10,1 | -10,1 / -12,2 / -15,4 | -2,1 |
| 12 | T01 Rentnerfreibetrag: Aktivrente ist Gesetz | -2,8 | 0 / -1,0 / -28 | +1,8 |
| 13 | D01 Entwicklung: Basis enthält EU-Anteil und Kredite | +5,7 | +7 / +4 / +1,3 | -1,7 |
| 14 | R02 Rente nach 45 Jahren: Wechselwirkung mit R01 | -11,4 | -5,7 / -13 / -25 | -1,6 |
| 15 | S14 CO2-Preis: Finanzplan statt 2025 | -22,1 | -21,4 / -23,4 / -25,2 | -1,3 |
| 16 | S02 Grundfreibetrag: Recht 2026 | -24,0 | -21,9 / -22,9 / -23,9 | +1,1 |
| 17 | R06 Spardepot: Frühstart-Rente beschlossen | -12,1 | -10 / -11,1 / -11,5 | +1,0 |
| 18 | ASY3, BG2, ASY1, T04 zusammen | -0,8 | siehe Abschnitt 4 und 6 | +1,6 |

Alle anderen Posten bleiben unverändert. Summe der Änderungen: rund +5,6.

## 3. Kritische Funde

### Fund 1: Unternehmensteuer wird doppelt gezählt (S05, `massnahmen.csv` Zeile S05)

- Das DIW rechnet gegen 2025 und setzt als Ziel einen Gesamtsatz von 24 %.
- Seit Juli 2025 sinkt die Körperschaftsteuer per Gesetz von 15 % auf 10 %, in fünf Schritten von 2028 bis 2032. Mit rund 14 % Gewerbesteuer und Solidaritätszuschlag liegt der Gesamtsatz dann bei etwa 24,9 %. **Das DIW-Ziel ist ab 2032 fast erreicht.**
- Das Gesetz beziffert die Ausfälle ab 2032 selbst auf "jährlich über 25 Mrd. Euro" (Drs. 21/323, Fußnote 3 der Finanztabelle) [2]. Das ist mehr als die 21,6 der Tabelle.
- Rest: 0,9 Prozentpunkte, also -3,4. Davon sind 0,55 Punkte Solidaritätszuschlag, der schon in S01 steckt. Es bleiben -1,3.
- Die Tabelle sagt nur "Teil schon in der Grundlinie". Für 2026 und 2027 gilt noch der volle Betrag, danach schmilzt er bis 2032 ab. **Das Modell braucht hier einen Verlauf, keinen Einzelwert.**

### Fund 2: Rentenniveau 70 % (R01)

**Maß.** Das Programm (S. 17, 18) meint "gut 70 %" gegen "53 % des letzten Nettogehalts". Die Zuordnung zu Eurostat stimmt nicht, 53 % passt zur Netto-Ersatzquote der OECD (siehe `pruefung_wahlprogramm_2025.md`). Für die Rechnung zählt das Verhältnis 70 zu 53. Es auf die gesetzlichen Renten anzuwenden, ist vertretbar. **Hält.**

**Basis.** 379,4 Mrd. Euro Rentenausgaben 2025 stehen so im Rentenversicherungsbericht 2026 [3]. **Hält.**

**Unabhängige Gegenrechnung.** Ein Punkt Sicherungsniveau entspricht 379,4 / 48 = 7,9 Mrd. Euro brutto. 70/53 heben 48 auf 63,4, also 15,4 Punkte oder 122 brutto. Abzüglich 12,15 % Kranken- und Pflegebeitrag und 10 % Steuer bleiben 95. Das IW kam 2024 für das Jahr 2035 auf gut 34 Mrd. Euro für 2,6 Punkte, also 13 je Punkt in Preisen von 2035 [4]. Das passt zur Größenordnung.

**Fehler in der Basis.** Die Tabelle rechnet dauerhaft gegen 48 %. Geltendes Recht sichert 48 % nur bis 2031. Danach sinkt das Niveau laut Bericht bis 2040 auf 46,4 % [3]. Bei 15 Jahren Anlauf zählt dieser Wert. Dann sind es -108, abzüglich gesparter Grundsicherung im Alter (geschätzt 1 bis 3) rund **-105**. Weil bis 2040 mehr Menschen Rente beziehen, ist auch das eher niedrig.

**Ungünstiger Wert uneinheitlich.** Dort fehlt der Steuerrückfluss, in den anderen Lesarten nicht. Gleich gerechnet sind es -135 gegen 48 % und -150 gegen 46,4 %.

**Steueranteil.** 10 % ist Annahme. 42 % der Rentner zahlten 2022 Einkommensteuer. Jeder Punkt mehr verändert den Posten um 1,2. Mit dem Freibetrag aus T01 wäre der Anteil eher kleiner.

**Deckung.** Im geltenden Recht folgt der Beitragssatz den Ausgaben. Ohne Steuergeld stiege er rechnerisch um 6 bis 7 Punkte, und das Defizit bliebe deutlich kleiner. Das Programm will Beitragsanhebungen durch Steuersenkungen ausgleichen (S. 19). Deshalb ist es vertretbar, den Posten als Belastung zu zählen. Er muss aber "Finanzierungsbedarf" heißen.

**Überschneidung mit R02.** Beide sind verschieden, keine Doppelzählung. Bei 32 % höheren Renten kostet auch jeder vorgezogene Rentenmonat mehr: R02 steigt auf etwa -13. Meine Gegenprobe für R02 (270.000 Personen, 12 Monate früher, entgangene Abgaben) ergibt rund 12. **Hält als Annahme.** Die abschlagsfreie Rente nach 45 Jahren steht politisch zur Abschaffung, ist aber noch geltendes Recht.

**Ragnitz.** Der Pressebericht sagt nur, er verweise auf Schätzungen von rund 100 Mrd. Euro. Ein Kasten schreibt die 100 allein dem Rentenniveau zu, der Text beiden Forderungen. Das ist keine unabhängige zweite Quelle, wie die Tabelle selbst sagt.

### Fund 3: Die Tarifeckwerte stehen nur in der ungünstigen Lesart (S02)

- S. 58 wörtlich: "Die korrespondierende Verschiebung von weiteren Tarifeckwerten bis hin zum Spitzensteuersatz halten wir ebenfalls für erforderlich." Das DIW rechnet nur den Grundfreibetrag.
- Beim Sparerpauschbetrag ergänzt die Tabelle den vom DIW ausgelassenen Teil in der Mitte (T02). Bei den Tarifeckwerten tut sie das nicht. **Das ist uneinheitlich und lässt das Programm um 28 Mrd. Euro günstiger aussehen.**
- Eigene Nachrechnung mit dem Tarif 2025 und einer geschätzten Einkommensverteilung, die Steueraufkommen und DIW-Werte grob trifft: volle Verschiebung um 24 % kostet rund -57. Der Tabellenwert -62,9 überzeichnet um etwa 6, weil er linear hochrechnet. Gegen den Tarif 2026 bleiben rund -51, davon -23 Grundfreibetrag und **-28 Eckwerte**.
- Entscheidung nötig: Entweder eigene Zeile in der Mitte, oder sichtbarer Hinweis, dass eine ausdrückliche Forderung fehlt.

### Fund 4: Klimafonds und CO2-Preis (K02, S14, K01)

- **Keine Doppelzählung zwischen S14 und K02:** Das eine sind Einnahmen, das andere Ausgaben. Beide gehören in die Rechnung. Die EEG-Förderung von 16,5 läuft seit 2025 im Kernhaushalt, nicht im Fonds [5]. K01 und K02 überschneiden sich nicht. **Hält.**
- **Falsches Basisjahr:** 2025 war wegen vorläufiger Haushaltsführung niedrig. Der Finanzplan [6] sieht 2027 bis 2030 im Schnitt 34,3 vor, nach Abzug der globalen Minderausgabe. Davon sind 21,6 Klimaförderung ohne Energiekostenentlastung.
- **Fehlender Zusammenhang 1:** Fällt der CO2-Preis weg, entfällt der Zweck der Strompreiskompensation (5,0 im Jahr 2027). K02 Mitte wird damit rund +26.
- **Fehlender Zusammenhang 2:** Ohne CO2-Preis sinkt der Börsenstrompreis. Dann steigt die Förderung für Bestandsanlagen, die laut S. 41 bleiben soll. Eigene Schätzung: -4 (Band -2 bis -7) aus rund 180 Terawattstunden, 70 Euro je Tonne, 0,4 Tonnen je Megawattstunde und einem Abschlag von 30 %. **Alle vier Größen sind Annahmen ohne gelesene Quelle.**
- Die CO2-Erlöse in Fonds und Haushalt liegen laut Finanzplan 2027 bei 25,2 und 2028 bis 2030 zwischen 21 und 24.
- K01 (+7,1) hängt an einer Stellungnahme aus dem Lobbyregister. Der Weg ist nachvollziehbar, die Quelle schwach: **NACHRECHERCHIEREN**.

### Fund 5: Betreuungsgehalt (F01)

Es gibt keine veröffentlichte Schätzung. Die Kostenrichtung ist klar, die Höhe nicht. Drei Fehler wirken alle in Richtung zu teuer:

| Schritt | Mitte |
|---|---:|
| Tabelle | -27,9 |
| Geburten 2025 wie bei S16 und R06 (3 mal 654.300 statt 2,12 Mio. Kinder) | -25,3 |
| Geschwister unter 3: ein Gehalt je Elternteil (Abschlag 12 %, Annahme) | -21,5 |
| Kita-Platz 14.000 statt 12.000 Euro | -21,0 |
| Anrechnung auf Bürgergeld (1,9, Annahme) | **-19,1** |

Gerundet -20. Je 10 Punkte Inanspruchnahme ändern den Tabellenwert um 5,4. Das Elterngeld ist einmal abgezogen, **keine Doppelzählung**.

### Fund 6: EU-Beitrag (E01)

- Der Bund führt 2026 laut Finanzplan 39,0 ab, 2027 bis 2030 zwischen 41 und 47 [6]. Das Programm nennt knapp 30 für 2023.
- Die Tabelle halbiert nur den Nettobeitrag von 14,9 und zieht alle Rückflüsse ab. Diese gehen aber großteils an Landwirte, Forschung und Regionen, nicht an den Staat. Sie belasten den Staatshaushalt nur, wenn er sie ersetzt. Das Programm lässt das offen (C26).
- Halber Beitrag von rund 40, dazu voller nationaler Ersatz der halben Rückflüsse (rund 7), ergibt rund +13. Angesetzt: **+12**. Ohne Ersatz und bei 75 % Kürzung: +30.
- S. 140 verlangt sogar, Deutschland von der Rolle als "Zahlmeister" zu befreien. Auch deshalb sind 50 % des Nettobeitrags eine vorsichtige Mitte. **Hier rechnet die Tabelle zulasten des Programms.**

## 4. Geprüfte Posten

| ID | Status | Befund und Quelle | Korrigiert |
|---|---|---|---|
| R01 | 🟡(hergeleitet) | Rechenweg hält, Basis nach 2031 falsch [3] | -60 / -105 / -150 |
| F01 | 🟡(Annahme) | Keine Primärschätzung, Mitte zu hoch | -8 / -20 / -55 |
| S02 | ✅(single) | DIW trifft. Gegen 12.348 Euro (2026) -21,9 zum DIW-Preis, -23,9 zum Preis aus Drs. 21/8235 [7] | -21,9 / -22,9 / -23,9 |
| T05 neu | 🔴 | Tarifeckwerte fehlen in der Mitte | 0 / -28 / -33 |
| S14 | ✅✅ | DIW 22,1, Ist 21,4, Finanzplan 21 bis 25 [1][6] | -21,4 / -23,4 / -25,2 |
| S05 | 🔴 | Doppelt mit geltendem Recht [2] | 0 / -1,3 / -3,4 ab 2032 |
| S04 | ✅(single) | DIW, hält. Wechselwirkung mit S02 nicht gerechnet | unverändert |
| S15 | ✅(single) | DIW, hält. Siehe Abschnitt 5 | unverändert |
| K02 | 🟡(hergeleitet) | Falsches Basisjahr [5][6] | +34 / +26 / +15 |
| S09, S10 | ✅(single) | Programm S. 58 verlangt vollen Ausgleich, Summe null. Hält | unverändert |
| S16 | ✅(single) | 630.000 mal 20.000. Ein Teil wird erst später als Beitragsnachlass wirksam | unverändert |
| S01 | ✅(single) | hält. Sinkt die Einkommensteuer, sinkt auch der Zuschlag | unverändert |
| R06 | 🟡(hergeleitet) | Rechenweg hält, Frühstart-Rente abziehen | -10 / -11,1 / -11,5 |
| R02 | 🟡(Annahme) | Gegenprobe rund 12 | -5,7 / -13 / -25 |
| T01 | 🔴 | Mitte ist die Schätzung zu einem bereits geltenden Gesetz | 0 / -1,0 / -28 |
| W01 | 🟡(Annahme) | ifo 3, 17 und 70 bestätigt [8]. Es ist verlorene Wirtschaftsleistung mal Einnahmequote, kein Haushaltswert. Kosten des Ersatzdienstes fehlen | unverändert |
| S07 | 🟡(Annahme) | Pauschale des DIW ohne Herleitung. Klasse A ist zu gut, S. 56 nennt Gegenfinanzierung | 0 / -10 / -10, besser Klasse B |
| S11 | 🔴 | DIW 10,1. Destatis: 6,1 im ersten Halbjahr 2026 [9], also rund 12 im Jahr. 2025 war mit 15,4 außergewöhnlich hoch | -10,1 / -12,2 / -15,4 |
| S13 | 🔴 | Speisen sind Gesetz, nur Getränke bleiben | 0 / -1,8 / -2,5 |
| S12, N01 | 🟡(hergeleitet) | Zusammen rund -1,0. Sektorzuordnung offen, Ergebnis gleich | unverändert |
| K01 | 🟡(hergeleitet) | Schwache Quelle, Wechselwirkung fehlt | unverändert, dazu K03: -2 / -4 / -7 |
| E01 | 🟡(hergeleitet) | Siehe Fund 6 | +30 / +12 / +3,7 |
| D01 | 🟡(Annahme) | ODA enthält EU-Anteil (Überschneidung mit E01) und Kreditvorteile ohne Haushaltsgeld. Basis geschätzt 13 bis 14 statt 19 | +7 / +4 / +1,3 |
| T04 | ✅✅ | Rest nach Senkung [10] | -1,75 |
| T02 | 🟡(hergeleitet) | Passt zu 0,32 je 199 Euro (2022) | unverändert |
| A01 | 🟡(Annahme) | 26,47 im Original bestätigt. Wirkt nur für Neueinsteiger ab 2026, in Rechnung A fast null | unverändert |

### Doppelzählungen

| Verdacht | Ergebnis |
|---|---|
| Innerhalb des DIW-Pakets | Keine echte Doppelung. Das DIW addiert Einzelposten. Wechselwirkungen Grundfreibetrag, Splitting, Zuschlag fehlen, geschätzt wenige Mrd. Euro |
| Klimafonds und CO2-Preis | Keine. Aber zwei Zusammenhänge fehlen (Fund 4) |
| Bürgergeld und Zuwanderung | ASY3 ist aus BG1 herausgerechnet. Im mittleren Fall bleibt die Hälfte der Syrer und fehlt dann in BG1, Wirkung etwa 0,1 |
| Betreuungsgehalt und Elterngeld | Keine, Elterngeld ist abgezogen |
| Prämie S. 20 und S. 147 | Dieselbe Leistung, richtig einmal gezählt |
| Unternehmensteuer und Solidaritätszuschlag | Ja, rund 2, wenn der Gesamtsatz von 24 % gilt (Fund 1) |
| EU-Beitrag und Entwicklungsausgaben | Ja, EU-Anteil der ODA, in der Tabelle offen genannt, aber nicht abgezogen |

## 5. Grundlinie: was schon Gesetz ist

| Posten | Stand | Noch zusätzlich (Mitte) | Quelle |
|---|---|---:|---|
| Grundfreibetrag | 2026: 12.348 Euro. Entwurf: 12.564 (2027) und 12.900 (2028), Beschluss bis heute nicht belegt | -22,9. Nach Beschluss -17 bis -19 | [7][11] |
| Inflationsausgleich (S03) | Für 2026 erfolgt. Kein Automatismus im Gesetz | -5,5 je Jahr und **wachsend**, falls die Grundlinie keinen Ausgleich enthält. 0, falls doch | [1] |
| Körperschaftsteuer | Gesetz seit Juli 2025, 10 % ab 2032 | -1,3 ab 2032, vorher bis -21,6 | [2] |
| Gastronomie | Speisen 7 % seit 1.1.2026, amtlich 3,6 bis 4,1 | -1,8 (nur Getränke, Anteil 30 % ist Annahme) | [12] |
| Aktivrente | Gesetz seit 1.1.2026, amtlich 0,89 | -1,0 (Selbständige, eigene Schätzung). Alle Einkünfte: bis -28 | [13] |
| Luftverkehrsteuer | Gesenkt seit 1.7.2026, amtlich 0,33 bis 0,355 | -1,75 | [10] |
| Bürgergeldreform | Seit 1.7.2026 in Kraft, kleine Ersparnis laut Presse | kein Abzug nötig | `daten_zuwanderung.md` |
| Ukraine | Beschluss nicht belegt | voller Wert BG2 | [14] |
| Wehrdienst | Gesetz setzt auf Freiwillige, keine allgemeine Pflicht | voller Wert W01 | Drs. 21/1853 |
| Frühstart-Rente | Laut Fachpresse beschlossen, 10 Euro im Monat für 6 bis 18 Jahre, rund 1,0 im Endausbau | -11,1 | [15] |
| Stromsteuer Industrie | Seit 1.1.2026 dauerhaft, rund 3 | kein Abzug: 2025 galt der niedrige Satz schon befristet, das DIW rechnet für 2025. Im DIW-Text nicht ausdrücklich bestätigt | [16] |

Für die Grundlinie allein ergibt sich eine Korrektur von **+27,0**.

**S03 ist für das Modell die größte offene Regel.** Ohne Ausgleich in der Grundlinie wächst der Posten jedes Jahr um etwa 5,5 und läge im Jahr 10 bei rund -55. Mit Ausgleich ist er null. Das muss vor dem Einbau entschieden werden.

## 6. Zuwanderung und Bürgergeld

**Gleicher Maßstab: im Ansatz ja, in der Ausführung nicht ganz.** Leistungen und Abgaben werden beide gezählt, und die Formeln sind nachrechenbar. Diese Ungleichheiten habe ich gefunden:

| Punkt | Richtung | Wirkung |
|---|---|---|
| ASY1, ASY2: Beschäftigte verlieren alle Beiträge, ihre Gesundheitskosten werden aber nicht als Ersparnis gezählt. Bei ASY3 schon | Ersparnis zu klein | je rund +0,1 |
| ASY3: Kindergeld fehlt, es ist vom Bürgergeld bereits abgezogen. Schulkosten fehlen überall | Ersparnis zu klein | rund +0,6 |
| Umsatzsteuer auf den Konsum der Leistungsbezieher fehlt | Ersparnis zu groß | rund -0,1 |
| ASY2 zählt nur den heutigen Bestand. Die Maßnahme wirkt aber auf künftige Anträge | Ersparnis zu klein | rund +2,2 im Jahr 10 |
| BG1 Mitte ersetzt den Programmtext ("10 Arbeitsjahre, höchstens 1 Jahr") durch Asylbewerberniveau für alle. Für EU-Bürger gibt es diesen Anspruch nicht | Ersparnis zu klein | rund +3,1 |
| BG2 überträgt die Regierungsrechnung. Darin ist die Entlastung der GKV ausdrücklich nicht beziffert [14] | Vorzeichen kippt | -0,25 wird +0,3 |
| ASY1 und ASY2 günstig: 85 % Leistungsbezug ergeben 421.000 Empfänger. Ende 2025 gab es 390.000 [17] | Randwert zu hoch | rund -0,5 |

**Eigene Werte**

| Posten | Tabelle | Eigene Rechnung |
|---|---|---|
| ASY1 | +2,5 / +0,9 / +0,1 | +2,5 / +0,95 / +0,1 |
| ASY2 | +3,3 / +1,3 / +0,1 | +6,0 / +3,5 / +0,5 |
| ASY3 | +3,0 / +0,7 / -0,7 | +3,5 / +1,25 / -0,4 |
| BG1 | +8,2 / +1,0 / -0,6 | +8,2 / +4,1 / -0,3 |
| BG2 | +0,4 / -0,3 / -0,3 | +0,9 / +0,3 / -0,3 |
| **Summe** | **+17,4 / +3,6 / -1,3** | **+21,1 / +10,1 / -0,4** |

Die mittleren Werte +2,9 und +0,7 sind nachvollziehbar, aber eher zu niedrig. Auch mit +10 bleibt der Block klein gegen die Steuer- und Rentenposten.

Herkunft der neuen Mitten: BG1 ist die Hälfte des günstigen Wertes, also dieselbe Vollzugsquote von 50 % wie bei ASY1 bis ASY3. ASY2 enthält zusätzlich 90.000 Erstanträge im Jahr (2026 bis August: 47.296), 50 % Vollzug und die Beschäftigungsquoten des Instituts für Arbeitsmarkt- und Berufsforschung nach Aufenthaltsdauer.

**Empfindlichkeit**

| Annahme | Veränderung | Wirkung auf die Mitte |
|---|---|---|
| ASY1: Anteil in Arbeit | 15 % / 25 % / 35 % / 45 % | +1,23 / +0,85 / +0,48 / +0,10 |
| ASY1: Nullpunkt | 48 % in Arbeit | darüber kostet die Ausreise den Staat Geld |
| ASY3: Zahl der Beschäftigten | 120.000 / 160.316 / 240.000 | +0,97 / +0,68 / +0,09 |
| ASY3: Gesundheitskosten je Kopf | 40 % / 60 % / 100 % des GKV-Schnitts | +0,42 / +0,68 / +1,19 |
| BG1: Absenkung des Regelsatzes | 10 % / 21,7 % / 40 % | +0,45 / +0,97 / +1,79 |

Das Vorzeichen von ASY3 hängt an einer Annahme: Beschäftigte und Leistungsbezieher sind anteilig nach Schutzstatus verteilt. Eingebürgerte fallen aus beiden Zahlen heraus. Die Beschäftigung steigt, deshalb sinkt die Ersparnis mit jedem Jahr.

## 7. Einseitigkeit

**Zulasten des Programms**
- Geltendes Recht wird mitgezählt (27).
- EU-Beitrag, Klimafonds, Asylzugang und Bürgergeld sind in der Mitte zu niedrig angesetzt (zusammen rund 19).
- Kosten zählen mit 100 %, Einsparungen laufen über Quoten von 30 oder 50 %. Beim Bürgergeld senkt eine rechtliche Hürde den Wert, beim EU-Emissionshandel nicht. Die Ausnahme ist offen genannt (Regel 6), aber einseitig.
- Das Rentenniveau zählt voll, obwohl das Programm es ein "ferneres Ziel" nennt.

**Zugunsten des Programms**
- Tarifeckwerte fehlen in der Mitte (28).
- Rentenniveau nach 2031 und höhere Erbschaftsteuer fehlen (zusammen rund 12).
- Der Inflationsausgleich zählt nur ein Jahr.
- Kosten des Ersatzdienstes, der Zentren im Ausland, von Haftplätzen und Grenzschutz fehlen.

**Klasse C.** Von 33 Posten verschlechtern nach meiner Zuordnung 15 den Saldo, 8 verbessern ihn, 10 sind offen. Es fehlen also eher Kosten als Einsparungen. **Klasse C kippt das Gesamtbild nicht:** Auf null käme man nur mit fast 290 zusätzlicher Ersparnis. Der volle günstige Rand aller bezifferten Posten reicht dafür nicht, er endet bei -102. Größenordnungen, soweit greifbar:
- Witwenrente ohne Anrechnung: Pressewerte (über 750.000 Betroffene, im Schnitt 208 Euro im Monat) ergeben rund -2, ohne die ganz ruhenden Renten. Realistisch also mehr.
- Häusliche Pflege und Krankenhäuser: ohne Umfang nicht zu beziffern, aber mögliche zweistellige Milliardenkosten.
- Deutschlandticket: 1,5 des Bundes, soll in Angebot und Netz bleiben, also null.
- Nettozuwanderung auf lange Sicht: Werding und Raffelhüschen widersprechen sich im Vorzeichen. Nur dieser Posten und der Euro-Austritt könnten das Bild groß verändern, beide gehören nicht in Rechnung A.

## 8. Nettokreditaufnahme und Defizit

**Nettokreditaufnahme des Bundes mit Sondervermögen: hält.** Im Finanzplan [6] gelesen: SVIK 58,1 / 54,9 / 56,7 / 57,9 / 52,2 (Tabelle 13), Bundeswehr 2027 rund 30,0 (Abschnitt 4.5.3). Summen 182 / 203,6 / 205,5 / 209,9 / 219,5, zusammen rund 1.020. Die KfW bestätigt 182 und 204 und nennt 26 für die Bundeswehr 2026 [18]. Sie stützt sich auf dieselben Regierungszahlen, ist also keine unabhängige Quelle. Offen bleibt die Abweichung zu den 972 des IW. Die Haushaltslücken ("Handlungsbedarf") von 22 (2028), 38 (2029) und 47 (2030) sind in diesen Zahlen noch nicht gelöst [18]. Das gehört als Hinweis in die Grundlinie.

**Defizit 2025: 132,1 ist richtig, 119,1 ist veraltet.** Eurostat nennt in der amtlichen Defizitmeldung vom 21.10.2026 minus 132,104 und 2,9 % [19]. Der Stabilitätsrat nennt ebenfalls 2,9 % (Drs. 21/9010). Drei Anmerkungen:
- Verwechslungsgefahr: 119,1 ist zugleich der **neue Wert für 2024** (119,146).
- Den Zwischenwert 3,0 % und die Korrektur auf 2,9 % für das Jahr 2025 habe ich in der Destatis-Meldung nicht gefunden. Sie korrigiert das erste Halbjahr 2026. Diese Aussage in Abschnitt 8.2 braucht eine Fundstelle.
- `plan_staatsmodell.md` Abschnitt 3 rechnet noch mit 119,1. Auch der Schuldenstand ist neu: 2.846,0 Mrd. Euro und 62,8 % statt 2.840 und 63,5 % [19]. Das schließt die Lücke in `daten_finanzen.md` Abschnitt 3.

## 9. Einzelquellen-Register

| Zahl | Güte | Urteil |
|---|---|---|
| 16 DIW-Werte | Institut, Originaldatei | HÄLT (single), außer S05, S07, S11, S13 |
| Anteil Neuanlagen 21 % und 49 % (K01) | Lobbyregister | NACHRECHERCHIEREN |
| 485.240 syrische Leistungsberechtigte | Ratgeberseite | NACHRECHERCHIEREN bei der Bundesagentur |
| 2,8 Aktivrente laut IW | Suchauszug | ERSETZEN, Gesetz beziffert 0,89 |
| ifo 3, 17 und 70 (W01) | Pressemitteilung des Instituts | HÄLT (single), aber keine Haushaltszahl |
| 9,53 je 10 Monate (R02) | Zusammenfassung einer Auftragsstudie | HÄLT (single) |
| 6,4 Asylbewerberleistungen 2024 | Suchauszug | NACHRECHERCHIEREN, Wert 2025 nötig |
| ODA 26 Mrd. Euro und Anteile | Suchauszug | NACHRECHERCHIEREN |

## 10. Annahmen-Register

| Annahme | Gekennzeichnet | Was sie ersetzen würde |
|---|---|---|
| F01: Inanspruchnahme 75 %, Geschwister, Bürgergeld | teils | Mikrosimulation mit Haushaltsdaten |
| R01: 10 % Steuerrückfluss | ja | Steuermodell mit Rentnerhaushalten |
| T05: Einkommensverteilung (eigene) | ja, hier | Steuermodell des DIW oder BMF |
| K03: Strompreiswirkung (eigene) | ja, hier | Strommarktmodell oder EEG-Prognose der Netzbetreiber |
| D01: haushaltswirksame Basis 13 bis 14 (eigene) | ja, hier | ODA-Aufteilung 2025 nach Finanzierungsquelle |
| E01, D01: "drastisch" 50 %, "deutlich" 30 % | ja | keine Messung möglich, Auslegung |
| A01: Kürzungssätze | ja | Daten der Bundesagentur nach Beitragsjahren |
| ASY1, ASY2: Anteil in Arbeit | ja | Verknüpfung Ausländerregister und Beschäftigungsstatistik |

## 11. Kleinere Abweichungen

- Seitenzahlen: T03 sowie C01 bis C03 stehen auf S. 148, nicht 147. Auf S. 20 kommt der Ehe-Start-Kredit nicht vor.
- A01 verweist auf "BG3". Diesen Posten gibt es nicht.
- S07 ist Klasse A, obwohl das DIW nur eine Pauschale nennt.
- Die Geburtenbasis wechselt: 2025 bei S16 und R06, ältere Jahrgänge bei F01.
- Uneinheitliche Basisjahre: Ist 2025, Recht 2025, Finanzplan. Das Modell braucht eine einzige Grundlinie.

## 12. Freigegebene Prüfpunkte (geprüft und hält)

Skript und Summen. Übernahme der DIW-Tabelle. Rechenweg und Basis 379,4 bei R01. S09 gegen S10. Prämie nur einmal gezählt. Elterngeld abgezogen. EEG getrennt vom Klimafonds. Nettokreditaufnahme 2026 bis 2030. Defizit 132,1. Verschiebungen in Summe null. Die 24,8 Mrd. Euro Flüchtlingsausgaben werden nirgends doppelt addiert.

## 13. Offen

- Beschluss der Einkommensteuerreform 2027 und des Rechtswechsels für Ukrainer: bis heute nicht belegt.
- Frühstart-Rente: Beschluss nur aus Fachpresse, Bundesgesetzblatt nicht gelesen.
- Wortlaut von Ragnitz und Thum: weiter nicht verfügbar.
- Vorzeichen und Höhe der Wechselwirkungen im Steuerpaket.
- Rundfunkanstalten in der Statistik: Staat oder Unternehmen.
- Kosten je Schüler und Kindergeldfälle syrischer Familien: eigene Überschlagsrechnung, nicht an der Quelle geprüft.
- Nicht einzeln geprüft: T03, F04, N02, S06, S08, Posten der Klasse C im Detail.

## 14. Empfehlung vor dem Einbau ins Modell

1. S05, S13, T01, T04, S02 und R06 gegen geltendes Recht stellen, S05 als Verlauf je Jahr.
2. Entscheiden: Tarifeckwerte in die Mitte oder nicht (28). Inflationsausgleich in der Grundlinie oder nicht (bis 55 im Jahr 10).
3. R01 gegen den amtlichen Verlauf des Rentenniveaus rechnen und "Finanzierungsbedarf" nennen.
4. K02, S14 und E01 auf den Finanzplan 2026 bis 2030 umstellen.
5. Als Kernzahl Werte je Jahr zeigen, nicht den Endausbau.

## Quellen

Abruf aller Seiten am 12.12.2026.

- [1] [DIW, Steuermodell zur Wahl 2025, Blatt AfD](https://www.diw.de/steuern2025.xlsx)
- [2] [Drs. 21/323, steuerliches Investitionssofortprogramm, Finanztabelle und Fußnote 3](https://dserver.bundestag.de/btd/21/003/2100323.pdf)
- [3] [Rentenversicherungsbericht 2026, Drs. 21/9300](https://dserver.bundestag.de/btd/21/093/2109300.pdf)
- [4] [IW, "2035 fehlen 34 Milliarden Euro"](https://www.iwkoeln.de/presse/iw-nachrichten/jochen-pimpertz-2035-fehlen-34-milliarden-euro.html), nur Suchauszug
- [5] [BMF-Monatsbericht Januar 2026](https://www.bundesfinanzministerium.de/Monatsberichte/Ausgabe/2026/01/Inhalte/Kapitel-2-Analysen/2-1-abschluss-bundeshaushalt-ktf-svik-2025.html)
- [6] [Finanzplan 2026 bis 2030, Drs. 21/7301, Tabellen 11, 13, 14, 16 und 20](https://dserver.bundestag.de/btd/21/073/2107301.pdf)
- [7] [Drs. 21/8235, Entwurf Einkommensteuerreformgesetz 2027](https://dserver.bundestag.de/btd/21/082/2108235.pdf)
- [8] [ifo, Wiedereinführung der Wehrpflicht](https://www.ifo.de/pressemitteilung/2024-07-10/wiedereinfuehrung-der-wehrpflicht), nur Suchauszug
- [9] [Destatis, Staatsdefizit 1. Halbjahr 2026, korrigierte Fassung](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/08/PD26_305_813.html)
- [10] [Bundesregierung, Luftverkehrsteuer](https://www.bundesregierung.de/breg-de/aktuelles/senkung-luftverkehrsteuer-2418542) und [Drs. 21/5688](https://dserver.bundestag.de/btd/21/056/2105688.pdf), nur Suchauszug
- [11] [Bundestag, Anhörung zur Einkommensteuerreform](https://www.bundestag.de/dokumente/textarchiv/2026/kw45-pa-finanzen-est-1225814)
- [12] [Drs. 21/1974, Steueränderungsgesetz 2025](https://dserver.bundestag.de/btd/21/019/2101974.pdf)
- [13] [Drs. 21/2673, Aktivrentengesetz](https://dserver.bundestag.de/btd/21/026/2102673.pdf)
- [14] [Drs. 21/3539, Rechtswechsel Ukraine](https://dserver.bundestag.de/btd/21/035/2103539.pdf)
- [15] [transparent-beraten.de, Änderungen 2027](https://www.transparent-beraten.de/2026/12/09/aenderungen-regelungen-2027/), Fachpresse
- [16] [Bundesregierung, Energiekosten](https://www.bundesregierung.de/breg-de/suche/niedrigere-netzentgelte-2382396), nur Suchauszug
- [17] [Destatis, Asylbewerberleistungen 2025](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/09/PD26_322_222.html)
- [18] [KfW Research, Chartbook Bundeshaushalt August 2026](https://www.kfw.de/PDF/Download-Center/Konzernthemen/Research/KfW-Research-Chartbook/KfW-Research-Chartbook-Bundeshaushalt-August-2026.pdf)
- [19] [Eurostat, gov_10dd_edpt1, Stand 21.10.2026](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10dd_edpt1?format=JSON&lang=EN&geo=DE&sector=S13)
