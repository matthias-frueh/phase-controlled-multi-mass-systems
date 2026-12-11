# Datensätze

**Simulationsausgabe, keine Messdaten.** Das gilt für alle Dateien in diesem Verzeichnis; gemessene Daten
existieren nicht. Beim Zitieren immer als Simulation kennzeichnen.

Lizenz dieses Ordners: CC BY 4.0, siehe [`../LICENSE-CC-BY-4.0`](../LICENSE-CC-BY-4.0). Namensnennung: „Matthias Früh, PCMMS“, https://github.com/matthias-frueh/phase-controlled-multi-mass-systems

Herkunft: erzeugt mit der Referenz-Engine [`../code/pcmms_v3a_phasen_sweep.py`](../code/pcmms_v3a_phasen_sweep.py)
(19×19-Sweep), mit [`../code/finesweep.py`](../code/finesweep.py) (2°-Feinsweep) und mit
[`sinsweep.py`](../docs/arbeitspapier/sinus_sensitivitaet_2026-09-05/sinsweep.py) (Sinus-Sweep; Parameter aus der
Engine, Sinus- statt Egg-Profil). Engine-Stand im Repository:
Commit `1f75564` vom 20.09.2026, mit dem Engine und Datensätze gemeinsam abgelegt wurden. Ein Erzeugungsdatum
ist in den CSV-Dateien nicht hinterlegt. Eigene Herkunft und eigene Laufparameter haben die Regime-Langläufe
`regime_2400s*.csv` (Erzeugungsskript nicht überliefert) und die Attraktorkarten `einzugsgebiete_v1_kandidat*.csv`;
siehe ihre Einträge.

Gemeinsamer Parametersatz (identisch mit dem Abschnitt „Simulationsstand“ der [README](../README.md);
Variablennamen aus [`../code/pcmms_v3a_phasen_sweep.py`](../code/pcmms_v3a_phasen_sweep.py), Block „Systemparameter“):
M = 0,650 kg Gesamtmasse (drei Module à M/3; der Rahmen ist masselos, die gesamte Masse bewegt sich
mit den Modulen) · g = 9,81 m/s², M·g = 6,3765 N · f = 10 Hz ·
Egg-Profil: Halteanteil pro Zyklus 0,65 (`THOLD`), Anteil der schnellen Phase 1 − THOLD = 0,35 (`TFAST`),
Hold-Radius oben 5 mm (`RTOP`), Radius unten (schnelle Phase) RTOP·TFAST/THOLD ≈ 2,69 mm (`RBOT`, C¹-stetig),
Hub (Spitze-Spitze) RTOP + RBOT ≈ 7,69 mm ·
Kontakt: linear-elastisch K = 10⁴ N/m, viskos C = 16 N·s/m (ζ ≈ 0,1), unilateral (nur Druck, keine Zugkraft) ·
RK4, Δt = 50 µs · 15 s je Konfiguration, davon 5 s Einschwingen; ausgewertet werden die letzten 10 s.

## Spalten

| Spalte | Bedeutung |
|---|---|
| `phi2_deg`, `phi3_deg` (bzw. `phi2`, `phi3`) | Phasenlage von Modul 2 und 3 gegen Modul 1, in Grad |
| `F_mean` | Zeitmittel der Kontaktkraft, in N; Erwartung M·g = 6,3765 N (Kontrollgröße, kein Ergebnis) |
| `F_skew` | Schiefe γ₁ der Kontaktkraft-Wellenform, dimensionslos |
| `liftoff` | Anteil der Auswertezeit ohne Kontakt, in Prozent |
| `F_max`, `F_min` | Maximum und Minimum der Kontaktkraft, in N |
| `peak_ratio` / `asym` | Asymmetrieverhältnis A = (F_max − M·g)/(M·g − F_min), dimensionslos. Die Spalte heißt im Code `peak_ratio`, berechnet aber A und nicht F_max/⟨F⟩ |
| `R` (nur Sinus-Sweep) | Resultierende der drei Phasenzeiger, R = \|1 + e^{iφ₂} + e^{iφ₃}\|, dimensionslos |

## Dateien

### `sweep_19x19.csv` — Grobraster, 361 Konfigurationen
Erzeugt mit [`../code/pcmms_v3a_phasen_sweep.py`](../code/pcmms_v3a_phasen_sweep.py) (N_GRID = 19). Raster über [0°, 360°)² mit Schrittweite
360°/19 = 18,947° ohne doppelten Randpunkt (`endpoint=False`). Die Punkte (120°, 240°) und (240°, 120°)
liegen deshalb nicht exakt auf dem Raster.
Kennzahlen: ⟨F⟩ Median 6,3765 N, Spannweite 6,3330–6,3832 N (Randterm des Auswertefensters bei hohem
Liftoff; zum Tiefstwert siehe unten) · Schiefe −0,288 … +1,979 · Liftoff 0–76,2 % · F_max bis 50,55 N · F_min bis 2,88 N ·
12 Rasterpunkte liftoff-frei.
Bekannte Eigenheiten: Das Minimum 6,3330 N bei (0°, 208,421°) ist ein Artefakt der Festschritt-Integration
(RK4, Δt = 50 µs). In der Engine schwingt die Bahn dort scheinbar länger als 5 s ein; wie lange, hängt von der
letzten Stelle der Phasenangabe und vom Zeitschritt ab. Ereignisgenau gerechnet
([`../code/ereignisloeser.py`](../code/ereignisloeser.py), Test `test_hotspot_fenster_5_15`) liegt die Bahn ab
etwa 5 s auf dem stationären Orbit (Wiederkehrtoleranz 1 mm/s; mit strengerem Wiederkehrkriterium (10⁻⁸ bzw. 10⁻⁹ m/s) nach 9 bis 10 s); im
Fenster 5–15 s gilt ⟨F⟩ − M·g = +0,02 mN, Liftoff 75,08 % und F_max 38,5 N statt 44,1 N. Die rund −0,5 mN,
die die Engine dort in späten Fenstern liefert, sind der Rest der Rechteckmittelung bei Δt = 50 µs (bei
halbiertem Zeitschritt je nach Fenster zwischen etwa −0,07 und +0,05 mN), kein stabiles Plateau; im
stationären Zustand gilt ⟨F⟩ = M·g. Im Liftoff-Bereich ist die Karte nicht eindeutig: Die Umbenennung der Module ändert die Physik nicht,
trotzdem landen gleichwertige Rasterpunkte teils in verschiedenen stationären Zuständen, etwa (0°, 113,684°)
mit 75,6 % und (246,316°, 246,316°) mit 18,2 % Liftoff. Die Werte einzelner Liftoff-Punkte hängen damit von der
Startbedingung ab. Gestartet wird bei t = 0 mit statisch eingedrückter Feder (z₀ = −M·g/K); die Module haben
dabei schon ihre Profilgeschwindigkeit, ein Gleichgewichtszustand ist der Start also nicht.
Eine Nachrechnung dieses Rasters mit adaptivem Burn-in (13.09.2026) liegt unter
[`../docs/arbeitspapier/nachrechnung_2026-09-13/`](../docs/arbeitspapier/nachrechnung_2026-09-13/).

### `finesweep_2deg_120_240.csv` — 2°-Feinraster, 441 Konfigurationen
Erzeugt mit [`../code/finesweep.py`](../code/finesweep.py) (vektorisierte Reproduktion der Engine mit identischen Parametern,
gegen [`sweep_19x19.csv`](sweep_19x19.csv) geprüft mit `--validate`: Liftoff-arme Punkte stimmen auf sechs
Nachkommastellen, am Punkt (0°, 0°) mit 75,8 % Liftoff weicht F_mean um 1,7·10⁻⁴ N ab —
Unterschied der Auswertungsreihenfolge zwischen skalarer und vektorisierter Fassung). Fenster φ₂ ∈ [100°, 140°],
φ₃ ∈ [220°, 260°], Schrittweite 2°.
Kennzahlen: F_min-Maximum 5,3304 N bei (120°, 240°), entlang φ₃ = 240° linear abfallend mit ≈ 0,23 N je Grad
zu kleineren φ₂ und ≈ 0,19 N je Grad zu größeren φ₂ (0,77 N bei φ₂ = 100°, 1,62 N bei 140°; Resonanzwert von
K = 10⁴ N/m, weil 2f/f_n = 1,013; bei festem ζ und K = 3·10⁴ … 10⁷ N/m 0,09–0,12 N je Grad, siehe
`../code/linear_solver.py --harmonics`) · 90,7 % des Fensters liftoff-frei ·
|⟨F⟩ − M·g| ≤ 0,2 mN durchgehend.
Nach der CSV schreibt [`../code/finesweep.py`](../code/finesweep.py) die Datei `series_regime.npz` ins
Arbeitsverzeichnis: Kontaktkraft N(t) über 0,3 s ab Ende des Einschwingens für (0°, 0°), (151,579°, 265,263°) und
(120°, 240°); Arrays `t` (s), `F` (N, eine Spalte je Punkt, 5999 × 3), `phi2`, `phi3`. Die Datei ist ein Laufartefakt
(`.gitignore`), liegt nicht im Repository und wird mit dem Skript neu erzeugt.

### `sweep_7x7_sinus.csv` — Kontrollsweep mit Sinusprofil, 49 Konfigurationen
Gleiche Engine-Parameter, aber sinusförmiges statt Egg-Bewegungsprofil; Raster 7×7 über [0°, 360°),
Schrittweite 360°/7. Ergebnis: Ohne Liftoff ist die Schiefe exakt null; die Phasenkarte kollabiert auf
die Zeigersumme R.
Erzeugt mit [`sinsweep.py`](../docs/arbeitspapier/sinus_sensitivitaet_2026-09-05/sinsweep.py) aus der Arbeit vom
05.09.2026; Skript, Amplitude und Prüfung sind am 16.11.2026 unter
[`../docs/arbeitspapier/sinus_sensitivitaet_2026-09-05/`](../docs/arbeitspapier/sinus_sensitivitaet_2026-09-05/)
nachgetragen. Das Skript übernimmt die Parameter aus der Engine und rechnet mit eigener RK4-Schleife (Schritt, Start
und Auswertefenster wie dort); ersetzt ist das Profil. Die Sinusamplitude steht dort in `A_sin.txt`:
A = 0,0038461573223484992 m, der halbe Hub, den `a_sin.py` aus der zweimal numerisch integrierten Beschleunigung des
Egg-Profils bestimmt. Das sind 3,48 nm mehr als (RTOP + RBOT)/2 (relativ 9,0·10⁻⁷); der Hub ist mit 7,69 mm
Spitze-Spitze derselbe wie beim Egg-Profil.
Nachrechnung vom 16.11.2026 (`pruefung_2026-11-16.py` mit Ausgaben im selben Ordner), auf einem Rechner (Linux x86-64):
Mit Python 3.13.18, numpy 2.5.3, scipy 1.17.1 und pandas 2.2.3 entsteht die Datei bytegleich
(SHA-256 `bd6b33af5547759cc2dfd32ad69cb5ca1a5ba3e704ed314e903ebe24294984ee`). Mit den Paketversionen des Testlaufs
(numpy 2.5.4, scipy 1.18.1, pandas 3.1.1) weicht `F_skew` in 33 der 49 Zeilen in der letzten Stelle ab (höchstens
2,2·10⁻¹⁶); alle anderen Spalten sind bitgleich. Ob die Datei bytegleich wiederkehrt, hängt also an den
Paketversionen.
Bis zum 16.11.2026 stand hier die aus den Daten rekonstruierte Amplitude (RTOP + RBOT)/2. Mit ihr statt A weichen
F_max und F_min der 30 liftoff-freien Punkte in derselben Rechnung um 2,2·10⁻⁶ bis 5,6·10⁻⁶ N ab.
[`../code/linear_solver.py`](../code/linear_solver.py) (`SINUS_AMPLITUDE`) und
[`../code/ereignisloeser.py`](../code/ereignisloeser.py) rechnen weiter mit diesem analytischen halben Hub; ihre
Vergleiche mit dieser Datei (F_max, F_min, Schiefe) haben die Toleranz 10⁻⁴.

### `regime_2400s.csv` — Langläufe über 2400 s an 23 Rasterpunkten, Δt = 50 µs
Grundlage der Regimeanalyse v1.2 (Linie A;
[`../docs/regimeanalyse_v1_2_2026-09-28.md`](../docs/regimeanalyse_v1_2_2026-09-28.md), §1–§4): eine Zeile je Punkt
mit stroboskopischen Kenngrößen eines Langlaufs mit Festschritt-RK4 (`dt` = 5·10⁻⁵ s); 23 Zeilen, die 23 ursprünglich
auffälligen Punkte des 19×19-Rasters (Notiz §14). Modell laut Notiz das v3a-Modell der Engine (§0; Beispielrechnung
mit C = 16 N·s/m in §5.1); weitere Parameter stehen nicht in der Datei. **Das Erzeugungsskript ist nicht
überliefert:** Weder das Repository noch seine Historie enthalten ein Skript mit diesen Spaltennamen. Startzustand,
Einschwingdauer, Auswertefenster und Wiederkehrkriterium stehen weder in der Datei noch in der Notiz; die Datei ist
aus dem Repository nicht reproduzierbar und unverändert übernommen (Paket vom 22.10.2026). Die Tabelle in §3 der Notiz
gibt `recur_frac`, `recur_switches`, `passk`, `meanv` und `sdv` beider Dateien gerundet wieder.

| Spalte | Bedeutung, soweit die Notiz sie erklärt |
|---|---|
| `i2`, `i3` | Punkt im 19×19-Raster als Indexpaar 0…18 für Modul 2 und 3; in der Notiz als (i2, i3) geschrieben |
| `cycles`, `dt` | 24 000 in allen Zeilen (in der Notiz nicht erklärt) und Zeitschritt in s |
| `passk` | Periode k, mit der das Periodenkriterium erfüllt ist; 0: keine (in der Notiz „–“) |
| `bestk` | „bestes k“ (§4, §13) |
| `meanv`, `sdv` | Mittelwert und Streuung der stroboskopischen Proben ż(nT); kein kontinuierliches Zeitmittel der Geschwindigkeit und keine Netto-Drift (§3, §7) |
| `recur_frac` | Wiederkehranteil der stroboskopischen Folge; 1: vollständig wiederkehrend (§2) |
| `recur_switches` | Zahl der Wechsel zwischen Wiederkehr und Nichtwiederkehr (§2) |
| `bestjv`, `bestjz`, `meanz`, `sdz`, `minv`, `maxv`, `zlast`, `vlast` | in der Notiz nicht erklärt (`bestjv`, `bestjz` nur in §1.1 aufgezählt) |

Bekannte Eigenheiten: Festschritt-RK4 über die Kontaktumschaltung. Nach der Notiz ist die Klassifikation ihrer Gruppen
C und D mit diesem Integrator nicht konvergiert (§5.2); nach der Abnahme von AP-03
([`../docs/abnahme_ap02_ap03.md`](../docs/abnahme_ap02_ap03.md)) ist eine Δt/2-Differenz im Kelvin-Voigt-Hüpfbereich
keine Fehlerschätzung. Eine eigene [Vergleichsrechnung vom Dezember 2026](../rechnungen/langlaeufe_2026-12-10/README.md)
verwendet den Ereignislöser an denselben 23 Punkten. Die Zusatzläufe der Notiz zu (12,17) und
(9,9) (§1.2) gehören nicht zu dieser Datei und liegen nicht im Repository.

Hinweis zur Herkunft (Indiz, kein Nachweis; Stand 16.11.2026): Diese Datei und `regime_2400s_dt2.csv` stimmen in fünf
Punkten mit dem Burn-in-Sweep vom 13.09.2026 überein
([`../docs/arbeitspapier/nachrechnung_2026-09-13/`](../docs/arbeitspapier/nachrechnung_2026-09-13/)).
(1) Alle Werte von `bestk` und alle von null verschiedenen Werte von `passk` stehen in der Liste `K_LIST` des Skripts
`pcmms_sweep_burnin_2026-09-13.py` (Zeile 22). (2) Die Spalten `bestjv` und `bestjz` tragen die Namen der Variablen
`jv` und `jz` seiner Funktion `converged` (Zeilen 40–54). (3) Die Punkte tragen wie in `sweep_19x19_burnin_2026-09-13.csv` die
Indexspalten `i2` und `i3`. (4) Die 23 Punkte sind, in derselben Reihenfolge, genau die 23 Punkte, an denen dieser
Sweep bis 40 s keine Periode erkannte (`period_k` = −1). (5) `passk` ist genau dort von null verschieden, wo
`bestjv` < 10⁻³ m/s und `bestjz` < 10⁻⁴ m gilt; das sind die Toleranzen `TOL_V` und `TOL_Z` des Skripts (Zeile 21).
Das spricht dafür, dass die Tabellen mit einer Ableitung der Skripte vom 13.09.2026 gerechnet wurden. Startzustand,
Einschwingdauer, Auswertefenster und die Definition von `recur_frac` legt es nicht fest, und das fehlende Skript
ersetzt es nicht; die Dateien bleiben aus dem Repository nicht reproduzierbar. Nachzurechnen mit Abschnitt D von
[`pruefung_2026-11-16.py`](../docs/arbeitspapier/sinus_sensitivitaet_2026-09-05/pruefung_2026-11-16.py).

### `regime_2400s_dt2.csv` — dieselben 23 Punkte mit halbiertem Zeitschritt
Wie [`regime_2400s.csv`](regime_2400s.csv): gleiche Spalten, Punkte und `cycles`, aber `dt` = 2,5·10⁻⁵ s („Die zweite
Datei verwendet den halbierten Schritt.“, Notiz §1.1). Der Vergleich beider Dateien ist die Grundlage der Gruppen A–D
der Notiz (§2, §5.2). Erzeugungsskript ebenfalls nicht überliefert; Daten unverändert übernommen. Der Hinweis zur
Herkunft oben gilt für beide Dateien.

### `einzugsgebiete_v1_kandidat*.csv` — Attraktorkarten des V1-Kandidaten (ereignisgenau)
Andere Parameter als oben: V1-Kandidat aus [`../code/auslegung.py`](../code/auslegung.py) (Restmasse 0,350 kg,
drei Module à 0,100 kg, M = 0,650 kg, Egg-Profil THOLD = 0,65, Hub 8 mm Spitze-Spitze, f = 10 Hz,
K = 1,5·10⁶ N/m, ζ = 0,05, Kelvin-Voigt), gerechnet mit dem ereignisgenauen Löser
[`../code/ereignisloeser.py`](../code/ereignisloeser.py) über [`../code/einzugsgebiete.py`](../code/einzugsgebiete.py).
Jede Zeile der Rasterdateien ist ein Wurf (Geschwindigkeitsstoß Δv zur Wurfphase t₀/T auf den Kontaktast) mit allen
Konfigurationsspalten und dem Endzustand (`attraktor`, `periode`, `lambda_pct`, `F_max_N`, `stossspitze_N`, Kraftspitzen
im ganzen Lauf). Methode, Ergebnisse und Grenzen: [`../docs/einzugsgebiete_v1_kandidat.md`](../docs/einzugsgebiete_v1_kandidat.md).

| Dateien | Inhalt |
|---|---|
| `einzugsgebiete_v1_kandidat.csv` | Hauptraster: 27 Laufarten × 16 Wurfphasen × Δv = −1 … +1 m/s (Schritt 0,05), 17 712 Zellen |
| `…_grenzen.csv`, `…_intervalle.csv` | Zustandswechsel per Bisektion (≤ 0,005 m/s); Δv-Intervalle je Laufart, Wurfphase und Attraktor |
| `…_attraktoren.csv`, `…_kennwerte.csv` | gefundene Attraktoren je Laufart; Kennwerte (Anteile, untere Einhüllende des Hüpfens, Rückkehr-Inseln) |
| `…_zeta*.csv` | ζ = 0,02 / 0,10 / 0,20 für sechs Laufarten, 8 Wurfphasen, Schritt 0,1 m/s |
| `…_hc*.csv` | Hunt-Crossley-Gegenstück (n = 1,5) für drei Laufarten, Δv = +0,1 … +1,0 m/s |
| `…_fein*.csv` | Feinprüfung Δv-Schritt 0,01 m/s für L1, drei Schnittpunkte und einen Piloten, 8 Wurfphasen |

Das Einzugsgebiet ist nicht monoton; die Dateien `…_intervalle.csv` geben deshalb Intervalle und keine Schwelle an.
