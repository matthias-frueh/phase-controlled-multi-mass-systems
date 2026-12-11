# Gibt es das nicht schon? — Zum Neuheitsgrad von PCMMS

**Phase-Controlled Multi-Mass Systems · Phasenkontrollierte Mehrmassensysteme**
Matthias Früh · ORCID 0009-0005-9984-4207 · Stand September 2026 · Nachtrag 20.09.2026 (§10) · Nachträge 2. Oktober 2026 · Nachtrag 10.11.2026 (§10)

*Antwort auf die häufigste und berechtigtste Rückfrage.*

---

## 1 · Kurzantwort

Ja — fast alles davon gibt es schon. Und trotzdem ist „Gibt es das nicht schon?“ für Linie A die
falsche wissenschaftliche Frage.

Das ist zunächst eine **Prioritätsfrage**. Linie A behauptet kein neues mechanisches Grundprinzip.
Sie ist eine Messstudie mit vorab analytisch festgelegter Sollbasis und einer konkreten,
falsifizierbaren Versuchsanordnung.

Die Studie muss nicht die erste Arbeit sein, die jemals innere Massen, Phasenverschiebungen oder
Kontaktkräfte untersucht. Sie muss die von ihr gestellte Frage **falsifizierbar und methodisch
sauber** beantworten.

---

## 2 · Was gegen PCMMS spricht — und richtig ist

Die Einzelbausteine sind vollständig besetzt, teilweise näher am Konzept, als eine oberflächliche
Beschreibung vermuten lässt.

| Bestandteil | Status |
|---|---|
| bewegte innere Massen | etabliert |
| mehrere innere Massen | etabliert |
| Phasenlage als Steuergröße | etabliert |
| Mehrmodul-Phasenkoordination | etabliert |
| asymmetrische Ansteuerung | etabliert |
| unilateraler Kontakt, Liftoff | etabliert |
| Normalkraft als dynamische Größe | etabliert |
| Schiefe als Kenngröße der Kontaktdynamik | etabliert |
| 2D-Phasen-/Parameterkarten | etabliert |

Besonders relevant: In der Literatur zu vibrationsgetriebenen Systemen wird die Bewegung innerer
Massen bereits ausdrücklich benutzt, um Reib- und Reaktionskräfte zu **regulieren**; die Zielgröße
ist dort die Geschwindigkeit. Ebenso wird bei gekoppelten Zwei-Körper-Systemen mit
Unwuchtantrieben die Phasenverschiebung zwischen den Modulen als Stellgröße für Geschwindigkeit
und Bewegungsrichtung eingesetzt.

**Konsequenz:** Keines dieser Elemente darf als PCMMS-Neuheit reklamiert werden. Das Projekt
beschreibt sich ausdrücklich als Rekombination bekannter Bausteine.

---

## 3 · Was an der Neuheitskritik nicht überzeugt

**Numerische Neuheitswerte.** Eine Bewertung wie „methodische Neuheit 5/10“ ist wissenschaftlich
nicht belastbar: keine definierte Referenzklasse, keine Messvorschrift. Sie täuscht Präzision vor,
wo eine Einschätzung steht. Die Rangordnung der Aussagen ist brauchbar, die Zahlen sind es nicht.

**„Nachgewiesene Erstheit.“** Falscher Maßstab. Eine Literaturrecherche kann die weltweite Erstheit
einer Forschungsfrage prinzipiell nicht positiv beweisen — sie kann nur widerlegen. Der belastbare
Satz lautet daher nicht

> „Niemand hat das jemals gemacht.“

sondern

> „In der durchgeführten Recherche wurde keine Arbeit identifiziert, die diese konkrete Zielsetzung
> und Versuchsanordnung bereits untersucht.“

Diese Aussage bleibt ausdrücklich widerlegbar — durch Vorlage einer solchen Arbeit.

**Falsche Auflösung bei der Wellenformstatistik.** Schiefe ist als Kenngröße in stochastisch
angeregter Kontakt- und Granulardynamik etabliert — nicht als *entworfene Zielgröße unter
deterministischer Phasensteuerung*. Auf der Granularität „existiert irgendwo als Metrik“ ist jede
Rekombinationsarbeit nicht neu, weil jeder Baustein irgendwo existiert.

**Negativbefunde ohne Methode.** Eine Gegenrecherche ohne Angabe von Datenbanken, Suchtermen,
Zeitraum und Abdeckung hat denselben epistemischen Status wie die eigene. Sie darf weder als
unabhängige Bestätigung noch als Widerlegung zitiert werden.

---

## 4 · Der entscheidende Unterschied: der ruhende Körper

Hier liegt der wichtigste methodische Punkt.

In einem großen Teil der verwandten Literatur werden Systeme mit inneren Massen untersucht, **um
eine Bewegung des Gesamtkörpers zu erzeugen oder zu optimieren.** Dann greifen interne Bewegung,
Reibung, Kontaktkraft und Körperbewegung gegenseitig ineinander: Jede Formänderung der Normalkraft
ändert die Reibkraft, die ändert die Bewegung, die ändert wieder die Normalkraft. Wellenformmerkmale
sind der Phasenlage dann nicht allein zuschreibbar.

Für die Primärstudie von PCMMS wird diese Rückkopplung bewusst aus der ersten Fragestellung
entfernt:

- Der Körper steht still. Die äußere Bewegung ist kein Zielparameter.
- Die Phasenkonfiguration ist die einzige planmäßig variierte Größe.
- Gemessen wird die zeitaufgelöste Kontaktkraft.

Ob beobachtete Änderungen der Phasenvariation allein zuzuordnen sind, prüfen Kontroll- und
Identifizierbarkeitsläufe. Aktorkopplung, lastabhängiger Phasenversatz und Nichtlinearitäten der Messkette
können ähnliche Signaturen erzeugen.

**Angelegt ist ein Kontrollversuch; die Zuordnung selbst ist damit noch nicht gezeigt.**

---

## 5 · Dazu die Nullbasislinie

Der Zyklus- beziehungsweise Langzeitmittelwert der Kontaktkraft ist durch die Schwerpunktbilanz
festgelegt. PCMMS verwendet ihn ausdrücklich **nicht als Entdeckungsgröße**, sondern als
Kontrollkanal für das erste Moment: Er zeigt Gleichanteil, Drift und gleichrichtende Nichtlinearitäten der
Mess- und Auswertekette an. Lineare dynamische Verzerrungen der Wellenform erkennt er nicht; Kalibrierung
und Prüfung der dynamischen Messkette ersetzt er nicht.

```
Mittelwert  =  bekannte Basislinie   (Prüfgröße)
Wellenform  =  Untersuchungsgegenstand
```

Die Wellenform kann sich verändern, ohne dass ein Erhaltungssatz verletzt wird. Und jede
beobachtete Mittelwertabweichung gilt per Protokoll als Apparaturfehler, nicht als Befund. Nach dem
[Entwurf](praeregistrierung_v2_entwurf.md) der Präregistrierung v2 macht eine Abweichung über der
Kontrollschwelle ε_ctrl den Lauf ungültig; angehalten wird die Messung erst bei einem reproduzierbaren
Verstoß (S1, dort §9.2).

Das ist messtechnisch erheblich sauberer, als eine scheinbare Mittelwertabweichung als neues
physikalisches Ergebnis zu interpretieren — ein Fehler, den dieses Projekt in einer früheren
Fassung selbst gemacht und dokumentiert korrigiert hat. Ursache war dort ein Kontaktmodell mit
vorgeschriebener Eindrückung ([`archiv_vermerk_kernhypothese_v3.md`](archiv_vermerk_kernhypothese_v3.md)).
Zurückgezogen sind auch frühere Aussagen zu einer gerichteten Netto-Impulsübertragung ohne äußeren
Partner und zu einer allgemeinen Vorzeichenregel der Schiefe.

---

## 6 · Die Prüfform

Besonders scharf wird die Frage dort, wo das Modell für eine Phasenvariation einen
charakteristischen Verlauf des Kraftminimums vorhersagt. Am Auslöschungspunkt zeigt die numerische
Untersuchung des Referenzsatzes (weicher Kontakt, K = 10⁴ N/m) eine ausgeprägte **Zeltform in F_min** mit
einer Spannweite von 4,56 N; am V1-Kandidaten der Auslegung (steifer Kontakt, von 0,650 kg bewegen sich nur
die 0,300 kg der Module, Hub 8 mm) sind es 0,56 N. Nach dem Entwurf der Präregistrierung v2 wird nur die
Lage der Spitze geprüft (H2), nicht Höhe und Steigungen der Simulation.

Damit lässt sich die experimentelle Frage einfach formulieren:

> Wenn die Phasenlage systematisch verändert wird — erscheint dann dieselbe charakteristische
> Struktur in der gemessenen Kraftkurve?

Das Ergebnis kann positiv, negativ oder inkonklusiv sein. Gerade weil die Vorhersage **vor** den
Kombinationsmessungen festliegt — nach dem Entwurf der Präregistrierung v2 aus gemessenen
Einzelmodulantworten, nicht aus den Simulationszahlen —, ist sie wissenschaftlich interessanter als eine
nachträglich ausgewählte Kennzahl.

**Wichtig zur Einordnung:** F_min ist eine anschauliche experimentelle Prüfgröße, nicht der Neuheitskern;
ausgewertet wird sie mit einem vorab festgelegten Schätzer und Unsicherheiten.
Die methodische Behauptung bleibt die Wellenformstatistik der unilateralen Kontaktkraft als Zielgröße;
nach dem [Entwurf](praeregistrierung_v2_entwurf.md) der Präregistrierung v2 ist die Schiefe γ₁ allerdings
sekundär, primär sind F_min − ⟨F_N⟩ und die ersten drei Harmonischen der Kontaktkraft (dort §3).

---

## 7 · Was als möglicher Beitrag übrig bleibt

Nicht: „PCMMS erfindet innere Massen.“
Nicht: „PCMMS erfindet Phasensteuerung.“
Nicht: „PCMMS entdeckt Liftoff.“

Sondern die Zusammenstellung:

> vorgegebenes individuelles Bahnprofil · kontrollierte relative Phase zwischen mehreren Modulen ·
> gemeinsamer Rahmen · unilaterale Stützfläche · zeitaufgelöste Kontaktkraft als primäre Zielgröße ·
> absichtlich stillstehender Körper · analytisch festgelegte ⟨F_N⟩ = M·g-Nullbasis ·
> eine Präregistrierung im Entwurf (v2, nicht eingefroren; v1 als nicht extern registrierte Arbeitsfassung)

Das ist eine **Nischenbehauptung, keine Entdeckungsbehauptung** — und damit haltbarer als die
Aussage, niemand untersuche Kontaktkräfte.

---

## 8 · Der ehrliche Neuheitsstatus

PCMMS ist am ehesten eine wissenschaftliche Nischenarbeit innerhalb etablierter klassischer
Mechanik.

- Die mechanischen Grundelemente sind nicht neu.
- Die Kombination ist kein völlig unbesetztes Feld.
- Der mögliche Beitrag liegt in der konkreten experimentellen Fragestellung, in der Attribution
  über die Phasensteuerung und in der methodisch kontrollierten Messung der resultierenden
  Kraftwellenform.

Ob diese Kombination tatsächlich eine bisher nicht untersuchte Lücke darstellt, entscheidet die
einschlägige Literaturprüfung — und anschließend das Experiment.

Das ist ein wesentlich kleinerer Anspruch als „neue Physik“. Es ist ein wissenschaftlich
vollkommen legitimer Anspruch.

---

## 9 · Offene Punkte

**Zitatprüfung.** Im Projekt sind bereits zwei Fehlzuschreibungen aufgetreten und korrigiert
worden. Konsequenz: Keine Referenz aus Recherchen Dritter geht ohne DOI und eigene Sichtprüfung in
ein externes Dokument. Insbesondere ist eine mehrfach genannte Arbeit zur „Bewegung durch Variation
der Kontaktkraft“ mit zwei inneren Massen in der angegebenen Autoren-Titel-Kombination bisher
**nicht bestätigt**.

**Literaturteil.** Der Strang der vibrationsgetriebenen Mehrmodul-Systeme muss gelesen werden,
nicht zitiert. Ohne einen Literaturteil aus tatsächlich gelesenen Arbeiten hält keine der obigen
Formulierungen einer Begutachtung stand. Ein erster Schritt liegt seit dem 12.09.2026 vor (§10).

---

## 10 · Nachtrag 20.09.2026 — erster Literaturabgleich

Der Literaturabgleich vom 12.09.2026 (`literaturabgleich_2026-09-12.md`, 12 Referenzen mit Prüfvermerk des
Dokuments, davon 10 mit DOI und zwei arXiv-Preprints ohne DOI; dazu ein Kurzvorläufer mit offener DOI; der
Prüfweg ist im Repository nicht dokumentiert, und ins Arbeitspapier sind die Einträge noch nicht übernommen) verschiebt den Neuheitsstatus in einem Punkt nach unten und präzisiert ihn in einem anderen:

- **Nach unten:** Phasenabhängige Gleichrichtung periodischer Anregungen ist als Ratchet- und
  Symmetriebrechungsproblem etabliert (Flach, Yevtushenko & Zolotaryuk 2000; Denisov, Flach & Hänggi
  2014). Für tribologische Kontakte zeigen M. Popov & Li (2018) und Madatov, Li & V. L. Popov (2026),
  dass phasenverschobene Normal- und Tangentialschwingungen asymmetrische gemittelte Reibungskennlinien,
  dynamisches Ratcheting und Aktuatorregime erzeugen. PCMMS beansprucht deshalb keine allgemeine
  Neuheit phasenbasierter Gleichrichtung.
- **Präzisiert:** Der eigenständige Untersuchungsgegenstand liegt in intern angeregten
  Mehrmassensystemen, der getrennten Steuerung von Profil und Phase, der Wellenformstatistik
  unilateraler Kontaktkräfte und — nur in Linie B — einer expliziten Mediumkopplung. Das
  quasistatische Modell von Madatov, Li & Popov setzt Dauerkontakt ohne Trägheit voraus. Der
  Simulationsreferenzsatz liegt mit 3f/f_n ≈ 1,5, dynamischer Liftoff-Schwelle und explizitem
  Kontaktverlust außerhalb dieser Annahme. Für V1 verlangt der Entwurf der Präregistrierung v2 dagegen
  Dauerkontakt und Resonanzabstand (dort §5.3); dort beruht die Abgrenzung auf der Architektur (innere
  Anregung, nur Normalkraft, keine Reibung), nicht auf dem Regime. Architekturähnlichkeit und
  Regimeähnlichkeit sind getrennt zu bewerten.

Der Strang der vibrationsgetriebenen Mehrmodul-Roboter (Fang, Xu und Mitarbeiter, im Projekt auch als
„Fudan-Gruppe“ geführt; Chernousko; Wiercigroch und Mitarbeiter) ist im Abgleich noch nicht aufgenommen
und bibliografisch ungeprüft; §9 gilt dafür weiter. Dasselbe gilt für Impact-Oszillatoren und Grazing,
Haptik, Kapselroboter, dynamisches Wägen und Metrologie. Bis zu einer Recherche in diesen Feldern trifft
das Projekt keine Aussage, ein Gegenstand sei dort nicht behandelt.

**Nachtrag 10.11.2026.** Drei Literaturangaben aus einem simulierten Fachgutachten sind geprüft
([`abgleichnotiz_2026-11-10_gutachten.md`](abgleichnotiz_2026-11-10_gutachten.md), Abschnitt 2).
Korendiy et al. 2026 (Vibroengineering Procedia 62, S. 41–50) ist auf der Verlagsseite bestätigt und im
Volltext gelesen; Stellgröße ist dort der Phasenversatz zweier Schubkurbelkanäle, Zielgröße die Bahn eines
Arbeitsorgans, und eine Kraft an Auflage oder Fundament wird nicht ausgewertet. Mikus, Olgac, Sipahi 2009
und Zhan, Xu 2015 sind nur am Registereintrag geprüft; ob die Arbeit von Zhan und Xu zu den oben als
„Fang, Xu und Mitarbeiter“ geführten gehört, ist aus den gelesenen Quellen nicht zu entscheiden. Keine der
drei Arbeiten stand damals im Literaturverzeichnis (§9). Am 11.12.2026 wurde die Dreimassenstudie von Korendiy et al. in § 2.2 und Anhang C des Arbeitspapiers v2.5 aufgenommen.

---

## Quellen

- ORCID · https://orcid.org/0009-0005-9984-4207
- Zenodo · Veröffentlichungen unter *Früh, Matthias*
- Code · https://github.com/matthias-frueh/phase-controlled-multi-mass-systems
