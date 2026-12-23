#!/usr/bin/env python3
"""Hydrus APASS_J013247.2-595109: listing on sharp cameras (a, b, mf) against its fitted distance from the catalog place."""
from model import *
i = S.index[S.name == 'APASS_J013247.2-595109'][0]; t, c, g, u, _, _ = star(i); d = np.hypot(-15.32 + .1309 * (t - 1900), -10.37 + .1073 * (t - 1900)); m = np.isin(us[c], ('a', 'b', 'mf')) & (g > .4)   # motion fit from step7_checks.py
for lo in range(8, 22, 2):
    w = m & (d >= lo) & (d < lo + 2)
    if w.sum(): print(lo, 'to', lo + 2, 'arcsec, %.0f-%.0f' % (t[w].min(), t[w].max()), 'plates', int(w.sum()), 'usable', int(u[w].sum()))
