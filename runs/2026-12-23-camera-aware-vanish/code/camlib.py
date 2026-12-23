"""Core of the camera-by-camera test. Fixed 2026-12-23 before any flag was looked at.

For one star: every plate i of series c has g_i = P(listed | series, margin = plate limit - star magnitude), read from the pooled
record of its similar stars. For a cut, each series' plates on the far side are predicted from
  own rate       k_c / E_c, the star's own listings over the pooled expectation on the near side, if the series has plates there that could show it
  similar stars  otherwise. As the plan is written this is the similar stars' own rate f_jc in that series.
Chance of no listing at all on the far side = product over own-rate series of (E_near / (E_near + E_far))^k_near, times the mean over similar
stars j of the chance their rates give. The own part is the exact conditional chance for a steady star, so it carries the uncertainty of a
rate learned from few listings; similar stars are averaged whole, so their cameras are not treated as independent.

CHANGE FROM THE PLAN (made before any flag was seen, because the plan's own check failed: hyi 149 came out with 55 expected detections).
Only stars with 100+ detections were ever saved, so similar stars in glare are the well-listed ones and promise too much. For a series with no
near-side plates, the similar stars now give the ratio of that series' rate to their rate on the other cameras of the same sharpness group
(under or over 300 arcsec/mm), and the star's own near-side listing on that group sets the level. With under 3 expected near-side listings in the
group, the plan's wording is used as written."""
import numpy as np, numba as nb
EDGE = np.arange(-.5, 4.01, .25); NX = len(EDGE) + 1; GMIN = .05
MIN_LIST, MIN_YEARS, MIN_EXP, PMAX = 5, 10., 8., 1e-5
def xbin(x): return np.digitize(x, EDGE).astype(np.int16)

@nb.njit(cache=True)
def stat(t, c, g, u, dk, dE, grp, rev, fixed_cut, quick=False, as_written=False):
    """t sorted; u listed; dk,dE [similar star, series]; grp 0 sharp 1 coarse. rev = appeared. fixed_cut (years) or nan = the star's own last/first listing.
    returns p0, expected on far side, part expected from own-rate series, years on far side, listings near side, cut"""
    n = len(t); nc = len(grp); kn = np.zeros(nc); En = np.zeros(nc); Ef = np.zeros(nc); K = 0; cut = fixed_cut
    if np.isnan(cut):
        if rev:
            for i in range(n):
                if u[i]: cut = t[i]; break
        else:
            for i in range(n - 1, -1, -1):
                if u[i]: cut = t[i]; break
        if np.isnan(cut): return 1., 0., 0., 0., 0, cut
    far = 0.
    for i in range(n):
        near = (t[i] >= cut) if rev else (t[i] <= cut)
        if near:
            if u[i]: K += 1; kn[c[i]] += 1
            if g[i] >= GMIN: En[c[i]] += g[i]
        elif g[i] >= GMIN:
            Ef[c[i]] += g[i]
            if g[i] >= .2: far = max(far, abs(t[i] - cut))
    if quick and (K < MIN_LIST or far < MIN_YEARS): return 1., 0., 0., far, K, cut
    lp = 0.; eo = 0.; m = 0; idx = np.zeros(nc, np.int64); kg = np.zeros(2); Eg = np.zeros(2)
    for a in range(nc):
        if En[a] > 0: kg[grp[a]] += kn[a]; Eg[grp[a]] += En[a]
        if Ef[a] <= 0: continue
        if En[a] > 0: eo += kn[a] / En[a] * Ef[a]; lp += kn[a] * np.log(En[a] / (En[a] + Ef[a]))
        else: idx[m] = a; m += 1
    es = 0.
    if m:
        s = 0.; nd = 0; lev = (Eg >= 3.) & (not as_written)
        for j in range(dk.shape[0]):
            sk = 0.; sE = 0.
            for q in range(m): sk += dk[j, idx[q]]; sE += dE[j, idx[q]]
            if sE < 3: continue
            rk = np.zeros(2); rE = np.zeros(2)
            for a in range(nc):
                if En[a] > 0: rk[grp[a]] += dk[j, a]; rE[grp[a]] += dE[j, a]
            f0 = sk / sE; e = np.zeros(2)
            for q in range(m): a = idx[q]; e[grp[a]] += (dk[j, a] + f0) / (dE[j, a] + 1) * Ef[a]
            l = 0.; x = 0.; ok = True
            for h in range(2):
                if e[h] <= 0: continue
                if lev[h]:
                    if rk[h] < 5: ok = False; break
                    z = e[h] / (rk[h] / rE[h]); l += (kg[h] + .5) * np.log((Eg[h] + .5) / (Eg[h] + .5 + z)); x += (kg[h] + .5) / (Eg[h] + .5) * z
                else: l -= e[h]; x += e[h]
            if not ok: continue
            s += np.exp(l); es += x; nd += 1
        if nd >= 20: lp += np.log(s / nd + 1e-300); es /= nd
        else: es = 0.
    return np.exp(lp), eo + es, eo, far, K, cut

@nb.njit(cache=True)
def simulate(t, c, g, rate, dk, dE, grp, rev, nsim, seed):
    """steady-star histories: listed with chance min(rate_c g_i, .97); returns p0 where all other flag conditions hold, else 1"""
    np.random.seed(seed); n = len(t); u = np.zeros(n, nb.boolean); out = np.ones(nsim); pr = np.minimum(rate[c] * g, .97)
    for s in range(nsim):
        # only histories whose last (first) listing is 10+ years from the end can matter
        for i in range(n): u[i] = np.random.random() < pr[i]
        p, e, eo, y, K, cut = stat(t, c, g, u, dk, dE, grp, rev, np.nan, True)
        if K >= MIN_LIST and y >= MIN_YEARS and e >= MIN_EXP: out[s] = p
    return out
