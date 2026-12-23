"""Automatic explanations. Thresholds written down before the flag list was opened."""
from model import *
RA, DE = np.load('cache/ra_deg.npy', mmap_mode='r'), np.load('cache/dec_deg.npy', mmap_mode='r'); PMR, PMD = np.load('cache/pm_ra_masyr.npy', mmap_mode='r'), np.load('cache/pm_dec_masyr.npy', mmap_mode='r'); FW = np.load('cache/fwhm_deg.npy', mmap_mode='r')
MOVE = .100          # arcsec a year, from the star's own positions (4 sigma) or the catalog's motion
SAME, DMAG = 12., .75  # a neighbor's entry counts as this star within 12 arcsec of it, nearer it than the neighbor's own place
def sky(ra, dec, a, b): return (((ra - a + 180) % 360) - 180) * np.cos(np.radians(b)) * 3600, (dec - b) * 3600
def motion(i):
    a, b = S.plo[i], S.phi[i]; w = (P['state'][a:b] >= 1) & np.isfinite(P['dx'][a:b]); t, x, y = P['t'][a:b][w], P['dx'][a:b][w], P['dy'][a:b][w]; c = P['state'][a:b][w]
    k = np.hypot(x - np.median(x[c >= 1]), y - np.median(y[c >= 1])) < 40 if w.sum() else np.zeros(0, bool); t, x, y = t[k], x[k], y[k]; r = S.lo[i]; cp = float(np.hypot(np.nan_to_num(np.nanmedian(PMR[r:S.hi[i]])), np.nan_to_num(np.nanmedian(PMD[r:S.hi[i]])))) / 1000 if np.isfinite(PMR[r:S.hi[i]]).any() else 0.
    if len(t) < 8 or np.ptp(t) < 15: return 0., 9., cp
    v = []
    for z in (x, y):
        m = np.ones(len(t), bool)
        for _ in range(4):
            q = np.polyfit(t[m] - 1940, z[m], 1); e = z - np.polyval(q, t - 1940); s = 1.4826 * np.median(abs(e[m] - np.median(e[m]))) + .05; m = abs(e) < 4 * s
        v += [q[0], s / np.sqrt(m.sum()) / max(np.std(t[m]), 1)]
    return float(np.hypot(v[0], v[2])), float(np.hypot(v[1], v[3])), cp
def place(i, near):
    a, b = S.plo[i], S.phi[i]; w = near & (P['state'][a:b] == 3); r = P['row'][a:b][w]; return S.ra_deg[i] + np.median(P['dx'][a:b][w]) / 3600 / np.cos(np.radians(S.dec_deg[i])), S.dec_deg[i] + np.median(P['dy'][a:b][w]) / 3600
def explain(i, rev, cut, far_listed=None, gone=False):
    """gone=True: a fake; the star's own flagged rows on the far side are removed with it, and neighbor rows holding its light cannot be judged"""
    a, b = S.plo[i], S.phi[i]; t = P['t'][a:b]; far = t < cut if rev else t > cut; st = P['state'][a:b]; mag = S.mag[i]; o = {}; why = []
    v, e, cp = motion(i); o.update(motion=round(v, 3), motion_err=round(e, 3), catalog_motion=round(cp, 3))
    if (v > MOVE and v > 4 * e) or cp > MOVE: why.append('moves over 0.1 arcsec a year')
    ra, dec = place(i, ~far); fk = P['ser'][a:b].astype(np.int64) * 1000000 + P['plate'][a:b]; un = far & (st != 3); keys = set(fk[un].tolist())
    dx, dy = sky(S.ra_deg.values, S.dec_deg.values, ra, dec); nb = np.where((np.hypot(dx, dy) < 60) & (np.arange(len(S)) != i))[0]; nh = nm = 0; who = []
    if not gone:
        for j in nb:
            p, q = S.plo[j], S.phi[j]; r = P['row'][p:q]; w = np.isfinite(P['m'][p:q]) & (t[0] is not None); w &= np.isin(P['ser'][p:q].astype(np.int64) * 1000000 + P['plate'][p:q], fk[un]); r = r[w]
            if not len(r): continue
            x, y = sky(RA[r], DE[r], ra, dec); x2, y2 = sky(RA[r], DE[r], S.ra_deg[j], S.dec_deg[j]); s = (np.hypot(x, y) < SAME) & (np.hypot(x, y) < np.hypot(x2, y2)); nh += int(s.sum()); nm += int((s & (abs(P['m'][p:q][w] - mag) < DMAG)).sum())
            if s.sum(): who.append(S['name'][j])
    o.update(cached_neighbors=len(nb), under_neighbor=nh, under_neighbor_normal=nm, neighbor_entry=' '.join(who))
    if nm >= 1: why.append("listed under a neighbor's entry")
    if (S.nsep[i] <= 15) or (S.gsep[i] <= 15) or (S.nsep[i] <= 45 and S.ndm[i] < 0) or (S.gsep[i] <= 45 and S.gdm[i] < 0): why.append("blended with or in the glare of a neighbor")
    fl = far & ((st == 1) | (st == 2)) if not gone else np.zeros(len(t), bool); x, y = P['dx'][a:b] , P['dy'][a:b]; mx, my = np.median(x[~far & (st == 3)]), np.median(y[~far & (st == 3)]); good = fl & (np.hypot(x - mx, y - my) < 10) & (abs(P['m'][a:b] - mag) < 1)
    o.update(flagged_far=int(fl.sum()), flagged_far_at_star=int(good.sum()), flagged_on_near_side=int((~far & ((st == 1) | (st == 2))).sum()))
    if good.sum() >= 1: why.append('flagged detections removed by quality cuts')
    o['explanation'] = '; '.join(why) if why else 'UNEXPLAINED'; return o
