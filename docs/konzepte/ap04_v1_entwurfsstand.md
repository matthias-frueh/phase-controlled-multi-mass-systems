# AP-04 · Geometrische Vorarbeiten zum V1-Entwurf

Stand 11.12.2026. Für die Konstruktion sind eine frühe Geometrieskizze und eine separate Bewegungsvorschau überliefert. Für V1 sind die Anordnung der Module über den Kraftmesszellen, ihre Führung und die Lage der Indexmarken noch festzulegen.

| Vorarbeit | Was die Datei zeigt | Bezug zu V1 |
|---|---|---|
| `Modellx3.3ma` | Im gespeicherten 3D-Modell liegen drei Körper mit je 256 Dreiecken über einer ebenen Fläche aus zwei Dreiecken. | Räumliche Skizze. Maßeinheit, Toleranzen, Werkstoffe, Lager und Sensorpositionen sind aus der Datei nicht bestimmt. |
| `01afixpcmms_mass_module_3d.html`, „Massenmodul Gen0-α“ | Die Bewegungsvorschau berechnet und zeichnet die Bahn eines einzelnen Moduls. Im Skript ist dessen Masse mit 0,650 kg angesetzt. | Historische Veranschaulichung einer Modulbewegung. Die 0,650 kg bezeichnen hier das einzelne Modul. |

Der [rechnerische V1-Kandidat](../../code/auslegung.py) verwendet drei bewegte Massen zu je 0,100 kg und eine Restmasse von 0,350 kg. Die Geometrievarianten G0 und G60h beziehen sich auf die Lage der Module relativ zu den drei Auflagezellen. Der frühe Entwurf legt diese Wahl noch nicht fest.

| Für die Konstruktion offen | Zu dokumentieren |
|---|---|
| Geometrie und Trägeranschluss | Bemaßte Lage der Module und Zellauflagen, Hüllraum und Befestigung. |
| Führung und Antrieb | Umsetzung des Hubprofils, Freigängigkeit und Einleitung der Querkräfte. |
| Indexmarken | Für jedes Modul die mechanische Lage der Marke relativ zum Bahnprofil. Für die Auswertung den Versatz zur Referenz bestimmen und seine Unsicherheit festhalten (P0.5). |

[Arbeitsplan, AP-04](../arbeitsplan_status.md) · [Präregistrierung, Anhang A1](../praeregistrierung_v2_anhang.md) · [Konzept zur Massenverteilung](massenkonzentration_v0_1_2026-10-31.md)
