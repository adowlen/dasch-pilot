"""Step 2. Per star: normal level, scatter, how often it is missed on deep plates, and catalog neighbors. Plus the loss curve: how often a plate shows an ordinary star, by margin (plate limit minus star)."""
import sys, json, glob, pickle, numpy as np, pandas as pd
sys.path.insert(0, 'WORK/giants/scripts'); import fade3
B = 'WORK/'; O = B + '/giants/v4test/sealed/work/'
def star(t): return fade3.Star(fade3.usable(t))
def sep(ra, dec, a, d): return np.hypot(((ra - a + 180) % 360 - 180) * np.cos(np.radians(d)), dec - d) * 3600
if __name__ == '__main__':
    s = pd.read_csv(O + 'base_stars.csv'); T = pickle.load(open(O + 'base.pkl', 'rb')); o = []; X, Y, Z = [], [], []
    cen = {f: pd.DataFrame(json.load(open(glob.glob(B + f'/dasch-pilot/runs/*dimming-batch*/{f}/census.json')[0]))['sources'].values()) for f in s.field.unique()}
    for r in s.itertuples():
        S = star(T[r.ref_text]); z = S.level(S.mag); d = dict(ref_text=r.ref_text)
        if z is not None:
            det, miss, x, lim, normal, deep, sh, good = z; e = x[det] - normal; n = (deep & (det | miss)).sum()
            c = cen[r.field]; w = sep(c.ra_deg.astype(float).values, c.dec_deg.astype(float).values, r.ra_deg, r.dec_deg); m = c.stdmag.astype(float).values; k = (w > 2) & (w < 45) & (m < r.stdmag + 1.5)
            y = S.year[det]; yr = pd.Series(e).groupby(np.floor(y / 3)).agg(['median', 'size']); yr = yr[yr['size'] >= 8]['median']
            d.update(normal=normal, scatter=1.4826 * np.median(np.abs(e - np.median(e))), n_det=det.sum(), missrate=miss.sum() / max(n, 1), n_deep=n, slow=yr.max() - yr.min() if len(yr) > 1 else np.nan, near=w[k].min() if k.any() else np.nan, near_mag=(m[k][w[k].argmin()] - r.stdmag) if k.any() else np.nan, cams=(np.bincount(S.cam[det]) >= 20).sum())
            q = z[0] | miss; q = (det | (~np.isfinite(S.mag) & ~S.rej)) & (S.limit > 0); X.append((lim - normal)[q]); Y.append(det[q]); Z.append(np.where(det, x - normal, np.nan)[q])
        o.append(d)
    o = s.merge(pd.DataFrame(o), on='ref_text'); o.to_csv(O + 'stats.csv', index=False); X, Y, Z = map(np.concatenate, (X, Y, Z))
    E = np.arange(-1.5, 5.01, .25); k = np.digitize(X, E); C = pd.DataFrame([dict(margin=(E[i - 1] + E[i]) / 2, n=(k == i).sum(), seen=Y[k == i].mean(), noise=1.4826 * np.nanmedian(np.abs(Z[k == i] - np.nanmedian(Z[k == i]))), bias=np.nanmedian(Z[k == i])) for i in range(1, len(E))]); C.to_csv(O + 'loss_curve.csv', index=False)
    print(C.round(3).to_string()); print(o[['normal', 'scatter', 'missrate', 'slow', 'near', 'cams', 'n_det']].describe().round(2).to_string())
    print(o.groupby('field').agg(n=('ra_deg', 'size'), w=('ra_deg', lambda v: np.ptp(v)), h=('dec_deg', np.ptp)))
