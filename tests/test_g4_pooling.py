"""Pooling-Vergleich der Lⱼ-Schwellen (g4.lj_schwellen), wenn ein Modul für eine Größe ausfällt: Korrektur vom
10.12.2026. Davor trafen zwei Werte auf drei Gewichte, np.average brach mit TypeError ab und mit ihm der Block nr2.g4
von Teil B. Das Pooling ist nur ein Vergleich; die Schwellen nach dem Standard (n_abhaengig) sind nicht betroffen."""
import numpy as np
import pytest

from pcmms_auswertung import g4
from test_g4_2026_11 import DD, JIT, K, NBAR, NEU, _lg, _phase0

N0 = dict(L1=10, L2=20, L3=30)                                              # ungleich: Gewichte n − 1 = 9, 19, 29
SD = dict(L1=dict(N=0.001, F=0.002), L2=dict(N=0.002, F=0.004), L3=dict(N=0.003, F=0.003))
SK = dict(L1=dict(N=1.0, F=2.0), L2=dict(N=1.0, F=4.0), L3=dict(N=1.0, F=1.5))


def _pruefe(pool, x, module):
    """Vergleich mit der von Hand geschriebenen Formel über die beteiligten Module."""
    w = np.array([(SD[g][x] / SK[g][x]) ** 2 for g in module])
    n = np.array([N0[g] for g in module])
    s = float(np.sqrt((w * (n - 1)).sum() / (n - 1).sum()))
    assert pool['n'] == n.sum() and pool['faktor'] == g4.faktor_n(int(n.sum()))
    assert pool['sigma_std'] == pytest.approx(s, rel=1e-14)
    assert pool['bartlett'] == g4._bartlett(w, n)
    assert pool['schwellen'] == pytest.approx({g: g4.faktor_n(int(n.sum())) * s * SK[g][x] for g in module}, rel=1e-14)


@pytest.mark.parametrize('weg', ('L1', 'L2', 'L3'))
@pytest.mark.parametrize('grund', ('wert fehlt', 'skala fehlt', 'skala null'))
def test_ein_modul_faellt_fuer_f_aus(weg, grund):
    """F ohne das ausgefallene Modul, N weiter mit allen drei; der Standard bleibt unberührt."""
    sd, sk = {g: dict(v) for g, v in SD.items()}, {g: dict(v) for g, v in SK.items()}
    if grund == 'wert fehlt':
        sd[weg]['F'] = None
    else:
        sk[weg]['F'] = None if grund == 'skala fehlt' else 0.0
    r = g4.lj_schwellen(sd, N0, sk)
    _pruefe(r['pooling']['F'], 'F', [g for g in SD if g != weg])
    _pruefe(r['pooling']['N'], 'N', list(SD))
    assert {g: v['n'] for g, v in r['n_abhaengig'].items()} == N0


def test_weniger_als_zwei_module_kein_pooling():
    sk = {g: dict(v, F=0.0) for g, v in SK.items()}
    sk['L3']['F'] = 1.5
    assert set(g4.lj_schwellen(SD, N0, sk)['pooling']) == {'N'}


def test_vollstaendige_eingaben_rechnen_mit_allen_modulen():
    r = g4.lj_schwellen(SD, N0, SK)
    for x in ('N', 'F'):
        _pruefe(r['pooling'][x], x, list(SD))


def test_teil_b_block_mit_f_skala_null():
    """Einzelmodul-Mittelkurve von Modul 2 ohne Harmonische (F-Skala genau null, nur in rauschfreien synthetischen
    Daten): Der Block nr2.g4 wird gebildet, F poolt L1 und L3."""
    nbar = NBAR.copy()
    nbar[1] = 0.0
    t, ungueltig = _phase0(n=20)
    konf = [dict(id='S120', phi=[0.0, 120.0, 240.0], einstellung=1)]
    lj = g4.teil_b_block(t, ungueltig, nbar, DD, np.zeros(3), JIT, K, konf, _lg(), NEU)['lj']
    n = {g: v['n'] for g, v in lj['n_abhaengig'].items()}
    assert set(lj['pooling']['F']['schwellen']) == {'L1', 'L3'} and lj['pooling']['F']['n'] == n['L1'] + n['L3']
    assert set(lj['pooling']['N']['schwellen']) == {'L1', 'L2', 'L3'} and lj['pooling']['N']['n'] == sum(n.values())
