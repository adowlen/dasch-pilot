"""Unaltered stand-ins: events of version 3 and of version 4 at several chance levels."""
import sys, time, multiprocessing as mp; from common import *
GS = (3, 5, 7, 10, 14, 20); OUT = sys.argv[1]; K = int(sys.argv[2]) if len(sys.argv) > 2 else 10; MIN = float(sys.argv[3]) if len(sys.argv) > 3 else fade.MIND
KEY = ['start', 'end', 'depth', 'nights', 'base', 'scatter', 'quarter', 'missing_nights', 'missed', 'expected', 'level', 'needs_missing']
def f(q):
    q = T.iloc[q]
    a, b = star(q['name'], K); o = []; e3 = a.fades(a.mag, MIN)
    o += [(q['name'], 'v3', 10, int(fade.periodic(e3)), *[x[k] for k in KEY]) for x in e3]; z = b.nights(b.mag); info = (q['name'], 0, 0, 0, 0)
    if z is not None:
        l = b.level(b.mag); T_ = b.tally(l); Q = b.quiet(l, T_); info = (q['name'], len(z['jd']), int(z['miss'].sum()), len(T_[0]), float(T_[3].sum()))
        for g in GS: e = b.find(z, 1, MIN, g=g); o += [(q['name'], 'v4', g, int(fade.periodic(e)), *[x[k] for k in KEY]) for x in e]
    return o, info
if __name__ == '__main__':
    t0 = time.time(); q = T[T.nnb >= 0]
    with mp.Pool(2) as P: R = P.map(f, list(q.index), chunksize=20)
    E = pd.DataFrame([x for r in R for x in r[0]], columns=['name', 'ver', 'G', 'periodic', *KEY]).merge(T[['name', 'half', 'kind', 'field', 'nnb', 'stdmag']], on='name'); E.to_csv(OUT, index=False)
    pd.DataFrame([r[1] for r in R], columns=['name', 'nights', 'missing_nights', 'camera_nights', 'missed']).to_csv(OUT.replace('.csv', '_info.csv'), index=False)
    print(len(q), 'stars', round(time.time() - t0), 's'); print('all:', q.groupby(['kind', 'half']).size().to_dict())
    print(E.groupby(['ver', 'G', 'kind', 'half']).agg(stars=('name', 'nunique'), need=('needs_missing', 'sum')).unstack([2, 3]).to_string())
