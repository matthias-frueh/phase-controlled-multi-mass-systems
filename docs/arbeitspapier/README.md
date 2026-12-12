# PCMMS – Arbeitspapier v2.5

**Wellenformstatistik der unilateralen Kontaktkraft in phasenkontrollierten Mehrmassensystemen** – Messrahmen, numerische Referenzfälle und Artefaktkontrolle. Prä-experimentelles Arbeitspapier, Stand 16.10.2026 mit Literaturnachtrag vom 11.12.2026; eigene Messdaten liegen nicht vor.

- PDF: [`PCMMS_Arbeitspapier_v2_5.pdf`](PCMMS_Arbeitspapier_v2_5.pdf) – Lesefassung mit den Literaturvergleichen in Kapitel 2 und Anhang B, dem Prüfstand in Anhang C und den Nachträgen
  vom 2. und 3. Oktober 2026 (begrenzte Aussagen, Literatur- und Rückzugsvermerke, offene Hardwareentscheidungen,
  Profilasymmetrie und Harmonische). PDF und Quelltext stimmen überein.
- Quelle: `PCMMS_Arbeitspapier_v2_5.tex`, `references.bib`, Abbildungen in `Plots/`
- Belege der Korrektur in v2.4: [`gegenprobe_2026-09-26/`](gegenprobe_2026-09-26/)
- Belege der Korrektur in v2.3: [`nachrechnung_2026-09-13/`](nachrechnung_2026-09-13/)
- Erzeugende Skripte zu den Abschnitten 9.7 (Sinus-Sweep) und 9.8 (Kontaktsteifigkeit), am 16.11.2026 nachgetragen:
  [`sinus_sensitivitaet_2026-09-05/`](sinus_sensitivitaet_2026-09-05/)
- Offene Punkte: [`PCMMS_Arbeitspapier_Offene_Punkte.md`](PCMMS_Arbeitspapier_Offene_Punkte.md)
- Bezeichnungen und Zuordnung zu den Symbolen des Forschungsrahmens: [`../formelverzeichnis/`](../formelverzeichnis/). Die mit v2.4 neuen Symbole führt das Formelverzeichnis ab v2.7.

**Redaktioneller Neusatz (02.11.2026).** Die PDF wird mit pdfLaTeX und eingebetteten Type-1-Schriften neu erzeugt,
um die auf Android beobachteten Buchstabenausfälle in Überschriften zu beheben. Unicode-Zuordnungen der
Schriften unterstützen Kopieren und Suchen. Schreibweise „gaußsches Rauschen“ korrigiert; Fachstand und Version bleiben v2.5.
Der Neusatz vom 02.11.2026 umfasste 112 statt 114 Seiten. Mit dem Literaturnachtrag vom 11.12.2026 umfasst die erweiterte Lesefassung 116 Seiten.
Deutsche Passagen verwenden deutsche Trennmuster (ngerman) mit Ausnahmen für Zusammensetzungen wie
Kontakt-eigenfrequenz. Abstract, englische Suchbegriffe und Literaturtitel verwenden englische Trennmuster;
deutsche Literaturvermerke bleiben als Deutsch ausgezeichnet.

**Berichtigung 10.11.2026.** Anhang C der Oktoberfassung führte die Angabe „Korendiy et al. 2026“ als nicht
auffindbar. Eine Arbeit von Korendiy et al. aus diesem Jahr besteht (Vibroengineering Procedia 62, S. 41–50,
DOI 10.21595/vp.2026.26165, erschienen am 08.06.2026); die Suche vom 4. und 5. September 2026 hat sie nicht gefunden.
Prüfung, Wortlaut der Berichtigung, Textvorschlag und Folgeänderungen stehen in der
[Abgleichnotiz vom 10.11.2026](../abgleichnotiz_2026-11-10_gutachten.md), Abschnitte 2 und 3. Der Literaturnachtrag vom 11.12.2026 übernimmt die Dreimassenstudie in § 2.2 und ins Literaturverzeichnis. Weitere 16 Titel aus den BibTeX-Ergänzungen vom 7. und 8. Dezember sind in Kapitel 2 und Anhang B eingeordnet. Anhang C dokumentiert den Suchstand vom September, die spätere Verifikation und die zwei Einordnungen auf Abstractbasis.

## Änderungen

**v2.5 (16.10.2026).** Lesefassung der Nachträge vom 2. und 3. Oktober 2026, die bisher nur im Quelltext von v2.4 standen: Reichweite der Kontrollgröße begrenzt, Definition von F_min − ⟨N⟩, Antrieb, Kontakt und Nennlast als offene Entscheidungen, der Wert am Punkt (0°, 208,4°) als Folge eines von der Festschritt-Integration verlängerten Einschwingens, Profilasymmetrie und Harmonische, Lücken- und Beitragsaussagen auf Suchbefunde zurückgenommen. Gegenüber diesem Quelltext ändern sich nur Titelblatt, Versionshinweis und Präambel. Einzelheiten im Versionshinweis des Papiers.

**v2.4 (26.09.2026).** Die Vorzeichenregel der Schiefe – negative Schiefe nur, wenn kein Modulpaar gleichphasig läuft – ist als Aussage über den Mechanismus zurückgezogen. Eine Gegenprobe mit einem einzelnen Modul zeigt, dass das Vorzeichen von der Kontaktübertragung abhängt: Beim Referenzparametersatz liegt die zweite Harmonische auf der Kontaktresonanz (2f/f_n = 1,013), und schon bei gut 5 % geringerer Kontaktsteifigkeit ist ein einzelnes Modul im Dauerkontakt linksschief; bei k = 6 944 N/m wird auch die Zweiergruppe (0°, 180°) bei vollem Hub negativ. Außerdem korrigiert: zweite statt dritte Harmonische auf der Resonanz; das frühere Auslegungsfenster 1 ≲ 3f/f_n ≲ 3 ist durch die Resonanzlinien 3f/f_n = 3/j ersetzt; die Näherung für steifen Kontakt lautet N ≈ Mg + (M/3)·Σz̈ (Vorzeichen). Neu sind die Triadenzerlegung der Schiefe im Dauerkontakt und ein Hinweis auf kleine bistabile Inseln der Phasenebene, in denen kein Punkt des 19×19-Rasters liegt. Die Zahlen des Rasters bleiben unverändert. Einzelheiten im Versionshinweis des Papiers.

**v2.3 (25.09.2026).** Deutung des Basislinienresiduums korrigiert: Randterm des Auswertefensters statt „langsamer Modulation“, Vorzeichen der Residuen gemischt statt „alle negativ“.

## Bauen

Vom Repository-Stamm aus:

```sh
(cd docs/arbeitspapier \
  && latexmk -pdf -interaction=nonstopmode -halt-on-error \
       -outdir=../_build/arbeitspapier PCMMS_Arbeitspapier_v2_5.tex \
  && cp ../_build/arbeitspapier/PCMMS_Arbeitspapier_v2_5.pdf .)
```

Benötigt pdfLaTeX mit deutschen Trennmustern, `latexmk`, `bibtex` und Latin Modern
(Debian/Ubuntu: `texlive-latex-extra texlive-lang-german lmodern latexmk`).
Für die veröffentlichte PDF ist dieser pdfLaTeX-Bauweg maßgeblich; die Quelldatei unterstützt weiterhin XeLaTeX/LuaLaTeX.
Die beiliegende PDF verwendet eingebettete Type-1-Schriften mit Unicode-Zuordnung: Latin Modern für Text und
Formeln, ergänzt durch AMS-Symbole. Die Abbildungen sind Rasterbilder, keine Vektororiginale.
