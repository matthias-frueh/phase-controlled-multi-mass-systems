"""Stufe 1: Zuordnung der Indeximpulse zu den Zyklen (stufe1-0.4).

Geprüft an Rohläufen des Generators (Ebene Z), also an synthetischen Daten:
- Fällt ein Zyklus wegen eines Indexfehlers von Modul 2 oder 3 heraus, zählt auch der Zeiger von Modul 1 nur die
  akzeptierten Zyklen. Bis stufe1-0.2 zählte er alle; |ρ₁| lag dann über 1.
- Läuft ein Modul gleichphasig mit Modul 1 (Zusatzkonfigurationen (0°, 0°) und (0°, 180°)), liegt sein Impuls durch
  den Jitter mal vor, mal hinter der Flanke von Modul 1. Das ist kein Indexfehler. Bis stufe1-0.2 galt es als einer,
  und praktisch jeder solche Lauf war nach G2 ungültig.
- Wirklich fehlende und überzählige Impulse werden auch bei gleichphasigem Lauf erkannt."""
import os

import numpy as np
import pytest

from pcmms_auswertung import formate, gueltigkeit, konventionen as kv, stufe1, zusammenfassung as zf
from pcmms_auswertung.generator import ebene_z, kampagne, rauschen, systeme
from pcmms_auswertung.generator.modell import Generatormodell

NZ = 40                                                      # Zyklen im Auswertefenster
KALW = dict(nullpunkt_adc=[0.0] * 3, empfindlichkeit_N_je_adc=[1e-6] * 3)
KAL = dict(zellen=[dict(zelle=c + 1, nullpunkt_adc=0.0, umrechnung='linear', empfindlichkeit_N_je_adc=1e-6)
                   for c in range(3)])


@pytest.fixture(scope='module')
def roh(tmp_path_factory):
    """Je ein Kombinationslauf (Präzisionsstufe L1, Jitter 0,2°, 10 Hz) an S120, (0°, 0°) und (0°, 180°)."""
    verz = str(tmp_path_factory.mktemp('roh'))
    plan = kampagne.Plan(n0=1, n_pilot=1, n_bloecke=1, n_zyklen=NZ, zusatz=True)
    m = Generatormodell(systeme.system('A4'), rauschen.stufe('L1'), plan)
    laeufe = kampagne.laufplan(plan, np.random.default_rng(2))
    pos = [l['position'] for l in laeufe if l['phase'] == 1 and l['konfiguration']['id'] in ('S120', 'Z0_0', 'Z0_180')]
    zeilen, _ = ebene_z.erzeuge(m, laeufe, np.random.default_rng(3), verz, formate.synth_kennung('T'), KALW, nur=pos)
    out = {}
    for z in zeilen:
        _, inhalt, daten = formate.lies(os.path.join(verz, z['lauf_id']), 'rohlauf')
        out[z['konfiguration']] = (inhalt, {k: np.array(v) for k, v in daten.items()})
    return out


def _stufe1(tmp_path, roh, konf, **aendern):
    """Stufe 1 an einem Rohlauf; aendern: Kanal → Funktion (Impulszeiten, Fenstermitte) → neue Impulszeiten."""
    inhalt, daten = roh[konf]
    P = inhalt['protokoll']
    mitte = P['t_rampe_ende'] + P['t_e'] + 0.5 * NZ / inhalt['erfassung']['f_soll']
    daten = dict(daten, **{kanal: f(daten[kanal], mitte) for kanal, f in aendern.items()})
    pfad = str(tmp_path / 'lauf')
    formate.schreibe(pfad, formate.kopf('rohlauf', formate.synth_kennung('T')), daten, inhalt)
    return stufe1.laufzusammenfassung(pfad, KAL, k_voll=12)


def _fehlt(t, mitte):
    """Der erste Impuls nach der Fenstermitte fehlt."""
    return np.delete(t, np.searchsorted(t, mitte))


def _doppelt(t, mitte):
    """Ein zusätzlicher Impuls 0,02 s (bei 10 Hz 72°) nach dem ersten nach der Fenstermitte."""
    i = int(np.searchsorted(t, mitte))
    return np.insert(t, i + 1, t[i] + 0.02)


@pytest.mark.parametrize('kanal, f, fehler', [('index_modul2', _fehlt, [0, 1, 0]),
                                              ('index_modul3', _doppelt, [0, 0, 1])])
def test_zeiger_von_modul_1_zaehlt_nur_akzeptierte_zyklen(tmp_path, roh, kanal, f, fehler):
    lz = _stufe1(tmp_path, roh, 'S120', **{kanal: f})
    assert lz.daten['index_fehler'].tolist() == fehler and lz.kopf['n_zyklen'] == NZ - 1
    assert np.array_equal(lz.daten['zeiger'][0], np.full(12, NZ - 1, complex))
    assert np.array_equal(lz.daten['fuenftel_zeiger'][:, 0], np.full(2, (NZ - 1) // 5, complex))


@pytest.mark.parametrize('konf, soll', [('Z0_0', (0.0, 0.0)), ('Z0_180', (0.0, 180.0))])
def test_gleichphasiges_modul_ist_kein_indexfehler(tmp_path, roh, konf, soll):
    t1, t2 = (roh[konf][1][f'index_modul{j}'] for j in (1, 2))
    d = t2 - t1[np.abs(t2[:, None] - t1).argmin(1)]
    assert (d < 0).sum() > 5 and (d > 0).sum() > 5                          # der Fall liegt im Rohlauf vor
    lz = _stufe1(tmp_path, roh, konf)
    assert lz.daten['index_fehler'].tolist() == [0, 0, 0] and lz.kopf['n_zyklen'] == NZ
    assert np.abs(kv.wickel_grad(lz.daten['phi_mittel_grad'][1:] - soll)).max() < 0.3
    assert (lz.daten['sigma_grad'][1:] < 0.4).all() and np.isfinite(lz.daten['t_phi'][1:]).all()
    sw = gueltigkeit.Schwellen(f_soll=10.0, kmax=9, sigma_tol_grad={2: 0.6, 3: 0.6}, delta_delta_grad=np.zeros(3))
    tab = zf.LaufTabelle.aus_liste([lz], meta=dict(kennung='T', datenart='synthetisch'))
    assert gueltigkeit.pruefe(tab, sw, regeln=('G2',))['regeln']['G2'][0] is False


@pytest.mark.parametrize('f', (_fehlt, _doppelt))
def test_indexfehler_bei_gleichphasigem_modul_wird_erkannt(tmp_path, roh, f):
    lz = _stufe1(tmp_path, roh, 'Z0_180', index_modul2=f)
    assert lz.daten['index_fehler'].tolist() == [0, 1, 0] and lz.kopf['n_zyklen'] == NZ - 1


def test_fensterart_an_den_quadranten():
    referenz = np.arange(21) * 360000
    zyklen = range(20)
    for grad in (0, 40, 89.999, 270.001, 320, 359):
        assert stufe1._zentriertes_fenster(referenz + round(grad * 1000), referenz, zyklen)
    for grad in (90, 90.001, 120, 180, 240, 269.999, 270):
        assert not stufe1._zentriertes_fenster(referenz + round(grad * 1000), referenz, zyklen)
    assert not stufe1._zentriertes_fenster(np.array([], int), referenz, zyklen)


@pytest.mark.parametrize('zweite_ms, extra_ms, verworfen', [(300, 245, 0), (320, 265, 1),
                                                              (300, 250, 1)])
def test_zusatzflanke_an_gemeinsamer_grenze(tmp_path, roh, zweite_ms, extra_ms, verworfen):
    """Überlappung, Lücke und exakte Mitte am Dateipfad. Eine Zusatzflanke verwirft genau ihren Zyklus."""
    inhalt, original = roh['Z0_180']
    erfassung = dict(inhalt['erfassung'], f_s=1000.0, t0=0.0)
    protokoll = dict(inhalt['protokoll'], t_rampe_ende=0.1, t_e=0.1, n_zyklen_fenster=10)
    r = np.array([0, 100, 200, zweite_ms, 420, 500, 600, 700, 800, 900, 1000, 1100, 1200])
    # Lineare Kraftrampe: das Zeitmittel identifiziert auch den tatsächlich verworfenen Zyklus.
    adc = np.tile(np.arange(1201), (3, 1))
    daten = dict(original, kraft_adc=adc, index_modul1=r / 1000, index_modul2=np.sort(np.r_[r, extra_ms]) / 1000,
                 index_modul3=(r[1:] + r[:-1]) / 2000)
    pfad = str(tmp_path / 'lauf')
    formate.schreibe(pfad, formate.kopf('rohlauf', formate.synth_kennung('TEST')), daten,
                     dict(inhalt, erfassung=erfassung, protokoll=protokoll))
    lz = stufe1.laufzusammenfassung(pfad, KAL, k_voll=3)
    assert lz.daten['index_fehler'].tolist() == [0, 1, 0]
    assert lz.kopf['n_zyklen'] == 9
    assert np.array_equal(lz.daten['zeiger'][0], [9, 9, 9])
    a, b = r[2 + verworfen:4 + verworfen]
    mittel = ((1200**2 - 200**2) - (b**2 - a**2)) / (2 * (1000 - (b - a)))
    assert lz.daten['N_mittel'] == pytest.approx(3e-6 * mittel, abs=1e-14)


def test_halber_tick_und_fehlende_nachbarflanke():
    # An der Mitte 250,5 ms liegt kein Gebertick. Tick 250 gehört links, 251 rechts.
    r = np.array([0, 100, 200, 301, 420, 520, 620, 820, 920, 1020]) / 1000
    zyklen = [0, 1, 2, 3, 4, 5, 7, 8]
    for tick, zyklus in ((250, 2), (251, 3)):
        idx = np.sort(np.r_[r, tick / 1000])
        ph, n = stufe1._indexphasen(idx, r, zyklen, 0.1, 1000)
        erwartet = np.ones(9, int)
        erwartet[[0, 6, 7]] = -1                   # Rand ohne Vorlauf, Lücke und ihr erstes Folgefenster
        erwartet[zyklus] = 2
        np.testing.assert_array_equal(n, erwartet)
        np.testing.assert_array_equal(np.isfinite(ph), erwartet == 1)


def test_zusatzflanke_im_vorlauf_verschiebt_den_fensterbeginn_nicht():
    idx = np.array([0.0, 0.1, 0.19, 0.2, 0.3, 0.4])
    ref, zusatz = stufe1._referenzflanken(idx, 0.1, 0.2)
    np.testing.assert_array_equal(ref, [0.0, 0.1, 0.2, 0.3, 0.4])
    np.testing.assert_array_equal(zusatz, [0, 1, 0, 0, 0])
