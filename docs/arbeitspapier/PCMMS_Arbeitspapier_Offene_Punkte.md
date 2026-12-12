# PCMMS-Arbeitspapier — Offene Punkte

Historischer Ausgangsstand: 05.09.2026 · Quelle: PCMMS_Dissertation_v2.tex, **97 Seiten**
· Abgleich mit den Nachträgen vom 2. Oktober 2026: Abschnitt am Ende (03.10.2026) · Abgleich vom 10.11.2026 (Berichtigung zu Anhang C, Literaturprüfung): Abschnitt dahinter
· Nachtrag vom 16.11.2026 (erzeugende Skripte zu den Abschnitten 9.7 und 9.8) · Stand zu Nr. 45 und 46 vom 11.12.2026 am Ende

## Erledigt (05.09.2026)

- [x] 1 Sinus-Profil-Sweep → Kap. 11, Phasenkarte kollabiert auf R; ~~Nocke zwingend~~ (durch Punkt 18 ersetzt;
      überholt durch die Nachträge vom 02.10.2026, siehe Punkt 12)
- [x] 2 Sensitivität k (5 Steifigkeiten, 7×7) und ζ (5 Werte, 4 Regimepunkte)
      → ~~Auslegungsfenster 1 ≲ 3f/f_n ≲ 3, ζ ≲ 0,1; Vorzeichenregel hat Gültigkeitsbereich~~ mit v2.4 zurückgezogen
- [x] 3 Symbolverzeichnis: 23 Einträge ergänzt
- [x] 4 Fazit: sechs Befunde, sieben konkrete weiterführende Arbeiten
- [x] 5 Protokoll angeglichen: ≥100 Zyklen, Konvergenznachweis, drei Pflichtläufe
- [x] 6 Unnummerierte Formeln: Zählfehler, nur 4 reine Notationsdefinitionen, korrekt so
- [x] 7 Kurzfassung (deutsch) und Abstract (englisch) im Vorspann

## Offen — Projektentscheidungen, keine Schreibarbeit

8. ~~Recherche dokumentieren~~ **erledigt 05.09.** — Anhang C: Art, Zeitraum,
   Quellen, Suchbegriffe, Verifikationstabelle aller 21 Einträge, nicht
   aufgenommene Angaben. Keine TODO-Marke mehr im Quelltext.
   *Nachtrag 03.10.2026 (zu den Nachträgen vom 02.10.2026):* Die Verifikation
   belegt Autoren, Titel, Erscheinungsort und Jahr, nicht die Vollständigkeit
   der Felder. Im Literaturverzeichnis fehlen bei mehreren Einträgen ISBN oder
   DOI; Seiten und DOI von Perret-Liaudet/Rigaud 2003 (Teil 2) sind aus dem
   Formelverzeichnis v2.7 übernommen und ungeprüft (Anhang C, Punkt 42).
9. Parameterabgleich: Forschungsrahmen v3_5 (2,2 Hz / 0,80) gegen Simulation
   und Laborplan (10 Hz / 0,65). Nur noch: Forschungsrahmen nachziehen?
   *Nachtrag 22.10.2026:* Der Forschungsrahmen v3.5
   ([`forschungsrahmen_v3_5_2026-05.md`](../linie_b/forschungsrahmen_v3_5_2026-05.md))
   nennt 10 Hz bzw. ≥ 10 Hz (§9.1, §9.2) und T_f/T ≈ 0,8 (Gl. 4), keine 2,2 Hz.
   Die Angabe 2,2 Hz mit 0,650 kg je Modul (Mg ≈ 19,1 N) stammt aus dem Index
   der Ablage („00_INDEX“, außerhalb des Repositorys). Das Anforderungsprofil
   ([`anforderungsprofil_wissenschaftlich_2026-09.md`](../konzepte/anforderungsprofil_wissenschaftlich_2026-09.md),
   §2.1) beschreibt diesen Parameterkonflikt und verweist zur Auflösung auf den
   Code: Dort gelten M = 0,650 kg gesamt (drei Module à M/3) und f = 10 Hz
   (`code/pcmms_v3a_phasen_sweep.py`, [`data/README.md`](../../data/README.md)).
   Offen bleibt nur, im Forschungsrahmen T_f/T ≈ 0,8 (Vorwärtsanteil) gegen den
   Halteanteil 0,65 nachzuziehen (Punkt 23).
10. ~~„Yoshimura et al. 2008“ im Messtechnik-Konzept v2 streichen —
    wahrscheinlich Fehlzuschreibung von Wakou/Ochiai/Isobe 2008.~~ **Für das
    Repository geschlossen 03.10.** — Im Repository steht die Angabe nur in
    Anhang C des Arbeitspapiers unter „Nicht aufgenommene Angaben“, als
    wahrscheinliche Fehlzuschreibung der Arbeit von Wakou, Ochiai und Isobe.
    Das Messtechnik-Konzept liegt nicht im Repository; ob seine gültige
    Fassung die Angabe nicht mehr enthält, ist außerhalb des Repositorys zu
    prüfen.
11. ~~Sechs Lehrbucheinträge prüfen~~ **erledigt 05.09.** — alle sechs halten.
    Beckwith: 6. Aufl. Aug. 2006 (Schlüssel → beckwith2006). DOIs ergänzt:
    Bendat 10.1002/9781118032428, Featherstone 10.1007/978-1-4899-7560-7,
    NIST 10.6028/NIST.tn.1297. ISBNs: Kay, Lanczos, Beckwith.

## Neu durch die Arbeit vom 05.09. entstanden — Auslegung, nicht Text

12. ~~Laborplan V1: Antrieb mit **asymmetrischem Profil** (Nocke oder programmierbarer Aktor); Exzenter/Kurbel bei konstanter Drehzahl ausgeschlossen (Punkt 18).~~
    *Überholt durch die Nachträge vom 02.10.2026:* Im linearen Dauerkontakt setzen Schiefe und N₂ ein Profil ohne Halbwellensymmetrie voraus; N₃ ist mit Halbwellensymmetrie vereinbar und setzt einen dritten Anregungsanteil voraus, der nach Überlagerung und Kontaktübertragung übrig bleibt (ein nicht sinusförmiges Profil enthält ihn nicht zwangsläufig). Im Modell enthält das asymmetrische Profil zweite und dritte Harmonische, das Sinusprofil nur die Grundwelle. Phasenabhängigkeit und Zeltspitze treten auch beim Sinusprofil auf; bei starrer Auflage ist die Steigung am Knick mit dem asymmetrischen Profil etwa doppelt so groß. Welcher Antrieb gewählt wird (Nocke oder programmierbarer Aktor), ist offen und eine Entscheidung des Autors. Exzenter und Kurbel bei konstanter Drehzahl eignen sich für einen Referenzlauf, der den Beitrag der Profilasymmetrie beziffert.
13. ~~Laborplan V1: Wägezelle von 3–5 kg auf **20 kg** bei ungemessener Dämpfung; 10 kg erst nach nachgewiesenem ζ ≥ 0,1 (Punkt 20).~~
    *Überholt durch die Nachträge vom 02.10.2026:* Die Nennlast ist nicht hergeleitet. Sie hängt von offenen Entscheidungen ab (Kontakt, Dämpfungsziel, Umfang von E1, Schutzkonzept) und wird nicht festgelegt. Modellbefund: Bei steifem Kontakt erreichen Hüpfzustände nach einer Störung Stoßspitzen von einigen 100 N bis etwa 1 kN, und auch Würfe, die in den Kontakt zurückkehren, erzeugen etwa 1 kN je m/s Wurfgeschwindigkeit (Kelvin-Voigt; unter Hunt-Crossley bis 2,6 kN bei 1 m/s) ([`einzugsgebiete_v1_kandidat.md`](../einzugsgebiete_v1_kandidat.md); Modellwerte des 1-FG-Modells, nur in der Größenordnung belastbar).
14. Kontaktelement: k und ζ vor der Kampagne messen; ~~Fenster 1 ≲ 3f/f_n ≲ 3, ζ ≲ 0,1~~ Abstand zu den Resonanzlinien 3f/f_n = 3/j (v2.4).

## Stand des Dokuments

101 Seiten · 21 Literatureinträge, ~~alle verifiziert~~ geprüft auf Autoren, Titel, Erscheinungsort und Jahr,
nicht auf Vollständigkeit der Felder (Abgleich 03.10.2026, Punkt 8) · 9 Abbildungen · 48 Gleichungen
· 3 Datensätze (sweep_19x19.csv, sweep_7x7_sinus.csv, sens_k_*.csv)
· kompiliert mit pdflatex/bibtex ohne Warnung · keine unaufgelöste Referenz

## D · Aus externer Prüfung, 05.09.2026 — alle sechs Punkte angenommen

Vorrang: Präzisierung, kein zusätzlicher Umfang.

15. **Äquivalenzlogik statt Nichtsignifikanz.** Spur 1: qualifiziert nur, wenn das
    KI von µ_Δ vollständig innerhalb ±ε_ctrl liegt; außerhalb null → Fehler; breiter
    als Toleranz → unbestimmt. Spur 2 Nullergebnis: KI jeder Differenz innerhalb
    ±ε_phys. Vierter Ausgang „unbestimmt“ wieder einführen. Kap. 10, Kap. 6, Fazit,
    Kurzfassung.
16. **Weicher Kontakt falsch erklärt.** k=10³ ist Isolationsbereich (f > f_n,
    Transmissibilität ≈ 0,66), nicht quasistatisch. Formel N ≈ Mg − (M/3)Σz̈ gehört
    zum steifen Grenzfall. Korrektur in §sens-k, Anhang B, Fazit, Kurzfassung.
17. **R_c = 1,94 ist die quasistatische Schwelle.** Dynamisch ≈ 1,94/1,34 ≈ 1,45.
    Feine R-Abtastung 1,3–1,6 (8 Punkte), Transmissibilitätskorrektur in den Text.
18. **„Nocke zwingend“ → „asymmetrisches Profil zwingend“.** Nocke oder
    programmierbarer Aktor; Exzenter/Kurbel bei konstanter Drehzahl ausgeschlossen.
    *Überholt durch die Nachträge vom 02.10.2026, siehe Punkt 12.*
19. **„Auslegungsfenster“ / „gesichert für ζ ≲ 0,1“ auf „nach Stichproben“
    zurücknehmen.** Kap. 11, Fazit, Kurzfassung.
20. **Lastreserve abschließen:** ≥16·Mg (20-kg-Dose) bei ungemessener Dämpfung;
    ≥10 kg nur nach nachgewiesenem ζ ≥ 0,1. Kap. 7 und Punkt 13 oben.
    *Überholt durch die Nachträge vom 02.10.2026: Nennlast nicht hergeleitet, siehe Punkt 13.*
21. Literaturkandidaten aus der Prüfung, VOR Aufnahme einzeln verifizieren:
    Osadchyy et al. 2023, Korendiy et al. 2026, Chatzinikolaidis et al.
    *Nachtrag 10.11.2026:* Eine Arbeit von Korendiy et al. von 2026 besteht und ist auf der Verlagsseite geprüft (Punkt 45).

### Stand Block D (05.09.2026, abends)
- [x] 15 Äquivalenzlogik, vier Ausgänge, ε_ctrl eingeführt — Kap. 6, 9, 10, 13, Fazit, Kurzfassung, Abstract, §1.5, Symbolverzeichnis
- [x] 16 Weicher Kontakt: Isolationsbereich statt quasistatisch — §sens-k, Anhang B, Kap. 6, Fazit
- [x] 17 R_c: quasistatisch 1,94 → dynamisch 1,45 über Transmissibilität; feine Abtastung bestätigt 1,44–1,48
- [x] 18 „asymmetrisches Profil zwingend“ statt „Nocke zwingend“ — sechs Stellen; überholt durch die Nachträge vom 02.10.2026 (Punkt 12)
- [x] 19 „nach Stichproben“ statt „gesichert“/„Fenster“ — Kap. 11, Fazit, Kurzfassung, Abstract
- [x] 20 Lastreserve zweistufig ~~abgeschlossen~~ — Kap. 7, Kap. 8, Fazit; überholt durch die Nachträge vom 02.10.2026: Nennlast nicht hergeleitet (Punkt 13)
- [x] 21 Literaturkandidaten geprüft und aufgenommen: Osadchyy 2023 (Sensors, DOI 10.3390/s23042170), Gurskyi/Korendiy 2023 (Machines, DOI 10.3390/machines11010097 — „Korendiy 2026“ nicht auffindbar, ersetzt), Chatzinikolaidis 2020 + 2021 (IEEE RA-L). 21 Einträge.
      *Nachtrag 10.11.2026:* „nicht auffindbar“ gibt den Stand der Suche vom 4. und 5. September 2026 wieder. Eine Arbeit von Korendiy et al.
      ist am 08.06.2026 erschienen und am 10.11.2026 geprüft; die Aufnahme von Gurskyi/Korendiy 2023 bleibt bestehen (Punkte 45 und 46).

## Stand 20.09.2026 (v2.1) — Abgleich mit Repository-Stand 2026-09 und Symbolverzeichnis v2.5

- [x] 22 Symbol Θ → β_h (Hold-Zeitanteil), 12 Stellen: Symbolverzeichnis, Tab. 9.1, Anhang Egg-Profil. Symbolverzeichnis v2.5 führt Θ (Dissertation v2) → β_h in der Migrationstabelle.
- [x] 23 „Halteanteil von 0,80“ (Status der Parameter) → Vorwärtsanteil β ≈ 0,80 als andere Profilfestlegung; „Verhältnis nicht geklärt“ ersetzt durch Verweis auf Symbolverzeichnis v2.5 (10.6, 10.7, B.2). Satz „Abgleich steht aus“ bleibt, betrifft die Übertragung auf die Apparatur. Schließt Punkt 9 zur Hälfte; offen bleibt nur: Forschungsrahmen v3_5 nachziehen.
- [x] 24 „kein hinterlegter Datensatz“ (§ Wertebereich, nach Abb. schnitt_nmin) ersetzt durch Feinsweep-Absatz: 2°-Raster, 441 Konfigurationen, N_min-Spitze 5,3304 N bei (120°, 240°), Abfall ≈ 0,23 / 0,19 N je Grad, 90,7 % liftoff-frei, |⟨N⟩ − Mg| ≤ 0,2 mN. Datensatz finesweep_2deg_120_240.csv, zitiert als frueh2026repo (Zenodo 10.5281/zenodo.22864178, GitHub-Tag 2026-09). Anhang A „Datensatz“ ergänzt.
- [x] 25 In Arbeitspapier v2.2 umgesetzt: Titelblatt und Vorspann umgestellt; Hochschul-, Grad- und Betreuungsplatzhalter sowie Prüfungserklärung entfernt; Status- und Versionshinweis ergänzt.

Stand des Dokuments: 101 Seiten · 22 Literatureinträge · 9 Abbildungen · Datensätze sweep_19x19.csv, finesweep_2deg_120_240.csv, sweep_7x7_sinus.csv, sens_k_*.csv · Vorschau-PDF vom 20.09. mit XeLaTeX/Latin Modern gesetzt (Abbildungen aus den JPEG-Exporten).


## Stand 20.09.2026 — Arbeitspapier v2.2

- Redaktionelle Überführung aus `PCMMS_Dissertation_v2_1.tex`; neuer Titelzusatz: „Messrahmen, numerische Referenzfälle und Artefaktkontrolle“.
- Englische Selbstbezeichnung `This working paper`; PDF-Metadaten als Arbeitspapier.
- Fachlicher Haupttext, Anhänge und Literaturbasis aus v2.1 unverändert übernommen; keine neue wissenschaftliche Gesamtprüfung.
- Formelverzeichnis v2.5 unverändert.
- Die neun Abbildungsdateien wurden aus den eingebetteten Bildern der gelieferten Vorschau rekonstruiert und als echte PDF-Dateien beigefügt; keine neuen Plotberechnungen.
- Der Repository-DOI bezeichnet weiterhin das Repository-Paket. Ein DOI für dieses Arbeitspapier wird erst durch dessen eigene Veröffentlichung festgelegt.
- Veröffentlichung auf Zenodo noch nicht vorgenommen. Die übrigen offenen Projektentscheidungen bleiben bestehen.

Aktuelle Ausgabe: 101 Seiten · 22 Literatureinträge · 9 Abbildungen · XeLaTeX/BibTeX; keine unaufgelösten Verweise. Die interne Symboltabelle ist seitenübergreifend gesetzt, überbreite Tabellen wurden angepasst.


## Stand 25.09.2026 — Arbeitspapier v2.3

- [x] 26 Deutung des Basislinienresiduums korrigiert (Kurzfassung, Abstract, 7.8, 9.4, 11.2, 12.2, A.1, A.4, B.4). „Langsame Modulation“ ersetzt durch den Randterm des Auswertefensters, δ = δ_w + δ_Q mit δ_w = Δv_S/(g·T_w), Schranke |δ_w| ≤ 2·v_S,max/(g·T_w) (Gl. 9.3). Neue Tabelle 9.4 mit der Zerlegung aus der Nachrechnung vom 13.09.2026: 315/24/22 Konfigurationen stationär/grenzwertig/nicht stationär, max |δ_w| = 3714 ppm, δ_Q Median 0, max 93 ppm.
- [x] 27 Faktenfehler behoben: „Sämtliche 361 Residuen negativ“ → gemischt, 178 negativ, 167 positiv, 16 null (sweep_19x19.csv). „Mittleres absolutes Residuum 29 ppm“ → Median 29 ppm, Mittelwert 133 ppm. Anzahl λ > 50 % in Tab. 9.2 und A.4 nachgetragen (146).
- [x] 28 Archiv-Höchstwert −6816 ppm als Einschwingen ausgewiesen: ~~Übergang 18,8 s~~, danach Periode 1, δ_w = −2 ppm. Hinweis zur Einschwingkontamination des Archivs im Datensatz-Anhang (λ > 0,5 %-Pkt. an 11 Punkten, γ₁ > 0,02 an 7, N_max > 0,2 N an 9, A > 0,05 an 6).
      *Nachtrag 03.10.2026 (zu den Nachträgen vom 02.10.2026):* Die Einschwingdauer ist ein Artefakt der Festschritt-RK4; sie hängt von der letzten Stelle der Phasenangabe und vom Zeitschritt ab (18,8 / 9,7 / 7,1 / 4,5 s). Ereignisgenau gerechnet (`code/ereignisloeser.py`) liegt die Bahn nach etwa 5 s auf demselben Orbit der Periode 1 (Wiederkehrtoleranz 1 mm/s; mit strengerem Wiederkehrkriterium (10⁻⁸ bzw. 10⁻⁹ m/s) nach 9 bis 10 s), und das Zeitmittel weicht im Fenster 5–15 s um +0,02 mN von Mg ab.
- [x] 29 Symbolverzeichnis des Papiers um δ_w, δ_Q, Δv_S, v_S,max, T_w ergänzt; Bezeichnungen an das Formelverzeichnis angeglichen.
- [x] 30 Belegordner `nachrechnung_2026-09-13` im Quellpaket: Datensatz, 100-s-Klassifikation, Skripte (nur Pfade angepasst), Engine, Ergebnisnotiz.

Offen:
- 31 Karten (λ, γ₁, A, N_min) aus der Nachrechnung neu zeichnen und die 22 nicht stationären Punkte markieren; Periodenkarte mit Randtermklassen als neue Abbildung.
- [x] 32 Formelverzeichnis v2.6 (26.09.2026): δ, δ_w, δ_Q und v_S,max in Abschnitt 3.2 ergänzt, Nachrechnung in die Codezuordnung aufgenommen.
- 33 Rasterabbildungen durch Vektororiginale ersetzen.
- 34 Befunde der Regimeanalyse (Zeitschrittabhängigkeit an Regimegrenzen, Bistabilität der Satelliteninseln) erst nach Abschluss mit exaktem Ereignislöser aufnehmen ([`regimeanalyse_v1_2_2026-09-28.md`](../regimeanalyse_v1_2_2026-09-28.md)).

Aktuelle Ausgabe: 103 Seiten · XeLaTeX/BibTeX · keine unaufgelösten Verweise.

## Stand 26.09.2026 — Arbeitspapier v2.4

- [x] 35 Vorzeichenregel der Schiefe als Mechanismusaussage zurückgezogen; Abschnitt 4.8 neu mit Triadenzerlegung (Gl. 4.15) und Einzelmodul-Gegenprobe (Tab. 4.1). Belege: gegenprobe_2026-09-26/.
- [x] 36 Zweite statt dritte Harmonische auf der Kontaktresonanz (2f/f_n = 1,013); Auslegungsfenster durch Resonanzlinien 3f/f_n = 3/j ersetzt.
- [x] 37 Starrgrenzfall: N ≈ Mg + (M/3)Σz̈ (Punkt 16 hatte „−“).
- [x] 38 Bistabile Satelliteninseln als Modellgrenze (Anhang B.6); kein Rasterpunkt betroffen.
      *Nachtrag 03.10.2026 (zu den Nachträgen vom 02.10.2026):* Das gilt für die Satelliteninseln des Kontaktasts. Im Liftoff-Bereich koexistieren verbreitet mehrere stabile Zustände (mindestens 99 von 361 Rasterpunkten bei drei Starts, Festschritt-RK4); die Rasterwerte sind dort die vom Standardstart gewählten Zustände (Anhang B.6).

39. ~~Formelverzeichnis v2.7: Symbole j, N̂_j, N̂_j⁽¹⁾, Φ_j, T_j, T̃_j, r_j, s und Gl. 4.15, B.6 aufnehmen~~ **erledigt 28.09.**
40. Abbildung γ₁ des Einzelmoduls über 3f/f_n mit Resonanzlinien erwägen (Daten: gegenprobe_2026-09-26, Abschnitt B).
41. Nachrechnung nahe der Liftoff-Grenze mit ereignislokalisierendem Löser.
    Zu Nr. 34 und 41 (11.12.2026) liegt eine [Ereignislöser-Serie an den 23 historischen Langlaufpunkten](../../rechnungen/langlaeufe_2026-12-10/README.md) vor. Eine gezielte Konvergenzfolge nahe der Liftoff-Grenze und die Untersuchung der Einzugsgebiete bleiben offen.


## Abgleich 03.10.2026 — Nachträge vom 2. Oktober 2026

Die Nachträge vom 2. Oktober 2026 (Quelltext von Arbeitspapier v2.4 und Formelverzeichnis v2.7, Exposé,
README und weitere Dokumente; PDFs nicht neu gesetzt, keine neue Versionsnummer vergeben) überholen
einige Einträge oben. Sie sind dort durchgestrichen oder als überholt vermerkt: Punkte 1, 8, 10 (für das
Repository geschlossen), 12, 13, 18, 20, 28, 38 und „Stand des Dokuments“ (05.09.2026). Daraus folgen:

42. Primärquellenprüfung vor jeder Weitergabe des Literaturverzeichnisses: fehlende ISBN/DOI und die aus
    dem Formelverzeichnis übernommenen Angaben zu Perret-Liaudet/Rigaud 2003 (Teil 2) gegen die
    Verlagsseiten prüfen; die 15-%-Angabe zu Perret-Liaudet/Rigaud in Teil 2 von 2003 prüfen; die
    13 Einträge des Literaturabgleichs vom 12.09.2026 und die Kandidaten zu Impact-Oszillatoren
    (Kap. 2.3) vor einer Aufnahme gegen die Primärquellen prüfen.
43. ~~Quelltext und PDF von Arbeitspapier v2.4 und Formelverzeichnis v2.7 weichen seit den Nachträgen
    vom 2. Oktober 2026 voneinander ab. Neusatz und Versionsnummer sind offen (Entscheidung des Autors).
    Titelblatt (Arbeitspapier) und Datum (Formelverzeichnis) nennen weiter 26.09. bzw. 28.09.2026 und sind
    beim Neusatz anzupassen.~~ **erledigt 16.10.** — Neusatz als Arbeitspapier v2.5 und Formelverzeichnis
    v2.8 (16.10.2026); Titelblatt und Datum angepasst, Quelltext und PDF stimmen überein.
44. Formelverzeichnis: Symbol für den Auftrieb einer Hülle anlegen. Die Anforderungsspezifikation Dual-Armführung v0.4
    (29.10.2026, [`../konzepte/anforderungsspezifikation_dual_armfuehrung_v0_4_2026-10-29.md`](../konzepte/anforderungsspezifikation_dual_armfuehrung_v0_4_2026-10-29.md), O-11)
    schlägt F_auf vor; F̄_A ist durch Modell A der Richtungsnotiz v5.2 belegt. Beim Anlegen die Symbolkonflikte M, A,
    R und β beachten (Pflegepunkt der Arbeitsübersicht Technik vom 29.10.2026, nicht im Repository). Das Formelverzeichnis selbst ist nicht geändert
    (29.10.2026).


## Abgleich 10.11.2026 — Berichtigung zu Anhang C und Literaturprüfung

Grundlage ist die [Abgleichnotiz vom 10.11.2026](../abgleichnotiz_2026-11-10_gutachten.md) zu einem simulierten
Fachgutachten und einer Gegenprüfung dazu (Hinweise, keine unabhängige Begutachtung). Quelltext, PDF und
Literaturverzeichnis des Arbeitspapiers v2.5 sind nicht geändert; es gibt keinen Neusatz und keine neue
Versionsnummer.

45. Berichtigung zu Anhang C: Die Angabe „Korendiy et al. 2026“ ist dort als nicht auffindbar geführt
    (Verifikationstabelle und „Nicht aufgenommene Angaben“). Eine Arbeit dieser Autoren aus dem Jahr 2026 besteht:
    Korendiy, Yaniv, Predko, Laushnyk, Dzyubyk, Hrevtsov 2026, Vibroengineering Procedia 62, S. 41–50,
    DOI 10.21595/vp.2026.26165, erschienen am 08.06.2026. Sie ist am 10.11.2026 auf der Verlagsseite geprüft und im
    Volltext gelesen; die Suche vom 4. und 5. September 2026 hat sie nicht gefunden. Der Wortlaut der Berichtigung steht
    als Vorschlag in der Abgleichnotiz, Abschnitt 3.1; er setzt die Aufnahme der Arbeit voraus (Punkt 46) und nennt,
    was ohne Aufnahme entfällt. Ob und wann er eingearbeitet wird, ist offen (E-1 und E-2 der Abgleichnotiz).
46. Aufnahme der geprüften Arbeiten erst nach der Sichtprüfung des Autors
    ([`../neuheitsgrad.md`](../neuheitsgrad.md) §9): Korendiy et al. 2026 ist bibliografisch geprüft; Textvorschlag und
    Folgeänderungen stehen in der Abgleichnotiz, Abschnitte 3.2 und 3.3. Mikus, Olgac, Sipahi 2009 (Control Engineering
    Practice 17, Heft 1, S. 210–220) und Zhan, Xu 2015 (Advances in Mechanical Engineering 7, Heft 3,
    Artikel 1687814015573766) sind nur am Registereintrag geprüft, weil die Verlagsseiten am 10.11.2026 nicht lesbar
    waren; für sie gibt es keinen Textvorschlag. Berührt Punkt 42; ob beides gebündelt wird, ist offen (E-2 der
    Abgleichnotiz).

## Nachtrag 16.11.2026 — Erzeugende Skripte zu den Abschnitten 9.7 und 9.8

Quelltext, PDF und Literaturverzeichnis des Arbeitspapiers v2.5 sind nicht geändert; keine Zahl des Papiers ändert
sich.

47. Belegordner [`sinus_sensitivitaet_2026-09-05/`](sinus_sensitivitaet_2026-09-05/) angelegt: die Skripte der Arbeit
    vom 05.09.2026 zum Sinus-Sweep (Punkt 1; Abschnitt 9.7, Anhang A.2) und zur Steifigkeitsreihe (Punkt 2;
    Abschnitt 9.8, Tabelle 9.8), aus dem Protokoll jener Sitzung übernommen (je eine Zeile für den Pfad der Engine
    angepasst), dazu die Sinusamplitude (`A_sin.txt`), die fünf Raster `sens_k_*.csv` und eine Prüfung mit Ausgaben.
    Die Raster sind am 16.11.2026 neu erzeugt; die Dateien vom 05.09.2026 liegen nicht vor. Ergebnis der
    Prüfung: `data/sweep_7x7_sinus.csv` entsteht bytegleich neu (in der Umgebung, die die LIESMICH des Ordners nennt),
    und die 40 Kennzahlen der Tabelle 9.8 folgen aus den neu erzeugten Rastern. Die Sinusamplitude beträgt
    0,0038461573223484992 m; die Angaben 3,85 mm (Abschnitt 9.7) und 3,846 mm (Anhang A.2) sind Rundungen davon.
    Einzelheiten und Grenzen in der [LIESMICH](sinus_sensitivitaet_2026-09-05/LIESMICH.md) des Ordners.
    Weiter ohne erzeugendes Skript im Repository: die Dämpfungstabelle des Abschnitts 9.8 (Tabelle 9.9, Rechnung an
    vier Regimepunkten) und die Abbildungen 9.5 und 9.6 (`Plots/sinus_kollaps.pdf`, `Plots/sens_k.pdf`; berührt
    Punkt 33).

## Nachtrag 11.12.2026 — Literatur zu § 2.2

Nr. 45 ist mit der Berichtigung in Anhang C erledigt. Zu Nr. 46 ist die Dreimassenstudie von Korendiy et al. (2026) in § 2.2 und im Literaturverzeichnis aufgenommen. Die 13 Kandidaten vom September (Nr. 42) sowie die zweite Korendiy-Arbeit, Tian et al. und Battista et al. sind bibliografisch aufgenommen und eingeordnet. Offen bleiben die Nachweise im Altbestand, die 15-%-Angabe und die gesonderte Impact-/Grazing-Liste (Nr. 42) sowie Mikus/Olgac/Sipahi und Zhan/Xu (Nr. 46).
