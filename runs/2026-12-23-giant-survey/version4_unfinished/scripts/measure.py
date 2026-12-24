"""Compact measurement table per star -> tables/CODE.csv.gz, and coverage.csv. No event search, no magnitudes printed.
Loader faults fixed: (1) RA is taken relative to the star and wrapped, so stars near 0h keep their data;
(2) position offsets are measured from the star's catalog place moved by its proper motion to the plate date, so
fast movers keep theirs. Standard cuts otherwise as in code/measure_dimming_recovery.py."""
import glob, gzip, json, os, sys
import numpy as np, pandas as pd
W = os.environ.get('GIANTS', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); REPO = os.environ.get('REPO', 'REPO')
METEOR = {'ad', 'ai', 'al', 'bi', 'darnor', 'darsou', 'fa', 'ka', 'kb', 'kh', 'meteor', 'pz'}; STANDARD_BAD, DEFECT = 47168, 1 << 25
NEED = ['date_jd', 'series', 'plate_number', 'mosaic_number', 'solution_number', 'exposure_number', 'limiting_mag_local', 'magcal_magdep', 'magcal_local_rms', 'ra_deg', 'dec_deg', 'aflags', 'a2flags', 'bflags', 'b2flags', 'pm_ra_masyr', 'pm_dec_masyr']
def rules():
    w = pd.read_csv(REPO + '/data/plate-dates/wrong_dates.csv'); wrong = set(zip(w.series, w.plate.astype(int))); b = pd.read_csv(REPO + '/runs/2026-12-23-blind-plates/blind_plates.csv'); F = {}
    for d in glob.glob(REPO + '/runs/*dimming*/*/census.json'):
        c = pd.DataFrame(json.load(open(d))['sources'].values())[['ra_deg', 'dec_deg']].astype(float); F.setdefault(d.split('/')[-2], []).append(c.values)
    return wrong, {f: set(zip(g.series, g.plate.astype(int))) for f, g in b.groupby('field')}, {f: np.vstack(v) for f, v in F.items()}
def fields_of(ra, dec, F):
    """fields whose own stars surround this position: one within 0.1 degree"""
    return [f for f, p in F.items() if (np.hypot(((p[:, 0] - ra + 180) % 360 - 180) * np.cos(np.radians(dec)), p[:, 1] - dec) < .1).any()]
def table(x, ra, dec, color, R):
    """x: raw light curve rows; color: Series indexed by (series, plate); returns the compact table"""
    wrong, blind, F = R; m = x.magcal_magdep.where(x.magcal_magdep.between(0, 90)); lim = x.limiting_mag_local.where(x.limiting_mag_local.between(0, 90)); fl = x.aflags.fillna(0).astype(np.int64)
    yr = 2000 + (x.date_jd - 2451545) / 365.25; pa, pd_ = x.pm_ra_masyr.median(), x.pm_dec_masyr.median(); pa, pd_ = (0 if not np.isfinite(v) else v for v in (pa, pd_))
    dx = ((x.ra_deg - ra + 180) % 360 - 180) * np.cos(np.radians(dec)) * 3600 - pa / 1000 * (yr - 2000); dy = (x.dec_deg - dec) * 3600 - pd_ / 1000 * (yr - 2000)
    ok = m.notna() & ((fl & STANDARD_BAD) == 0); r = np.hypot(dx - (dx[ok].median() if ok.any() else 0), dy - (dy[ok].median() if ok.any() else 0)); sp = list(zip(x.series, x.plate_number.astype(int)))
    own = set().union(*[blind.get(f, set()) for f in fields_of(ra, dec, F)]) if F else set()
    t = pd.DataFrame(dict(jd=x.date_jd.round(5), year=yr.round(4), night=np.floor(x.date_jd).astype(int), series=x.series, plate=x.plate_number.astype(int), mosaic=x.mosaic_number, exposure=x.exposure_number, mag=m.round(3), mag_rms=x.magcal_local_rms, limit=lim.round(2), color_term=[color.get(p, np.nan) for p in sp], aflags=fl, a2flags=x.a2flags, bflags=x.bflags, b2flags=x.b2flags, offset_arcsec=r.round(2)))
    t['meteor'] = x.series.isin(METEOR).values; t['pass_std'] = (ok & ~(r > 15) & ((fl & DEFECT) == 0) & ~t.meteor).values; t['c14'] = [(s == 0) and p not in own for s, p in zip(x.solution_number, sp)]; t['c15'] = t.color_term.between(-.6, .6); t['wrong_date'] = [p in wrong for p in sp]
    t['ok'] = t.pass_std & t.c14 & t.c15 & ~t.wrong_date; return t.sort_values('jd').reset_index(drop=True)
def cover(code, t):
    g = t[t.ok]; n = g.groupby('series').size(); g20 = g[g.series.isin(n[n >= 20].index)]
    return dict(code=code, rows=len(t), det_std=int(t.pass_std.sum()), lost_c14=int((t.pass_std & ~t.c14).sum()), lost_c15_red=int((t.pass_std & t.c14 & t.color_term.notna() & ~t.c15).sum()), lost_no_color=int((t.pass_std & t.c14 & t.color_term.isna()).sum()), lost_wrong_date=int((t.pass_std & t.c14 & t.c15 & t.wrong_date).sum()), plates_ok=len(g), nights_ok=g.night.nunique(), series20=int((n >= 20).sum()), nights_in_series20=g20.night.nunique(), first=g.year.min(), last=g.year.max(), nights_pre1954=int(g[g.year < 1954].night.nunique()))
if __name__ == '__main__':
    c = pd.read_csv(W + '/plate_colors.csv.gz', dtype={'series': str}); color = c.set_index([c.series, c.platenum.astype(int)]).medianColortermApass.to_dict(); R = rules(); S = pd.read_csv(W + '/samples.csv')[['code', 'ra', 'dec']]; k = pd.read_csv(W + '/check_ids.csv'); S = pd.concat([S, pd.DataFrame(dict(code='CHK_' + k.star.str.replace(' ', '_'), ra=k.ra, dec=k.dec))]); out = []
    for q in S.itertuples():
        f = f'{W}/lc/{q.code}.csv.gz'
        if not os.path.exists(f): continue
        x = pd.read_csv(f, usecols=NEED, dtype={'series': str}); t = table(x, q.ra, q.dec, color, R); t.to_csv(f'{W}/tables/{q.code}.csv.gz', index=False); out.append(cover(q.code, t))
    pd.DataFrame(out).to_csv(W + '/coverage.csv', index=False); print('tables', len(out))
