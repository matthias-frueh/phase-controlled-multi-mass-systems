"""G4 für Konfigurationen und Einzelmodul-Kontrollläufe im Profilstand 2026-11 (Auftrag vom 20.10.2026, b1; Regeln
g4.verfahren, g4.b_plus, g4.zielrate, g4.lj; Entscheidungsvorlage vom 19.10.2026, Abschnitt 2).

Modi (g4.verfahren):
- 'b_plus' (Standard): konfigurationsabhängige Schwelle von D_F aus Phase-0-Größen mit vier Korrekturen gegenüber der
  Standardisierung v2 von PR #22:
  (1) Mischung der vorhergesagten Jitterstreuung über die Laufgrößen: s_i² = E_{τ,A}[2·Var_e F(φ_i + τ + e; A)] mit den
      Relativphasen τⱼ = offⱼ + δⱼ − δ₁ (j = 2, 3) und den Modulamplituden A aus den Komponentenschätzern von Phase 0
      (laufgroessen: σ_off,j aus den Pilot-Laufmitteln, σ_δ,j und σ_a,j aus den Lⱼ-Läufen; dieselben wie im Generator),
      e die Fünftelmittel der Indexphasen (σⱼ/√n_f). τ wird nicht zu e addiert (Var_τ E_e F fällt in D_F heraus).
      Die Pilotgröße s̄_P² wird mit derselben Mischung an der Soll-Lage der Piloten gebildet.
  (2) Liegt der vorhergesagte Knick innerhalb ±u(Δδⱼ), das Maximum von s über diesen Bereich; gerechnet wird das
      Maximum über die Verschiebungen 0, ±u(Δδ₂), ±u(Δδ₃) an jeder Konfiguration (an glatten Punkten ändert es s
      kaum; konservativ). Nicht für s̄_P²: σ_Δ,F,P ist an der tatsächlichen Lage der Piloten beobachtet, ein Maximum
      vergrößerte s̄_P² und verkleinerte damit σ_W und jedes T_i oberhalb der Untergrenze.
  (3) Feste Ziehungen, auf Mittel null und Einheitskovarianz normiert (antithetisch, Cholesky der Stichprobe).
  (4) Schwelle über ein Quantil statt über die Streuung: Die bedingte Verteilung von D_F bei gegebenen Laufgrößen ist
      näherungsweise normal mit Varianz 2·Var_e F + σ_W² (σ_W² = max(0, σ²_Δ,F,P − s̄_P²), Boden aus den Piloten); über
      die Laufgrößen gemischt hat D_F schwere Ränder. T_i löst E_{τ,A}[2·Φ̄(T_i/√v)] = α mit α = 2·Φ̄(3), Untergrenze
      3·σ_Δ,F,P. Die endliche Schätzunsicherheit von σ_Δ,F,P (MAD aus den gültigen Piloten) erhöht die Rate wie bei der
      3σ-MAD-Regel; das Arbeitsziel ≤ 1,5 % je Konfiguration und Lauf (g4.zielrate, D_N und D_F zusammen) ist eine
      Zielvorgabe unter dem benannten Nullmodell, keine bestätigte Rate.
  Gebunden an k_max, N_z (n_f), den Kalibrierstand (Δδⱼ, u(Δδⱼ)) und die Konfiguration. Fehlt s_i (Konfiguration
  nicht standardisiert), ist G4 für diesen Lauf „nicht prüfbar“.
- 'd' (Diagnose-/Entwicklungsmodus): phasenkorrigierte Fünftel-Differenz D = D_F − (F̂_letzt − F̂_erst), F̂ aus den
  gemessenen Fünftelzeigern und den Einzelmodul-Mittelkurven der Phase 0; eine Schwelle 3·σ_D aus den ebenso
  korrigierten gültigen Piloten für alle Konfigurationen. Ohne Fünftelzeiger (ältere Laufzusammenfassungen) ist D „nicht
  prüfbar“; es wird nicht still durch B+ ersetzt.
- 'je_laufart' (historisch): 3·σ_Δ,X je Laufart wie bis PR #23.
Lⱼ (g4.lj): Schwelle k(n₀ⱼ)·σ_Δ,X,Lⱼ mit dem von n abhängigen Faktor, der unter dem Normalmodell mit MAD-Schätzer aus n
Läufen dieselbe Rate je Prüfgröße ergibt wie 3σ bei bekanntem σ; dazu als Vergleich die Pooling-Variante über die mit
dem Phase-0-Betrag ihrer Größe standardisierten Module (n = Σn₀ⱼ) mit einer Homogenitätsprüfung der Modulstreuungen
(Bartlett mit den effektiven Freiheitsgraden des MAD-Schätzers, genähert).
Alle Schwellen der Phase 1 (σ_Δ,F,P und σ_Δ,N,K der Piloten, σ_Δ,X,Lⱼ mit n₀ⱼ) stammen aus den gültigen Phase-0-Läufen
(A9.2 (4)); G4 der Phase 0 und p̂ rechnen mit σ_Δ aus allen Läufen (A9.2 (1), Satz der Pilotanalyse).
"""
from functools import lru_cache

import numpy as np
from scipy import optimize, special, stats

from . import konventionen as kv, vorhersage as vh

VERSION = 'g4-2026-11.2'
MODI = ('b_plus', 'd', 'je_laufart')
N_MISCHUNG = 32                      # Ziehungen der Laufgrößen (τ, A), antithetisch verdoppelt
N_FUENFTEL = 12                      # Ziehungen der Fünftelmittel e, antithetisch verdoppelt
SEED_ZIEHUNGEN = 20261020
FAKTOR = 3.0
VERDOPPLUNGEN = 60                   # der oberen Suchgrenze von k(n) höchstens; danach Abbruch mit Meldung


def alpha(faktor=FAKTOR):
    """Nominale zweiseitige Rate je Prüfgröße der 3σ-Regel bei bekanntem σ."""
    return float(2 * stats.norm.sf(faktor))


def _normiert(n, d, seed):
    """n antithetisch verdoppelte Standardnormalziehungen (2n, d) mit Stichprobenmittel 0 und Einheitskovarianz."""
    z = np.random.default_rng(seed).standard_normal((n, d))
    z = np.concatenate([z, -z])
    L = np.linalg.cholesky(np.cov(z, rowvar=False).reshape(d, d))
    return z @ np.linalg.inv(L).T


@lru_cache(maxsize=4)
def ziehungen(n_m=N_MISCHUNG, n_e=N_FUENFTEL, seed=SEED_ZIEHUNGEN):
    """Feste normierte Ziehungen: Laufgrößen (2·n_m, 8) = (off₂, off₃, δ₁, δ₂, δ₃, a₁, a₂, a₃) und Fünftelmittel der
    Indexphasen der Module 2, 3 (2·n_e, 2)."""
    return _normiert(n_m, 8, seed), _normiert(n_e, 2, seed + 1)


def laufgroessen(lg):
    """Streuungen der Mischung aus den Komponentenschätzern von Phase 0 (laufgroessen.schaetzen; dieselben wie im
    Generator): σ_off,2, σ_off,3 [°] mit ihrer Korrelation, σ_δ,j [°], σ_a,j [1]. Nicht bestimmte Werte zählen als
    null (Komponente nicht nachgewiesen, im Bericht genannt)."""
    from . import laufgroessen as lgm
    k = lgm.komponenten(lg)

    def w(x):
        return 0.0 if x is None or not np.isfinite(float(x)) else float(x)
    rho = (lg.get('versatz') or {}).get('korrelation') or {}
    rho = rho.get('wert') if isinstance(rho, dict) else None
    rho = 0.0 if rho is None or not np.isfinite(float(rho)) else float(np.clip(rho, -0.99, 0.99))
    return dict(off=np.array([w(k['sigma_off_grad'][j]) for j in (1, 2)]), rho_off=rho,
                delta=np.array([w(x) for x in k['sigma_delta_grad']]), a=np.array([w(x) for x in k['sigma_a']]))


def _mischung(lg, n_m=N_MISCHUNG):
    """Relativphasen τ (2·n_m, 3) [°] (Modul 1: 0) und Amplituden A (2·n_m, 3) aus den normierten Ziehungen."""
    Z, _ = ziehungen(n_m)
    o2 = lg['off'][0] * Z[:, 0]
    o3 = lg['off'][1] * (lg['rho_off'] * Z[:, 0] + np.sqrt(1 - lg['rho_off'] ** 2) * Z[:, 1])
    d = lg['delta'][None, :] * Z[:, 2:5]
    tau = np.column_stack([np.zeros(len(Z)), o2 + d[:, 1] - d[:, 0], o3 + d[:, 2] - d[:, 0]])
    A = 1.0 + lg['a'][None, :] * Z[:, 5:8]
    return tau, A


def _F(phi_idx, Nbar, daempfung, kmax):
    """F_min − ⟨N⟩ (k ≤ k_max) für Indexphasen phi_idx (…, 3) [°] mit Amplituden in Nbar (…, 3, K)."""
    K = Nbar.shape[-1]
    k = np.arange(1, K + 1)
    rho = kv.zeigerfaktor(phi_idx, k) * daempfung
    return vh.fmin_rel_viele(np.einsum('...jk,...jk->...k', rho, Nbar)[..., :kmax])


def bedingte_varianzen(phi_profil, Nbar0, dd, jitter_grad, n_f, kmax, lg, verschiebung=(0.0, 0.0)):
    """2·Var_e F je Ziehung der Laufgrößen an einer Konfiguration (Profilphasen (0, φ₂, φ₃)); Rückgabe (2·n_m,)."""
    tau, A = _mischung(lg)
    _, e1 = ziehungen()
    K = Nbar0.shape[-1]
    k = np.arange(1, K + 1)
    daempfung = np.exp(-0.5 * np.outer(np.radians(np.asarray(jitter_grad, float)), k) ** 2)
    s_e = np.asarray(jitter_grad, float)[1:] / np.sqrt(n_f)
    idx0 = np.asarray(phi_profil, float) - np.asarray(dd, float) + np.r_[0.0, verschiebung]
    e = np.column_stack([np.zeros(len(e1)), s_e[0] * e1[:, 0], s_e[1] * e1[:, 1]])           # (n_e, 3)
    phi = idx0[None, None, :] + tau[:, None, :] + e[None, :, :]                              # (n_m, n_e, 3)
    Nb = A[:, None, :, None] * Nbar0[None, None]
    F = _F(phi, Nb, daempfung[None, None], kmax)
    return 2.0 * F.var(axis=1, ddof=1)


def _quantil_schwelle(v, sigma_W2, a):
    """T mit mean(2·Φ̄(T/√(v + σ_W²))) = a (Skalenmischung normaler Verteilungen)."""
    s = np.sqrt(np.asarray(v, float) + sigma_W2)
    s = s[s > 0]
    if s.size == 0:
        return 0.0
    f = lambda T: float(np.mean(special.erfc(T / s / np.sqrt(2)))) - a                   # noqa: E731
    hi = 10 * s.max()
    return float(optimize.brentq(f, 0.0, hi, xtol=1e-12 * hi))


def bplus(konfigurationen, piloten, Nbar0, dd, u_dd, jitter_grad, n_f, kmax, sigma_P_F, lg, regel):
    """Schwellen von D_F je Konfiguration nach B+.

    konfigurationen: [(id, (0, φ₂, φ₃))]; piloten: [(0, φ₂, φ₃)]; Nbar0 (3, K) Einzelmodul-Mittelkurven (Summe der
    Zellen) aus P0.8; dd, u_dd (3,) Δδⱼ und u(Δδⱼ) [°]; jitter_grad (3,) σⱼ der Piloten [°]; n_f Zyklen je Fünftel;
    sigma_P_F gepooltes σ_Δ,F der gültigen Piloten (A9.2 (4)); lg: laufgroessen.schaetzen; regel: Wert von g4.b_plus.
    s_i mit dem Maximum über die Verschiebungen ±u(Δδⱼ), s_P der Piloten mit derselben Mischung an der Soll-Lage.
    Rückgabe dict(schwellen_F, s, s_P, sigma_W, knick, alpha, …)."""
    erwartet = dict(mischung='Laufversatz, Phasenrest, Modulamplitude', piloten='dieselbe Mischung für s̄_P',
                    knick='Maximum über ±u(Δδⱼ)', ziehungen='normiert', schwelle='quantil')
    if {k: regel.get(k) for k in erwartet} != erwartet:
        raise ValueError(f'g4.b_plus: Bestandteile {regel} nicht umgesetzt')
    unten = float(regel['untergrenze_faktor'])
    a = alpha(unten)
    lg = laufgroessen(lg)
    u = np.asarray(u_dd, float)
    versch = [(0.0, 0.0), (u[1], 0.0), (-u[1], 0.0), (0.0, u[2]), (0.0, -u[2])]

    def var_max(phi):
        V = np.stack([bedingte_varianzen(phi, Nbar0, dd, jitter_grad, n_f, kmax, lg, v) for v in versch])
        j = int(np.argmax(V.mean(1)))
        return V[j], j
    s_P2 = [float(bedingte_varianzen(p, Nbar0, dd, jitter_grad, n_f, kmax, lg).mean()) for p in piloten]   # Soll-Lage
    sbar_P2 = float(np.mean(s_P2))
    sigma_W2 = max(0.0, float(sigma_P_F) ** 2 - sbar_P2)
    out_T, out_s, knick = {}, {}, {}
    for cid, phi in konfigurationen:
        V, j = var_max(phi)
        out_s[cid] = float(np.sqrt(V.mean()))
        knick[cid] = bool(j != 0)                                    # Maximum an verschobener Lage
        out_T[cid] = max(unten * float(sigma_P_F), _quantil_schwelle(V, sigma_W2, a))
    return dict(version=VERSION, modus='b_plus', schwellen_F=out_T, s=out_s, s_P=[float(np.sqrt(x)) for x in s_P2],
                sbar_P=float(np.sqrt(sbar_P2)), sigma_W=float(np.sqrt(sigma_W2)), sigma_P_F=float(sigma_P_F),
                alpha=a, untergrenze=unten * float(sigma_P_F), maximum_verschoben=knick, k_max=int(kmax), n_f=int(n_f),
                laufgroessen=dict(off_grad=lg['off'].tolist(), rho_off=lg['rho_off'], delta_grad=lg['delta'].tolist(),
                                  a=lg['a'].tolist()),
                ziehungen=dict(mischung=2 * N_MISCHUNG, fuenftel=2 * N_FUENFTEL, seed=SEED_ZIEHUNGEN),
                hinweis='Arbeitsziel ≤ 1,5 % Fehlausschlüsse je Konfiguration und Lauf (g4.zielrate) unter dem '
                        'benannten Nullmodell; keine bestätigte Rate')


# ── D: phasenkorrigierte Fünftel-Differenz ────────────────────────────────────────────────────────────────
def fuenftel_vorhersage(fz, Nbar0, n_f, kmax):
    """F̂ (…, 2) des ersten und letzten Fünftels eines Kombinationslaufs aus den Fünftelzeigern fz (…, 2, 3) =
    Σ_c e^{−iφⱼ,c} (k = 1; Modul 1 als Bezug n_f) und den Einzelmodul-Mittelkurven Nbar0 (3, K):
    ρⱼₖ = (ζ/|ζ|)^k·(|ζ|/n_f)^{k²}. Fehlt ein Zeiger (nan), ist F̂ nan."""
    fz = np.asarray(fz, complex)
    K = Nbar0.shape[-1]
    k = np.arange(1, K + 1)
    a = np.abs(fz)
    ph = fz / np.where(a > 0, a, 1.0)
    r = np.clip(a / n_f, 1e-300, 1.0)
    rho = ph[..., None] ** k * r[..., None] ** (k ** 2)
    Y = np.einsum('...jk,jk->...k', rho, Nbar0)[..., :kmax]
    ok = np.isfinite(Y).all(-1)
    out = np.full(ok.shape, np.nan)
    if ok.any():
        out[ok] = vh.fmin_rel_viele(Y[ok])
    return out


def d_statistik(DF, fz, Nbar0, n_f, kmax):
    """D = D_F − (F̂_letzt − F̂_erst); nan ohne Fünftelzeiger."""
    F = fuenftel_vorhersage(fz, Nbar0, n_f, kmax)
    return np.asarray(DF, float) - (F[..., 1] - F[..., 0])


def d_schwelle(D_piloten, faktor=FAKTOR):
    x = np.asarray(D_piloten, float)
    x = x[np.isfinite(x)]
    if x.size < 2:
        return None
    s = float(1.4826 * np.median(np.abs(x - np.median(x))))
    return dict(modus='d', sigma_D=s, schwelle_D=faktor * s, n_piloten=int(x.size), faktor=faktor, version=VERSION)


# ── Lⱼ: von n abhängige Schwelle, Pooling-Vergleich ───────────────────────────────────────────────────────
def _suchintervall(f, unten, oben, was, verdopplungen=VERDOPPLUNGEN):
    """Suchintervall für die Nullstelle einer fallenden Funktion f mit f(unten) > 0: (unten, oben), wenn f(oben) ≤ 0
    ist; sonst wird die obere Grenze verdoppelt, bis f dort nicht mehr positiv ist, und die untere rückt auf die
    letzte Grenze mit f > 0 nach. Bleibt f auch nach `verdopplungen` Verdopplungen positiv: ValueError."""
    for _ in range(verdopplungen + 1):
        if f(oben) <= 0:
            return unten, oben
        unten, oben = oben, 2 * oben
    raise ValueError(f'{was}: kein Vorzeichenwechsel bis {unten:g}')


@lru_cache(maxsize=64)
def faktor_n(n, faktor=FAKTOR, n_mc=40_000, seed=SEED_ZIEHUNGEN):
    """k(n): E_σ̂[2·Φ̄(k·σ̂/σ)] = 2·Φ̄(faktor) für σ̂ = 1,4826·MAD aus n Normalwerten (unabhängig vom geprüften
    Lauf; feste Ziehungen, deterministisch). Für n → ∞ geht k(n) gegen faktor.

    Nullstellensuche: zuerst in [faktor, 4·faktor]; liegt die Lösung darüber, wird die obere Grenze verdoppelt
    (_suchintervall; Korrektur vom 14.11.2026, davor brach die Suche in diesem Fall ab). Mit den festen Ziehungen
    und faktor = 3 liegt die Lösung ab n = 6 im ersten Intervall (k(6) ≈ 11,68, k(7) ≈ 11,23); dort rechnet die
    Suche mit demselben Intervall wie vor der Korrektur, die Werte sind bitgleich. Für n = 3, 4, 5 liegt die Lösung
    darüber (k ≈ 324,75; 26,45; 23,72): σ̂ aus so wenigen Läufen ist sehr unsicher, die Schwelle liegt dann weit über
    3σ und spricht nur noch auf sehr große Abweichungen an. Die untere Grenze bleibt faktor: σ̂ unterschätzt σ im
    Mittel und Φ̄ ist auf (0, ∞) konvex, die Rate bei k = faktor liegt also über dem Ziel."""
    n = int(n)
    if n < 3:
        raise ValueError('faktor_n: n ≥ 3')
    x = np.random.default_rng(seed + n).standard_normal((n_mc, n))
    s = 1.4826 * np.median(np.abs(x - np.median(x, 1, keepdims=True)), 1)
    a = alpha(faktor)
    f = lambda k: float(np.mean(special.erfc(k * s / np.sqrt(2)))) - a                   # noqa: E731
    unten, oben = _suchintervall(f, faktor, 4 * faktor, f'faktor_n (n = {n})')
    return float(optimize.brentq(f, unten, oben, xtol=1e-10))


@lru_cache(maxsize=64)
def freiheitsgrade_mad(n, n_mc=40_000, seed=SEED_ZIEHUNGEN):
    """Effektive Freiheitsgrade f_eff(n) = 2/Var(ln σ̂²) für σ̂ = 1,4826·MAD aus n Normalwerten (feste Ziehungen wie
    faktor_n, deterministisch). Für die Stichprobenvarianz wäre das ≈ n − 1; für den MAD asymptotisch ≈ 0,37·n
    (Effizienz 0,37 am Normalmodell)."""
    n = int(n)
    if n < 3:
        raise ValueError('freiheitsgrade_mad: n ≥ 3')
    x = np.random.default_rng(seed + n).standard_normal((n_mc, n))
    s = 1.4826 * np.median(np.abs(x - np.median(x, 1, keepdims=True)), 1)
    return float(2.0 / np.var(2.0 * np.log(s), ddof=1))


def lj_schwellen(sigma_delta, n0, skalen=None, faktor=FAKTOR):
    """Lⱼ-Schwellen: n-abhängig (Standard) je Modul und Größe; Pooling-Vergleich über die mit `skalen` (je Modul
    {'N': …, 'F': …}, Phase-0-Betrag der Größe) standardisierten Streuungen, mit Bartlett-Prüfung der Homogenität.
    sigma_delta: {'L1': {'N', 'F'}, …}; n0: {'L1': n, …} (Zahl der Läufe, aus denen sigma_delta stammt).
    Im Pooling zählen je Größe nur die Module mit einem Wert und einer Skala ungleich null, einheitlich für Werte,
    Gewichte, n, Bartlett und Schwellen; mit weniger als zwei Modulen entfällt es (Korrektur vom 10.12.2026, davor
    brach der Vergleich ab, sobald ein Modul ausfiel)."""
    out = dict(n_abhaengig={}, pooling=None, faktor=faktor)
    for g in ('L1', 'L2', 'L3'):
        if g not in sigma_delta or g not in n0:
            continue
        k = faktor_n(int(n0[g]), faktor)
        out['n_abhaengig'][g] = dict(faktor=k, n=int(n0[g]), N=k * sigma_delta[g]['N'],
                                     F=None if sigma_delta[g].get('F') is None else k * sigma_delta[g]['F'])
    if skalen:
        gr = [g for g in ('L1', 'L2', 'L3') if g in sigma_delta and g in skalen]
        pool = {}
        for x in ('N', 'F'):
            gx = [g for g in gr if sigma_delta[g].get(x) is not None and skalen[g].get(x)]   # beteiligte Module
            if len(gx) < 2:
                continue
            w = [(sigma_delta[g][x] / skalen[g][x]) ** 2 for g in gx]
            nn = np.array([int(n0[g]) for g in gx])
            s2 = float(np.average(w, weights=nn - 1))
            out_b = _bartlett(np.asarray(w, float), nn)
            kp = faktor_n(int(nn.sum()), faktor)
            pool[x] = dict(sigma_std=float(np.sqrt(s2)), faktor=kp, n=int(nn.sum()), bartlett=out_b,
                           schwellen={g: kp * float(np.sqrt(s2)) * skalen[g][x] for g in gx},
                           hinweis='Vergleich, nicht Standard; Homogenität der Modulstreuungen geprüft, nicht '
                                   'vorausgesetzt (die kleine Diagnose entscheidet keine allgemeine Homogenität)')
        out['pooling'] = pool or None
    return out


def _bartlett(s2, n):
    """Bartlett-Test gleicher Varianzen für Varianzen s2 aus dem MAD-Schätzer (1,4826·MAD) und Umfänge n. Die
    χ²-Näherung setzt Var(ln s²) ≈ 2/f voraus; Statistik und Korrektur rechnen daher mit den effektiven
    Freiheitsgraden f_eff(n) des MAD-Schätzers statt n − 1 (mit n − 1 wäre der p-Wert deutlich zu klein: bei drei
    homogenen Modulen mit n₀ = 20 rund 30 % statt 5 % unter 0,05). σ̂²_MAD ist nicht skaliert χ²-verteilt; p ist eine
    Näherung (unter dem Normalmodell bei drei Modulen mit n₀ = 20 rund 3,5 % unter 0,05, leicht konservativ)."""
    f = np.array([freiheitsgrade_mad(int(m)) for m in np.asarray(n)])
    sp = float(np.sum(f * s2) / f.sum())
    T = (f.sum() * np.log(sp) - np.sum(f * np.log(s2))) / (1 + (np.sum(1 / f) - 1 / f.sum()) / (3 * (len(s2) - 1)))
    return dict(statistik=float(T), df=len(s2) - 1, p=float(stats.chi2.sf(T, len(s2) - 1)), freiheitsgrade=f.tolist(),
                hinweis='Näherung: Bartlett mit den effektiven Freiheitsgraden f_eff = 2/Var(ln σ̂²) des '
                        'MAD-Schätzers (Simulation mit festen Ziehungen) statt n − 1; p genähert, nicht exakt')


# ── Teil B: Block nr2.g4 ─────────────────────────────────────────────────────────────────────────────────
def teil_b_block(tab0, ungueltig, Nbar0, dd, u_dd, jitter_grad, kmax, konfigurationen, lg, profil):
    """nr2.g4 im Profilstand 2026-11 aus den gebundenen Phase-0-Größen (Fenster N_z und k_max des Plans): B+ (Standard,
    immer gebildet), D (wenn die Phase-0-Läufe Fünftelzeiger tragen) und die Lⱼ-Schwellen. Keine Phase-1-Daten.
    tab0: Phase-0-Läufe des Satzes; ungueltig: Lauf-IDs ungültiger Läufe; Nbar0 (3, K) Einzelmodul-Mittelkurven
    (Summe der Zellen); konfigurationen: Teil-B-Liste (id, phi, einstellung); lg: Laufgrößen des Satzes.
    σ_Δ,X und n je Laufart werden aus den gültigen Phase-0-Läufen neu gebildet (A9.2 (4): G4-Schwellen der Phase 1
    aus den gültigen Läufen); nr2.sigma_delta des Satzes (alle Läufe, G4 der Phase 0 und p̂) bleibt unverändert."""
    from . import gueltigkeit, zusammenfassung as zf
    t = tab0.auswahl(tab0.spalte('phase', int) == 0)
    nf = {int(k['n_fuenftel']) for k in t.koepfe}
    if len(nf) != 1:
        raise ValueError(f'G4: Phase-0-Läufe mit verschiedenen Fünftellängen {sorted(nf)}')
    n_f = nf.pop()
    modus = profil.wert('g4.verfahren')
    if modus not in MODI:
        raise ValueError(f'g4.verfahren {modus!r} nicht umgesetzt ({", ".join(MODI)})')
    Nbar0 = np.asarray(Nbar0, complex)
    out = dict(version=VERSION, modus_profil=modus, bindung=dict(k_max=int(kmax), N_z=int(t.koepfe[0]['n_zyklen']),
                                                                 n_f=n_f, delta_delta_grad=list(map(float, dd)),
                                                                 u_delta_delta_grad=list(map(float, u_dd))))
    konf = [(c['id'], tuple(c['phi'])) for c in konfigurationen if c['einstellung'] == 1]
    piloten = [(0.0, p2, p3) for p2, p3 in kv.PILOTEN]
    gut = np.array([k['lauf_id'] not in ungueltig for k in t.koepfe])
    sd1 = gueltigkeit.sigma_delta(t.auswahl(gut), int(kmax))           # σ_Δ,X und n aus derselben (gültigen) Stichprobe
    out['sigma_delta_phase1'] = sd1
    out['sigma_delta_quelle'] = ('gültige Phase-0-Läufe je Laufart (A9.2 (4)); G4 der Phase 0 und p̂ mit σ_Δ aus allen '
                                 'Läufen (nr2.sigma_delta)')
    sK = sd1.get('K') or {}
    if lg is None or sK.get('F') is None:
        out['b_plus'] = None
        out['b_plus_grund'] = 'Laufgrößen oder σ_Δ,F der gültigen Piloten fehlen: B+ nicht bildbar (G4 nicht prüfbar)'
    else:
        out['b_plus'] = dict(bplus(konf, piloten, Nbar0, dd, u_dd, jitter_grad, n_f, kmax, sK['F'], lg,
                                   profil.wert('g4.b_plus')), sigma_delta_K=sK)
    pil = np.array([k['konfiguration']['gruppe'] == 'pilot' and k['laufart'] == 'K' for k in t.koepfe]) & gut
    if zf.hat_fuenftelzeiger(t.daten) and pil.any():
        _, DF = gueltigkeit.fuenftel_differenzen(t, int(kmax))
        D = d_statistik(DF[pil], t.daten['fuenftel_zeiger'][pil], Nbar0, n_f, int(kmax))
        dd_ = d_schwelle(D)
        out['d'] = None if dd_ is None else dict(dd_, Nbar0=Nbar0, n_f=n_f, sigma_delta_K=sK)
    else:
        out['d'] = None
        out['d_grund'] = 'Fünftelzeiger fehlen in den Phase-0-Läufen (Format vor dem 20.10.2026): D nicht prüfbar'
    sd_lj = {g: sd1[g] for g in ('L1', 'L2', 'L3') if g in sd1}
    n0 = {g: int(v['n']) for g, v in sd_lj.items()}                     # n₀ⱼ: Zahl der Läufe des MAD
    skalen = {f'L{j}': dict(N=1.0, F=float(abs(vh.fmin_rel_viele(Nbar0[j - 1][:int(kmax)])))) for j in (1, 2, 3)}
    out['lj'] = lj_schwellen(sd_lj, n0, skalen)
    out['lj']['hinweis'] = ('Standard: n-abhängige Schwelle k(n₀ⱼ)·σ_Δ,X je Modul, σ_Δ,X und n₀ⱼ aus den gültigen '
                            'Lⱼ-Läufen der Phase 0; Pooling nur als Vergleich (D_N ohne Standardisierung, D_F mit '
                            '|F_min − ⟨N⟩| von N̄⁽ʲ⁾ standardisiert)')
    return out
