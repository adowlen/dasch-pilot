"""Step 1. Turn finished southern stars into the survey's own table format, and set aside those that may not be used.
Nothing is planted here. Sources: off15 and off14 (fields men, oct, vol, aps, cha, hyi, pav, tuc). dim and dim2 are copies of stars in dimall and are not used."""
import sys, os, json, gzip, io, csv, glob, time, pickle, numpy as np, pandas as pd
sys.path.insert(0, 'WORK/giants/scripts'); import measure as M
B = 'WORK/'; O = B + '/giants/v4test/sealed/work/'
def sep(ra, dec, a, d): return np.hypot(((ra - a + 180) % 360 - 180) * np.cos(np.radians(d)), dec - d) * 3600
def stars():
    a = pd.read_csv(B + '/off15/offsets15.csv').assign(src='off15'); c = pd.read_csv(B + '/off14/offsets14.csv').assign(src='off14')
    s = pd.concat([a, c], ignore_index=True)[['src', 'field', 'ref_text', 'ra_deg', 'dec_deg', 'stdmag', 'offset_arcsec', 'n_use']]; why = np.array([''] * len(s), object)
    x = []      # positions that may not be used: survey stars, all test stars so far, the builder's stand-ins
    for f, p, q in [(B + '/giants/samples.csv', 'ra', 'dec'), (B + '/giants/check_ids.csv', 'ra', 'dec'), (B + '/giants/v3/new_ids.csv', 'ra', 'dec'), (B + '/giants/v3/new_ids2.csv', 'ra', 'dec'), (B + '/dimall/offsets.csv', 'ra', 'dec')]:
        t = pd.read_csv(f); x.append(t[[p, q]].set_axis(['ra', 'dec'], axis=1))
    x = pd.concat(x)
    for i, r in enumerate(s.itertuples()):
        if sep(x.ra.values, x.dec.values, r.ra_deg, r.dec_deg).min() < 30: why[i] = 'survey, test or builder star'
        elif not r.offset_arcsec <= 5: why[i] = 'position off or no data'
        elif sep(s.ra_deg.values[:i], s.dec_deg.values[:i], r.ra_deg, r.dec_deg).min(initial=99) < 3: why[i] = 'same star twice'
    return s.assign(why=why)
if __name__ == '__main__':
    t0 = time.time(); s = stars(); print(s.groupby(['src', 'why']).size()); s = s[s.why == ''].reset_index(drop=True)
    c = pd.read_csv(B + '/giants/plate_colors.csv.gz', dtype={'series': str}); color = c.set_index([c.series, c.platenum.astype(int)]).medianColortermApass.to_dict(); R = M.rules(); R = (R[0], {}, {})
    out = {}
    for r in s.itertuples():
        d = json.load(gzip.open(f'{B}/{r.src}/lc/{r.ref_text}.json.gz')); x = pd.read_csv(io.StringIO('\n'.join(d)), usecols=M.NEED, dtype={'series': str}); out[r.ref_text] = M.table(x, r.ra_deg, r.dec_deg, color, R)
        if time.time() - t0 > 1500: raise SystemExit('slow')
    s['nights_ok'] = [out[k][out[k].ok].night.nunique() for k in s.ref_text]; s.to_csv(O + 'base_stars.csv', index=False); pickle.dump(out, open(O + 'base.pkl', 'wb'), 4)
    print(len(s), s.groupby('field').nights_ok.describe().round(0).to_string(), round(time.time() - t0))
