# Ereignislöser-Vergleich an den 23 Punkten der 2400-s-Serie

Die [Ergebnistabelle vom 10.12.2026](ergebnisse_23_punkte.csv) enthält eine neue Simulation an den Phasenpunkten der [historischen RK4-Serie](../../data/README.md). Das [Dezember-Skript](langlaeufe_23_punkte.py) verwendet den [Ereignislöser](../../code/ereignisloeser.py) vom Repository-Stand `04459a9`. Das Erzeugungsskript der beiden historischen CSVs ist weiterhin unbekannt. Aus diesen Dateien liest die neue Rechnung nur die Rasterpunkte und vier Vergleichsspalten.

## Rechnen und lesen

Vom Repository-Stamm mit den Abhängigkeiten aus `code/requirements.txt`:

```sh
python3 rechnungen/langlaeufe_2026-12-10/langlaeufe_23_punkte.py \
  --repo . --kerne 2 --aus /tmp/pcmms_langlaeufe_23_punkte.csv
```

Gerechnet wird das vertikale Referenzmodell mit drei identischen Modulen, Egg-Profil, 10 Hz und Kelvin-Voigt-Kontakt bei K = 10⁴ N/m. Die beiden Phasen ergeben sich aus dem jeweiligen Rasterindex mal 360°/19. Alle Läufe beginnen bei statischer Einfederung. Beim Standardstart (`std`) ist der Träger in Ruhe, beim zweiten Start (`imp`) ist die vertikale Schwerpunktgeschwindigkeit null.

| Spalten | Bedeutung und Auswertefenster |
|---|---|
| `std_zustand`, `imp_zustand`, `*_ab_s` | Kleinste erkannte Periode P1 bis P200 und Beginn der bis zum Laufende zusammenhängenden Wiederkehr. Geprüft werden die letzten 400 stroboskopischen Vergleiche mit Toleranzen 10⁻¹¹ m und 10⁻⁹ m/s. Für P > 1 muss der normierte Abstand am Endzustand zu jeder kürzeren Wiederkehr mindestens 1000 betragen. `unregelmaessig` bezeichnet einen Lauf ohne Treffer in diesem Test. |
| `*_liftoff_pct`, `*_F_max_N` | Flugzeitanteil und größte simulierte Kontaktkraft. Ausgewertet werden die letzten 800 s des 2400-s-Standardlaufs bzw. die letzten 100 s des 300-s-Zweitlaufs. |
| `std_meanv`, `std_sdv` | Mittelwert und Standardabweichung der stroboskopischen Trägergeschwindigkeit in m/s, ab Periode 500 bis vor den letzten Schnitt. |
| `rk4_*`, `rk4_dt2_*` | Archivierte Mittelwerte und Standardabweichungen, auf sechs Nachkommastellen ausgegeben. Die Zeitfenster des historischen Erzeugers sind unbekannt. |
| `wachstum_je_periode` | Mittleres logarithmisches Wachstum einer wiederholt normierten Störung am Ende des Standardlaufs über 80 Abschnitte zu fünf Perioden. Eine endliche Störungsprobe. |

## Ergebnis

| Standardstart, 2400 s | Zweiter Start, 300 s | Rasterpunkte |
|---|---|---:|
| P1 | P1 | 2 |
| P2 | P2 | 1 |
| P3 | P1 | 4 |
| Keine Periode erkannt | P1 | 5 |
| Keine Periode erkannt | Keine Periode erkannt | 11 |

Am Standardstart findet der Test an 7 von 23 Punkten eine Periode. Beim Wechsel von Startbedingung **und** Laufdauer ändert sich die Klasse an 9 Punkten. Bis auf Modultausch und zeitliche Verschiebung gibt es neun Phasenkonfigurationen. Die Tabelle enthält alle 23 Einzelrechnungen, weil die Startzustände bei einer Zeitverschiebung unterschiedlich auf der Bahn liegen können.

Der Vergleich mit den beiden historischen Dateien bestätigt alle 92 übernommenen Werte in der ausgegebenen Rundung. Eine Nachrechnung mit dem Dezember-Skript reproduzierte am Punkt (14,14) alle Felder in der gespeicherten Rundung. Der Standardstart ergab P1 ab 7,3 s, 75,924 % Flugzeitanteil und 39,62 N maximale Kontaktkraft im Auswertefenster. Eine Zuordnung sämtlicher Unterschiede zum RK4-Zeitschritt ist mit diesen Daten offen. Die Aussagen sind auf die angegebenen Starts, Laufzeiten und den Periodentest begrenzt. Die weitergehenden Untersuchungen stehen in der [Regimeanalyse, §13](../../docs/regimeanalyse_v1_2_2026-09-28.md).
