#!/usr/bin/env python3
"""Ereignisgenaue Langläufe an den 23 Punkten von data/regime_2400s.csv (Simulation, keine Messdaten).

Rechnet mit code/ereignisloeser.py aus dem Repository (Kelvin-Voigt, geschlossene Lösung, kein Zeitschritt) und den
Parametern der Referenz-Engine. Je Punkt:
  std   Start der Engine (Ruhelage, Geschwindigkeit 0), 24 000 Perioden = 2400 s
  imp   zweiter Start (Ruhelage, Schwerpunktgeschwindigkeit 0), 3000 Perioden = 300 s
Als periodisch (P1 … P200) gilt ein Lauf, dessen letzte 400 stroboskopische Zustände sich auf 1e-9 m/s und 1e-11 m
wiederholen; sonst „unregelmaessig“. wachstum_je_periode: mittlere logarithmische Wachstumsrate einer Störung von
1e-9 m/s ab dem Endzustand von std (80 Abschnitte zu 5 Perioden); negativ: die Störung klingt ab.

Aufruf (aus einem beliebigen Ordner, etwa 15 Minuten mit zwei Kernen):
  python3 langlaeufe_23_punkte.py --repo PFAD_ZUM_KLON [--aus ergebnisse_23_punkte.csv] [--kerne 2]
"""
import argparse
import csv
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

N_STD, N_IMP, BLOCK = 24000, 3000, 2000
GRUPPE = {'A': '0,10 10,0 1,11 11,1 8,9 9,8 9,9 10,18 18,10', 'B': '0,13 13,0',
          'C': '1,16 16,1 15,16 16,15 2,13 13,2 6,8 11,17 17,11', 'D': '14,13 14,14 17,16'}   # Regimeanalyse v1.2, §2
GRUPPE = {tuple(int(x) for x in p.split(',')): g for g, s in GRUPPE.items() for p in s.split()}
el = None                                   # Modul ereignisloeser, je Prozess geladen


def _laden(repo):
    global el
    sys.path.insert(0, os.path.join(repo, 'code'))
    import ereignisloeser
    el = ereignisloeser


def konfiguration(i2, i3):
    """Kennzeichen der Phasenkonfiguration bis auf Modultausch und Zeitverschiebung (identische Module)."""
    s = (0, i2, i3)
    return min(tuple(sorted((x - c) % 19 for x in s)) for c in s)


def lauf(sy, z, n):
    """n Perioden in Blöcken ab Zustand z; Poincaré-Schnitt (n + 1) und Kenngrößen je Periode."""
    X, V, tf, fm = [], [], [], []
    x, v = float(z[0]), float(z[1])
    for b in range(0, n, BLOCK):
        m = min(BLOCK, n - b)
        r = el.simulate(sy, x, v, 0.0, m)
        X.append(r['PX'][:m]); V.append(r['PV'][:m]); tf.append(r['tflug']); fm.append(r['Fmax'])
        x, v = r['PX'][-1], r['PV'][-1]
    return np.r_[np.concatenate(X), x], np.r_[np.concatenate(V), v], np.concatenate(tf), np.concatenate(fm)


def periode(X, V, pmax=200, n_last=400, tv=1e-9, tx=1e-11):
    """Kleinste Periode p (0: keine) und erste Periode, ab der die Wiederkehr bis zum Ende gilt."""
    n = V.size - 1
    for p in range(1, pmax + 1):
        i = np.arange(n - n_last - p + 1, n - p + 1)
        ab = [max(abs(V[n] - V[n - j]) / tv, abs(X[n] - X[n - j]) / tx) for j in range(1, p)]
        if ab and min(ab) < 1e3:
            continue
        if np.abs(V[i + p] - V[i]).max() < tv and np.abs(X[i + p] - X[i]).max() < tx:
            bad = np.flatnonzero((np.abs(V[p:] - V[:-p]) >= tv) | (np.abs(X[p:] - X[:-p]) >= tx))
            return p, 0 if bad.size == 0 else int(bad[-1]) + 1
    return 0, None


def wachstum(sy, x, v, abschnitte=80, m=5, d0=1e-9, skala=100.0):
    """Mittlere Wachstumsrate (ln je Periode); Abstand = √((100·Δx)² + Δv²) (1 mm entspricht 0,1 m/s)."""
    xa, va, xb, vb, s = x, v, x, v + d0, 0.0
    for _ in range(abschnitte):
        ra = el.simulate(sy, xa, va, 0.0, m, auswertung=False)
        rb = el.simulate(sy, xb, vb, 0.0, m, auswertung=False)
        xa, va, xb, vb = ra['PX'][-1], ra['PV'][-1], rb['PX'][-1], rb['PV'][-1]
        dx, dv = skala * (xb - xa), vb - va
        d = float(np.hypot(dx, dv))
        if d == 0.0:
            return float('-inf')
        s += np.log(d / d0)
        xb, vb = xa + dx / d * d0 / skala, va + dv / d * d0
    return s / (abschnitte * m)


def punkt(a):
    i2, i3 = a
    t0 = time.time()
    sy = el.System(phis=(0.0, i2 * 360 / 19, i3 * 360 / 19))
    out = {}
    for art, n in (('std', N_STD), ('imp', N_IMP)):
        X, V, tf, fm = lauf(sy, el.startzustand(sy, art), n)
        p, ab = periode(X, V)
        e = min(10000, n // 3)
        out[art] = dict(zustand=f'P{p}' if p else 'unregelmaessig', ab_s='' if ab is None else round(ab * sy.T, 1),
                        liftoff_pct=100 * tf[-e:].sum() / (e * sy.T), F_max=fm[-e:].max(), meanv=V[500:n].mean(),
                        sdv=V[500:n].std(), ende=(X[-1], V[-1]))
    out['wachstum'] = wachstum(sy, *out['std']['ende'])
    return a, out, time.time() - t0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--repo', required=True)
    ap.add_argument('--aus', default='ergebnisse_23_punkte.csv')
    ap.add_argument('--kerne', type=int, default=2)
    a = ap.parse_args()
    d = os.path.join(a.repo, 'data')
    alt = {n: {(int(r['i2']), int(r['i3'])): r for r in csv.DictReader(open(os.path.join(d, n), encoding='utf-8'))}
           for n in ('regime_2400s.csv', 'regime_2400s_dt2.csv')}
    punkte = list(alt['regime_2400s.csv'])
    with Pool(a.kerne, initializer=_laden, initargs=(a.repo,)) as pool:
        erg = {}
        for p, o, s in pool.imap_unordered(punkt, punkte, chunksize=1):
            erg[p] = o
            print(f'{len(erg):2d}/23  {p}  std {o["std"]["zustand"]}  imp {o["imp"]["zustand"]}  {s:.0f} s', flush=True)
    felder = ('i2,i3,phi2_deg,phi3_deg,konfiguration,gruppe_regimeanalyse,std_zustand,std_ab_s,std_liftoff_pct,'
              'std_F_max_N,std_meanv,std_sdv,wachstum_je_periode,imp_zustand,imp_ab_s,imp_liftoff_pct,imp_F_max_N,'
              'rk4_meanv,rk4_sdv,rk4_dt2_meanv,rk4_dt2_sdv').split(',')
    with open(a.aus, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(felder)
        for p in sorted(punkte, key=lambda q: (konfiguration(*q), q)):
            o, s, i = erg[p], erg[p]['std'], erg[p]['imp']
            q, q2 = alt['regime_2400s.csv'][p], alt['regime_2400s_dt2.csv'][p]
            w.writerow([*p, f'{p[0] * 360 / 19:.3f}', f'{p[1] * 360 / 19:.3f}', '-'.join(map(str, konfiguration(*p))),
                        GRUPPE[p], s['zustand'], s['ab_s'], f'{s["liftoff_pct"]:.3f}', f'{s["F_max"]:.2f}',
                        f'{s["meanv"]:.6f}', f'{s["sdv"]:.6f}', f'{o["wachstum"]:+.3f}', i['zustand'], i['ab_s'],
                        f'{i["liftoff_pct"]:.3f}', f'{i["F_max"]:.2f}', f'{float(q["meanv"]):.6f}',
                        f'{float(q["sdv"]):.6f}', f'{float(q2["meanv"]):.6f}', f'{float(q2["sdv"]):.6f}'])
    print('geschrieben:', a.aus)


if __name__ == '__main__':
    main()
