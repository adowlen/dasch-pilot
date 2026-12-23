#!/usr/bin/env python3
"""The plan exactly as written (similar stars' own rates), for comparison; the shared cause of the Chamaeleon flags; plates that would settle the weakest explanation."""
from explain import *
R = pd.read_csv('cache/raw_scan.csv'); prim = S.index[(S.primary == 1) & ~S.offset_entry & (S.n_use >= 5)]
for rev, d in ((False, 'vanished'), (True, 'appeared')):
    o = []
    for i in prim:
        q = L.stat(*star(i), GRP, rev, np.nan, True, True)
        if q[4] >= 5 and q[3] >= 10 and q[1] >= 8 and q[0] < 1e-5: o.append((S.field[i], S['name'][i], '%.1e' % q[0], round(q[1], 1)))
    print('as written,', d, len(o), o)
# same corner of Chamaeleon: how many of its stars' early plates carry only flagged detections, by flag
fl = P['fl']; c = S[(S.field == 'cha') & (S.primary == 1) & ~S.offset_entry]; bt = lambda a, k: ((a >> k) & 1).astype(bool)
for tag, w in (('corner (RA 114-120, Dec under -82.9)', c[(c.ra_deg.between(114, 120)) & (c.dec_deg < -82.9)]), ('rest of the field', c[~((c.ra_deg.between(114, 120)) & (c.dec_deg < -82.9))])):
    m = np.isin(P['star'], w.index) & (P['ser'] == np.where(us == 'b')[0][0]) & (P['t'] < 1908) & (P['lim'] > S.mag.values[P['star']] + .75); s = P['state'][m]; print(tag, 'stars', len(w), 'deep b plates before 1908', int(m.sum()), 'usable %.2f flagged %.2f not listed %.2f' % ((s == 3).mean(), ((s == 1) | (s == 2)).mean(), (s == 0).mean()), '; of the flagged, bit BIN_DRAD_UNKNOWN %.2f' % bt(fl[m][(s == 1)], 15).mean())
i = S.index[S.name == 'APASS_J013247.2-595109'][0]; t, cc, g, u, _, _ = star(i); a, b = S.plo[i], S.phi[i]; w = u | (P['state'][a:b] == 1); near = np.hypot(P['dx'][a:b] + 9, P['dy'][a:b]) < 20; k = w & near & (t > 1920)
px = [np.polyfit(t[k] - 1900, P[z][a:b][k], 1) for z in ('dx', 'dy')]; print('hyi star motion E,N arcsec a year', px[0][0], px[1][0], 'place in 1900 (offset from catalog)', px[0][1], px[1][1])
q = np.where((t < 1924.5) & (P['state'][a:b] == 0))[0]; q = q[np.argsort(-P['lim'][a:b][q])][:12]
for z in q: print(us[cc[z]], P['plate'][a + z], round(t[z], 2), 'limit %.1f' % P['lim'][a + z], 'g %.2f' % g[z], 'expected place RA %.5f Dec %.5f' % (S.ra_deg[i] + (px[0][1] + px[0][0] * (t[z] - 1900)) / 3600 / np.cos(np.radians(S.dec_deg[i])), S.dec_deg[i] + (px[1][1] + px[1][0] * (t[z] - 1900)) / 3600))
C = pd.read_pickle('cache/catalog.pkl'); C = C[C.field == 'hyi']; x, y = sky(C.ra_deg.values, C.dec_deg.values, S.ra_deg[i], S.dec_deg[i]); C = C.assign(e=x.round(1), n=y.round(1)); print(C[np.hypot(x, y) < 60][['ref_text', 'stdmag', 'color', 'e', 'n']])
