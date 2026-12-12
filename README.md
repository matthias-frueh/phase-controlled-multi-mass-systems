# PCMMS — Phasenkontrollierte Mehrmassensysteme

**Phase-Controlled Multi-Mass Systems**\
Matthias Früh · Unabhängiger Forscher · ORCID [0009-0005-9984-4207](https://orcid.org/0009-0005-9984-4207)\
Stand: 28. September 2026, Nachträge 2., 4., 11., 16. und 22. Oktober 2026 sowie 10. und 11. November 2026 · Status: prä-experimentell (Simulation; keine Messdaten)

---

**Leseführung:** Wo man anfängt und was beim Lesen gilt, steht in [`LESEFUEHRUNG.md`](LESEFUEHRUNG.md).

*Summary (EN):* Pre-experimental study in classical mechanics. A body at rest carries three internally
oscillating masses with adjustable relative phases (φ₂, φ₃). The object of study is the waveform of the
unilateral contact force — skewness, liftoff fraction, asymmetry ratio, minimum force — not its time
average, which is fixed at M·g by the centre-of-mass theorem and serves as the null control. No claim of
reactionless propulsion, gravity modification or mean-force shift is made; an earlier mean-shift result
was identified as a contact-model artefact and retracted. All data here are simulation output. For the
measurement campaign, the draft preregistration v2 makes F_min − ⟨N⟩ and the first three harmonics of the
contact force primary, skewness secondary, the asymmetry ratio descriptive and the liftoff fraction exploratory.
All documents are in German; the working paper v2.5 ([`docs/arbeitspapier/`](docs/arbeitspapier/)) contains an
English abstract.

## Worum es geht

Ein ruhender Körper steht auf einer Unterlage. In seinem Inneren bewegen sich drei Massen periodisch
mit demselben Profil, aber mit einstellbarer relativer Phasenlage (φ₂, φ₃). Untersucht wird, wie diese
Phasenkonfiguration die **zeitliche Form** der Kontaktkraft N(t) zwischen Körper und Unterlage bestimmt —
in der Simulation gemessen an Schiefe γ₁, Liftoff-Anteil λ, Asymmetrieverhältnis
A = (F_max − M·g)/(M·g − F_min) und Minimalkraft F_min. Für die Messkampagne sind nach dem
[Entwurf der Präregistrierung v2](docs/praeregistrierung_v2_entwurf.md) F_min − ⟨N⟩ und die Harmonischen
1–3 der Kontaktkraft N(t) primär, γ₁ sekundär, A beschreibend und λ explorativ.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/prinzipskizze_dark.png">
  <img alt="Prinzipskizze: Körper mit drei Modulen auf einer Unterlage, einseitiger Feder-Dämpfer-Kontakt mit Kontaktkraft N(t) und Gewichtskraft M·g; daneben der Weg der drei Module über eine Periode, gleiches Profil, gegeneinander versetzt um 120° und 240°" src="docs/figures/prinzipskizze_light.png">
</picture>

*Prinzipskizze, kein Simulationsergebnis: Drei Module bewegen je eine Masse mit demselben Profil relativ zum
Körper, versetzt um φ₂ und φ₃; ausgewertet wird die Kontaktkraft N(t) an der einseitigen Auflage. Das Schema
links ist nicht maßstäblich. Rechts das Egg-Profil des Referenzsatzes am Beispiel (120°, 240°); die Parameter
stehen unter [Simulationsstand](#simulationsstand).*

Der Grundsatz des Projekts: **Primär ausgewertet werden nicht Absolutkräfte, sondern Abweichungen der
Kontaktkraft gegen eine Referenz.** Die Referenz ist das Zeitmittel ⟨N⟩ = M·g, das aus dem Schwerpunktsatz
folgt. Es ist kein Ergebnis und kein Forschungsziel, sondern Randbedingung und Kontrollgröße. Die Referenz M·g
gilt für ein Auswertefenster aus ganzen Perioden der eingeschwungenen Systemantwort, wenn der Impulsrandterm
verschwindet und keine weiteren mittleren äußeren Vertikalkräfte wirken (Formelverzeichnis, Abschnitt „Zeitmittel
und endliches Fenster“). Weicht das so gebildete Zeitmittel von M·g ab, ist die Messkette fehlerhaft oder die
Bilanz unvollständig, etwa durch nicht erfasste Lastpfade – nicht die Physik. Umgekehrt qualifiziert ein
unauffälliges Zeitmittel die dynamische Messkette nicht: Verstärkung, Phasenlage, Bandbreite und Drift sind
gesondert zu charakterisieren, und gleichbleibend fehlende Lastanteile bleiben im Differenzvergleich unsichtbar.
Der Untersuchungsgegenstand ist die Wellenform, nicht das Mittel.

Ausdrücklich **nicht** behauptet werden: reaktionsloser Antrieb, Gravitationsmodifikation,
Gewichtsreduktion, Verschiebung des Zeitmittels. Frühere Aussagen zu einer Mittelwertverschiebung, zu
einer gerichteten Netto-Impulsübertragung ohne äußeren Partner und zu einer allgemeinen Vorzeichenregel
der Schiefe sind zurückgezogen. Die Mittelwertverschiebung des Simulationszyklus v3a–v3d war ein Artefakt
eines Kontaktmodells mit vorgeschriebener Eindrückung
([`docs/archiv_vermerk_kernhypothese_v3.md`](docs/archiv_vermerk_kernhypothese_v3.md)); die Vorzeichenregel
ist mit dem Arbeitspapier v2.4 (Abschnitt 4.8) zurückgezogen. Die alten Gleichungen bleiben als Nulllinie dokumentiert.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/wellenformen_dark.png">
  <img alt="Kontaktkraft N(t) über 300 ms für synchrone Phasen (Liftoff 75,8 %), einen Übergangspunkt (Liftoff 10,9 %) und die triphasische Konfiguration (kein Liftoff)" src="docs/figures/wellenformen_light.png">
</picture>

*Kontaktkraft N(t) für drei Phasenlagen aus der Simulation mit dem Referenzsatz (K = 10⁴ N/m), gleiche y-Achse:
synchron hebt der Körper ab und landet mit Spitzen um 40 N, triphasisch bleibt die Kraft in einem schmalen Band
um M·g. Parameter, Befunde und weitere Abbildungen stehen unter [Simulationsstand](#simulationsstand).*

## Zwei Forschungslinien

- **Linie A (primär):** Wellenformstatistik der einseitigen Kontaktkraft eines *ruhenden* Körpers.
  Kein Effektanspruch; ⟨N⟩ = M·g als Erhaltungs-Nullgröße. Dokumente, Code und Daten dieses Repositorys gehören
  zu Linie A; ausgenommen sind die als Linie B oder C gekennzeichneten Unterlagen: die Dokumente in
  [`docs/linie_b/`](docs/linie_b/README.md), die Demonstrator-Unterlagen in [`docs/konzepte/`](docs/konzepte/README.md)
  und [`code/demonstrator/`](code/demonstrator/README.md), die BLDC- und LRA-Sketche des Ballon-Demonstrators in
  [`code/firmware/`](code/firmware/README.md), die Kontrollrechnungen in
  [`rechnungen/linie_b/`](rechnungen/linie_b/) und die Notiz zu Linie C (geparkt) in `docs/konzepte/`.
- **Linie B (optional, separate Apparatur):** gerichtete Nettobewegung durch Impulsübertrag an ein
  umgebendes Medium (Luft); das Medium ist der Reaktionspartner, das Vakuum der Nullfall. Ihre Unterlagen
  liegen gekennzeichnet in [`docs/linie_b/`](docs/linie_b/README.md) (Demonstrator: `docs/konzepte/`,
  `code/demonstrator/`, BLDC- und LRA-Sketche in `code/firmware/`); Messdaten gibt es nicht.

## Schnellprüfung

```bash
pip install -r code/requirements.txt
python3 code/linear_solver.py --validate     # ca. 5 s
```

Der Aufruf gleicht drei gespeicherte Datensätze der RK4-Simulation ([`sweep_19x19.csv`](data/sweep_19x19.csv),
[`finesweep_2deg_120_240.csv`](data/finesweep_2deg_120_240.csv) und `sweep_7x7_sinus.csv`, beschrieben in
[`data/README.md`](data/README.md)) mit der analytischen Lösung für den Dauerkontakt ab, die auf anderem Weg rechnet:
Fourier-Reihe des Profils und Übertragungsfunktion des Kontakts statt Zeitintegration. Geprüft werden an allen
851 Punkten die Einstufung als liftoff-frei oder abhebend, an den 442 liftoff-freien Punkten F_min und F_max
(Toleranz 10⁻⁴ N), Schiefe und A (Toleranz 10⁻⁴) sowie dort die Nullkontrolle |⟨F⟩ − M·g| ≤ 10⁻⁵ N. Die letzte
Zeile der Ausgabe lautet dann „Ergebnis: bestanden“; bei einer Abweichung endet der Aufruf mit Exit-Code 1.
Bestanden heißt: Simulationsdaten und analytische Lösung stimmen überein. Eine wissenschaftliche Bestätigung ist
das nicht. Alle weiteren Aufrufe stehen unter [Nachrechnen](#nachrechnen).

## Inhalt des Repositorys

| Pfad | Inhalt |
|---|---|
| [`LESEFUEHRUNG.md`](LESEFUEHRUNG.md) | Leseführung: Schnelleinstieg, Lesepfade nach Anliegen, Kennzeichnungen, gültige Fassungen, Stolperstellen |
| [`docs/overview.md`](docs/overview.md) | Wegweiser durch die Dokumente, Lesereihenfolge |
| [`docs/was_ist_pcmms.md`](docs/was_ist_pcmms.md) | Einstieg ohne Vorwissen |
| [`docs/werkstattbericht.md`](docs/werkstattbericht.md) | „Wellenform statt Mittelwert“ — der Stand für fachliche Leser |
| [`docs/expose_2026-09.md`](docs/expose_2026-09.md) | Projekt-Exposé (Kernfrage, Stand, messbares Signal, nächster Schritt) |
| [`docs/praeregistrierung_2026-06.md`](docs/praeregistrierung_2026-06.md) | Präregistrierung mit Falsifikationskriterien (Juni 2026, unverändert) |
| [`docs/einordnung.md`](docs/einordnung.md), [`docs/zehn_fragen.md`](docs/zehn_fragen.md) | Einordnung, Abgrenzung, Antworten auf die üblichen Einwände |
| [`docs/neuheitsgrad.md`](docs/neuheitsgrad.md) | Was daran nicht neu ist — und was übrig bleibt |
| [`docs/abgleichnotiz_2026-11-10_gutachten.md`](docs/abgleichnotiz_2026-11-10_gutachten.md) | Abgleich eines simulierten Fachgutachtens und der darauf bezogenen Gegenprüfung (Hinweise, keine unabhängige Begutachtung) mit dem Repository (10.11.2026): drei Literaturangaben geprüft (eine auf der Verlagsseite bestätigt und im Volltext gelesen, zwei nur am Registereintrag), Berichtigung zu Anhang C des Arbeitspapiers als Vorschlag, Beitragsaussagen auf Widerspruchsfreiheit geprüft, Bestandsaufnahme nachrechenbarer Referenzfälle; Notiz, kein Arbeitsauftrag |
| [`docs/literaturabgleich_2026-09-12.md`](docs/literaturabgleich_2026-09-12.md) | Abgleich mit der Ratchet-, Tribologie- und Kontaktdynamik-Literatur. Die zwölf Titel aus § 1.1 und der Konferenzbeitrag aus § 1.2 sind im [Arbeitspapier](docs/arbeitspapier/PCMMS_Arbeitspapier_v2_5.pdf) eingeordnet. |
| [`docs/archiv_vermerk_kernhypothese_v3.md`](docs/archiv_vermerk_kernhypothese_v3.md) | Dokumentierter Rückzug der früheren Hypothese |
| [`docs/regimeanalyse_v1_2_2026-09-28.md`](docs/regimeanalyse_v1_2_2026-09-28.md) | Regimeanalyse v1.2 (28.09.2026, Linie A): Langläufe über 2400 s an 23 Rasterpunkten mit Festschritt-RK4, numerische Gruppen, Reihenfolge Ereignislöser → Basin-Scan → Lyapunov-Test; interne Notiz ohne Chaos-Aussage, mit Vermerk zum heutigen Stand; Daten in [`data/`](data/README.md) |
| [`docs/konzepte/`](docs/konzepte/) | Konzepte zu Laboraufbau, Messtechnik und Steuerung (Mai bis Oktober 2026): Laborplan V1–V3, Gate-Matrix und Anforderungsprofil (außer V1 als Nebeninformation), Mess- und Prüfrahmen, Mehrkanal-Messarchitektur, Sechs-Nadel-Messrahmen mit eingebettetem Dreimassenkörper (Rundum-Messung, [`nadelrahmen_dreimassenkoerper_2026-10.md`](docs/konzepte/nadelrahmen_dreimassenkoerper_2026-10.md)), Ringstruktur und Mehrkanal-Inversion; dazu die Demonstrator-Unterlagen der Linie B, Anwendungs- und Anschlusspapiere (Lageregelung, Robotik) und eine Notiz zu Linie C; als Konzepte gekennzeichnet, nicht umgesetzt ([`docs/konzepte/README.md`](docs/konzepte/README.md)) |
| [`docs/linie_b/`](docs/linie_b/) | Linie B (Stufe S5, AP-28, später): Forschungsrahmen v3.5, Richtungsnotiz v5.2, Skriptkorrekturen, Leitfaden der Skriptprüfung und Prüfarchitektur (Mai bis September 2026), je mit Vermerk zum heutigen Stand; keine Messdaten ([`docs/linie_b/README.md`](docs/linie_b/README.md)) |
| [`docs/plan_ap13_pipelinetest.md`](docs/plan_ap13_pipelinetest.md) | Plan des Pipelinetests (Werkzeug 8 der Präregistrierung v2): Abnahmekriterien, Architektur, Szenarienkatalog, Rechenbudget; erste Softwarestufe umgesetzt, vollständige Kalibrierung offen |
| [`docs/ap11_ap12_ap13_software.md`](docs/ap11_ap12_ap13_software.md) | AP-11 bis AP-13, erste Softwarestufe: Anpassverfahren und Pilotskript, Auswertung Stufe 1 und 2, synthetischer Pipelinetest; Umfang, Aufrufe, Prüfergebnisse, Befunde, Grenzen; dazu [Schnittstellen](docs/ap11_ap12_ap13_schnittstellen.md), [Regelmatrix](docs/ap11_ap12_ap13_regelmatrix.md) und [Kriterienmatrix](docs/ap11_ap12_ap13_kriterien.md) |
| [`docs/arbeitsplan_status.md`](docs/arbeitsplan_status.md) | Bearbeitungsstand der Arbeitspakete AP-01 bis AP-30 (vorhanden, vorläufig, in Bearbeitung, noch nicht umgesetzt, später) und offene Entscheidungen des Autors |
| [`code/`](code/) | Simulations-Engine ([`pcmms_v3a_phasen_sweep.py`](code/pcmms_v3a_phasen_sweep.py)), 2°-Feinsweep ([`finesweep.py`](code/finesweep.py)), analytische Lösung für den liftoff-freien Bereich ([`linear_solver.py`](code/linear_solver.py)), Auslegungswerkzeug für den Arbeitspunkt mit Zellkräften ([`auslegung.py`](code/auslegung.py); Präregistrierung v2 §12, Werkzeug 2), ereignisgenauer Löser mit Einzugsprüfung für Liftoff und Hüpfzustände ([`ereignisloeser.py`](code/ereignisloeser.py)), Attraktorkarten des V1-Kandidaten ([`einzugsgebiete.py`](code/einzugsgebiete.py); Ergebnisse in [`docs/einzugsgebiete_v1_kandidat.md`](docs/einzugsgebiete_v1_kandidat.md)) und Abbildungen ([`plot_figures.py`](code/plot_figures.py)); Paket [`pcmms_auswertung/`](code/pcmms_auswertung/) für AP-11 bis AP-13 (Anpassung, Pilotskript, Auswertung, Generator und Harness des Pipelinetests, nur synthetische Daten); Tests in [`tests/`](tests/) |
| [`code/firmware/`](code/firmware/) | Firmware-Muster (ESP32) der Demonstratoren und Tischtests mit zwei Aktoren; keine V1-Firmware ([`code/firmware/README.md`](code/firmware/README.md)) |
| [`code/demonstrator/`](code/demonstrator/) | Tracking- und Auswerteskripte des Ballon-Demonstrators der Linie B (Video → Höhen-CSV → Drift) und Marker-Tracker des Pendeltests (Pixelkoordinaten ohne Maßstab, passt nicht zum Eingang der Drift-Auswertung); nicht getestet, keine Messdaten ([`code/demonstrator/README.md`](code/demonstrator/README.md)) |
| [`docs/figures/`](docs/figures/) | Abbildungen aus den Simulationsdaten und eine Prinzipskizze des Modells, je in heller und dunkler Fassung |
| [`data/`](data/) | Simulationsausgaben: 19×19-Phasensweep, 2°-Feinsweep, Langläufe der Regimeanalyse (2400 s, 23 Punkte, Erzeugungsskript nicht überliefert) und Attraktorkarten des V1-Kandidaten ([`data/README.md`](data/README.md)) |
| [`rechnungen/`](rechnungen/) | Rechen- und Prüfskripte der Gesamtprojektanalyse 10/2026 mit gespeicherten Ergebnissen und Protokollen: Auslegung, Engine-Prüfung, Kippmoment, Statistik, Symmetrie und Randterm, Linie-B-Kontrollrechnungen, Bewertungen, dazu die Kurzmessungen zum Pipelinetest und die Kontrollrechnung zu den Entscheidungsregeln ([`rechnungen/README.md`](rechnungen/README.md); Simulation und Analytik, historischer Stand 02.10.2026); außerdem die Konzeptrechnung zum Sechs-Nadel-Messrahmen ([`rechnungen/nadelrahmen/`](rechnungen/nadelrahmen/PROTOKOLL.md), 11.10.2026). Nachweisarchiv, für den Einstieg nicht nötig; Kennungen wie „L1a-019“ verweisen auf nicht veröffentlichte Arbeitsdokumente (siehe `rechnungen/README.md`). |

Die Präregistrierung v2 für die Messkampagne liegt als [Entwurf](docs/praeregistrierung_v2_entwurf.md) vor (nicht eingefroren, nicht registriert).
Die Abnahme der Werkzeuge für Auslegung und ereignisgenaue Rechnung dokumentiert [`docs/abnahme_ap02_ap03.md`](docs/abnahme_ap02_ap03.md).

Das Arbeitspapier v2.5 liegt mit Quellen und Nachrechnung in [`docs/arbeitspapier/`](docs/arbeitspapier/), das
Symbol- und Formelverzeichnis v2.8 in [`docs/formelverzeichnis/`](docs/formelverzeichnis/). Die PDFs vom 16.10.2026
enthalten die Nachträge vom Oktober 2026; PDF und Quelltext stimmen überein (Bauanleitung in den README-Dateien
beider Ordner).

## Simulationsstand

Parametersatz der Engine (Simulationsreferenz für alle Zahlen in diesem Repository; Variablennamen aus
[`code/pcmms_v3a_phasen_sweep.py`](code/pcmms_v3a_phasen_sweep.py), Block „Systemparameter“):
M = 0,650 kg Gesamtmasse (drei Module à M/3; der Rahmen ist masselos, die gesamte Masse bewegt sich
mit den Modulen) · g = 9,81 m/s², M·g = 6,3765 N · f = 10 Hz ·
Egg-Profil: Halteanteil pro Zyklus 0,65 (`THOLD`), Anteil der schnellen Phase 1 − THOLD = 0,35 (`TFAST`),
Hold-Radius oben 5 mm (`RTOP`), Radius unten (schnelle Phase) RTOP·TFAST/THOLD ≈ 2,69 mm (`RBOT`, C¹-stetig),
Hub (Spitze-Spitze) RTOP + RBOT ≈ 7,69 mm ·
Kontakt: linear-elastisch K = 10⁴ N/m, viskos C = 16 N·s/m (ζ ≈ 0,1), unilateral (nur Druck, keine Zugkraft) ·
RK4, Δt = 50 µs · 15 s je Konfiguration, davon 5 s Einschwingen; ausgewertet werden die letzten 10 s.
Alle Datensätze sind Simulationsausgaben; **gemessene Daten existieren nicht.**

Namenshinweis: Die Referenz-Engine heißt [`pcmms_v3a_phasen_sweep.py`](code/pcmms_v3a_phasen_sweep.py); der Name wird beibehalten, obwohl das
Kürzel v3a auch den zurückgezogenen Simulationszyklus v3a–v3d bezeichnet. Mit dieser Engine wird das Zeitmittel
⟨F⟩ seit dem Rückzug als Kontrollgröße mit Zielwert M·g ausgewertet, nicht als Ergebnis
([`docs/archiv_vermerk_kernhypothese_v3.md`](docs/archiv_vermerk_kernhypothese_v3.md)).

- **19×19-Phasensweep** (361 Konfigurationen, [`data/sweep_19x19.csv`](data/sweep_19x19.csv)): ⟨F⟩ im Median 6,3765 N = M·g
  (Spannweite 6,333–6,383 N durch den Randterm des Auswertefensters bei hohem Liftoff; der Tiefstwert bei
  (0°, 208,4°) ist ein Artefakt der Festschritt-Integration, siehe [`data/README.md`](data/README.md)) · Schiefe −0,29 … +1,98 ·
  Liftoff 0–76,2 % · F_max bis 50,6 N. Nur 12 Rasterpunkte um (120°, 240°) und (240°, 120°) sind liftoff-frei.
  Im Liftoff-Bereich ist die Karte nicht eindeutig: Physikalisch gleiche Konfigurationen (Module nur umbenannt)
  können in verschiedenen stationären Zuständen landen, etwa (0°, 113,7°) mit 75,6 % und (246,3°, 246,3°) mit
  18,2 % Liftoff. Die Spannweiten gelten, der Wert eines einzelnen Liftoff-Punkts hängt aber von der Startbedingung ab.
- **2°-Feinsweep** um (120°, 240°) (441 Konfigurationen, [`data/finesweep_2deg_120_240.csv`](data/finesweep_2deg_120_240.csv)):
  F_min bildet eine Zeltkurve mit Spitze 5,3304 N genau am Triphasik-Punkt, abfallend mit ≈ 0,23 N je Grad
  zu kleineren φ₂ und ≈ 0,19 N je Grad zu größeren φ₂ · 90,7 % des Fensters liftoff-frei · |⟨F⟩ − M·g| ≤ 0,2 mN durchgehend.
  Die Steigung ist ein Resonanzwert von K = 10⁴ N/m: Die zweite Harmonische liegt mit 2f/f_n = 1,013 auf der
  Kontaktresonanz (|H₂| = 5,03); bei festem ζ und K = 3·10⁴ … 10⁷ N/m beträgt sie 0,09–0,12 N je Grad
  (`python3 code/linear_solver.py --harmonics`). Auch die Höhe der Spitze und die positive Schiefe am
  Triphasik-Punkt sind Effekte des weichen Referenzkontakts (Übertragung der dritten und sechsten Harmonischen).
  Am V1-Kandidaten der Auslegung (steifer Kontakt, von 0,650 kg bewegen sich nur die 0,300 kg der Module,
  Hub 8 mm) beträgt die Spannweite der Zeltkurve 0,56 N (`python3 code/auslegung.py --candidate`), im
  Referenzsatz 4,56 N ([Präregistrierung v2, Anhang A4](docs/praeregistrierung_v2_anhang.md);
  `python3 code/linear_solver.py --section`); der Vergleich trennt den Einfluss des Kontakts nicht von dem der
  bewegten Masse und des Hubs. Die Zahlen des Referenzsatzes illustrieren das Modell; Vorhersagen für V1 sind
  weder sie noch der Auslegungswert des Kandidaten.
- **Profil und Harmonische, allgemein (linearer Dauerkontakt):** Ein halbwellensymmetrisches Profil,
  a(t + T/2) = −a(t), enthält keine geraden Harmonischen. Schiefe und N₂ setzen daher ein Profil ohne
  Halbwellensymmetrie voraus; ohne gerade Harmonische gibt es keine Triade j + l = k und damit keine Schiefe.
  Eine dritte Harmonische ist mit Halbwellensymmetrie vereinbar. N₃ setzt einen dritten Anregungsanteil voraus,
  der nach Überlagerung der Module und Kontaktübertragung übrig bleibt; ein nicht sinusförmiges Profil enthält
  ihn nicht zwangsläufig.
- **Egg- und Sinusprofil im Modell:** Das Egg-Profil enthält zweite und dritte Harmonische; im Dauerkontakt
  treten damit Schiefe, N₂ und N₃ auf, soweit die Phasenlage sie nicht auslöscht. Das Sinusprofil enthält nur
  die Grundwelle und liefert ohne Liftoff weder Schiefe noch N₂ oder N₃. Phasenabhängigkeit und Zeltspitze treten
  auch beim Sinusprofil auf; bei starrer Auflage ist die Steigung am Knick mit dem Egg-Profil etwa doppelt so groß
  (`python3 code/linear_solver.py --section --rigid --mu 0.462`, mit und ohne `--sinus`).
- **Kontaktast analytisch:** Ohne Abheben ist das Modell linear. [`code/linear_solver.py`](code/linear_solver.py)
  berechnet die stationäre Lösung exakt aus Fourier-Reihe des Profils und Übertragungsfunktion des Kontakts
  (ca. 1 ms je Punkt) und trifft alle liftoff-freien Punkte der drei Datensätze auf ≤ 6·10⁻⁶. Die Phasenlage
  wirkt nur über den Faktor (1 + e^{−ikφ₂} + e^{−ikφ₃})/3 auf die k-te Harmonische; bei (120°, 240°) bleiben nur
  Vielfache der dritten Harmonischen übrig. Bleibt diese Lösung überall bei N > 0, existiert ein Kontaktast;
  streng folgt nur aus einem negativen linearen F_min, dass der Körper abhebt. Der Anteil des Phasenraums mit
  Kontaktast (1°-Raster) hängt stark vom Kontaktmodell und vom Anteil der bewegten Masse ab: 4,24 % bei
  K = 10⁴ N/m (Referenz), 76,1 % bei K = 10⁶ N/m mit ζ fest (68,5 % mit C = 16 N·s/m fest), 76,6 % bei starrer
  Auflage, 48,6 % bei K = 10⁴ N/m mit halber bewegter Masse. Bei der Referenz besteht der Kontaktast aus zwei
  Hauptgebieten um (120°, 240°) und (240°, 120°) (2 × 2524 Punkte, 3,90 %), in denen die Engine in allen Proben
  auf dem Kontaktast landet (412 Rasterpunkte der Datensätze vom Standardstart, `--validate`; im 3°-Raster um
  (120°, 240°) 280 Punkte × 7 Starts, nämlich Standardstart sowie ż₀ ∈ {0,5; 1,5; 3,0} m/s × t₀ ∈ {0; 0,05} s,
  je 20 s mit Auswertung der letzten 4 s, `--contact --grid`, ca. 6–8 min; dazu Würfe mit ż₀ = 3 m/s bei
  (98°, 240°) und (148°, 240°), `--contact`), und sechs Satelliteninseln (6 × 74 Punkte, 0,34 %, z. B. um (35°, 116°)). Die Inseln
  sind bistabil: Vom Standardstart der Engine aus hebt der Körper ab (Liftoff ≈ 75,8 %, F_max ≈ 39,5 N), vom
  linearen Orbit aus bleibt er in Kontakt (`python3 code/linear_solver.py --contact`). Die Bistabilität bleibt
  über 200 s und bei halbiertem Zeitschritt bestehen: Bei (35°, 116°) ergibt der Standardstart λ = 75,82 % bzw.
  75,81 % (Δt = 50 bzw. 25 µs), F_max 39,49 bzw. 39,48 N; der Start auf dem linearen Orbit λ = 0 %, F_max 19,81 N.
  Reproduzierbar mit `--contact --long` (ca. 20–25 min). Diese Aussagen gelten für den weichen Referenzkontakt.
  Bei steifem Kontakt sind im Modell auch aus dem Kontaktast heraus Hüpfzustände mit Stoßspitzen von einigen
  100 N möglich ([`docs/einzugsgebiete_v1_kandidat.md`](docs/einzugsgebiete_v1_kandidat.md)).

### Abbildungen

Zeltkurve und Phasenkarten zeigen Simulationsausgaben bei K = 10⁴ N/m, erzeugt mit
[`code/plot_figures.py`](code/plot_figures.py) aus den Dateien in [`data/`](data/). Dasselbe Skript erzeugt die
Prinzipskizze und die Wellenformen N(t) (neu gerechnet, ca. 30 s); beide stehen oben unter
[Worum es geht](#worum-es-geht).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/zeltkurve_dark.png">
  <img alt="F_min entlang φ₃ = 240°: Zeltkurve mit Spitze 5,3304 N bei φ₂ = 120°, 0,77 N bei 100° und 1,62 N bei 140°" src="docs/figures/zeltkurve_light.png">
</picture>

*F_min entlang φ₃ = 240° aus dem 2°-Feinsweep. Bei identischen Modulen folgt aus der Phasengeometrie für
jeden linearen Kontakt ein Knick mit relativem Maximum bei φ₂ = 120°; ob er auch das Maximum der Kurve ist,
hängt vom Kontakt ab (in dieser Simulation ja). Die Höhe der Spitze und die Steigung der Flanken hängen von
der Kontaktsteifigkeit ab.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/phasenkarten_dark.png">
  <img alt="Phasenkarten des 19×19-Sweeps: Schiefe und Liftoff-Anteil über φ₂ und φ₃; liftoff-frei nur nahe (120°, 240°) und (240°, 120°), negative Schiefe dort und schwach im Übergangsbereich" src="docs/figures/phasenkarten_light.png">
</picture>

*Schiefe und Liftoff-Anteil über den ganzen Phasenraum. Liftoff-freier Kontakt tritt nur in der Nähe der
triphasischen Konfigurationen auf (höchstens 28° entfernt). Deutlich negative Schiefe (−0,2 bis −0,29) liegt
bis 40° um diese Punkte, schwach negative (bis −0,08) reicht weiter in den Übergangsbereich. Im Liftoff-Bereich hängt der Wert einzelner Zellen von der
Startbedingung ab (siehe oben).*

Die Auslegung eines physischen Aufbaus (Bewegungsprofil, Wägezellen, Kalibrierung bei intermittierendem
Kontakt) ist davon getrennt und offen; siehe [`docs/expose_2026-09.md`](docs/expose_2026-09.md), Abschnitt „Nächster Schritt“.
Dort sind die offenen Entscheidungen des Autors zu Antrieb, Hardwarestand, Geometrie, Kontakt und Dämpfung,
Umfang von E1, Messkette und institutioneller Anbindung mit ihren Optionen aufgeführt. Die vorhandenen Konzepte zu
Laboraufbau, Messtechnik und Steuerung liegen als Konzepte in [`docs/konzepte/`](docs/konzepte/), der
Bearbeitungsstand aller Arbeitspakete in [`docs/arbeitsplan_status.md`](docs/arbeitsplan_status.md).

## Nachrechnen

```bash
pip install -r code/requirements.txt
cd data
python3 ../code/finesweep.py --validate      # prüft die Feinsweep-Engine gegen sweep_19x19.csv
python3 ../code/pcmms_v3a_phasen_sweep.py    # voller 19×19-Sweep, schreibt nach ~/pcmms_outputs_v3a_sweep
python3 ../code/linear_solver.py --validate  # analytische Lösung gegen alle drei Datensätze (ca. 5 s)
python3 ../code/plot_figures.py              # Abbildungen nach docs/figures/ (ca. 40 s)
python3 ../code/auslegung.py --candidate     # Auslegung des V1-Kandidaten: Laufarten, Zellreserven, Prüfung §5.3 (ca. 2 s)
python3 ../code/ereignisloeser.py --point 35 116 --orbit   # ereignisgenau: Satelliteninsel, beide Zustände (ca. 5 s)
cd .. && python3 -m pytest tests -q          # Testsuite (ca. 7–13 min je nach Rechner; lange Tests mit PCMMS_SLOW=1)
python3 code/pcmms_auswertung kette --szenario A04-R4 --stufe L1 --seed 7 --ebene H --band 20 600 \
  --profil ENTW-2026-10 --red bootstrap_B=200,h3_mc=1000,eps_ctrl_datensaetze=300 --n-min 18 --ausgabe /tmp/pcmms_kette
                                             # synthetische Kette Generator → AP-11 → AP-12 → Bewertung (ca. 5 s)
```

Der vollständige 19×19-Sweep braucht je nach Rechner 30–60 Minuten; das Skript ist checkpoint-fest.

### Testsuite und Rechenumgebung

Bestandene Tests heißen: Die Software rechnet wie geprüft. Eine wissenschaftliche Bestätigung ist das nicht; alles
im Repository ist Simulation oder Analytik.

- **Erwartetes Ergebnis.** Stand `805653d` (14.11.2026), `python3 -m pytest tests -q`: „636 passed, 8 skipped“.
  Übersprungen sind die langen Tests (`PCMMS_SLOW=1`).
- **Automatischer Lauf.** Bei jedem Pull Request gegen `main` rechnet GitHub dieselbe Testsuite
  ([`.github/workflows/pytest.yml`](.github/workflows/pytest.yml): Ubuntu 24.04, Python 3.13). Die Paketversionen
  dieses Laufs stehen in [`.github/constraints-ci.txt`](.github/constraints-ci.txt); lokal mit denselben Versionen:
  `pip install -r code/requirements.txt -c .github/constraints-ci.txt`. Rechenkern und Thread-Zahl sind nicht
  festgelegt, kein Test ist abgewählt.
- **Vergleich in zwei Stufen.** Gleitkommaergebnisse hängen in den letzten Stellen vom Rechner ab (Prozessor,
  Rechenkern der BLAS-Bibliothek, Thread-Zahl). Exakte Inhalte – Laufköpfe, Entscheidungen, Seeds, Zählgrößen –
  vergleichen die Tests exakt, berechnete Zahlenfelder über Kennwerte je Feld mit Toleranz
  ([`code/pcmms_auswertung/kennwerte.py`](code/pcmms_auswertung/kennwerte.py)): je Eintrag τ = 10⁻¹⁰·M + 10⁻¹²; M ist
  der größte Betrag des Feldes. In der Messreihe (zehn Rechenumgebungen auf einem Rechner: Rechenkern, Thread-Zahl
  und Rechenwege von NumPy variiert) war diese Toleranz zu höchstens 0,054 % ausgeschöpft (Bericht, Abschnitt 1).
  Grenze: Die Änderung eines einzelnen Eintrags erkennen die Kennwerte erst oberhalb von n·τ, n ist die Zahl der
  Einträge des Feldes (Bericht, Abschnitt 5).
- **Bitgleichheit nur auf Verlangen.** `PCMMS_BITGLEICH=1 python3 -m pytest tests -q` verlangt zusätzlich, dass die
  hinterlegten Prüfsummen berechneter Felder bitgleich wiederkehren. Das gilt nur in der Umgebung ihrer Erzeugung
  (OpenBLAS-Rechenkern SkylakeX, zlib 1.3); in anderen Umgebungen schlagen diese Prüfungen fehl, ohne dass ein
  Fehler vorliegt.

Bericht mit Messreihe, Begründung der Toleranz und offenen Punkten:
[`docs/kennwerte_untersuchung_2026-11-13/bericht.md`](docs/kennwerte_untersuchung_2026-11-13/bericht.md).

## Zitieren

Siehe [`CITATION.cff`](CITATION.cff). Archivierter Stand 2026-09 auf Zenodo: https://zenodo.org/records/22864178.
Frühere Stände (April–Mai 2026) liegen auf Zenodo unter *Früh, Matthias*; sie
dokumentieren den Weg, nicht den aktuellen Stand.

## Lizenz

- Code in [`code/`](code/): MIT, siehe [`LICENSE`](LICENSE).
- Dokumente in [`docs/`](docs/) und Daten in [`data/`](data/): CC BY 4.0, siehe [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0).
  Namensnennung: „Matthias Früh, PCMMS“, https://github.com/matthias-frueh/phase-controlled-multi-mass-systems
- Skripte in `rechnungen/` und Tests in `tests/`: MIT (wie `code/`); Protokolle, Ausgaben und Daten in `rechnungen/`:
  CC BY 4.0 (wie in `rechnungen/README.md`).
- Ausnahme: Die Python-Skripte in
  [`docs/arbeitspapier/nachrechnung_2026-09-13/`](docs/arbeitspapier/nachrechnung_2026-09-13/),
  [`docs/arbeitspapier/gegenprobe_2026-09-26/`](docs/arbeitspapier/gegenprobe_2026-09-26/) und
  [`docs/arbeitspapier/sinus_sensitivitaet_2026-09-05/`](docs/arbeitspapier/sinus_sensitivitaet_2026-09-05/) stehen
  als Code unter MIT (siehe [`LICENSE`](LICENSE)); Texte und Daten dort unter CC BY 4.0.
